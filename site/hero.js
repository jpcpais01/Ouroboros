/* Ouroboros hero: a glass serpent rendered with WebGL.
   A tube mesh follows a 3D figure-eight, the head swallows the tail, and the
   whole body flows along its own path. Shading is done in a fragment shader:
   fresnel glass, a studio reflection, a soft light running through the core. */
(() => {
  const canvas = document.getElementById("serpent");
  if (!canvas) return;
  const gl = canvas.getContext("webgl", { antialias: true, alpha: true, premultipliedAlpha: true });
  const DERIV = gl && gl.getExtension("OES_standard_derivatives");
  const hero = canvas.closest(".hero");
  if (!gl) { hero && hero.classList.add("no-gl"); return; }
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- path: arc-length sampled 3D lemniscate ---------- */
  const YS = 1.3, ZS = 0.26, M = 4096;
  const raw = (s) => { const d = 1 + Math.sin(s) ** 2; return [Math.cos(s) / d, (YS * Math.sin(s) * Math.cos(s)) / d, ZS * Math.sin(s)]; };
  const dense = [], acc = [0];
  for (let i = 0; i <= M; i++) dense.push(raw((i / M) * Math.PI * 2));
  for (let i = 1; i <= M; i++) { const a = dense[i - 1], b = dense[i]; acc.push(acc[i - 1] + Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2])); }
  const LEN = acc[M];
  const P = new Float32Array(M * 3);           // evenly spaced in arc length
  for (let i = 0, j = 0; i < M; i++) {
    const L = (i / M) * LEN; while (acc[j + 1] < L) j++;
    const f = (L - acc[j]) / (acc[j + 1] - acc[j]), a = dense[j], b = dense[j + 1];
    for (let k = 0; k < 3; k++) P[i * 3 + k] = a[k] + (b[k] - a[k]) * f;
  }
  function at(u, o) {                           // u in path units (any real), linear interp
    u = ((u % 1) + 1) % 1; const x = u * M, i = Math.floor(x) % M, j = (i + 1) % M, f = x - Math.floor(x);
    for (let k = 0; k < 3; k++) o[k] = P[i * 3 + k] + (P[j * 3 + k] - P[i * 3 + k]) * f;
    return o;
  }

  /* ---------- body profile ---------- */
  const R = 0.052;                              // body radius, world units
  const OV = (1.9 * R) / LEN;                   // tail tip sits this far inside the mouth
  const SPAN = 1 + OV;
  const NS = 560, NR = 40;                      // rings along, vertices around
  const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  function profile(ub, out) {                   // out[0] = half-width (in-plane), out[1] = half-height (toward viewer)
    const d = (ub * LEN) / R;                   // distance from the nose, in radii
    let w, h;
    if (d < 1.7) { const k = Math.sqrt(Math.max(0, 1 - (1 - d / 1.7) ** 2)); w = 1.12 * k; h = 0.74 * k; }
    else { w = 1.12 + 0.12 * ss(1.7, 2.9, d) - 0.36 * ss(2.9, 5.2, d); h = 0.74 + 0.1 * ss(1.7, 2.9, d) + 0.1 * ss(2.9, 5.2, d); }
    const body = ss(4.2, 8, d); w = w + (1 - w) * body; h = h + (1 - h) * body;
    const tail = Math.pow(Math.max(0, (ub - 0.62) / (SPAN - 0.62)), 1.6);
    const tf = 1 - 0.72 * tail; out[0] = w * tf * R; out[1] = h * tf * R;
    return out;
  }

  /* ---------- buffers ---------- */
  const NV = (NS + 1) * NR;
  const pos = new Float32Array(NV * 3), nrm = new Float32Array(NV * 3), uv = new Float32Array(NV * 2);
  for (let i = 0; i <= NS; i++) for (let j = 0; j < NR; j++) { const v = i * NR + j; uv[v * 2] = (i / NS) * SPAN; uv[v * 2 + 1] = j / NR; }
  const idx = new Uint16Array(NS * NR * 6);
  for (let i = 0, n = 0; i < NS; i++) for (let j = 0; j < NR; j++) {
    const a = i * NR + j, b = i * NR + ((j + 1) % NR), c = a + NR, d = b + NR;
    idx[n++] = a; idx[n++] = c; idx[n++] = b; idx[n++] = b; idx[n++] = c; idx[n++] = d;
  }
  const ub = new Array(NS + 1); for (let i = 0; i <= NS; i++) ub[i] = (i / NS) * SPAN;
  // pre-built cos/sin
  const CS = new Float32Array(NR), SN = new Float32Array(NR);
  for (let j = 0; j < NR; j++) { CS[j] = Math.cos((j / NR) * Math.PI * 2); SN[j] = Math.sin((j / NR) * Math.PI * 2); }
  const PROF = new Float32Array((NS + 1) * 2);
  { const o = [0, 0]; for (let i = 0; i <= NS; i++) { profile(ub[i], o); PROF[i * 2] = o[0]; PROF[i * 2 + 1] = o[1]; } }

  const c0 = [0, 0, 0], c1 = [0, 0, 0], c2 = [0, 0, 0];
  function build(phase) {
    const e = 0.5 / M;
    for (let i = 0; i <= NS; i++) {
      const u = phase - ub[i];
      at(u, c0); at(u + e, c1); at(u - e, c2);
      let tx = c1[0] - c2[0], ty = c1[1] - c2[1], tz = c1[2] - c2[2];
      const tl = Math.hypot(tx, ty, tz); tx /= tl; ty /= tl; tz /= tl;
      // binormal in plane: T x Z ; normal: B x T (roughly toward viewer)
      let bx = ty, by = -tx, bz = 0; const bl = Math.hypot(bx, by) || 1; bx /= bl; by /= bl;
      const nx = by * tz - bz * ty, ny = bz * tx - bx * tz, nz = bx * ty - by * tx;
      const w = PROF[i * 2], h = PROF[i * 2 + 1];
      for (let j = 0; j < NR; j++) {
        const v = (i * NR + j) * 3, cw = CS[j] * w, sh = SN[j] * h;
        pos[v] = c0[0] + bx * cw + nx * sh; pos[v + 1] = c0[1] + by * cw + ny * sh; pos[v + 2] = c0[2] + bz * cw + nz * sh;
      }
    }
    // normals from the mesh itself, so the nose and taper shade correctly
    for (let i = 0; i <= NS; i++) {
      const ip = Math.max(0, i - 1), inx = Math.min(NS, i + 1);
      for (let j = 0; j < NR; j++) {
        const jp = (j + NR - 1) % NR, jn = (j + 1) % NR, v = (i * NR + j) * 3;
        const A = (i * NR + jn) * 3, B = (i * NR + jp) * 3, C = (inx * NR + j) * 3, D = (ip * NR + j) * 3;
        const ax = pos[A] - pos[B], ay = pos[A + 1] - pos[B + 1], az = pos[A + 2] - pos[B + 2];
        const lx = pos[C] - pos[D], ly = pos[C + 1] - pos[D + 1], lz = pos[C + 2] - pos[D + 2];
        let x = ay * lz - az * ly, y = az * lx - ax * lz, z = ax * ly - ay * lx;
        const l = Math.hypot(x, y, z);
        if (l < 1e-12) { const t = (Math.min(NS, i + 2) * NR + j) * 3; x = pos[v] - pos[t]; y = pos[v + 1] - pos[t + 1]; z = pos[v + 2] - pos[t + 2]; const m = Math.hypot(x, y, z) || 1; x /= m; y /= m; z /= m; }
        else { x /= l; y /= l; z /= l; }
        nrm[v] = x; nrm[v + 1] = y; nrm[v + 2] = z;
      }
    }
  }

  /* ---------- shaders ---------- */
  const VS = `
    attribute vec3 aP; attribute vec3 aN; attribute vec2 aU;
    uniform mat4 uMV; uniform mat4 uPr; uniform vec2 uOff;
    varying vec3 vN; varying vec3 vP; varying vec2 vU;
    void main(){
      vec4 p = uMV * vec4(aP, 1.0);
      vP = p.xyz; vN = mat3(uMV) * aN; vU = aU;
      gl_Position = uPr * p; gl_Position.xy += uOff * gl_Position.w;
    }`;
  const FS = `
    precision highp float;
    varying vec3 vN; varying vec3 vP; varying vec2 vU;
    uniform float uT, uMode, uPlane, uFade; uniform sampler2D uEq; uniform float uEqK;
    void main(){
      if (uMode < 1.5) { if (vP.z > uPlane) discard; }       // pass 1: the part behind the title
      else            { if (vP.z <= uPlane) discard; }       // pass 2: the part in front
      vec3 N = normalize(vN);
      vec3 V = normalize(-vP);
      if (dot(N, V) < 0.0) N = -N;
      float ndv = clamp(dot(N, V), 0.0, 1.0);
      float fr = pow(1.0 - ndv, 3.0);
      float edge = pow(1.0 - ndv, 9.0);                                // a thin, crisp rim line
      vec3 Rf = reflect(-V, N);

      vec3 deep = vec3(0.006, 0.034, 0.028);
      vec3 jade = vec3(0.23, 0.94, 0.58);
      vec3 mint = vec3(0.62, 1.0, 0.86);
      vec3 teal = vec3(0.16, 0.62, 0.66);

      // thin-film shift along the body and across the rim
      float film = 0.5 + 0.5 * sin(6.2831 * (vU.x * 1.2 + ndv * 0.7) - uT * 0.3);
      vec3 rim = mix(mix(teal, jade, film), mix(vec3(0.35, 0.85, 1.0), jade, 0.5 + 0.5 * N.x), 0.35);   // a touch of dispersion across the rim

      // studio reflection: a soft top light and a long horizon line
      float top  = smoothstep(0.25, 0.95, Rf.y);
      float line = exp(-pow((Rf.y + 0.08) * 22.0, 2.0)) * smoothstep(-0.2, 0.6, Rf.z);
      vec3 L1 = normalize(vec3(-0.45, 0.75, 0.55));
      float s1 = pow(max(dot(Rf, L1), 0.0), 160.0) * 1.3;
      s1 *= mix(0.15, 1.0, smoothstep(1.0, 4.0, vU.x * ${(LEN / R).toFixed(3)}));   // no glint on the nose to rival the eyes
      vec3 L2 = normalize(vec3(0.75, -0.25, 0.6));
      float s2 = pow(max(dot(Rf, L2), 0.0), 24.0);

      // light that travels through the core of the body
      float x = fract(vU.x * 1.0 - uT * 0.045);
      float pulse = exp(-pow((x - 0.5) * 7.0, 2.0));
      float core = pow(ndv, 5.0) * (0.04 + 0.3 * pulse);

      vec3 col = deep * (1.0 - fr)
               + rim * fr * 0.95
               + mint * edge * 0.9
               + jade * core
               + mint * (s1 * 1.1 + line * 0.45 + top * 0.06 * fr)
               + teal * s2 * 0.35;
      // equations written inside the glass, on the band that faces the viewer
      float band = (vU.y - 0.25) / 0.17 + 0.5;
      float eq = 0.0, eqGlow = 0.0;
      if (band > 0.0 && band < 1.0) {
        vec2 tuv = vec2(-vU.x * uEqK - uT * 0.004, 1.0 - band);
        eq = texture2D(uEq, tuv).a;
        eqGlow = texture2D(uEq, tuv, 3.0).a;
      }
      float d = vU.x * ${(LEN / R).toFixed(3)};
      float eqMask = smoothstep(8.0, 13.0, d) * (1.0 - smoothstep(0.72, 0.9, vU.x)) * (1.0 - fr);
      col += (vec3(0.82, 1.0, 0.92) * eq * 0.95 + jade * eqGlow * 0.22) * eqMask;
      float a = clamp(0.26 * (1.0 - fr) + fr * 0.9 + edge + s1 + core * 0.5 + (eq * 0.8 + eqGlow * 0.15) * eqMask, 0.0, 1.0);
      // eyes: almond shapes set into the glass on both sides of the head,
      // a dark socket, a glowing iris and a thin vertical pupil
      // eyes: two small points of light set into the glass, nothing more
      float eyeCore = 0.0, eyeHalo = 0.0;
      for (int k = 0; k < 2; k++) {
        float side = k == 0 ? 1.0 : -1.0;
        float ac = (vU.y - (0.25 + side * 0.2)) * 6.2831;           // across, in radii
        float al = d - 2.35;                                          // along, in radii
        float r = length(vec2(al / 1.25, ac));
        eyeCore += 1.0 - smoothstep(0.07, 0.12, r);
        eyeHalo += exp(-r * r / 0.05);
      }
      float eyeVis = smoothstep(0.25, 0.55, ndv);                    // an eye turned away from us fades out
      eyeCore *= eyeVis; eyeHalo *= eyeVis;
      vec3 eyeCol = vec3(0.78, 1.0, 0.9);
      col += eyeCol * (eyeCore * 1.2 + eyeHalo * 0.35);
      a = max(a, clamp(eyeCore + eyeHalo * 0.35, 0.0, 1.0));
      // fade the far tail tip so the swallow stays soft
      a *= 1.0 - smoothstep(1.0, 1.0 + ${(OV).toFixed(6)}, vU.x) * 0.6;
      gl_FragColor = vec4(col, a) * uFade;
    }`;
  const VT = `
    attribute vec2 aQ; uniform vec4 uRect; varying vec2 vT;
    void main(){ vT = vec2(aQ.x, 1.0 - aQ.y); gl_Position = vec4(uRect.xy + aQ * uRect.zw, 0.0, 1.0); }`;
  const FT = `
    precision mediump float; varying vec2 vT; uniform sampler2D uTex; uniform float uFade;
    void main(){ gl_FragColor = texture2D(uTex, vT) * uFade; }`;

  const VB = `attribute vec2 aQ; varying vec2 vQ; void main(){ vQ = aQ; gl_Position = vec4(aQ * 2.0 - 1.0, 0.0, 1.0); }`;
  const FB = `${DERIV ? "#extension GL_OES_standard_derivatives : enable" : ""}
    precision highp float;
    varying vec2 vQ;
    uniform vec2 uRes; uniform vec2 uC; uniform float uS, uT, uRot, uFade;
    float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
    void main(){
      vec2 px = vQ * uRes;
      vec2 z = (px - uC) / uS;                         // world units around the figure
      if (uRot > 0.5) z = vec2(z.y, -z.x);
      z.y /= ${YS.toFixed(3)};
      // Cassini ovals |z^2 - a^2| = c; the level c = a^2 is the lemniscate itself
      float a2 = 0.5;
      vec2 w = vec2(z.x * z.x - z.y * z.y - a2, 2.0 * z.x * z.y);
      float f = length(w) / a2;
      float lv = log(f) * 3.2 - uT * 0.05;
      float g = abs(fract(lv) - 0.5);
      ${DERIV ? "float fw = fwidth(lv);" : "float fw = 0.02;"}
      float line = smoothstep(0.5 - fw * 1.4, 0.5, g);
      float r = length((px - uC) / uRes.y);
      float near = exp(-r * r * 3.2);
      float lines = line * near * smoothstep(0.25, 0.75, f) * (0.07 + 0.05 * smoothstep(1.4, 0.0, abs(log(f))));
      // radial depth behind the serpent, then vignette
      vec3 bg = mix(vec3(0.016, 0.036, 0.031), vec3(0.04, 0.115, 0.098), exp(-r * r * 6.5) * 0.8);
      // a fine, crisp dot grid that fades away from the figure
      vec2 cell = fract(px / (22.0 * uRes.y / 900.0)) - 0.5;
      float dotg = 1.0 - smoothstep(0.035, 0.075, length(cell));
      bg += vec3(0.45, 0.85, 0.72) * dotg * 0.05 * exp(-r * r * 2.2);
      // (contour lines removed)
      bg *= 1.0 - 0.6 * smoothstep(0.35, 1.2, length((vQ - 0.5) * vec2(uRes.x / uRes.y, 1.0)));
      bg += (hash(px + fract(uT)) - 0.5) / 255.0 * 2.0;    // dither, no banding
      vec3 base = vec3(0.016, 0.036, 0.031);
      gl_FragColor = vec4(mix(base, bg, uFade), 1.0);
    }`;

  function prog(vs, fs) {
    const p = gl.createProgram();
    for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
      const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh));
      gl.attachShader(p, sh);
    }
    gl.linkProgram(p); return p;
  }
  let pBody, pText, pBg;
  try { pBody = prog(VS, FS); pText = prog(VT, FT); pBg = prog(VB, FB); } catch (e) { console.warn(e); hero && hero.classList.add("no-gl"); return; }
  const loc = (p, n) => gl.getUniformLocation(p, n);
  const U = { mv: loc(pBody, "uMV"), pr: loc(pBody, "uPr"), off: loc(pBody, "uOff"), t: loc(pBody, "uT"), mode: loc(pBody, "uMode"), plane: loc(pBody, "uPlane"), fade: loc(pBody, "uFade") };
  U.eq = loc(pBody, "uEq"); U.eqk = loc(pBody, "uEqK");
  const UB = { res: loc(pBg, "uRes"), c: loc(pBg, "uC"), s: loc(pBg, "uS"), t: loc(pBg, "uT"), rot: loc(pBg, "uRot"), fade: loc(pBg, "uFade") };
  const aQb = gl.getAttribLocation(pBg, "aQ");
  const UT = { rect: loc(pText, "uRect"), tex: loc(pText, "uTex"), fade: loc(pText, "uFade") };
  const aP = gl.getAttribLocation(pBody, "aP"), aN = gl.getAttribLocation(pBody, "aN"), aU = gl.getAttribLocation(pBody, "aU"), aQ = gl.getAttribLocation(pText, "aQ");

  const bP = gl.createBuffer(), bN = gl.createBuffer(), bU = gl.createBuffer(), bI = gl.createBuffer(), bQ = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, bU); gl.bufferData(gl.ARRAY_BUFFER, uv, gl.STATIC_DRAW);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, bI); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, idx, gl.STATIC_DRAW);
  gl.bindBuffer(gl.ARRAY_BUFFER, bQ); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW);
  gl.bindBuffer(gl.ARRAY_BUFFER, bP); gl.bufferData(gl.ARRAY_BUFFER, pos.byteLength, gl.DYNAMIC_DRAW);
  gl.bindBuffer(gl.ARRAY_BUFFER, bN); gl.bufferData(gl.ARRAY_BUFFER, nrm.byteLength, gl.DYNAMIC_DRAW);

  /* ---------- title texture ---------- */
  const tex = gl.createTexture(), tc = document.createElement("canvas"), tx = tc.getContext("2d");
  let textW = 1, textH = 1;
  function makeTitle(px) {
    const size = Math.round(px), pad = Math.round(size * 0.25);
    tx.font = `300 ${size}px Newsreader, Georgia, serif`;
    const w = Math.ceil(tx.measureText("Ouroboros").width) + pad * 2, h = Math.ceil(size * 1.3) + pad;
    tc.width = w; tc.height = h;
    tx.font = `300 ${size}px Newsreader, Georgia, serif`;
    tx.textAlign = "center"; tx.textBaseline = "middle";
    const g = tx.createLinearGradient(0, h * 0.2, 0, h * 0.8);
    g.addColorStop(0, "#fbf7ee"); g.addColorStop(1, "#d9d3c4");
    tx.fillStyle = g; tx.fillText("Ouroboros", w / 2, h / 2 + size * 0.04);
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, tc);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    textW = w; textH = h;
  }

  /* ---------- equations texture ---------- */
  const EQ = [
    "e^{i\u03c0} + 1 = 0", "\u03b6(s) = \u03a3 n^{\u2212s}", "T(n) = (3n + 1) / 2", "\u222e f(z) dz = 2\u03c0i \u03a3 Res",
    "\u2207 \u00b7 E = \u03c1 / \u03b5\u2080", "a\u207f + b\u207f \u2260 c\u207f", "\u03c0\u00b2 / 6 = \u03a3 1/n\u00b2", "x\u00b2 + y\u00b2 = 1",
    "\u0394x \u0394p \u2265 \u0127 / 2", "|z\u00b2 \u2212 1| = 1", "\u03c6 = (1 + \u221a5) / 2", "\u2200\u03b5 \u2203\u03b4", "\u221a2 \u2209 \u211a",
    "\u222b e^{\u2212x\u00b2} dx = \u221a\u03c0", "p \u2192 q \u22a2 \u00acq \u2192 \u00acp", "\u2135\u2080 < 2^{\u2135\u2080}"
  ];
  const EQ_W = 4096, EQ_H = 128;   // both must stay powers of two (WebGL 1 mipmaps + repeat)
  const eqTex = gl.createTexture();
  function makeEquations() {
    const c = document.createElement("canvas"); c.width = EQ_W; c.height = EQ_H;
    const x = c.getContext("2d");
    x.fillStyle = "#fff"; x.textBaseline = "middle";
    x.font = `italic 300 ${EQ_H * 0.62}px Newsreader, Georgia, serif`;
    const big = EQ_H * 0.62, small = EQ_H * 0.4;
    const fontB = `italic 300 ${big}px Newsreader, Georgia, serif`, fontS = `italic 300 ${small}px Newsreader, Georgia, serif`;
    // draw one equation, honouring ^{...} as a raised, smaller run; returns its width
    function draw(t, x0, dry) {
      let cx = x0; const parts = t.split(/(\^\{[^}]*\})/);
      for (const part of parts) {
        if (!part) continue;
        const up = part.startsWith("^{"), txt = up ? part.slice(2, -1) : part;
        x.font = up ? fontS : fontB;
        if (!dry) x.fillText(txt, cx, EQ_H * (up ? 0.36 : 0.54));
        cx += x.measureText(txt).width + (up ? big * 0.06 : 0);
      }
      return cx - x0;
    }
    let cx = 40, k = 0;
    while (true) {
      const t = EQ[k++ % EQ.length], w = draw(t, 0, true);
      if (cx + w > EQ_W - 40) break;
      draw(t, cx, false); cx += w + big * 1.6;
    }
    gl.bindTexture(gl.TEXTURE_2D, eqTex);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.REPEAT);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  }
  // band height on the body = 0.17 of the girth; keep glyphs at their true aspect
  const EQ_K = LEN / (((0.17 * 2 * Math.PI * R) * EQ_W) / EQ_H);

  /* ---------- view ---------- */
  let W = 0, H = 0, DPR = 1, portrait = false, dist = 4, f = 1, cy = 0.43, titlePx = 100;
  const FOV = 0.5;                                // radians, a long lens keeps it calm
  function resize() {
    const r = canvas.getBoundingClientRect();
    W = r.width; H = r.height; DPR = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(W * DPR); canvas.height = Math.round(H * DPR);
    gl.viewport(0, 0, canvas.width, canvas.height);
    portrait = W / H < 0.9;
    f = 1 / Math.tan(FOV / 2);
    // pixels per world unit we want, then the camera distance that gives it
    const ppu = portrait ? Math.min(H * 0.26, W * 0.58) : Math.min(W * 0.35, H * 0.55);
    dist = (H / 2) * f / ppu;
    cy = portrait ? 0.38 : 0.44;
    titlePx = Math.min(W * (portrait ? 0.2 : 0.145), H * 0.2);
    makeTitle(titlePx * DPR);
  }

  const mul = (a, b) => { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + j] * b[i * 4 + k]; o[i * 4 + j] = s; } return o; };
  const rx = (a) => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1]); };
  const ry = (a) => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1]); };
  const rz = (a) => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]); };
  const tr = (z) => new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, z, 1]);


  let visible = true, t0 = 0, last = 0, clock = 0;
  function frame(now) {
    if (!t0) t0 = now;
    const dt = Math.min(50, now - (last || now)); last = now;
    if (!reduce) clock += dt;
    const t = clock / 1000;
    const fade = reduce ? 1 : Math.min(1, (now - t0) / 1400);

    build(0.137 + t / 48);
    gl.bindBuffer(gl.ARRAY_BUFFER, bP); gl.bufferSubData(gl.ARRAY_BUFFER, 0, pos);
    gl.bindBuffer(gl.ARRAY_BUFFER, bN); gl.bufferSubData(gl.ARRAY_BUFFER, 0, nrm);

    const yaw = 0.3 * Math.sin(t * 0.13);
    const pitch = -0.36 + 0.05 * Math.sin(t * 0.09);
    let M = mul(ry(yaw), portrait ? rz(Math.PI / 2) : rz(0));
    M = mul(rx(pitch), M);
    const MV = mul(tr(-dist), M);
    const aspect = W / H, n = 0.1, fa = 50;
    const PR = new Float32Array([f / aspect, 0, 0, 0, 0, f, 0, 0, 0, 0, (fa + n) / (n - fa), -1, 0, 0, (2 * fa * n) / (n - fa), 0]);
    const off = [0, 1 - 2 * cy];

    gl.clearColor(0, 0, 0, 0); gl.clearDepth(1);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

    // background
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND);
    gl.useProgram(pBg);
    gl.uniform2f(UB.res, canvas.width, canvas.height);
    gl.uniform2f(UB.c, canvas.width / 2, canvas.height * (1 - cy));
    gl.uniform1f(UB.s, (canvas.height / 2) * f / dist); gl.uniform1f(UB.t, t);
    gl.uniform1f(UB.rot, portrait ? 1 : 0); gl.uniform1f(UB.fade, Math.min(1, fade * 1.5));
    gl.bindBuffer(gl.ARRAY_BUFFER, bQ); gl.enableVertexAttribArray(aQb); gl.vertexAttribPointer(aQb, 2, gl.FLOAT, false, 0, 0);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.disableVertexAttribArray(aQb);
    gl.enable(gl.BLEND);

    // body program
    gl.useProgram(pBody);
    gl.uniformMatrix4fv(U.mv, false, MV); gl.uniformMatrix4fv(U.pr, false, PR);
    gl.uniform2f(U.off, off[0], off[1]); gl.uniform1f(U.t, t);
    gl.uniform1f(U.eqk, EQ_K); gl.uniform1i(U.eq, 1); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, eqTex); gl.activeTexture(gl.TEXTURE0); gl.uniform1f(U.plane, -dist); gl.uniform1f(U.fade, fade);
    gl.bindBuffer(gl.ARRAY_BUFFER, bP); gl.enableVertexAttribArray(aP); gl.vertexAttribPointer(aP, 3, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, bN); gl.enableVertexAttribArray(aN); gl.vertexAttribPointer(aN, 3, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, bU); gl.enableVertexAttribArray(aU); gl.vertexAttribPointer(aU, 2, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, bI);

    // depth pre-pass so only the nearest glass surface is shaded
    gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL);
    gl.colorMask(false, false, false, false); gl.depthMask(true);
    gl.uniform1f(U.mode, 0); gl.uniform1f(U.plane, 1e3);        // keep everything for depth
    gl.drawElements(gl.TRIANGLES, idx.length, gl.UNSIGNED_SHORT, 0);
    gl.colorMask(true, true, true, true); gl.depthMask(false);
    gl.uniform1f(U.plane, -dist);

    gl.uniform1f(U.mode, 1);                                     // behind the title
    gl.drawElements(gl.TRIANGLES, idx.length, gl.UNSIGNED_SHORT, 0);

    // title
    gl.disable(gl.DEPTH_TEST);
    for (const a of [aP, aN, aU]) gl.disableVertexAttribArray(a);
    gl.useProgram(pText);
    const tw = (textW / DPR) / W * 2, th = (textH / DPR) / H * 2;
    gl.uniform4f(UT.rect, -tw / 2, (1 - 2 * cy) - th / 2, tw, th);
    gl.uniform1f(UT.fade, fade); gl.uniform1i(UT.tex, 0);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.bindBuffer(gl.ARRAY_BUFFER, bQ); gl.enableVertexAttribArray(aQ); gl.vertexAttribPointer(aQ, 2, gl.FLOAT, false, 0, 0);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.disableVertexAttribArray(aQ);

    // in front of the title
    gl.useProgram(pBody);
    gl.bindBuffer(gl.ARRAY_BUFFER, bP); gl.enableVertexAttribArray(aP); gl.vertexAttribPointer(aP, 3, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, bN); gl.enableVertexAttribArray(aN); gl.vertexAttribPointer(aN, 3, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, bU); gl.enableVertexAttribArray(aU); gl.vertexAttribPointer(aU, 2, gl.FLOAT, false, 0, 0);
    gl.enable(gl.DEPTH_TEST);
    gl.uniform1f(U.mode, 2);
    gl.drawElements(gl.TRIANGLES, idx.length, gl.UNSIGNED_SHORT, 0);

    if (!reduce && visible) requestAnimationFrame(frame);
  }

  new IntersectionObserver(([e]) => {
    const was = visible; visible = e.isIntersecting;
    if (visible && !was && !reduce) { last = 0; requestAnimationFrame(frame); }
  }).observe(canvas);
  let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { resize(); if (reduce || !visible) requestAnimationFrame(frame); }, 80); });

  const start = () => { makeEquations(); resize(); requestAnimationFrame(frame); };
  (document.fonts && document.fonts.load ? document.fonts.load("300 100px Newsreader").catch(() => {}) : Promise.resolve())
    .then(() => document.fonts.ready).then(start, start);
})();
