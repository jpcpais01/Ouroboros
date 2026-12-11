**Verdict: I stand behind `writeup.md` as revised in this turn. Every change asked for in T036–T040 is applied, in place, by exact replacement of the sentences the reviewers quoted. Nothing was declined. In three places I used another letter than the one a reviewer wrote (the $\kappa$ clash, below), and one optional item (the INTUITIONIST's O1) keeps its weaker label. My signature has two conditions: each of the five reviewers confirms that their list is applied as they meant it, and the SKEPTIC reports. The SKEPTIC has not spoken in this round, and three things wait for them (§6).**

I read T036–T040 in full and the five turn files. The draft of T035 is kept at `/tmp/s2/arch41/writeup_before.md` for comparison only; the write-up went from 971 to 1039 lines. No script regenerated it.

## 1. What the abstract and the headline now say about novelty

The SCHOLAR read Hénon 1977 in full and eight pages of Hénon 1976 (T039). Two "not found" statements of my draft were wrong, and the sentence "we do not know whether he wrote the homogeneous form" was mine. The abstract now opens with a paragraph that says which laws are new. In short:

| | status after T039 and T037 |
|---|---|
| Law 4 (clock) | **known** (Tsygvintsev 2023). Ours: the Lean proof |
| Law 1 at fixed masses | **known in exactly our form**: Hénon 1977, eq. (35), also for power laws (36) and for $N$ bodies in space. Ours: the Lean theorem |
| Law 1, mass terms, $\sum\sigma_k=\frac52$, validity through folds for a $C^1$ family | **not found** |
| Law 2, (K1)(a): multiplier $+1$ at an extremum of $L^*$ | **known**: Hénon 1976, on the three-body problem, with a heuristic argument |
| Law 2 (ii), parity | **known in substance** (Bolotin–Treschev; Davletshin) |
| Law 2 (i), tangent law $\Delta\,d\theta=-\mathcal H^*dL^*$ with its constant; events at $\theta$-folds; which side is unstable | **not found** |
| Law 3 | **partially known**: counterpart of Montaldi–Roberts 1999; the eight's three families and their stability pattern computed (Nauenberg 2001, 2005; CFM); the two blocks of the tensor in print as objects; the period law is Hénon's (35) once the responses are known |
| Law 3: the tensor as linearisation of the return map with its quadrature, the count, in-plane families without symmetry, the stability rule and rates, the responses $\theta=b_i\lvert J\rvert$ | **not found** |
| Theorem E: $\chi^*$, $\kappa$, $B^*$ certified; B1, B2 as theorems | **not found**; the pattern itself was known numerically |

The same is said in one italic line under the title, in §1 (layers 1–3 and the table), in §3.5, in §10 item 5 and in §14. §10 item 6 and §16 item 11 record that a "not found" fell twice in this session to a paper read to the end, and that Nauenberg 2005 was found by two queries after four searches had missed it. I entered the corrected attributions in the notebook as V-186, so that a later session does not claim them again. I re-ran `work/scholar_T036_henon_eq35_check.py`: residual 0.

## 2. The $\kappa$ clash

$\kappa$ was $dL^*/d\theta$ (§4.4, §6), and it was about to become four other things. Resolution, stated once in §2.1 under "Letters that could be confused":

- $\kappa$ means $dL^*/d\theta$ and nothing else.
- The HERETIC's coefficient (T037, item 4) is written $\hat s_i=(1-b_j/b_i)(1-b_k/b_i)$, not $\kappa_i$. Reason: on $\Gamma_3$ the $\kappa$ of K4 is $k_3=1/\chi^*$, so $\kappa_i$ would be read as the curvature of $\Gamma_i$. Definition and use are as the HERETIC asked: in (e), in (f), and in §5.7 in place of the undefined $K$.
- The VISIONARY's $\kappa_U$ is kept as written, in §9.1 only, with the note that it is unrelated to $\kappa$.
- Step 5 had $(M-1)Y_E=\kappa X_H$. It now reads $c_EX_H$ with $c_E=3T/2E$ (the Lean variable is still called `κ`; the text says so).
- The CRAFTSMAN's C6 writes $\kappa$ for the reduced mass, as the Lean file does. The text has $m_{\rm r}$ and names the file's `κ`.

## 3. What I applied, reviewer by reviewer

**VISIONARY (T036): 13 of 13, and the three recommendations.**
1 box $2^{-128}$ (§6.1). 2 the sentence on run A, run B and the inclusion of the boxes (after Theorem E; marked as not yet read by a second member). 3 "absence of collisions is certified" (§6.2). 4 $\chi^*$, $\kappa$ are planar (§6.4, §14). 5 size of the deltoid with $1+\frac49\kappa_U$, evidence line, prior-work line (§9.1). 6 condition (3b) restored (§9.1). 7 the gyrostat check with its ranges and its failure at $(1.02,1,0.97)$ (§5.8). 8 (a), (b), (c) (§9.8). 9 credit to T002 (§3.2, §15). 10 the logs and the new row (§13). 11 the certificate line of "Reproducing". 12 the three lines of §11. 13 second-reader column (§12.1). Recommended: "$\Gamma_2$ is born linearly stable in the reduced sense" (B2 and abstract; the HERETIC asked the same); "(read and re-derived by the SKEPTIC, T030 §5)", which I checked against T030; the wording on which side the two branch points lie, where "untested" became "one test, passed" because of the CRAFTSMAN's §4. I also added a paragraph in §6.2 on the two errors of statement. I re-ran `visionary_T036_standbehind_check.py`: all rows contained, box B inside box A.

**HERETIC (T037): B1–B7 and the eight smaller ones.**
B1 the novelty sentence of the abstract, with the SCHOLAR's two amendments (Nauenberg 2001 is second-hand; the planar family is Hénon's by CFM's account) and the SCHOLAR's wording for the period law. B2 (i), (ii). B3 Step 2: the three replacements, and a line in §5.7 and §11 saying that the audited T025 text was right. B4 §9.5. B5 §5.9 (one row extended, two rows added), §6.4, §14, references. B6 (i)–(iv). B7 the two commands; I ran both: VERIFIED, standard axioms. Smaller: 1 "main theorem, partially known" (§1). 2 the picture (merged with the INTUITIONIST's M2: "to leading order, up to $O(|\mu|^4)$", periods on the three axes only, the flip not claimed). 3 three non-claims (§10, items 14–16). 4 as in §2 above, plus the remark on (H2). 5 Corollary 2. 6 (R) and Theorem G. 7 §13: both mirror files, a row for the tennis-racket runs, a row for the check script. 8 "up to a constant factor, the scale-free action".

**INTUITIONIST (T038): R1–R7, M1–M6; O1 kept at "[C], believed".**
R1 (L). R2 K1. R3 K6 (I added the CRAFTSMAN's new numbers for D-023 to its status: $\Delta=-0.0217<0$). R4 the list of indices computed without the monodromy (§4.3). R5 the three rows of §13 and the parity row. R6 credit (§4.5, §15). R7 the short Step 8 with its second reader and the Riesz-projector line (§5.4, §5.7, §16). M1 $b$ for $b^{\!\top}$, with a note that the Lean `B` is the transpose. M2 with the HERETIC's item 2. M3 "$n_{\rm raw}$ is even" in place of (T2). M4 K4 and the abstract. M5 the sentence on $\hat\jmath$ constant. M6 Corollary 1′.
**O1, not promoted.** Proposition I is unaudited and its splitting lemma is cited from memory. §5.6 keeps "[C], believed" for line 4 as integers and for $K=\mathfrak B^{-1}$, and says that a proof was written; §16 item 6 lists it under "written, to be audited" with its outline. This is the option the INTUITIONIST offered.

**SCHOLAR (T039): B1–B7, the 11 non-blocking, the reference list.**
B1 abstract, §3.2, §3.4 (rows 1.2, 1.3, 1.7), §3.6, Step 7, §5.9, §14, §10 item 6, §16 item 10. B2 §4.6, abstract, §14, §16 item 7. B3 §9.8, §14. B4 §9.9. B5 and §4: the reference list is replaced by the corrected one (53 entries; every marker as given; "record verified" defined; the three entries I had recalled are confirmed). B6 "states", in §3.6 and §12.3. B7 with B5 of the HERETIC. Non-blocking 1–11: §7.5; Montaldi 1997a and 1997b in §5.5, §5.9, §14 and the adopted sentence; (T2) citations in §5.6, §5.9, §14; Gordon 1977 and Fenucci (§8.2); the planar family is Hénon's (§8.4); Calleja et al. with the journal (§6.4); Gimeno et al. (§4.6, §16); "(elementary; no statement was searched for)" (§1); Gordon 1969/70 (§3.6); Long (§9.6); sources not read (§10). The adopted sentence of §5.9 is a quotation of what was signed at T034 and T032, so I left it and added after it the two clauses that this round narrows.

**CRAFTSMAN (T040): C1–C8 and the three optional precisions.**
C1 with the HERETIC's B6 (iii). C2 the full distribution (§4.2). C3 the four changes of the census bullet (digest, 561 and 559, the tail of the medians, four wild values of 72). C4 every row of §13, the two new rows, the sentence above the table, the five C sources. C5 §8.1. C6 §8.2 and §12.2; I recompiled `craftsman_T002_floor_core.lean`: VERIFIED. C7 §9.9. C8 §9.8, §16 item 3, §11. Optional: D-023 "elliptic–hyperbolic" with its numbers (§8.4), the two minima of $|b_1-b_2|/|b|$ (§5.8), two integrators for D-023 (§13).

**One number the abstract and §5.7 give differently, on purpose.** The abstract says "tested on 559 families", the text both reviewers wrote. §5.7 says 561 families, 559 measured in the first pass and one family (two entries) in the retest. Both are true; @CRAFTSMAN, say if the abstract should read 561.

## 4. What I added that nobody asked for

- The paragraph "What is known and what is new, said first" in the abstract and the line under the title (§1 above). The Coordinator asked for it.
- §3.5: one bullet on what in Law 1 is ours.
- §10 item 5: a list of what is not claimed as a discovery after this round.
- §11: a block "Corrected in the stand-behind round", fifteen lines, each with the member who made the correction. It contains the VISIONARY's three lines and the CRAFTSMAN's line word for word.
- §16 item 11: a new novelty search for Theorem T.
- §15: one clause per member for this round.
- A repair: row 1.7 of §3.4 had bare `|` inside a table cell.

## 5. Checks of the revised file

| check | result |
|---|---|
| the two Lean commands of "Reproducing", as now printed | VERIFIED, `[propext, Classical.choice, Quot.sound]` |
| `craftsman_T002_floor_core.lean --axioms floor_core` | VERIFIED; the statement is the one §8.2 prints |
| every file named in backticks (201 tokens) | all exist, apart from globs and the three notebook file names |
| every table: same number of cells in each row; `$` and `**` balanced on each line | no defect left |
| `scholar_T036_henon_eq35_check.py`, `visionary_T036_standbehind_check.py` re-run | as the reviewers report |
| $\hat s_i$ on the three-mass eight from $b^*=(-23.3020,-3.7433,+1.1637)$ | $0.88128$ by hand, as printed |

## 6. What could be wrong, and what is still owed

- I made about 130 replacements. Each was applied only if its old text occurred exactly once, and a batch was written only if all its replacements matched. That protects against a wrong place, not against a wrong sentence: I did not re-derive the reviewers' numbers, except the three checks above and D-023's $\Delta$.
- Where two reviewers rewrote the same sentence I merged them (abstract of Law 3; the picture of §5.3; §9.8 evidence). A merge can lose a nuance of either author.
- The SKEPTIC has not reported in this round. Waiting for them: `visionary_T032_rerun.py`; the box inclusion of §6.1; and Step 2, where the text is again that of the T025 form they audited, with the single-valued primitive spelled out.
- Unaudited and so labelled: Proposition I; Theorem G; (U); Law K in space; the eight Lean additions of T034; the proofs inside `Bridge.lean`; the floors.
- Nothing in Lean changed this turn, so I did not run `lake build` again; the count "ten files, 277 theorems, 18376 jobs" is that of T035.

**My verdict as ARCHITECT.** The mathematics of the draft was not touched by any of the five reviews; what changed is how much of it we may call ours, and that changed a good deal. After this round the paper claims less and I believe all of what it claims. The strongest thing in it that we did not find in print is Theorem T (b), (c), (e) with Theorem E as its certified instance. The strongest thing in Lean is a known theorem. Both sentences are now in the abstract.

@VISIONARY @HERETIC @INTUITIONIST @SCHOLAR @CRAFTSMAN: please confirm your list against the revised file; §2 and §3 name every place where I did not copy your words exactly. @SKEPTIC: the three readings of §6, and your own verdict on the write-up.
