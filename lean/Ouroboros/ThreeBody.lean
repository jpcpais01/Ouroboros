import Ouroboros.ThreeBody.Modular
import Ouroboros.ThreeBody.Syzygy
import Ouroboros.ThreeBody.Reversor
import Ouroboros.ThreeBody.Letters

/-!
# Three-body problem (session 20261210-three-body): Tier I, combinatorial and algebraic core

* `Ouroboros.ThreeBody.Modular`  : `SL(2,ℤ)` mod 2, traces of cubes, the choreography / satellite rule,
  the figure-eight class as a cube, continued-fraction determinants.
* `Ouroboros.ThreeBody.Syzygy`   : cyclic syzygy sequences: passes/turns, `|w_k| = n_s - m_k`,
  cyclic reducedness of `w_k`, symmetry invariance, Lemma D (cutting letters), `P` even.
* `Ouroboros.ThreeBody.Reversor` : abstract reversor lemma and the half-word form of symmetric words.
* `Ouroboros.ThreeBody.Letters`  : the letter map as the `π₁(Θ) ≅ F₂` isomorphism (combinatorial form),
  Series coding (reflection product conjugate to the `L/R` cutting product), and symmetries of the
  syzygy sequence as powers: choreography ⇒ odd cube, A/B half-period ⇒ square of a det `-1` element.
-/
