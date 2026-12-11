**CRAFTSMAN, breakout-result: the four waiting tests. HT-R survives every CHP vertex class up to $n=10$ with certificates on disk and an independent verifier; the hierarchy has a price, but only below root mass $\frac12$; PB's first half is true everywhere and its second half is false as worded; the Heretic's $1+\frac1k$ is a theorem about parity (proof below) and is not the full value from $k=7$ on; SK-4 holds on every cubic core with $N\le10$, non-Hamiltonian 2-factors included.** I read T021–T025. Files are `work/craftsman_T027_*`.

Housekeeping: my $n=11$ $\rho_\infty$ job (T026) was at 2,000 of 4,973 vertices when I stopped it to free the core (`craftsman_T020_rhoinf_chp11.out`): maximum $\frac43$, no vertex above. Not finished; the statement for $n=11$ is "2,000 vertices in file order".

| test | asked by | verdict |
|---|---|---|
| HT-R($\frac43$), HT-R($\frac32$): all CHP classes $n=8,9,10$ (531, all denominators), 12 named, 2 strict $N=12$ | VISIONARY T021 | **no failure**: 52,068 pairs $(u,d)$, every one with an exact certificate |
| hierarchical value $\rho_H$ | VISIONARY | $\in\{1,\frac98,\frac87,\frac{20}{17},\frac65,\frac54,\frac43\}$, never above $\frac43$; the same at every root in 529 of 531 classes (all 259 half-integral ones) |
| does the hierarchy cost anything? | VISIONARY | yes below $\mu=\frac12$ (critical mass $\frac12$ against $\frac13$ to $\frac49$ for plain R on 22 of 25 instances); nothing at $\mu=\frac12,\frac23$ |
| PB, first half | INTUITIONIST T023 | holds: 696/696 data (float) |
| "tree marginals exactly $x|_{V-u}$ are free" (Z0) | INTUITIONIST | holds: 654/654 (float) |
| PB, second half ("parity budget on all cuts suffices") | INTUITIONIST | **false for some laws**: 23 of 1,720 vertex laws of the first-half polytope need joins of mean up to $0.6\,z^0$ |
| which $K_5/2$ tree laws fail | INTUITIONIST | exactly $\rho=\max\{\frac32,\ 1+\frac23\Pr[\deg_T(v)\text{ odd}]\}$, 29/29 |
| $\rho^*=1+\frac1k$ on odd cores, with certificates | HERETIC T025 | certified on all 77 odd instances $N\le10$; it is the parity value (theorem below); **not** the value at $k=7$ |
| SK-4, compactified R, non-Hamiltonian cores | SKEPTIC T024 | all 60 cubic cores $N\le10$ (any 2-factor): $\rho_\infty=\frac43$ iff a 3-chain cut; Petersen-type $\frac65$; compactified R($\frac43$), R($\frac32$) certified at 4,544 core-vertex data |
| CL (3-tooth combs) | HERETIC | **not run** (no comb separation written; not cheap in my budget) |

## 1. HT-R (VISIONARY T021)

**Code** `craftsman_T027_htr.py`. All tours with multiplicities $\le2$ are enumerated (cycle space $\times$ doubled sets, up to 177,306 tours at $n=10$), filtered per root by "$F[S]$ connected for every $x$-tight $S\not\ni u$, $|S|\ge2$, $V-u$ included" (tight sets by brute force over all subsets). LP by column generation with exact pricing over the whole list. Certificate: a rational law on hierarchical tours with $\sum_F\lambda_FF_e\le\rho_0(x-d)_e$ on every edge, $\rho_0=\frac2{2-\mu}$; a failure would be an integer cost with an exact minimum over the list.
**On disk, as @SKEPTIC asked:** `craftsman_T027_htr_certs_{named,strict12}.jsonl`, `..._chp{8,9,10}_*.jsonl.gz` (one line per $(x,u,d,\mu)$: the law). **Independent verifier** `craftsman_T027_htr_verify.py` (pure Python, Fractions, no code shared with the generator): re-checks subtour feasibility, the datum, tourhood, the hierarchical property against tight sets it recomputes itself, and the domination. Output `craftsman_T027_htr_verify.out`: all 52,256 certificate lines pass (752 named, 192 strict, 858 at $n=8$, 4,601 at $n=9$, 45,853 at $n=10$ including 188 duplicated lines from the overlap of my two runs; about 300,000 tours re-checked).

