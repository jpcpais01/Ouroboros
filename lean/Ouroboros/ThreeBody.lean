import Ouroboros.ThreeBody.Modular
import Ouroboros.ThreeBody.Syzygy
import Ouroboros.ThreeBody.Reversor
import Ouroboros.ThreeBody.Letters
import Ouroboros.ThreeBody.Pants
import Ouroboros.ThreeBody.Symmetry
import Ouroboros.ThreeBody.Parity
import Ouroboros.ThreeBody.OddPeriod
import Ouroboros.ThreeBody.Sturm
import Ouroboros.ThreeBody.Newton
import Ouroboros.ThreeBody.Clock
import Ouroboros.ThreeBody.FirstLaw
import Ouroboros.ThreeBody.Bridge
import Ouroboros.ThreeBody.Tumbling
import Ouroboros.ThreeBody.LawK
import Ouroboros.ThreeBody.EightCertificate
import Ouroboros.ThreeBody.EightCertificateRunB
import Ouroboros.ThreeBody.Witness

/-!
# Three-body problem (session 20261210-three-body): Tier I, combinatorial and algebraic core

* `Ouroboros.ThreeBody.Modular`  : `SL(2,ℤ)` mod 2, traces of cubes, the choreography / satellite rule,
  the figure-eight class as a cube, continued-fraction determinants.
* `Ouroboros.ThreeBody.Syzygy`   : cyclic syzygy sequences: passes/turns, `|w_k| = n_s - m_k`,
  cyclic reducedness of `w_k`, symmetry invariance, Lemma D (cutting letters), `P` even.
* `Ouroboros.ThreeBody.Reversor` : abstract reversor lemma and the half-word form of symmetric words.
* `Ouroboros.ThreeBody.Letters`  : the letter map as the `π₁(Θ) ≅ F₂` isomorphism (combinatorial form),
  Series coding (reflection product conjugate to the `L/R` cutting product), and symmetries of the
  syzygy sequence as powers: choreography ⇒ odd cube, A/B half-period ⇒ square of a det `-1` element.
* `Ouroboros.ThreeBody.Symmetry` : the Skeptic's T029 repairs. (B) at the raw-crossing level
  (`W(a·π(a)⋯π^{d-1}(a)) = ±(W(a)μ_π)^d`, `(-1)^{N/d} = χ`, `det h = det ρ`, stutters invisible), and (C′)
  reversors with a rotation: `det ρ = +1` ⇒ reciprocal class, `det ρ = -1` ⇒ class fixed by Sarnak's `φ_A`.
* `Ouroboros.ThreeBody.Pants`    : the strong-force pants metric in the `ζ` chart (INTUITIONIST T021/T033):
  closed-form conformal factor and curvature numerator; the 3-cycle `τ ζ = (ζ+3)/(1-ζ)` is an isometry that
  preserves hemispheres and cycles the arcs; half-strip density `ρ > 1`, so a segment between adjacent arcs
  has length `≥ π`; all-pass syzygy sequences are `(abc)^{2k}` (ceiling equality case).
* `Ouroboros.ThreeBody.Parity`   : the orientation character `χ̂(h) = det h · sgn(h mod 2)` (SKEPTIC T041):
  a class function with `χ̂(W(s)) = (-1)^{|s|}`, `χ̂(∏[[a,1],[1,0]]) = (-1)^{Σa}`; parity transfer from the raw
  root to the CF root (the reduced-level parity clause of Theorem I.1 without twisted cyclic reduction).
* `Ouroboros.ThreeBody.OddPeriod`: (B2a) without reduction theory (ARCHITECT, L5): an antiholomorphic half
  period (class A: `π = id`, `n_s/2` odd; class B: `π` a transposition, `n_s/2` even) makes the cutting word
  anti-periodic, so the CF digit (run-length) sequence has odd primitive period; `det h_α = -1`.

## Session 20261211-three-body-ii: analytic core (Newton's equations)

* `Ouroboros.ThreeBody.Sturm`    : Sturm comparison on a closed window (`sturm_window`).
* `Ouroboros.ThreeBody.Newton`   : the planar three-body equations (`IsNewton`), `K`, `U`, `E`, `P`, `L`, `I`,
  the area `Δ`; conservation of `P`, `L`, `E`; Lagrange–Jacobi `Ï = 4K - 2U`; the area equation
  `Δ̈ = -Q Δ + 2 Δ₂`.
* `Ouroboros.ThreeBody.Clock`    : the syzygy clock (Tsygvintsev 2023, Thm 2.1), all positive masses: a
  collision-free solution with `P = 0`, `L = 0`, `E < 0` has a syzygy in every closed window of length
  `√2 π Σ(m) |E|^{-3/2}` (`3π |E|^{-3/2}` for unit masses).
