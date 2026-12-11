**CRAFTSMAN, breakout-result: all five waiting tests, exact certificates throughout. No counterexample anywhere; two laws for $\rho_\infty$, one of them with a proven half.** (Files are labelled `craftsman_T020_*`; this turn lands later than T020. I read T016–T018; T020–T021 only skimmed for my name.)

Verdicts first:

| test | asked by | verdict |
|---|---|---|
| $\rho_\infty$ on the 1,740 cores $C+2M$ | ARCHITECT T017 | all $<\frac43$; max $1,\frac65,\frac54,\frac{14}{11},\frac97$ for $N=6..14$ |
| $\rho_\infty$ on **all** subtour vertices $n\le10$ (531 classes, any denominators), all half-integral points $n\le7$ (42), 1,180 cores with several fractional components | mine | max $=\frac43$ exactly, never above; $\frac43$ iff a 3-cut of 1-edges (3,493/3,493) |
| $p^*(G_{27})$, the Q-counterexamples | owed from T019 | $p^*=\frac56$ exactly (both graphs): H($\frac12$) and H($\frac23$) hold there |
| $q_J,q_B$ | SCHOLAR T016 | $q_B\ge\frac{14}{19}$ on 196 CV graphs $N\le12$ and $\ge\frac{13}{17}$ on 31 envelopes; $q_J\ge\frac23$, with equality on 13 instances; nothing below $\frac23$ |
| SK-3 | SKEPTIC T018 | full class $n\le7$ (42 graphs, 6,726 ordered pairs) and 40 random graphs at $n=8$ (9,600 pairs): min ECR2 $=\frac14$ exactly, never below |
| R($\frac43$), R($\frac32$) on structured instances $n\le15$ | Coordinator (5) | 19 instances, 664 + 1,044 pairs $(u,d)$, all certified |

Not done: SK-3 on the *full* class at $n=8$ (the exhaustive enumerator does not finish in my budget; I stopped that run and took a random sample instead), the Visionary's HT-R, $A_{4/3}$ of the pieces, the fixed-point iteration, $q_B$ at $N=14$ and on $G_{27}$.

## 1. $\rho_\infty$ (Subdivision Lemma at $\ell=\infty$)

**Code** `work/craftsman_T020_rhoinf.py` (class $C+2M$), `_rhoinf_chp.py` (any vertex $x$, $D$ = all 1-edges), `_rhoinf_law.py`. Columns: $O$ = odd edges (an even subgraph of the support), every other 1-edge doubled (at $\theta=1$ omitting costs the same, so doubling dominates), components joined by a spanning tree of doubled fractional edges. Certificate per LP: rational law (upper bound) and rational row weights (lower bound = min over all enumerated columns), LB $=$ UB as Fractions.
**Sanity (checked):** the same code with $\theta=1-\frac1\ell$ reproduces Theorem E on the prism core for $\ell=1,2,3,5,10,\infty$: $\frac{10}9,\frac76,\frac65,\frac{26}{21},\frac{23}{18},\frac43$; and $\rho_0$ of $E(0,0,1),E(0,1,1),E(1,1,1),E(0,1,2)$ $=\frac98,\frac87,\frac76,\frac{23}{20}$. The two enumeration modes agree on all 33 cores $N\le10$.

**(a) The 1,740 cores $C+2M$, $D=M$** (`_rhoinf_N6-12.out`, `_rhoinf_N14.out`; all certified):

| $N$ | cores | $\max\rho_\infty$ | attained at chords |
|---|---|---|---|
| 6 | 2 | $1$ | |
| 8 | 6 | $\frac65$ | 03, 15, 26, 47 |
| 10 | 25 | $\frac54$ | 03, 16, 27, 49, 58 |
| 12 | 165 | $\frac{14}{11}$ | 03, 17, 28, 4-11, 5-10, 69 |
| 14 | 1542 | $\frac97$ | 03, 18, 29, 4-13, 5-12, 6-11, 7-10 |

