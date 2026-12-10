import Ouroboros.NoThreeInLine.Basic
import Ouroboros.NoThreeInLine.Barriers
import Ouroboros.NoThreeInLine.Affine

/-!
# No-three-in-line (session 20261210-no-three-in-line): the barrier package

* `Ouroboros.NoThreeInLine.Basic`    : `Collinear3` and its agreement with Mathlib's `Collinear`
  (`collinear3_iff_collinear`, any char-0 field; `cross_eq_zero_iff_collinear`, any field),
  `NoThreeInLine`, the open `Target`, `|S| ≤ 2n`, and two points in every row and column when `|S| = 2n`.
* `Ouroboros.NoThreeInLine.Barriers` : E2, the uniform weight `2/n` is LP-feasible with value `2n`
  (`uniform_weight_feasible`) and no LP-dual certificate beats `2n` (`lp_certificate_ge_two_mul`);
  E4, few directions never suffice (`few_directions_do_not_suffice`, SKEPTIC T003).
* `Ouroboros.NoThreeInLine.Affine`   : E8, for `n ≥ 5` every affine permutation graph mod `n` contains
  three collinear points (`affine_graph_has_collinear_triple`), so no no-three-in-line set contains one
  (`not_contains_affine_graph`). Small `n` by `decide +kernel` (no `native_decide`).
-/
