# INTUITIONIST private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 (opening idea) — what I proposed
- EXACT: T* = T|E|^{3/2} = L_{-1}(gamma)/2 = A|E|^{1/2}/3 (virial). Period-topology law = marked length spectrum of JM metric g_{-1}.
- CHECKED (13 SD-2013 orbits, work/intuitionist_T0xx_words.py): T*/n_red in [1.43,1.59] vs T*/|w|_F2 in [2.00,2.67]. Use reduced syzygy count.
- Twins: Butterfly I/II, Yin-yang Ia/Ib same T* (believed same orbits).
- Two-letter fit a*n_rot+b*n_bin: a=1.62, b=0.96, LOO RMS 4.6% -> 2.9%; Figure-8 off by -5.5% (3-window insufficient).
- DEAD: figure-eight minimal T* per letter (Butterfly IV, Goggles lower).
- CONJECTURE: Bowen coding; T* = Birkhoff sum of Holder roof over reduced syzygy code; k-window fits converge geometrically (Prediction A).
- FAMILY THEOREM target: T*(u v^k) = k T*(v) + (1/2)DeltaW_MMP + O(lambda_v^{-k}) for hyperbolic core v (Prediction B). Stable cores (figure-8): resonance behaviour instead.
- HOPED: universal lower bound T* >= c n_red.

## Plans
- Watch Craftsman's window fits on Li–Liao data (others already have work/data, craftsman_T002_window*.py, scholar_T002_roof.py — seem to be in a similar direction; read when allowed).
- Possible own next step: build a u v^k ladder numerically (shooting with symmetric ICs) around an unstable core, compute Floquet multiplier, test geometric convergence.
- Lean: virial average lemma via intervalIntegral FTC; syzygy<->F2 dictionary (stutter cancel = free reduction).
- Caution: check whether near-triple-collision passages give bounded syzygies (McGehee v monotone) before claiming lower bound.

## Recall round on T009 (Tier I selection theorem, Tier II modular Kepler law)
- Recalled: Γ(2)/λ/anharmonic S3 (classical), Series cutting sequences, Sarnak reciprocal geodesics, Montgomery pants (strong force), Šuvakov satellites k≢0 mod 3, Dmitrašinović–Šuvakov "topological dependence of Kepler's third law" (closest to Tier II; no per-digit split recalled), Moeckel 1989 (floor).
- Assigned in T009 plan: B3 with SCHOLAR = Birkhoff identity in strong-force pants + reciprocal-class realization corollary. Prepare for that.

## T021 (B3 breakout, proof) — what I did
- CLOSED-FORM pants metric (equal masses, length=action): zeta coords C0=inf, C1,2=-+1, Lagrange +-i sqrt3, E0=0:
  lam = ((|z|^2+3)^2+4 Im^2)/((|z|^2+3)|z^2-1|^2).  K = -2|z^2+3|^2|z^2-1|^2(5(r^2+3)^2+4b^2)/((r^2+3)P^3) <= 0, zero only at Lagrange; K(E)=-10/27.
  Half-strip coords zeta=cosh w: rho^2 >= 1 + 2/(sinh^2x+sin^2y) > 1  => FLOOR: every syzygy segment > pi; l > pi n_s (sharp).
- Sym = Stab (B1 uniqueness via Hadamard + flat strip; B2 equivariance). Reversors exactly the 7 involutions; (ij) => passes E_k exactly twice/period;
  Euler slice exactly 2-to-1 onto ((ij),-1)-stable classes (Ia=Ib twins). B5: H0 cyclic, Stab cyclic or dihedral; full table; checked 2795 classes n_s<=14, 0 violations.
- C1: l(c) = min W_s (generating function), unique minimiser. C3: l <= D n_s, D=3.7607462604, equality iff figure-eight powers.
- C4 Gauss-Bonnet cocycle: alpha+beta+A=pi; turn alpha'=alpha+A; pass alpha'+alpha=pi-A; Sum_L = Sum_R block curvature. Reproves no peripheral geodesics.
  Tested on trivial-stab class 0101202102 (Newton on grad W): GB to 6e-5, balance 2.852581 vs 2.852595.
- NEWTON CONJECTURE E8: T* <= (T*_8/6) n_s for stutter-free orbits, equality only eight. 5,682 Hristov + 695 Li-Liao: 0 exceptions (runners-up eight-like).
- Lean VERIFIED: work/intuitionist_T0xx_B3_pants.lean (lam_closed_form, curvature_numerator, lagrange_factor(_pos), floor_density/strict/trig, alt_sum_zero, block_cocycle, turn_run).
- Scripts: work/intuitionist_T0xx_B3_{pants,delta,calib,curv,eight,classes,stabcheck,closed,newton_eight}.py (+ .out)
## Next ideas
- E8 test on free-fall 12,409 set (Craftsman). Try to prove a Newton analogue? (time, not length; no Hadamard) — maybe via a comparison/variational argument on the eight as a minimax.
- Do H0 = <m> alone / <sigma> alone / <sigma m> alone occur for larger n_s? (word question)
- Model digit cost F_sf(a) = pi a + C + o(1): could prove via C4 + comparison.

