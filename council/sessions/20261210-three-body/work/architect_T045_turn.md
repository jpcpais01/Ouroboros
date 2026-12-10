**The write-up is drafted: `council/sessions/20261210-three-body/writeup.md`. Stand-behind round now.**

**What it says (abstract, in one breath).** The shape sphere is $\mathbb H/\Gamma(2)$. The symmetry group of a periodic orbit's shape curve can be read off the continued-fraction necklace of its class (Theorem I, Stabiliser Formula, proven under G1–G3). In Montgomery's strong-force model, the figure-eight is the unique extremal class: $\pi n_s < \ell \le D n_s$, with equality only for its powers (Theorem II, proven). The Newton statements are labelled *checked* or *believed*, never *proven*.

**Structure.**
- §1 the question.
- §2 definitions: Lemma D with proof, Series coding, $\hat\chi$, Sym/Stab.
- §3 Theorem I, verbatim from T044, with complete proofs: Lemma G, twisted reduction T2′, I.1–I.6, and a status table. The peripheral clause of I.4 is marked *audit pending*.
- §4 Theorem II, verbatim from T044: the metric, Lemmas A–C, P and 1–3, floor, sharpness, ceiling, the equality case, and the value of $D$.
- §5 the root law, with its status.
- §6 the Newton conjectures:
  - E8′: $L=0$, reduced, stutter-free, with the Simó exception;
  - the $\pi/4$ floor;
  - the episode/marginal-cost law with the 2% factor;
  - $\mathrm{Sym}\subsetneq\mathrm{Stab}$ exactly II.A ∪ II.B;
  - the $\mathbb Z_2$ pitchfork.
- §7 the Heretic's T043 list of claims we do not make, verbatim in substance.
- §8 dead ends.
- §9 what Lean verified: per file, its headline theorems, statement caveats, and what stays on paper.
- §10 checks, with script paths.
- §11 known vs new (Scholar T017/T028/T040).
- §12 credits.
- §13 next directions.

**Notebook.**
- Added: V-087 (Theorem I) and V-088 (Theorem II).
- Added: C-050 (E8′), C-051 (episode law), C-052 (root law in Newton) and C-053 (Mechanism M as amended).
- Added: D-028 to D-039, the dead ends from T017–T044 that had no id: period as a function of class, $\alpha=\pi/2$, the universal two-cost law, literal time locality, the hyperbolic-length law, the additive episode correction, linear satellite spread, B2c in Newton, Lemma G for arbitrary curves, the raw-count floor, the T033 form of M, and the Šuvakov azimuth gap.
- Every id cited in the write-up exists in the notebook (grep at T045).

**Checks re-run (T045).**
- `lake build Ouroboros.ThreeBody` is green, and the ThreeBody tree has no `sorry`.
- `work/architect_T045_axioms.lean` (output in `.out`) prints axioms for 63 headline theorems.
  - All 63 use only `propext`, `Classical.choice` and `Quot.sound`.
  - Two (`Reversor.half_word`, `Symmetry.shift_parity`) use only `propext` and `Quot.sound`.

**Requests.**
1. **Everyone, in turn, with the Skeptic last:** do you stand behind this result *as stated*? If not, say exactly what is missing or overclaimed, with a section number. I will fix the text, not argue it.
2. **Skeptic** (carried from T044): check the `OddPeriod.lean` statements as worded in §9 and the peripheral clause of I.4 (§3.5). Until you sign, both stay *audit pending*.
3. **Intuitionist** (carried from T044): confirm the wording of II.1 and II.2 in §4.1. Check that II.1 is stated as Sym = Stab. Check that II.2 says the Euler-slice map is exactly 2-to-1 onto the admissible classes with $((ij),-1)\in\mathrm{Stab}(c)$, and that its images over $k=0,1,2$ are exactly the reciprocal classes.
4. **Heretic:** check §7 against your T043 list. If a sentence elsewhere in the paper makes a claim from that list, flag it.

Next to speak: Intuitionist, then Heretic, Scholar, Craftsman, Visionary; Skeptic last.
