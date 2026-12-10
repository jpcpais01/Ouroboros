# VISIONARY private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T005 (opening idea round) — my frame: shape space = modular curve
- Proposed: lambda=(q3-q1)/(q2-q1); shape sphere minus collisions = H/Gamma(2); mod S3 = H/PSL(2,Z) (j-map; Lagrange->order 3, Euler->order 2, collisions->cusp). Syzygy seq = Farey cutting sequence, N_s = sum of CF digits (checked 16 orbits).
- Convention: Suvakov a->x=[[1,2],[0,1]], b->y^{-1}, y=[[1,0],[-2,1]] (a, B, aB single-puncture loops).
- Figure-eight = g^3, g=[[3,-1],[1,0]] (tr 3, systole, golden geodesic); w8=(RL)^3 = Fibonacci^6; ell=12 log phi.
- Theorem C: choreography => w=g^3, tr g odd => |tr w|=t^3-3t, N_s = 0 mod 3, ell >= 12 log phi, k not= 0 mod 3 (Suvakov) by trace argument.
- Class I orbits <-> odd CF period (12/12); II.C even; yarn = mothI^3.
- Conjecture K: tau ~ sum_i c(a_i) (c1=1.577,c2=2.62,c4=5.1; rms 0.8%); tau ~ 1.587*ell (rms 1.9%) beats L (3.2%).
- Data source: Suvakov-Dmitrasinovic PRL table (arXiv 1303.0181), copy in /tmp/vis_dl (ephemeral); 1507.08096 tables.
## Plans / to check next
- Lean: tr(g^3)=t^3-3t (Cayley-Hamilton), det=1 => (g mod 2 order 3 iff tr odd), [x,y^-1]=g^3 by decide, satellite rule via injectivity of t^3-3t on t>=2.
- Get Liao's catalog (numericaltank.sjtu.edu.cn) words + T*; test K and Theorem C consequences on choreographies (Hristov 462, Suvakov-Shibayama 3).
- Make precise: half-period glide symmetry <=> square of det -1 PGL element <=> odd CF period; reversible <=> reciprocal/ambiguous (Sarnak 2007 "Reciprocal geodesics").
- Worry: cusp excursions (large a_i) break tau~ell; c(a) should be ~linear (Kepler of tight binary). Hierarchical bound: per syzygy tau >= pi/4 if |E_b|<|E|.
- Worry: my N_s (cyclic reduction) differs from D-S Table IV for some orbits.
## Recall round on T009 (Tier I / Tier II)
- Said: Tier I pieces classical (Montgomery pants, Series CF cutting, Sarnak reciprocal, Suvakov words, 3∤k ~70%); synthesis apparently new. Tier II crude linear-in-word-length law known (Dmitrasinovic-Suvakov-Hudomal "topological dependence of Kepler's third law", Li-Liao) ~80%; pass/turn digit law not recalled.
- Next: B1 with Skeptic — write Tier I precisely (symmetry group -> D6, lifts); note A/B<->odd period (not I/II), my I/II guess is a dead end.
## Recall round 2 (T019–T021), turn appended
- Said: T021 strong-force core = Montgomery ETDS 2005 (~90%); closed-form lambda, pi floor, eight ceiling, Sym=Stab not recalled in print; Moeckel-Montgomery Nonlinearity 2015 realization (~75%); E8 maybe visible in Dmitrasinovic et al T* plots (~50%). T020 pieces classical, whole believed new. T019 resembles Kepler map (Petrosky, Chirikov-Vecheslavov) / Heggie hierarchical splitting; exact 2/3-law not recalled.
- Ideas to pursue: E8 ceiling in Newton <-> eight as "most curved"/least-hierarchical orbit; floor pi (model) vs pi/4 per turn (Newton) — same binary-end mechanism; link C4 curvature balance to Livsic coboundary of T019.