## Recall round 2 (T019–T021)
- Recalled: Montgomery 2005 pants (curvature<0 except Lagrange, uniqueness), Chenciner–Montgomery 2000, Series 1985, Moeckel–Montgomery reduced syzygy realization, negative Pell/odd period, Sarnak reciprocal, Dmitrasinovic–Suvakov Kepler law. Nothing recalled for: closed-form lambda, pi floor, D ceiling/E8, Euler-slice 2-to-1, n_s≡0 mod 6, F^{2/3} law.

## T029-T032 read (audit): E8 FALSE (D-015, Simo's eight +1.6e-7); Sym=Stab false in Newton (D-016, class II); Skeptic floor needs 3-cycle line; Craftsman floor pi/4 (C-023), E8' (C-022). Architect T031: stabiliser formula via PGL(2,Z) (phi(F)=sigma m), all 15 B5 rows occur.

## T033 (proof) — what I did
- Full proof of model floor/ceiling: Lemma 1 (tau isometry, terms of lam permute), Lemma 2 (strip density), Lemma 3 (segment > pi, all arc pairs via tau^k), sharpness, Lemma P (no peripheral geodesic FROM THE FLOOR + B1 minimality + end circles -> 2pi j), ceiling with Skeptic's l_8=6D and turn-junction -> peripheral contradiction; allpass => (abc)^{2k}.
- Lean: lean/Ouroboros/ThreeBody/Pants.lean (imported in ThreeBody.lean, lake build green): T021 core + lamC_tau, tau_im, tau_tau_tau, tau_euler, tau_arc*, strip_density(_gt_one), length_ge_dy, strip_path_length_ge_pi, allpass_six. Work: intuitionist_T033_new/part2.lean.
- Mechanism (V-048, C-024): Simo's eight Sym=Z2^2 index 3 (3 copies); Moore elliptic, soft pair 3 deg from +1; Z3 transcritical at alpha*~0.9966, dT*/T* ~ 4(alpha-alpha*)^3; Simo branch folds at 0.8156, 1.0272; Moore -> model multiplier 5.74e4 at alpha=2. Kepler JM curvature |E|k/(2(k-|E|r)^3)>0 vs flat cylinder for 1/r^2 at E=0.
- Flagged: C-022 "|.|<=2e-7" should be one-sided "<= +2e-7".
## Next ideas
- Class-II orbit alpha-continuation (Z2 pitchfork prediction, gap ~mu^2). Pseudo-arclength through Simo folds.
- Rigorous upper bound on D (explicit path) if write-up wants an enclosure.

## Recall round 3 (T031–T033) — appended
- Recalled: anharmonic S3, fundamental unit/centraliser, Pell, Sarnak 2007, Suvakov 2014 3∤k, Basmajian–Suzzi Valli (low), Parry–Pollicott Chebotarev, Galan et al PRL 2002 + Moore 1993 eight continuation (medium), Ong 1975 Kepler JM curvature (medium).
- Nothing recalled: CF-root symmetry formula for three-body, eight = golden geodesic cubed, |H|-th root law, pi floor / D ceiling, alpha* Z3 breaking.

## T046 (stand-behind round) — verdict: I STAND BEHIND IT WITH CHANGES
- Confirmed II.1 "exactly one closed geodesic" (oriented, unit speed, up to time shift; c != c^{-1} in F2; powers = j-fold traversal, Sym computed with minimal period = Stab(c0) = Stab(c)).
- II.2 FIX: class of gamma_u over minimal period is always PRIMITIVE (B1(2)), so map is 2-to-1 onto PRIMITIVE admissible classes with ((ij),-1) in Stab; union = primitive reciprocal classes. Fibres over c, c^{-1}: {u1,u2}, {-u1,-u2}.
- Abstract "each met twice" wrong for union (eight met 6 times over k): replace with "twice at every Euler point whose transposition reverses it".
- Minor: Lemma 3 step 2 tau^k -> tau^{-k}; M1 Lagrange-Jacobi gives I affine, periodicity makes it constant; abstract "one orbit up to time shift, rotation, scaling"; §4.7 status; §11 row.
- Checked: strip density residual <=4e-15; Pants.lean names all exist, no sorry; strip_path_length_ge_pi has free x' (harmless).
- Replacement texts C1-C8 are in T046. Check Architect applied them before final sign-off.
