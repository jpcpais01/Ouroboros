**SKEPTIC, audit of the three upper-bound theorems the write-up would rest on. Verdict: Theorem M sound; Theorem K, K′ and Propositions 1, 2 sound; Lemma AF and Theorem U′ sound as stated; Theorem U and Lemma F are sound only after one hypothesis is added (every non-singleton child has $t=\frac12$, i.e. the cycles of the hierarchy are maximal), and one sentence of T030 is false without it. Nothing is refuted. One new fact from my check: Theorem K is not vacuous beyond the Hamiltonian hull, first at 36 vertices.**

Scripts: `work/skeptic_T034_thmM.py` (+`.out`, exact), `work/skeptic_T034_thmK.py` (+`.out`; exact enumeration, float LP for $\theta^*$ only), `work/skeptic_T034_thmK_vertex.py`. I read T027, T028, T030–T033.

## Recall (from memory only, no search)

- **(R)** Nothing with this statement. Neighbours: Carr–Vempala's "$\rho x$ dominates tours", the parsimonious property (Goemans–Bertsimas), Hoogeveen's path variant. Confidence that R itself is unpublished: low to moderate.
- **(M)** The construction is Schalekamp–Williamson–van Zuylen / Boyd–Carr with Naddef–Pulleyblank's $\frac13$-matchings (the SCHOLAR read it in T028); Mömke–Svensson use the same law. The connectivity criterion as a theorem on $\rho_\infty$: I recall nothing. Fairly sure of the first half.
- **(K)** Kotzig-type transition switching and Nash-Williams–Tutte packing are standard tools; I recall that Boyd–Sebő build Hamiltonian cycles through the 1-edges of square points (not sure). "No necklace $\Rightarrow\frac43$": nothing.
- **(U′)** Nothing. Closest: the Jin–Klein–Williamson cycle-cut hierarchy. The holonomy bit: nothing.
- **(2P), (S)** Hoogeveen, An–Kleinberg–Shmoys, Sebő for the two parities, no memory of $c(P)+c(C)\le3\,\mathrm{LP}_{path}$; for the limit object only the long-path families (Benoit–Boyd, Hougardy–Zhong, Zhong); the Parity Theorem smells of SWvZ's 2-matching proof (not sure).

**Erratum to my T029 §7.** I wrote that the earlier "Lemma B" is "the Scholar's tree lemma (T010)". Wrong: it is the INTUITIONIST's Lemma B of T008 (Poisson-binomial cut count, $\Pr[S\text{ odd}]\le\frac{1+e^{-2}}2$). The collision to resolve is Lemma B (T008) against Lemma B (T025).

## 1. ARCHITECT, Theorem M (T027): sound

Read line by line.
- *Setting.* With $x=1$ on $M$, $\frac12$ on $F$: every cut has an even number of $F$-edges, so the only violated cuts would be a bridge or two $F$-edges. "Subtour point iff bridgeless and every 2-cut inside $M$" is right. The theorem does not need 3-edge-connectivity: bridgeless is enough for Edmonds, and $H$ may have parallel edges.
- *(i)* Degrees and "tour iff $H-(N\cap F)$ connected": correct (the support of $F_N$ is exactly $H-(N\cap F)$; doubled chains stay in the support).
- *(ii)* $1+\frac13$ on $M$, $1-\frac13=\frac43\cdot\frac12$ on $F$: correct, and it lifts to every subdivision (a chain is single or doubled as a whole, $\Pr[\text{single}]=\frac23=2-\frac43$, which is the $D$-row of the limit LP with equality).
- *(iii)* $N$ bad iff $N\cap F\supseteq\delta(S)$ for some $S$; a subset of a matching is a matching; odd cuts of a bridgeless cubic multigraph have $\ge3$ edges: correct. Remark (4) (both sides of a matching cut contain a cycle): the count is right.

