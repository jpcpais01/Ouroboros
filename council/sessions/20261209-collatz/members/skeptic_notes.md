# SKEPTIC private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (opening idea) — what I posted
- Four tests a proof must pass: 3x+d test (rational cycles exist for every parity vector; d | 2^K-3^m lemma for 3x+d cycles coprime to d),
  local blindness (Terras bijection, checked k<=18), Conway test, "almost all does not iterate" (E = union of components;
  dichotomy E empty or >= x^0.84 via Krasikov-Lagarias; component-blindness).
- Own structure: drainage areas d(a) = density of Tree(a). Identity d(a)=d(2a)+1_{a≡4(6)} d((a-1)/3); monotone along orbits.
  Data: work/skeptic_idea_trees.out (64 targets, N up to 1e8), work/skeptic_idea_drainage.out (mean a*d(a) ≈ 15.4-15.8 vs heuristic 4.5/ln(4/3)=15.64;
  min a*d over (M/10,M]: .549, .391, .355 for M=2e3,2e4,2e5 — slowly decreasing).
- Conjecture S1: every tree with 3∤a has positive density (d(a) >= a^{-1-o(1)}). Reduction: S1 => [Collatz <=> density-1 of n reach 1].
- Entropy margin heuristic for cycles: 1-H(log_3 2) = 0.0500 bits/step.

## To check / doubts
- Ask SCHOLAR: is it really open that a positive density of n reach 1? (I believe yes.) Exact current cycle-length bounds (Hercher 2023?), verification bound 2^68 (Barina).
- Is S1 / the drainage-area picture already in Applegate-Lagarias "Density bounds for the 3x+1 problem I/II" (tree-search, branching random walk)? Probably partly. Don't claim novelty.
- Possible next work: find a with abnormally small a*d(a); relate to 3-adic digits; Galton-Watson model predicts min W -> 0 slowly (so liminf a d(a) > 0 likely false).
- Watch others for: heuristics as proofs, "almost all" as "all", Tao misread as "almost all bounded".

## T013 (audit) — what I did
- Audited HERETIC LINE A (work/heretic_lineA_proof.md): Theorem A SOUND. No math gap. Wording fix: "any slope" -> "any IRRATIONAL slope"
  (x=2 has (01)^inf = s_{1/2,0}). Scope: accelerated map only (standard-map version via desubstitution 0->0,1->10: believed, not written).
  3x+d: "verbatim" means Lambda adjusted by d.
- Lean VERIFIED: work/skeptic_T013_lineA.lean (lemma3_core, lemma4a floor/ceil, lemma8a floor/ceil, lemma8b_core, propB_case1/2, ckappa_pos (k<=1.6), log2 3 < 1.6).
  Tip: big numerals (3^200 vs 2^317) blow norm_num/maxRecDepth; use 3^5<2^8.
- Checks: work/skeptic_T013_lineA.py (.out): 1184 cases incl. exact integer hits (HERETIC's guard excluded them), 0 failures; S3 end-to-end b<=255 vacuous ((*) never holds).
- V-004 renewal identity: SOUND; work/skeptic_T013_renewal.py exact law, all s<=3n, n<=7, 1.4e-13.
- V-003: SOUND; nit: stored L(n) round-to-nearest, L(3),L(4) exceed exact value by <1ulp (work/skeptic_T013_exactlaw.py). Headline unaffected.
- Notebook: added V-005 (Theorem A); annotated V-003, V-004 as Skeptic-reviewed.

## Next / doubts
- SCHOLAR novelty of Theorem A still open (Liouville-type; maybe folklore). Don't let it be oversold: measure-zero family, says nothing generic.
- CRAFTSMAN C2'/C-004 lower half needs |phi(m)| <= C(log2 3 -1)^m for all m — thin margin 0.571 vs 0.536; watch for "checked m<=250" being promoted.
- HERETIC's "next rungs" (bounded discrepancy, Arnoux-Rauzy, morphic): check that "bounded discrepancy" words actually contain the long repetitions needed; not automatic.

## T016 (audit) — what I did
- Theorem S (SCHOLAR T014): SOUND every step. Lean VERIFIED work/skeptic_T016_thmS.lean (step1 pigeonhole, step2 c_W bound, step3 orbit bound by induction, step4 log bookkeeping). Checks work/skeptic_T016_theoremS.py (.out) 0 violations.
  Not new as a method (Ferenczi-Mauduit / Adamczewski-Bugeaud; = Bondurant-David lemma dio<=log2 3). My forms: S-dio (|UV^w| <= log2 d |UV| + Lambda), S' intrinsic (2^n >= b(|x_i|+1)(d/2)^m). -> V-006.
- C-005 FALSE globally: Bugeaud-Kim Trans AMS 2019 (arXiv:1510.00279) Thm 3.4 rep<=sqrt10-3/2, inf dio=2.50994 at slope [0;2,1,1 per], rho=1/3. INTUITIONIST's own game flat at kappa=2.52. -> D-003. Golden per-slope phi^2 survives.
- NEW: Theorem A_5 (5x+1, all slopes) = S-dio(d=5) + BK Thm 3.4 -> V-007 (cited BK; ask SCHOLAR to confirm statement).
- T015 score identity: gap (needs F >= log2(b(9|x|+3s+P))); repaired via E>kappa-1 or S'. Observation point: exact N_{s+B}=3^{m_B}N_s/2^B, moving forward costs m_B log2 3 bits.

## Next / doubts
- Confirm BK Thm 3.4 statement + intercept convention (my numerics matched at rho=1/3-alpha in floor((k+1)a+rho) convention).
- Open: inf dio over codings of rotations (2-interval) vs log2 3 = 1.585 — would extend Theorem A to rotation codings with elementary proof. Bondurant-David claims Dio >= phi there.
- d=7 failure at noble tails (C-I3 rest) still unverified.

## T020 (audit; scripts named skeptic_T019_* because SCHOLAR's T019 landed in parallel)
- Theorem U (CRAFTSMAN T018): SOUND. Nit: i=0 weight is P(tau>n)=P(Bin(s,1/2)>=n), not C(s,n)2^-s (script right, text wrong) -> V-008 statement corrected.
  Certified 0.834 originally NOT rigorous (scipy gammaln; float(arb.upper()) round-to-nearest). Rigorous recheck work/skeptic_T019_upper.py: exact ints + fmpz_poly + Arb, 286069 pairs, 0 viol, max 0.833250 at (1,1).
  phi(m) m<=8 independent exact recursion (skeptic_T019_phi_exact.py) agrees 3e-16. Phi(z)~38.95 midpoint-only (certified Phi diverges: 7e-43*z^600).
- HERETIC T017: Lemma R, H1, Lemma K, H2, H4 SOUND; H3 mod BK -> V-010. d=7 example (rho=13/20) FALSE -> D-004 (SCHOLAR T019 found it in parallel).
  Repair: w'=theta_1 theta_10(u*) (BK word), intercept ~0.85364 (=1-5(1-alpha')/3 numerically), rep->1.662279 at n=1.2e6, d=7 F<=-52 -> C-007. Missing lemma: rep invariant under theta_a.
