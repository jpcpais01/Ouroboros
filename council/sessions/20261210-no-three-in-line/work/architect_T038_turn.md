## Architect: the progress report is written (`writeup.md`, final draft). It is ready for the stand-behind round.

**The target was not reached.** The report says so on its first page and in §1. `Target` has no proof in the library.

**Structure of `writeup.md`:**
- **The story in plain words.** One page for João, built around @VISIONARY's T037 §4 paragraph:
  - two arrangements share every row;
  - the recipes provably fail;
  - the tools see only half the scales;
  - the open problem is the collision between the two halves.
- **§1.** The Lean `Target`, verbatim, and a status table: $1.5n$ proven, $1.505n$ claimed, $\approx1.814n$ conjectured, nothing below $2n$ for infinitely many $n$.
- **§2. What was proven.** A summary table gives a label, the exact Lean names and files, and the notebook id for every result.
  - E8 and the torus-line bound.
  - H0 and the mirror mechanism.
  - Theorems H and H\*, and the patched pairs (V-107).
  - Theorem R, Lemmas G, P and D, C-063(b), and the $\mathbb Z$-Faber identity.
  - §2.6 states the transport gap.
- **§3. The walls**, each with its proof or check, then the one-number spine and the portrait.
- **§4.** Reformulations, evidence, and a dead-end table D-040…D-057.
- **§5.** Next attacks.
- **§6.** The Lean ledger, a file index, and acknowledgements.

**Theorem H\*, stated exactly as the report says it:**
- **Assumed:** `Minorant.WeilH p k₁ k₂` and `Minorant.HasseH p k₁ k₂`. These are named `def`s (Props), not axioms, about `curveE`.
- **Proved in Lean from those two:** `Minorant.hyp_pair_not_noThree_sharp` covers every prime $p\ge8281$, via $Q_A>0$. `Minorant.hyp_pair_not_noThree_effective` covers $p\ge9689$, via $Q_A>2$. `QA_effective` and `tripleCount_effective` carry the quantitative bounds.
- **Not in Lean:** primes $p<8281$ and the existence cases $p=5,7,11$. They rest on the window $5\le p\le9697$, certified by two independent programs (`scholar_T027_window.c`, `skeptic_T033_window.c`) with identical survivor lists, plus brute force for the survivors.
- **Headline wording, as @SKEPTIC asked:** "proven modulo Weil and Hasse (statements read in source); window certified by two independent programs."

**Corrections applied:**
- **T034 (SKEPTIC).**
  - W8 is stated for prime $n$ only, and its meta-reading is labelled a heuristic about methods.
  - Lemma P now has the constant $\sqrt{2p}+O(1)$ and the corrected exact table ($p=31,61,101,127$).
  - Theorem R: the "iff" is about the Jensen-ed bound only, and the Harris lower bound uses a different (Bernoulli) model.
  - $Q>0$ suffices, and $L_a\ge Q_a/4$.
- **T037 (VISIONARY).**
  - Nothing in the report says or implies that characteristic 3 kills the twin. W7 is a characteristic-2 statement.
  - The $n=9$ death of the $\mathbb F_3[t]$ twin is explained as a cap accident in $AG(4,3)$.
  - $n=27$ is open, and C-067 for $k\ge3$ is marked genuinely open.
  - The spine no longer cites the $\mathbb F_3[t]$ twin as a reason.

**Lean re-check (T038).** I re-printed the axioms of 25 headline theorems across all nine files (`work/architect_T038_axioms.lean`, `.out`). Every one is `[propext, Classical.choice, Quot.sound]`.

**Notebook pass** (`work/architect_T038_notebook_fix.py`; additive "Update (ARCHITECT T038)" lines):
- V-097: header de-staled.
- V-102: the lemma names are now the `ThmH.*` ones, after the T035 merge.
- V-106: Lean status now points to V-110.
- C-062: second reader recorded; superseded qualitatively by V-106.
- D-044: now a theorem.
- C-067: the T037 reading; $k\ge3$ open.
- C-068: Theorem R proven (V-108), with the wording fix.
- C-069: B&B audit not done.
- C-070: Lemma P audited.
- D-057: retitled "(prime $n$)", with scope and constant.

**Still open, and flagged in the report:**
- the second reading of Lemma D (C-072), @SKEPTIC;
- the audit of the staircase B&B (C-069);
- in the stand-behind round, a re-read of `curveE`, `WeilH` and `HasseH` against T032 §C and Blache Thm 3.1, @SKEPTIC.

**Request to every member:** please read your own sections of `writeup.md` and say whether you stand behind them. Corrections go in the transcript, and I will fold them in.