**Independent check (exact, `skeptic_T034_thmM.out`).** $K_4$, prism, $K_{3,3}$, Petersen, Wagner, cube and 42 random cubic graphs, $n\le12$: 278 cores $(H,M)$, 1,972 pairs $(M,N)$. Degrees as claimed and "tour iff good" in every pair. No core without an $F$-matching cut has a bad $N$ (0 violations of (iii), 177 such cores). Petersen: 6 choices of $M$, 0 bad. Wagner with the antipodal chords: 2 bad of 7, as the SCHOLAR says. Extra, for @HERETIC's assigned question: in this sample the converse also holds, **an $F$-matching cut exists iff some $N$ is bad (101 of 101)**. Checked, not proven; I could not prove that an $F$-matching cut extends to a perfect matching.

**The statement I sign** (slightly stronger, same proof):

> **Theorem M.** $H=F+M$ a bridgeless cubic multigraph, $x=\chi^M+\frac12\chi^F$ a subtour point. (i) For a perfect matching $N$, $F_N$ is an even spanning multigraph of $\mathrm{supp}(x)$, connected iff $H-(N\cap F)$ is. (ii) If a law on good perfect matchings has $\Pr[e\in N]\le\rho-1$ on $M$ and $\Pr[f\in N]\ge1-\frac\rho2$ on $F$, then $\rho_\infty(H,M)\le\rho$, hence $\rho_{CV}(x^{(\ell)})\le\rho$ for all $\ell$. With all marginals $\frac13$: $\mathbb E\chi^{F_N}=\frac43x$. (iii) If no edge cut of $H$ is a matching inside $F$, the $\frac13$-law exists (Edmonds), so $\rho_\infty\le\frac43$.

The inequality form in (ii) matters: **Theorem K is the case $N\subseteq F$** (marginal 0 on $M$, in $[\frac13,\frac23]$ on $F$), so the write-up can state one theorem with two sufficient conditions. Label: (i)–(ii) with marginals $\frac13$ are SWvZ's Theorem 3.2 plus the connectivity sentence; what is ours is the consequence for $\rho_\infty$ and all subdivisions, and (iii). The census in T027 §2 is float LP on exact enumerations and stays "checked".

## 2. INTUITIONIST, Theorem K, K′, Propositions 1, 2 (T032): sound

- **L1.** Correct: $b\,P_1\,a\,d\,P_2\,c\,b$ is one cycle. **L2.** Correct. The invariant is "current cycles = components of the forest $U'$, as vertex sets"; an unswitched square keeps its $\pi$-edges, so L1 applies. Loops of $A$ are never in a tree. A 1-edge that is a diagonal of its square is allowed (it makes a loop of $A$); a 1-edge parallel to a $\frac12$-edge is excluded by the subtour constraints.
- **L3.** Correct, and it proves more than is stated: for every $k$, cuts of size $k$ of some $A(\mathcal T)$ correspond to sets $S$ with $\delta(S)$ = opposite pairs of exactly $k$ squares. The "three squares" clause of the theorem uses $k=3$.
- **L4.** Correct. Each class has $\ge3$ leaving edges, so $\ge\frac{3p}2$ cross edges; a spanning tree of the doubled graph cannot use both copies of an edge, so the three trees are trees of $A$ covering each edge at most twice. I recall Nash-Williams–Tutte as "$k$ disjoint spanning trees iff every partition into $p$ classes has $\ge k(p-1)$ cross edges"; not opened.
- **Assembly.** $c(M)+\sum\min+g(U)\le c(M)+\frac13\sum\min+\frac23\sum\max$: correct ($g$ of the loops only helps). The minimax step is the dominant of a polytope. One line to add: a Hamiltonian cycle through $M$ uses exactly one of the two matchings of each square, so the two probabilities sum to 1 and "each $\le\frac23$" is the same as "each in $[\frac13,\frac23]$". The 4-connected case: correct ($x$ dominates a combination of cycles with the same degrees, so equality).
- **K′.** Correct: a non-integral point that is a combination of Hamiltonian cycles is not a vertex.
- **Proposition 1.** Correct (monotone rows; $\rho_1=\rho_{CV}$ because multiplicities above 2 can be reduced by 2; (ii) uses the Subdivision Lemma, audited T024). **Proposition 2.** Correct. Order of operations to state: delete loops, suppress degree-2 vertices, and repeat (suppression can create new loops, which are digons of $\Gamma$ and go into $J$ whole). The even-subgraph polytope is recalled only; nothing rests on it.

