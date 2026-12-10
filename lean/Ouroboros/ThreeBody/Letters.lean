import Mathlib
import Ouroboros.ThreeBody.Modular

/-!
# Three-body problem, Tier I: the letter map, Series coding and symmetries as powers (N1/N2)

Session 20261210-three-body, ARCHITECT (T020). Pure algebra and combinatorics; no dynamics.

**Model.** The shape sphere minus the three collisions retracts onto the theta graph `Θ`: two vertices
(the hemispheres `N`, `S`) and three edges `e_0, e_1, e_2` (the collinear arcs, "body `j` in the
middle"). Lifting to `ℍ` by the λ-function, the hemispheres become the ideal triangles of the Farey
tessellation and the arcs their sides. Crossing arc `j` is the reflection `r_j` in side `j` of the
reference triangle `(0, 1, ∞)`. A syzygy sequence is a list over `ZMod 3`; crossings alternate
`N→S`, `S→N`, so positions carry a parity (`true` = even = `N→S`).

**Results.**
* `PEq` : equality up to `±1` (we compute in `GL(2,ℤ)` and read results in `PGL(2,ℤ)`).
* Letter map (Heretic T008, Skeptic N2): `letters k s`, `word k s ∈ FreeGroup (ZMod 3)`.
  - `lift_word` : evaluated on `x_j^{(k)} = r_j r_k`, `w_k(s)` is the reflection product `r_{s_0}⋯r_{s_{n-1}}`;
    `lift_word_indep` : the three words `w_0, w_1, w_2` are one matrix.
  - `letters_isReduced`, `letters_isCyclicallyReduced`, `toWord_word`, `letters_length`, `letters_ne` :
    `w_k` is (cyclically) reduced, of length `n_s - m_k`, in the rank-2 free group on `x_j`, `j ≠ k`.
  - `word_append`, `word_backtrack`, `decode`, `letters_bijection` : the letter map is a homomorphism
    from edge paths mod backtracking, and a bijection between reduced closed edge paths at `N` and
    reduced words; i.e. it is the isomorphism `π₁(Θ, N) ≅ F₂` (combinatorial form).
  - `gen_zero`, `gen_parabolic` : the generators are Visionary's `x`, `y⁻¹`, and parabolic.
* Series coding (N2): `transfer_step`, `transfer_path`, `series_loop`, `trace_series` :
  `r_{s_0}⋯r_{s_{n-1}} · F = ± F · ∏ E(ε_i)` with `E(L) = [[1,0],[1,1]]`, `E(R) = [[1,1],[0,1]]` and
  `ε_i` the cutting letters (`cutL`, same convention as `Syzygy.cut`). So the class of the loop is the
  class of Series' `L/R` word; traces agree up to sign.
* Symmetries become powers (the combinatorial core of N1):
  - `cube_of_symm`, `square_of_symm` : `s = u·π(u)·π²(u)` ⇒ `W = ±(W(u)μ)³`; `s = u·π(u)` ⇒ `W = ±(W(u)μ)²`;
  - `choreography_cube`, `choreography_trace` : Theorem C, combinatorial form: a sequence invariant under
    a shift by `n/3` composed with a 3-cycle (with `n/3` even) has `W = ±g³`, `det g = 1`, `tr g` odd,
    `tr W = ±(t³ - 3t)`;
  - `antiholomorphic_half_period` : the A/B half-period symmetries give `W = ±h²` with `det h = -1`;
  - `holomorphic_half_period` : a holomorphic `T/2` transposition gives `W = ±h²`, `det h = 1`, `tr h` even;
  - `reflProd_reverse` : time reversal inverts the class.

**Not formalized** (topology, stated in the transcript T020): `Θ` is a deformation retract of the shape
sphere minus collisions and its edge-path group is `π₁`; the λ-lift sends hemispheres to Farey triangles;
how each physical symmetry acts on the syzygy sequence (shift amount, label permutation, and the parity
of `|u|` from whether it preserves the hemispheres).
-/

namespace Ouroboros.ThreeBody.Letters

open Matrix

abbrev M2 := Matrix (Fin 2) (Fin 2) ℤ

/-! ### Equality up to sign (the `PSL`/`PGL` quotient by `±1`) -/

/-- `A ≈ B` : equal up to the sign `±1`. -/
def PEq (A B : M2) : Prop := A = B ∨ A = -B

namespace PEq
lemma rfl' (A : M2) : PEq A A := Or.inl rfl
lemma symm {A B : M2} (h : PEq A B) : PEq B A := by
  rcases h with h | h
  · exact Or.inl h.symm
  · exact Or.inr (by rw [h, neg_neg])
lemma trans {A B C : M2} (h1 : PEq A B) (h2 : PEq B C) : PEq A C := by
  rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> subst h1 <;> subst h2
  · exact Or.inl rfl
  · exact Or.inr rfl
  · exact Or.inr rfl
  · exact Or.inl (neg_neg _)
lemma mul {A B C D : M2} (h1 : PEq A B) (h2 : PEq C D) : PEq (A * C) (B * D) := by
  rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> subst h1 <;> subst h2
  · exact Or.inl rfl
  · exact Or.inr (by rw [mul_neg])
  · exact Or.inr (by rw [neg_mul])
  · exact Or.inl (by rw [neg_mul_neg])
lemma neg_one : PEq (-1 : M2) 1 := Or.inr rfl
lemma pow {A B : M2} (h : PEq A B) (k : ℕ) : PEq (A ^ k) (B ^ k) := by
  induction k with
  | zero => exact rfl' _
  | succ k ih => rw [pow_succ, pow_succ]; exact ih.mul h
lemma trace {A B : M2} (h : PEq A B) : A.trace = B.trace ∨ A.trace = -B.trace := by
  rcases h with h | h <;> subst h
  · exact Or.inl rfl
  · exact Or.inr (trace_neg _)
lemma det {A B : M2} (h : PEq A B) : A.det = B.det := by
  rcases h with h | h <;> subst h
  · rfl
  · rw [det_neg]; simp
end PEq

/-! ### The three reflections: the sides of the ideal triangle `(0, 1, ∞)` -/

/-- Reflections in the sides of the ideal triangle with vertices `0, 1, ∞`, acting on `ℍ` by
`z ↦ (a z̄ + b)/(c z̄ + d)`: side `0` is `(0,∞)` (`z ↦ -z̄`), side `1` is `(1,∞)` (`z ↦ 2 - z̄`),
side `2` is `(0,1)` (`z ↦ z̄/(2z̄ - 1)`). Side `j` is the collinear arc "body `j` in the middle". -/
def refl (j : ZMod 3) : M2 :=
  if j = 0 then !![-1, 0; 0, 1] else if j = 1 then !![-1, 2; 0, 1] else !![1, 0; 2, -1]

lemma refl_sq (j : ZMod 3) : refl j * refl j = 1 := by
  fin_cases j <;> decide

lemma refl_det (j : ZMod 3) : (refl j).det = -1 := by
  fin_cases j <;> decide


/-- The reflections as units of `M₂(ℤ)` (each is its own inverse). -/
def reflU (j : ZMod 3) : M2ˣ := ⟨refl j, refl j, refl_sq j, refl_sq j⟩

@[simp] lemma reflU_coe (j : ZMod 3) : (reflU j : M2) = refl j := rfl

lemma reflU_mul_self (j : ZMod 3) : reflU j * reflU j = 1 := Units.ext (refl_sq j)

lemma reflU_inv (j : ZMod 3) : (reflU j)⁻¹ = reflU j :=
  inv_eq_of_mul_eq_one_right (reflU_mul_self j)

/-! ### The letter map: collapsing the edge `e_k` of the theta graph -/

/-- The free generator `x_j^{(k)} = r_j r_k` (the loop "cross arc `j` north→south, come back along arc `k`").
For `j = k` it is `1`; the other two are the free basis of `Γ̄(2)` attached to the spanning tree `{e_k}`. -/
def gen (k j : ZMod 3) : M2ˣ := reflU j * reflU k

lemma gen_self (k : ZMod 3) : gen k k = 1 := reflU_mul_self k

/-- The letters of the word `w_k` of a based syzygy sequence: position with parity flag `p`
(`true` = even position, crossing north→south, positive letter) contributes `x_{s_i}^{±1}` unless
`s_i = k`. This is Heretic's (T008) letter map, as a list over the alphabet `ZMod 3 × Bool` of
`FreeGroup (ZMod 3)`. -/
def letters (k : ZMod 3) : List (ZMod 3) → Bool → List (ZMod 3 × Bool)
  | [], _ => []
  | a :: t, p => (if a = k then [] else [(a, p)]) ++ letters k t (!p)

/-- The based word `w_k ∈ F(x_j : j ≠ k)` of an (even, based at an even position) syzygy sequence. -/
def word (k : ZMod 3) (s : List (ZMod 3)) : FreeGroup (ZMod 3) := FreeGroup.mk (letters k s true)

/-- Product of the reflections `r_{s_0} r_{s_1} ⋯` (in the unit group). -/
def reflProdU (s : List (ZMod 3)) : M2ˣ := (s.map reflU).prod

/-- Product of the reflections `r_{s_0} r_{s_1} ⋯` (as a matrix). -/
def reflProd (s : List (ZMod 3)) : M2 := (s.map refl).prod

lemma reflProdU_coe (s : List (ZMod 3)) : (reflProdU s : M2) = reflProd s := by
  induction s with
  | nil => simp [reflProdU, reflProd]
  | cons a t ih =>
    simp only [reflProdU, reflProd, List.map_cons, List.prod_cons, Units.val_mul] at ih ⊢
    rw [ih]; rfl

/-- the "prefix" `1` (at north) or `r_k` (at south). -/
def pre (k : ZMod 3) (p : Bool) : M2ˣ := if p then 1 else reflU k

lemma lift_letters (k : ZMod 3) (s : List (ZMod 3)) (p : Bool) :
    pre k p * FreeGroup.lift (gen k) (FreeGroup.mk (letters k s p)) =
      reflProdU s * pre k (p ^^ decide (Odd s.length)) := by
  induction s generalizing p with
  | nil => simp [letters, reflProdU]
  | cons a t ih =>
    have hstep : pre k p * FreeGroup.lift (gen k) (FreeGroup.mk (if a = k then [] else [(a, p)])) =
        reflU a * pre k (!p) := by
      by_cases ha : a = k
      · subst ha
        cases p <;> simp [pre, FreeGroup.lift_mk, reflU_mul_self]
      · cases p <;>
          simp [pre, ha, FreeGroup.lift_mk, gen, _root_.mul_inv_rev, reflU_inv, ← mul_assoc, reflU_mul_self]
    have hsplit : FreeGroup.mk (letters k (a :: t) p) =
        FreeGroup.mk (if a = k then [] else [(a, p)]) * FreeGroup.mk (letters k t (!p)) := by
      rw [letters, FreeGroup.mul_mk]
    rw [hsplit, map_mul, ← mul_assoc, hstep, mul_assoc, ih (!p)]
    simp only [reflProdU, List.map_cons, List.prod_cons, mul_assoc, List.length_cons]
    congr 2
    have hpar : decide (Odd t.length) = !decide (Even t.length) := by
      rcases Nat.even_or_odd t.length with h | h
      · simp [h, Nat.not_odd_iff_even.mpr h]
      · simp [h, Nat.not_even_iff_odd.mpr h]
    cases p <;> simp [Nat.odd_add_one, hpar]

/-- **The letter map is the change of basis `r ↦ x^{(k)}`.** For an even-length syzygy sequence `s`,
the free word `w_k(s)`, evaluated on the generators `x_j^{(k)} = r_j r_k`, is the product of the
reflections `r_{s_0} ⋯ r_{s_{n-1}}`. In particular the matrix does not depend on `k`. -/
theorem lift_word (k : ZMod 3) (s : List (ZMod 3)) (hs : Even s.length) :
    FreeGroup.lift (gen k) (word k s) = reflProdU s := by
  have := lift_letters k s true
  simp only [pre, ite_true, one_mul] at this
  rw [word, this]
  simp [Nat.not_odd_iff_even.mpr hs]

/-- **Label independence.** The three words `w_0, w_1, w_2` (of different lengths, Heretic T008) represent
one and the same element of `GL(2,ℤ)`. -/
theorem lift_word_indep (k k' : ZMod 3) (s : List (ZMod 3)) (hs : Even s.length) :
    FreeGroup.lift (gen k) (word k s) = FreeGroup.lift (gen k') (word k' s) := by
  rw [lift_word k s hs, lift_word k' s hs]


/-- **Convention check.** With the tree edge `e_0`, the generators are Visionary's (T005) `x` and `y⁻¹`
(up to the `PSL` sign): `x_1^{(0)} = [[1,2],[0,1]]`, `x_2^{(0)} = -[[1,0],[2,1]]`. All six generators are
parabolic (`|tr| = 2`): they are the puncture loops. -/
theorem gen_zero : (gen 0 1 : M2) = Modular.xM ∧ (gen 0 2 : M2) = -Modular.yInv := by
  constructor <;> decide

theorem gen_parabolic (k j : ZMod 3) (h : j ≠ k) :
    (gen k j : M2).trace = 2 ∨ (gen k j : M2).trace = -2 := by
  fin_cases k <;> fin_cases j <;> first | exact absurd rfl h | decide

/-- The figure-eight `0 1 2 0 1 2` with tree edge `e_0`: `w_0 = x_1⁻¹ x_2 x_1 x_2⁻¹` (a commutator, 4 letters). -/
example : letters 0 [0, 1, 2, 0, 1, 2] true = [(1, false), (2, true), (1, true), (2, false)] := by
  decide

/-! ### The word `w_k` is freely reduced -/

lemma letters_nil (k : ZMod 3) (p : Bool) : letters k [] p = [] := rfl

lemma letters_cons_self (k : ZMod 3) (t : List (ZMod 3)) (p : Bool) :
    letters k (k :: t) p = letters k t (!p) := by simp [letters]

lemma letters_cons_ne (k a : ZMod 3) (t : List (ZMod 3)) (p : Bool) (ha : a ≠ k) :
    letters k (a :: t) p = (a, p) :: letters k t (!p) := by simp [letters, ha]

/-- **N2, reducedness.** For a stutter-free syzygy sequence (`s_i ≠ s_{i+1}`), the letter list of `w_k`
is a freely reduced word: no `x x⁻¹` ever appears, so `|w_k| = n_s - m_k` is the length of the
reduced word (`FreeGroup.IsReduced`, Mathlib). -/
theorem letters_isReduced (k : ZMod 3) (s : List (ZMod 3)) (hs : s.IsChain (· ≠ ·)) (p : Bool) :
    FreeGroup.IsReduced (letters k s p) := by
  induction s generalizing p with
  | nil => exact FreeGroup.IsReduced.nil
  | cons a t ih =>
    have ht : t.IsChain (· ≠ ·) := hs.tail
    by_cases ha : a = k
    · subst ha; rw [letters_cons_self]; exact ih ht _
    · rw [letters_cons_ne k a t p ha]
      unfold FreeGroup.IsReduced
      rw [List.isChain_cons]
      refine ⟨?_, ih ht _⟩
      intro y hy
      cases t with
      | nil => simp [letters] at hy
      | cons b t' =>
        have hab : a ≠ b := (List.isChain_cons_cons.mp hs).1
        by_cases hb : b = k
        · subst hb
          rw [letters_cons_self] at hy
          cases t' with
          | nil => simp [letters] at hy
          | cons c t'' =>
            have hc : c ≠ b := fun h => (List.isChain_cons_cons.mp ht).1 h.symm
            rw [letters_cons_ne _ c t'' _ hc] at hy
            simp only [List.head?_cons, Option.mem_def, Option.some.injEq] at hy
            subst hy
            intro _; simp
        · rw [letters_cons_ne k b t' _ hb] at hy
          simp only [List.head?_cons, Option.mem_def, Option.some.injEq] at hy
          subst hy
          intro h; exact absurd h hab

/-- Every letter of `w_k` is a generator `x_j` with `j ≠ k`: `w_k` lies in the rank-2 free group
`F(x_j : j ≠ k)`. -/
theorem letters_ne (k : ZMod 3) (s : List (ZMod 3)) (p : Bool) :
    ∀ x ∈ letters k s p, x.1 ≠ k := by
  induction s generalizing p with
  | nil => simp [letters]
  | cons a t ih =>
    intro x hx
    by_cases ha : a = k
    · subst ha; rw [letters_cons_self] at hx; exact ih _ x hx
    · rw [letters_cons_ne k a t p ha] at hx
      rcases List.mem_cons.mp hx with h | h
      · subst h; exact ha
      · exact ih _ x h

/-- The length of `w_k` is the number of syzygies not of type `k` (Heretic's `|w_k| = n_s - m_k`). -/
theorem letters_length (k : ZMod 3) (s : List (ZMod 3)) (p : Bool) :
    (letters k s p).length = (s.filter (· ≠ k)).length := by
  induction s generalizing p with
  | nil => rfl
  | cons a t ih =>
    by_cases ha : a = k
    · subst ha; rw [letters_cons_self, ih]; simp
    · rw [letters_cons_ne k a t p ha, List.length_cons, ih]; simp [ha]

/-- Hence `toWord (w_k)` is exactly the letter list: the reduced word of `w_k` has length `n_s - m_k`. -/
theorem toWord_word (k : ZMod 3) (s : List (ZMod 3)) (hs : s.IsChain (· ≠ ·)) :
    (word k s).toWord = letters k s true := by
  rw [word, FreeGroup.toWord_mk]
  exact (letters_isReduced k s hs true).reduce_eq


lemma odd_succ_bool (n : ℕ) : decide (Odd (n + 1)) = !decide (Odd n) := by
  rcases Nat.even_or_odd n with h | h
  · simp [Nat.not_odd_iff_even.mpr h, h.add_one]
  · simp [h, Nat.not_odd_iff_even.mpr h.add_one]

lemma letters_append (k : ZMod 3) (s t : List (ZMod 3)) (p : Bool) :
    letters k (s ++ t) p = letters k s p ++ letters k t (p ^^ decide (Odd s.length)) := by
  induction s generalizing p with
  | nil => simp [letters]
  | cons a s' ih =>
    rw [List.cons_append, letters, letters, ih, List.append_assoc, List.length_cons, odd_succ_bool]
    cases p <;> simp

/-- A word `L` with `L ++ L` reduced is cyclically reduced. -/
lemma isCyclicallyReduced_of_append_self {α : Type*} (L : List (α × Bool))
    (h : FreeGroup.IsReduced (L ++ L)) : FreeGroup.IsCyclicallyReduced L := by
  unfold FreeGroup.IsReduced at h
  rw [List.isChain_append] at h
  exact ⟨h.1, h.2.2⟩

/-- **N2, cyclic reducedness.** For a cyclically stutter-free syzygy sequence of even length
(`s_i ≠ s_{i+1}` cyclically), `w_k` is cyclically reduced: its length `n_s - m_k` is the minimal length
in its conjugacy class (Heretic's `|w_k| = n_s - m_k` is a statement about free homotopy classes). -/
theorem letters_isCyclicallyReduced (k : ZMod 3) (s : List (ZMod 3)) (hs : s.IsChain (· ≠ ·))
    (hcyc : ∀ a ∈ s.getLast?, ∀ b ∈ s.head?, a ≠ b) (he : Even s.length) :
    FreeGroup.IsCyclicallyReduced (letters k s true) := by
  apply isCyclicallyReduced_of_append_self
  have h2 : (s ++ s).IsChain (· ≠ ·) := List.isChain_append.mpr ⟨hs, hs, hcyc⟩
  have := letters_isReduced k (s ++ s) h2 true
  have ho : decide (Odd s.length) = false := by simp [Nat.not_odd_iff_even.mpr he]
  rwa [letters_append, ho, Bool.xor_false] at this


/-! ### The letter map is the `π₁` isomorphism of the theta graph (combinatorial form)

`π₁(Θ, N)` is the group of closed edge paths at the north vertex modulo backtracking `e_j e_j⁻¹`; its
reduced representatives are exactly the stutter-free syzygy sequences of even length. We show:
(1) concatenation goes to the product (`word_append`) and backtracking does not change the free-group
element (`word_backtrack`), so the letter map is a homomorphism `π₁(Θ,N) → F(x_j : j ≠ k)`;
(2) on reduced representatives it is a bijection onto reduced words in the letters `x_j^{±1}`, `j ≠ k`
(`decode_letters`, `letters_decode`, `decode_isChain`, `decode_even`), hence an isomorphism. -/

lemma word_append (k : ZMod 3) (s t : List (ZMod 3)) (hs : Even s.length) :
    word k (s ++ t) = word k s * word k t := by
  have ho : decide (Odd s.length) = false := by simp [Nat.not_odd_iff_even.mpr hs]
  rw [word, letters_append, ho, Bool.xor_false, ← FreeGroup.mul_mk]; rfl

/-- Backtracking (`… j j …`: crossing an arc and coming straight back) is invisible in `w_k`. -/
lemma word_backtrack (k j : ZMod 3) (s t : List (ZMod 3)) :
    FreeGroup.mk (letters k (s ++ [j, j] ++ t) true) = FreeGroup.mk (letters k (s ++ t) true) := by
  rw [letters_append, letters_append, letters_append]
  set q := true ^^ decide (Odd s.length) with hq
  have hpar : (true ^^ decide (Odd (s ++ [j, j]).length)) = q := by
    rw [hq, List.length_append]
    have : decide (Odd (s.length + [j, j].length)) = decide (Odd s.length) := by
      simp only [List.length_cons, List.length_nil]
      rw [odd_succ_bool, odd_succ_bool]; simp
    rw [this]
  rw [hpar]
  by_cases hj : j = k
  · subst hj; simp [letters]
  · have : letters k [j, j] q = [(j, q), (j, !q)] := by simp [letters, hj]
    rw [this]
    apply Quot.sound
    have := @FreeGroup.Red.Step.not _ (letters k s true) (letters k t q) j q
    simp [List.append_assoc]

/-- Inverse of the letter map: re-insert the collapsed edge `e_k` wherever two consecutive letters
have the same sign (and at the start/end if needed). -/
def decode (k : ZMod 3) : List (ZMod 3 × Bool) → Bool → List (ZMod 3)
  | [], p => if p then [] else [k]
  | x :: w, p => if x.2 = p then x.1 :: decode k w (!p) else k :: x.1 :: decode k w p

theorem letters_decode (k : ZMod 3) (w : List (ZMod 3 × Bool)) (hw : ∀ x ∈ w, x.1 ≠ k) (p : Bool) :
    letters k (decode k w p) p = w := by
  induction w generalizing p with
  | nil => cases p <;> simp [decode, letters]
  | cons x w ih =>
    have hx : x.1 ≠ k := hw x (List.mem_cons_self ..)
    have hw' : ∀ y ∈ w, y.1 ≠ k := fun y hy => hw y (List.mem_cons_of_mem _ hy)
    obtain ⟨j, b⟩ := x
    by_cases hb : b = p
    · subst hb; simp only [decode, ite_true]
      rw [letters_cons_ne k j _ _ hx, ih hw']
    · simp only [decode, hb, ite_false]
      rw [letters_cons_self, letters_cons_ne k j _ _ hx]
      have h1 : (!p) = b := by cases b <;> cases p <;> simp_all
      have h2 : (!b) = p := by rw [← h1, Bool.not_not]
      rw [h1, h2, ih hw']

theorem decode_letters (k : ZMod 3) :
    ∀ (s : List (ZMod 3)) (p : Bool), s.IsChain (· ≠ ·) → (p ^^ decide (Odd s.length)) = true →
      decode k (letters k s p) p = s
  | [], p, _, hp => by simp at hp; subst hp; simp [letters, decode]
  | [a], p, _, hp => by
      simp at hp
      by_cases ha : a = k
      · subst ha; rw [letters_cons_self]; simp [letters, decode, hp]
      · rw [letters_cons_ne k a _ _ ha]; simp [letters, decode, hp]
  | a :: b :: t, p, hs, hp => by
      have hab : a ≠ b := (List.isChain_cons_cons.mp hs).1
      have hbt : (b :: t).IsChain (· ≠ ·) := hs.tail
      have hpar1 : ((!p) ^^ decide (Odd (b :: t).length)) = true := by
        rw [← hp, List.length_cons (a := a), odd_succ_bool]; cases p <;> simp
      by_cases ha : a = k
      · rw [ha] at hab ⊢
        rw [letters_cons_self, letters_cons_ne _ b _ _ (Ne.symm hab)]
        have hpar2 : (p ^^ decide (Odd t.length)) = true := by
          rw [← hpar1, List.length_cons, odd_succ_bool]; cases p <;> simp
        have ht : t.IsChain (· ≠ ·) := hbt.tail
        simp only [decode, Bool.not_not]
        have : ((!p) = p) = False := by cases p <;> simp
        simp only [this, ite_false]
        rw [decode_letters k t p ht hpar2]
      · rw [letters_cons_ne k a _ _ ha]
        simp only [decode, ite_true]
        rw [decode_letters k (b :: t) (!p) hbt hpar1]

/-- The decoded sequence is stutter-free (when the word is reduced). -/
theorem decode_isChain (k : ZMod 3) (w : List (ZMod 3 × Bool)) (hw : ∀ x ∈ w, x.1 ≠ k)
    (hred : FreeGroup.IsReduced w) (p : Bool) : (decode k w p).IsChain (· ≠ ·) := by
  induction w generalizing p with
  | nil => cases p <;> simp [decode]
  | cons x w ih =>
    have hx : x.1 ≠ k := hw x (List.mem_cons_self ..)
    have hw' : ∀ y ∈ w, y.1 ≠ k := fun y hy => hw y (List.mem_cons_of_mem _ hy)
    have hred' : FreeGroup.IsReduced w := by
      unfold FreeGroup.IsReduced at hred ⊢; exact hred.tail
    -- the head of `decode k w q`: either `k`, or the generator of the first letter of `w`
    have hhead : ∀ q, ∀ y ∈ (decode k w q).head?, y = k ∨ (∃ z ∈ w.head?, y = z.1 ∧ z.2 = q) := by
      intro q y hy
      cases w with
      | nil => cases q <;> simp [decode] at hy; exact Or.inl hy.symm
      | cons z w' =>
        by_cases hz : z.2 = q
        · simp only [decode, hz, ite_true, List.head?_cons, Option.mem_def, Option.some.injEq] at hy
          exact Or.inr ⟨z, by simp, hy.symm, hz⟩
        · simp only [decode, hz, ite_false, List.head?_cons, Option.mem_def, Option.some.injEq] at hy
          exact Or.inl hy.symm
    obtain ⟨j, b⟩ := x
    simp only at hx
    by_cases hb : b = p
    · simp only [decode, hb, ite_true]
      rw [List.isChain_cons]
      refine ⟨fun y hy => ?_, ih hw' hred' _⟩
      rcases hhead (!p) y hy with h | ⟨z, hz, rfl, hz2⟩
      · rw [h]; exact hx
      · intro hjz
        unfold FreeGroup.IsReduced at hred
        rw [List.isChain_cons] at hred
        have h2 := hred.1 z hz (by simp [hjz])
        simp only at h2; rw [← h2, hb] at hz2; cases p <;> simp at hz2
    · simp only [decode, hb, ite_false]
      rw [List.isChain_cons_cons, List.isChain_cons]
      refine ⟨Ne.symm hx, ⟨fun y hy => ?_, ih hw' hred' _⟩⟩
      rcases hhead p y hy with h | ⟨z, hz, rfl, hz2⟩
      · rw [h]; exact hx
      · intro hjz
        unfold FreeGroup.IsReduced at hred
        rw [List.isChain_cons] at hred
        have h2 := hred.1 z hz (by simp [hjz])
        simp only at h2; exact hb (h2.trans hz2)

theorem decode_even (k : ZMod 3) (w : List (ZMod 3 × Bool)) (p : Bool) :
    (p ^^ decide (Odd (decode k w p).length)) = true := by
  induction w generalizing p with
  | nil => cases p <;> simp [decode]
  | cons x w ih =>
    by_cases hb : x.2 = p
    · simp only [decode, hb, ite_true, List.length_cons, odd_succ_bool]
      have := ih (!p); cases p <;> simp_all
    · simp only [decode, hb, ite_false, List.length_cons, odd_succ_bool]
      have := ih p; cases p <;> simp_all

/-- **N2: the letter map is a bijection** between stutter-free syzygy sequences of even length (reduced
closed edge paths of the theta graph at the north vertex) and reduced words in `x_j^{±1}`, `j ≠ k`. -/
theorem letters_bijection (k : ZMod 3) :
    (∀ s : List (ZMod 3), s.IsChain (· ≠ ·) → Even s.length →
        FreeGroup.IsReduced (letters k s true) ∧ (∀ x ∈ letters k s true, x.1 ≠ k) ∧
        decode k (letters k s true) true = s) ∧
    (∀ w : List (ZMod 3 × Bool), FreeGroup.IsReduced w → (∀ x ∈ w, x.1 ≠ k) →
        (decode k w true).IsChain (· ≠ ·) ∧ Even (decode k w true).length ∧
        letters k (decode k w true) true = w) := by
  refine ⟨fun s hs he => ⟨letters_isReduced k s hs true, letters_ne k s true, ?_⟩,
    fun w hred hw => ⟨decode_isChain k w hw hred true, ?_, letters_decode k w hw true⟩⟩
  · exact decode_letters k s true hs (by simp [Nat.not_odd_iff_even.mpr he])
  · have := decode_even k w true
    rcases Nat.even_or_odd (decode k w true).length with h | h
    · exact h
    · simp [h] at this

/-! ### Series coding: the reflection product is conjugate (up to sign) to the `L/R` cutting product -/

/-- Series' letters: `L = [[1,0],[1,1]]`, `R = [[1,1],[0,1]]` (`true ↦ L`). -/
def LR (c : Bool) : M2 := if c then !![1, 0; 1, 1] else !![1, 1; 0, 1]

/-- The cutting letter of the step `a → b` taken at a position of parity `p` (`true` = even):
`L` iff `ε = (-1)^i δ = +1`, where `δ = b - a ∈ {±1}`. Same convention as `Syzygy.cut`
(`L ↦ 0`): `cut = bit δ + par`. -/
def cutL (a b : ZMod 3) (p : Bool) : Bool := (b - a = 1 && p) || (b - a = 2 && !p)

/-- The cutting word of a path `s_0 s_1 ⋯ s_m` (one letter per step). -/
def cutWord : List (ZMod 3) → Bool → List Bool
  | a :: b :: t, p => cutL a b p :: cutWord (b :: t) (!p)
  | _, _ => []

/-- Frames: `frame j p` sends the reference oriented side to side `j` of the triangle seen from the
hemisphere of parity `p`. Found by solving the transfer equations below (all 12 hold). -/
def frame (j : ZMod 3) (p : Bool) : M2 :=
  if j = 0 then (if p then !![0, -1; 1, 0] else !![-1, 0; 0, 1])
  else if j = 1 then (if p then !![1, 1; 0, 1] else !![1, 1; 1, 0])
  else (if p then !![1, 0; 1, 1] else !![0, 1; 1, 1])

lemma frame_det (j : ZMod 3) (p : Bool) : (frame j p).det = 1 ∨ (frame j p).det = -1 := by
  fin_cases j <;> cases p <;> decide

/-- **Transfer equation** (one syzygy step): `r_a · F(b, ¬p) = ± F(a, p) · E(cut)` for `a ≠ b`. -/
lemma transfer_step (a b : ZMod 3) (p : Bool) (hab : a ≠ b) :
    PEq (refl a * frame b (!p)) (frame a p * LR (cutL a b p)) := by
  unfold PEq
  fin_cases a <;> fin_cases b <;> cases p <;> first | exact absurd rfl hab | decide

/-- Transfer along a stutter-free path `a = s_0, s_1, …, s_m`. -/
theorem transfer_path (a : ZMod 3) (t : List (ZMod 3)) (p : Bool) (h : (a :: t).IsChain (· ≠ ·)) :
    PEq (reflProd (a :: t).dropLast * frame ((a :: t).getLast (List.cons_ne_nil a t))
        (p ^^ decide (Odd t.length)))
      (frame a p * ((cutWord (a :: t) p).map LR).prod) := by
  induction t generalizing a p with
  | nil => simp only [List.dropLast_singleton, List.getLast_singleton, List.length_nil]
           simp [reflProd, cutWord, PEq]
  | cons b t ih =>
    have hab : a ≠ b := (List.isChain_cons_cons.mp h).1
    have h' : (b :: t).IsChain (· ≠ ·) := h.tail
    have e1 : (a :: b :: t).dropLast = a :: (b :: t).dropLast := by simp
    have e2 : (a :: b :: t).getLast (List.cons_ne_nil a (b :: t)) =
        (b :: t).getLast (List.cons_ne_nil b t) := List.getLast_cons _
    have e3 : (p ^^ decide (Odd (b :: t).length)) = ((!p) ^^ decide (Odd t.length)) := by
      rw [List.length_cons, odd_succ_bool]; cases p <;> simp
    rw [e1, e2, e3]
    have ihb := ih b (!p) h'
    simp only [reflProd, List.map_cons, List.prod_cons, cutWord] at ihb ⊢
    rw [mul_assoc]
    refine PEq.trans ((PEq.rfl' (refl a)).mul ihb) ?_
    rw [← mul_assoc, ← mul_assoc]
    exact (transfer_step a b p hab).mul (PEq.rfl' _)

/-- **Series coding (closed loops).** For a cyclically stutter-free syzygy sequence `s = a :: t` of even
length, `r_{s_0} ⋯ r_{s_{n-1}} · F = ± F · ∏ E(ε_i)`, where `ε_i` are the cutting letters of the closed
path `s ++ [s_0]`. So the class of the loop in `PGL(2,ℤ)` is the class of Series' `L/R` word. -/
theorem series_loop (a : ZMod 3) (t : List (ZMod 3)) (h : (a :: t).IsChain (· ≠ ·))
    (hcyc : (a :: t).getLast (List.cons_ne_nil a t) ≠ a) (he : Even (a :: t).length) :
    PEq (reflProd (a :: t) * frame a true)
      (frame a true * ((cutWord (a :: t ++ [a]) true).map LR).prod) := by
  have hc : (a :: (t ++ [a])).IsChain (· ≠ ·) := by
    have : (a :: t ++ [a]) = (a :: t) ++ [a] := rfl
    rw [← List.cons_append]
    exact List.isChain_append.mpr ⟨h, List.isChain_singleton _, by
      intro x hx y hy
      simp only [List.head?_cons, Option.mem_def, Option.some.injEq] at hy
      subst hy
      rw [List.getLast?_eq_some_getLast (List.cons_ne_nil a t)] at hx
      simp only [Option.mem_def, Option.some.injEq] at hx
      rw [← hx]; exact hcyc⟩
  have := transfer_path a (t ++ [a]) true hc
  have e1 : (a :: (t ++ [a])).dropLast = a :: t := by
    rw [← List.cons_append, List.dropLast_concat]
  have e2 : (a :: (t ++ [a])).getLast (List.cons_ne_nil a (t ++ [a])) = a := by
    simp
  have e3 : (true ^^ decide (Odd (t ++ [a]).length)) = true := by
    have : (t ++ [a]).length = (a :: t).length := by simp
    rw [this]; simp only [Nat.not_odd_iff_even.mpr he, decide_false, Bool.xor_false]
  rw [e1, e2, e3] at this
  exact this

/-- Conjugation by an invertible frame preserves the trace (up to the sign). -/
lemma trace_of_conj (X Y F : M2) (hF : F.det = 1 ∨ F.det = -1) (h : PEq (X * F) (F * Y)) :
    X.trace = Y.trace ∨ X.trace = -Y.trace := by
  have hu : IsUnit F.det := by rcases hF with h | h <;> rw [h] <;> simp
  have hX : X = X * F * F⁻¹ := by rw [mul_assoc, Matrix.mul_nonsing_inv _ hu, mul_one]
  have hY : (F * Y * F⁻¹).trace = Y.trace := by
    rw [Matrix.trace_mul_cycle, Matrix.nonsing_inv_mul _ hu, one_mul]
  rcases h with h | h
  · left; rw [hX, h, hY]
  · right; rw [hX, h, neg_mul, Matrix.trace_neg, hY]

/-- **Traces from the cutting word.** `tr(r_{s_0} ⋯ r_{s_{n-1}}) = ± tr ∏ E(ε_i)`. This is the identity
the Craftsman's and Architect's scripts use (trace of the class computed from the cutting word). -/
theorem trace_series (a : ZMod 3) (t : List (ZMod 3)) (h : (a :: t).IsChain (· ≠ ·))
    (hcyc : (a :: t).getLast (List.cons_ne_nil a t) ≠ a) (he : Even (a :: t).length) :
    (reflProd (a :: t)).trace = ((cutWord (a :: t ++ [a]) true).map LR).prod.trace ∨
      (reflProd (a :: t)).trace = -((cutWord (a :: t ++ [a]) true).map LR).prod.trace :=
  trace_of_conj _ _ _ (frame_det a true) (series_loop a t h hcyc he)


/-- Sanity check on the figure-eight sequence `0 1 2 0 1 2`: cutting word `LRLRLR`, trace `±18`. -/
example : cutWord ([0, 1, 2, 0, 1, 2] ++ [0]) true = [true, false, true, false, true, false] ∧
    ((reflProd [0, 1, 2, 0, 1, 2]).trace = 18 ∨ (reflProd [0, 1, 2, 0, 1, 2]).trace = -18) := by
  decide

/-! ### Symmetries of the syzygy sequence become powers (the combinatorial core of the lift, N1) -/

lemma reflProd_append (u v : List (ZMod 3)) : reflProd (u ++ v) = reflProd u * reflProd v := by
  simp [reflProd, List.map_append, List.prod_append]

lemma reflProd_det (u : List (ZMod 3)) : (reflProd u).det = (-1) ^ u.length := by
  induction u with
  | nil => simp [reflProd]
  | cons a t ih =>
    simp only [reflProd, List.map_cons, List.prod_cons, det_mul, List.length_cons] at ih ⊢
    rw [ih, refl_det, pow_succ]; ring

/-- Time reversal: the reversed sequence gives the inverse matrix. -/
lemma reflProd_reverse (u : List (ZMod 3)) : reflProd u.reverse * reflProd u = 1 := by
  induction u with
  | nil => simp [reflProd]
  | cons a t ih =>
    rw [List.reverse_cons, reflProd_append]
    simp only [reflProd, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one] at ih ⊢
    calc (List.map refl t.reverse).prod * refl a * (refl a * (List.map refl t).prod)
        = (List.map refl t.reverse).prod * (refl a * refl a) * (List.map refl t).prod := by
          simp only [mul_assoc]
      _ = 1 := by rw [refl_sq, mul_one, ih]

/-- Every reflection is `≡ I (mod 2)`: the reflection group lies in the level-2 congruence group. -/
lemma red_refl (j : ZMod 3) : Modular.red (refl j) = 1 := by
  fin_cases j <;> decide

lemma red_reflProd (u : List (ZMod 3)) : Modular.red (reflProd u) = 1 := by
  induction u with
  | nil => simp [reflProd, Modular.red]
  | cons a t ih =>
    simp only [reflProd, List.map_cons, List.prod_cons] at ih ⊢
    rw [Modular.red, map_mul, ← Modular.red, ← Modular.red, red_refl, ih, mul_one]

/-- If `μ` normalizes the reflections with label permutation `π`, it moves through a reflection word. -/
lemma conj_reflProd (π : ZMod 3 → ZMod 3) (μ : M2) (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ))
    (u : List (ZMod 3)) : PEq (μ * reflProd u) (reflProd (u.map π) * μ) := by
  induction u with
  | nil => simp [reflProd, PEq]
  | cons a t ih =>
    simp only [reflProd, List.map_cons, List.prod_cons] at ih ⊢
    rw [← mul_assoc]
    refine PEq.trans ((hμ a).mul (PEq.rfl' _)) ?_
    rw [mul_assoc, mul_assoc]
    exact (PEq.rfl' _).mul ih

/-- **Order-3 symmetry ⇒ cube.** If `s = u · π(u) · π²(u)` and `μ` realizes `π` with `μ³ = ±1`, then
`W(s) = ± (W(u) μ)³`. -/
theorem cube_of_symm (π : ZMod 3 → ZMod 3) (μ : M2) (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ))
    (h3 : PEq (μ ^ 3) 1) (u : List (ZMod 3)) :
    PEq (reflProd (u ++ u.map π ++ (u.map π).map π)) ((reflProd u * μ) ^ 3) := by
  set A := reflProd u
  set B := reflProd (u.map π)
  set C := reflProd ((u.map π).map π)
  have hA : PEq (μ * A) (B * μ) := conj_reflProd π μ hμ u
  have hB : PEq (μ * B) (C * μ) := conj_reflProd π μ hμ (u.map π)
  rw [reflProd_append, reflProd_append]
  have e1 : (A * μ) ^ 3 = A * (μ * A) * (μ * A) * μ := by simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  rw [e1]
  have s1 : PEq (A * (μ * A) * (μ * A) * μ) (A * (B * μ) * (B * μ) * μ) :=
    ((((PEq.rfl' A).mul hA).mul hA).mul (PEq.rfl' μ))
  have e2 : A * (B * μ) * (B * μ) * μ = A * B * (μ * B) * (μ * μ) := by simp only [mul_assoc]
  have s2 : PEq (A * B * (μ * B) * (μ * μ)) (A * B * (C * μ) * (μ * μ)) :=
    ((PEq.rfl' _).mul hB).mul (PEq.rfl' _)
  have e3 : A * B * (C * μ) * (μ * μ) = A * B * C * μ ^ 3 := by
    simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have s3 : PEq (A * B * C * μ ^ 3) (A * B * C * 1) := (PEq.rfl' _).mul h3
  rw [mul_one] at s3
  exact (s1.trans (e2 ▸ s2)).trans (e3 ▸ s3) |>.symm

/-- **Order-2 symmetry ⇒ square.** If `s = u · π(u)` and `μ` realizes `π` with `μ² = ±1`, then
`W(s) = ± (W(u) μ)²`. -/
theorem square_of_symm (π : ZMod 3 → ZMod 3) (μ : M2) (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ))
    (h2 : PEq (μ ^ 2) 1) (u : List (ZMod 3)) :
    PEq (reflProd (u ++ u.map π)) ((reflProd u * μ) ^ 2) := by
  set A := reflProd u
  set B := reflProd (u.map π)
  have hA : PEq (μ * A) (B * μ) := conj_reflProd π μ hμ u
  rw [reflProd_append]
  have e1 : (A * μ) ^ 2 = A * (μ * A) * μ := by simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  rw [e1]
  have s1 : PEq (A * (μ * A) * μ) (A * (B * μ) * μ) := ((PEq.rfl' A).mul hA).mul (PEq.rfl' μ)
  have e2 : A * (B * μ) * μ = A * B * μ ^ 2 := by simp only [pow_succ, pow_zero, one_mul, mul_assoc]
  have s2 : PEq (A * B * μ ^ 2) (A * B * 1) := (PEq.rfl' _).mul h2
  rw [mul_one] at s2
  exact (s1.trans (e2 ▸ s2)).symm

/-! #### The triangle's symmetries: the relabelings as elements of `PGL(2,ℤ)` -/

/-- The rotation of order 3 of the ideal triangle (`0 → 1 → ∞`): relabeling `j ↦ j + 1`. -/
def tau : M2 := !![1, -1; 1, 0]
/-- Its square: relabeling `j ↦ j + 2`. -/
def tau2 : M2 := !![0, -1; 1, -1]

lemma tau_conj (j : ZMod 3) : PEq (tau * refl j) (refl (j + 1) * tau) := by
  unfold PEq; fin_cases j <;> decide
lemma tau2_conj (j : ZMod 3) : PEq (tau2 * refl j) (refl (j + 2) * tau2) := by
  unfold PEq; fin_cases j <;> decide
lemma tau_cube : PEq (tau ^ 3) 1 := by unfold PEq; decide
lemma tau2_cube : PEq (tau2 ^ 3) 1 := by unfold PEq; decide
lemma tau_det : tau.det = 1 := by decide
lemma tau2_det : tau2.det = 1 := by decide

/-- The mirror symmetry of the triangle fixing side `m`: relabeling `j ↦ 2m - j` (the transposition
of the other two labels), a determinant `-1` element. -/
def mu (m : ZMod 3) : M2 :=
  if m = 0 then !![0, 1; 1, 0] else if m = 1 then !![1, 0; 1, -1] else !![-1, 1; 0, 1]

lemma mu_conj (m j : ZMod 3) : PEq (mu m * refl j) (refl (2 * m - j) * mu m) := by
  unfold PEq; fin_cases m <;> fin_cases j <;> decide
lemma mu_sq (m : ZMod 3) : PEq (mu m ^ 2) 1 := by unfold PEq; fin_cases m <;> decide
lemma mu_det (m : ZMod 3) : (mu m).det = -1 := by fin_cases m <;> decide
lemma red_mu_ne_one (m : ZMod 3) : Modular.red (mu m) ≠ 1 := by fin_cases m <;> decide

/-! #### Theorem C (choreographies) and the half-period rules, combinatorial form -/

/-- **Choreography ⇒ odd cube (Theorem C, combinatorial form).** Let the syzygy sequence be
`s = u · (u + c) · (u + 2c)` with `c ≠ 0` (invariance under a shift by `n/3` composed with a 3-cycle of
labels) and `|u| = n/3` even (a 3-cycle preserves the hemispheres). Then the class of `s` is
`W = ± g³` with `det g = 1` and `tr g` odd (`g mod 2` is a 3-cycle). -/
theorem choreography_cube (u : List (ZMod 3)) (hu : Even u.length) (c : ZMod 3) (hc : c ≠ 0) :
    ∃ g : M2, g.det = 1 ∧ Odd g.trace ∧
      PEq (reflProd (u ++ u.map (· + c) ++ (u.map (· + c)).map (· + c))) (g ^ 3) := by
  have key : ∀ μ : M2, (∀ j, PEq (μ * refl j) (refl (j + c) * μ)) → PEq (μ ^ 3) 1 → μ.det = 1 →
      Odd μ.trace →
      ∃ g : M2, g.det = 1 ∧ Odd g.trace ∧
        PEq (reflProd (u ++ u.map (· + c) ++ (u.map (· + c)).map (· + c))) (g ^ 3) := by
    intro μ hμ h3 hdet hodd
    refine ⟨reflProd u * μ, ?_, ?_, cube_of_symm (· + c) μ hμ h3 u⟩
    · rw [det_mul, reflProd_det, hdet, hu.neg_one_pow, one_mul]
    · rw [← ZMod.intCast_eq_one_iff_odd] at hodd ⊢
      rw [← Modular.red_trace, Modular.red, map_mul, ← Modular.red, ← Modular.red, red_reflProd,
        one_mul, Modular.red_trace, hodd]
  fin_cases c
  · exact absurd rfl hc
  · exact key tau tau_conj tau_cube tau_det (by decide)
  · exact key tau2 tau2_conj tau2_cube tau2_det (by decide)

/-- Consequence: the trace of a choreography class is `±(t³ - 3t)` with `t` odd. -/
theorem choreography_trace (u : List (ZMod 3)) (hu : Even u.length) (c : ZMod 3) (hc : c ≠ 0) :
    ∃ t : ℤ, Odd t ∧
      ((reflProd (u ++ u.map (· + c) ++ (u.map (· + c)).map (· + c))).trace = t ^ 3 - 3 * t ∨
       (reflProd (u ++ u.map (· + c) ++ (u.map (· + c)).map (· + c))).trace = -(t ^ 3 - 3 * t)) := by
  obtain ⟨g, hg, hodd, hW⟩ := choreography_cube u hu c hc
  refine ⟨g.trace, hodd, ?_⟩
  rw [← Modular.trace_cube g hg]
  exact hW.trace

/-- **Half-period symmetry ⇒ square.** For `s = u · π_m(u)` with `π_m` the transposition fixing `m`:
`W = ± h²` with `h = W(u)·μ_m`, `det h = -(-1)^{|u|}` and `h ≡ μ_m (mod 2)` (a transposition). -/
theorem half_period_transposition (u : List (ZMod 3)) (m : ZMod 3) :
    PEq (reflProd (u ++ u.map (fun j => 2 * m - j))) ((reflProd u * mu m) ^ 2) ∧
      (reflProd u * mu m).det = -(-1) ^ u.length ∧
      Modular.red (reflProd u * mu m) = Modular.red (mu m) := by
  refine ⟨square_of_symm _ (mu m) (mu_conj m) (mu_sq m) u, ?_, ?_⟩
  · rw [det_mul, reflProd_det, mu_det]; ring
  · rw [Modular.red, map_mul, ← Modular.red, ← Modular.red, red_reflProd, one_mul]

/-- **Antiholomorphic half-period symmetries give `det h = -1`** (the odd-CF-period classes A/B):
* class B type, mirror ∘ transposition (hemisphere-preserving, `|u|` even): `W = ±h²`, `det h = -1`;
* class A type, mirror alone (hemisphere-swapping, `|u|` odd, `π = id`): `W = (W(u))²`, `det W(u) = -1`. -/
theorem antiholomorphic_half_period :
    (∀ (u : List (ZMod 3)) (m : ZMod 3), Even u.length →
      ∃ h : M2, h.det = -1 ∧ PEq (reflProd (u ++ u.map (fun j => 2 * m - j))) (h ^ 2)) ∧
    (∀ (u : List (ZMod 3)), Odd u.length →
      ∃ h : M2, h.det = -1 ∧ reflProd (u ++ u) = h ^ 2) := by
  refine ⟨fun u m hu => ?_, fun u hu => ?_⟩
  · obtain ⟨hsq, hdet, -⟩ := half_period_transposition u m
    exact ⟨_, by rw [hdet, hu.neg_one_pow], hsq⟩
  · exact ⟨reflProd u, by rw [reflProd_det, hu.neg_one_pow], by rw [reflProd_append, sq]⟩

/-- **Holomorphic half-period transposition** (`|u|` odd, hemisphere-swapping): `W = ±h²` with
`det h = 1` and `h mod 2` of order 2, so `tr h` is even. -/
theorem holomorphic_half_period (u : List (ZMod 3)) (m : ZMod 3) (hu : Odd u.length) :
    ∃ h : M2, h.det = 1 ∧ Even h.trace ∧
      PEq (reflProd (u ++ u.map (fun j => 2 * m - j))) (h ^ 2) := by
  obtain ⟨hsq, hdet, hred⟩ := half_period_transposition u m
  have hd : (reflProd u * mu m).det = 1 := by rw [hdet, hu.neg_one_pow]; ring
  refine ⟨_, hd, ?_, hsq⟩
  have h2 : orderOf (Modular.red (reflProd u * mu m)) = 2 := by
    rw [hred]
    have hm : (mu m).det = -1 := mu_det m
    have : orderOf (Modular.red (mu m)) ∣ 2 := by
      apply orderOf_dvd_of_pow_eq_one
      rcases mu_sq m with h | h
      · rw [← Modular.red_pow, h]; simp [Modular.red]
      · rw [← Modular.red_pow, h]; fin_cases m <;> decide
    rcases (Nat.dvd_prime Nat.prime_two).mp this with h | h
    · exact absurd (orderOf_eq_one_iff.mp h) (red_mu_ne_one m)
    · exact h
  exact ((Modular.orderOf_red_eq_two_iff _ hd).mp h2).1


/-- **Reversibility ⇒ the class is conjugate to its inverse in `PGL(2,ℤ)`.** If the reversed sequence is
the relabeled one, `s.reverse = π(s)` (time reversal composed with a relabeling realized by `μ`), then
`μ W μ⁻¹ = ± W⁻¹`, written without inverses: `μ W = ± W(s.reverse) μ` with `W(s.reverse) W = 1`. -/
theorem reversible_conj (π : ZMod 3 → ZMod 3) (μ : M2) (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ))
    (s : List (ZMod 3)) (hrev : s.reverse = s.map π) :
    PEq (μ * reflProd s) (reflProd s.reverse * μ) ∧ reflProd s.reverse * reflProd s = 1 :=
  ⟨hrev ▸ conj_reflProd π μ hμ s, reflProd_reverse s⟩

end Ouroboros.ThreeBody.Letters