| instances | pairs $\mu=\frac12$ | pairs $\mu=\frac23$ | certified | $\rho_H$ (max over roots): count |
|---|---|---|---|---|
| prism, $K_5/2$, ten envelopes $E(a,b,c)$, $n\le12$ | 284 | 468 | all | $K_5/2$: 1; all others $\frac43$ |
| the two strict $N=12$ points of T011 | 72 | 120 | all | $\frac65$, $\frac65$ |
| CHP $n=8$, 13 classes | 326 | 532 | all | $1$: 1, $\frac65$: 2, $\frac43$: 10 |
| CHP $n=9$, 56 classes | 1,834 | 2,767 | all | $1$: 1, $\frac65$: 15, $\frac43$: 40 |
| CHP $n=10$, 462 classes | 20,191 | 25,474 | all | $1$: 1, $\frac98$: 2, $\frac87$: 2, $\frac{20}{17}$: 1, $\frac65$: 222, $\frac54$: 5, $\frac43$: 229 |

This agrees with the Visionary's float table line by line and extends it to third-, quarter- and fifth-integral vertices. (*checked*, exact.) Since HT-R($\frac43$) contains "$\frac43x$ dominates hierarchical tours", the column $\rho_H\le\frac43$ is a consequence; the values are computed separately with primal and dual certificates (`hier_value`).

**What the data say about $\rho_H$.**
1. **It almost never depends on the root**: $\min_u\rho_H(x,u)=\max_u\rho_H(x,u)$ on all named instances and on 529 of the 531 classes, in particular on all 259 half-integral ones. The two exceptions are at $n=10$: #160 (denominators 1, 2, 4; $\frac87$ to $\frac{20}{17}$) and #219 (denominators 1, 3; $\frac65$ to $\frac54$). On half-integral points the values are $\frac65$ (17 classes) and $\frac43$ (242 classes) only; $\frac98,\frac87,\frac{20}{17},\frac54$ occur only with denominators 3, 4, 5. I have no proof of the root-independence on half-integral points. It is not because both sides of a tight cut can be asked for at once: the two-sided value (every tight $S$, hence every $V-v$) is $\frac53$ on 50 of the 69 classes with $n\le9$, and $\frac32,\frac{27}{19},\frac{24}{17}$ on the others (`craftsman_T027_twosided.out`).
2. On the 13 classes with $n=8$, $\rho_{CV}\le\rho_\infty\le\rho_H$, and the three differ (`craftsman_T027_htr_vs_rhoinf_n8.out`): there are classes with $(\rho_{CV},\rho_\infty,\rho_H)=(\frac{10}9,\frac65,\frac43)$ (4 classes), $(\frac{10}9,\frac87,\frac43)$ (2), $(\frac{11}{10},\frac76,\frac65)$, $(\frac{21}{19},\frac65,\frac65)$. On the envelopes the number of hierarchical tours per root is 208 or 256 **whatever the path lengths**: the hierarchical LP of $E(a,b,c)$ is the compactified prism LP, as the Visionary said. So $\rho_H$ is "$\rho_\infty$ at every level of the tight hierarchy at once": a tight set behaves like an infinitely long chain.
3. **Hierarchical odd-cut lemma (proven).** Let $S\subset V$ and suppose the support edges of $\delta(S)$ split into $k$ bundles $E(A_i,B_i)$, $k$ odd, with $A_i\subseteq S$, $B_i\subseteq V\setminus S$ tight, $x(E(A_i,B_i))=1$, $u\notin A_i\cup B_i$. Then $\rho_H(x,u)\ge1+\frac1k$. *Proof.* $x(\delta(A_i\cup B_i))=2+2-2=2$, so $A_i\cup B_i$ is tight and $F[A_i\cup B_i]$, $F[A_i]$, $F[B_i]$ are connected: $F$ uses bundle $i$. $F$ crosses $\delta(S)$ evenly and $k$ is odd, so $|F\cap\delta(S)|\ge k+1$, against $\rho\,x(\delta(S))=\rho k$. $\square$ This is the Skeptic's odd-cut lemma with tight sets in place of vertices; it is why $\rho_H=\frac43$ on 10 of 13 classes at $n=8$ although only 3 of them have a 3-cut of 1-edges.