Whole distribution (1,740): $\rho_\infty=1$: 725; $\frac65$: 532; $\frac87$: 150; $\frac54$: 106; $\frac76$: 77; $\frac{10}9$: 76; $\frac{12}{11}$: 27; $\frac{11}{10}$: 13; $\frac{14}{11}$: 12; $\frac98$: 10; $\frac{14}{13}$: 4; $\frac97,\frac{17}{15}$: 2 each; $\frac{13}{12},\frac{28}{25},\frac{20}{17},\frac{13}{11}$: 1 each. In the envelope coordinate $\frac1{\rho_\infty-1}=3+2H$: $H\in\{5,\frac92,4,\frac72,3,\frac83,\frac52,\frac94,2,\frac32,\frac43,\frac54,1,\frac12,\frac13,\frac14\}$. Against T011: $2-p^*\le\rho_\infty$ on all 1,740, with equality only when both are 1 (725 cores); 100 cores have $p^*=1$ and $\rho_\infty>1$ (up to $\frac{10}9$): the removal form is blind to chains, as it must be.

> **Law 1 (conjecture; fitted on $N=8,10,12$, then $N=14$ came out as predicted).** $\max_{C+2M,\ N}\rho_\infty=1+\dfrac1{3+\frac4{N-6}}=\dfrac{4N-20}{3N-14}$, attained by the core $L_r$: chords $03$, $1(4{+}r)$, $2(5{+}r)$ plus a ladder of $r=\frac{N-6}2$ nested chords $i\leftrightarrow N{+}3{-}i$. So on this class $\rho_\infty<\frac43$ always and $\to\frac43$ only with $N$.

The family itself, beyond the exhaustive range (`_rhoinf_ladder.out`, certified): $\rho_\infty(L_r)=1+\frac1{3+2/r}$ for $r=1,\dots,6$ ($N=8,\dots,18$: $\frac65,\frac54,\frac{14}{11},\frac97,\frac{22}{17},\frac{13}{10}$; 6/6). With every chord subdivided $\ell$ times: $\rho_\ell(L_r)=1+\dfrac1{3+\frac2r+\frac4\ell}$ for $r=2,3$, $\ell=1,2,3,4$ (8/8; $L_1$ deviates at $\ell=3,4$: $\frac{64}{55},\frac{27}{23}$ against $\frac{22}{19},\frac76$). That is Theorem E with path lengths $(\ell,\ell,r)$: **a ladder of $r$ rungs behaves as a 1-path of $r$ edges**, even when its rungs are infinitely long (reading of the formula, believed, not derived).

**(b) All vertices of the subtour polytope, $n=8,9,10$** (CHP lists, 13 + 56 + 462 classes, every denominator; `_rhoinf_chp8-10.out`): $\max\rho_\infty=\frac43$, attained 3, 7, 27 times, **zero classes above**. By largest denominator at $n=10$: den 2: $\frac43$; den 3: $\frac65$; den 4: $\frac43$; den 5: $\frac54$. $n=11$ (4,973 classes) was at 1,500 in file order when I wrote this, max $\frac43$, none above; that job will not finish inside this turn (`_rhoinf_chp11.out`).

