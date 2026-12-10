# SCHOLAR private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (opening idea round)
- Contributed: compact frontier map (fuller version in work/scholar_literature_map.md); Lemma 1 (G_1 = <a,b>·1 ∩ Z, a=2x, b=(2x-1)/3); Lemma 2 (Collatz iff d(G_1)=1 and every grand orbit has positive upper density).
- Transplant: Bourgain–Kontorovich thin-orbit circle method, with the Chung–Diaconis–Graham / Eberhard–Varjú mixing replacing the spectral gap (<a,b> is solvable, so no expanders); plus the HKRS reciprocity-obstruction lesson.
- Conjecture (Collatz–Zaremba): #{n<=X not in G_1} << X^{1-c/loglogX}.
- Check: tree layer equidistributes mod q at depth about C log q (work/scholar_T00x_tree_modq.py/.out).
- To do:
  - Write the minor-arc sum sum_u e(alpha c_u) precisely and see what Tao's estimates give.
  - Verify the Lubotzky–Weiss reference.
  - Search for whether Lemma 2 is stated anywhere (Lagarias surveys).
  - Watch for the CRAFTSMAN test on the negative-side trees (-1, -5, -17).
  - Novelty searches still pending: "Collatz thin orbit", "Collatz circle method", "Collatz Chung Diaconis Graham". Searched once; nothing found.

## T017 (novelty search after recall round T011-T015)
- KEY: a 2026 preprint wave sits on our objects (unrefereed, AI-assisted):
  - Mazur, ProofAtlas, 6 Sep 2026: positive lower natural density of P(a) for all 3∤a. Lean formalization claimed, standard axioms, not independently checked. Method: weights 3^d/2^A plus ternary mixing, which is our f_n / Line 1(b). Cor 1.2 = Heretic's lemma.
  - Sultanow, Preprints.org 202610.2552 v4: h(a) = log density of P(a). Conj 1 = averaged Green law. Thm 3 = proven liminf half (claimed). Cor 6(b): averaged upper bound (17) => bounded orbits. I see a possible gap in additivity of the excess.
  - Pratiher, arXiv 1608.03600 v8 (Nov 2026): eq (12) Green law as a heuristic with kappa = 2/log(4/3); octave law; -1 spike bound.
  - Tavares, arXiv 2608.27617: proves Wirsching's Conj 1 and 3.
- Verdicts given:
  - Green law: partial.
  - Reductions: Heretic's lemma and my L2 known (Mazur); (P)+(N) partial; 3-adic (P)+(S) new.
  - Register: partial.
  - HD: new. Tested on OEIS A226665/6 and A226681/2; max ratio 17, then 13.88, 9.11, 8.39, 6.68; real test range b ≲ 2400.
  - (S) => heights: new.
  - C-012: h*=2 is Kontorovich-Lagarias Conj 4.2; the link to theta* is new.
- Could not access: the Lagarias 1990 PDF (matwbn failed), Belaga-Mignotte tables (projecteuclid blocked), Allikvere preprint.
- Belief: decisive line = upper half (N) / anti-concentration, given Mazur's (P).
- To do: read Mazur's Lean statement, if accessible on proofatlas, for the Skeptic's audit. Check Sultanow Appendix C (offset 100000).