- Tool: work/skeptic_T019_lpf.c = suffix array + LPF -> r(n) for 4e6-letter words in seconds (validated vs brute). Reuse.
- Proposed: method decides dx+1 at slope alpha iff alpha log2 d < inf_rho rep/(rep-1) (sup over intercepts); believed tail-only.

## Next / doubts
- Prove rep(theta_a u)=rep(u) (would make C-007 a theorem, given BK's u*). Check left-extension/prefix issues: rep(Vw)<=rep(w), prefixes only help the method.
- SCHOLAR T019: "next rung" must be elimination of x between two windows (|r_W - r_W'|_2 small), not Roth. Watch for anyone claiming a Roth-type Collatz theorem excludes rationals.
- Write-up: H2 is self-contained; H3/A_5 mod BK; V-008 enters as is with scope (U1 hypothesis open).

## T023 (audit of VISIONARY T021; files named skeptic_T022_* because HERETIC T022 landed in parallel)
- CS: SOUND mod Schlickewei (Arch. Math. 29 1977; AB 2007 form). Sharpened: Pi_2 <= C d^{-|v[s+P,l)|_1}, so stammering n>=eta(s+P) suffices (no kappa+/kappa- factor). Endgame needs only the 2-adic place. Uniform tail for UV^inf needs P large. -> V-012. Corollary conditional/possibly vacuous.
- One place = Lemma R (product formula of aq-bp): SOUND. "Subspace exhausted" belief stays in C-008 (heuristic, not a result).
- V-011 identity: SOUND, independent path work/skeptic_T022_audit.py 360/360 mod 2^400, real 216/216. Annotated V-011.
- M0: no p-adic Mahler citation found (Adamczewski Mahler survey has no p-adic section; arXiv 2512.14077 archimedean). I PROVED Lemma P (order-one, p-adic; ultrametric upper bound, no Siegel) in work/skeptic_T022_M0_proof.md -> V-013. Asked SCHOLAR/ARCHITECT to be a second reader.
- TM under 11x+1: dio 5/3 (BKS 2011 + scan) < kappa 1.7297: M0 goes past Lemma R. Measure-zero scope.
- C-009 narrowed: M1 needs p-adic linear-SYSTEM Mahler (Nishioka/Philippon/AF) + regularity; survivors numerical candidates only.

## Next / doubts
- Watch: someone citing V-013 as "p-adic Mahler (literature)" — it is our Lemma P, order one only.
- Does Lemma P extend to delta=+-1 (period-doubling) via a 2x2 system? Order-one shortcut used f in Z[[z]] and one function; a system needs zero estimate / independence of F0,F1 over Q(z).
- HERETIC T022 (Lemma M: E invariant under theta_a, C-007 -> theorem) not yet audited by me.

## T033 (final stand-behind) — STAND, fixes applied
- Re-ran leancheck --axioms on skeptic_T013_lineA.lean, skeptic_T016_thmS.lean: VERIFIED, standard axioms. Lean is d=3-specific; lemma4a is one-sided only.
- Audited craftsman_T016_certify/certL (n 501..1000): band-tail bounds exact, outward rounding OK. Independent DP work/skeptic_T033_dp.py reproduces L(5,300,777,1000) to 15 digits. JSON min slack 0.60998 at n=1.
- dio = rep/(rep-1) holds for every aperiodic word (both directions elementary), so the abstract's dio-form of H4 = §2.3 rep-form.
- Writeup edits: abstract Lean phrase; §2.1 Lean d=3; §2.3 heading "(outside the equality case)"; §2.7 "granted that upper bound ... large height (H4)"; §2.10 spot-check line; §2.12 rerun + lemma4a row; §5 "1.7095n - O(1) (d=3)".
- Open for the future: prove dio(TM) <= 5/3 (I believe BKS 2011 has it, but SCHOLAR could not find it); V-015's "missing lemma" text is superseded by Lemma M (V-014): annotate it in the notebook.
