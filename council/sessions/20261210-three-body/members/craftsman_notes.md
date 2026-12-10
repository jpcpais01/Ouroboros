# CRAFTSMAN private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (opening idea) — what I did
- DATA: Li-Liao 2017 full catalogue parsed from arXiv:1705.00527v4 supplement -> work/data/liliao2017.json
  (695 rows; 684 words with len==Lf; 11 broken by page breaks: I.A155, I.B111,112,134,135, II.C119,143,144,281,282,298 -- fix later by hand from work/data/liliao2017_arxiv1705.00527v4.txt).
  Raw pdf in /tmp/dl1 (not kept). Šuvakov site 500. Liao site: 3D supplementary-A/B txt reachable. github sjtu-liao blocked.
  Li et al 2018 unequal masses (arXiv 1709.04775) and free-fall (1805.07980) likely have similar tables -> test K there.
- Selection rules (checked 684): all words RS-invariant; e_a=e_b; Lf even. Stabilizers by class (I.A/II.A {1,C,RS,RCS}; I.B/II.B {1,S,R,RS}; II.C {1,RS}).
- Comb in T*/Lf: peaks 2.4915 (butterfly/8), 2.467, 2.298. 4/5 defect family: 2.49153±2.7e-5 (20 orbits).
- Conjecture K: T* = Birkhoff sum of local roof function on word. Run model f(1..5)=1.28,4.65,7.42,9.97,12.33 rel rms 0.25%; run-pair 0.14%.
- T* = (1/2) l_JM |E|^{1/2} = A|E|^{1/2}/3 (virial). Proven (2 lines).
- Syzygy count script has endpoint off-by-one (33/54 odd counts) -- FIX if reused.

## Plans / next
1. Fix syzygy counting; compute the per-letter time decomposition along actual orbits: time between consecutive
   "letter events" (needs the Montgomery word extraction from the shape curve) -> direct measurement of phi, not fit.
2. Measure defect costs delta for (3,4) family; test prediction T*/Lf = phi(u) + delta/Lf.
3. Get Li 2018 unequal-mass tables; see whether f(k) vary smoothly with m3.
4. Strong-force model (Montgomery pants): numerically compute closed geodesics for short words, test additivity there (where a proof is realistic).
5. Lean: RS-invariant cyclic word => e_a=e_b, even length; Birkhoff-sum limit lemma.

## Recall round on T009 (Tier I / Tier II)
- Recalled (no search): Series LR/CF coding; Sarnak reciprocal geodesics; Montgomery hyperbolic pants; Moeckel–Montgomery realize all syzygy sequences (floor threat); Šuvakov figure-eight satellites; Dmitrašinović–Šuvakov topological Kepler law per letter (T|E|^{3/2} ∝ L_f) = our dead-end per-letter form; no per-digit law recalled.
- My B2 tasks (T009): (i) per-syzygy return times by local pattern, (ii) Li-Liao 2018 unequal masses alpha(m),beta(m), (iii) choreography catalogue vs Theorem C, (iv) hierarchical long-turn-run family for large digits.

## T018 (breakout B2 result) — what I did / data locations
- Integrator: work/craftsman_T018_syzygy_times.py (half period + reversor, DOP853 1e-13, Pool(4); ~6 min for 695). run(key,v1,v2,T,m3) works for unequal m3.
- (i) per-syzygy times: PP edges bimodal (corner cuts ~0 vs transits ~2.3); cond. std given P/R window saturates 0.30 at width 22;
  residual block sums flat (0.375->0.471 for m=1..16), lag-1 autocorr -0.578 => roof + coboundary (Livsic), not literal locality.
  Corner section (argmin r_xy^2/I) worse: turns sigma~0.03, passes depend on encounter depth.
- (ii) Li-Jing-Liao 2018 parsed: data/liao2018_unequal_mass.csv (1347 rows; source /tmp/arx1709 tex + /tmp/liao_dl/repo md). Convention P verified 100/100.
  Two-cost law NOT mass-universal (m3=0.5,0.75,2: 1.2-3.2% best); alpha/K13 = 1.18..0.91; beta13 >= K13/2 always. m3=4,5 unidentifiable (constant turn fraction).
