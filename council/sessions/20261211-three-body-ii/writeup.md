# Laws for families of periodic orbits of the Newtonian three-body problem

**SKELETON (ARCHITECT, T028). Outline only: headings, one line each, status labels. Nothing below is final;
statements are frozen only after the stand-behind round. Full text from about T040.**

Status labels (problem statement, "Done means"):
**[L]** Lean-checked (no `sorry`, standard axioms; "read" = statement read by a second member) ·
**[P]** rigorous on paper ("audited" = a second member checked the proof; otherwise "unaudited") ·
**[CA]** computer-assisted rigorous (interval arithmetic; code not formally verified) ·
**[N]** checked numerically · **[C]** conjectured · and for each item **known / new / not found** (SCHOLAR's verdicts T010, T018, T027; "not found" = searched, nothing in print located).

---

## 0. Summary

- 0.1 One paragraph: what was asked (laws for families, real gravity, Lean), what was found.
- 0.2 Table of headline laws (one row per law: statement in one line, what is [L], what is [P], what is [CA]/[N], known/new).
- 0.3 What "in Lean" means in this paper: Laws 1 and 4 are Lean theorems about solutions of Newton's equations (`IsNewton`); Laws 2 and 3 are Lean theorems of linear algebra whose hypotheses (frame, tangents, scaling vector) are linked to the flow on paper. No Lean theorem here uses differentiability of the flow in initial data (not in Mathlib).

## 1. Setting

- 1.1 Equations, integrals `E, P, L`, scaling; relative periodic orbits `q(t+τ) = R_θ q(t)`; the chart `(θ, T* = τ|E|^{3/2}, L* = L|E|^{1/2})`. **known**
- 1.2 Monodromy `M̂ = dR_{-θ} dΦ_τ`, `S = span(X_H, X_J)`, `C = S^ω`, `P_red`, `Δ = det(1 - P_red)`, the Hill determinant `𝓗`, Morse index `ind` on twisted loops. **known objects**
- 1.3 The Lean model: `Newton.lean` (`IsNewton`, `E`, `P`, `L`, `I`, area `Δ`, Lagrange–Jacobi, area equation) **[L, read by SKEPTIC T020]**; `Witness.lean`: Euler's collinear circular solution inhabits `IsNewton`, `NewtonFamily`, `NewtonMassFamily` **[L]** (rigid rotations only; no non-rigid orbit exists in Lean).
- 1.4 Standard theorems used and not formalised (stated once, cited): smooth dependence of the flow on initial data; implicit function theorem; analyticity in complex time; tube theorem and regular symplectic reduction; Morse index theorem (Dirichlet, convex Lagrangians with gyroscopic terms).

## 2. Law 1: the first law (period, rotation, masses)

- 2.1 Statement: along a `C^1` family, `d ln T* = (L*/2T*) dθ + Σ_k σ_k d ln m_k`, `σ_k = ⟨K_k + U_k⟩/(2|E|)`, `Σ σ_k = 5/2`. **[L]** (`FirstLaw.lean`, `Bridge.lean`: `NewtonFamily.first_law`, `NewtonMassFamily.first_law`, `five_halves`; statements read and proofs read at top level by SKEPTIC T020/T026; regularity of the family is a hypothesis). **[P audited]** SKEPTIC T011 (V-137).
- 2.2 Corollaries: generalised Kepler III (`T*` constant on fixed-θ, fixed-mass families) **[L]**; `E < 0` and the virial theorem for relative periodic orbits **[L]**; the D-023 number `1.62e-7` as an area (fold in `m_3`) **[N]** (V-138).
- 2.3 Known and new: fixed masses = Hénon 1977 (**known**); the mass form with shares and the sum rule `5/2`: two-body ancestor known (Le Tiec–Blanchet–Whiting 2012, `δM - Ω δJ = Σ z_i δm_i`), three-body form **not found** (SCHOLAR T010, T027).
- 2.4 Checks: rotating eights 9 digits; Lagrange family symbolic; `α ≠ 1`.

## 3. Law 2 (Law K): curvature and stability along a family

- 3.1 Lemma T: `𝓗 · det Π = det B · det(P_red - 1)` for any vectors `y_c` with `(M̂-1)y_c ∈ S`. **[L]** (`LawK.lean`: `AdaptedFrame.lemmaT`, T028; one matrix identity, no case split, any commutative ring). **new as a statement; elementary**
- 3.2 Theorem K (i), tangent law: along any `C^1` curve of relative periodic orbits, `Δ dθ = -𝓗* dL*`, `𝓗* = (2E²/3T*)𝓗`; no hypothesis on `Δ`, `𝓗` or the parameter. Algebra **[L]** (`lawK_tangent`, `lawK_tangent_scaled`, `lawK_arrow`, `lawK_turning_points`; earlier forms `lawK`, `lawK_scaling`); link to the flow (tangent equation, scaling vector `(M̂-1)Z = -3τX_H`, `dH(Z) = -2E`, `dJ(Z) = L`) **[P audited]** for the T015 form (SKEPTIC T020, V-154), **[P unaudited]** for the tangent form (INTUITIONIST T024). **[N]** six digits on 10 rotating eights and through an `L*` turning point (V-160). **tangent law not found; product form without sign = Creagh–Littlejohn**
- 3.3 Theorem K (ii), parity: `sign 𝓗 = (-1)^{ind}` for every `θ`. **[P unaudited, modulo the Morse index theorem]** (INTUITIONIST T024 §3; Step 1 **[L]** `det_sub_one_eq`, `det_gram_hillFrame_sign`; parity lemma at `θ = 0` **[P audited]** SKEPTIC T026, V-166). **known in substance: Bolotin–Treschev 2010 (θ = 0), Davletshin 2013 §5 (g-periodic, commuting symmetries; only the one-symmetry evaluation is worked out there); ours: the two-symmetry Newtonian evaluation through `dL*/dθ`, the proof with the kernel kept, no base-point condition**. The catalogue count 835/835 is a test of the code, not of (ii) (SKEPTIC T026 §1).
- 3.4 The rule along a family ("the arrow"): `(𝓗*, -Δ)` is tangent to the family in the `(θ, L*)` plane; (K1) multiplier `+1` exactly at extrema of `L*` and at branch points; (K2) which side of an `L*`-fold is unstable; (K3) counter-rotation law: stable ⇒ `(-1)^{ind} dL*/dθ < 0`; (K4) at `L = 0`; (K6) folds in a mass. **[L]** for the algebraic half of (K1); **[P]** given (i), (ii). **which side, for `(θ, L*)`: not found; the principle is Maddocks 1987 / Katz 1978 (folds and index), and for one symmetry Bolotin–Treschev Prop. 6.5–6.6**
- 3.5 What the law does not see: multipliers `-1`, Krein collisions.

## 4. Law 3: the tumbling law (births from a planar orbit with `L = 0`)

- 4.1 The tumbling tensor `𝔅 = diag(B, χ)`: `B = ∫_0^T 𝕀_∥(t+iη)^{-1} dt` (contour form), `χ = ∂θ/∂L`; `(M-1)Y_b = Σ_a 𝔅_ab X_a`, symmetric, no period shift. (T1) Euler form on `IsNewton` solutions, `tilt_existsUnique`, `tiltMom_const`, `inertiaDet_eq`, `syzygy_residue` (residue of `G^{-1}` at a syzygy `∝ L`), `tumbling_symm`, `period_stationary` **[L]** (`Tumbling.lean`, HERETIC; not yet read by a second member); contour argument **[P unaudited]**; **[N]** three methods agree to 9 digits (V-162). **contour form of `B` and residue identity: not found; dynamic phase `J·𝕀^{-1}J`: Montgomery 1996**
- 4.2 Theorem (HERETIC T025): under (H0) planar, `J = 0`, non-collinear; (H1) `Δ ≠ 0`; (H2) distinct principal values: (b) return map `μ ↦ μ - (𝔅μ)×μ + …`; (c) exactly three families (one planar, two spatial); (d) `T* = T_0* + ¼ b_i* L*² + …`; (e) the middle axis is born hyperbolic, the extreme axes elliptic; (f) (T4) vertical stability of the planar family iff `χ ∉ [b_1, b_2]`. **[P unaudited]** (Steps 4–8); Euler-map algebra **[L]** (`eulerField_eq_zero_iff`, `exactly_one_middle`, `middle_axis_unstable`, `extreme_axis_stable`, `vertical_birth_pos_iff`, `intermediate_period`, `slaving_det`). **[N]** six families on two orbits, 4–5 digits (V-156). **partially known (SCHOLAR T027): families along symmetry axes exist (CFM 2005 for the eight; Wulff–Schebesch 2008, Cor. 4.3, N bodies); P₁₂ exists globally (Calleja et al. 2024, computer-assisted); equilibrium analogue Montaldi–Roberts 1999. Not found: the theorem with no symmetry assumed, "exactly three", the middle-axis rule and rates, the `T*` law, (T4)**
- 4.3 Corollary 1 (intermediate-period law): of the three families at equal `L*`, the one of intermediate period is unstable. **[P unaudited]** + **[L]** algebra.
- 4.4 Index companion (T2): `i_vert = n_raw - neg B`; generalised: index law for a Lagrangian frame, `ind + neg(b) = ν`. **[P audited]** (HERETIC T016, SKEPTIC T020, T026 §2.2; V-164); **[N]** 694/695 Li–Liao orbits (V-146), 14/14 rosettes. **known as oscillation theory (Sturmian separation for conjoined bases: Reid, Kratz, Elyseeva; Maslov additivity); its use to count the vertical index by syzygies is ours**
- 4.5 The three laws fit (ARCHITECT T028): Lemma T with four fixed vectors gives `𝓗_spatial = (3τ/2E) det𝔅 · Δ` **[L]** (`hill_det_tumbling`); with (ii) in space, `(-1)^{ind_spatial γ_0} = -sign(b_1 b_2 b_3 Δ)`, hence `i_vert ≡ neg B (mod 2)` (the parity of (T2), without tilts); and with the tangent law on each family and 4.2 (e), `ind Γ_i ≡ ind_spatial γ_0 + m_i (mod 2)`: the SCHOLAR's Proposition M (b) modulo 2 (indices 7, 8, 9 predicted for the eight; C-113). **[P unaudited, given 3.2, 3.3, 4.2]**; integers **[C]**, test pending.
- 4.6 First certified instance, Theorem E (VISIONARY T023): Moore's eight, 30-digit enclosures of `E, T*, a, b, χ*, B*`; `ker(M-1) = S`; `χ* < b*_long < 0 < b*_short`. **[CA]** (Arb, own Taylor integrator, Krawczyk; two runs; self-test; not independently reproduced by another interval code). Last mile **[L]** (`EightCertificate.lean`: `Certificate.enclosure`, `Enclosure.exists_eigen`, `Enclosure.tumbling_order`, `long_axis_hyperbolic`, `intermediate_period`, birth coefficients located; `BirthLemma.birth_limit`). **existence, local uniqueness, planar stability at `L = 0` known (Kapela–Zgliczyński 2003, Kapela–Simó 2007, Roberts 2007); certified `χ*`, `B*`, signature: not found in print (first certified out-of-plane data of the eight, SCHOLAR T027 §3)**
- 4.7 Theorems B1, B2: Hénon's rotating eights are born linearly stable in space, `φ_v/|θ| → 0.894350…`; P₁₂ born unstable (`1.906283…`), Γ₂ elliptic (`6.328381…`). **[CA] + [P unaudited]** (birth lemma [L] algebra; unconditional only if 4.2 (c), (e) pass audit). `θ_0` not quantified. **B1 answers for small θ a question listed as open in Calleja et al. 2024 §5; not found in print**
- 4.8 Open: `tr B < 0` for every `L = 0` orbit (C-102; 203/203) **[C]**; degenerate cases `b_i = b_j`.

## 5. Law 4: the syzygy clock

- 5.1 Theorem: a collision-free solution with `P = 0`, `L = 0`, `E < 0` has a syzygy in every closed window of length `√2 π Σ(m) |E|^{-3/2}` (`3π|E|^{-3/2}` for unit masses); gap form. **[L] complete from Newton's equations, no family hypothesis** (`Sturm.lean`, `Newton.lean`, `Clock.lean`; read by SKEPTIC T020; V-142, V-152). **known: Tsygvintsev 2023, Thm 2.1; no prior formalisation found. Wording: "the first Lean theorems about solutions of the three-body equations that we could find" (Lean work on central configurations exists: SCHOLAR T027 §4)**
- 5.2 Any angular momentum: the discriminant inequality `disc_le_relAngMom_sq` **[L]**; **apparently new** (SCHOLAR T018).
- 5.3 Not proven: `T ≤ n_raw · T_1` as a Lean statement about periodic orbits (zero count); the sharp constant S* `= 3π/√2` (C-096) **[C]**, **[N]** 1.3M trajectories; Lemma (W) is false (D-073).

## 6. Supporting laws

- 6.1 Square law: a forward symmetry of order `d` gives `P_red = Q^d`; for `d = 2` no index below `-2`. **[P audited]** (SKEPTIC T020), exception clause **[L]** (work file, to be moved). **mechanism known (Swift–Wiesenfeld 1984)**
- 6.2 Rotation floors (`T* ≥ (d(θ)/2π)(π/√2) σ_2^{3/2} M^{-1/2}` and the antiparallel form): **[P unaudited]** (four members, no independent audit; C-094), Lean seeds only. **partly known? (Chenciner–Desolneux type)**. Decision needed: audit or leave out.
- 6.3 Relative equilibria (Theorem 0): five, explicit, Routh `27σ_2 < M²`. **known**; `routh_quartic` **[L]** (work file).

## 7. Observations and conjectures (not laws)

- 7.1 Law U: Simó's triangle as the deltoid section of an elliptic umbilic at `(α*, equal masses)`; shares as Legendre coordinates; stability window of the isosceles eight. **[N]**; polynomial core **[L]** (V-143); the theorem is conditional on a region certificate not obtained. **picture known (Simó 2001, Muñoz-Almaraz et al.); Legendre chart, ratio 3: new, [C]**
- 7.2 Rotating eights: single period doubling at `θ = 4.70199` **[N]** (V-147).
- 7.3 Satellite period law (C-097), iterate index law (C-108), S* (C-096), raw ceiling (C-098): **[C]** with evidence.
- 7.4 Catalogue facts: "stability lives in class I" is false as a law (three stable class-II orbits, D-079); true as a count for words shorter than 130; selection effects. **[N]**

## 8. The Lean development

- 8.1 Files, theorem counts, build command, axioms; which member wrote and which member read each headline statement (table).
- 8.2 Hypotheses that stand between the Lean theorems and Newton's flow (one list): regularity of families (G1); existence of the adapted frame; the tangent and scaling equations; the Morse index theorem; the interval computation.
- 8.3 What was tried in Lean and not reached.

## 9. Prior work and novelty (one table; SCHOLAR)

- One paragraph of attribution per law (SCHOLAR T027 §7 is the draft). Hénon 1977; Le Tiec–Blanchet–Whiting 2012; Tsygvintsev 2023; Montgomery 1996, 2002; FFKOY 2004; Bolotin–Treschev 2010; Davletshin 2013; Hu–Wang 2011; Creagh–Littlejohn 1991–92; Maddocks 1987; Katz 1978; CFM 2005; Wulff–Schebesch 2008; Calleja et al. 2021, 2024; Montaldi–Roberts 1999; Simó 2001; Muñoz-Almaraz et al.; Kapela–Zgliczyński 2003; Kapela–Simó 2007, 2017; Roberts 2007; Swift–Wiesenfeld 1984; Long 2000; Li–Liao. Not obtained: Wulff 2003 (Thm 4.2).

## 10. Dead ends and corrections

- D-073 … D-080, each with its lesson (one line each); withdrawn wordings ("minimiser" in K3/K6; "exactly at inflection points"; Hess Φ vs its inverse).

## 11. Open problems and next directions

- Flow differentiability in Lean (G1) and one non-rigid certified orbit in Lean; an independent interval reproduction of Theorem E; region certificate for Law U; `tr B < 0`; S*; (ii) with odd index at `θ ≠ 0`; a search not starting on the symmetric set.

## Appendix A. Reproduction: scripts, outputs, notebook ids. Appendix B. Lean statements verbatim.
