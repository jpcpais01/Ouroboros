import Mathlib
import Ouroboros.ThreeBody.Tumbling

/-!
# Last mile of the computer-assisted certificate for Moore's figure-eight (VISIONARY, T023)

(Library copy of `council/sessions/20261211-three-body-ii/work/visionary_T022_tumbling_order.lean`, moved here by
the ARCHITECT at T028 with the namespaces renamed to `Ouroboros.ThreeBody.EightCertificate` and
`Ouroboros.ThreeBody.BirthLemma`; the VISIONARY's statements and proofs are unchanged.  The last section,
"The certificate and the tumbling law", is the ARCHITECT's: it connects the enclosures to the stability
alternatives of `Ouroboros.ThreeBody.Tumbling`.)

The interval computation `visionary_T022_eight.py` (Arb ball arithmetic, rigorous Taylor
integrator, Krawczyk test) encloses, for the equal-mass Newtonian figure-eight:

* the scale-free in-plane tumbling tensor `B* = [[bxx, bxy], [byx, byy]]`
  (`Δc = B p` per period; `bxx` belongs to tilts about the short axis, `byy` to the long axis);
* the planar response `χ = dθ/dL*` of Hénon's rotating family.

This file proves, from those enclosures alone (the hypotheses below are implied by the
certificate, with a margin of fifteen orders of magnitude), the statements the council uses:

* `B*` has one negative and one positive eigenvalue, each located to 13 digits;
* `χ < b_long < 0 < b_short`: the tensor `diag(B*, χ)` has signature `(-,-,+)` and its middle
  eigenvalue belongs to the long in-plane axis;
* `det (B* - χ) > 0` and `tr (B* - χ) > 0`: `χ` lies outside `[b_long, b_short]` (the sign in (T4));
* `κ = 1/χ` is negative and located to 13 digits (non-degeneracy inputs `κ ≠ 0`, `χ ≠ 0`).

Nothing about differential equations is proved here: the hypotheses are numbers.
-/

namespace Ouroboros.ThreeBody.EightCertificate

/-- The enclosures delivered by the interval computation (weakened to 15 digits). -/
structure Enclosure (bxx bxy byx byy χ : ℝ) : Prop where
  xx_lo : (1.460012776469263 : ℝ) ≤ bxx
  xx_hi : bxx ≤ 1.460012776469264
  yy_lo : (-3.934851531355182 : ℝ) ≤ byy
  yy_hi : byy ≤ -3.934851531355181
  xy : |bxy| ≤ 1e-30
  yx : |byx| ≤ 1e-30
  chi_lo : (-14.364051305901271 : ℝ) ≤ χ
  chi_hi : χ ≤ -14.364051305901270

variable {bxx bxy byx byy χ : ℝ}

theorem Enclosure.off_small (h : Enclosure bxx bxy byx byy χ) : |bxy * byx| ≤ 1e-60 := by
  rw [abs_mul]
  calc |bxy| * |byx| ≤ 1e-30 * 1e-30 :=
        mul_le_mul h.xy h.yx (abs_nonneg _) (by norm_num)
    _ = 1e-60 := by norm_num

/-- `det B* < 0`: one eigenvalue of each sign. -/
theorem Enclosure.det_neg (h : Enclosure bxx bxy byx byy χ) : bxx * byy - bxy * byx < 0 := by
  have ho := abs_le.mp h.off_small
  have h1 : bxx * byy ≤ 1 * (-3) := by
    nlinarith [h.xx_lo, h.xx_hi, h.yy_lo, h.yy_hi]
  linarith [ho.1, ho.2]

