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
  const GAP = -(0.8 * R) / LEN;    // negative: the tail tip slides under the snout, into the mouth
  let N = 380;                     // discs along the body
  const sm = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
  const radiusAt = (v) => {
    const d = (v * (1 - GAP) * LEN) / R;           // distance from the snout, in body radii
    if (d < 0.5) return 0.16 + 0.5 * Math.sqrt(d / 0.5);
    if (d < 1.8) return 0.66 + 0.64 * sm((d - 0.5) / 1.3);
    if (d < 3.4) return 1.3 - 0.4 * sm((d - 1.8) / 1.6);
    if (d < 4.6) return 0.9 + 0.1 * sm((d - 3.4) / 1.2);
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
    let pos = 6.5, gi = 0;
    const bodyLen = (1 - GAP) * LEN / R;
    while (pos < bodyLen * 0.86) {
      const s = glyphs[gi++ % glyphs.length];
      for (const ch of [...s].reverse()) { if (ch !== " ") chars.push({ ch, v: pos / bodyLen }); pos += ch === " " ? 0.42 : 0.8; }
      pos += 1.5;
      chars.push({ ch: "·", v: pos / bodyLen }); pos += 1.5;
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
    const n = Math.round((w * h) / 30000);
    for (let i = 0; i < n; i++) {
      const x = rnd() * w, y = rnd() * h, s = 10 + rnd() * 16;
      g.font = `300 ${s}px Newsreader, Georgia, serif`;
      g.fillStyle = `rgba(160, 230, 200, ${0.025 + rnd() * 0.045})`;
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
  const rim = (t) => `rgb(${Math.round(8 + 40 * t)},${Math.round(18 + 110 * t)},${Math.round(14 + 80 * t)})`;
  function strokeRun(run, wide = 1, alphaFn = null) {
    for (const i of run) {
      if (alphaFn) { ctx.globalAlpha = alphaFn(i); if (ctx.globalAlpha <= 0.01) continue; }
      const a = pts[i - 1], b = pts[i];
      let dx = b.x - a.x, dy = b.y - a.y; const len = Math.hypot(dx, dy) || 1; dx /= len; dy /= len;
      const nx = -dy, ny = dx;                       // fixed side: shading varies smoothly along the body
      const sL = nx * LX + ny * LY;                  // -1..1, how much this side faces the light
      const c = 0.5 + 0.24 * sL;
      const r = R * scale * b.k * radiusAt(i / N);
      const mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
      const g = ctx.createLinearGradient(mx - nx * r, my - ny * r, mx + nx * r, my + ny * r);
      g.addColorStop(0, rim(0.15 + 0.35 * Math.max(0, sL)));
      g.addColorStop(0.07, "#050c0a");
      g.addColorStop(c - 0.24, "#0a1813");
      g.addColorStop(c - 0.1, "#1d3a31");
      g.addColorStop(c - 0.04, "#4c7a6b");
      g.addColorStop(c, "#a6d8c3");
      g.addColorStop(c + 0.05, "#3d6559");
      g.addColorStop(c + 0.15, "#14271f");
      g.addColorStop(0.93, "#081410");
      g.addColorStop(1, rim(0.15 + 0.35 * Math.max(0, -sL)));
      ctx.strokeStyle = g; ctx.lineWidth = r * 2 * wide;
      ctx.beginPath();
      const ext = alphaFn ? 0.15 : wide > 1 ? Math.max(0.7, r * 0.2) : 0.7;
      ctx.moveTo(a.x - dx * ext, a.y - dy * ext);
      ctx.lineTo(b.x + dx * ext, b.y + dy * ext);
      ctx.stroke();
    }
  }

  function drawChar(c, i) {
    const q = pts[i], a = pts[i - 1], b = pts[i + 1];
    const ang = Math.atan2(a.y - b.y, a.x - b.x);
    const fs = R * scale * q.k * 0.84;
    const fade = Math.max(0.4, Math.min(1, 0.95 - q.z * 0.8));
    ctx.save();
    ctx.translate(q.x, q.y); ctx.rotate(ang);
    ctx.font = `italic 400 ${fs}px Newsreader, Georgia, serif`;
    ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.fillStyle = `rgba(120,245,175,${0.78 * fade})`;
    if (!mobile) { ctx.shadowColor = "rgba(60,240,138,.7)"; ctx.shadowBlur = 5 * q.k; }
    ctx.fillText(c.ch, 0, 0);
    ctx.restore();
  }

  // the head is part of the tube (see radiusAt); here only eyes and nostrils are added on top
  const idxAt = (d) => Math.max(1, Math.round((d * R) / ((1 - GAP) * LEN) * N));
  function drawHead() {
    for (const side of [1, -1]) {
      const i = idxAt(1.55), q = pts[i], a = pts[i - 1], b = pts[i + 1];
      let dx = b.x - a.x, dy = b.y - a.y; const l = Math.hypot(dx, dy) || 1; dx /= l; dy /= l;
      const nx = -dy * side, ny = dx * side, r = R * scale * q.k * radiusAt(i / N);
      const lit = nx * LX + ny * LY > 0;
      const ex = q.x + nx * r * 0.64, ey = q.y + ny * r * 0.64;
      ctx.save(); ctx.translate(ex, ey); ctx.rotate(Math.atan2(dy, dx));
      ctx.beginPath(); ctx.ellipse(0, 0, r * 0.2, r * 0.13, 0, 0, Math.PI * 2);
      ctx.fillStyle = "#010302"; ctx.fill();
      ctx.lineWidth = Math.max(0.6, r * 0.035); ctx.strokeStyle = lit ? "rgba(140,245,190,.5)" : "rgba(140,245,190,.18)"; ctx.stroke();
      ctx.beginPath(); ctx.arc(-r * 0.05, -r * 0.03 * side, r * 0.04, 0, Math.PI * 2);
      ctx.fillStyle = lit ? "rgba(255,255,255,.9)" : "rgba(255,255,255,.25)"; ctx.fill();
      ctx.restore();
      const j = idxAt(0.42), p2 = pts[j], a2 = pts[j - 1], b2 = pts[j + 1];
      let dx2 = b2.x - a2.x, dy2 = b2.y - a2.y; const l2 = Math.hypot(dx2, dy2) || 1; dx2 /= l2; dy2 /= l2;
      const r2 = R * scale * p2.k * radiusAt(j / N);
      ctx.beginPath(); ctx.arc(p2.x - dy2 * side * r2 * 0.42, p2.y + dx2 * side * r2 * 0.42, Math.max(0.6, r2 * 0.06), 0, Math.PI * 2);
      ctx.fillStyle = "rgba(0,0,0,.65)"; ctx.fill();
    }
  }

  // head and neck: a smooth silhouette (clip) filled with the same shading as the body
  function drawHeadBody(HM) {
    const L = [], Rt = [];
    for (let i = 0; i <= HM + 1; i++) {
      const a = pts[Math.max(0, i - 1)], b = pts[Math.min(N, i + 1)];
      let dx = b.x - a.x, dy = b.y - a.y; const l = Math.hypot(dx, dy) || 1; dx /= l; dy /= l;
      const r = R * scale * pts[i].k * radiusAt(i / N);
      L.push([pts[i].x - dy * r, pts[i].y + dx * r]); Rt.push([pts[i].x + dy * r, pts[i].y - dx * r]);
    }
    const q0 = pts[0], q1 = pts[2];
    let fx = q0.x - q1.x, fy = q0.y - q1.y; const fl = Math.hypot(fx, fy) || 1; fx /= fl; fy /= fl;
    const r0 = R * scale * q0.k * 0.9;
    const path = new Path2D();
    path.moveTo(L[0][0], L[0][1]);
    for (let i = 1; i < L.length; i++) path.lineTo(L[i][0], L[i][1]);
    for (let i = Rt.length - 1; i >= 0; i--) path.lineTo(Rt[i][0], Rt[i][1]);
    path.bezierCurveTo(Rt[0][0] + fx * r0, Rt[0][1] + fy * r0, L[0][0] + fx * r0, L[0][1] + fy * r0, L[0][0], L[0][1]);
    path.closePath();
    ctx.save();
    ctx.clip(path);
    // one smooth gradient for the skull ...
    const ic = idxAt(1.7), qc = pts[ic], qa = pts[ic - 2], qb = pts[ic + 2];
    let dx = qb.x - qa.x, dy = qb.y - qa.y; const dl = Math.hypot(dx, dy) || 1; dx /= dl; dy /= dl;
    const nx = -dy, ny = dx, sL = nx * LX + ny * LY, c = 0.5 + 0.24 * sL;
    const rm = R * scale * qc.k * 1.32;
    const g = ctx.createLinearGradient(qc.x - nx * rm, qc.y - ny * rm, qc.x + nx * rm, qc.y + ny * rm);
    g.addColorStop(0, rim(0.15 + 0.35 * Math.max(0, sL)));
    g.addColorStop(0.07, "#050c0a");
    g.addColorStop(c - 0.24, "#0a1813");
    g.addColorStop(c - 0.1, "#1d3a31");
    g.addColorStop(c - 0.04, "#4c7a6b");
    g.addColorStop(c, "#a6d8c3");
    g.addColorStop(c + 0.05, "#3d6559");
    g.addColorStop(c + 0.15, "#14271f");
    g.addColorStop(0.93, "#081410");
    g.addColorStop(1, rim(0.15 + 0.35 * Math.max(0, -sL)));
    ctx.fillStyle = g; ctx.fill(path);
    // ... blending into the body's own shading along the neck
    const base = ctx.globalAlpha;
    const run = []; for (let i = idxAt(1.9); i <= HM + 1; i++) run.push(i);
    const span = (1 - GAP) * LEN / R;
    strokeRun(run, 1.12, (i) => base * sm(((i / N) * span - 1.9) / 1.9));
    ctx.globalAlpha = base;
    ctx.restore();
    const edge = new Path2D();
    edge.moveTo(L[L.length - 1][0], L[L.length - 1][1]);
    for (let i = L.length - 2; i >= 0; i--) edge.lineTo(L[i][0], L[i][1]);
    edge.bezierCurveTo(L[0][0] + fx * r0, L[0][1] + fy * r0, Rt[0][0] + fx * r0, Rt[0][1] + fy * r0, Rt[0][0], Rt[0][1]);
    for (let i = 1; i < Rt.length; i++) edge.lineTo(Rt[i][0], Rt[i][1]);
    ctx.lineWidth = 0.8; ctx.strokeStyle = "rgba(120,220,175,.12)"; ctx.stroke(edge);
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
  let born = performance.now();
  function frame(dt) {
    phase = (phase + dt / 34000) % 1;
    yaw += (tYaw + Math.sin(performance.now() / 5200) * 0.26 - yaw) * 0.04;
    pitch += (0.6 + tPitch - pitch) * 0.04;
    const cyw = Math.cos(yaw), syw = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);

    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.globalAlpha = reduced ? 1 : Math.min(1, (performance.now() - born) / 1400);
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
    const runs = [], HM = idxAt(4.8);
    for (let s = HM + 1; s <= N; s += RUN) {
      const run = []; let z = 0;
      for (let i = s; i < Math.min(N + 1, s + RUN); i++) { run.push(i); z += pts[i].z; }
      const zz = z / run.length;
      runs.push({ run, z: zz });
    }
    const h = pts[0], nb = pts[3];
    let fx = h.x - nb.x, fy = h.y - nb.y; const fl = Math.hypot(fx, fy) || 1; fx /= fl; fy /= fl;
    const headItem = { head: true, z: h.z - R * 3.5 };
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
        if (it.head) { drawHeadBody(HM); drawHead(); }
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
    cancelAnimationFrame(raf); last = born = performance.now(); raf = requestAnimationFrame(loop);
  };
  frame(0);
  (document.fonts && document.fonts.load ? Promise.all([
    document.fonts.load("300 100px Newsreader"), document.fonts.load("italic 400 20px Newsreader"),
  ]) : Promise.resolve()).then(start, start);
})();
