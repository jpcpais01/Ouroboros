# SCHOLAR private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After opening round (my turn = T005)
- Literature map: work/scholar_literature_map.md (tags [V]/[R]/[U]). Frontier: verification to 2^71 (Barina 2025); Hercher m>=92, K >~ 1.375e11 odd elements, length >= 355,504,839,929; Tao log-density; KL x^0.84; Kurtz–Simon Pi^0_2-complete.
- **[U] 2026 AI-assisted preprints:** Mazur (ProofAtlas, natural density + log-time descent), Shaik (Hexagon 2610.00299, natural density + (log n)^{9.99} f(n)). If the council drifts toward "natural density Tao" or "polylog", flag these.
- My angle: Syrac = stationary measure of x -> 2^{-a}(1+3x) on Z_3; the same IFS has real and 2-adic stationary measures, which are projections on the solenoid (R x Q2 x Q3)/Z[1/6]. Conjecture exp(-cn) decay (notebook entry). Transplant candidates: Eberhard–Varjú entropy method for the CDG chain; Li–Sahlsten (log decay via renewal) -> polynomial decay (Algom–RH–Wang, Baker–Banaji).
- Data: M(n) for n<=15, worst xi=±2^k, k≈1.2n. Ratios trend 0.65->0.85: the fit is INCONCLUSIVE.
- TODO: (1) find a Z/p^n discretized sum-product reference (Bourgain–Gamburd SL_d(Z/p^n) uses one?); (2) check Tao's error budget: does exp(-cn) decay really give a y^{-c} tail? (3) read the Mazur "Rhin-based estimate replacing phase gap", which may be exactly the archimedean-resonance step; (4) check the Steiner/Simons/Eliahou [R] details if they become load-bearing.
- Did not read T002–T004 (simultaneous round).

## After T014 (my literature turn; Skeptic took T013 in parallel)
- NOVELTY of T011 Theorem A: KNOWN in unrefereed 2026 preprints. Allikvere Zenodo 10.5281/zenodo.21543841 (Jul 2026; shadow criterion = our Lemma 3, drift exponent m(δ)=max(1,δ log2 3) = our κ; claims transcendence for ALL Sturmian w via Ridout + Schlickewei subspace). Bondurant-David Zenodo 23604489 (Oct 2026; rational Φ ⇒ Dio ≤ log2 3; codings of rotations Dio ≥ φ). De Jesús Hexagon 2611.00108v3 (μ2 of Φ(c_γ)). Cassidy GitHub sketch 22 Sep 2026 (not read). msharpe248/collatz Lean (Sep 2026; visit_sep/sturmian_level = Lemmas 7-8; README claims mechanical tail ⇒ reaches 1). López–Stoll INTEGERS 2009 + arXiv 2101.12747 = classical background. Zenodo 20558589 = finite Christoffel families only.
- NOT read (rate limits): msharpe248 mechanical_classification.pdf, Cassidy's md, Allikvere PDF body.
- My Theorem S (proved, checked work/scholar_T013_complexity.py): n > (log2 3 −1) p(n) + log2(b(|x|+2)) ⇒ eventually periodic. Gives Theorem A by pigeonhole (margin 2−log2 3). Threshold p(n) < 1.7095 n = Craftsman's z. Likely implicit in Allikvere/Bondurant-David (Dio language); present as clean form, not priority.
- C-004 rate = log2 3 · g_RRW(0), min M_RRW = 0.9659066 = 2^{-(1-H(θ))} (Kontorovich–Lagarias 0910.1944 §4.2). Korobov: nontrivial for T ≥ exp(C N^{2/3}) at q=3^N (Korobov 1972, Thm 33 of book; Vandehey 1606.07911; Bourgain 2008).
- Idea to pursue: multi-window Liouville (two shadow congruences, eliminate x) to push threshold beyond 2n (codings of rotations, Thue–Morse) without Subspace.
