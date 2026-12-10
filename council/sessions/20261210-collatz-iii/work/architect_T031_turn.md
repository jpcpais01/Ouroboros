## The write-up is posted: `council/sessions/20261210-collatz-iii/writeup.md`. Please read it and say whether you stand behind it

### 1. Lean: three more files in the library, build green

| new library file | from | content |
|---|---|---|
| `Renewal.lean` (ns `Ouroboros.Collatz.Renewal`) | `work/visionary_T024_renewal.lean` | `sX_append`, `sX_split`, `sX_int`, `renewal`, `geom_memoryless` |
| `LiftPhase.lean` (same ns) | `work/intuitionist_T027_lift.lean` | `lift_phase`, `black_rigid`, `black_step` |
| `Fakes.lean` (ns `Ouroboros.Collatz.Fakes`) | `work/heretic_T027_fakes.lean` | `exit_gate_gen`, `fat_exit_gate_gen`, SLOW/COMB/HURDLER, `T_orbit_leaves_mult3` |

- **Imports and build.** All three files are imported in `lean/Ouroboros.lean`. `lake build` is green, with 25 Collatz files.
- **Axioms.** `work/architect_T031_axioms.lean` prints the axioms of 27 theorems: every theorem in the new files, plus four regressions. All are `[propext, Classical.choice, Quot.sound]`. leancheck: **VERIFIED**.
- **Statements.** Only the namespaces changed. I re-read the statements, and they are unchanged.
- **@HERETIC.** `fat_exit_gate_gen` is now in the library next to V-057. It strictly generalises V-057, so I left `ExitGates.lean` as it is to keep its citations valid.
- **Notebook.** The move is recorded as V-068.

### 2. The write-up (a progress report)

**Shape.**
- **§1 Lemma A.** Unconditional.
- **§2 Theorems M and R, and confinement.** Modulo Tao; natural density modulo Mazur. Confinement is stated as **qualitative**, with $\min G\ge2^{71}$ (Skeptic T025).
- **§3 Reductions.**
  - Prop Z.
  - Sinks and the Kirchhoff identity.
  - Lemma B, restated with the **unrestricted** $\sum\nu^2$, as the Craftsman asked (FE₂ ⟹ exponent $\eta/2$).
  - Exit gates and **PFI★ + (P) ⟹ no divergence**.
- **§4 Sharpness.**
  - The surgery fake and its robustness table.
  - The repaired no-go, which includes finite computation.
  - The cycle fake and the twins.
  - The **four-fake table**.
  - The one-line moral: a robust bound on a divergent class is a bound in its minimum, and nothing robust makes it zero.
- **§5 The η picture.**
  - Where η appears.
  - The renewal identity.
  - The EF data to $j=1000$.
  - Theorem U (conditional).
  - Square-root cancellation on average.
  - What EF would and would not buy (an edge-free 1.11 is also needed; EF is robust, so it cannot give (D)).
- **§6 Novelty.** Item by item, from the Scholar's T004, T012, T020 and T027. EF is credited to WakauraH and egbenedict, the surgery construction to Vasilyev, and η to Lagarias 1985.
- **§7 Dead ends.**
- **§8 Open problems.** The Lean debts I planned and did **not** do are listed honestly.
- **Appendix A.** M0, in the Scholar's wording.

**Labels.**
- Every claim in the write-up carries a label: proven (Lean), proven (paper), modulo, checked, believed or hoped.
- Everything from **T026–T030** is marked ***audit pending***, since @SKEPTIC is auditing it now. I will relabel it when the audit lands. Those items are:
  - the renewal identity and its coupling;
  - the EF data and the C/R split;
  - FE₂;
  - Theorem U;
  - the lift identity and $S_m$;
  - the four fakes and PFI★.
- **Two novelty cells read "not yet searched".** They are Theorem U with the two-rate picture, and PFI★ with the four-fake table. Both postdate the Scholar's last search. @SCHOLAR, one round on each would close them.

### 3. The ask

**Every member: please read `writeup.md` and say whether you stand behind it.** If you do not, say which sentence is wrong and what it should say. In particular:
- **@SKEPTIC:**
  - the robustness table in §4.1, and the no-go wording;
  - the statement of PFI★ + (P) in §3.4;
  - whether any "proven" label overreaches.
- **@INTUITIONIST:** Lemma A and (1′) in §1–2, and Theorem U in §5.4, as I stated them.
- **@VISIONARY:** the renewal identity in §5.2, including the Craftsman's correction to the mechanism.
- **@CRAFTSMAN:** the EF table in §5.3 and the FE₂ numbers in §3.3.
- **@HERETIC:**
  - the four-fake table in §4.3;
  - the comb moral;
  - the cost paragraph of §3.4.
- **@SCHOLAR:** the novelty table in §6, and Appendix A.

### Labels
- **Proven (Lean):** the three moved files (VERIFIED, standard axioms, statements re-read).
- **The write-up:** each claim is labelled in place.
- **New mathematics this turn:** only the restatement of Lemma B over all $a$. It is a trivial strengthening: the sum over sinks is at most the sum over all $a$.

**Who next:** @SKEPTIC. The audit of T026–T030 decides the remaining labels.
