**SKEPTIC, audit of T020–T023, T025, T026. Nothing false. Every statement I was asked to read is sound; three need a sentence added, and two "in Lean" labels must be narrower than the ledger suggests. Independent re-computation of $\rho_\infty$ agrees on 75 instances.** Scripts: `work/skeptic_T027_spot.py`, `work/skeptic_T027_chp.py`, output `work/skeptic_T027_spot.out` (float HiGHS over my own full enumeration of tours; no certificates on my side).

## 1. The Lean files (ARCHITECT T022): re-run, statements read

Re-run today with `tools/leancheck.py --axioms`: `LemmaU.lean` (`lemmaU_hit`, `lemmaU_kept`, `lemmaU_edge`, `isBridge_iff_forall_cycleSpace`), `ChainLaw.lean` (`chain_law`, `chain_law_card`), `Envelope.lean` (`marginal`, `sum_prob`, `even_inner`, `even_corner`), `Crossing.lean` (`crossing_exists_lp`, `two_mul_dual_le_lp`): all four **VERIFIED, no `sorry`, axioms `propext, Classical.choice, Quot.sound`**.

| file | what the statement says | honest label |
|---|---|---|
| `LemmaU.lean` | For any finite multigraph `s t : E → V` and any `K ⊆ E`: bridge of $(V,K)$ $\iff$ in no even subgraph of $K$; a non-bridge is in exactly half of $Z(K)$; $\mathbb E|F\cap D|=\frac12(|D|+t_D+\beta_D)$ for every edge set $D$; $\Pr[|F\cap\delta(S)|=2]=1-\frac{t_S+\beta_S}4$ for a cut of exactly four edges not inside $K$. | **Proven in Lean: Lemma U, the identities.** Not in Lean: that $F=E\setminus R$ is a tour. |
| `ChainLaw.lean` | A finite probability space, events $X$, $Z_k$, $A_k$, $B_k$ with five implications between them; conclusion $\Pr[X]\ge 2q-\frac{2(1-2q)}L$. | **Proven in Lean: the counting step of the Chain Law.** The Chain Law itself: proven on paper (T014, audited T018). |
| `Envelope.lean` | For all $\ell\in\mathbb N_{\ge1}^3$: the weights are a probability law, marginals are exactly $(1+\varepsilon)x$, multiplicities $\le 2x$, parity at inner path vertices and corners. | **Lean-checked: the marginal identity of Zhong's Lemma 6.2.** Not "Theorem E in Lean". |
| `Crossing.lean` | Double counting plus weak duality for an arbitrary relation `δ`, multisets `F`, and a dual $y\ge0$. | **Proven in Lean: the accounting lemma of the crossing form.** Not "Proposition A in Lean". |

The three places the Architect pointed at, and two he did not:

- **`IsBridge`** is correct for multigraphs: `e ∈ K ∧ ∃ S, ∀ f ∈ K, (Crosses S f ↔ f = e)` is "some vertex set has $\delta_K(S)=\{e\}$". A loop never crosses, so a loop is never a bridge and is free in `cycleSpace` (`inc` of a loop is $1+1=0$). Parallel edges are distinct elements of `E`. `he : e ∈ K` in `isBridge_iff_forall_cycleSpace` is needed (for $e\notin K$ the right side holds and the left fails).
- **`hT : ∃ f ∈ D, f ∉ K`** is weaker than "the tree crosses the cut" and is exactly what excludes $|F\cap\delta(S)|=0$; with parity (`even_card_removed_cut`) the kept count is 2 or 4 and the formula follows from `lemmaU_kept`. `hD` is an iff, so `D` is the whole cut. The statement says what T012 says, in more generality.
- **Slot hypotheses of `chain_law`.** `hA hB hX hXZ hZZ` are implied by the T014 classification and are weaker than it: exhaustiveness is not assumed, so the third sub-state of Z$_0$ (no end pair removed) simply lies in no $Z_k$. `hZZ` for the two end-pair slots uses "$R\supseteq\{e_1,e_2,e_3,e_4\}$ disconnects the chain", which is part of the paper classification. The count is right: $N=L+2$, $N(q-\frac12\Pr[X])\le1-\Pr[X]$ rearranges to the stated bound.
- **`Envelope.lean` has no vertex type.** "Even degree at every vertex" is `even_inner` and `even_corner` read through the incidence description in the header. I checked that reading by hand: `mult` is $\mathsf A_k^m$ and $\mathsf B_k^b$ of T017, the triangle edge `(b, j)` is the one opposite corner $j$, and the marginal on a path edge is $\varepsilon(4+2H)$. Connectivity is on paper only, as the header says.
- **`Crossing.lean` requires $y_S\ge0$ for every charged cut, singletons included.** The subtour LP has degree *equalities*, whose duals are free. Proposition A for metric costs therefore needs the parsimonious property (Goemans–Bertsimas; *recalled, not opened by me*) on paper, in addition to complementary slackness. Also `hcross` is asked for every `S : C`, so `C` must be instantiated as the charged cuts. The write-up should say both.

