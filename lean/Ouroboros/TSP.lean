import Ouroboros.TSP.LemmaU
import Ouroboros.TSP.ChainLaw
import Ouroboros.TSP.Envelope
import Ouroboros.TSP.Crossing

/-!
# Metric TSP below 3/2 (session 20261211-tsp): formalized pieces

* `Ouroboros.TSP.LemmaU`   : Lemma U (INTUITIONIST T012) for an actual finite multigraph: the cycle space over
  `ZMod 2` of an edge set `K`, bridges of `K` = edges in no even subgraph (orthogonal duality), exactly half of the
  even subgraphs contain a given non-bridge, `E|F ∩ D| = (|D| + t_D + β_D)/2`, and for a 4-edge cut
  `Pr[|F ∩ δ(S)| = 2] = 1 - (t_S + β_S)/4`.
* `Ouroboros.TSP.ChainLaw` : the Chain Law (HERETIC T014), counting step: `Pr[X] ≥ 2q - 2(1-2q)/L`, with the
  state classification of valid removals on a doubled chain as hypotheses.
* `Ouroboros.TSP.Envelope` : Theorem E (a) (= Zhong, arXiv 2102.04765, Lemma 6.2; re-derived in T017): on the envelope point `E(l₁,l₂,l₃)` the explicit law on
  the tours `A_k^m`, `B_k^b` has edge marginals exactly `(1 + 1/(3+2H)) · x`; the tours are inside `2x` and have even
  degrees (connectivity not formalized).
* `Ouroboros.TSP.Crossing` : the crossing-form accounting with the LP in the statement:
  `E[c(F)] ≤ ρ · c·x` from `E|F ∩ δ(S)| ≤ 2ρ` on the charged cuts (weak duality; arbitrary multisets `F`).
-/
