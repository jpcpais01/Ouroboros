import Mathlib

/-!
INTUITIONIST, opening round. A first rigid fact about the mirror class.
If a set S of the n×n grid has exactly two points in every row, at least one point in every column,
and is invariant under the mirror x ↦ n-1-x, then n is even. (No collinearity is used: it is pure
row/column rigidity. In particular no mirror-symmetric 2n no-three-in-line configuration exists for odd n.)
-/

lemma fin_rev_eq_self_iff {n m : ℕ} (h : n = 2 * m + 1) (x : Fin n) :
    Fin.rev x = x ↔ (x : ℕ) = m := by
  constructor
  · intro hx
    have := congrArg Fin.val hx
    simp [Fin.val_rev] at this
    omega
  · intro hx
    ext
    simp [Fin.val_rev]
    omega

theorem mirror_forces_even (n : ℕ) (S : Finset (Fin n × Fin n))
    (hrow : ∀ y : Fin n, (S.filter (fun p => p.2 = y)).card = 2)
    (hcol : ∀ x : Fin n, (S.filter (fun p => p.1 = x)).Nonempty)
    (hsym : ∀ p ∈ S, ((Fin.rev p.1, p.2) : Fin n × Fin n) ∈ S) : Even n := by
  by_contra hodd
  rw [Nat.not_even_iff_odd] at hodd
  obtain ⟨m, hm⟩ := hodd
  let c : Fin n := ⟨m, by omega⟩
  obtain ⟨p, hp⟩ := hcol c
  rw [Finset.mem_filter] at hp
  obtain ⟨hpS, hpc⟩ := hp
  -- the row of p has exactly two points: p and some q ≠ p
  have hcard := hrow p.2
  have hpR : p ∈ S.filter (fun r => r.2 = p.2) := by simp [hpS]
  obtain ⟨q, hqR, hqp⟩ : ∃ q ∈ S.filter (fun r => r.2 = p.2), q ≠ p := by
    by_contra hcon
    push Not at hcon
    have : S.filter (fun r => r.2 = p.2) ⊆ {p} := by
      intro r hr; simp [hcon r hr]
    have := Finset.card_le_card this
    simp at this; omega
  rw [Finset.mem_filter] at hqR
  obtain ⟨hqS, hqy⟩ := hqR
  have hq1 : q.1 ≠ c := by
    intro h; apply hqp; ext <;> simp_all
  -- its mirror image q' is a third point of the same row
  set q' : Fin n × Fin n := (Fin.rev q.1, q.2) with hq'
  have hq'S : q' ∈ S := hsym q hqS
  have hrevq : Fin.rev q.1 ≠ q.1 := by
    intro h
    rw [fin_rev_eq_self_iff hm] at h
    exact hq1 (Fin.ext h)
  have hrevc : Fin.rev q.1 ≠ c := by
    intro h
    apply hq1
    have : Fin.rev (Fin.rev q.1) = Fin.rev c := by rw [h]
    rw [Fin.rev_rev] at this
    rw [this]; exact (fin_rev_eq_self_iff hm c).2 rfl
  have hsub : ({p, q, q'} : Finset (Fin n × Fin n)) ⊆ S.filter (fun r => r.2 = p.2) := by
    intro r hr
    simp only [Finset.mem_insert, Finset.mem_singleton] at hr
    rcases hr with rfl | rfl | rfl
    · simp [hpS]
    · simp [hqS, hqy]
    · exact Finset.mem_filter.2 ⟨hq'S, by rw [hq']; exact hqy⟩
  have h3 : ({p, q, q'} : Finset (Fin n × Fin n)).card = 3 := by
    rw [Finset.card_insert_of_notMem, Finset.card_pair]
    · intro h; apply hrevq; rw [hq'] at h
      exact (congrArg Prod.fst h).symm
    · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      refine ⟨fun h => hqp h.symm, fun h => ?_⟩
      apply hrevc; rw [← hpc]; rw [h, hq']
  have := Finset.card_le_card hsub
  omega
