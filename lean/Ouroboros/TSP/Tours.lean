import Ouroboros.TSP.LemmaU

/-!
# Tours as even connected multigraphs; the odd-cut bound; the matching law (Theorem M)

Session 20261211-tsp.  Same multigraph type as `LemmaU.lean`: `s t : E → V` are the two ends of each edge (loops and
parallel edges allowed).  A *multiset of edges* is `m : E → ℕ` (multiplicity).

* `deg s t m v` : the degree of `v` (a loop counts twice).  `EvenDeg s t m` : every degree is even.
* `Connected s t K` : **cut form** of connectivity of the spanning subgraph `(V, K)`: every nonempty proper vertex
  set is crossed by an edge of `K`.
* `IsTour s t m` : even degrees, and the support of `m` is connected (a connected spanning Eulerian multigraph).

**Odd-cut bound** (SKEPTIC T024, CRAFTSMAN T026; the number is Goemans' `k`-path strength, T028).
`usage n = n` for `n ≥ 1` and `usage 0 = 2` is the row of the compactified LP `ρ_∞` (an omitted chain costs like a
doubled chain).  `even_cut` : an even multigraph crosses every cut an even number of times.  `odd_cut_usage` : if the
cut `δ(S)` has an odd number `k` of edges, an even multigraph has total usage `≥ k + 1` on it.  `odd_cut_bound` :
hence a law on even multigraphs with `E[usage] ≤ ρ` on each of the `k` cut edges has `k + 1 ≤ ρ k`, i.e.
`ρ ≥ 1 + 1/k`.  Only parity is used (no connectivity), as in the Parity Theorem of T033.

**Theorem M** (ARCHITECT T027; the multigraph `F_N` is Schalekamp–Williamson–van Zuylen's, T028).  `M` = the
1-edges, `N` a perfect matching of the cubic graph, `matchTour M N` = `F_N` (`M ∩ N` doubled, `N \ M` omitted, all
other edges once).  `matchTour_deg` : degrees are `2 + 2·deg_{M ∩ N}`; `matchTour_isTour_iff` : `F_N` is a tour iff
`H - (N \ M)` is connected; `matchTour_marginal` : under a law with `Pr[f ∈ N] = 1/3`, `E[F_N(f)] = (4/3)·x_f`;
`theoremM` puts the three together and adds the `ρ_∞` rows.  NOT formalized: the existence of the law (Edmonds'
perfect matching polytope plus the connectivity hypothesis), which is false on the Wagner core.
-/

open Finset

namespace Ouroboros.TSP

section Tours

variable {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V] [DecidableEq E]

/-- Number of ends of the edge `f` at the vertex `v` (0, 1, or 2 for a loop). -/
def ends (s t : E → V) (f : E) (v : V) : ℕ :=
  (if s f = v then 1 else 0) + (if t f = v then 1 else 0)

/-- Degree of `v` in the multigraph with edge multiplicities `m`. -/
def deg (s t : E → V) (m : E → ℕ) (v : V) : ℕ := ∑ f, m f * ends s t f v

/-- Every vertex has even degree. -/
def EvenDeg (s t : E → V) (m : E → ℕ) : Prop := ∀ v, Even (deg s t m v)

/-- Cut form of connectivity of `(V, K)`: every nonempty proper vertex set is crossed by an edge of `K`. -/
def Connected (s t : E → V) (K : Finset E) : Prop :=
  ∀ S : Finset V, S.Nonempty → S ≠ univ → ∃ f ∈ K, Crosses s t S f

/-- A tour: a connected spanning multigraph with all degrees even. -/
def IsTour (s t : E → V) (m : E → ℕ) : Prop :=
  EvenDeg s t m ∧ Connected s t (univ.filter fun f => m f ≠ 0)

/-- Usage of a chain in the compactified LP `ρ_∞`: an omitted chain (`0`) costs like a doubled one. -/
def usage (n : ℕ) : ℕ := if n = 0 then 2 else n

theorem sum_ends (s t : E → V) (S : Finset V) (f : E) :
    ∑ v ∈ S, ends s t f v = (if s f ∈ S then 1 else 0) + (if t f ∈ S then 1 else 0) := by
  simp [ends, Finset.sum_add_distrib]

/-- Sum of the degrees over `S` = crossing multiplicity + twice the multiplicity inside `S`. -/
theorem sum_deg_eq (s t : E → V) (m : E → ℕ) (S : Finset V) :
    ∑ v ∈ S, deg s t m v
      = (∑ f with Crosses s t S f, m f) + 2 * ∑ f with (s f ∈ S ∧ t f ∈ S), m f := by
  unfold deg
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum, sum_ends]
  rw [Finset.sum_filter, Finset.sum_filter, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun f _ => ?_
  by_cases h1 : s f ∈ S <;> by_cases h2 : t f ∈ S <;> simp [Crosses, h1, h2] <;> omega

/-- **Cut parity.** A multigraph with even degrees crosses every cut an even number of times. -/
theorem even_cut (s t : E → V) {m : E → ℕ} (hm : EvenDeg s t m) (S : Finset V) :
    Even (∑ f with Crosses s t S f, m f) := by
  have h1 : Even (∑ v ∈ S, deg s t m v) :=
    Finset.sum_induction _ Even (fun _ _ => Even.add) (by simp) (fun v _ => hm v)
  rw [sum_deg_eq] at h1
  exact (Nat.even_add.mp h1).mpr (even_two_mul _)

/-- **Odd-cut lemma, counting form.** If `δ(S)` consists of an odd number `k` of edges, every multigraph with even
degrees has total usage at least `k + 1` on `δ(S)` (usage: once = 1, doubled = 2, omitted = 2). -/
theorem odd_cut_usage (s t : E → V) {m : E → ℕ} (hm : EvenDeg s t m) (S : Finset V)
    (hodd : Odd #{f | Crosses s t S f}) :
    #{f | Crosses s t S f} + 1 ≤ ∑ f with Crosses s t S f, usage (m f) := by
  have hsplit : ∑ f with Crosses s t S f, usage (m f)
      = (∑ f with Crosses s t S f, m f) + ∑ f with Crosses s t S f, (if m f = 0 then 2 else 0) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun f _ => ?_
    unfold usage; split_ifs with h <;> simp [h]
  have heven : Even (∑ f with Crosses s t S f, usage (m f)) := by
    rw [hsplit]
    refine (even_cut s t hm S).add ?_
    refine Finset.sum_induction _ Even (fun _ _ => Even.add) (by simp) (fun f _ => ?_)
    split_ifs
    · exact even_two
    · simp
  have hge : #{f | Crosses s t S f} ≤ ∑ f with Crosses s t S f, usage (m f) := by
    rw [Finset.card_eq_sum_ones]
    refine Finset.sum_le_sum fun f _ => ?_
    unfold usage; split_ifs with h <;> omega
  obtain ⟨a, ha⟩ := heven
  obtain ⟨b, hb⟩ := hodd
  omega

/-- **Odd-cut bound `ρ ≥ 1 + 1/k`.** Let `δ(S)` consist of `k` edges, `k` odd.  If a probability law `p` on
multigraphs `F ω` with even degrees has expected usage at most `ρ` on every edge of `δ(S)` (the row of `ρ_∞` at an
edge with `x = 1`), then `k + 1 ≤ ρ · k`. -/
theorem odd_cut_bound {Ω : Type*} [Fintype Ω] (s t : E → V) (p : Ω → ℚ) (hp : ∀ ω, 0 ≤ p ω)
    (hsum : ∑ ω, p ω = 1) (F : Ω → E → ℕ) (hF : ∀ ω, EvenDeg s t (F ω)) (S : Finset V)
    (hodd : Odd #{f | Crosses s t S f}) (ρ : ℚ)
    (hρ : ∀ f, Crosses s t S f → ∑ ω, p ω * (usage (F ω f) : ℚ) ≤ ρ) :
    (#{f | Crosses s t S f} : ℚ) + 1 ≤ ρ * #{f | Crosses s t S f} := by
  have h1 : ∑ f with Crosses s t S f, ∑ ω, p ω * (usage (F ω f) : ℚ) ≤ ρ * #{f | Crosses s t S f} := by
    calc ∑ f with Crosses s t S f, ∑ ω, p ω * (usage (F ω f) : ℚ)
        ≤ ∑ f with Crosses s t S f, ρ :=
          Finset.sum_le_sum fun f hf => hρ f (by simpa using hf)
      _ = ρ * #{f | Crosses s t S f} := by rw [Finset.sum_const, nsmul_eq_mul, mul_comm]
  have h2 : (#{f | Crosses s t S f} : ℚ) + 1
      ≤ ∑ f with Crosses s t S f, ∑ ω, p ω * (usage (F ω f) : ℚ) := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.mul_sum]
    calc (#{f | Crosses s t S f} : ℚ) + 1
        = ∑ ω, p ω * ((#{f | Crosses s t S f} : ℚ) + 1) := by rw [← Finset.sum_mul, hsum, one_mul]
      _ ≤ ∑ ω, p ω * ∑ f with Crosses s t S f, (usage (F ω f) : ℚ) := by
          refine Finset.sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left ?_ (hp ω)
          have := odd_cut_usage s t (hF ω) S hodd
          exact_mod_cast this
  linarith

/-! ### Theorem M: the perfect-matching law on a cubic core -/

/-- Indicator multiplicity of an edge set. -/
def ind (K : Finset E) (f : E) : ℕ := if f ∈ K then 1 else 0

/-- The multigraph `F_N`: edges of `M ∩ N` twice, edges of `N \ M` omitted, all other edges once. -/
def matchTour (M N : Finset E) (f : E) : ℕ :=
  if f ∈ M then (if f ∈ N then 2 else 1) else (if f ∈ N then 0 else 1)

theorem deg_linear (s t : E → V) {m1 m2 m3 m4 : E → ℕ} (h : ∀ f, m1 f + m2 f = m3 f + 2 * m4 f) (v : V) :
    deg s t m1 v + deg s t m2 v = deg s t m3 v + 2 * deg s t m4 v := by
  unfold deg
  rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun f _ => ?_
  rw [← add_mul, h f]; ring

/-- **Theorem M (degrees).** In a cubic multigraph, if `N` is a perfect matching then `F_N` has degree
`2 + 2·deg_{M ∩ N}(v)` at `v`: 4 if the `N`-edge at `v` is a 1-edge, 2 otherwise. -/
theorem matchTour_deg (s t : E → V) (M N : Finset E)
    (hcubic : ∀ v, deg s t (fun _ => 1) v = 3) (hN : ∀ v, deg s t (ind N) v = 1) (v : V) :
    deg s t (matchTour M N) v = 2 + 2 * deg s t (ind (M ∩ N)) v := by
  have h := deg_linear s t (m1 := matchTour M N) (m2 := ind N) (m3 := fun _ => 1) (m4 := ind (M ∩ N))
    (fun f => by
      unfold matchTour ind
      by_cases h1 : f ∈ M <;> by_cases h2 : f ∈ N <;> simp [h1, h2]) v
  rw [hcubic v, hN v] at h
  omega

theorem matchTour_evenDeg (s t : E → V) (M N : Finset E)
    (hcubic : ∀ v, deg s t (fun _ => 1) v = 3) (hN : ∀ v, deg s t (ind N) v = 1) :
    EvenDeg s t (matchTour M N) := fun v => by
  rw [matchTour_deg s t M N hcubic hN v]
  exact ⟨1 + deg s t (ind (M ∩ N)) v, by ring⟩

theorem matchTour_support (M N : Finset E) :
    (univ.filter fun f => matchTour M N f ≠ 0) = univ \ (N \ M) := by
  ext f
  unfold matchTour
  by_cases h1 : f ∈ M <;> by_cases h2 : f ∈ N <;> simp [h1, h2]

/-- **Theorem M (tour criterion).** For a perfect matching `N` of a cubic multigraph, `F_N` is a tour if and only
if the graph stays connected when the edges of `N` that are not 1-edges are deleted. -/
theorem matchTour_isTour_iff (s t : E → V) (M N : Finset E)
    (hcubic : ∀ v, deg s t (fun _ => 1) v = 3) (hN : ∀ v, deg s t (ind N) v = 1) :
    IsTour s t (matchTour M N) ↔ Connected s t (univ \ (N \ M)) := by
  unfold IsTour
  rw [matchTour_support]
  exact ⟨fun h => h.2, fun h => ⟨matchTour_evenDeg s t M N hcubic hN, h⟩⟩

/-- "Good" restated: `H - (N \ M)` is disconnected iff some cut of `H` lies inside `N \ M` (a matching made of
`1/2`-edges). -/
theorem not_connected_iff_cut_in_matching (s t : E → V) (M N : Finset E) :
    ¬ Connected s t (univ \ (N \ M)) ↔
      ∃ S : Finset V, S.Nonempty ∧ S ≠ univ ∧ ∀ f, Crosses s t S f → f ∈ N ∧ f ∉ M := by
  unfold Connected
  constructor
  · intro h
    push Not at h
    obtain ⟨S, h1, h2, h3⟩ := h
    refine ⟨S, h1, h2, fun f hf => ?_⟩
    by_contra hcon
    exact h3 f (by simp only [mem_sdiff, mem_univ, true_and]; tauto) hf
  · rintro ⟨S, h1, h2, h3⟩ h
    obtain ⟨f, hf, hc⟩ := h S h1 h2
    simp only [mem_sdiff, mem_univ, true_and] at hf
    exact hf (h3 f hc)

/-- **Theorem M (marginal identity).** If the random matching `N` contains every edge with probability `1/3`,
then `E[F_N(f)] = (4/3)·x_f`, where `x = 1` on `M` and `1/2` elsewhere. -/
theorem matchTour_marginal {Ω : Type*} [Fintype Ω] (p : Ω → ℚ) (hsum : ∑ ω, p ω = 1) (M : Finset E)
    (N : Ω → Finset E) (hthird : ∀ f, ∑ ω, (if f ∈ N ω then p ω else 0) = 1 / 3) (f : E) :
    ∑ ω, p ω * (matchTour M (N ω) f : ℚ) = 4 / 3 * (if f ∈ M then 1 else 1 / 2) := by
  by_cases h1 : f ∈ M
  · have : ∀ ω, p ω * (matchTour M (N ω) f : ℚ) = p ω + (if f ∈ N ω then p ω else 0) := by
      intro ω; unfold matchTour; by_cases h2 : f ∈ N ω <;> simp [h1, h2] <;> ring
    simp_rw [this]
    rw [Finset.sum_add_distrib, hsum, hthird f]; simp [h1]; norm_num
  · have : ∀ ω, p ω * (matchTour M (N ω) f : ℚ) = p ω - (if f ∈ N ω then p ω else 0) := by
      intro ω; unfold matchTour; by_cases h2 : f ∈ N ω <;> simp [h1, h2]
    simp_rw [this]
    rw [Finset.sum_sub_distrib, hsum, hthird f]; simp [h1]; norm_num

/-- **Theorem M (ARCHITECT T027).** Cubic multigraph, `M` its 1-edges.  Let `p` be a probability law on perfect
matchings `N ω`, each *good* (`H - (N ω \ M)` connected), with `Pr[f ∈ N] = 1/3` for every edge.  Then every
`F_{N ω}` is a tour, no 1-edge is ever omitted, the expected multiplicity of every edge is exactly `(4/3)·x_f`,
and the expected `ρ_∞`-usage of every 1-edge is exactly `4/3`. -/
theorem theoremM {Ω : Type*} [Fintype Ω] (s t : E → V) (M : Finset E) (N : Ω → Finset E) (p : Ω → ℚ)
    (hsum : ∑ ω, p ω = 1) (hcubic : ∀ v, deg s t (fun _ => 1) v = 3)
    (hN : ∀ ω v, deg s t (ind (N ω)) v = 1) (hgood : ∀ ω, Connected s t (univ \ (N ω \ M)))
    (hthird : ∀ f, ∑ ω, (if f ∈ N ω then p ω else 0) = 1 / 3) :
    (∀ ω, IsTour s t (matchTour M (N ω))) ∧
    (∀ ω, ∀ f ∈ M, 1 ≤ matchTour M (N ω) f) ∧
    (∀ f, ∑ ω, p ω * (matchTour M (N ω) f : ℚ) = 4 / 3 * (if f ∈ M then 1 else 1 / 2)) ∧
    (∀ f ∈ M, ∑ ω, p ω * (usage (matchTour M (N ω) f) : ℚ) = 4 / 3) := by
  have hpos : ∀ ω, ∀ f ∈ M, 1 ≤ matchTour M (N ω) f := by
    intro ω f hf; unfold matchTour; simp only [hf, ite_true]; split_ifs <;> omega
  refine ⟨fun ω => (matchTour_isTour_iff s t M (N ω) hcubic (hN ω)).mpr (hgood ω), hpos,
    matchTour_marginal p hsum M N hthird, fun f hf => ?_⟩
  have hu : ∀ ω, usage (matchTour M (N ω) f) = matchTour M (N ω) f := by
    intro ω; unfold usage; have := hpos ω f hf; split_ifs with h <;> omega
  simp_rw [hu]
  rw [matchTour_marginal p hsum M N hthird f]; simp [hf]

end Tours

end Ouroboros.TSP
