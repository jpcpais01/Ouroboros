import Mathlib

/-!
# Last mile of the computer-assisted certificate for Moore's figure-eight (VISIONARY, T022)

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

namespace Ouroboros.EightCertificate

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

end Ouroboros.EightCertificate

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

namespace Ouroboros.BirthLemma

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

end Ouroboros.BirthLemma