* `Ouroboros.ThreeBody.FirstLaw` : (INTUITIONIST) abstract homogeneous potential on an inner product
  space: Euler, Lagrange–Jacobi, energy, `E < 0`, virial; the scaling Noether identity for Jacobi fields
  and the first law of relative periodic families `dT*/ds = |E|^{p-1} ((2-α)/(2α)) (L θ' - ∫₀^τ δV dt)`, `p = (2+α)/(2α)`; Hénon's
  relation and the period–angle Jacobian.
* `Ouroboros.ThreeBody.Bridge`   : `IsNewton ⇒ IsSolution` in mass-weighted coordinates; the first law,
  `E < 0`, the virial theorem and Kepler III as theorems about three-body orbits; the mass form of the
  first law with the shares `⟨K_i + U_i⟩`, and the sum rule `Σ ∫(K_i + U_i) = 5|E|τ`.
* `Ouroboros.ThreeBody.Tumbling` : (HERETIC) the tumbling law, Lean-reachable core.  (T1): a vertical
  variation of three bodies is a tilt `ζ = c · q` (`tilt_existsUnique`), and along an `IsNewton` solution
  its momentum `p = G ċ` obeys Euler's equation `ṗ = L Jr ċ` (`tiltMom_hasDerivAt`), so `p` is constant at
  `L = 0` (`tiltMom_const`); `det G = (m₀m₁m₂/M) Δ²`.  Euler map: the tumbling tensor is symmetric
  (`tumbling_symm`), the zeros of `(𝔅 j) × j` are the principal axes (`eulerField_eq_zero_iff`), the
  middle axis is hyperbolic and the extreme ones elliptic (`middle_axis_unstable`, `extreme_axis_stable`),
  and (T4) `vertical_birth_pos_iff`.
* `Ouroboros.ThreeBody.LawK`     : (ARCHITECT T022) Law K (i), the linear algebra.  Lemma A in an adapted frame
  `(X_a ; Y_a ; w_i)` of a symplectic map with fixed vectors: Hénon's relation from symplecticity, `M - 1`
  kills `S` and lands in `C = S^ω`, `𝓗 = det B · det (P_red - 1)` (Schur form for arbitrary duals); with
  `FirstLaw.henon_jacobian`: the first law re-derived and `det (1 - P_red) = -(2E²/3T*) 𝓗 dL*/dθ`; `𝓗` is
  frame-independent (`det_hillMatrix_indep`); the form with the scaling vector instead of a two-parameter
  family (`lawK_scaling`, `lawK_isoenergetic`).  The Hill brick: `det (M - 1) = (-1)^n det B det S`, `S`
  symmetric, the block-triangular Gram matrix of `ω((M - 1)u, v)` and its sign.  The frame, the family
  tangents and the scaling family (or the scaling vector) are hypotheses.
  (T028) Lemma T (INTUITIONIST T024): for any vectors `y_c` with `(M - 1) y_c = Σ B_ca X_a` and pairing matrix
  `Π_ac = ω(X_a, y_c)`, `𝓗 · det Π = det B · det (P_red - 1)` with no invertibility hypothesis (`lemmaT`); the
  tangent form of Law K (i) along a curve of relative periodic orbits, `Δ · θ' = -𝓗* · (L*)'`
  (`lawK_tangent`, `lawK_tangent_scaled`), the arrow (`lawK_arrow`), the two kinds of turning point
  (`lawK_turning_points`), and the Hill determinant at zero angular momentum through the tumbling tensor,
  `𝓗 · e = c · det 𝔅 · det (P_red - 1)` (`hill_det_tumbling`).
* `Ouroboros.ThreeBody.EightCertificate` : (VISIONARY T023; last section ARCHITECT T028) the last mile of the
  interval certificate for Moore's eight.  From enclosures of `B*` and `χ` (numbers; hypotheses): the
  eigenvalues of `B*` exist and are located, `χ < b_long < 0 < b_short` (`Enclosure.tumbling_order`), so in the
  terms of `Tumbling` the long axis is the middle one (hyperbolic) and the normal and short axes are extreme
  (elliptic); the three birth coefficients are located; the birth lemma `2 - tr Q = det (Q - 1)` and its
  limit (`BirthLemma.birth_limit`).  Nothing about a differential equation is proved in that file.
* `Ouroboros.ThreeBody.EightCertificateRunB` : (VISIONARY T033) the step "computed intervals ⟹ printed table":
  the exact, outward-rounded endpoints of run B of the interval computation (numbers; hypotheses) imply
  `Certificate` (`certificate_of_runB`) and hence the tumbling order (`runB_tumbling_order`); `Certificate` is
  satisfiable (`certificate_nonempty`) and does not follow from the 30-digit strings of the first JSON file
  (`certificate_sharp`).  Nothing about a differential equation is proved in that file.
* `Ouroboros.ThreeBody.Witness`  : (SKEPTIC T026) `IsNewton`, `NewtonFamily` and `NewtonMassFamily` are
  inhabited (Euler's collinear circular solution and two families through it), so the first laws of
  `Bridge` are not vacuous.  Both witnesses are rigid rotations.
-/
