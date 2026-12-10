{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const SVGNS = "http://www.w3.org/2000/svg";

  /* nav */
  const nav = $(".nav");
  const onScroll = () => nav.classList.toggle("scrolled", scrollY > 24);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (document.body.classList.contains("home")) {
    const links = $$('.nav nav a[href^="#"]');
    const spy = new IntersectionObserver((es) => {
      for (const e of es) if (e.isIntersecting) links.forEach((a) => a.classList.toggle("active", a.getAttribute("href") === "#" + e.target.id));
    }, { rootMargin: "-45% 0px -50% 0px" });
    ["about", "how"].forEach((id) => { const el = document.getElementById(id); if (el) spy.observe(el); });
  }

  /* research: table of contents follows the reader */
  const toc = $$(".rx-toc a");
  if (toc.length) {
    const targets = toc.map((a) => document.getElementById(a.getAttribute("href").slice(1))).filter(Boolean);
    const pick = () => {
      let cur = targets[0];
      for (const t of targets) if (t.getBoundingClientRect().top < innerHeight * 0.4) cur = t;
      toc.forEach((a) => a.classList.toggle("on", a.getAttribute("href") === "#" + cur.id));
    };
    addEventListener("scroll", pick, { passive: true }); pick();
  }

  /* council spines: one open by default, the hovered one takes over */
  const spines = $$(".spines li");
  if (spines.length) {
    spines[0].classList.add("open");
    spines.forEach((li) => li.addEventListener("mouseenter", () => spines.forEach((x) => x.classList.toggle("open", x === li))));
  }

  /* session loop: the arc travels around the ring, one step at a time */
  const steps = $$(".loop-steps li");
  if (steps.length) {
    const arc = $(".ring-arc"), nodes = $$(".ring-nodes circle"), num = $(".loop-n");
    let i = 0, timer;
    const show = (k) => {
      i = k;
      steps.forEach((s, j) => s.classList.toggle("on", j === k));
      nodes.forEach((n, j) => n.classList.toggle("on", j <= k));
      arc.style.strokeDasharray = (k * 25 + 0.001) + " 100";
      num.textContent = "0" + (k + 1);
    };
    const run = () => { clearInterval(timer); timer = setInterval(() => show((i + 1) % 4), 2800); };
    steps.forEach((s, j) => s.addEventListener("click", () => { show(j); run(); }));
    show(0);
    if (!matchMedia("(prefers-reduced-motion: reduce)").matches) run();
  }

  /* reveal on scroll */
  const rev = new IntersectionObserver((es) => {
    for (const e of es) if (e.isIntersecting) { e.target.classList.add("in"); rev.unobserve(e.target); }
  }, { threshold: 0.15 });
  $$(".reveal").forEach((el, i) => { el.style.transitionDelay = `${(i % 4) * 70}ms`; rev.observe(el); });

  /* lightbox */
  const lb = $("#lightbox");
  if (lb) {
    $$("[data-lightbox]").forEach((b) => b.addEventListener("click", () => {
      $("img", lb).src = b.dataset.lightbox; $("img", lb).alt = $("img", b)?.alt || "";
      lb.showModal ? lb.showModal() : null;
    }));
    lb.addEventListener("click", (e) => { if (e.target === lb || e.target.tagName === "IMG") lb.close(); });
  }

  /* explorer: smallest integer whose dx+1 parity word starts with k Thue–Morse bits */
  const kIn = $("#ex-k"), dIn = $("#ex-d");
  if (kIn && dIn) {
    const thueMorse = (n) => { let s = ""; for (let i = 0; i < n; i++) { let c = 0, x = i; while (x) { c ^= x & 1; x >>= 1; } s += c; } return s; };
    const TM = thueMorse(64);
    const step = (x, d) => (x % 2n === 0n ? x / 2n : (d * x + 1n) / 2n);
    const parityWord = (n, d, len) => { let s = "", x = n; for (let i = 0; i < len; i++) { s += x % 2n === 0n ? "0" : "1"; x = step(x, d); } return s; };
    const smallest = (bits, d) => {
      let r = 0n;
      for (let j = 0; j < bits.length; j++) if (parityWord(r, d, j + 1)[j] !== bits[j]) r += 1n << BigInt(j);
      return r === 0n ? 1n << BigInt(bits.length) : r;
    };
    const log2 = (x) => { const s = x.toString(2); return s.length - Math.min(20, s.length) + Math.log2(parseInt(s.slice(0, 20), 2)); };
    const fmt = (n) => n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, " ");
    const render = () => {
      const k = +kIn.value, d = BigInt(dIn.value);
      $("#ex-kout").textContent = k;
      const n = smallest(TM.slice(0, k), d);
      const total = Math.max(32, Math.min(64, k + 12));
      const pw = parityWord(n, d, total);
      let miss = pw.length;
      for (let i = k; i < pw.length; i++) if (pw[i] !== TM[i]) { miss = i; break; }
      const paint = (s, mark) => [...s].map((c, i) => `<span class="${i >= k ? (i === mark ? "miss" : "ghost") : c === "1" ? "one" : "zero"}">${c}</span>`).join("");
      $("#ex-tm").innerHTML = paint(TM.slice(0, total), -1);
      $("#ex-pw").innerHTML = paint(pw, miss);
      const digits = n.toString().length;
      $("#ex-n-short").textContent = digits > 10 ? "n" : fmt(n);
      $("#ex-n").textContent = fmt(n);
      $("#ex-digits").textContent = `${digits} digit${digits > 1 ? "s" : ""}` + (miss < pw.length ? ` · breaks at step ${miss + 1}` : "");
      const svg = $("#ex-orbit"); svg.innerHTML = "";
      const steps = Math.max(k, 8); let x = n; const vals = [];
      for (let i = 0; i < steps; i++) { vals.push([log2(x > 0n ? x : 1n), x % 2n === 1n]); x = step(x, d); }
      const mx = Math.max(...vals.map((v) => v[0])) || 1, w = 800 / steps;
      vals.forEach(([v, odd], i) => {
        const h = Math.max(3, (v / mx) * 150), r = document.createElementNS(SVGNS, "rect");
        r.setAttribute("x", (i * w + w * 0.3).toFixed(2)); r.setAttribute("width", (w * 0.4).toFixed(2));
        r.setAttribute("y", (160 - h).toFixed(2)); r.setAttribute("height", h.toFixed(2));
        r.setAttribute("fill", odd ? "#5ff0a0" : "rgba(233,236,228,.14)");
        svg.appendChild(r);
      });
    };
    kIn.addEventListener("input", render); dIn.addEventListener("change", render); render();
  }
}
