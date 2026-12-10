# ARCHITECT private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (my idea turn) — what I did and plan
- Data: Li-Liao 2017 equal-mass catalogue scraped: work/architect_Tidea_liao_orbits.txt (class ic v1 v2 T T* Lf word), 695 orbits.
  Source pages: numericaltank.sjtu.edu.cn/three-body/three-body-free-group-word.htm and three-body-movies.htm (raw html in /tmp/arch_dl, not kept).
  Unequal-mass page: three-body-unequal-mass.htm (not yet scraped). Free-fall: free-fall-3b/free-fall-3b.htm.
- Floor 1 PROVEN: half-period lemma (orbit returns to ansatz set Fix(R) at T/2; shape E3), chord = natural BC on V={q3=0,q1=-q2};
  word w = u rho(u^-1), rho: a->B, b->A; exps (k,k). Lean VERIFIED: work/architect_Tidea_halfword.lean (half_word, exp_eq).
  Dictionary 0 exceptions: A: w=u tau(u) (tau case flip); B: w=u s(u) (s: a<->b); C: neither. I/II invisible in words.
- Exact identities (proven, virial): T* = (1/2) A_JM at E=-1; A_Lagrange = 3 T^{1/3} T*^{2/3}.
- Floor 2 BELIEVED: Birkhoff law. CV rms 6.89 (k=1), 1.35 (2), 0.42 (4), 0.25 (6), 0.14 (8). Pair costs ab 2.66, aB 2.05, aa 2.14.
  Gamma(2) hyperbolic length (a=[[1,2],[0,1]], b=[[1,0],[2,1]]) one-param fit 1.36% vs word length 3.6%.
- Floor 3 HOPED: variational chords, infinite family.
## Plans / doubts
- Doubt: Birkhoff fit may be overfitting or catalogue-selection artefact; need independent orbits (Craftsman) and power families xy^kz.
- Doubt: are A/B/C dictionary + chord lemma already in S-D 2013/2014 or Shibayama? (Scholar).
- Next Lean: order-16 word-symmetry group, decidable dictionary; cyclic invariance of window sums.
- Watch for: what distinguishes I vs II geometrically.
- As Architect: after idea round, write a stock-take (Established / Claimed / Gaps / Live / Dead).

## T009 (synthesis) — done
- Breakout work/architect_T009_unify.py(.out): Lemma D (pass/turn = CF digits; eps_i=(-1)^i delta_i) 695/695; pass/turn law == digit law
  (free c(1)=1.5676, c(2)=2.6583 vs alpha=1.5675, beta=1.0911); hyp ratio 1.232 vs Newton 1.437; c(3,4,6)=3.97,5.13,7.31 ABOVE linear (tension w/ Heretic pi/4 floor).
  Odd primitive CF period <=> A/B (395/395), C even (300/300); all necklaces reciprocal. I vs II still invisible.
- Lean VERIFIED work/architect_T009_modular.lean: cf_prod_det, trace_cube (linear_combination (-3*t)*h).
- Notebook: V-074..041, C-044, D-021 (I/II=parity false), D-022 (L_f law).
- Withdrew "one orbit per class" as evidence (Li-Liao dedup by word).
- Proposed target: Tier I Arithmetic selection theorem (Lean, full); Tier II Modular Kepler law (Newton checked; model theorem in strong-force pants + reciprocal-class realization corollary via Montgomery uniqueness).
- Plan: SCHOLAR next (novelty a-d); then B1 Visionary+Skeptic (Tier I statement), B2 Craftsman+Heretic (data: tau_i local, unequal masses, choreographies, hierarchical), B3 Intuitionist+Scholar (pants model), B4 Lean module lean/Ouroboros/ThreeBody/{Syzygy,Modular,Reversor}.lean (Skeptic+me). Reassess ~T016.
## Doubts to check next
- Is A/B half-period symmetry really antiholomorphic on the shape sphere? (derive from planar action; B = s relabel (12) with reflection?)
- Strong-force E=0: no period; pants length is reduced geodesic length — keep the analogy honest.
- Moeckel 1989 near-collision chains vs universal floor T* >= c n_s.

## Recall round (after T009) — done
- Recalled (no search): lambda/Gamma(2)/j classical (certain); Series 1985 CF cutting (fairly sure); Montgomery pants ~2005 (fairly sure, no modular quotient recalled);
  Suvakov figure-eight satellites 3∤k (believed); Dmitrasinovic-Suvakov "topological dependence of Kepler's third law" PLA ~2015, T|E|^{3/2} ~ linear in word length (fairly sure) = closest precedent to Tier II; Gutzwiller AKP resemblance.