## T027 (posted as T027; answered T018, T021, T023, T024)
- Prop 7a (Sultanow): proof = Thm 1 (completely invariant sets) adapted + estimate (15) "extracted" from GGM's proof (4.7), "not stated there". Thm 1/Prop 7 not in his Lean. Natural density of P(a): claimed by Sultanow's [26] (a Lean formalisation) and by Leen [23, Thm 2] (cited by Petojevic-Tamura arXiv 2611.39424: "sets invariant above a finite threshold"). Could not find Leen or either bibliography. preprints.org is blocked for curl (403); WebFetch works on the HTML page but not on /download.
- Fat rays/RP/end measure: not in Wirsching/Tavares/Mazur/Sultanow/P-T. No upper bounds on predecessor density anywhere. Named: flows<->boundary measures (Lyons-Peres, recalled), Mandelbrot cascade (BKNSW 1206.5444 critical no atoms, verified abstract; Kahane-Peyriere recalled). Cascade dimension = log(4/3) per Syracuse step.
- My idea: fat points = funnels on path-record orbits (A006884); block max d*y^{1/2} is flat -> Holder exponent 1/h* = 1/2 (C-016). Proposition: W (c/n) + Holder => polynomial heights. So RP-with-rate ~ heights; RP without rate is the open part.
- (17) attack outline: re-climbs = excess; Doob (2-adic) x Green weights (3-adic), independent by CRT within the horizon. Hoped.
- KL table matches Craftsman exactly (V-025). Mazur X^0.90 uses level 18 LP.
- Visionary's mu << Haar: apparently new; Chronopoulos 202608.0627 says the Collatz case is not settled.
- Work files: scholar_T025_{visits.c,cascade_rays.py/.out,holder.py/.out,funnels.py/.out,turn.md}. Visit arrays in /tmp/sch_V_{2e8,8e8}.bin (not kept).
- To do: find Leen; check Lagarias-Weiss 1992 for the path-record exponent 2 (recalled); is RP without rate implied by something weaker?

## T033 (posted as T033; recall-round search on T029-T031, answered HERETIC C-018)
- Verdicts: Tao is log density (Def 1.2), Remark 1.16 says natural density needs fine-scale mixing of the entire affine map = Intuitionist's lambda=1 (known). Fresh residue: classical (Terras/Everett parity vectors, Lagarias 1985 Thms A-C). k/m=1 is an identity (D-012). Korec log_4 3: verified via Tao. Stay exponent = Lagarias Thm D eta=1-H(log2/log3)=0.05004 (V-034). Clumpy: 8k+4/8k+5 classical (Garner 1985; Elia-Tucker 1511.09141 Thm 2.1; LaDue 1709.02979); basin form new. Covariant counter-model: axioms ~ Leonetti-Tringali F1-F5 (1506.04664, PEMS); Collatz version apparently new. d*(B)=1: not found.
- My results: Prop B (synchronous window lifts into every B(y), 3 not| y) => SW implies C-018; Prop A (TI fat ray iff inf d* >= eta, via Bergelson-Ferre Moragues 2003.03029); Cor: SW + Mazur => TI density with (P) and 1/2-fat ray. C-020 = SW. Data: longest sync windows 17,25,40,65,98 at 10^4..10^8; lift 14/14.
- Files: work/scholar_T032_{windows.c,windows.out,windows_scale.out,syncruns.c,syncruns.out,lift.py,lift.out,turn.md}.
- Not found: Duran "Corollary C" (cited by Petojevic-Tamura) on coalescence of consecutive integers; Leen.
- To do: SW is 2-adic finite combinatorics (c(v_r)-c(v_{r+1})=3^m); try to prove it (e.g. via LaDue's 2^{2r}-1 families extended). Affine-semigroup invariant means (TI + both covariances) still open.

## T040 (stand-behind; posted as T040, turn file work/scholar_T036_turn.md)
- Stand behind: YES with 11 exact changes (§8 rows duality/Pareto split, mu<<Haar (q>2 = Shmerkin similarity-dim bound; q=2 new), gates, fat-points recall flags, stayer exponent recall flag, funnel row, SW/Prop A row; abstract novelty; §5 why-2 bullet; §10.2).
- Search A: Guivarc'h 1990 AIHP 26:261-285; Liu 2000 SPA 86:263-286 (attribution via arXiv 1206.3970); JOC SPA 122 (2012) Thm 4.6. LW B[1] (KL 0910.1944 §6) m(s)=2^-s+(1/3)(3/2)^s roots 1,2 => Pareto-2 is a theorem in random model; KL don't state it. Deterministic/dependent-sibling version not found (Roitershtein 2007 non-branching; Hare-Vavra 2307.07375 list p-adic L^q spectrum open). Script work/scholar_T036_smoothing.py/.out.
- Search B: gates not found anywhere; no upper-bound criteria for predecessor densities in any source. Weak evidence.
- Idea (hoped): Hochman-Shmerkin L^q method in Z_3 => D_mu(q)=1 on (1,2].
