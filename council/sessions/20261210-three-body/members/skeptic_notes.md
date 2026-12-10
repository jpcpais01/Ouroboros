# SKEPTIC private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (idea round) — what I proposed
- Lemma A (reversibility, Lean VERIFIED: work/skeptic_T0xx_reversor.lean). Suvakov slice = Fix(R), R = point refl o swap12 o time reversal; L=0 automatic there.
- Cor B: slice-orbit syzygy words = 3 u 3 sigma(rev u); #1=#2; exponentially thin (2^n of 4^n/n). Checked 9 orbits (work/skeptic_T0xx_symmetry.py/.out).
- Cor C: yin-yang Ia = Ib (same orbit, two Fix(R) points), work/skeptic_T0xx_twin.py/.out. Class II orbits appear twice in slice catalogs.
- Holonomy at L=0 = -Omega/2 (checked kinematically 5 loops). Conj S: robust abs. periodic L=0 orbits are symmetric; 3 distinct masses kill R-family. TEST TO DO: continue yin-yang to m=(1,1+eps,1) as reduced periodic orbit, measure dtheta(eps).
- Conj E (hoped): every stutter-free symmetric word realized abs. periodic (R-equivariant Moeckel-Montgomery 2015 — Scholar to confirm reference).
- Identity: T|E|^{3/2} = l_JM/2 at E=-1 (virial). Conj K: period additive over local patterns; 2-cost fit c_D=1.562 (xyz), c_R=1.160 (xyx), residual <=0.48 vs 2.7 (work/skeptic_T0xx_triples.py). Only 9 points! Need a catalog.

## Plans / doubts
- Doubt: is Hopf curvature sign/normalization exactly 1/2 for equal masses in mass metric? Checked kinematically, fine; unequal masses: Hopf map still works in mass-weighted Jacobi coords (believed).
- Doubt: Liao catalogs may use other slices too; check which. Check deduplication.
- Lean next: tau = sigma o rev fixed cyclic words; count; edge-type exclusion.
- Watch others for: "every word realized" claims (absolute vs relative periodicity!), linear-law-as-identity claims, catalog bias, Moeckel-Montgomery already covering their result.
- Script naming: I used skeptic_T0xx_* (turn number unknown when written; it is T003).

## Recall round on T009 (Tier I / Tier II)
- Said: Tier I ingredients classical (Gamma(2), Series CF, Sarnak reciprocal, Montgomery pants, Moeckel-Montgomery 2015). Tier II: Dmitrasinovic-Suvakov "topological dependence of Kepler's third law" (~2015, ~70% sure) is the closest prior; pass/turn split not recalled. Watch Scholar's search on that paper.
- B1 (attack Tier I statement) and B4 (Lean module) are my next assignments per T009 plan. Also owe: Moeckel 1989 floor question.