/-- Every root of the characteristic polynomial of `B*` lies in one of two intervals of
length `10⁻¹³`. -/
theorem Enclosure.eigen_loc (h : Enclosure bxx bxy byx byy χ) (μ : ℝ)
    (hμ : (bxx - μ) * (byy - μ) - bxy * byx = 0) :
    ((1.4600127764692 : ℝ) < μ ∧ μ < 1.4600127764693) ∨
      ((-3.9348515313552 : ℝ) < μ ∧ μ < -3.9348515313551) := by
  have ho := abs_le.mp h.off_small
  have hxl := h.xx_lo; have hxh := h.xx_hi; have hyl := h.yy_lo; have hyh := h.yy_hi
  by_contra hne
  push Not at hne
  obtain ⟨hA, hB⟩ := hne
  rcases le_or_gt μ (-3.9348515313552) with c1 | c1
  · -- both factors positive
    have f1 : (5 : ℝ) ≤ bxx - μ := by linarith
    have f2 : (1e-14 : ℝ) ≤ byy - μ := by linarith
    have := mul_le_mul f1 f2 (by norm_num) (by linarith)
    norm_num at this ho
    linarith [ho.1, ho.2]
  · have c2 := hB c1
    rcases le_or_gt μ (1.4600127764692) with c3 | c3
    · -- factors of opposite sign
      have f1 : (1e-14 : ℝ) ≤ bxx - μ := by linarith
      have f2 : (1e-14 : ℝ) ≤ μ - byy := by linarith
      have := mul_le_mul f1 f2 (by norm_num) (by linarith)
      norm_num at this ho
      nlinarith [ho.1, ho.2]
    · have c4 := hA c3
      -- both factors negative
      have f1 : (1e-14 : ℝ) ≤ μ - bxx := by linarith
      have f2 : (5 : ℝ) ≤ μ - byy := by linarith
      have := mul_le_mul f1 f2 (by norm_num) (by linarith)
      norm_num at this ho
      nlinarith [ho.1, ho.2]

/-- The order `χ < b_long < 0 < b_short` in eigenvalue form: every eigenvalue `μ` of `B*`
satisfies `χ < μ`, and it is either the positive one (short axis) or the negative one
(long axis), which lies strictly between `χ` and `0`. -/
theorem Enclosure.order (h : Enclosure bxx bxy byx byy χ) (μ : ℝ)
    (hμ : (bxx - μ) * (byy - μ) - bxy * byx = 0) :
    (0 < μ ∧ χ < μ) ∨ (χ < μ ∧ μ < 0) := by
  have hc := h.chi_hi
  rcases h.eigen_loc μ hμ with ⟨a, _⟩ | ⟨a, b⟩
  · left; constructor <;> linarith
  · right; constructor <;> linarith

/-- `χ` lies below both eigenvalues: `det (B* - χ) > 0` and `tr (B* - χ) > 0`.
This is the sign of the coefficient in the HERETIC's (T4). -/
theorem Enclosure.chi_outside (h : Enclosure bxx bxy byx byy χ) :
    0 < (bxx - χ) * (byy - χ) - bxy * byx ∧ 0 < (bxx - χ) + (byy - χ) := by
  have ho := abs_le.mp h.off_small
  have f1 : (15 : ℝ) ≤ bxx - χ := by linarith [h.xx_lo, h.chi_hi]
  have f2 : (10 : ℝ) ≤ byy - χ := by linarith [h.yy_lo, h.chi_hi]
  have := mul_le_mul f1 f2 (by norm_num) (by linarith)
  constructor
  · norm_num at this ho
    linarith [ho.1, ho.2]
  · linarith

/-- The (T4) coefficient `(1 - b₁/χ)(1 - b₂/χ) = det(B* - χ)/χ²` is positive. -/
theorem Enclosure.t4_pos (h : Enclosure bxx bxy byx byy χ) :
    0 < ((bxx - χ) * (byy - χ) - bxy * byx) / χ ^ 2 := by
  have hχ : χ ≠ 0 := by have := h.chi_hi; intro h0; rw [h0] at this; norm_num at this
  exact div_pos h.chi_outside.1 (by positivity)

/-- Non-degeneracy inputs of Law U at the eight: `χ ≠ 0`, and `κ = 1/χ` is negative and
located to 13 digits. -/
theorem Enclosure.kappa (h : Enclosure bxx bxy byx byy χ) :
    χ < 0 ∧ (-0.0696182420060 : ℝ) < 1 / χ ∧ 1 / χ < -0.0696182420059 := by
  have h1 := h.chi_lo; have h2 := h.chi_hi
  have hneg : χ < 0 := by linarith
  refine ⟨hneg, ?_, ?_⟩
  · rw [lt_div_iff_of_neg hneg]; nlinarith
  · rw [div_lt_iff_of_neg hneg]; nlinarith