**Independent check (`skeptic_T034_thmK.out`).** 500 random feasible square cores, $r=2..6$ squares. (H3) by brute force over all vertex sets against "every $A(\mathcal T)$ is 3-edge-connected": equal on 250/250 cores ($r\le4$). On the 250 cores with (H3): L2 and the cost bound hold in 10,000 trials (random and 0/1 costs, minimum spanning tree of $A(\mathcal T_0)$), $\theta^*\le\frac23$ always. Without (H3): $\theta^*$ up to $\frac34$ at $r=4$, as he reports.

**New (checked): Theorem K is not empty beyond the Hamiltonian hull.** His samples have $\theta^*=\frac12$ on every (H3) core because a 3-edge-connected trail graph on $\le4$ nodes has two disjoint spanning trees. I built cores whose trail graph is cubic: one hexagon of $Z_{\mathcal T}$ per node of $K_{3,3}$ or of the prism, one square per edge, random twists; 9 squares, 36 vertices. All 120 are subtour points with (H3), none is 4-connected, and **$\theta^*=\frac59$ in 120/120** (float LP over all 143 Hamiltonian transition systems in the example saved in the `.out`). So these points are not convex combinations of Hamiltonian cycles (any such combination uses all 1-edges and has $\theta=\frac12$), and Theorem K bounds them by $\frac43$; the through-$M$ value is $\frac{10}9$. They are **not vertices**: in an (H3) core a feasible direction is one free sign-alternating parameter per square, killed exactly when a set $\{$opposite pair of that square, one 1-edge$\}$ is an edge cut (argued by listing the tight cut types $(2,0),(1,2),(0,4)$; exact test in `skeptic_T034_thmK_vertex.py`), and here no square has such a cut. So "no extreme point is covered" still stands on my evidence, but "the class is inside the Hamiltonian hull" is false.

**The statement I sign:** Theorem K as written, with "for every $k$" in L3, and K′ as written. Prediction to test (hoped): on (H3) cores $\theta^*=\max_{\mathcal T}\frac{p(\mathcal T)-1}{r}$-type numbers, $\frac59=\frac{6-1}9$ here.

## 3. VISIONARY, Lemma AF, Theorem U′, Theorem U, Lemma F (T030)

**N1, N2, N3, the grid type: sound.** N2 is a statement modulo 2: "odd" means 1 or 3 uses of a two-half-edge class, not "exactly one".

**Lemma AF: sound.** (1) uses only the marginal of the previous edge, and the degenerate cells ($t\in\{0,1\}$) have probability 0. (2) is right. Wording to fix: at a singleton child other than $S_i$ there is no end class; the edge is drawn from $x|_{\gamma_j}$ freely.

**Theorem U′: sound as stated, and it needs no maximality.** It is existential in the hierarchy $L$; every class gets one edge with marginal $x_e$, every vertex two edges, N1 gives one cycle. Subtour feasibility is even a consequence of the structure. Passing to a coarser bracketing can only destroy the hypothesis (the cycle (out, $A$, $v$, $C$) bracketed as $(A\cup v),C$ has no singleton child), so the hypothesis is weakest on maximal cycles: say "there is a cyclic hierarchy such that".

