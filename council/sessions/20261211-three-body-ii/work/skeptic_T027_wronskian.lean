import Mathlib
import Ouroboros.ThreeBody.Newton
import Ouroboros.ThreeBody.Tumbling

/-!
SKEPTIC, T027.  The one constant of Step 2 of the tumbling theorem (HERETIC T025), without the tilt chart.

`Tumbling.tiltMom_const` proves that the tilt momentum `p = G ċ` is constant, but its hypotheses are the tilt
coefficients `c(t)` and their derivatives, which exist only where the configuration is not collinear.  So the
Lean statement holds BETWEEN syzygies, while Step 2 needs one constant `j` across them ("the Wronskian of ζ
with the two tilt solutions").  Here is that statement: for ANY vertical variation `(ζ, η = ζ̇)` of a planar
Newton solution, the in-plane angular momentum of the variation

  `j_x = Σ m_i (y_i η_i - ζ_i ẏ_i)`,   `j_y = Σ m_i (ζ_i ẋ_i - x_i η_i)`

is constant on the whole interval: no hypothesis on the area (syzygies are allowed), on `L`, on the masses or
on the centre of mass.  By `Tumbling.angMom_tilt` it equals `(p₂ - c₁ L, -p₁ - c₂ L)` wherever the tilt chart exists.
-/

open Real Set

namespace Ouroboros.ThreeBody.SkepticT027

open Ouroboros.ThreeBody.Newton Ouroboros.ThreeBody.Tumbling

/-- `x`-component of the angular momentum of the vertical variation `(ζ, η)` over the planar state `(q, v)`. -/
def vertJx (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (ζ η : Fin 3 → ℝ) : ℝ :=
  ∑ i, m i * ((q i).im * η i - ζ i * (v i).im)

/-- `y`-component of the angular momentum of the vertical variation `(ζ, η)` over the planar state `(q, v)`. -/
def vertJy (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (ζ η : Fin 3 → ℝ) : ℝ :=
  ∑ i, m i * (ζ i * (v i).re - (q i).re * η i)

/-- Newton's third law for the vertical variation: the torque of the linearised vertical forces cancels the
torque of the planar forces on the heights. -/
theorem vert_torque_zero (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (ζ : Fin 3 → ℝ) :
    (∑ i, m i * ((q i).im * vertAccel m q ζ i - ζ i * (accel m q i).im) = 0) ∧
    (∑ i, m i * (ζ i * (accel m q i).re - (q i).re * vertAccel m q ζ i) = 0) := by
  simp only [vertAccel, accel_re, accel_im, Fin.sum_univ_three]
  rw [norm_sub_rev (q 1) (q 0), norm_sub_rev (q 2) (q 0), norm_sub_rev (q 2) (q 1)]
  constructor <;> ring

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {J : Set ℝ} {t : ℝ}

/-- **The in-plane angular momentum of a vertical variation is conserved, through syzygies.** -/
theorem vertAngMom_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) {ζ η : ℝ → Fin 3 → ℝ}
    (hζ : ∀ i, HasDerivAt (fun s => ζ s i) (η t i) t)
    (hη : ∀ i, HasDerivAt (fun s => η s i) (vertAccel m (q t) (ζ t) i) t) :
    HasDerivAt (fun s => vertJx m (q s) (v s) (ζ s) (η s)) 0 t ∧
    HasDerivAt (fun s => vertJy m (q s) (v s) (ζ s) (η s)) 0 t := by
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have ux := fun i => hasDerivAt_re (hN.dv t ht i)
  have uy := fun i => hasDerivAt_im (hN.dv t ht i)
  obtain ⟨tx, ty⟩ := vert_torque_zero m (q t) (ζ t)
  simp only [Fin.sum_univ_three] at tx ty
  constructor
  · have term := fun i => (((y i).mul (hη i)).sub ((hζ i).mul (uy i))).const_mul (m i)
    have h := ((term 0).add (term 1)).add (term 2)
    convert h using 1
    · funext s
      simp [vertJx, Fin.sum_univ_three]
    · linear_combination -tx
  · have term := fun i => (((hζ i).mul (ux i)).sub ((x i).mul (hη i))).const_mul (m i)
    have h := ((term 0).add (term 1)).add (term 2)
    convert h using 1
    · funext s
      simp [vertJy, Fin.sum_univ_three]
    · linear_combination -ty

/-- **One constant across the syzygies.**  On a closed interval of a planar Newton solution, every vertical
variation has constant in-plane angular momentum.  No non-collinearity hypothesis. -/
theorem vertAngMom_const {a b : ℝ} (hN : IsNewton m q v (Icc a b)) {ζ η : ℝ → Fin 3 → ℝ}
    (hζ : ∀ t ∈ Icc a b, ∀ i, HasDerivAt (fun s => ζ s i) (η t i) t)
    (hη : ∀ t ∈ Icc a b, ∀ i, HasDerivAt (fun s => η s i) (vertAccel m (q t) (ζ t) i) t) :
    ∀ t ∈ Icc a b, vertJx m (q t) (v t) (ζ t) (η t) = vertJx m (q a) (v a) (ζ a) (η a) ∧
      vertJy m (q t) (v t) (ζ t) (η t) = vertJy m (q a) (v a) (ζ a) (η a) := by
  have hX : ∀ t ∈ Icc a b, HasDerivAt (fun s => vertJx m (q s) (v s) (ζ s) (η s)) 0 t :=
    fun t ht => (vertAngMom_hasDerivAt hN ht (hζ t ht) (hη t ht)).1
  have hY : ∀ t ∈ Icc a b, HasDerivAt (fun s => vertJy m (q s) (v s) (ζ s) (η s)) 0 t :=
    fun t ht => (vertAngMom_hasDerivAt hN ht (hζ t ht) (hη t ht)).2
  exact fun t ht => ⟨eq_of_hasDerivAt_zero hX t ht, eq_of_hasDerivAt_zero hY t ht⟩

/-- Dictionary with the tilt chart (`Tumbling.angMom_tilt`): for a tilt `ζ = c · q`, `η = d · q + c · v`,
`j_x = p₂ - c₁ L` and `j_y = -p₁ - c₂ L`. -/
theorem vertJ_tilt (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (c₁ c₂ d₁ d₂ : ℝ) :
    vertJx m q v (tilt c₁ c₂ q) (fun i => tilt d₁ d₂ q i + tilt c₁ c₂ v i)
        = tiltMomY m q d₁ d₂ - c₁ * angMom m q v ∧
    vertJy m q v (tilt c₁ c₂ q) (fun i => tilt d₁ d₂ q i + tilt c₁ c₂ v i)
        = -tiltMomX m q d₁ d₂ - c₂ * angMom m q v :=
  angMom_tilt m q v c₁ c₂ d₁ d₂

end Ouroboros.ThreeBody.SkepticT027
