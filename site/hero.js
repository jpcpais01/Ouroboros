/* Ouroboros hero: a serpent drawn in code.
   The body is a tube of shaded discs following a 3D lemniscate, depth-sorted
   so it can pass in front of and behind the title. The serpent slides along
   its own path forever, head always biting its tail. */
(() => {
  "use strict";
  const cv = document.getElementById("serpent");
  if (!cv) return;
  const ctx = cv.getContext("2d");
  const hero = cv.parentElement;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- path: a lemniscate in 3D, arc-length parametrised ---------- */
  const YS = 1.38, ZS = 0.2;
  const raw = (t) => {
    const s = Math.sin(t), c = Math.cos(t), d = 1 + s * s;
    return [c / d, (YS * s * c) / d, ZS * s];
  };
  const M = 6000, K = 2048;
  const cum = new Float64Array(M + 1);
  let prev = raw(0);
  for (let i = 1; i <= M; i++) {
    const p = raw((i / M) * Math.PI * 2);
    cum[i] = cum[i - 1] + Math.hypot(p[0] - prev[0], p[1] - prev[1], p[2] - prev[2]);
    prev = p;
  }
  const LEN = cum[M];
  const PX = new Float64Array(K), PY = new Float64Array(K), PZ = new Float64Array(K);
  for (let k = 0, j = 0; k < K; k++) {
    const target = (k / K) * LEN;
    while (cum[j + 1] < target) j++;
    const f = (target - cum[j]) / (cum[j + 1] - cum[j] || 1);
    const p = raw(((j + f) / M) * Math.PI * 2);
    PX[k] = p[0]; PY[k] = p[1]; PZ[k] = p[2];
  }
  const at = (u, out) => {
    u = ((u % 1) + 1) % 1;
    const x = u * K, i = Math.floor(x), f = x - i, j = (i + 1) % K;
    out[0] = PX[i] + (PX[j] - PX[i]) * f;
    out[1] = PY[i] + (PY[j] - PY[i]) * f;
    out[2] = PZ[i] + (PZ[j] - PZ[i]) * f;
    return out;
  };

  /* ---------- the serpent ---------- */
  const R = 0.074;                 // body radius, model units
  const GAP = (1.15 * R) / LEN;    // tail tip sits just inside the mouth
  let N = 380;                     // discs along the body
  const radiusAt = (v) => {
    if (v < 0.03) return 0.92 + v * 2.6;
    if (v < 0.5) return 1;
    const q = (v - 0.5) / 0.5;
    return 1 - 0.8 * Math.pow(q, 1.25);
  };
  const glyphs = [
    "e^{iπ} + 1 = 0", "∂∂ = 0", "δS = 0", "Δx Δp ≥ ħ/2", "H = −Σ p log p",
    "S = k ln Ω", "ζ(s) = Σ n⁻ˢ", "∮ ω = ∫ dω", "3x + 1", "Φ(v) ∉ ℚ", "0110 1001 1001 0110",
    "G = 8πT", "iħ ∂ψ = Ĥψ", "∫ e^{−x²} = √π",
  ].map((s) => s.replace(/[{}^]/g, ""));
  // lay the glyph strings head-to-tail along the body (in units of R)
  const chars = [];
  {
    let pos = 3.2, gi = 0;
    const bodyLen = (1 - GAP) * LEN / R;
    while (pos < bodyLen * 0.86) {
      const s = glyphs[gi++ % glyphs.length];
      for (const ch of s) { if (ch !== " ") chars.push({ ch, v: pos / bodyLen }); pos += ch === " " ? 0.5 : 0.95; }
      pos += 1.6;
      chars.push({ ch: "·", v: pos / bodyLen }); pos += 1.8;
    }
  }

  /* ---------- background sky of faint glyphs ---------- */
  const sky = document.createElement("canvas");
  const skyGlyphs = "∑∫∂∞πζℚℤ∮∇≅¬Σ§ε⊢λφψΩℵ∀∃".split("");
  function paintSky(w, h, dpr) {
    sky.width = w * dpr; sky.height = h * dpr;
    const g = sky.getContext("2d");
    g.scale(dpr, dpr);
    let seed = 7;
    const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    const n = Math.round((w * h) / 16000);
    for (let i = 0; i < n; i++) {
      const x = rnd() * w, y = rnd() * h, s = 10 + rnd() * 16;
      g.font = `300 ${s}px Newsreader, Georgia, serif`;
      g.fillStyle = `rgba(160, 230, 200, ${0.035 + rnd() * 0.07})`;
      g.fillText(skyGlyphs[Math.floor(rnd() * skyGlyphs.length)], x, y);
    }
  }

  /* ---------- view ---------- */
  let W = 0, H = 0, DPR = 1, scale = 1, cx = 0, cy = 0, titleSize = 100, mobile = false, roll = 0;
  function resize() {
    const r = hero.getBoundingClientRect();
    W = r.width; H = r.height;
    DPR = Math.min(2, devicePixelRatio || 1);
    cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR);
    cv.style.width = W + "px"; cv.style.height = H + "px";
    mobile = W < 700;
    roll = W / H < 0.9 ? Math.PI / 2 : 0;      // stand the figure up on portrait screens
    N = mobile ? 320 : 420;
    scale = roll ? Math.min(H * 0.25, W * 0.6) : Math.min(W * 0.37, H * 0.56);
    cx = W / 2; cy = H * (roll ? 0.37 : 0.43);
    titleSize = Math.min(W * (roll ? 0.2 : 0.145), H * 0.2);
    paintSky(W, H, DPR);
  }

  const D = 3.4;
  let phase = 0.62, yaw = 0, pitch = 0.6, tYaw = 0, tPitch = 0;
  const p = [0, 0, 0];
  const pts = [];
  function project(x, y, z, cyw, syw, cp, sp, out) {
    if (roll) { const t = x; x = -y; y = t; }
    const y1 = y * cp - z * sp, z1 = y * sp + z * cp;
    const x2 = x * cyw + z1 * syw, z2 = -x * syw + z1 * cyw;
    const k = D / (D + z2);
    out.x = cx + x2 * scale * k; out.y = cy + y1 * scale * k; out.z = z2; out.k = k;
    return out;
  }

  // light comes from the upper left; each short segment is stroked with a gradient across the tube
  const LX = -0.55, LY = -0.84;
  const rim = (t) => `rgb(${Math.round(8 + 52 * t)},${Math.round(18 + 150 * t)},${Math.round(14 + 104 * t)})`;
  function strokeRun(run) {
    for (const i of run) {
      const a = pts[i - 1], b = pts[i];
      let dx = b.x - a.x, dy = b.y - a.y; const len = Math.hypot(dx, dy) || 1; dx /= len; dy /= len;
      const nx = -dy, ny = dx;                       // fixed side: shading varies smoothly along the body
      const sL = nx * LX + ny * LY;                  // -1..1, how much this side faces the light
      const c = 0.5 + 0.24 * sL;
      const r = R * scale * b.k * radiusAt(i / N);
      const mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
      const g = ctx.createLinearGradient(mx - nx * r, my - ny * r, mx + nx * r, my + ny * r);
      g.addColorStop(0, rim(0.25 + 0.5 * Math.max(0, sL)));
      g.addColorStop(0.07, "#050c0a");
      g.addColorStop(c - 0.24, "#0a1813");
      g.addColorStop(c - 0.1, "#1d3a31");
      g.addColorStop(c - 0.03, "#5d8c7c");
      g.addColorStop(c, "#b9e9d4");
      g.addColorStop(c + 0.04, "#4b7468");
      g.addColorStop(c + 0.15, "#14271f");
      g.addColorStop(0.93, "#081410");
      g.addColorStop(1, rim(0.25 + 0.5 * Math.max(0, -sL)));
      ctx.strokeStyle = g; ctx.lineWidth = r * 2;
      ctx.beginPath();
      ctx.moveTo(a.x - dx * 0.7, a.y - dy * 0.7);
      ctx.lineTo(b.x + dx * 0.7, b.y + dy * 0.7);
      ctx.stroke();
    }
  }

  function drawChar(c, i) {
    const q = pts[i], a = pts[i - 1], b = pts[i + 1];
    const ang = Math.atan2(a.y - b.y, a.x - b.x);
    const fs = R * scale * q.k * 1.02;
    const fade = Math.max(0.4, Math.min(1, 0.95 - q.z * 0.8));
    ctx.save();
    ctx.translate(q.x, q.y); ctx.rotate(ang);
    ctx.font = `italic 400 ${fs}px Newsreader, Georgia, serif`;
    ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.fillStyle = `rgba(90,255,160,${0.95 * fade})`;
    if (!mobile) { ctx.shadowColor = "rgba(60,240,138,.95)"; ctx.shadowBlur = 8 * q.k; }
    ctx.fillText(c.ch, 0, 0);
    ctx.restore();
  }

  const SKULL = new Path2D("M-1.7 .84 C-.9 .95 -.3 1.2 -.2 1.25 C.2 1.5 .9 1.8 1.75 1.6 C2.5 1.4 3.05 .9 3.2 .5 C3.28 .3 3.18 .17 2.95 .2 L1.15 .06 C.4 -.08 -.4 -.24 -1.7 -.3 Z");
  const JAW = new Path2D("M-1.7 -.3 C-.3 -.26 .5 -.16 1.15 -.06 L2.75 -.74 C2.87 -.84 2.77 -1.0 2.5 -1.05 C1.6 -1.3 .2 -1.32 -.4 -1.1 C-.9 -.96 -1.3 -.88 -1.7 -.84 Z");
  function drawHead(h, fx, fy, k) {
    const r = R * scale * k * 1.18;
    const ux = fy, uy = -fx;                   // profile "up": a fixed side, so the head never flips
    ctx.save();
    ctx.transform(fx, fy, ux, uy, h.x, h.y);
    ctx.scale(r, r);
    // throat, swallowing the tail tip
    ctx.fillStyle = "#010302";
    ctx.beginPath(); ctx.moveTo(.6, .08); ctx.lineTo(1.9, .14); ctx.lineTo(1.8, -.5); ctx.lineTo(.6, -.14); ctx.fill();
    let g = ctx.createLinearGradient(0, 1.6, 0, -.3);
    g.addColorStop(0, "#6f9e8e"); g.addColorStop(0.08, "#2c5045"); g.addColorStop(0.4, "#12271f"); g.addColorStop(1, "#050c0a");
    ctx.fillStyle = g; ctx.fill(SKULL);
    g = ctx.createLinearGradient(0, -.06, 0, -1.3);
    g.addColorStop(0, "#14271f"); g.addColorStop(0.6, "#081410"); g.addColorStop(1, "#030806");
    ctx.fillStyle = g; ctx.fill(JAW);
    ctx.lineWidth = .06; ctx.strokeStyle = "rgba(90,230,165,.42)"; ctx.stroke(SKULL); ctx.stroke(JAW);
    // crown gloss
    ctx.beginPath(); ctx.ellipse(1.15, 1.42, 1.0, .12, -.1, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(220,255,240,.45)"; ctx.fill();
    // lip line, brow, cheek scales
    ctx.strokeStyle = "rgba(0,0,0,.5)"; ctx.lineWidth = .05;
    ctx.beginPath(); ctx.moveTo(-.9, -.62); ctx.quadraticCurveTo(1, -.7, 2.5, -.82); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(1.4, 1.12); ctx.quadraticCurveTo(1.95, 1.22, 2.45, 1.0); ctx.stroke();
    // eye
    ctx.beginPath(); ctx.arc(1.95, .78, .3, 0, Math.PI * 2); ctx.fillStyle = "#010302"; ctx.fill();
    ctx.lineWidth = .07; ctx.strokeStyle = "rgba(60,240,138,1)";
    ctx.shadowColor = "rgba(60,240,138,1)"; ctx.shadowBlur = 14;
    ctx.stroke(); ctx.shadowBlur = 0;
    ctx.beginPath(); ctx.ellipse(1.95, .78, .06, .22, 0, 0, Math.PI * 2); ctx.fillStyle = "rgba(60,240,138,.85)"; ctx.fill();
    ctx.beginPath(); ctx.arc(1.85, .9, .07, 0, Math.PI * 2); ctx.fillStyle = "#fff"; ctx.fill();
    // nostril
    ctx.beginPath(); ctx.ellipse(2.88, .52, .09, .045, .4, 0, Math.PI * 2); ctx.fillStyle = "#000"; ctx.fill();
    ctx.restore();
  }

  function drawTitle() {
    ctx.save();
    ctx.font = `300 ${titleSize}px Newsreader, Georgia, serif`;
    if ("letterSpacing" in ctx) ctx.letterSpacing = `${-titleSize * 0.02}px`;
    ctx.textAlign = "center"; ctx.textBaseline = "middle";
    const g = ctx.createLinearGradient(0, cy - titleSize / 2, 0, cy + titleSize / 2);
    g.addColorStop(0, "#f6f1e5"); g.addColorStop(1, "#c9d6cc");
    ctx.fillStyle = g;
    ctx.shadowColor = "rgba(0,0,0,.65)"; ctx.shadowBlur = 30;
    ctx.fillText("Ouroboros", cx, cy + titleSize * 0.04);
    ctx.restore();
  }

  const RUN = 10;
  function frame(dt) {
    phase = (phase + dt / 28000) % 1;
    yaw += (tYaw + Math.sin(performance.now() / 5200) * 0.26 - yaw) * 0.04;
    pitch += (0.6 + tPitch - pitch) * 0.04;
    const cyw = Math.cos(yaw), syw = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);

    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.drawImage(sky, 0, 0);
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    ctx.lineCap = "butt";

    while (pts.length < N + 1) pts.push({ x: 0, y: 0, z: 0, k: 1 });
    const span = 1 - GAP;
    for (let i = 0; i <= N; i++) {
      at(phase - (i / N) * span, p);
      project(p[0], p[1], p[2], cyw, syw, cp, sp, pts[i]);
    }
    // runs of consecutive segments, sorted back to front
    const runs = [];
    for (let s = 1; s <= N; s += RUN) {
      const run = []; let z = 0;
      for (let i = s; i < Math.min(N + 1, s + RUN); i++) { run.push(i); z += pts[i].z; }
      runs.push({ run, z: z / run.length, zmin: Math.min(...run.map((i) => pts[i].z)) });
    }
    const h = pts[0], nb = pts[3];
    let fx = h.x - nb.x, fy = h.y - nb.y; const fl = Math.hypot(fx, fy) || 1; fx /= fl; fy /= fl;
    const headItem = { head: true, z: h.z - R * 2 };
    const charItems = [];
    for (const c of chars) {
      const i = Math.round(c.v * N);
      if (i < 3 || i >= N - 2 || radiusAt(c.v) < 0.62) continue;
      charItems.push({ c, i, z: pts[i].z });
    }
    // a glyph is hidden when a clearly nearer part of the body covers it
    const hidden = (it) => {
      const q = pts[it.i];
      for (let j = 1; j <= N; j += 2) {
        const o = pts[j];
        if (o.z > q.z - R * 2.5) continue;
        const rr = R * scale * o.k * radiusAt(j / N);
        if (Math.abs(o.x - q.x) < rr && Math.hypot(o.x - q.x, o.y - q.y) < rr) return true;
      }
      return false;
    };
    const layer = (far) => {
      const items = runs.filter((r) => (r.z > 0) === far);
      if ((headItem.z > 0) === far) items.push(headItem);
      items.sort((a, b) => b.z - a.z);
      for (const it of items) {
        if (it.head) drawHead(h, fx, fy, h.k);
        else strokeRun(it.run);
      }
      for (const it of charItems) if ((it.z > 0) === far && !hidden(it)) drawChar(it.c, it.i);
    };
    layer(true);
    drawTitle();
    layer(false);
  }

  /* ---------- interaction & loop ---------- */
  hero.addEventListener("pointermove", (e) => {
    const r = hero.getBoundingClientRect();
    tYaw = ((e.clientX - r.left) / r.width - 0.5) * 0.7;
    tPitch = ((e.clientY - r.top) / r.height - 0.5) * 0.35;
  });
  hero.addEventListener("pointerleave", () => { tYaw = 0; tPitch = 0; });

  let visible = true, last = performance.now(), raf = 0;
  const loop = (now) => {
    const dt = Math.min(50, now - last); last = now;
    if (visible) frame(dt);
    raf = requestAnimationFrame(loop);
  };
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(hero);
  addEventListener("resize", () => { resize(); if (reduced) frame(0); });
  resize();
  const start = () => {
    paintSky(W, H, DPR);
    if (reduced) { yaw = -0.12; frame(0); return; }
    cancelAnimationFrame(raf); last = performance.now(); raf = requestAnimationFrame(loop);
  };
  frame(0);
  (document.fonts && document.fonts.load ? Promise.all([
    document.fonts.load("300 100px Newsreader"), document.fonts.load("italic 400 20px Newsreader"),
  ]) : Promise.resolve()).then(start, start);
})();