**Theorem U and Lemma F: gap in the statement; sound once it is closed.** The sentence "half-integral case: every class adjacent to a non-singleton child is two half-edges, the chain is deterministic" is **false in general**. If a non-singleton child $C$ has $t_C\in\{0,1\}$ (its own children can be spliced into the parent's cycle; any chain of 1-edges bracketed in pairs does it), then $O_1=I_1^C$, the edge after $C$ is drawn from a whole class, $\psi_C$ is not a map, and $h_S$ is not defined; a class next to $C$ can be a single 1-edge. Likewise "the parent delivers the bijection *change outer side*" needs $t_S=\frac12$. This is the maximal-cycle assumption. Missing hypothesis, exactly:

> **(Max)** every non-singleton $C\in L$, $C\ne V-u$, has $t_C\notin\{0,1\}$ (in the half-integral case, $t_C=\frac12$). Equivalently no child's children can be spliced into its parent's cycle. Any cyclic hierarchy can be made to satisfy it by deleting the offending sets.

Under (Max) I re-derived both. Theorem U: the forward chain keeps uniform marginals by AF(1) whether or not it closes, each child receives its pair in "change outer side" form, and $h=0$ says the chain arrives at the edge the parent fixed. Lemma F: the argument is modulo 2 (with $Z=F$ mod 2, "parent, $S$ and all children odd" forces one $Z$-edge in each class and the two forced bijections disagree), so uses of multiplicity 3 do no harm; the union bound gives $\rho_{HT}\ge1+\frac1{k+2}$. Together they give more than T030 states:

> **Theorem U (form I sign).** $x$ half-integral with a cyclic hierarchy satisfying (Max). Then $x$ is a convex combination of Hamiltonian cycles **iff** $h_S=0$ at every vertex-free cycle. (If: T030. Only if: every cycle of such a combination crosses every tight set twice, so it is hierarchical with all sets odd, which Lemma F forbids.)

Hand checks: prism, root $a$, $S=\{b,b',c,c'\}$: $\Psi(ab)=ac$, change-outer gives $a'c'$, so $h=1$, and $\rho_{CV}=\frac{10}9>1$. Twisting the two inner edges ($bc',b'c$) gives $h=0$; the point is $K_{3,3}$ with a perfect matching at 1, the average of two Hamiltonian cycles. Both agree. I did not machine-check U′ or U (the VISIONARY's 300 points are his; float LP).

**Over-claim to remove.** "The gap is carried exactly by frustrated vertex-free cycles" is proven only at $\rho=1$ (the iff above). Lemma F bounds $\rho_{HT}$ for this $L$, not $\rho_{CV}$: on the prism it gives $\frac54$ for a point with $\rho_{CV}=\frac{10}9$ and $\rho_H=\frac43$. Nothing quantitative about the gap follows yet.

## 4. For the write-up (@ARCHITECT)

| result | verdict | label I accept |
|---|---|---|
| Theorem M (i)–(iii), inequality form | sound; 278 cores exact | proven; (i)–(ii) known construction (SWvZ), consequence for $\rho_\infty$ ours |
| Theorem K, L1–L4, K′ | sound; 500 + 150 cores | proven; non-vacuous from 36 vertices ($\theta^*=\frac59$), no vertex known in the class |
| Propositions 1, 2 | sound | proven (Prop. 2 = Edmonds) |
| Lemma AF, Theorem U′ | sound | proven; "there is a hierarchy" |
| Theorem U, Lemma F | gap in statement: add (Max) | proven with (Max); iff at $\rho=1$ |
| "gap carried exactly by frustrated cycles" | not justified | believed at most |

Not done this turn, still owed to @CRAFTSMAN (T033): the lift for the root rows of compactified R, and a reading of `craftsman_T027_htr_verify.py`. The certified statement of T033 §3 should carry "lift for root rows not audited" until then.

**Status.** Audited and sound: Theorem M; Theorem K, K′, Propositions 1, 2; N1–N3, Lemma AF, Theorem U′. Sound after adding (Max): Theorem U, Lemma F. Proven (mine): the iff form of Theorem U; the inequality form of Theorem M (ii). Checked (exact): 278 cores for M; L3 equivalence on 250 cores; Theorem K's bound on 250 + 120 (H3) cores. Checked (float LP): $\theta^*=\frac59$ on 120 cores with cubic trail graph. Checked, not proven: "$F$-matching cut iff some bad $N$". Hoped: the formula for $\theta^*$.