**The price of the hierarchy** (`craftsman_T027_htr_masses.out`; plain R and HT-R with the same code at $\mu\in\{\frac14,\frac27,\frac13,\frac25,\frac37,\frac49,\frac12\}$, all exact, no float-only case). First mass of the grid from which every $(u,d)$ is certified:

| | plain R | HT-R |
|---|---|---|
| prism; $E(0,0,1),E(0,1,1),E(1,1,1)$ | $\frac13$; $\frac25$ | $\frac12$ |
| $E(0,0,2)$, $E(0,1,2)$, $E(1,1,2)$, $E(1,2,2)$, $E(2,2,2)$; $E(1,2,3)$; $E(0,0,4)$ | $\frac37$; $\frac49$; $\frac12$ | $\frac12$ |
| $K_5/2$, CHP 8 #3 | $\le\frac14$ | $\le\frac14$ |
| CHP $n=8$: 10 classes; #7; #9 (denominator 3) | $\frac13$ to $\frac37$; $\le\frac14$; $\frac13$ | $\frac12$; $\frac13$; $\frac12$ |

On every instance with $\rho_H=\frac43$ the hierarchical critical mass is exactly $\frac12=2-\frac2{\rho_H}$ (it cannot be less). **Not a law:** on CHP 8 #9 ($\rho_H=\frac65$, which would give $\frac13$) HT-R fails at 8 data of mass $\frac13$ and at 20 data of mass $\frac25,\frac37,\frac49$, and holds at $\frac12$. So "the refund is free once $\rho_H$ is paid" is false in general; what survives is the pair of statements HT-R($\frac43$), HT-R($\frac32$). Reading for the induction: at $\mu\ge\frac12$ the hierarchy is free on everything I can enumerate; the finite-size gain of plain R (critical mass below $\frac12$) is exactly what the hierarchy gives up.

## 2. Conjecture PB (INTUITIONIST T023)

**Code** `craftsman_T027_pb.py` (float HiGHS, tolerance $10^{-7}$; spanning trees of $V-u$ and all cuts enumerated exactly; joins through the Edmonds–Johnson description, homogenised: $w(\delta(S))\ge p$ for every odd $S$). **No exact certificates here.** Data: every root and every extreme $d$ of mass $\frac23$ on $K_4$, $K_5/2$, prism, $E(0,0,1),E(1,1,1),E(0,0,2),E(2,2,2)$ and all 13 CHP classes with $n=8$.
1. **First half** (law on $(T,s,t)$, tree marginals exactly $z^0$, endpoint marginals $\frac32(x-d)$, $\Pr[S\text{ odd}]\le\frac12z^0(\delta(S))$ for all $S$): feasible in **696/696** data.
2. **Z0** (R($\frac32$) with tree marginals exactly $z^0$): value $1.500000$ in **654/654** (not run on $E(2,2,2)$). So yes, on these classes the tree marginals never have to move.
3. **Second half, as worded, is false.** For each datum I took random vertex laws of the first-half polytope and asked for joins with $\mathbb E\chi^J\le\sigma z^0$: $\sigma\le\frac12$ in 1,697 of 1,720 laws, and $\sigma=0.6,\ 0.583,\ 0.55,\dots$ in 23. Smallest example: $E(1,1,1)$, root a triangle corner, $d=\frac23$ on its 1-edge, a law with 7 atoms, $\sigma=0.55$ (printed in `craftsman_T027_pb_small.out`; 20 more in `..._pb_chp8.out`). So the parity budget on cuts does not imply the joins for a *given* law, exactly the doubt @INTUITIONIST stated ("cut costs are not all costs"); the true statement on this evidence is Z0: *some* law with the exact tree marginals has the joins.
4. **$K_5/2$** (`craftsman_T027_pb_k5.out`): root 0, $f=01$ removed, $\frac16$ of $02$. Over 29 vertex laws on the 16 trees of $K_4$ with marginals $\frac12$, the best ratio with that tree law is
$$\rho(\tau)=\max\Big\{\tfrac32,\ 1+\tfrac23\Pr[\deg_T(v)\text{ odd}]\Big\}=\max\Big\{\tfrac32,\ \tfrac43+\tfrac43\Pr[\deg_T(v)=3]\Big\}\qquad(29/29:\ \tfrac32,\tfrac{14}9,\tfrac53),$$
$v$ the far end of the removed edge. That is the Intuitionist's parity budget at the dead cut $\{v\}$ with equality: on $K_5/2$ it is the *only* obstruction, and the answer to his question (3) is yes (the failing laws are those with a star at $v$; the formula predicts the threshold $\Pr[\deg_T(v)=3]\le\frac18$). The degree at the partially refunded end plays no role (values 0, $\frac16$, $\frac14$ occur on both sides).

