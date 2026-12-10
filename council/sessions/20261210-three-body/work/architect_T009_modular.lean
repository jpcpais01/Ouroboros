import Mathlib
/-! ARCHITECT T009: two algebraic beams of the "symmetry -> arithmetic" selection rules.
  (1) A product of continued-fraction matrices [[a,1],[1,0]] has det (-1)^(number of digits):
      an orientation-reversing (det -1) root h of w has an odd number of CF digits, so w = h^2 has
      odd primitive CF period (the A/B rule).
  (2) For det g = 1: tr(g^3) = t^3 - 3t (Visionary's Theorem C (a)). -/
open Matrix

def cf (a : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![a, 1; 1, 0]

theorem cf_det (a : ℤ) : (cf a).det = -1 := by
  simp [cf, Matrix.det_fin_two]

theorem cf_prod_det (l : List ℤ) : (l.map cf).prod.det = (-1) ^ l.length := by
  induction l with
  | nil => simp
  | cons a l ih => simp [List.prod_cons, Matrix.det_mul, cf_det, ih, pow_succ, mul_comm]

theorem trace_cube (g : Matrix (Fin 2) (Fin 2) ℤ) (h : g.det = 1) :
    (g ^ 3).trace = g.trace ^ 3 - 3 * g.trace := by
  rw [Matrix.det_fin_two] at h
  simp only [pow_succ, pow_zero, one_mul, Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
  linear_combination (-3 * (g 0 0 + g 1 1)) * h