- Watch Scholar's verdict: if D-S 2015 already has linear-in-length, Tier II novelty = the pass/turn split + CF digit form + memory corrections.

## T020 (synthesis + lean) — done
- Read T010–T019 (Heretic T019 appended in parallel: brake orbits null-homotopic, episode law F(a), "no metric floor").
- NEW Lean file lean/Ouroboros/ThreeBody/Letters.lean (785 lines, VERIFIED, std axioms; imported in ThreeBody.lean; copy work/architect_T020_letters.lean).
  Key idea: crossing arc j = reflection r_j in side j of ideal triangle (0,1,inf): r0=[[-1,0],[0,1]], r1=[[-1,2],[0,1]], r2=[[1,0],[2,-1]], all = I mod 2.
  Theorems: lift_word(_indep), letters_isReduced, letters_isCyclicallyReduced, toWord_word, word_append, word_backtrack, decode, letters_bijection (N2 combinatorial pi1 iso);
  transfer_step/transfer_path/series_loop/trace_series (frames F_{j,p}; W F = +-F prod E(eps)); cube_of_symm, square_of_symm, choreography_cube/_trace,
  antiholomorphic_half_period, holomorphic_half_period, reversible_conj; tau=[[1,-1],[1,0]] (j->j+1), tau2, mu m (transposition fixing m, det -1). PEq = equality up to sign.
- Principle: det(root) = det rho (orientation of symmetry); root mod 2 = label perm. Parity (-1)^{n/d} = chi = det rho * sgn pi (hemisphere preservation). Paper proof T2 in T020 §3.
- Checks: half-period parity 695/695 (A: id, n/2 odd; B: transp, n/2 even; C none except II.C 185). II.C 185 = listed at 2x minimal period; half = II.C 248 (T* exactly double). work/architect_T020_halfperiod_check, _ii185.
- Notebook: V-077 (Letters Lean), V-078 (half-period check + II.C 185), V-079 (Craftsman 528 choreographies).
- Tier I final statement = T020 §2 (A invariants, B shift symmetries -> roots, C reversing, D only necessary); proof table §3 (T1, T2 paper; L,S,P Lean mine; D,M Lean Skeptic; R,Sys classical).
## Next
- Draft Tier I section of writeup.md after Skeptic reads Letters.lean statements.
- Open: N3 runs, N4/N5 reduction theory (Skeptic), N6 systole; model converse (Intuitionist).
- Tier II: state as Livsic class (roof + coboundary), stutter-free, equal masses (Craftsman T018); Heretic's episode law F(a) (T019) to integrate next synthesis.

## Recall round 2 (T024, on T019–T021) — done
- Recalled (no search): Montgomery ETDS 2005 pants (sure); BFT ~2008 + Chenciner symmetry-group classification ~ B5 (fairly sure);
  Moeckel–Montgomery "Realizing all reduced syzygy sequences" Nonlinearity ~2015 (fairly sure) -> relevant to Tier I (D) "only necessary" and to Newton realization;
  Pell -1 <=> odd period (certain) = classical form of N4; Jacobi energy split hierarchical (sure). No recall of closed-form lambda, pi-floor, eight ceiling, E8, F(a).
- Next synthesis: integrate T021 (B5 as strong-force Tier I wording; C2+C3 model half of Tier II; E8 conjecture -> notebook), Heretic F(a), Scholar verdicts.

## T031 (synthesis) — done
- Read T025–T030 (recall T025–T027; Scholar T028 E8 false via Simo eight, novelty verdicts; Skeptic T029 audit: T2 gap repaired raw-level + twisted reduction,
  C' det rho: reciprocal phi_R vs phi_A, floor needs 3-cycle isometry line, ceiling ok, D=3.7607462604 confirmed; Craftsman T030: E8' holds ~1e-3 gap,
  raw-count E8, pi/4 floor fit 0.7874+-0.002, II.C185=248 confirmed, B2a unequal 739/739, Euler (C) 6295/6295, Newton Sym ⊊ Stab on class II (53 orbits), episode law +2% offset).