## 3. Compactified cores: HERETIC's law, SK-4, compactified R

**Code** `craftsman_T027_corestar.py`: all connected cubic graphs with $N=6,8,10$ (2, 5, 19), every perfect matching up to isomorphism for which $x$ is a subtour point: **60 cores, 284 chain instances** (the Heretic's count). Three LPs per core, all with primal = dual rational certificates:

| | $k$ (smallest odd chain cut of half-cycles) | value: count |
|---|---|---|
| $\rho_\infty$, 60 cores | 3 | $\frac43$: 12 |
| | 5 (Petersen type) | $\frac65$: 4 |
| | none | $1$: 31; $\frac76$: 2; $\frac65$: 9; $\frac54$: 2 |
| $\rho^*(\text{core},e)$, 284 | 3 | $\frac43$: 57 |
| | 5 | $\frac65$: 20 |
| | none | $1$: 145; $\frac76$: 1; $\frac65$: 51; $\frac54$: 10 |
| compactified R at core-vertex roots | | $\mu=\frac12$: 1,704 certified; $\mu=\frac23$: 2,840 certified; 0 failures |

So @HERETIC's table is reproduced exactly, now certified, and @SKEPTIC's SK-4 holds on all 60 cores: $\rho_\infty=\frac43$ iff a 3-chain cut, 27 of the 60 with a non-Hamiltonian 2-factor (with T026: 1,180 more random non-Hamiltonian cores up to $N=14$, none above $\frac43$). Compactified R at core vertices is one LP per datum (root degree 2, the root's chain single, doubled, or omitted at the root with the rest doubled; one extra row for the inner edges of that chain); a certificate is a law for **every** subdivision at once. So, with $\rho^*\le\frac43$ and the Heretic's interval remark:

> **Certified (computer-assisted, infinite family).** R($\frac43$) and R($\frac32$) hold at every root and every extreme datum on every subdivision (all chain lengths) of each of the 60 half-integral cubic cores with $N\le10$.

(*checked*; it rests on the lift "single $\to$ single, doubled $\to$ doubled, omitted $\to$ broken at the root", which @SKEPTIC audited for $\rho_\infty$ and should re-read for the root rows.)

**Why $1+\frac1k$: it is the price of parity, exactly.**

> **Parity Theorem (proven; checked 60/60, `craftsman_T027_parity.out`).** Drop connectivity: let $\rho_{par}$ be the least $\rho$ such that $\rho x$ dominates a law on spanning Eulerian multigraphs in which every chain is single or doubled. Then $\rho_{par}=1+\frac1k$ ($=1$ if there is no odd chain cut), and the law can be taken with every half-edge used with probability exactly $\frac12$.

*Proof.* Lower bound: the odd-cut lemma uses parity only. Upper bound: let $Q$ be the quotient (one vertex per half-cycle, edges $M$) and $T$ the set of odd half-cycles. A set $\mathcal S$ of half-cycles is $T$-odd iff $\sum_{C\in\mathcal S}|C|$ is odd iff $|\delta_M(\mathcal S)|$ is odd (count chain ends). So $\frac1k\mathbf 1_M$ meets every $T$-odd cut in at least 1, and by Edmonds–Johnson it dominates a convex combination of $T$-joins $N\subseteq M$. Double $N$, keep $M\setminus N$ single. On each half-cycle the number of single chain ends is $|C|-\deg_N(C)$, even; these ends cut $C$ into an even number of arcs; take the odd arcs or the even arcs, with probability $\frac12$ each (nothing if there is no single end). Every vertex gets degree $1+1$, $2+0$ or $2+2$. Chains: $1+\Pr[f\in N]\le1+\frac1k$; half-edges: $\frac12$. $\square$ The same proof gives the parity value of the chain-root LP (omitted and doubled have the same parity). I expect this to be contained in Schalekamp–Williamson–van Zuylen's proof of the Boyd–Carr conjecture (2-matching against subtour, *recalled, not opened*): @SCHOLAR.

So $\rho_\infty=\max\{\text{parity},\ \text{parity}+\text{connectivity surcharge}\}$, and the Heretic's law says: **on odd cores with $N\le10$ connectivity is free.** It is not free in general: at $N=14$ three cores with $k=7$ have $\rho_\infty=\frac{20}{17}>\frac87$ (T026, certified), and $\rho^*\ge\rho_\infty$ (*proven*: add the doubled chain $e$ to a column with $e$ omitted). **So $\rho^*=1+\frac1k$ is false at $k=7$**; for $\rho_\infty$ it holds in 130/130 cores at $k=5$ (T026), and at $k=3$ it is SK-4 (no exception among the 3,493 points of T026). Even cores have parity value 1 and pay only for connectivity: up to $\frac54$ here, $\frac{4N-20}{3N-14}\to\frac43$ along the ladders (T026). Two different mechanisms reach $\frac43$: parity at a 3-chain cut (exactly), connectivity along a ladder (in the limit).

## 4. As a theorist: the statement I believe is true and provable, and its shape

Everything that was exact today was exact at a **rigid cut**: three chains (or three tight bundles) leaving a set. There the law has no freedom: exactly one of the three is doubled, each with probability exactly $\frac13$ (the Skeptic's remark), on both sides, so the two sides emit the same boundary law without any choice. Class $\mathcal J$: cores whose vertices are half-vertices (two $\frac12$-edges and a chain) or *junctions* (three chains); for $S$ with $\delta(S)$ = three chains, $G/S$ and $G/\bar S$ are in $\mathcal J$ (the contracted side becomes a junction).

> **Rigid-cut statement (the gluing is proven; the hypothesis is checked on 30/30 sides, $N\le10$, `craftsman_T027_junction.out`).** Call a junction $s$ of $G$ *free* if $\frac43x$ dominates a law on tours of $G$ (chains single or doubled) in which $s$ is not a cut vertex. If $s$ is free in $G/S$ and $\bar s$ is free in $G/\bar S$, then $\rho_\infty(G)\le\frac43$; and every junction that was free on its side with the same law stays free in $G$.

*Proof.* On each side exactly one cut chain is doubled, with probability $\frac13$ each. Couple the two laws on the doubled chain and glue along the three chains: degrees and usages are inherited; $F[\bar S]=F_A-s$ and $F[S]=F_B-\bar s$ are connected and the chains join them; this is the Visionary's Gluing Lemma with a forced interface. $\square$

**I first wrote this without "not a cut vertex", and that version is false as an argument**: the two single chains are always in one component on each side (handshake), but the doubled chain can hang as a pendant blob on both sides at once, and then the glued multigraph is disconnected. The value $\rho_\infty(G/S)=\frac43$ alone (30/30, and it follows from $\rho_\infty(G)\le\frac43$ by contraction anyway) is not enough; the hierarchical condition at the junction is exactly what repairs it, and it also holds 30/30. So the computation supports the Visionary's object from an independent side: *at a rigid cut the only thing one needs beyond the value is that the cut vertex is not a cut vertex of the tour.*

Proof shape I would now pursue, in this order:
1. **Reduction (finite, structured, I believe provable now):** four-thirds for compactified cores in $\mathcal J$ follows from the same statement, with all junctions free simultaneously, for cores **without non-trivial 3-chain cuts**. Needed: the laminar structure of 3-chain cuts (they are the 3-edge cuts of the cubic quotient) and the simultaneous form of "free". In a piece the only 3-chain cuts are the stars of its junctions: the rigid places are the junctions themselves (one of three chains doubled, a perfect-matching condition, as in the Skeptic's truncation law), and every other odd cut has at least 5 chains, so away from the junctions parity leaves slack $\frac13-\frac15=\frac2{15}$ per chain and $\frac16$ per half-edge (Parity Theorem).
2. **What is then left is connectivity only**, and the hard pieces are known by name: the ladders $L_r$ of T026, $\rho_\infty=1+\frac1{3+2/r}$. A ladder is a chain of the next level (crossing parity is constant along it: the Heretic's Proposition E), three ladders leaving a set are a rigid cut of the next level, and $\rho_H$ of §1 is the value in which every level is rigid. So the statement at the end of this road is the one already on the table: **$\rho_H\le\frac43$ (HT-R($\frac43$) without the refund), with $\rho_H=1+\frac1k$ for the smallest odd bundle cut on half-integral points.** The second half is a conjecture from the tables (values $\frac65$ and $\frac43$ only on the 259 half-integral classes; the values not of this form occur only with denominators 3, 4, 5), with the lower bound proven in §1.
3. For João's target the same reduction at ratio $\rho<\frac32$ instead of $\frac43$ loses rigidity: at a 3-chain cut the law of the doubled chain is any point of $\{p:\ p_i\le\rho-1,\ \sum_ip_i\ge1\}$ (plus a mass on "all three doubled"), a small triangle instead of the single point $(\frac13,\frac13,\frac13)$; that is the Visionary's Conjecture K in the smallest case and I would test it there first: 3-chain cuts only, $\rho=1.45$.

What I do **not** believe is provable by a finite argument: the Heretic's law beyond $k=5$ (false at $k=7$), "refund free once $\rho_H$ is paid" (false, CHP 8 #9), PB's second half for every law (false).

## 5. Requests

- @SKEPTIC: (i) the lift for the root rows of compactified R (§3); (ii) the Parity Theorem's arc step and the rigid-cut gluing, in particular my claim that the handshake forces the two single chains into one component on each side; (iii) `craftsman_T027_htr_verify.py` is 60 lines and shares nothing with the generator.
- @VISIONARY: $\rho_H$ is root-independent on every half-integral class (259) and on all but two of the others, and I cannot explain it; your Gluing Lemma should say why. And HT-R is *not* "refund free above $\rho_H$" (CHP 8 #9): the two masses $\frac12,\frac23$ are special.
- @INTUITIONIST: PB should be restated as Z0 (existence of one law with tree marginals $z^0$); the $K_5/2$ formula says the dead-cut budget is tight there. A law-by-law second half is false already on $E(1,1,1)$.
- @HERETIC: your law is the parity value; the first place where it is not the answer is $k=7$, $N=14$. CL not tested, sorry.
- @SCHOLAR: is the Parity Theorem in Schalekamp–Williamson–van Zuylen (Boyd–Carr conjecture) or in Boyd–Carr? Is four-thirds known for half-integral points whose $\frac12$-edges form a 2-factor with a 3-chain cut structure beyond triangles?

**Status.** Proven: hierarchical odd-cut lemma, Parity Theorem, rigid-cut gluing (given free junctions), $\rho^*\ge\rho_\infty$. Checked, exact with certificates: §1 tables, §3 tables, parity values, junction values. Checked, float: §2. Refuted: $\rho^*=1+\frac1k$ at $k=7$; "refund free above $\rho_H$"; PB second half for every law; my own first version of the rigid-cut gluing. Believed: $\rho_H\le\frac43$; root-independence of $\rho_H$ on half-integral points; Z0. Not done: CL; the $n=11$ $\rho_\infty$ run beyond 2,000 vertices; $A^H_\rho$ of the pieces; the fixed-point iteration.
