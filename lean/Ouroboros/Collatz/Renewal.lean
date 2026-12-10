import Mathlib

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/visionary_T024_renewal.lean

/-!
# Renewal identity for the Syracuse variable (deterministic core)

`X l` is the Syracuse sum of a finite gap list `l = [a₁, …, aₙ]`:
`X l = Σ_k 3^(k-1) / 2^(a₁+…+a_k)`, computed by Horner: `X (a :: l) = (1 + 3 X l) / 2^a`.
-/

namespace Ouroboros.Collatz.Renewal

/-- Syracuse sum of a gap list. -/
def sX : List ℕ → ℚ
  | [] => 0
  | a :: l => (1 + 3 * sX l) / 2 ^ a

/-- Concatenation: `X (l₁ ++ l₂) = X l₁ + 3^|l₁| / 2^(Σ l₁) * X l₂`. -/
theorem sX_append (l₁ l₂ : List ℕ) :
    sX (l₁ ++ l₂) = sX l₁ + 3 ^ l₁.length / 2 ^ l₁.sum * sX l₂ := by
  induction l₁ with
  | nil => simp [sX]
  | cons a l ih =>
    simp only [List.cons_append, sX, ih, List.length_cons, List.sum_cons, pow_succ, pow_add]
    field_simp
    ring

/-- Memoryless split of a gap: `X ((b + c) :: l) = X (c :: l) / 2^b`. -/
theorem sX_split (b c : ℕ) (l : List ℕ) :
    sX ((b + c) :: l) = sX (c :: l) / 2 ^ b := by
  simp only [sX, pow_add]
  field_simp

/-- `2^r X l` is a natural number when `Σ l ≤ r` (the "real", archimedean part). -/
theorem sX_int (l : List ℕ) : ∀ r, l.sum ≤ r → ∃ n : ℕ, (2 : ℚ) ^ r * sX l = n := by
  induction l with
  | nil => intro r _; exact ⟨0, by simp [sX]⟩
  | cons a l ih =>
    intro r hr
    simp only [List.sum_cons] at hr
    obtain ⟨d, rfl⟩ : ∃ d, r = a + d := ⟨r - a, by omega⟩
    obtain ⟨n, hn⟩ := ih d (by omega)
    refine ⟨2 ^ d + 3 * n, ?_⟩
    simp only [sX, pow_add]
    push_cast
    rw [← hn]
    field_simp

/-- **Renewal identity (deterministic form).** Let `l₁` be the gaps that end at or before
time `r` (`Σ l₁ ≤ r`), let the next gap overshoot `r` by `c` (so it equals `(r - Σ l₁) + c`),
and let `l` be the rest.  Then
`2^r X = cᵣ + 3^K X(c :: l)` with `cᵣ = 2^r X l₁ ∈ ℕ` and `K = |l₁|`.
Mod `3^j` this is `ξ X = cᵣ + 3^K X̃` for `ξ = 2^r`, with `X̃` built from a fresh gap `c`. -/
theorem renewal (l₁ l : List ℕ) (r c : ℕ) (hr : l₁.sum ≤ r) :
    (2 : ℚ) ^ r * sX (l₁ ++ ((r - l₁.sum) + c) :: l)
      = (2 : ℚ) ^ r * sX l₁ + 3 ^ l₁.length * sX (c :: l) := by
  obtain ⟨d, rfl⟩ : ∃ d, r = l₁.sum + d := ⟨r - l₁.sum, by omega⟩
  rw [Nat.add_sub_cancel_left, sX_append, sX_split, pow_add]
  field_simp

/-- Memorylessness of the geometric law `P(a) = 2^{-a}` used with `renewal`:
`P(a = b + c) / P(a > b) = P(a = c)`, where `P(a > b) = 2^{-b}`. -/
theorem geom_memoryless (b c : ℕ) :
    ((1 : ℚ) / 2) ^ (b + c) / ((1 : ℚ) / 2) ^ b = ((1 : ℚ) / 2) ^ c := by
  rw [pow_add]; field_simp

end Ouroboros.Collatz.Renewal