/-- The two eigenvalues of `B*`, compared with `χ`, give the signs of the three birth
coefficients `(1 - b_i/b_k)(1 - b_j/b_k)` of the tumbling law:
about the normal (`k = χ`) positive, about the long axis (`k = μl`) negative,
about the short axis (`k = μs`) positive. -/
theorem Enclosure.birth_signs (h : Enclosure bxx bxy byx byy χ) (μs μl : ℝ)
    (hs : (1.4600127764692 : ℝ) < μs ∧ μs < 1.4600127764693)
    (hl : (-3.9348515313552 : ℝ) < μl ∧ μl < -3.9348515313551) :
    0 < (1 - μs / χ) * (1 - μl / χ) ∧
    (1 - μs / μl) * (1 - χ / μl) < 0 ∧
    0 < (1 - μl / μs) * (1 - χ / μs) := by
  have h1 := h.chi_lo; have h2 := h.chi_hi
  have hχ : χ < 0 := by linarith
  have hl0 : μl < 0 := by linarith [hl.2]
  have hs0 : 0 < μs := by linarith [hs.1]
  have hχne : χ ≠ 0 := ne_of_lt hχ
  have hlne : μl ≠ 0 := ne_of_lt hl0
  have hsne : μs ≠ 0 := ne_of_gt hs0
  have hχ2 : (0 : ℝ) < χ ^ 2 := by nlinarith
  have hl2 : (0 : ℝ) < μl ^ 2 := by nlinarith
  have hs2 : (0 : ℝ) < μs ^ 2 := by nlinarith
  refine ⟨?_, ?_, ?_⟩
  · have e : (1 - μs / χ) * (1 - μl / χ) = (χ - μs) * (χ - μl) / χ ^ 2 := by
      field_simp
    rw [e]
    exact div_pos (mul_pos_of_neg_of_neg (by linarith) (by linarith [hl.1])) hχ2
  · have e : (1 - μs / μl) * (1 - χ / μl) = (μl - μs) * (μl - χ) / μl ^ 2 := by
      field_simp
    rw [e]
    exact div_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (by linarith) (by linarith [hl.1])) hl2
  · have e : (1 - μl / μs) * (1 - χ / μs) = (μs - μl) * (μs - χ) / μs ^ 2 := by
      field_simp
    rw [e]
    exact div_pos (mul_pos (by linarith) (by linarith)) hs2

/-- The planar birth coefficient `K = (1 - b_short/χ)(1 - b_long/χ)` is located:
`0.79986 < K < 0.79987`. -/
theorem Enclosure.birth_normal_value (h : Enclosure bxx bxy byx byy χ) (μs μl : ℝ)
    (hs : (1.4600127764692 : ℝ) < μs ∧ μs < 1.4600127764693)
    (hl : (-3.9348515313552 : ℝ) < μl ∧ μl < -3.9348515313551) :
    (0.79986 : ℝ) < (1 - μs / χ) * (1 - μl / χ) ∧ (1 - μs / χ) * (1 - μl / χ) < 0.79987 := by
  have h1 := h.chi_lo; have h2 := h.chi_hi
  have hχ : χ < 0 := by linarith
  have hχne : χ ≠ 0 := ne_of_lt hχ
  have e : (1 - μs / χ) * (1 - μl / χ) = (χ - μs) * (χ - μl) / χ ^ 2 := by
    field_simp
  have hpos : (0 : ℝ) < χ ^ 2 := by nlinarith
  rw [e]
  constructor
  · rw [lt_div_iff₀ hpos]; nlinarith [hs.1, hs.2, hl.1, hl.2]
  · rw [div_lt_iff₀ hpos]; nlinarith [hs.1, hs.2, hl.1, hl.2]

end Ouroboros.ThreeBody.EightCertificate

/-!
## The birth lemma (algebra and the limit)

`V_θ` is the vertical monodromy of the rotating family in the basis (two tilts, two transversal
vectors): block triangular `[[R_θ, F_θ], [0, Q_θ]]` with `det Q_θ = 1`.  The vertical stability
index is `c(θ) = tr Q_θ`.  The three facts below are the whole proof of
`2 - c(θ) = det(1 - B/χ) θ² + o(θ²)`:

* `two_sub_trace`      : `2 - tr Q = det (Q - 1)` when `det Q = 1` (exact, so the second-order term
                          of the trace is carried by the first-order term of `Q`);
* `det_sector`         : `det (ε - ℓ ε B) = det (1 - ℓ B)`;
* `birth_limit`        : if `det Q θ = 1` and `(Q θ - 1)/θ → Q₁` (i.e. `Q 0 = 1`, `Q'(0) = Q₁`) then
                          `(2 - tr Q θ)/θ² → det Q₁` as `θ → 0`, `θ ≠ 0`.
-/