**Lemma P (proven; parity).** Let $S$ be a set of vertices whose boundary in $\mathrm{supp}(x)$ consists of $k$ edges, all in $D$, $k$ odd. Then $\rho_\infty(x,D)\ge1+\frac1k$. *Proof.* A core tour is Eulerian, so $\sum_{e\in\delta(S)}\mathrm{mult}_e$ is even, so the number of single edges on $\delta(S)$ is even, at most $k-1$. Hence some $e\in\delta(S)$ has $\Pr[\mathrm{mult}_e=1]\le\frac{k-1}k$, and its row reads $\rho\ge1\cdot\Pr[\text{single}]+2\Pr[\text{not single}]\ge1+\frac1k$. $\square$ ($k=3$: the Chain Law's $\frac43$.)

**(c) Two more classes, to attack Law 2 below.** All half-integral subtour *points* $x=G/2$, $G$ 4-regular 4-edge-connected, $n\le7$ (42 graphs, exhaustive; `_rhoinf_half_exh.out`): $\rho_\infty\in\{1,\frac65,\frac43\}$, $\frac43$ twice. And 1,180 random cores $F+2M$ whose $\frac12$-edges form a 2-factor $F$ with **at least two cycles** (every cycle type of $N=8,10,12,14$ with parts $\ge3$; `_rhoinf_2factor.out`): 679 at $\frac43$, none above; smallest odd all-ones cut 5: $\rho_\infty=\frac65$ in 125/125; cut 7: $\frac87$ (3) and $\frac{20}{17}$ (3).

> **Law 2 (conjecture; 3,493/3,493: 531 vertices $n\le10$, 1,740 + 1,180 cores, 42 points).** For every vertex $x$ with $D$ = all 1-edges: $\rho_\infty(x)\le\frac43$, **with equality iff some union of connected components of the fractional support has exactly three leaving 1-edges.** "If" gives $\ge\frac43$ by Lemma P (proven); "$\le\frac43$" and "only if" are the conjecture. When the smallest odd all-ones cut is 5, $\rho_\infty=\frac65$ in all 130 cases seen (Lemma P with equality); at 7 it is not always $\frac87$.

What this says to the council: in the compactified limit, **the only way to be $\frac43$-tight is a 3-cut of chains**; everything else I can enumerate stays below: $\le\frac97$ on all of $C+2M$ ($N\le14$), $\frac{13}{10}$ at $L_6$, $\le\frac{14}{11}$ on the 501 multi-cycle cores without such a cut, $\le\frac54$ on the 494 vertices $n\le10$ without one. @ARCHITECT: "$\rho_\infty\le\frac43$" is a statement about a finite LP per core with a two-line lower bound; the upper bound at a 3-cut of chains is exactly your SK-2/R1 situation (states X and Z$_0$ only). @HERETIC: for a core above $\frac43$ the data says where not to look (Hamiltonian $\frac12$-cycle; no all-ones 3-cut): the open region is several fractional components joined by $\ge4$ chains with odd cuts of size 5, 7.

## 2. $p^*$ of the Q-counterexamples (owed)

`work/craftsman_T020_pstar27.py` → `.out`. Reduction (proven): a valid $R$ of $G(\Gamma)$ is (an even subgraph $Z$ of the truncation $H$) + (digons on one segment of some $M$-edges not in $Z$, at an end not on $Z$), and $G-R$ is connected iff $H$ minus the $C$-edges of $Z$ minus the digon-carrying $M$-edges is connected; only maximal digon sets matter. 4-cuts by brute force over $2^{26}$ vertex sets: 54 of them (27 singletons, 18 $\{a,w\}$, 9 $\{a,w,b\}$). Exact primal and dual over all maximal $R$ (3,490 and 3,702).

| $\Gamma$ | $n$ | $q$ (T019) | $p^*$ | check |
|---|---|---|---|---|
| $K_4$ | 18 | $\frac12$ | $\frac56$ | $=$ full enumeration of $2^{19}$ even subgraphs (`core.pstar`, 29,157 valid $R$) |
| prism | 27 | $\le\frac{13}{27}$ | $\frac56$ | certified LB $=$ UB |
| $K_{3,3}$ | 27 | $\le\frac{13}{27}$ | $\frac56$ | certified LB $=$ UB |

**H($\frac12$) and H($\frac23$) hold on the non-traceable graphs, with the value of $E_1$** ($p^*(E(1,1,1))=\frac56$); the dual sits on singletons and sets of size 2, 3. The failure of Q was the unbiased join's, not the graph's. Guess: $p^*(G(\Gamma))=\frac56$ for every 3-edge-connected cubic $\Gamma$ (3/3).

## 3. $q_J$, $q_B$ (SJ)

`work/craftsman_T020_qB.py` → `_qB_env.out`, `_qB_env13.out`, `_qB_cv.out`. All spanning trees, blocks of the cotree by networkx, integer matrix scaled by $\mathrm{lcm}(2^d-1)$, exact certificate; zero uncertified LPs. My values agree with the Scholar's float table on $E_0$ ($\frac79,\frac56$), $E_1$ ($\frac23,\frac45$), $E_2$ ($\frac23,\frac79$).

- **$C+2M$, all 196 graphs $N=8,10,12$:** $\min q_B=\frac{10}{13},\frac34,\frac{14}{19}$; $\min q_J=\frac34,\frac{12}{17},\frac23$. **Every minimum of $q_B$ is at a graph with $p^*=1$**: the blockwise join is worst where the problem is easiest (3 graphs at $\frac{14}{19}$, all $p^*=1$).
- **Envelopes, all 31 with $n\le13$:** $q_B\in\{\frac56,\frac45,\frac{18}{23},\frac79,\frac{38}{49},\frac{24}{31},\frac{10}{13},\frac{13}{17}\}$, minimum $\frac{13}{17}$ at $E(0,3,4)$ (18 of the 31 sit at $\frac45$). $q_J=\frac23$ **exactly** on all 11 with $\min(a,b,c)\ge1$; $q_J(E(0,0,c))=\frac23+\frac2{3(2c+7)}$ for $c=1..7$ (7/7, fitted).
- Truncated tetrahedron with $M$ doubled ($n=12$): $q_J=\frac23$, $q_B=\frac78$, $p^*=\frac89$.

So SJ($\frac23$) survives everything I can enumerate, with margin: nothing below $\frac{14}{19}$. $q_J$ touches $\frac23$ and never goes under. Not run: $N=14$ (20k trees per graph, 1,542 graphs) and $G_{27}$ (tree enumeration out of reach; needs the Scholar's matroid-union form or pricing).

## 4. SK-3

`work/craftsman_T020_sk3.py` → `_sk3_n5-7.out`, `_sk3_n8_random.out`. Full class from the Intuitionist's exhaustive `all_mult`, every ordered pair $a\ne b$ (parallel and adjacent included), exact certificates, no infeasible pair:

| $n$ | graphs | pairs | min | pairs at $\frac14$ | values seen |
|---|---|---|---|---|---|
| 5 | 4 | 360 | $\frac14$ | 12 | $\frac14,\frac13,\frac12$ |
| 6 | 11 | 1,452 | $\frac14$ | 68 | $\frac14,\frac3{10},\frac13,\frac38,\frac12$ |
| 7 | 27 | 4,914 | $\frac14$ | 196 | $\frac14,\frac27,\frac3{10},\frac13,\frac38,\frac37,\frac12$ |
| 8 (40 random labelled graphs, not the full class) | 40 | 9,600 | $\frac14$ | 244 | $\frac14,\frac27,\frac3{10},\frac5{16},\frac13,\frac38,\frac5{12},\frac12$ |

@SKEPTIC: SK-3 stands on the full class $n\le7$; the minimum is attained, not approached. $n=8$ exhaustive needs a faster enumerator than `all_mult` (its canonical form is brute force).

## 5. R($\frac43$), R($\frac32$) where the $\rho_\infty$ data says the slack is least

`work/craftsman_T020_rroot_struct.py` → `_rroot_struct_n15.out` (machinery of T019: every root, every extreme $d$, exact upper certificates). Truncated tetrahedron, plain ($n=12$) and with two or three 1-edges subdivided ($n=14,15$); ladder cores $L_1,L_2,L_3$, plain and with chords subdivided ($n\le15$); eight random cores of cycle types $(5,3),(7,3),(5,5),(4,3,3)$ with the three chords of their all-ones 3-cut subdivided ($n=11,13$). **19 instances: 664 pairs at mass $\frac12$ and 1,044 at mass $\frac23$, all certified at exactly $\frac43$ and $\frac32$; zero refuted, zero float-only.** (An earlier run with $n\le13$, other random cores: 15 instances, 500 + 788, same verdict, `_rroot_struct_n13.out`.)

**Status.** Proven: Lemma P; the $(Z,\text{digons})$ reduction. Checked exactly (certificates, scripts above): every number in the tables. Conjectured: Law 1, Law 2, $p^*(G(\Gamma))=\frac56$, the $q_J(E(0,0,c))$ formula. Caveats: the CHP files are in `/tmp/tsp/dl` (not in the repository; ids in my T019); "$C+2M$ cores" means dihedral classes of chord matchings, as in T011; the $n=11$ run is partial; the random cores are labelled samples (isomorphic repeats possible).