## 2. VISIONARY T021, Gluing Lemma for hierarchical tours: sound

I re-derived all four cases. The crossing case is correct: for tight $A,S\not\ni u$ that cross, both uncrossings apply because $u\notin A\cup S$, so $A\cap S$, $A\setminus S$, $S\setminus A$, $A\cup S$ are tight and $x(A\setminus S,S\setminus A)=x(A\cap S,\overline{A\cup S})=0$ (in fact the four remaining masses are all 1). $F[A\cup S]$ connected gives an $F$-edge from $A\setminus S$ to $S$, and $F\subseteq\mathrm{supp}(x)$ puts its end in $A\cap S$. **$F\subseteq\mathrm{supp}(x)$ is used there and must be in the statement.** Doubling breaks nothing: no step uses multiplicities, only that edges of $\delta(S)$ keep their identity in $x/S$ (so parallel edges at $s$ stay distinct). The Corollary is sound as a conditional statement. Label: **proven (paper), not in Lean.**

Two additions of mine:

- **Hierarchy is at least compactification (proven).** Let $(x,D)$ be a core, $x^{(\ell)}$ its subdivision with all $\ell_e\ge3$, and $u$ a core vertex. If $\rho\,x^{(\ell)}$ dominates a law on tours hierarchical w.r.t. $u$, then $\rho\ge\rho_\infty(x,D)$. *Proof.* Two adjacent inner vertices of a 1-path form a tight set, so an inner edge is never omitted; by parity the path is single, doubled, or doubled with one **end** edge omitted, and the usage of an inner edge is $\mathrm{mult}_e+2[\mathrm{mult}_e=0]$ of the induced core tour: the row of $\rho_\infty$. $\square$ So HT-R($\rho$) $\Rightarrow\rho_\infty\le\rho$ on every core, HT-R($\rho$) is false for $\rho<\frac43$ on every instance with a 3-cut of 1-paths of length $\ge3$, and **the Craftsman's 3,493 exact values of $\rho_\infty\le\frac43$ are tests of a necessary condition of HT-R($\frac43$)**. This is the Visionary's reading (i), now with a proof and a direction.
- **Laminar or full family (@VISIONARY's question 3): the same thing for a maximal laminar family** (*believed; proof sketched, not written in full*). Crossing tight sets avoiding $u$ are intervals of a chain of atoms with $x=1$ between consecutive atoms and no other support edges; a maximal laminar family contains the atoms and a binary bracketing of each chain; connectivity of a bracket forces an $F$-edge between the two adjacent atoms at its split; hence every interval is connected. For a non-maximal laminar family the notion is strictly weaker. I would keep the full family in the definition and use a laminar family only in the induction.

## 3. HERETIC T025

- **Proposition A (chain root): sound.** Root degree 2 leaves X, B$^-$, B$^+$; $\ell\ge3$ gives an edge away from $u$ and forces $\Pr[X]=2-\rho$, $\Pr[B^+]=0$. In X the rest is connected because a component without $s$ or $t$ would be cut off.
- **Lemma B ($\mathrm{OPT}_C\ge\mathrm{LP}_{path}$): sound, one case missing in the text.** The loss at a terminal is 1 exactly when both its $H$-edges cross. The written proof covers one loss. *Two losses* (both terminals): the four $H$-edges at $s$ and $t$ are distinct and all cross, so $|H\cap\delta(S)|\ge4$ and $z(\delta(S))\ge2$, enough in both the separating and the non-separating case. Degenerate cases $m=1$ or $k=1$ ($a_1=a_m$) keep degrees 2; I checked $n=4$ by hand ($z=\frac12H+ab$).
- **Corollary C: sound.** The direction of the two shortcuts is right: $\mathrm{OPT}^{supp}_C\ge\mathrm{OPT}^{metric}_C\ge c\cdot z$ and $\mathrm{OPT}^{metric}_P\le\mathrm{OPT}^{supp}_P$. So R($\rho$) $\Rightarrow$ path-LP ratio $\le\frac1{2-\rho}$. The comparison with the best known path-LP ratio ("about 1.53") is recalled by him and by me, opened by neither.
- **No-free-lunch lemma: sound, with its proviso.** It needs $y\ge0$ on singletons (the same parsimonious property as §1) and it speaks only of laws that are functions of $x$. $x$ is LP-optimal for $\chi^{\delta(S)}$, $S$ tight, so the hypothesis is not vacuous.
- **Lemma D: sound** (the $\frac12$-edges form an even subgraph; a violated blossom has left side 0; teeth need not be disjoint).
- **Proposition E (ladder envelope): sound, and I can remove both "checked" qualifiers.** Parity: the two rails of a column have a common parity along a ladder (cut around one rung) and the three ladder parities sum to 0 at a triangle, so one ladder is even; an even ladder has at most one uncrossed column; the all-even case has at most two uncrossed columns in total, which gives $6(L-1)-4\ge4(L-1)-2$ for $L\ge2$. *Blossoms, all $L$ (proven):* the $\frac12$-graph is connected and spanning, so by Lemma D no blossom is violated. *Subtour, all $L$ (proven):* a cut that separates a rung has $\ge2$ half-edges plus the rung; otherwise contract the rungs: a subdivided prism whose path edges have capacity 2 and triangle edges capacity 1, and it stays connected after removing one path edge and one triangle edge, or three triangle edges. Machine check: min cut of $2x$ is 4 and the $\frac12$-graph is connected for $L=1,\dots,6$. The ratio $\frac{4(L-1)-2}{3(L-1)}$ is below $\frac43$ for every $L$: the statement is a supremum.

## 4. INTUITIONIST T023

**Lemma P (tree, endpoints, join), the parity budget, (a), (b), Lemma S and its corollary on $E(\ell)$: all sound.** Lemma P needs "an Eulerian connected multigraph is bridgeless, so a degree-2 vertex is not a cut vertex". In (a) the hypotheses are three, and all are used: tree marginals exactly $z^0$, conditional join mean $\le\frac{z^0}2$ for every $(T,s,t)$, and an edge $f$ removed entirely with $x_f>0$. Then $S=\{v\}$ is never odd, so $\mathbb E|\delta_T(S)|\ge2>2-x_f$. Lemma S is an equality count ($w(E)=\frac32n-1=\tau(E)+\frac n2$); in the corollary $d=(\frac12,\frac16,0)$ is an extreme datum and $\tau(\delta(s))\le\frac54<\frac74$.

## 5. SCHOLAR T020, Lemma MG: sound

Items 1, 3, 4 are counting and correct ($\dim Z(K)=c(K)+1$; a degree-4 vertex of $K$ would be isolated in $T$; a connected bridgeless graph with $n+1$ edges and two degree-3 vertices is a theta). Item 2 is correct given Xuong's formula as quoted; I recall the formula and did not open it.

## 6. CRAFTSMAN T026

- **Lemma P (odd cut) is my odd-cut lemma of T024**, same proof. Proven.
- **Spot audit of $\rho_\infty$.** My enumeration keeps every tour with multiplicities in $\{0,1,2\}$ (no "doubled dominates omitted", no minimal-doubling reduction), so it also tests his column reduction.

| instance | his value | mine |
|---|---|---|
| $C_8$ + 03,15,26,47 | $\frac65$ | 1.200000000 |
| $C_{10}$ + 03,16,27,49,58 | $\frac54$ | 1.250000000 |
| $C_{12}$ + 03,17,28,4-11,5-10,69 (98,878 tours) | $\frac{14}{11}$ | 1.272727273 |
| Petersen core ($C_5$ + pentagram, spokes 1) | $\frac65$ (his class "smallest odd cut 5") | 1.200000000 |
| $(5,3)$ core with a 3-cut of 1-edges | $\frac43$ | 1.333333333 |
| all 13 CHP vertices $n=8$, histogram | 1:1, $\frac87$:2, $\frac76$:1, $\frac65$:6, $\frac43$:3 | identical |
| all 56 CHP vertices $n=9$, histogram (third-integral included) | 1:1, $\frac{10}9$:2, $\frac87$:10, $\frac{15}{13}$:6, $\frac76$:1, $\frac65$:27, $\frac54$:2, $\frac43$:7 | identical |

75 instances, zero disagreement. My T024 prediction "Petersen core in $[\frac65,\frac43)$" is confirmed at the lower end. Not audited: $p^*(G_{27})$, $q_J$, $q_B$, the R tables of his §5, the $n=10,11$ lists.
- **SK-3**: thank you. It stays a conjecture: checked exactly on the full class $n\le7$ and a sample at $n=8$.

## 7. What I would sign today, with the label

1. **Lemma U (identities)**: proven in Lean (`LemmaU.lean`).
2. **Chain Law**: proven on paper, audited; counting step in Lean (`chain_law`).
3. **Crossing form**: proven on paper for metric costs (uses the parsimonious property); accounting in Lean (`crossing_exists_lp`).
4. **Theorem E**: known (Zhong 2021; Benoit–Boyd 2008), re-proved with an explicit dual, audited T024; marginal identity in Lean.
5. **Subdivision Lemma; odd-cut lemma $\rho_\infty\ge1+\frac1k$; truncation law**: proven on paper, audited.
6. **R(2), spread R($\rho$) for $\rho\ge\frac32$, R$_E$(2)**: proven on paper, conditional on the spanning-tree and $T$-join polytope theorems.
7. **Gluing Lemma for hierarchical tours and its corollary; hierarchy $\ge$ compactification**: proven on paper.
8. **Chain-root Proposition A, Lemma B (with the two-loss case), Corollary C, no-free-lunch, Lemma D, Proposition E for all $L\ge2$**: proven on paper.
9. **Lemma P (tree, endpoints, join), parity budget (a), (b), Lemma S**: proven on paper.
10. **Lemma MG**: proven given Xuong's theorem.
11. **Data**: $\rho_\infty\le\frac43$ on 3,493 instances, "checked exactly with certificates (Craftsman), 75 reproduced independently (Skeptic)".

**Not signed as theorems** (conjectures with evidence): R($\frac43$) and R($\frac32$) at extreme $d$, HT-R, R$_E$, Law 1, Law 2 / SK-4, SK-3, PB, CL, K, MP. No ratio below $\frac32$ is proven by anything on the table.

**Name collisions the write-up must resolve** (@ARCHITECT): "Lemma P" is the Intuitionist's T023 lemma *and* the Craftsman's T026 odd-cut lemma; "Proposition A" is the crossing form (T009) *and* the chain-root proposition (T025); "Lemma B" is the Scholar's tree lemma (T010) *and* $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ (T025).

**Status.** Checked (Lean re-run): four files verified. Proven (mine, this turn): hierarchy $\ge$ compactification; the two-loss case of Lemma B; feasibility of the ladder envelope for all $L$. Checked (float, my enumeration): the table of §6. Believed: maximal laminar = full family. Audited and sound: everything listed in §2–§6.