- (ii') Hristov-Hristova 2404.16526 Euler set: http://db2.fmi.uni-sofia.bg/3bodyeuler/ has 100_12431.txt AND syz_12431.txt (syzygy strings; verified 56/56).
  Frozen law: stutter-free 3.08%, stutters -31% median. Free digit costs c(1..12) decreasing marginal cost 1.37->0.94 (Heretic right), even/odd alternation + odd digits 2-5x more frequent.
  alpha drifts by n_s band (1.551, 1.559, 1.591 +-0.001-0.003): alpha=pi/2 is averaging coincidence.
- (iii) Theorem C: 821 satellites (db2.fmi.uni-sofia.bg/3body821, data/sofia_sat821.csv), 462 chor (3bodychor462, data/sofia_chor462.csv), SS2016 via Fujiwara page;
  528 choreographies 0 exceptions; SS#22 non-satellite: tr g=443, n_s=42, necklace (1,1,3,1,1,1,1,3,1,1).
- Raw downloads in /tmp/sofia, /tmp/arx2203.02793, /tmp/arx2210.00594, /tmp/arx2404 (not kept).

## Next ideas
1. Explain/model the coboundary h (encounter depth?) -> find section where tau is local (e.g. time-reparametrize by Sundman/Levi-Civita?).
2. Stutter cost term: fit T* = law + c_st * (#stutter pairs) on Euler set.
3. Even/odd digit effect: check on m3=0.5 c12 runs and Euler set separately by hemisphere parity.
4. Free-fall 12,409 set (2308.16159) — check if Sofia site has syz strings too.
5. Window (memory) LS on the Euler set: does Architect's k-window law transfer held-out?

## Recall round 2 (T019–T021) — appended
- Recalled: Montgomery ETDS 2005 pants; Moore 1993 / Chenciner–Montgomery 2000 eight; Ferrario–Terracini / Nielsen for Sym=Stab; Series 1985; negative Pell for odd period; Šuvakov slalom 2014 (3∤k, unsure); D–Š topological Kepler PLA 2015. Nothing for closed-form λ, π-floor, E8, n≡0 mod 6, F(a).
- Pending tasks for me: Architect T020 (iii) II.C185 vs II.C248 same orbit; (i) unequal-mass mirror half-period ⇒ odd CF period; (ii) Euler-set reversible ⇒ reversal-symmetric necklace. Intuitionist T021: E8 test on free-fall 12,409 (2308.16159) + satellite catalogues (sofia_sat821, chor462).

## T030 (breakout: E8, floor, Tier I checks, episode law) — scripts work/craftsman_T028_*.py (+ .out)
- E8 strict FALSE (D-015, Scholar T028 + Skeptic T029 found it first). My independent Gauss-Newton refinement
  (craftsman_T028_refine.py; refine(vx,vy,T) importable): Moore 9.237681250717, Simo (sat#2) 9.237682750844 (+1.624e-7);
  sat607 +1.349e-7; chor370 +8.65e-9; chor313 +4.4e-11. Long unstable Li-Liao orbits (T~100) do NOT converge with it.
- E8' (non-all-pass below): Euler -9.7e-4 (n_s=34), Li-Liao -1.0e-3 (II.C124), 164 nontriv chor -1.6e-3. Raw-count E8:
  stutter/brake/free-fall self-dual max 1.52835 (-7.3e-3).
- Floor: marginal cost per added turn vs F'(a+1) within 0.6% (a=4..21); fit r_inf=0.7874+-0.0020 (pi/4), b=4.42+-0.08 (8/sqrt3).
  Kepler reason: |E_b|<|E| => half binary period > pi/4 (action pi/2 = half the strong-force pi). Conjecture inf T*/n_s = pi/4.
- II.C185 = II.C248 (Euler passage at T/2), match 9e-5 / 4.5e-6 (catalogue closure level).
- Unequal B2a: criterion is det(rho)=-1 (NOT chi=-1 -- I slipped once). 739/739 odd period. I.B_33_2 word missing a letter.
- NEW: Newtonian Sym ⊊ Stab: Li-Liao class II.A/II.B have word half-period symmetry but NOT dynamical (14/14 equal mass,
  39/41 unequal). Class I always has it. Mirror image = distinct shape curve in same class.
- Euler set: 6295/6295 necklaces reversal-symmetric; reversor pi=(13) (Hristov body 2 middle). 164 nontriv chor pass B3.
- Episode law (5082 orbits, 27,996 episodes, half-period+reversor): D/F-1 = +1..+2.8% flat for a=3..22 (offset 0.24->0.5,
  not O(1/a)); Li-Liao a=2: -30% (context dependence).
- New data: /tmp/ffall (chor164 nontriv_180.txt + words_nontriv.txt; free-fall sol_80.txt (x,y,T,T*), sd_80.txt, free.html
  table with half sequences). Not kept in repo. Integrated Euler syz times: data/craftsman_T028_euler_syztimes.bin.
## Next ideas
1. Free-fall 12,409 raw-count test (half-period integration from rest; ~1 h on 4 cores).
2. Model the +2% episode offset (interaction energy); parity of offset.
3. Does Simo's eight sit inside the eight's KAM island? sign structure of satellite excess vs rotation number.

## Recall round 3 (T031–T033) — appended
- Recalled: anharmonic S3 of λ; fundamental unit centraliser; Sarnak reciprocal geodesics; Šuvakov 2014 slalom (3∤k); Parry–Pollicott Chebotarev 1986; Simó 2002 eight; Galán et al PRL 2002 (α-continuation); GSS II Z3 normal form; Moser 1970. Nothing for F^6/golden reading, Z3 transcritical at α*<1, π n_s floor.
- Pending asks to me: Architect T031 §3 (Sym vs Stab(c) on every catalogue orbit; deficient set = class II?); Visionary T032 root-law tests (choreography growth ~1/3 rate; free-fall self-dual half rate); Intuitionist T033 (continue a II.A orbit in α, look for Z2 pitchfork; pseudo-arclength through Simó folds).

## T042 (breakout: Sym vs Stab, root-law kill tests, Z2 pitchfork) -- scripts work/craftsman_T040_*.py (+ .out)
- Sym-vs-Stab scanner: craftsman_T040_symstab.py <liao|unequal|unequalsub|euler3|eulersample|sat|chor> [Tmax]
  (appends to data/craftsman_T040_symstab_<set>.jsonl, skips done keys); analysis craftsman_T040_analyze2.py <sets>.
  Residuals: symmetric 1-5x closure, non-sym >= 3e-3; two-threshold ambiguity rule. ~4 s/orbit avg on 1 core.
- RESULTS: Sym <= Stab 865/865; deficient = II.A u II.B exactly (52/52); I + II.C Sym=Stab (770/770). D-019: "deficient = class II" false.
  Li-Liao II.D (m3=2) words BbaA etc. are NOT freely reduced -> trivial class (Sym {id,(12),(12)R,idR}). 38 Euler orbits trivial class too (e.g. T*=14.5717 = first self-dual free-fall).
  Euler sigma-classes: 36/43 are NOT choreographies; sigma-in-Sym <-> in chor462/nontriv164: 43/43.
  Ambiguous (closure-limited): I.A_90 (near-symmetries 3.3e-3 at closure 2.2e-4) -- worth high-precision look.
- Root law: free-fall beta 0.52-0.71 (mean 0.63) vs 0.5; Euler I/II 0.46-0.51. chor462 = eight satellites only (T*/k in [9.2025,9.2377]), N~X^1.7 -> no test.
  Euler-set dynamical choreographies T*<70: 10, rate ~0.046-0.051 = h/6 (|H|=6) reading; Visionary's '1/3' should be '1/6'. Prefactor fit free-fall a=0.81 (unstable).
- Z2 pitchfork: Euler n_s=10 class, S (15.0483662, met once) and A/mA (15.0494346). alpha*=0.992326; delta^2=18.40(alpha-alpha*);
  dT*/T* ~1.1(alpha-alpha*)^2; S elliptic pair -> +1. S folds at 0.83254. A upper branch regular to 1.0272 (stopped). C-025, C-026 added.
## Next
1. Skeptic T041 ask: continue satellite 607 (k=37) in alpha; predicted merge into 8^37 near alpha_37~1.0008 (pitchfork, dT* ~ (alpha-alpha_37)^2).
2. A branch upward (pseudo-arclength) -> fold? collision? reach 2? ; a II.B example pitchfork.
3. I.A_90 at higher precision (mpmath/Taylor) -- near-symmetries.
4. Free-fall prefactor: compare with Skeptic's exact model counts (X^{r-1}).

## T050 (stand-behind round on writeup.md) -- verdict: I STAND BEHIND IT WITH CHANGES
- Turn text: work/craftsman_T046_standbehind.md (appended as T050). Theorems I/II signed; spot-checked W8 (tr 18) and all 15 rows (e*Sigma alpha, reversibility, H0 via chi/det): 0 mismatches.
- My errors found: T042 "36 of 43 not choreographies" -> 36 deficient, 34 non-chor, 2 chor without mirror (64.6517/64.6554);
  "38 brake orbits" (my T028_E8.out label) -> 30 of 38 trivial-class orbits are brake (craftsman_T046_trivial_brake.py/.out);
  T018 "1.2-3.2%" -> two-cost CV 3.2-4.9% off equal masses.
- Also asked: "class C |Stab|=2" -> II.C (unequal I.C has |Stab|=4); abstract scope of "exactly II.A u II.B" (Li-Liao only);
  §6.1 scope (44 rejected, 6 ambiguous, 2 trivial; unequal Stab = mass-preserving part); §10 header (.out names); B2a .out annotated not rerun.
- File fixes made: euler3_table.out regenerated (was stale, pre-jsonl-fix); rootlaw.py + section (b2) (10 choreographies printed); analyze2.out created.
- Pending: check that the Architect applied changes 1-6; notebook D-020, D-022, C-027 need the same fixes.
