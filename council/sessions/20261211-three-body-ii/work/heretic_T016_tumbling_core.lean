import Mathlib

/-!
HERETIC T016. Algebraic core of the tumbling law.

`euler_form`: three bodies in the plane, positions `(xᵢ,yᵢ)`, velocities `(uᵢ,vᵢ)`, masses `mᵢ`.
A vertical variation written as a tilt `ζᵢ = c₁ xᵢ + c₂ yᵢ` solves the vertical variational equation
iff `2 (uᵢ c₁' + vᵢ c₂') + xᵢ c₁'' + yᵢ c₂'' = 0` for each body (Newton's equations are linear in the
positions with the same Laplacian, so the `c`-terms cancel).  Then, with `G` the planar inertia tensor,
`G'` its time derivative and `L` the angular momentum,
`G c'' + G' c' - L·Jr·c' = 0`, i.e. `(G c')' = L·Jr·c'` with `Jr = [[0,-1],[1,0]]`:
Euler's equation for the in-plane angular momentum `p = G c'` of the variation.
No hypothesis on the masses, on the centre of mass or on `L`.

`middle_axis_hyperbolic`, `extreme_axis_elliptic`: the linearisation of Euler's rigid-body flow
`j' = j × (B j)`, `B = diag(b₁,b₂,b₃)`, at the principal axis with value `bk` is
`w₁' = (bk - bj) w₂`, `w₂' = (bi - bk) w₁`.  It has a real positive exponent iff `bk` lies strictly
between `bi` and `bj`; otherwise the squared exponent is negative.
-/

theorem euler_form (m1 m2 m3 x1 y1 x2 y2 x3 y3 u1 v1 u2 v2 u3 v3 c1' c2' c1'' c2'' : ℝ)
    (h1 : 2 * (u1 * c1' + v1 * c2') + x1 * c1'' + y1 * c2'' = 0)
    (h2 : 2 * (u2 * c1' + v2 * c2') + x2 * c1'' + y2 * c2'' = 0)
    (h3 : 2 * (u3 * c1' + v3 * c2') + x3 * c1'' + y3 * c2'' = 0) :
    (m1 * x1 ^ 2 + m2 * x2 ^ 2 + m3 * x3 ^ 2) * c1'' + (m1 * x1 * y1 + m2 * x2 * y2 + m3 * x3 * y3) * c2''
      + 2 * (m1 * x1 * u1 + m2 * x2 * u2 + m3 * x3 * u3) * c1'
      + (m1 * (u1 * y1 + x1 * v1) + m2 * (u2 * y2 + x2 * v2) + m3 * (u3 * y3 + x3 * v3)) * c2'
      + (m1 * (x1 * v1 - y1 * u1) + m2 * (x2 * v2 - y2 * u2) + m3 * (x3 * v3 - y3 * u3)) * c2' = 0
    ∧
    (m1 * x1 * y1 + m2 * x2 * y2 + m3 * x3 * y3) * c1'' + (m1 * y1 ^ 2 + m2 * y2 ^ 2 + m3 * y3 ^ 2) * c2''
      + (m1 * (u1 * y1 + x1 * v1) + m2 * (u2 * y2 + x2 * v2) + m3 * (u3 * y3 + x3 * v3)) * c1'
      + 2 * (m1 * y1 * v1 + m2 * y2 * v2 + m3 * y3 * v3) * c2'
      - (m1 * (x1 * v1 - y1 * u1) + m2 * (x2 * v2 - y2 * u2) + m3 * (x3 * v3 - y3 * u3)) * c1' = 0 := by
  constructor
  · linear_combination m1 * x1 * h1 + m2 * x2 * h2 + m3 * x3 * h3
  · linear_combination m1 * y1 * h1 + m2 * y2 * h2 + m3 * y3 * h3

/-- Middle axis: a real positive exponent with an eigenvector. -/
theorem middle_axis_hyperbolic (bi bk bj : ℝ) (h1 : bi < bk) (h2 : bk < bj) :
    ∃ lam : ℝ, 0 < lam ∧ lam ^ 2 = (bj - bk) * (bk - bi) ∧
      ∃ w1 w2 : ℝ, (w1 ≠ 0 ∨ w2 ≠ 0) ∧ (bk - bj) * w2 = lam * w1 ∧ (bi - bk) * w1 = lam * w2 := by
  have hpos : 0 < (bj - bk) * (bk - bi) := mul_pos (by linarith) (by linarith)
  refine ⟨Real.sqrt ((bj - bk) * (bk - bi)), Real.sqrt_pos.mpr hpos, Real.sq_sqrt hpos.le, ?_⟩
  have hs : Real.sqrt ((bj - bk) * (bk - bi)) ^ 2 = (bj - bk) * (bk - bi) := Real.sq_sqrt hpos.le
  refine ⟨bk - bj, Real.sqrt ((bj - bk) * (bk - bi)), Or.inl (by linarith), ?_, ?_⟩
  · ring
  · nlinarith [hs]

/-- Extreme axis: the squared exponent `(bk - bj)(bi - bk)` is negative, so the linearised motion is a rotation. -/
theorem extreme_axis_elliptic (bi bk bj : ℝ) (h : (bk < bi ∧ bk < bj) ∨ (bi < bk ∧ bj < bk)) :
    (bk - bj) * (bi - bk) < 0 := by
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
  · exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