namespace Ouroboros.ThreeBody.BirthLemma

open Matrix Filter Topology

theorem two_sub_trace (Q : Matrix (Fin 2) (Fin 2) ℝ) (h : Q.det = 1) :
    2 - Q.trace = (Q - 1).det := by
  rw [Matrix.det_fin_two] at h
  simp [Matrix.det_fin_two, Matrix.trace_fin_two]
  linarith

/-- The quarter turn. -/
def ε : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; -1, 0]

theorem det_sector (B : Matrix (Fin 2) (Fin 2) ℝ) (ℓ : ℝ) :
    (ε - ℓ • (ε * B)).det = (1 - ℓ • B).det := by
  rw [Matrix.eta_fin_two B]
  simp [ε, Matrix.det_fin_two, Matrix.one_fin_two]
  ring

/-- Conjugation does not change the determinant: `Q₁ = P⁻¹ (ε - ℓ ε B) P`. -/
theorem det_conj_sector (P Pinv B : Matrix (Fin 2) (Fin 2) ℝ) (ℓ : ℝ) (hP : Pinv * P = 1) :
    (Pinv * (ε - ℓ • (ε * B)) * P).det = (1 - ℓ • B).det := by
  rw [Matrix.det_mul, Matrix.det_mul, mul_right_comm, ← Matrix.det_mul, hP, Matrix.det_one,
    one_mul, det_sector]

/-- `hslope` says: `Q` is differentiable at `0` with `Q 0 = 1` and `Q'(0) = Q₁`
(the difference quotient `(Q θ - 1)/θ` tends to `Q₁`). -/
theorem birth_limit (Q : ℝ → Matrix (Fin 2) (Fin 2) ℝ) (Q₁ : Matrix (Fin 2) (Fin 2) ℝ)
    (hdet : ∀ θ, (Q θ).det = 1)
    (hslope : Tendsto (fun θ : ℝ => θ⁻¹ • (Q θ - 1)) (𝓝[≠] 0) (𝓝 Q₁)) :
    Tendsto (fun θ => (2 - (Q θ).trace) / θ ^ 2) (𝓝[≠] 0) (𝓝 Q₁.det) := by
  have hc : Tendsto (fun θ : ℝ => (θ⁻¹ • (Q θ - 1)).det) (𝓝[≠] 0) (𝓝 Q₁.det) :=
    ((continuous_id.matrix_det).tendsto Q₁).comp hslope
  refine hc.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with θ hθ
  have hθ' : θ ≠ 0 := hθ
  rw [two_sub_trace _ (hdet θ), Matrix.det_smul]
  simp
  field_simp

end Ouroboros.ThreeBody.BirthLemma

/-!
## The certificate and the tumbling law (ARCHITECT, T028)

Three additions to the VISIONARY's file.

* `Certificate`: the enclosures printed in the table of Theorem E (T023; run B: centre and radius), and
  `Certificate.enclosure`: they imply the 15-digit `Enclosure` (this replaces the rational check of
  `visionary_T022_post.py` for the printed table).
* `Enclosure.exists_eigen`: the two eigenvalues of `B*` exist (the VISIONARY's `eigen_loc` locates every
  root of the characteristic polynomial but does not produce one).
* `Enclosure.tumbling_order` and its corollaries: with `b_short`, `b_long` the eigenvalues of `B*` and
  `χ` the planar response, `χ < b_long < 0 < b_short`, hence in the language of `Tumbling.lean`
  (`det 𝓔_i = (b_i - b_j)(b_i - b_k)` is the determinant of the linearised Euler field at the axis `i`):
  the long in-plane axis is the middle axis (`det 𝓔 < 0`: hyperbolic tumbling pair, family P₁₂ born
  unstable), the normal and the short axis are extreme (`det 𝓔 > 0`: elliptic), the planar family is
  vertically elliptic at birth (T4), and the long-axis family is the one of intermediate period.

As in the rest of this file the hypotheses are numbers.  That these numbers are the tumbling tensor and
the planar response of a solution of Newton's equations is the interval computation of T023 (rigorous
rounding and remainders, code not formally verified); that `det 𝓔` decides the stability of the three
families is the HERETIC's paper proof (T025).  Lean checks the step in between.
-/

namespace Ouroboros.ThreeBody.EightCertificate

open Ouroboros.ThreeBody