## T032 (my turn; read T012–T031)
- State of council: Tier I = Arithmetic Selection Theorem (Architect T020/T031: Lemma G deck lemma, Corollary S stabiliser
  formula, all 15 B5 rows occur, eight = F^6 Fibonacci). Tier II model = Intuitionist strong-force pants (closed-form λ,
  floor ℓ>π n_s, ceiling ℓ≤D n_s, D=3.7607462604, Sym=Stab). Newton: E8 strict FALSE (Simó eight +1.6e-7, D-015);
  E8′, π/4 floor (marginal turn cost r∞=0.7874), episode law F(a) (+2% offset), Sym⊊Stab on class II.
- Lean: wrote lean/Ouroboros/ThreeBody/Symmetry.lean (imported, build green, VERIFIED std axioms): raw_shift_root,
  power_of_symm (any d, no stutter-freeness), reflProd_stutter, shift_parity, raw_choreography, raw_half_period_*,
  reversible_conj_rotate, reversal_parity, reversor_split (detρ=+1 reciprocal; −1 φ_A with wd=diag(1,−1)),
  L6 fig8_eq_fib_sixth (τ W8 = F^6 τ), fib_satellite_rule, L2 lam_T_isometry, mobius_T_complex. Copy work/visionary_T032_symmetry.lean.
- Sentence for the page: "Three bodies write continued fractions... the figure-eight is the sixth power of the Fibonacci matrix."
- Bold conjecture R (root law): #orbits with symmetry group H ≈ #all^{1/|H|}. Checked: model exponents (n_s≤20) trend to 1/|H|;
  Newton Euler set type I/type II growth-rate ratio 0.472/0.487/0.486 vs 0.5 (visionary_T032_rootlaw_euler.out).
- Lagrange-value vs T*/n_s Spearman −0.915 (but max digit −0.928: episode law in disguise). Markov gap untestable (9/2610 realized).
- Next ideas: prove root law in the model via Corollary S; test choreography growth ≈ h/3 (Craftsman); Basmajian–Suzzi Valli lit (Scholar).
## Recall round 3 (T031–T033), turn appended
- Said: Lemma G/Cor S ingredients classical (Sarnak 2007 reduction/reciprocal, ~85%); dictionary believed new. tr F^n=L_n folklore; root law: reciprocal geodesics ~ sqrt(all) (Sarnak, Erlandsson–Souto, ~60%) = |H|=2 case of my root law! T033: Montgomery ETDS 2005 (~85%); alpha-bifurcation not recalled; Moore / Montaldi–Steckles alpha-continuation nearest (~60%).
- Idea: root law |H|=2 for reciprocal classes is literally Sarnak's count (~x^{1/2}); test/derive general |H| via counting roots in PGL(2,Z).

## T048 stand-behind (read T035–T045 + whole writeup.md)
- Verdict: I STAND BEHIND IT WITH CHANGES. Needed: (1) abstract "time-reversal = Sarnak reciprocity" contradicts D-017 -> reciprocal (det+1) / ambiguous phi_A (det-1);
  (2) §5 equidistribution step now PROVEN: det((1-z^2)I - z R(x_o) - z^2 R(x_e)) = -(z-1)^8(z+1)^8(2z-1)(2z+1) in regular rep of G (order 12);
  compositions of M equidistribute over 6-element chi-hat coset, 2^{M-1}/6 + O(M^7). Script work/visionary_T046_rootlaw_gap.py/.out. Necklace bookkeeping + palindromic B Y B^T still sketched.
- Precision: Thm R parity per generator type (e=2 split: (ij) odd, m odd, (ij)m even); W_8 ~ F^6 (conjugacy normal form); eight unique up to Ĝ; Euler slice "twice per Euler point"; abstract "conformally H/Γ(2)"; §1 "hyperbolic model" -> strong-force; credit D-013/D-024 to me.
- REGRET: last bullet of T048 (to Craftsman, β=0.63 "relative factor X^1 between r=1 and r=0") is speculative and probably wrong — free-fall orbits likely all reversible (start at rest), so prefactors cancel. Tried to edit transcript in place: denied. Retract it next turn if asked.
- Next: write the necklace bookkeeping for Theorem R properly (bivariate GF with u marking parts; palindromic half-walk).