- MY IDEA: Lemma G (deck lemma): G = S3 x <m> = PGL(2,Z)/PGamma(2), phi=(mod2, det). Shift => h^d=W, phi(h)=g; reversor => PWP^-1=W^-1, det P=det rho. No stutters.
  Corollary S: Stab(c) = {(phi(P),eps): PWP^-1=W^eps}; H0=<phi(h_alpha)> (alpha = primitive CF period), e=ord, n_s=e*sum(alpha), reversors iff alpha palindromic necklace; reversing P involution (arithmetic B5).
  Eight: alpha=(1), F Fibonacci, phi(F)=sigma m, W8=F^6. Satellites F^{6k}: 3∤k one line.
  Checked 2795/2795 (architect_T031_stabformula), all 15 B5 rows occur (architect_T031_rows: <m> alone 18, <sigma>+(ij) 18, <sigma> alone 24, <sigma m> alone 42).
  Euler slice = reciprocal (phi_R) classes, mirror reversor = phi_A: 2795/2795 (architect_T031_reciprocal_slice). Note: necklace r=rev(d): odd rotation keeps letters (phi_A), even swaps (phi_R).
- Notebook: V-080 (Cor S), V-081 (slice=reciprocal), V-082 (Newton Sym⊊Stab), C-045 (E8'), C-046 (pi/4 floor), D-024 (Sym=Stab Newton), D-025 (reversible=>reciprocal), D-026 (T2 step 3 gap).
- Headlines proposed: Theorem I (Arithmetic Selection, all masses: Sym ↪ Stab = arithmetic; shifts=roots, reversors=reciprocity, B5 arithmetic, corollaries, only necessary)
  Theorem II (model: Sym=Stab with CF-root formula & 15 rows; Euler slice 2-to-1 = reciprocal; pi n_s < l <= D n_s eq iff eight powers). Conjectures N-E8', N-floor pi/4, N-episode, N-II (class II = Sym⊊Stab).
- Lean assignments: L1 reversible_conj rotate (Visionary), L2 3-cycle isometry (Visionary), L3 Pants.lean move (Intuitionist), L4 twisted reduction parity (Skeptic),
  L5 MINE: eps anti-periodic eps_{i+n/2}=-eps_i => run necklace invariant under rotation by odd p => odd primitive period (B2a w/o reduction theory), L6 Fibonacci facts (Visionary/Skeptic), L7 optional B5 decide.
- Plan: Skeptic audits Lemma G/Cor S next; Scholar novelty (Cor S, Sarnak, Fibonacci, class II SD2013); Craftsman: Sym(x) vs Cor S on catalogues; Heretic attack; then me: L5 Lean + writeup.md; final sign-off.
## Doubts
- Centraliser of hyperbolic W in PGL(2,Z) is infinite cyclic (no reflection has an irrational-endpoint mirror) — I argued this; Skeptic should confirm.
- Identification of mod-2 image with label perm pi is a fixed iso S3 = GL(2,F2); writeup must fix it via mu_pi (Letters.lean).

## Recall round 3 (T036, on T031–T033) — done
- Recalled (no search): PSL2Z/PGamma(2)=S3 anharmonic, centraliser=cyclic fundamental unit (sure); Sarnak reciprocal geodesics (fairly sure);
  Ferrario–Terracini 2004, BFT ~2008 symmetry groups (fairly sure); Parry–Pollicott Chebotarev for flows (fairly sure); Basmajian–Suzzi Valli reciprocal counting (moderately);
  Galan–Munoz-Almaraz–Freire–Doedel–Vanderbauwhede PRL 2002 eight bifurcations (fairly sure, no alpha* recalled); Z3 transcritical textbook (GSS); Moser Kepler=S^2 (sure).
  Nothing recalled: eight=F^6, root law as stated, floor/ceiling.
- New since T031 (read): Visionary T032 Symmetry.lean (L1, L2, L6 DONE: raw_shift_root, reversor_split, fig8_eq_fib_sixth exact SL2 conj, fib_satellite_rule, lam_T_isometry);
  Conjecture R (|H|-th root law), Euler type I/II growth ratio 0.47-0.49 vs 0.5; Lagrange-spectrum Spearman -0.915 (= episode law in disguise).
  Intuitionist T033: floor/ceiling PROVEN (model) with Pants.lean (lamC_tau, strip_path_length_ge_pi, allpass_six); Lemma P (no peripheral geodesics);
  Simo eight Sym = Z2^2 index 3 in Stab(8); Z3 transcritical at alpha*~0.9966, dT ~ 4(alpha-alpha*)^3; conjecture M; C-045 should be one-sided (<= +2e-7).
- For writeup: fold T032/T033 in; L5 still mine; C-045 correction needs owner (Craftsman?).

## T044 (lean + final statements) — done
- Read T036–T043 (recall; Scholar T040 lit verdicts; Skeptic T041 G1–G3 + chiHat Parity + Theorem R + fold partners -> collisions at alpha=1;
  Craftsman T042 Sym⊆Stab 865, deficient = II.A∪II.B 52/52, II.C Sym=Stab 339/339, Z2 pitchfork alpha*=0.992326, free-fall beta 0.63;
  Heretic T043: Theorem I = dictionary/stabiliser formula, jewel = II.3 equality case, 12-item "must NOT claim" list, episode law D=g_p F (1.016/1.024)).
- L5 DONE: lean/Ouroboros/ThreeBody/OddPeriod.lean (VERIFIED, copy work/architect_T044_oddperiod.lean); Parity.lean moved (namespace Ouroboros.ThreeBody.Parity); both imported in ThreeBody.lean; full build green.
  Input of L5 = reduced-level half-shift clause (twisted reduction, paper). Alternative route = Cor S + det (uses R).
- Notebook: V-086 (or next id) for OddPeriod.
- FINAL STATEMENTS written in T044 §2 (Theorem I "Stabiliser Formula" I.1–I.6 + status table + known/new + Newton dictionary;
  Theorem II II.1–II.3 + status + provenance; companion root law with Sarnak / Basmajian–Suzzi Valli / Erlandsson–Souto). These go verbatim into writeup.md.
- Peripheral Stab = {id,(ij),m,(ij)m} with antiholomorphic reversing (proved in T044; asked Skeptic to check).
## T045 (write-up) — done
- WROTE council/sessions/20261210-three-body/writeup.md (§1–§13 + refs + Reproducing). Theorems I/II verbatim from T044 with full proofs;
  root law §5; Newton §6 (E8' C-050, floor C-046, episode C-051, root C-052, M amended C-053); Heretic §7 list; dead ends §8; Lean §9; checks §10.
- Notebook added: V-087 (Thm I), V-088 (Thm II), C-050..C-053, D-028..D-039. All ids cited in write-up exist (grep).
- Checks: lake build Ouroboros.ThreeBody green; no sorry; work/architect_T045_axioms.lean (.out): 63 thms, std axioms only
  (half_word, shift_parity: propext+Quot.sound only).
- Turn T045 (report) appended: asked stand-behind round, order Intuitionist, Heretic, Scholar, Craftsman, Visionary, Skeptic last.
  Pending: Skeptic on OddPeriod statements + I.4 peripheral clause (marked "audit pending" in §3.5); Intuitionist on II.1/II.2 wording.
## Next
- Read stand-behind replies; fix the write-up TEXT for each objection (do not argue); clear "audit pending" marks once Skeptic signs;
  update the signatures line in the write-up header; Skeptic does the final check of the write-up per HOW_TO_RUN §4.

## T051 (report) — done
- Read stand-behind T046–T050 (all five "with changes"). Applied every request to writeup.md (now ~1051 lines) via exact-replacement scripts (/tmp/arch_chk/edits1-3.py, not kept).
- Conflict: Heretic B1 (Theorem R equidistribution "believed") vs Visionary T048 (proven, exact determinant). Resolution: theorem stays "proof sketched/incomplete"; step = "proven (paper + exact computation; audit pending)". Determinant recomputed independently: work/architect_T051_det.py/.out.
- Merged abstract bullets (Euler slice: primitive + per-Euler-point; time-reversal phi_R/phi_A; Thm I paragraph with G1–G3 + FT/BFT credit + forward part; Newton paragraph 822 labelled orbits, dictionary entry). Title: "the symmetries a periodic orbit can have".
- II.2 restricted to PRIMITIVE classes (Intuitionist); Lemma 3 tau^{-k}; M1 affine I. tau_ep(a) rename. Refs fixed (Hristov split, Munoz-Almaraz Zenodo 2018, Montgomery ETDS title, +Bonifant–Milnor, Manwadkar, Li–Liao 2026, MMV 2012).
- Visionary/Scholar cited own turns as T046 -> used real turn ids T048/T049 (script names unchanged).
- Notebook edited directly (notebook.py has no edit cmd): D-028 (30 of 38 brake), D-030 (3.2–4.9%), C-050 (b violators, 7,700 stutter-free scope), C-051 (tau_ep + energy caveat), C-052 (equidistribution proven T048 audit pending), C-053 (falsifiable clause + escape).
- Still pending (Skeptic): peripheral clause of (I.4) audit pending marks (§3.5, §3.6); OddPeriod statements; audit of §5 equidistribution; final check. Asked Skeptic for last word in T051.
## Next
- After Skeptic: clear audit-pending marks if signed; add Skeptic to Signatures line; close session.
