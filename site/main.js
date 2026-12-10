(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const SVGNS = "http://www.w3.org/2000/svg";

  /* ---------------- nav ---------------- */
  const nav = $(".nav");
  const onScrollNav = () => nav.classList.toggle("scrolled", scrollY > 30);
  addEventListener("scroll", onScrollNav, { passive: true });
  onScrollNav();
  const links = $$(".nav nav a");
  const spy = new IntersectionObserver((es) => {
    es.forEach((e) => {
      if (!e.isIntersecting) return;
      links.forEach((a) => a.classList.toggle("active", a.getAttribute("href") === "#" + e.target.id));
    });
  }, { rootMargin: "-45% 0px -50% 0px" });
  const darkSecs = $$(".council, .gallery");
  const onDark = () => nav.classList.toggle("on-dark", darkSecs.some((el) => { const r = el.getBoundingClientRect(); return r.top <= 30 && r.bottom >= 30; }));
  addEventListener("scroll", onDark, { passive: true });
  onDark();
  ["council", "loop", "results", "gallery", "now"].forEach((id) => { const el = document.getElementById(id); if (el) spy.observe(el); });

  /* ---------------- reveal ---------------- */
  const rev = new IntersectionObserver((es) => {
    es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); rev.unobserve(e.target); } });
  }, { threshold: 0.2 });
  $$(".reveal").forEach((el) => rev.observe(el));

  /* ---------------- hero lemniscate ribbon ---------------- */
  const thueMorse = (n) => { let s = ""; for (let i = 0; i < n; i++) { let c = 0, x = i; while (x) { c ^= x & 1; x >>= 1; } s += c; } return s; };
  (function ribbon() {
    const a = 520, pts = [];
    const N = 720;
    for (let i = 0; i <= N * 2; i++) {
      const t = (i / N) * Math.PI * 2;
      const den = 1 + Math.sin(t) ** 2;
      pts.push([(a * Math.cos(t)) / den, (a * 1.25 * Math.sin(t) * Math.cos(t)) / den]);
    }
    const d = "M" + pts.slice(0, N + 1).map((p) => p[0].toFixed(1) + " " + p[1].toFixed(1)).join("L");
    $("#lem").setAttribute("d", d);
    $("#lem-line").setAttribute("d", d);
    const L = $("#lem").getTotalLength();
    const chunk = thueMorse(32) + "  ·  Φ(v) ∉ ℚ  ·  proven · checked · believed · hoped  ·  ";
    let text = "";
    while ((text + chunk).length * 11.4 < L) text += chunk;
    const tps = [$("#lem-tp"), $("#lem-tp2")];
    tps.forEach((tp) => { tp.textContent = text; tp.setAttribute("textLength", L.toFixed(1)); tp.setAttribute("lengthAdjust", "spacing"); });
    tps[1].setAttribute("startOffset", (-L).toFixed(1));
    if (reduced) return;
    let off = 0, last = performance.now(), visible = true;
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe($(".hero"));
    const tick = (now) => {
      const dt = Math.min(64, now - last); last = now;
      if (visible) {
        off = (off + dt * 0.03) % L;
        tps[0].setAttribute("startOffset", off.toFixed(1));
        tps[1].setAttribute("startOffset", (off - L).toFixed(1));
      }
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  })();

  /* ---------------- council round table ---------------- */
  const members = [
    { g: "≅", n: "The Visionary", gist: "Sees the shape of things before their details and hears the echo of one field in another. Would rather offer ten conjectures of which one is true than one cautious remark.", kin: "asks: what is this really about?" },
    { g: "∮", n: "The Intuitionist", gist: "Thinks in pictures and meaning. Stays with a single object until its inner life is visible, then predicts from understanding.", kin: "kin: Riemann · Faraday · Thurston · Feynman · Grothendieck" },
    { g: "¬", n: "The Heretic", gist: "Attacks from the angle nobody is watching. When everyone assumes yes, tries seriously to prove no. The council's insurance against groupthink.", kin: "kin: Galois · Cantor · Gödel · Bolyai · Boltzmann" },
    { g: "Σ", n: "The Craftsman", gist: "Loves the actual calculation. An idea is not real until it produces a number, a formula or an explicit object, and no page of algebra goes unchecked.", kin: "kin: Euler · Gauss · Feynman" },
    { g: "§", n: "The Scholar", gist: "The council's memory of everything already known. Treats the literature as an arsenal, not an authority, and checks whether each result is new.", kin: "asks: has this been done? who came closest?" },
    { g: "ε", n: "The Skeptic", gist: "Reads every proof slowly, line by line, hunting the hidden assumption. Never says only “wrong”: says where it breaks, why, and how to mend it.", kin: "asks: does this really follow?" },
    { g: "⊢", n: "The Architect", gist: "Holds the whole argument in mind: what is established, which beam is missing. Reasons backwards from the goal, and writes the final text.", kin: "asks: which step is still missing?" },
  ];
  const table = $("#table"), panel = $("#seat-panel");
  const R = 232 / 600 * 100;
  const poly = [];
  const seats = members.map((m, i) => {
    const ang = -Math.PI / 2 + (i / members.length) * Math.PI * 2;
    const x = 50 + R * Math.cos(ang), y = 50 + R * Math.sin(ang);
    poly.push(`${(x * 6).toFixed(1)},${(y * 6).toFixed(1)}`);
    const b = document.createElement("button");
    b.className = "seat"; b.type = "button";
    b.setAttribute("role", "tab"); b.setAttribute("aria-selected", "false");
    b.setAttribute("aria-label", m.n);
    b.style.left = x + "%"; b.style.top = y + "%";
    b.innerHTML = `<span aria-hidden="true">${m.g}</span><small>${m.n.replace("The ", "")}</small>`;
    b.addEventListener("click", () => { stopAuto(); select(i); });
    b.addEventListener("mouseenter", () => { if (matchMedia("(hover: hover)").matches) { stopAuto(); select(i); } });
    table.appendChild(b);
    return b;
  });
  $("#heptagon").setAttribute("points", poly.join(" "));
  let cur = -1;
  function select(i) {
    if (i === cur) return;
    cur = i;
    seats.forEach((s, j) => s.setAttribute("aria-selected", String(j === i)));
    const m = members[i];
    $("#p-glyph").textContent = m.g; $("#p-name").textContent = m.n;
    $("#p-gist").textContent = m.gist; $("#p-kin").textContent = m.kin;
    panel.classList.remove("swap"); void panel.offsetWidth; panel.classList.add("swap");
  }
  select(0);
  let auto = null, tableVisible = false;
  const startAuto = () => { if (!reduced && !auto) auto = setInterval(() => { if (tableVisible) select((cur + 1) % members.length); }, 4200); };
  const stopAuto = () => { clearInterval(auto); auto = "stopped"; };
  new IntersectionObserver(([e]) => { tableVisible = e.isIntersecting; }).observe(table);
  startAuto();
  table.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight" || e.key === "ArrowDown") { stopAuto(); select((cur + 1) % 7); seats[cur].focus(); e.preventDefault(); }
    if (e.key === "ArrowLeft" || e.key === "ArrowUp") { stopAuto(); select((cur + 6) % 7); seats[cur].focus(); e.preventDefault(); }
  });

  /* ---------------- the loop ---------------- */
  const stages = [
    ["The problem", "João chooses the problem and the moment. A session is research, not a demo: the brief asks for a decisive result, not a thin partial one."],
    ["Opening round", "All seven members theorize in parallel, before anyone has heard the others. Seven independent first ideas, no anchoring."],
    ["The conversation", "One shared transcript. Members speak in turn, address each other by name, go on breakouts to compute or search, and come back with results."],
    ["Recall round", "When a new result appears, everyone says whether they recall it or anything close. Then the Scholar runs a real literature search."],
    ["Audit", "A second member re-reads every proof line by line. Refutations say where, why and how to repair. Every claim gets its label."],
    ["Lean 4 + Mathlib", "The standing aim is a full machine-checked proof, with no sorry and standard axioms only. Where Lean is not yet reached, the write-up says so."],
    ["Write-up", "The Architect turns the conversation into a clean paper that all seven stand behind, with an honest status note on what is proven and what is new."],
    ["The painting", "The session ends with a picture in a new style, then the serpent bites its tail: the lessons feed the next session."],
  ];
  const loopList = $("#loop-list");
  stages.forEach(([t, p]) => { const li = document.createElement("li"); li.innerHTML = `<h3>${t}</h3><p>${p}</p>`; loopList.appendChild(li); });
  const nodesG = $("#loop-nodes"), CX = 260, RR = 200;
  const nodes = stages.map(([t], i) => {
    const a = -Math.PI / 2 + (i / stages.length) * Math.PI * 2;
    const x = CX + RR * Math.cos(a), y = CX + RR * Math.sin(a);
    const g = document.createElementNS(SVGNS, "g"); g.setAttribute("class", "loop-node");
    const c = document.createElementNS(SVGNS, "circle"); c.setAttribute("cx", x); c.setAttribute("cy", y); c.setAttribute("r", 6);
    const tx = document.createElementNS(SVGNS, "text");
    const lx = CX + (RR + 22) * Math.cos(a), ly = CX + (RR + 22) * Math.sin(a);
    tx.setAttribute("x", lx); tx.setAttribute("y", ly + 4);
    tx.setAttribute("text-anchor", Math.abs(Math.cos(a)) < 0.2 ? "middle" : Math.cos(a) > 0 ? "start" : "end");
    if (Math.abs(Math.cos(a)) < 0.2) tx.setAttribute("y", Math.sin(a) < 0 ? ly - 6 : ly + 16);
    tx.textContent = t;
    g.append(c, tx); nodesG.appendChild(g);
    return g;
  });
  const prog = $("#loop-progress"), head = $("#loop-head"), loopSec = $("#loop");
  const C = 2 * Math.PI * RR;
  prog.style.strokeDasharray = C;
  let stageIdx = -1;
  function setStage(i) {
    if (i === stageIdx) return; stageIdx = i;
    nodes.forEach((n, j) => { n.classList.toggle("done", j < i); n.classList.toggle("current", j === i); });
    $("#stage-num").textContent = String(i + 1).padStart(2, "0") + " / 08";
    $("#stage-title").textContent = stages[i][0];
    $("#stage-text").textContent = stages[i][1];
    const card = $("#stage-card"); card.classList.remove("swap"); void card.offsetWidth; card.classList.add("swap");
  }
  function onLoopScroll() {
    const r = loopSec.getBoundingClientRect();
    const span = loopSec.offsetHeight - innerHeight;
    const p = Math.min(1, Math.max(0, -r.top / (span || 1)));
    prog.style.strokeDashoffset = C * (1 - p);
    const a = -Math.PI / 2 + p * Math.PI * 2;
    head.setAttribute("cx", CX + RR * Math.cos(a)); head.setAttribute("cy", CX + RR * Math.sin(a));
    setStage(Math.min(stages.length - 1, Math.floor(p * stages.length)));
  }
  addEventListener("scroll", onLoopScroll, { passive: true });
  addEventListener("resize", onLoopScroll);
  onLoopScroll();

  /* ---------------- explorer ---------------- */
  const TM = thueMorse(64);
  const step = (x, d) => (x % 2n === 0n ? x / 2n : (d * x + 1n) / 2n);
  const parityWord = (n, d, len) => { let s = "", x = n; for (let i = 0; i < len; i++) { s += x % 2n === 0n ? "0" : "1"; x = step(x, d); } return s; };
  function smallestMatching(bits, d) {
    let r = 0n;
    for (let j = 0; j < bits.length; j++) {
      const w = parityWord(r, d, j + 1);
      if (w[j] !== bits[j]) r += 1n << BigInt(j);
    }
    return r === 0n ? 1n << BigInt(bits.length) : r;
  }
  const log2 = (x) => { const s = x.toString(2); const head = Number.parseInt(s.slice(0, 20), 2); return s.length - Math.min(20, s.length) + Math.log2(head); };
  const fmt = (n) => n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, " ");
  const kIn = $("#ex-k"), dIn = $("#ex-d");
  const colorize = (s, k, dimFrom) => [...s].map((c, i) => `<span class="${i >= dimFrom ? "ghost" : c === "1" ? "one" : "zero"}">${c}</span>`).join("");
  function renderExplorer() {
    const k = +kIn.value, d = BigInt(dIn.value);
    $("#ex-kout").textContent = k;
    const n = smallestMatching(TM.slice(0, k), d);
    const total = Math.max(32, Math.min(64, k + 12));
    const pw = parityWord(n, d, total);
    $("#ex-tm").innerHTML = colorize(TM.slice(0, total), k, k);
    let firstMiss = pw.length;
    for (let i = k; i < pw.length; i++) if (pw[i] !== TM[i]) { firstMiss = i; break; }
    $("#ex-pw").innerHTML = [...pw].map((c, i) => `<span class="${i >= k ? "ghost" : c === "1" ? "one" : "zero"}"${i === firstMiss ? ' style="color:#ff8a65;text-shadow:none"' : ""}>${c}</span>`).join("");
    const short = n.toString().length > 10 ? "n" : fmt(n);
    $("#ex-n-short").textContent = short;
    $("#ex-n").textContent = fmt(n);
    $("#ex-digits").textContent = `${n.toString().length} digit${n.toString().length > 1 ? "s" : ""}` + (firstMiss < pw.length ? ` · breaks at step ${firstMiss + 1}` : "");
    // orbit bars
    const svg = $("#ex-orbit"); svg.innerHTML = "";
    const steps = Math.max(k, 8); let x = n; const vals = [];
    for (let i = 0; i < steps; i++) { vals.push([log2(x > 0n ? x : 1n), x % 2n === 1n]); x = step(x, d); }
    const mx = Math.max(...vals.map((v) => v[0])) || 1, w = 800 / steps;
    vals.forEach(([v, odd], i) => {
      const h = Math.max(2, (v / mx) * 150);
      const rct = document.createElementNS(SVGNS, "rect");
      rct.setAttribute("x", (i * w + w * 0.15).toFixed(2)); rct.setAttribute("width", (w * 0.7).toFixed(2));
      rct.setAttribute("y", (160 - h).toFixed(2)); rct.setAttribute("height", h.toFixed(2)); rct.setAttribute("rx", Math.min(3, w * 0.2));
      rct.setAttribute("fill", odd ? "#3cf08a" : "rgba(230,241,239,.22)");
      svg.appendChild(rct);
    });
  }
  kIn.addEventListener("input", renderExplorer);
  dIn.addEventListener("change", renderExplorer);
  renderExplorer();

  /* ---------------- lightbox ---------------- */
  const lb = $("#lightbox");
  $("#painting-btn").addEventListener("click", () => lb.showModal ? lb.showModal() : window.open("assets/painting-collatz.webp"));
  lb.addEventListener("click", (e) => { if (e.target === lb || e.target.tagName === "IMG") lb.close(); });
})();