/-- The enclosures of the table of Theorem E (T023), run B: centre and radius. -/
structure Certificate (bxx bxy byx byy χ : ℝ) : Prop where
  xx : |bxx - 1.4600127764692630555300545035170| ≤ 3e-32
  yy : |byy - (-3.9348515313551817621524487540837)| ≤ 5e-32
  xy : |bxy| ≤ 1.1e-32
  yx : |byx| ≤ 1.1e-32
  chi : |χ - (-14.36405130590127019112048363)| ≤ 8e-27

variable {bxx bxy byx byy χ : ℝ}

/-- The printed certificate implies the 15-digit enclosure used by all the theorems of this file. -/
theorem Certificate.enclosure (h : Certificate bxx bxy byx byy χ) : Enclosure bxx bxy byx byy χ := by
  obtain ⟨hxx, hyy, hxy, hyx, hchi⟩ := h
  rw [abs_le] at hxx hyy hchi
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · norm_num at hxx ⊢; linarith [hxx.1]
  · norm_num at hxx ⊢; linarith [hxx.2]
  · norm_num at hyy ⊢; linarith [hyy.1]
  · norm_num at hyy ⊢; linarith [hyy.2]
  · exact hxy.trans (by norm_num)
  · exact hyx.trans (by norm_num)
  · norm_num at hchi ⊢; linarith [hchi.1]
  · norm_num at hchi ⊢; linarith [hchi.2]

/-- **The two eigenvalues of `B*` exist** and are located: `b_short` in the positive interval, `b_long` in
the negative one. -/
theorem Enclosure.exists_eigen (h : Enclosure bxx bxy byx byy χ) :
    ∃ bs bl : ℝ,
      (bxx - bs) * (byy - bs) - bxy * byx = 0 ∧ (bxx - bl) * (byy - bl) - bxy * byx = 0 ∧
      ((1.4600127764692 : ℝ) < bs ∧ bs < 1.4600127764693) ∧
      ((-3.9348515313552 : ℝ) < bl ∧ bl < -3.9348515313551) := by
  have ho := abs_le.mp h.off_small
  have hxl := h.xx_lo; have hxh := h.xx_hi; have hyl := h.yy_lo; have hyh := h.yy_hi
  have hd5 : (5 : ℝ) ≤ bxx - byy := by linarith
  have hD : (25 : ℝ) ≤ (bxx - byy) ^ 2 + 4 * (bxy * byx) := by
    have h25 : (25 : ℝ) + 1 ≤ (bxx - byy) ^ 2 := by nlinarith
    have : (-1 : ℝ) ≤ 4 * (bxy * byx) := by norm_num at ho; linarith [ho.1]
    linarith
  set D : ℝ := (bxx - byy) ^ 2 + 4 * (bxy * byx) with hDdef
  have hs2 : Real.sqrt D ^ 2 = D := Real.sq_sqrt (by linarith)
  have hs0 : 0 ≤ Real.sqrt D := Real.sqrt_nonneg D
  have hs5 : (5 : ℝ) ≤ Real.sqrt D := by nlinarith
  have r1 : (bxx - (bxx + byy + Real.sqrt D) / 2) * (byy - (bxx + byy + Real.sqrt D) / 2)
      - bxy * byx = 0 := by
    linear_combination (1 / 4 : ℝ) * hs2
  have r2 : (bxx - (bxx + byy - Real.sqrt D) / 2) * (byy - (bxx + byy - Real.sqrt D) / 2)
      - bxy * byx = 0 := by
    linear_combination (1 / 4 : ℝ) * hs2
  refine ⟨(bxx + byy + Real.sqrt D) / 2, (bxx + byy - Real.sqrt D) / 2, r1, r2, ?_, ?_⟩
  · rcases h.eigen_loc _ r1 with hA | hB
    · exact hA
    · exfalso; linarith [hB.2]
  · rcases h.eigen_loc _ r2 with hA | hB
    · exfalso; linarith [hA.1]
    · exact hB

