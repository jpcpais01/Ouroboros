import Ouroboros.NoThreeInLine.Basic
/-!
ARCHITECT, idea round 2: the Extension-Deficit Lemma X(n,k) and why it finishes the target.

* `freeCells A` : cells `u ∉ A` such that `insert u A` is still no-three-in-line.
* `ExtDeficit n k` : every no-three `A` with `|A| = 2n - k` has fewer than `k` free cells.
* `ext_deficit_mono` : `ExtDeficit n (k+1) → ExtDeficit n k`   (deleting one point creates one free cell).
* `ext_deficit_implies_lt` : for any `k ≤ 2n`, `ExtDeficit n k` implies every no-three set in the
  `n × n` grid has fewer than `2n` points (erase `k` points of a hypothetical `2n` set: the holes are free).
* `target_of_ext_deficit` : if for all large `n` there is some `k ≤ 2n` with `ExtDeficit n k`, then `Target`.
-/
namespace Ouroboros.NoThree

variable {n : ℕ}

theorem noThree_mono {A B : Finset (Fin n × Fin n)} (hAB : A ⊆ B) (hB : NoThreeInLine B) :
    NoThreeInLine A := fun p hp q hq r hr h1 h2 h3 => hB p (hAB hp) q (hAB hq) r (hAB hr) h1 h2 h3

/-- Free cells of `A`: cells not in `A` that can be added without creating three in line. -/
noncomputable def freeCells (A : Finset (Fin n × Fin n)) : Finset (Fin n × Fin n) := by
  classical
  exact Finset.univ.filter (fun u => u ∉ A ∧ NoThreeInLine (insert u A))

theorem mem_freeCells {A : Finset (Fin n × Fin n)} {u : Fin n × Fin n} :
    u ∈ freeCells A ↔ u ∉ A ∧ NoThreeInLine (insert u A) := by
  classical
  unfold freeCells; simp

/-- The Extension-Deficit property at `(n, k)`. -/
def ExtDeficit (n k : ℕ) : Prop :=
  ∀ A : Finset (Fin n × Fin n), NoThreeInLine A → A.card + k = 2 * n → (freeCells A).card < k

/-- Monotonicity: `X(n, k+1) → X(n, k)` for `k < 2n` (deleting one point creates one more free cell). -/
theorem ext_deficit_mono {k : ℕ} (hk : k < 2 * n) (h : ExtDeficit n (k + 1)) : ExtDeficit n k := by
  classical
  intro A' hA' hcard
  by_contra hlt
  push Not at hlt
  have hpos : 0 < A'.card := by omega
  obtain ⟨a, ha⟩ := Finset.card_pos.mp hpos
  have hA : NoThreeInLine (A'.erase a) := noThree_mono (Finset.erase_subset a A') hA'
  have hAcard : (A'.erase a).card + (k + 1) = 2 * n := by
    have := Finset.card_erase_of_mem ha
    omega
  have hsub : insert a (freeCells A') ⊆ freeCells (A'.erase a) := by
    intro u hu
    rw [Finset.mem_insert] at hu
    rw [mem_freeCells]
    rcases hu with rfl | hu
    · refine ⟨Finset.notMem_erase u A', ?_⟩
      rw [Finset.insert_erase ha]; exact hA'
    · rw [mem_freeCells] at hu
      refine ⟨fun huA => hu.1 (Finset.mem_of_mem_erase huA), ?_⟩
      exact noThree_mono (Finset.insert_subset_insert u (Finset.erase_subset a A')) hu.2
  have hnotin : a ∉ freeCells A' := fun h' => (mem_freeCells.mp h').1 ha
  have h1 := Finset.card_le_card hsub
  rw [Finset.card_insert_of_notMem hnotin] at h1
  have h2 := h (A'.erase a) hA hAcard
  omega

/-- **X finishes the target at `n`.** If `k ≤ 2n` and `X(n,k)` holds, every no-three set has `< 2n` points:
erase `k` points of a hypothetical `2n`-point set; the `k` holes are free cells of what remains. -/
theorem ext_deficit_implies_lt {k : ℕ} (hk2 : k ≤ 2 * n) (hX : ExtDeficit n k)
    (S : Finset (Fin n × Fin n)) (hS : NoThreeInLine S) : S.card < 2 * n := by
  classical
  by_contra hge
  push Not at hge
  have hS2 : S.card = 2 * n := le_antisymm (card_le_two_mul S hS) hge
  obtain ⟨K, hKS, hKc⟩ := Finset.exists_subset_card_eq (show k ≤ S.card by omega)
  have hA : NoThreeInLine (S \ K) := noThree_mono Finset.sdiff_subset hS
  have hAc : (S \ K).card + k = 2 * n := by
    rw [Finset.card_sdiff_of_subset hKS]; omega
  have hsub : K ⊆ freeCells (S \ K) := by
    intro u hu
    rw [mem_freeCells]
    refine ⟨fun h' => (Finset.mem_sdiff.mp h').2 hu, ?_⟩
    apply noThree_mono _ hS
    intro x hx
    rcases Finset.mem_insert.mp hx with rfl | hx
    · exact hKS hu
    · exact (Finset.mem_sdiff.mp hx).1
  have := Finset.card_le_card hsub
  have := hX _ hA hAc
  omega

/-- If for all large `n` some `k ≤ 2n` satisfies `X(n,k)`, the target holds. -/
theorem target_of_ext_deficit (h : ∃ N, ∀ n ≥ N, ∃ k, k ≤ 2 * n ∧ ExtDeficit n k) : Target := by
  obtain ⟨N, hN⟩ := h
  refine ⟨N, fun n hn S hS => ?_⟩
  obtain ⟨k, hk2, hX⟩ := hN n hn
  exact ext_deficit_implies_lt hk2 hX S hS

/-- Conversely `X(n,1)` is exactly "no `2n`-point set": with `k = 1`, a `(2n-1)`-set has no free cell. -/
theorem ext_deficit_one_of_lt (h : ∀ S : Finset (Fin n × Fin n), NoThreeInLine S → S.card < 2 * n) :
    ExtDeficit n 1 := by
  classical
  intro A hA hc
  rw [Nat.lt_one_iff, Finset.card_eq_zero, Finset.eq_empty_iff_forall_notMem]
  intro u hu
  rw [mem_freeCells] at hu
  have := h _ hu.2
  rw [Finset.card_insert_of_notMem hu.1] at this
  omega

end Ouroboros.NoThree
