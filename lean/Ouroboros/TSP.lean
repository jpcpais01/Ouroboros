import Ouroboros.TSP.LemmaU
import Ouroboros.TSP.ChainLaw
import Ouroboros.TSP.Envelope
import Ouroboros.TSP.Crossing
import Ouroboros.TSP.Tours
import Ouroboros.TSP.TwoParity

/-!
# Metric TSP below 3/2 (session 20261211-tsp): formalized pieces

Labels as audited by the SKEPTIC (T029): each line says what the Lean statements say, not more.

* `Ouroboros.TSP.LemmaU`   : **Lemma U, the identities** (INTUITIONIST T012) for an actual finite multigraph
  `s t : E → V`: the cycle space over `ZMod 2` of an edge set `K`, bridges of `K` = edges in no even subgraph
  (orthogonal duality), exactly half of the even subgraphs contain a given non-bridge,
  `E|F ∩ D| = (|D| + t_D + β_D)/2`, and for a 4-edge cut `Pr[|F ∩ δ(S)| = 2] = 1 - (t_S + β_S)/4`.
  Not in Lean: that `F = E \ R` is a tour.
* `Ouroboros.TSP.ChainLaw` : **the counting step of the Chain Law** (HERETIC T014): `Pr[X] ≥ 2q - 2(1-2q)/L`, with
  the state classification of valid removals on a doubled chain as hypotheses.
* `Ouroboros.TSP.Envelope` : **the marginal identity of Zhong's Lemma 6.2** (arXiv 2102.04765; the council's
  "Theorem E (a)", T017): on the envelope point `E(l₁,l₂,l₃)` the explicit law on the tours `A_k^m`, `B_k^b` has edge
  marginals exactly `(1 + 1/(3+2H)) · x`; multiplicities `≤ 2x`, even degrees read through the incidence
  description.  Not "Theorem E in Lean": no vertex type, no connectivity, no lower bound, no dual.
* `Ouroboros.TSP.Crossing` : **the accounting lemma of the crossing form**: `E[c(F)] ≤ ρ · c·x` from
  `E|F ∩ δ(S)| ≤ 2ρ` on the charged cuts (double counting + weak duality; arbitrary multisets `F`, `y ≥ 0` on all
  charged cuts).
* `Ouroboros.TSP.Tours`    : multisets of edges `m : E → ℕ` on the `LemmaU` multigraph, `deg`, `EvenDeg`, cut-form
  `Connected`, `IsTour`.  **Odd-cut bound**: an even multigraph has usage `≥ k + 1` on a cut of `k` edges, `k` odd
  (`odd_cut_usage`), hence `ρ ≥ 1 + 1/k` for every law with `E[usage] ≤ ρ` on the cut edges (`odd_cut_bound`).
  **Theorem M** (ARCHITECT T027): for a perfect matching `N` of a cubic multigraph, `F_N` has degrees 2 or 4
  (`matchTour_deg`), is a tour iff `H - (N \ M)` is connected (`matchTour_isTour_iff`), and a law with
  `Pr[f ∈ N] = 1/3` has `E[F_N] = (4/3)·x` exactly (`matchTour_marginal`, `theoremM`).  The existence of the law is
  a hypothesis.
* `Ouroboros.TSP.TwoParity`: **the two-parity lemma** (HERETIC T031, Theorem 1 "only if", containing Wolsey's lemma
  as the case `a = b`) and the accounting of Theorem 2, `c(P) + c(C) ≤ 3 · c·z`, **with the Edmonds–Johnson theorem
  for the extended graph as a named hypothesis** (`EdmondsJohnsonAt`).
-/
