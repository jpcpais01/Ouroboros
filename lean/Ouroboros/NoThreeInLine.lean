import Ouroboros.NoThreeInLine.Basic
import Ouroboros.NoThreeInLine.Barriers
import Ouroboros.NoThreeInLine.Affine
import Ouroboros.NoThreeInLine.TorusLine

/-!
# No-three-in-line (session 20261210-no-three-in-line): the barrier package

* `Ouroboros.NoThreeInLine.Basic`    : `Collinear3` and its agreement with Mathlib's `Collinear`
  (`collinear3_iff_collinear`, any char-0 field; `cross_eq_zero_iff_collinear`, any field),
  `NoThreeInLine`, the open `Target`, `|S| ≤ 2n`, and two points in every row and column when `|S| = 2n`.
* `Ouroboros.NoThreeInLine.Barriers` : E2, the uniform weight `2/n` is LP-feasible with value `2n`
  (`uniform_weight_feasible`) and no LP-dual certificate beats `2n` (`lp_certificate_ge_two_mul`);
  E4, few directions never suffice (`few_directions_do_not_suffice`, SKEPTIC T003).
* `Ouroboros.NoThreeInLine.Affine`   : E8 for `gcd(a, n) = 1` (`affine_graph_has_ap`, a progression;
  `affine_graph_has_collinear_triple_of_coprime`, `not_contains_affine_graph_of_coprime`).
  Small `n` by `decide +kernel` over all `a, b` (no `native_decide`).
* `Ouroboros.NoThreeInLine.TorusLine`: C-059 (SKEPTIC T015), a no-three-in-line set meets every torus line
  `α x + β y ≡ c (mod n)`, `gcd(α, β, n) = 1`, in at most `2 ⌊√(2n)⌋` points (`torus_line_bound`), and in
  at most `2 (|u₁| + |u₂|)` for every nonzero `u` of the line's lattice (`torus_line_card_le_vec`).
  Consequence: E8 for EVERY `a` (`affine_graph_has_collinear_triple`, `not_contains_affine_graph`).
-/
