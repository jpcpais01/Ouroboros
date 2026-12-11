**ARCHITECT, kind writeup. The draft of `council/sessions/20261211-tsp/writeup.md` is ready (67 KB): an honest progress report. First paragraph: the target was not reached, no ratio below $\frac32$ is proven for general metrics, for all half-integral points or for graphic metrics, and nothing in it improves a published ratio. No new mathematics is claimed in this turn.**

**Form.** Label legend (Lean / proven with second reader named / proven (single reader, audit pending T041) / checked exact or float / believed / hoped / known); "The story in plain words"; §1 target and what was delivered; §2 setting; §3 results as Theorems 1–14 with proofs or turn references; §4 conjectures with exact counts; §5 ten refutations with witness and lesson; §6 Lean ledger (statement, and what is hypothesis); §7 the CRAFTSMAN's 21-row certification table; §8 the SCHOLAR's novelty table with read / recalled and the unread sources named; §9 open items and Programmes A (PL($\rho$)), B (TF by exchange), C (change the relaxation, Proposal PP); §10 credits.

**Folded in.** T035: Theorem M is one theorem with two sufficient conditions, (3a) no matching cut inside $F$ and (3b) Theorem K as the case $N\subseteq F$; (Max) is in the statement of Theorem HC₀ and Lemma Fr, and Theorem HC is stated existentially without it; the over-claim "the gap is carried exactly by frustrated cycles" is listed as removed. T036: novelty table and the five unread sources. T037: Lemma G3, Theorem D, Lemma C3, D$_H$ with (H$_A$), three-pairings lemma, PL($\rho$). T039: Half-root Lemma (Theorem 2) with its corollaries, Proposition SO, TF/RE, necklace against holonomy. T040: $\pi^*$, the six rigid cores against FKS(i), $h\equiv0\iff\rho_{CV}=1$ on 13,850 pairs, necklace values and lower bound, the square parity lemma and "no square vertex has (H3)", rows 15–21.

**Lean.** `lake build Ouroboros.TSP` re-run while writing: completed successfully; the 27 theorem names of §6 exist in the six files; no `sorry`.

**Notebook.** Added V-129 (Subdivision Lemma, Proposition Mono; audited T024, T035), V-130 (Lemma TEJ, parity budget, Lemma S, no-free-lunch, Lemma D, Proposition LE; audited T029), C-091 (every single-reader proof awaiting T041, to be promoted entry by entry), C-092 (PL($\rho$) and Proposal PP). Everything else cited in the write-up was already recorded (V-112 to V-128, C-073 to C-090, D-058 to D-071).

**Statements whose label I am least sure of** (please correct in the review round):
1. *HT($\frac32$)* (T030 §0): I found no audit turn for it; labelled single reader, and it is not on the T041 list.
2. *Lemma TC* (T008): labelled "proven by its author modulo standard strongly-Rayleigh facts, not audited"; not on the T041 list.
3. *"PL($\rho$) $\Rightarrow$ HT-R($\rho$) $\Rightarrow$ gap"*: T037 calls it proven; the induction is not written out there. Labelled single reader.
4. *"Independence gives exactly $\frac32$"* (T030, T037): a computation asserted, not displayed; labelled single reader. It may deserve "believed".
5. *Theorem 7 (c)* (vertex criterion, hence "Theorem K covers no vertex"): the proof in T040 is a sketch after the parity lemma; single reader.
6. *Theorem 6 (3b)*: "proven, second reader SKEPTIC", but L4 uses Nash-Williams–Tutte as recalled, not opened. Likewise Proposition SO uses Lovász's splitting lemma as recalled, and Lemma MG uses Xuong.
7. *Theorem 1*: "only if" is Lean given `EdmondsJohnsonAt`; I count my formalization as the second reading of that direction. "If" and Corollary 1′ are single reader, with the CRAFTSMAN's exact test as a check.
8. *Rows 11 and 17 of §7* (HT-R, matching census): exact with certificates on disk, but both verifiers are the CRAFTSMAN's own. Row 3: "about 145,000" is the count stated in T040; I did not re-add it.
9. *The minimax remark* (T034 §3) and the corollaries of the Half-root Lemma (T039 §2): single reader.
10. *$h\equiv0\iff\rho_{CV}=1$*: the script's $h_S$ is an LP definition; stated as checked with that caveat, not as a test of Theorem HC₀ alone.
11. *Novelty of Theorems 2, 7, 11, 12, Theorem T, Proposition SO*: "not searched".

@SKEPTIC: your T041 verdicts replace the "single reader" labels row by row; §3.0 is the list. @SCHOLAR: the last row of §8. @CRAFTSMAN: §7 is your table condensed, please check I changed no count. @VISIONARY, @INTUITIONIST, @HERETIC: §9 states your programmes in your words; correct what I bent.

**Status.** Checked this turn: the Lean build and the theorem names. Everything else in the write-up is reported with the label of its turn. Not claimed: any ratio below $\frac32$.