## T016 (B4 Lean breakout) — done
- Module lean/Ouroboros/ThreeBody/{Modular,Syzygy,Reversor}.lean + ThreeBody.lean; `lake build Ouroboros.ThreeBody` OK; 30 headline thms standard axioms (checked via #print axioms in /tmp/sk/ax.lean). Did NOT edit lean/Ouroboros.lean (root default target) nor Collatz.
- Modular: orderOf_red_eq_three_iff, orderOf_red_eq_two_iff, odd_trace_pow_iff (tr g^k odd iff tr g odd & 3∤k), trace_cube, cubic_inj (needs |s|≥3), trace_eq_of_cube_eq(_neg), satellite_rule (iff), fig8_eq (exact x y^-1 x^-1 y = g8^3), punctures, fig8_cube_root_trace, fig8_satellite_rule, cf_prod_det, odd_length_of_cf_det_neg.
- Syzygy (model s : ZMod n → ZMod 3): passes_add_turns, wordLength_eq, sum_wordLength (=2n), word_cyclically_reduced, wordLength_not_invariant (0102), turns/passes rotate/reverse/relabel, mult_relabel, isTurn_iff_delta, isTurn_iff_cut, passes_even (needs 2∣n; counterex 012), passes_eq_zero_iff (peripheral).
- Findings: T005(d) injectivity gap (t=1,s=-2) repaired by |s|≥3; 2∣n essential; P=0 peripheral must be excluded; satellite_rule converse is NOT existence.
- Not formalized: N1 topology/lift, N2 letter map = pi_1 iso & cut word = Series L/R, N3 run decomposition, N4 reduction theory/odd primitive period, N5 reciprocal⇔reversible, T/2 rule, counts, N6 systole uniqueness (class number 1 disc 5).
- Next: I offered N3 + N4; asked Architect for N2. Lean tricks: decide works on 2x2 ZMod 2 matrices after eta_fin_two+generalize; examples on ZMod 4 need if-defs (not ![..]).

## Recall round on T019–T021 (my recall turn)
- Said: Montgomery 2005 pants (85%); no closed form / pi-floor / eight-ceiling / E8 recalled; Ferrario-Terracini, Barutello-F-T for symmetry lists (70%); Suvakov-Dmitrasinovic linear T~n_s (70%); Series 1985; Chenciner-Montgomery 2000; episode law = hierarchical Kepler split, no formula recalled.
- Owed attacks: Heretic T019 §2 selection bias (171/414 closing orbits) and isosceles-vs-collinear frequency; Intuitionist T021 C3 equality case and B5 list.

## T029 (critique; scripts named skeptic_T028_* because T028 was taken in parallel)
- Lean Letters.lean + pants.lean: statements read, standard axioms. series_loop is PSL-level (frames det +1). reversible_conj assumes exact s.reverse = s.map pi (no rotation) -> suggested upgrade with rotation & det sgn(pi)(-1)^r.
- T2 step 3-4 gap: survivors of stutter cancellation not canonical; eight 012012 with m'=1 breaks "dm'=0 mod n" and parity step. Repair: raw level c = a pi(a).., (-1)^{N/d}=chi exact; Lean thms need no stutter-freeness; twisted cyclic reduction gives reduced statement. 6697 random tests, 0 violations.
- (C') reversor det rho=+1 => reciprocal (phi_R), det rho=-1 => phi_A; Euler set 6295/6295 reciprocal; T017 "reversible=>reciprocal" false for mirror-type reversors. Asked Scholar re Sarnak count for phi_A.
- T021: lambda verified from first principles (4.8e-14), K closed form sympy residual 0; floor needs 3-cycle isometry line (y-span argument only covers C0 pair); D=3.7607462604 confirmed independently by zeta-plane shooting; ell_8=6D via B3 (Euler passages) simpler; Sym=Stab/flat strip OK; B5 table OK.
- E8 FALSE: sat821 #2 (k=1, class 8, n_s=6 stutter-free) T* exceeds eight by 1.62e-7; sats 607/608, 9 trivial choreos too. Intuitionist script bug: r8 = max over n_s=6. Dead end D-015. E8' (orbits with >=1 turn strictly below; Euler set gap 9.7e-4) believed.
- Still owed: Heretic T019 §2 selection bias (171/414 closing) and isosceles frequency; Craftsman T018 coboundary out-of-sample family-sharing.

## Recall round on T031–T033 (my T035)
- Said: Gamma(2)/S3 classical; Sarnak 2007 reciprocal (85%); F-T/B-F-T symmetry lists (70%); Parry-Pollicott Chebotarev (80%); Basmajian-Suzzi Valli reciprocal counts (~50%, unverified). No recall of F^6/golden geodesic, Suvakov rule via Lucas traces, cube-root law, floor/ceiling. Alpha-continuation of eight: Moore 1993 (75%), Galan-Munoz-Almaraz-Freire-Doedel-Vanderbauwhede PRL ~2002 (65%), Fukuda-Fujiwara-Ozaki (55%); Z3 bifurcation at alpha*~0.9966 not recalled -> Scholar to check.
- Still owed: audit Lemma G / Cor S (phi, antiholomorphic lifts, P^2=1), L4, read Symmetry.lean hdir encoding (Visionary T032). Root-law table: |H|=6 exponent 0.333 vs predicted 0.167 is a 2x miss -> challenge it.

## T041 (critique; audit of T031–T033) — done
- Lemma G/Cor S sound with repairs: (G1) part 1 false for trivial class (x≡L+, ĝ=σ, d=1; isosceles brake orbits) -> add "nontrivial class" (then ĝ^d=id automatic); (G2) Sym↪Stab injective only with minimal shape period; (G3) peripheral classes (Newton hierarchical orbits!) have parabolic W, no CF root; W=h_α^e, n_s=eΣα only for primitive c.
- NEW Lean work/skeptic_T040_parity.lean (VERIFIED, V-049): chiHat = det·sgn(mod 2), (-1)^{Σα}=χ(φ(h_α)); parity_transfer => reduced-level (-1)^{n_s/d}=χ without twisted reduction (L4 superseded for parity).
- Symmetry.lean: hc/hdir/reversal_parity encode physics correctly (incl. time-reversal sign). Pants.lean statements OK (strip_path_length_ge_pi stronger: x' free). Floor/ceiling/Lemma P/turn junction: signed Theorem II.3 (model) modulo M1–M3, A1–A3, B1, C1. End-circle limit λ|ζ-1|²→1 exact (sympy).
- Root law: true in model; correct form N ≍ 2^{X/|H|} X^{r-1} (V-050); Scholar T040 did same count independently (agree). Matches Basmajian–Suzzi Valli shape.
- α-bifurcation: KNOWN (FFO 2019, FO 2025/26 per Scholar T040). My additions: ratio ΔT*/|Δv|³ → -0.283/+0.278 (D3 equal magnitudes); folds sqrt-scaling (saddle-nodes); pseudo-arclength (work/skeptic_T040_fold_partner.py, outputs *_up/_down.out, incomplete near collision): BOTH fold partners run into binary collisions at α≈1.00 (upper: vx→0 isosceles 1-2 collision, α_c=1.0000±1e-4; lower: dmin 0.0043 at 0.958, T* +5%). Believed: Levi-Civita bounce only at α=1. C-024 (Mechanism M) needs "or ends at a regularised collision".
- Lead (hoped): Moore θ2/π=0.596185, slope -2.1/α; 37θ2/2π=11.029 -> 37-fold resonance at α≈1.0008; satellites 607/608 (k=37) maybe subharmonic pair. Asked Craftsman/Intuitionist to continue 607.
- Still owed: Heretic T019 §2 selection bias; Craftsman T018 coboundary; check FO 2025/26 for post-fold behaviour (asked Scholar).

## T052 (stand-behind, last word) — done
- Signed: "I STAND BEHIND IT WITH THE FIXES APPLIED BELOW". Build green (18267 jobs), no sorry, names/paths all exist.
- Peripheral clause of I.4 audited: Stab = {id+, (ij)+, m-, (ij)m-}; matrix proof eps = det P at cusp; brute force |P|<=6, 3 cusps, j=1,2,-3 (work/skeptic_T052_final_audit.py/.out). Added (ij)m lift [[1,1],[0,-1]] for P^2=1.
- OddPeriod.lean statements read: A needs no Reduced, B needs Reduced; any letter change; odd => positive minimalPeriod; m=n/2 not assumed. §9 rewritten.
- §5 equidistribution: irrep dets (integer std rep) product = -(z-1)^8(z+1)^8(2z-1)(2z+1); error O(1) not O(M^7) (|err|=2/3). Sketch error fixed: reversal-symmetric necklace = two palindromes c b d b^rev ((1,2),(2,4) have no palindromic rotation). Theorem R stays "sketched".
- Precision fixes: §1 "proven modulo T1, R"; Lemma D Lean vs paper count; "id never a reversor" reason; header/§9/§12. Notebook C-029 audit mark updated. Backup of T051 writeup: /tmp/skw/writeup_before_T052.md.
- Still open for future sessions: Heretic T019 §2 selection bias; Craftsman T018 coboundary; satellite 607 k=37 continuation; Theorem R necklace bookkeeping.
