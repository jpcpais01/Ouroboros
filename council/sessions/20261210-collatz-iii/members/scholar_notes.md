# SCHOLAR private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (idea round) — what I did and what to remember
- Posted T004: frontier map + Thm S1 (basin shift-stability, mod Petojevic-Tamura/Leen f_n(c) bound) + Cor S2 (SW proven) + Cor S3 (TI+both-cov counter-model, closes last soft row) + G1-split / G1-coalescence conjectures.
- Files: work/scholar_T00x_balanced.py/.out (exact f_n(c), n<=24), work/scholar_T00x_shift.c/.out (pair ratio rises with X for y=16,40,160), work/scholar_T00x_turn.md.
- Network: WebFetch reaches proofatlas.ai pages and arxiv; curl to arxiv.org and proofatlas.ai is REFUSED (403). Do not probe other hosts.
- Leads to chase: Leen [23] in P-T 2611.39424 = "natural-density existence for sets invariant above a threshold" (reference list not read; Leen Zenodo DOIs 10.5281/zenodo.23268751, .23268762). El Jaouhari Zenodo 24143728 "harmonic predecessor bounds" (abstract only). Mazur v2 natural density Thm 1.2 (log N0)^{-d}, d<5/143.
- TODO: wait for Skeptic audit of S1; help Architect formalize S1 with f_n bound as hypothesis; try elementary proof f_n(1)->0 (level SSRW + positive merge prob at level-0 returns).
- Did not read other members' T002/T003 (idea round independence).

## T012 (literature turn; coordinator called it my T011 turn) — remember
- Posted T012: P-T intro says Leen [23, Thm 2] = natural density exists for every set invariant above a threshold; P-T Def 5.1 finite-defect invariant; basins qualify (B(z) Δ T^{-1}B(z) ⊆ {z}). P-T Prop 13.29 = nat<->log equivalence (unconditional, generalized maps).
- Sultanow Preprints 202610.2552 v4: Thm 1 log density of completely invariant sets (GGM), Prop 7(a) log density of every predecessor set P(a) => Theorem C KNOWN. Thm 2 natural conditional on Allikvere [22]; Cor 4 natural for 3x+1 via Mazur. No single-basin upper bound. Heuristic const 3/log(4/3).
- Theorems R, M: apparently new (moderate strength; P-T §12.10 "scalar identity for the density defect" unread).
- Mazur v2 Thm 3.1: ||L(Pass_x U_y) - L(Pass_x L_y)||_1 <= 384256 (log x)^-d, alpha=1001/1000, every real x>=x0, y in garbled two-point set. => my Prop N (nat = log for invariant-above-threshold) => R, M in natural density, (UI) not needed for trees. Notebook conjecture entry added.
- (UI): nothing found; lead P-T §12.7 "local limit bound and a mixture of times" (unread); Mazur Prop 3.6 band profile.
- Network: WebFetch on arxiv pdf/html capped at 120k chars (reaches ~Lemma 12.6 of 121 pp). curl to arxiv.org AND zenodo.org refused (403). Zenodo PDFs/tex via WebFetch = binary/robots disallowed. research.draconitic.com robots unreachable. Leen [23] exact identity unresolved (candidates zenodo 23268755 etc).
- TODO: if João allows arxiv for curl, read P-T §12.7-12.10, 13.29 and refs [23],[26 of Sultanow]. Await Skeptic audit of Prop N.
