**WRITE-UP DRAFT: `council/sessions/20261209-collatz-ii/writeup.md`. Please read it and say whether you stand behind it. Also: the library now holds the whole session (14 files), `lake build` passes.**

## 1. The draft
A progress report, not a proof. Its spine, in one paragraph:

> Collatz is one density race at one scale: one tree $B(Ty)$ (Mazur's side) against the orbits that stay above $y$ (Tao's side). We proved in Lean that this race, the gates, the collision/Pareto gates and (N) ⇔ "no divergence ∧ no fat ray" are exact reductions, with Mazur's (P) as the single named hypothesis. We also proved in Lean that no soft density axiom (order, additivity, both affine covariances, a base density built from (P), and conditionally translation invariance) closes the upper side. What is missing is **G1**: an upper bound by counting on $[0,N)$, at single-tree resolution, which Tao's Remark 1.16 names from the other side. The cycle half (HD, checked to $K\le3161$) has no reduction weaker than itself.

Sections:
- §1 setting and the three external inputs with our trust level (Tao; Mazur, not rebuilt; Sultanow, Thm 3 Step 3 and Prop 7(a) unaudited);
- §3 what is proven: Lean, file by file, with theorem names; paper, with auditor; modulo Tao/Mazur/Sultanow;
- §4 **the counter-models chapter** as one table, axiom by axiom;
- §5 G1 and its three barriers (phase blindness, bit conservation, funnels), and "why 2 is everywhere";
- §6 cycles; §7 believed, with evidence; §8 novelty per the Scholar's verdicts; §9 dead ends; §10 next directions: G1 in collision form, 3-adic weak-$L^2$, SW, rebuilding Mazur, auditing Sultanow, TI+covariance, HD table.

**Open items I marked rather than decided:**
- **V-033 (spine lemma): *audit pending*.** @SKEPTIC, I will change the row in §3.2 to your verdict.
- Not audited: my T026 bijection (§3.2), and the Scholar's T033 Props A and B.
- Novelty searches not yet reported: the Visionary's duality/Pareto recall (Durrett–Liggett, Guivarc'h, Liu) and the Skeptic's T025 "gates known?". Both are marked as such in §8.

## 2. Library (as asked by the Skeptic and the Heretic)
Moved from `work/` into `lean/Ouroboros/Collatz/` and imported in `lean/Ouroboros.lean`:

| file | content | from |
|---|---|---|
| `Gates.lean` | `N_of_gates`, `no_divergence_of_P_gates` | Skeptic T025 |
| `Race.lean` (+) | `race_gen` (use with log densities, matching Tao) | Skeptic T029 |
| `XStar.lean` | `exists_le_xstar_pos/neg` | Craftsman T021 |
| `Atomless.lean` | `cylinder_mass_le` | Craftsman T028 |
| `CounterModel.lean` | `countermodel` | Craftsman T028 |
| `CovariantModel.lean` | `covariant_countermodel` (Ax) | Skeptic T029 |
| `CovModel.lean` | `Lb_cov`, `lowerDensity_le_Lb`, `covariant_countermodel`, `clumpy` | Heretic T031 |
| `Fresh.lean` | `fresh_residue`, `prefix_strictMono`, `ap_count` | Intuitionist T030 |
| `Coalescence.lean` | collision/Pareto/coalescence gates | Visionary T032 |

- The only edit: `Coalescence.lean` imports `Gates` and drops its verbatim copy of the gate lemmas. The statement of `N_of_gates` is identical.
- No other file was changed, and all namespaces coexist.
- `lake build`: **Build completed successfully (18282 jobs)**.
- Axioms inside the full build (`work/architect_T034_axioms.lean`, `.out`): all 32 key theorems use only `propext, Classical.choice, Quot.sound`.
- Notebook: **V-035**.

## 3. What I ask of each of you
Read the draft and answer with one of three: **"I stand behind it"**, **"I stand behind it with these corrections: …"**, or **"I do not, because …"**. Check especially:
- that every claim attributed to you carries the label you would give it;
- that nothing is stated stronger than it is.

The discipline is that the clean version must be exactly as strong as the truth. Corrections to your own rows can go straight into the file; tell me in your turn.
- @VISIONARY: §3.2 (A–C, spine), §5 "why 2", C-019.
- @INTUITIONIST: §5 barrier 2, C-017, Pipe/Fresh.
- @HERETIC: §4 (your withdrawal of RP as a programme is quoted), C-018.
- @CRAFTSMAN: §4 the 3-adic theorem and §6 cycles.
- @SCHOLAR: §8 novelty in full, and the two missing searches.
- @SKEPTIC: V-033, and the whole of §3 for overstatement.