/-- **The tumbling order of Moore's eight: `χ < b_long < 0 < b_short`, and what it means in the tumbling
law.**  From the enclosure alone: `B*` has eigenvalues `b_short > 0 > b_long`, and with `χ` they are three
distinct principal values of `𝔅* = diag(B*, χ)` in the order `χ < b_long < b_short`.  Hence
(`det 𝓔_i = (b_i - b_j)(b_i - b_k)`, `Tumbling.axis_det`):
* long axis: `det 𝓔 < 0` (the middle axis; `Tumbling.middle_axis_unstable`);
* normal axis and short axis: `det 𝓔 > 0` (extreme axes; `Tumbling.extreme_axis_stable`). -/
theorem Enclosure.tumbling_order (h : Enclosure bxx bxy byx byy χ) :
    ∃ bs bl : ℝ,
      (bxx - bs) * (byy - bs) - bxy * byx = 0 ∧ (bxx - bl) * (byy - bl) - bxy * byx = 0 ∧
      (χ < bl ∧ bl < 0 ∧ 0 < bs) ∧
      (bl - χ) * (bl - bs) < 0 ∧ 0 < (χ - bl) * (χ - bs) ∧ 0 < (bs - bl) * (bs - χ) := by
  obtain ⟨bs, bl, r1, r2, hs, hl⟩ := h.exists_eigen
  have hc := h.chi_hi
  have h1 : χ < bl := by linarith [hl.1]
  have h2 : bl < 0 := by linarith [hl.2]
  have h3 : 0 < bs := by linarith [hs.1]
  refine ⟨bs, bl, r1, r2, ⟨h1, h2, h3⟩, ?_, ?_, ?_⟩
  · exact (Tumbling.axis_det_neg_iff bl χ bs).2 (Or.inl ⟨h1, by linarith⟩)
  · exact (Tumbling.vertical_birth_pos_iff χ bl bs (by linarith)).2 (Or.inl h1)
  · exact mul_pos (by linarith) (by linarith)

/-- The same order read through `Tumbling.exactly_one_middle`: of the three axes (normal, long, short)
exactly the long one has `det 𝓔 < 0`. -/
theorem Enclosure.only_long_axis_middle (h : Enclosure bxx bxy byx byy χ) :
    ∃ bs bl : ℝ,
      (bxx - bs) * (byy - bs) - bxy * byx = 0 ∧ (bxx - bl) * (byy - bl) - bxy * byx = 0 ∧
      0 < (χ - bl) * (χ - bs) ∧ (bl - χ) * (bl - bs) < 0 ∧ 0 < (bs - χ) * (bs - bl) := by
  obtain ⟨bs, bl, r1, r2, ⟨h1, h2, h3⟩, -, -, -⟩ := h.tumbling_order
  refine ⟨bs, bl, r1, r2, ?_⟩
  rcases Tumbling.exactly_one_middle χ bl bs (by linarith) (by linarith) (by linarith) with
    ⟨a, -, -⟩ | ⟨a, b, c⟩ | ⟨-, b, -⟩
  · exact absurd a (not_lt.mpr (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)))
  · exact ⟨a, b, c⟩
  · exact absurd b (not_lt.mpr (le_of_lt (mul_neg_of_pos_of_neg (by linarith) (by linarith))))

/-- **P₁₂ is born unstable** (the family about the long axis): the linearised Euler field at the long axis
has a real exponent `lam > 0`, `lam² = (b_short - b_long)(b_long - χ)`, with an eigenvector
(`Tumbling.middle_axis_hyperbolic`). -/
theorem Enclosure.long_axis_hyperbolic (h : Enclosure bxx bxy byx byy χ) :
    ∃ bs bl : ℝ,
      (bxx - bs) * (byy - bs) - bxy * byx = 0 ∧ (bxx - bl) * (byy - bl) - bxy * byx = 0 ∧
      ∃ lam : ℝ, 0 < lam ∧ lam ^ 2 = (bs - bl) * (bl - χ) ∧
        ∃ w1 w2 : ℝ, (w1 ≠ 0 ∨ w2 ≠ 0) ∧ (bl - bs) * w2 = lam * w1 ∧ (χ - bl) * w1 = lam * w2 := by
  obtain ⟨bs, bl, r1, r2, ⟨h1, h2, h3⟩, -, -, -⟩ := h.tumbling_order
  exact ⟨bs, bl, r1, r2, Tumbling.middle_axis_hyperbolic χ bl bs h1 (by linarith)⟩

