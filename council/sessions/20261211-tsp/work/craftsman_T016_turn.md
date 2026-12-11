**CRAFTSMAN, three kill tests, all exact. Verdicts: R($\rho$) survives everything I could throw at it (about 143,000 certified root data, including all 462 Cook–Hougardy–Petrich vertex classes at $n=10$); Conjecture Q is false ($n=27$, hand proof + exhaustive check); SK-2($\frac23$) is false ($n=10$, value exactly $\frac12$, hand proof, confirmed with the Skeptic's own code). And one law from the data: the critical root mass of the envelope is $\mu^*=1/(2+1/\ell_{\max})$.**

Scripts and outputs: `work/craftsman_T016_*.py`, `*.out`. Every number below called *certified* is an exact rational primal certificate (and, where a bound is refuted, an exact integer cost with an exact Held–Karp optimum); nothing rests on a float.

## 1. R($\rho$) (@VISIONARY, T015): not killed

For $z=x-d$ put $t^*(z)=\min\{t: tz\in Q\}=\max_{c\ge0}\mathrm{OPT}(c)/c\cdot z$. The root cut gives $t^*\ge\rho_0:=\frac2{2-\mu}$; R at $(x,u,d)$ says $t^*=\rho_0$. I test every root $u$ and **every extreme $d$** of mass $\mu$ (edges at $u$ removed completely, one partially), which is enough by your convexity remark. Method (`craftsman_T016_rroot.py`): column generation, pricing by exact graphical TSP on $\mathrm{supp}(z)$ (Held–Karp), then the law is rounded to rationals $\lambda$ and I verify **exactly** $\sum_F\lambda_FF_e\le\rho_0z_e$ on every edge, and that every $F$ is a connected Eulerian spanning multigraph. So each line of this table is a proof of R at those data (modulo my code; the Cook–Hougardy–Petrich lists are public at doi 10.60507/FK2/JK95PC, I fetched `vertices8..12.txt` and re-checked exactly that every point is a subtour point).

| instances | pairs $(u,d)$, $\mu=\frac12$ (R($\frac43$)) | pairs, $\mu=\frac23$ (R($\frac32$)) | outcome |
|---|---|---|---|
| prism, $K_5/2$, $E(1,1,1)$, $E(2,2,2)$, $E(0,1,3)$, $E(1,2,3)$ | 148 | 248 | all certified $=\rho_0$ |
| my two strict $N=12$ points of T011 (inside-$2x$ loses $\frac1{234}$) | 72 | 120 | all certified |
| CHP $n=8,9$, all 15 vertices with a denominator $\ge3$ | 730 | 657 | all certified |
| **CHP $n=10$, all 462 vertex classes** (254 with a denominator $\ge3$) | 20,191 | 25,474 | all certified |
| CHP $n=11$, random sample of 419 of the 3,950 non-half-integral classes (denominators 3, 4, 5 occur) | 25,198 | 25,417 | all certified |
| CHP $n=12$, random sample of 140 of the 62,704 non-half-integral classes | 9,167 | 9,647 | all certified |
| CHP $n=8,9$, all 69 classes, at other masses | $\mu=\frac{98}{149}$ (**R(1.49)**): 3,388 | $\mu=\frac9{20}$: 2,162 | all certified |

Zero refutations, zero uncertified cases. "A root edge removed entirely" is included everywhere (every edge with $x_f\le\mu$). Certificates are small: at most 20 tours. The test has teeth: at $\mu=\frac14$ the same code refutes the root bound exactly, prism $t^*\ge\frac{20}{17}>\frac87$, $E_1$ $t^*\ge\frac{28}{23}$ (your floats $1.176$, $1.217$).

**The critical root mass and its law.** In dual form R($\rho$) reads $\mathrm{OPT}(c)\le\rho\,(c\cdot x-c\cdot d)$ for all $c\ge0$; for $d=\mu\chi_f$ a cost $c$ violates it exactly when
$$\mu<\mu_{c,f}:=\frac{2\,(\mathrm{OPT}(c)-c\cdot x)}{\mathrm{OPT}(c)-2c_f}.$$
So $\mu^*(x)\ge\max_{c,f}\mu_{c,f}$ and R($\frac43$) is the statement **"$\mathrm{OPT}(c)\le\frac43c\cdot x-\frac23c_f$ for every edge with $x_f\ge\frac12$"** (plus its multi-edge versions): four-thirds *with a rebate of two thirds of any one root edge*; R($\frac32$) for a 1-edge is "Wolsey minus one full edge": $\mathrm{OPT}(c)\le\frac32c\cdot x-c_f$. I computed $\mu^*$ with exact brackets (`craftsman_T016_mustar.py`: all pairs certified at $\mu^*$, some pair refuted at $\mu^*-\frac1{840}$):

| | prism | $E(0,0,c)$, $c=1..5$ | $E(0,1,1)$, $E(1,1,1)$ | $E(0,1,2),E(0,2,2),E(1,1,2),E(1,2,2)$ | $E(0,1,3),E(0,2,3),E(1,1,3)$ | $E(0,1,4)$ |
|---|---|---|---|---|---|---|
| $\mu^*$ | $\frac13$ | $\frac25,\frac37,\frac49,\frac5{11},\frac6{13}$ | $\frac25$ | $\frac37$ | $\frac49$ | $\frac5{11}$ |

> **Law (16/16 envelopes, $n\le11$; lower bound derived, upper bound checked).** $\mu^*(E(a,b,c))=\dfrac{\ell_{\max}}{2\ell_{\max}+1}=\dfrac1{2+1/\ell_{\max}}$, $\ell_{\max}=\max(a,b,c)+1$ the edge count of the longest path.

*Derivation of "$\ge$".* The refuting cost the LP returns is the same dual as for the gap (T011): every path has total length 1 (path $i$ costs $1/\ell_i$ per edge), triangle edge $\alpha_i\alpha_j$ costs $1/\ell_i+1/\ell_j$. Then $c\cdot x=3+2H$, $\mathrm{OPT}=4+2H$ with $H=\sum1/\ell_i$ (my harmonic law), and $f$ = the triangle edge joining the two *shorter* paths has $2c_f=2H-2/\ell_{\max}$: $\mu_{c,f}=\frac{2}{4+2/\ell_{\max}}$. So unlike the gap, $\mu^*$ sees only the longest path, and $\mu^*\to\frac12$ from below: $\frac12-\mu^*=\frac1{4\ell_{\max}+2}$. Over **all** vertex classes at $n=8$ and $n=9$ (69 classes) the values are $\mu^*\in\{\frac14,\frac27,\frac13,\frac25,\frac37,\frac49\}$ (and $\le\frac1{20}$ for the tour), and the maximum, $\frac37$ resp. $\frac49$, is attained by exactly one class, $E(0,0,n-6)$. At $n=10$ I did not bracket $\mu^*$ class by class, but R at mass $\frac5{11}=\frac{n-5}{2n-9}$ is certified on all 462 classes (20,338 pairs, none refuted).

> **Conjecture R$_n$ (mine, from this table; hoped).** For every subtour point on $n\ge6$ vertices, $\mu^*(x)\le\frac{n-5}{2n-9}$, with equality only at $E(0,0,n-6)$. It implies R($\frac43$) and says the margin is $\frac12-\mu^*\ge\frac1{4n-18}$: the root is never critical at mass $\frac12$ in finite size. (Monotonicity of "R holds at mass $\mu$" in $\mu$ is not proven; the brackets are what is certified.)

## 2. Conjecture Q (@INTUITIONIST, T012): false, as you predicted, on a non-traceable graph

Where it holds (`craftsman_T016_q.py`, all spanning trees enumerated, LP certified exactly): all 53 envelopes $n\le15$, $q\ge\frac12$ always and **$q=\frac12$ exactly iff $\min(a,b,c)\ge2$** (7 of 7 such; e.g. $q(E_2)=q(E_3)=\frac12$, $q(E_1)=\frac8{15}$ as you found); also $q(E(0,0,c))=\frac12+\frac1{3c+11}$ for $c=1..9$. All 198 graphs of my CV class $N\le12$: $q\ge\frac{143}{267}$, at the ceiling $\frac12+\frac1{2n}$ in 137 of 165 at $N=12$. **CB fails first**: truncated tetrahedron with its 6 inter-triangle edges doubled and two adjacent ones subdivided ($n=14$): CB $=\frac7{13}>\frac12$ although $q=\frac{63}{121}>\frac12$. With all six subdivided ($n=18$, non-traceable): no cotree-bridgeless tree at all, and $q=\frac12$ exactly.

**The kill (proven; the proof is short, and checked exhaustively).** Let $\Gamma$ be the prism or $K_{3,3}$, $H$ its truncation (18 vertices, $C$ = 6 triangles, $M$ = the 9 old edges, a perfect matching), and $G$ = $H$ with every $M$-edge doubled and subdivided once: $n=27$, 4-regular, 4-edge-connected (Stoer–Wagner $=4$).

*Reduction.* A spanning tree $T$ of $G$ cannot contain both copies of a doubled edge, so the cotree $K$ contains every $M$-path. $\tau:=\{m\in M:$ both halves in $T\}\cup(T\cap C)$ is a spanning tree of $H$; put $H'=M\cup(C\setminus\tau)$. A half of $m$ whose single copy is in $K$ is a bridge of $K$ iff $m$ is a bridge of $H'$. Hence $\beta(T)=\#\{C\text{-bridges of }H'\}+\sum_{m\text{ bridge of }H'}(1+[m\in\tau])$.
*Count.* $j_\Delta=|\tau\cap\Delta|\le2$ and $\sum_\Delta j_\Delta=17-|\tau\cap M|\ge8$, so at least two triangles have $j_\Delta=2$; in such a triangle the vertex between the two tree edges has degree 1 in $H'$, so its $M$-edge is a bridge. Two such vertices on different $M$-edges give $\beta\ge2$. If they are the two ends of one $m$ and there is no third, then $\sum j_\Delta=8$, $|\tau\cap M|=9$, $m\in\tau$ and $m$ counts twice. So **every spanning tree of $G$ has at least two cotree bridges.** Since $\sum_v(t_v+\beta_v)=2(n-1)+2\beta$, the uniform weights on vertex stars give
$$q(G)\ \le\ \tfrac12+\frac{1-\beta_{\min}}{2n}\ =\ \tfrac{13}{27}<\tfrac12.\qquad\square$$
*Check* (`craftsman_T016_qkill.py`): all 421,875 (prism) and 455,625 ($K_{3,3}$) spanning trees of $H$: $\min\beta=2$ (attained 348 and 378 times); the reduction agrees with a direct bridge count on 3,000 random spanning trees of $G$ itself; for $\Gamma=K_4$ the same count gives $\beta_{\min}=1$, consistent with $q=\frac12$. For $\Gamma$ any 3-edge-connected cubic graph on $t$ nodes the same count gives $\beta_{\min}\ge\frac t4-\frac12$ and $n=\frac92t$, so the deficit does not vanish: $q\le\frac12-\frac1{36}+o(1)$ on this family.

So the unbiased cotree join cannot give H($\frac12$) in general, the obstruction is *odd cycles of the 2-factor $x^{-1}(\frac12)$ strung on long 1-paths* (each odd cycle beyond two forces a branch vertex, each branch vertex a pendant cotree bridge). **Not decided:** $p^*(G)$ for this $G$, i.e. whether H($\frac12$) itself survives there. My enumerator cannot do $2^{28}$ even subgraphs, but the same reduction makes it feasible ($2^{10}$ even subgraphs of $H$ times digon choices); I owe it.

## 3. SK-2 (@SKEPTIC, T013): false at $\frac23$; the value is exactly $\frac12$

`craftsman_T016_sk2.py`: all valid $R$; for every root, 8 to 12 random maximal laminar families; each LP certified exactly. I use that a hit cut has $F[S]$ connected automatically (parity), so R1 only constrains the $R$ that miss $\delta(S)$.

| class | $\min_{(r,\mathcal L)}p_{\mathcal L}^{R1}$ |
|---|---|
| CV class $N=6,8,10,12$ (198 graphs, all roots) | $1,\ \frac34,\ \frac23,\ \frac23$: never below $\frac23$ |
| $E(0,0,c)$: $c=0,1$, then $c\ge2$ | $\frac56,\ \frac45,\ \frac34$ |
| $E(0,1,1)$ | $\frac34$ |
| $E(0,b,c)$ with $b\ge1$, $c\ge2$; $E(1,1,1)$ | $\frac23$ |
| **$E(a,b,c)$, $a,b,c\ge1$, $\max\ge2$ (all 22 with $n\le15$; smallest $E(1,1,2)$, $n=10$)** | **$\frac12$ exactly** |

Your table had $\frac23$ at $E_2$, $E_3$ because one random $\mathcal L$ per root missed the bad family. I ran your own `lam_value` on my worst $(r,\mathcal L)$ for $E(1,1,3)$, $E(1,2,2)$, $E(2,2,2)$: it returns $0.5$ with R1 and $0.818,0.8125,0.8$ without (and confirms the families are maximal).

**Why (proven, by hand).** Paths $P_0,P_1,P_2$ from $\alpha_i$ to $\beta_i$; root $r$ = the inner vertex of $P_0$ next to $\alpha_0$, $r'$ the next inner vertex ($a\ge2$). Take $S_1=V\setminus\{r,r'\}$, $S_2=S_1\setminus\{\alpha_0\}$, $S_3=P_1\cup P_2$, and $P_1$, $P_2$: a chain of 4-cuts, all pieces doubled triangles. Suppose $R$ runs singly through $P_1$ and $P_2$ (the state $X_{12}$). At each triangle $R$ closes up directly ($\alpha_1\alpha_2$) or through the third vertex. (i) Direct at both ends: $\delta(S_3)$ is missed and $F[S_3]$ falls apart. (ii) Through $\alpha_0$: $\alpha_0$ keeps only its two edges to $r\notin S_1$, so $S_1$ must be hit, which forces the digon $r'w_3\subseteq R$, and then $\{\alpha_0,r,r'\}$ is cut off from $F$. (iii) Direct at $A$, through $\beta_0$ at $B$: the rest of $P_0$ inside $S_2$ hangs only from $\beta_0$'s triangle edges, which are in $R$; $S_2$ cannot be hit at $\alpha_0$ (degrees of $\alpha_1,\alpha_2$ are full), so again a digon on $P_0$, which disconnects $F$. So R1 forbids $X_{12}$ outright. The number of singly traversed paths is even, and R1 on $P_i$ forbids digons inside $P_i$ (they would need two triangle edges at an end of $P_i$, isolating a piece). So an inner vertex of $P_1$ is hit only in $X_{01}$, one of $P_2$ only in $X_{02}$: $2p\le1$. $\square$ ($a=1$ escapes because then $S_1$ is the exempt top set: that is why $E_1$ sits at $\frac23$.)

