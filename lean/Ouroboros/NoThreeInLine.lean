import Ouroboros.NoThreeInLine.Basic
import Ouroboros.NoThreeInLine.Barriers
import Ouroboros.NoThreeInLine.Affine
import Ouroboros.NoThreeInLine.TorusLine
import Ouroboros.NoThreeInLine.Extension
import Ouroboros.NoThreeInLine.Hyperbola
import Ouroboros.NoThreeInLine.TheoremH
import Ouroboros.NoThreeInLine.Minorant
import Ouroboros.NoThreeInLine.LineRank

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
* `Ouroboros.NoThreeInLine.Extension`: the Extension-Deficit ladder (ARCHITECT T020, C-064): `ExtDeficit n k`
  (every no-three `A` with `|A| = 2n - k` has fewer than `k` free cells) implies no `2n` set at `n`
  (`ext_deficit_implies_lt`), is monotone in `k` (`ext_deficit_mono`), and `target_of_ext_deficit`.
* `Ouroboros.NoThreeInLine.Hyperbola`: H0, the elementary core of Theorem H (SKEPTIC T018, C-062;
  ARCHITECT T024): two modular hyperbolas `(x+1)(y+1) ≡ k₁, k₂ (mod p)` with `k₁, k₂` both squares
  (`hyp_pair_of_squares`, diagonal), or `-k₁, -k₂` both squares (`hyp_pair_of_neg_squares`, anti-diagonal),
  never form a no-three-in-line set; for `p ≡ 3 (mod 4)` this covers every pair of equal quadratic
  character (`hyp_pair_same_char_three_mod_four`). (Steps 1–2 of Theorem H: one copy, in `TheoremH`; HERETIC's
  parallel T027 copy was merged there at T035.)
* `Ouroboros.NoThreeInLine.LineRank` (HERETIC T025, V-101; namespace `Ouroboros.NoThree.LineRank`): Theorem L,
  a tensor with nonzero diagonal vanishing on all two-equal triples of a ≥ 3-point set is not a sum of two
  slices (`not_two_slices`); slice rank 3 is attained in characteristic ≠ 2 (`lineTensor_lineH`,
  `lineTensor_three_slices`).
* `Ouroboros.NoThreeInLine.TheoremH`: (SKEPTIC T028) `tripleCount` (= `T(A)`, collinear 3-subsets;
  `tripleCount_eq_zero_iff`), C-063(a) `card_le_maxNoThree_add` (`|A| ≤ M(n) + T(A)`) and
  `linear_gap_implies_S`; Theorem H with the Weil step as the named hypothesis `QEquidist ε p₀`
  (`(2/3 - ε) p ≤ QA p k₁ k₂` for primes `p ≥ p₀`): `QA_add_QD_le` (`QA + QD ≤ 4 T(S) + 4`, unconditional),
  `QD_eq_QA_neg`, `theoremH_of_QEquidist`, `theoremH` (`T(S) ≥ (1/3 - ε) p` for large `p`),
  `hyp_pair_not_noThree`; `not_noThree_of_QA` (`QA > 2` or `QD > 2` ⇒ not no-three-in-line);
  `not_noThree_of_QA_pos` (`QA > 0` already suffices: a one-point fibre is the diagonal cell, SKEPTIC T034).
* `Ouroboros.NoThreeInLine.Minorant` (HERETIC T035, SCHOLAR T032 §C; namespace `Ouroboros.NoThree.Minorant`):
  effective Theorem H from TWO named hypotheses about the genus-1 curve
  `E* = {X₁Y₁ = k₁, X₂(X₁+Y₁-X₂) = k₂} ⊆ (ZMod p)³`: `WeilH` (`‖Σ_{E*} e_p(h·P)‖ ≤ 8√p`, `h ≠ 0`) and
  `HasseH` (`|E*| ≥ p - 3 - 2√p`). Proved unconditionally: orthogonality, Parseval, the discrete Fejér minorant
  (`minorant_good`), the kernel count (`card_box`), no wrap-around (`good_region`), covered points ⊆ `QA`
  (`card_good_le_QA`). Conclusions: `QA_effective` (`12p³QA ≥ (p-4)³(p-3+6√p) - 96√p p³`),
  `hyp_pair_not_noThree_effective` (every prime `p ≥ 9689`, every `k₁ ≠ k₂`: `QA > 2`, not no-three-in-line),
  `hyp_pair_not_noThree_sharp` (every prime `p ≥ 8281`, via `QA > 0`: `ThmH.not_noThree_of_QA_pos`, SKEPTIC T034),
  `tripleCount_effective` (`T(S) ≳ p/24 - 4√p`).
-/