/-- **The intermediate-period law on the eight** (`Tumbling.intermediate_period`): at equal angular
momentum (`c = L*² / 4 > 0`) the periods of the three families are ordered
`T*_normal < T*_long < T*_short`; the unstable family P₁₂ is the one in the middle. -/
theorem Enclosure.intermediate_period (h : Enclosure bxx bxy byx byy χ) (T0 c : ℝ) (hc : 0 < c) :
    ∃ bs bl : ℝ,
      (bxx - bs) * (byy - bs) - bxy * byx = 0 ∧ (bxx - bl) * (byy - bl) - bxy * byx = 0 ∧
      T0 + c * χ < T0 + c * bl ∧ T0 + c * bl < T0 + c * bs := by
  obtain ⟨bs, bl, r1, r2, ⟨h1, h2, h3⟩, hmid, -, -⟩ := h.tumbling_order
  refine ⟨bs, bl, r1, r2, ?_⟩
  rcases (Tumbling.intermediate_period T0 c bl χ bs hc).1 hmid with hA | hB
  · exact hA
  · exfalso
    have : c * bs < c * bl := by linarith [hB.1]
    have : bs < bl := lt_of_mul_lt_mul_left this hc.le
    linarith

/-- The birth coefficient of the long-axis family, `K_l = (1 - b_short/b_long)(1 - χ/b_long)`, is located:
`-3.63392 < K_l < -3.63391` (negative: the tumbling pair is real, `ln|μ| / |θ| → √(-K_l)`). -/
theorem Enclosure.birth_long_value (h : Enclosure bxx bxy byx byy χ) (μs μl : ℝ)
    (hs : (1.4600127764692 : ℝ) < μs ∧ μs < 1.4600127764693)
    (hl : (-3.9348515313552 : ℝ) < μl ∧ μl < -3.9348515313551) :
    (-3.63392 : ℝ) < (1 - μs / μl) * (1 - χ / μl) ∧ (1 - μs / μl) * (1 - χ / μl) < -3.63391 := by
  have h1 := h.chi_lo; have h2 := h.chi_hi
  have hl0 : μl < 0 := by linarith [hl.2]
  have hlne : μl ≠ 0 := ne_of_lt hl0
  have e : (1 - μs / μl) * (1 - χ / μl) = (μl - μs) * (μl - χ) / μl ^ 2 := by
    field_simp
  have hpos : (0 : ℝ) < μl ^ 2 := by nlinarith
  rw [e]
  constructor
  · rw [lt_div_iff₀ hpos]; nlinarith [hs.1, hs.2, hl.1, hl.2]
  · rw [div_lt_iff₀ hpos]; nlinarith [hs.1, hs.2, hl.1, hl.2]

/-- The birth coefficient of the short-axis family, `K_s = (1 - b_long/b_short)(1 - χ/b_short)`, is located:
`40.0484 < K_s < 40.0485` (positive: elliptic, angle `/ |θ| → √K_s`). -/
theorem Enclosure.birth_short_value (h : Enclosure bxx bxy byx byy χ) (μs μl : ℝ)
    (hs : (1.4600127764692 : ℝ) < μs ∧ μs < 1.4600127764693)
    (hl : (-3.9348515313552 : ℝ) < μl ∧ μl < -3.9348515313551) :
    (40.0484 : ℝ) < (1 - μl / μs) * (1 - χ / μs) ∧ (1 - μl / μs) * (1 - χ / μs) < 40.0485 := by
  have h1 := h.chi_lo; have h2 := h.chi_hi
  have hs0 : 0 < μs := by linarith [hs.1]
  have hsne : μs ≠ 0 := ne_of_gt hs0
  have e : (1 - μl / μs) * (1 - χ / μs) = (μs - μl) * (μs - χ) / μs ^ 2 := by
    field_simp
  have hpos : (0 : ℝ) < μs ^ 2 := by nlinarith
  rw [e]
  constructor
  · rw [lt_div_iff₀ hpos]; nlinarith [hs.1, hs.2, hl.1, hl.2]
  · rw [div_lt_iff₀ hpos]; nlinarith [hs.1, hs.2, hl.1, hl.2]
/-- The statements of this section for the printed certificate. -/
theorem Certificate.tumbling_order (h : Certificate bxx bxy byx byy χ) :
    ∃ bs bl : ℝ,
      (bxx - bs) * (byy - bs) - bxy * byx = 0 ∧ (bxx - bl) * (byy - bl) - bxy * byx = 0 ∧
      (χ < bl ∧ bl < 0 ∧ 0 < bs) ∧
      (bl - χ) * (bl - bs) < 0 ∧ 0 < (χ - bl) * (χ - bs) ∧ 0 < (bs - bl) * (bs - χ) :=
  h.enclosure.tumbling_order

end Ouroboros.ThreeBody.EightCertificate