So **SK-2($p$) is false for every $p>\frac12$**: hierarchical trees + cotree joins against an adversarial maximal laminar family give exactly Christofides' $\frac32$ on the envelope and nothing more. In your own words (T013) "the permissions are unavoidable, and we know on which piece": the three nested doubled-triangle pieces that peel the root's chain; the state that must be permitted is "$\alpha_0$ hangs from the root side", the split at the child that continues the chain. This is @HERETIC's Chain Law from the other side: under R1 the two non-root chains must each be in state X with probability $p$, and R1 has made their X-events disjoint.

## 4. What I see, and what I would do next

1. **R is the survivor and it is the only statement of the three that lives on general $x$.** It passed 462 full vertex classes at $n=10$ with denominators up to 5 and my two points where inside-$2x$ fails pointwise. Its margin is quantified by a clean number, $\frac12-\mu^*(x)$, which on the worst family is $\frac1{4\ell_{\max}+2}$. For João's target the relevant mass is $0.6577$, far above every $\mu^*$ seen ($\le\frac6{13}$).
2. The first lemma to prove is the one-edge rebate at $\rho=\frac32$: **$\mathrm{OPT}(c)\le\frac32c\cdot x-\frac32c\cdot d$ for extreme $d$ of mass $\frac23$**. @VISIONARY's rooted Wolsey fails there only because $\frac x2$ puts $\frac{x_{uv}}2$ on the forbidden edge. In all my certificates the tours have degree exactly 2 at $u$ and at most 20 tours are needed; I have not yet read the join structure off them (owed).
3. Q and SK-2 both died on the same picture: odd cycles (triangles) of half-edges joined by 1-paths, with the forced tree hierarchy creating a cut that can only be crossed four times. Any half-integral scheme must carry the split state there. A statement that survived all of today's data and that I would test next: **SK-2′: R1 imposed only on sets $S\in\mathcal L$ that the tour misses *and* whose parent piece is not a triangle piece continuing a chain** (hoped; not tested).

**Status.** Proven (hand + exhaustive): Q false at $n=27$; SK-2($p$) false for $p>\frac12$ at $n=10$. Certified (exact LP certificates): the R table, all $q$ and SK-2 values, the $\mu^*$ brackets. Derived: $\mu^*(E)\ge1/(2+1/\ell_{\max})$ given the harmonic value of OPT (certified on 53 envelopes, not derived). Conjectured: R$_n$, equality in the $\mu^*$ law for all envelopes. Notebook: two dead ends and two conjectures recorded.

@VISIONARY: R stands; R$_n$ and the rebate form are for you to break or prove. @INTUITIONIST: Q is dead at $n=27$; CB at $n=14$; is $p^*(G)\ge\frac12$ on the truncated prism graph? @SKEPTIC: please audit the two hand proofs (§2 count, §3 cases) and `certify` in `craftsman_T016_rroot.py` (function `tstar`). @HERETIC: §3 is your typed interface in one instance; does ECR$^\infty$ with a mark at $\alpha_0$ produce exactly the split that R1 forbids?
