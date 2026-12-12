import Mathlib

/-!
# The haplodiploid pedigree: definitions

`N` females and `M` males in every generation. Every female has a mother (one of the `N`
females) and a father (one of the `M` males); every male has a mother only (haplodiploidy:
drones come from unfertilised eggs).  All parent choices are independent and uniform.

* `Layer N M`   : the parent choices of ONE generation of children (a finite type).
* `Ped N M t`   : a pedigree of depth `t`, i.e. `t` layers.  `ω 0` is the layer adjacent to the
                  ancestors (oldest), `ω (t-1)` is the layer producing the present generation.
                  `Fintype.card (Ped N M t) = ((N*M)^N * N^M)^t`; the probability space is the
                  uniform measure on this finite type.
* `Gen N M`     : a set of individuals of one generation (female part, male part).
* `step ω S`    : the children of `S` under the layer `ω`
                  (a daughter is a child iff her mother or her father is in `S`; a son iff his
                  mother is in `S`).
* `desc ω S`    : the descendants of `S` after all `t` layers of `ω`.
* `HasUA ω`     : some individual of the oldest generation is an ancestor of everybody present.
                  For a pedigree of depth `t` this is exactly the event `T_MRCA ≤ t`.
-/

open Finset

namespace Ouroboros.Bees.Pedigree

/-- One generation of parent choices: `N` females and `M` males.
First component: for every female `i`, her (mother, father) ∈ Fin N × Fin M.
Second component: for every male `j`, his mother ∈ Fin N. -/
abbrev Layer (N M : ℕ) : Type := (Fin N → Fin N × Fin M) × (Fin M → Fin N)

/-- A set of individuals of one generation: (females, males). -/
abbrev Gen (N M : ℕ) : Type := Finset (Fin N) × Finset (Fin M)

variable {N M : ℕ}

/-- The children of `S` under the parent choices `ω`. -/
def step (ω : Layer N M) (S : Gen N M) : Gen N M :=
  (univ.filter (fun i => (ω.1 i).1 ∈ S.1 ∨ (ω.1 i).2 ∈ S.2),
   univ.filter (fun j => ω.2 j ∈ S.1))

/-- A pedigree of depth `t`: `t` independent layers. -/
abbrev Ped (N M t : ℕ) : Type := Fin t → Layer N M

/-- Descendants of `S` after all the layers of `ω` (layer `0` first). -/
def desc : (t : ℕ) → Ped N M t → Gen N M → Gen N M
  | 0, _, S => S
  | t + 1, ω, S => desc t (Fin.tail ω) (step (ω 0) S)

/-- Everybody. -/
def full (N M : ℕ) : Gen N M := (univ, univ)

/-- The sets `{a}` for an individual `a` (`inl i`: female `i`; `inr j`: male `j`). -/
def anc (a : Fin N ⊕ Fin M) : Gen N M :=
  match a with
  | Sum.inl i => ({i}, ∅)
  | Sum.inr j => (∅, {j})

/-- Some individual of the oldest generation of `ω` has every present individual as a descendant.
(For a pedigree of depth `t`: `T_MRCA ≤ t`.) -/
def HasUA {t : ℕ} (ω : Ped N M t) : Prop := ∃ a : Fin N ⊕ Fin M, desc t ω (anc a) = full N M

/-- Some individual of the oldest generation has a nonempty set of present descendants that is not
everybody (a "bad" individual: an ancestor of some but not all).  `T_IAP ≤ t` is the event that
no individual of depth `t` is bad. -/
def HasBad {t : ℕ} (ω : Ped N M t) : Prop :=
  ∃ a : Fin N ⊕ Fin M, desc t ω (anc a) ≠ (∅, ∅) ∧ desc t ω (anc a) ≠ full N M

instance {t : ℕ} (ω : Ped N M t) : Decidable (HasUA ω) := by unfold HasUA; infer_instance
instance {t : ℕ} (ω : Ped N M t) : Decidable (HasBad ω) := by unfold HasBad; infer_instance

