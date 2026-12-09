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

## After T019 (literature: BK confirmation + novelty)
- BK (Trans AMS 371 (2019) 3281-3308, doi 10.1090/tran/7378) read via fetch: r(n,x), rep=liminf r/n (Def 3.2), Thm 3.3 (unbounded PQ => rep=1), Thm 3.4 (rep <= sqrt10-3/2; equality => slope [0;a1..aK,(2,1,1)]; §7 iff ADDS word-structure condition s'=W_k M_{k-1} M_k M~_k..., only example slope (sqrt10-2)/3 intercept 1/3), Thm 3.6 quasi-Sturmian same bound, Thm 4.5 mu = rep/(rep-1), Lemma 10.3 rep = dio/(dio-1). Skeptic T016/Heretic T017 usage correct.
- Ohnaka-Watanabe 2003.10721: gap ((48+sqrt10)/31, rmax); intercept dependence of rep "not yet known". Sim 2106.11628: min over intercepts of rep = liminf [1;1+a_k,a_{k-1},...,a_1] for bounded PQ.
- REFUTED Heretic [K3]: d=7 word slope [0;1,10,(2,1,1)] intercept 13/20 has min r(n)/n = 1.40648 at n=32973 (window (5000,20000) missed dips). work/scholar_T019_rep_range.py/.out. d=7 failure = believed only.
- Novelty: S-dio KNOWN (Bondurant-David; msharpe248 Lean prefix_power with 1+delta log2 3). A_5 apparently new (= S-dio + BK). H2 partially (A=inf is BK 3.3; msharpe PQ threshold for 3x+1). H4 apparently new for Collatz. Theorem U partially (Tao §6 first-passage device; Tao remarks Prop 1.17 could be improved).
- New refs: Fernández–Ibáñez arXiv 2607.24844 (Christoffel words extremal for Collatz cycles; no Diophantine exponents); Nguyen arXiv 2605.30606 refined Diophantine exponent (Rdio, near-repetitions).
- Key point made: Subspace/Roth give "in K or transcendental" — useless for excluding rational x. Beyond mu* need elimination of x between windows (|r_W - r_W'|_2 small).
- Still unread: Zenodo PDF/TeX bodies (binary/403/robots).

## Stand-behind round (my turn appended as T031; text says "T027" by mistake = T031)
- Verdict STAND WITH CHANGES. CS two-place prior art: Adamczewski–Bugeaud–Luca Acta Arith 135 (2008) 1-18 (Thm 1, Cor 2: real+p-adic stammering series both algebraic => rational). Also AB "Real and p-adic expansions involving symmetric patterns" (venue unverified).
- p-adic Mahler in print: T.-Q. Wang Acta Math Sinica 22 (2006) 187-194; Wang–Xu Adv Math (China) 35 (2006) 463-475; Bugeaud–Yao preprint Thm 3.1 (b=p^w). Hypotheses for general alpha NOT read.
- BK §7 has TWO extremal examples (s' slope [0;(2,1,1)] int 1/3; Cassaigne c slope [0;2,(1,2,1)], tau(c)=s'). My T019 "only one example" was wrong.
- dio(TM)=5/3 not found in BKS (Acta Arith 149 (2011) 181-199); lower bound from Adamczewski–Cassaigne Compositio 142 (2006) Thm 6.1 proof; my scan: max n/(s+P)=2/3 over all windows up to 2^17 (work/scholar_T027_tm_dio.out).
- Ohnaka is Suzue (S.), Moscow J Comb Number Th 10 (2021) 203-234. Fernández–Ibáñez title verified. Stephan arXiv 2609.19007 (3/2 word, ledger 1.7095) [U].
- arxiv.org direct curl blocked by proxy (403); WebFetch works.