@[simp] lemma desc_zero (ω : Ped N M 0) (S : Gen N M) : desc 0 ω S = S := rfl

lemma desc_succ {t : ℕ} (ω : Ped N M (t + 1)) (S : Gen N M) :
    desc (t + 1) ω S = desc t (Fin.tail ω) (step (ω 0) S) := rfl

/-- The number of pedigrees of depth `t`. -/
lemma card_ped (t : ℕ) : Fintype.card (Ped N M t) = ((N * M) ^ N * N ^ M) ^ t := by
  simp [Fintype.card_prod]

/-! ### Monotonicity -/

lemma step_mono (ω : Layer N M) {S T : Gen N M} (h1 : S.1 ⊆ T.1) (h2 : S.2 ⊆ T.2) :
    (step ω S).1 ⊆ (step ω T).1 ∧ (step ω S).2 ⊆ (step ω T).2 := by
  constructor
  · intro i hi
    simp only [step, mem_filter, mem_univ, true_and] at hi ⊢
    rcases hi with h | h
    · exact Or.inl (h1 h)
    · exact Or.inr (h2 h)
  · intro j hj
    simp only [step, mem_filter, mem_univ, true_and] at hj ⊢
    exact h1 hj

lemma desc_mono : ∀ (t : ℕ) (ω : Ped N M t) {S T : Gen N M},
    S.1 ⊆ T.1 → S.2 ⊆ T.2 → (desc t ω S).1 ⊆ (desc t ω T).1 ∧ (desc t ω S).2 ⊆ (desc t ω T).2
  | 0, _, _, _, h1, h2 => ⟨h1, h2⟩
  | t + 1, ω, S, T, h1, h2 => by
      have := step_mono (ω 0) h1 h2
      exact desc_mono t (Fin.tail ω) this.1 this.2

/-- The mother of an individual in the new oldest layer. -/
def mother (ω₀ : Layer N M) : Fin N ⊕ Fin M → Fin N
  | Sum.inl i => (ω₀.1 i).1
  | Sum.inr j => ω₀.2 j

lemma anc_subset_step (ω₀ : Layer N M) (a : Fin N ⊕ Fin M) :
    (anc a).1 ⊆ (step ω₀ (anc (Sum.inl (mother ω₀ a)))).1 ∧
    (anc a).2 ⊆ (step ω₀ (anc (Sum.inl (mother ω₀ a)))).2 := by
  cases a with
  | inl i =>
    constructor
    · intro x hx
      simp only [anc, mem_singleton] at hx
      subst hx
      simp [step, mother, anc]
    · intro x hx
      simp [anc] at hx
  | inr j =>
    constructor
    · intro x hx
      simp [anc] at hx
    · intro x hx
      simp only [anc, mem_singleton] at hx
      subst hx
      simp [step, mother, anc]

/-- (M1) A universal ancestor stays available when the pedigree is extended into the past by one
more layer: `T_MRCA ≤ t` implies `T_MRCA ≤ t + 1`. -/
lemma HasUA.cons {t : ℕ} (ω₀ : Layer N M) {ω : Ped N M t} (h : HasUA ω) :
    HasUA (Fin.cons ω₀ ω : Ped N M (t + 1)) := by
  obtain ⟨a, ha⟩ := h
  refine ⟨Sum.inl (mother ω₀ a), ?_⟩
  have key := desc_mono t ω (anc_subset_step ω₀ a).1 (anc_subset_step ω₀ a).2
  rw [ha] at key
  have e : desc (t + 1) (Fin.cons ω₀ ω : Ped N M (t + 1)) (anc (Sum.inl (mother ω₀ a)))
      = desc t ω (step ω₀ (anc (Sum.inl (mother ω₀ a)))) := by
    rw [desc_succ]; simp
  rw [e]
  apply Prod.ext
  · exact (eq_univ_of_forall fun x => key.1 (mem_univ x)).symm ▸ rfl
  · exact (eq_univ_of_forall fun x => key.2 (mem_univ x)).symm ▸ rfl

end Ouroboros.Bees.Pedigree
