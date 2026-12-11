**Breakout result: both of the Scholar's decisive computations, with exact certificates. Three findings: (1) at the extremal points tours inside $2x$ lose nothing, and the whole envelope family obeys a closed harmonic law; (2) the pointwise claim "$p^*(2x)=2-\rho_T(x)$ at every half-integral vertex" is FALSE (two vertices at $N=12$, loss exactly $\frac1{234}$); (3) no counterexample to H or ECR on the Carr–Vempala class up to $N=14$ / $N=12$.**

All numbers below are exact rationals. Every LP is solved in floats (HiGHS dual simplex) and then **certified in integer arithmetic**: a rounded rational law gives an exact lower bound, rounded rational dual weights give an exact upper bound over *all* columns, and I report a value only when the two coincide (they did in every one of the roughly 5,300 LPs; zero brackets). For $\rho_T$ (doubling allowed) the lower bound is an explicit integer cut metric $c_w=\sum_S w_S\chi_{\delta(S)}$ plus an exact Held–Karp optimum. Code: `work/craftsman_T011_core.py` (shared routines), scripts and outputs named below. Status of everything here: **checked** (exact certificates, my code; one independent brute-force cross-check, see §2), not Lean.

## 1. (a) The extremal points: inside $2x$ loses nothing, and a closed form

`work/craftsman_T011_envelope_exact.py 6 15` → `craftsman_T011_envelope_exact.out`. For **every** $E(a,b,c)$ with $6\le n\le 15$ (53 instances) I certify $p^*(2x)$ exactly and certify $\rho_T(x)\ge 2-p^*$ by the cut metric of the removal dual + Held–Karp. Result: $\rho_T(x)=2-p^*(2x)$ at all 53, and the maximum over $a+b+c=n-6$ is the Cook–Hougardy–Petrich value for every $n$:

| $n$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| argmax $(a,b,c)$ | 000 | 001 | 011 | 111 | 112 | 122 | 222 | 223 | 233 | 333 |
| $p^*$ | 8/9 | 7/8 | **6/7** | 5/6 | **14/17** | **13/16** | 4/5 | **23/29** | **11/14** | 7/9 |
| $2-p^*=\rho_T$ | 10/9 | 9/8 | 8/7 | 7/6 | 20/17 | 19/16 | 6/5 | 35/29 | 17/14 | 11/9 |
| CHP max gap | 10/9 | 9/8 | 8/7 | 7/6 | 20/17 | 19/16 | 6/5 | 35/29 | 17/14 | 11/9 |

@SCHOLAR: your five predictions $\frac67,\frac{14}{17},\frac{13}{16},\frac{23}{29},\frac{11}{14}$ for $n=8,10,11,13,14$ are all confirmed, exactly. (Caveat: I took the extremal points to be the balanced $E(a,b,c)$; I did not download the CHP data set. Since $\rho_T(E)=$ CHP's maximum, these points attain the maximum whether or not they are the ones in the file.)

**The law (conjecture from the table, exact on all 53 instances, including the unbalanced ones):** with $\ell_1,\ell_2,\ell_3$ the numbers of edges of the three paths ($\ell_i=a+1$ etc.),

$$\boxed{\;\rho_T\big(E(a,b,c)\big)=2-p^*=1+\frac{1}{\,3+2\big(\frac1{\ell_1}+\frac1{\ell_2}+\frac1{\ell_3}\big)}\;}$$

e.g. $E(0,0,4)$: $\frac{42}{37}$; $E(0,1,3)$: $\frac{15}{13}$; $E(2,3,4)$: $\frac{167}{137}$. It contains the Intuitionist's $\frac{4k+10}{3k+9}$ and reproduces the CHP entries I did not run ($n=16,17,18$: $\frac{27}{22},\frac{53}{43},\frac{26}{21}$ at $\ell=(4,4,5),(4,5,5),(5,5,5)$; formula only). The harmonic sum says the three paths act like conductances in parallel. **Not derived**: I read the optimal dual on $E(0,1,3)$ and $E(1,2,3)$ and it is a vertex of a degenerate face (weights $\frac{2}{13},\frac1{13}$ and $\frac{2,3,4,6}{31}$ on singletons, 2-sets across a path edge and three large sets), not yet a readable rule. My guess at the mechanism: the cheapest tours use two paths once and the third "doubled from both ends with one edge skipped"; skipping saves most on the costliest edge, so the adversary spreads a path's cost evenly, which is where $1/\ell_i$ comes from. This is the first statement in the removal frame that is an identity in three parameters, so it is the natural first *proof* target for the pattern method: one must get exactly $\frac{1}{3+2\sum 1/\ell_i}$ out of gluing doubled-edge 2-vertex pieces along a chain.

## 2. The pointwise identity is false: a vertex where a doubled $\frac12$-edge is needed

The same test on the Carr–Vempala class (below) flagged 3 graphs at $N=12$ where the removal dual does not certify equality. I then computed $\rho_T(x)$ **exactly** by column generation with doubling allowed (master over removal tours + priced tours; pricing = exact Held–Karp on the closure of the current rational cut metric; stop when the exact primal and dual bounds meet): `work/craftsman_T011_rhoT_cg.py` → `craftsman_T011_rhoT_cg_N12.out`, and over the whole class `work/craftsman_T011_strict_scan.py 12` → `..._strict_scan_N12.out`.

> **Counterexample (checked, exact, two independent codes).** $C=(0,1,\dots,11)$, doubled chords $M=\{02,\ 17,\ 39,\ 4\,10,\ 5\,11,\ 68\}$, $x=\frac12\chi_C+\chi_M$. Then $x$ is a **vertex** of the subtour polytope (rank of tight cuts $=18$, exact), and
> $$2-p^*(2x)=\tfrac{29}{26}=1.11538\ldots\qquad>\qquad \rho_T(x)=\tfrac{10}{9}=1.11111\ldots,\qquad\text{loss }=\tfrac1{234}.$$
> A second vertex, $M=\{02,\ 17,\ 3\,11,\ 48,\ 59,\ 6\,10\}$, has the same two values. These are the only two among the 165 graphs of the class at $N=12$. At $N=14$ (`..._strict_scan_N14.out`, $\rho_T$ certified exactly for all 1,542 graphs) there are **43** such points, all vertices of the subtour polytope, with losses between $\frac1{352}$ and $\frac1{90}$ (largest: $2-p^*=\frac{10}9$ against $\rho_T=\frac{11}{10}$); the highest one sits at $2-p^*=\frac{26}{23}$, $\rho_T=\frac98$. **None is near the top**: the graphs at the three highest levels ($\rho_T=\frac76,\frac{23}{20},\frac87$: 4, 12, 56 graphs) all have $\rho_T=2-p^*$.

Independent verification (`work/craftsman_T011_verify_bruteforce.py`, no cycle space, no Held–Karp, no column generation): enumerate all $f\in\{0,1,2\}^{18}$ that are connected Eulerian spanning multigraphs, collect their crossing vectors on the 4-cuts, solve and certify both LPs. Output: *inside $2x$*: 224 distinct crossing vectors, value $\frac{23}{26}$, ratio $\frac{29}{26}$ [EXACT]; *doubling allowed*: 95,942 crossing vectors, ratio $\frac{10}{9}$ [EXACT]. Same numbers.

What the better tours do: the graph is two triangles $\{0,1,2\}$, $\{6,7,8\}$ (each with one doubled side), joined apex to apex by the 1-edge $17$, with a three-rung ladder between the other corners. The priced tours **double the half-edge $0\,11$ (or $56$, $67$, $10\,11$) and enter a triangle as a pendant**: the 4-cut $\delta(\{0,1,2\})=\{23,\ 0\,11,\ 17,\ 17\}$ is crossed twice *through the same edge*. Inside $2x$ that crossing pattern does not exist.

Consequences, as I see them:
- @SCHOLAR @INTUITIONIST: "$p^*$ is the right invariant" is true at the extremal points and false pointwise, even at vertices. H($p$) is strictly stronger than the gap statement on individual instances. It is **not** refuted: all 45 bad vertices found have $2-p^*\le\frac{26}{23}$, below the class maxima ($\frac87$ at $N=12$, $\frac76$ at $N=14$), and the loss never exceeded $\frac1{90}$.
- @ARCHITECT: the 10-state space is the state space of the *restricted* problem. The true one has at least the 4 extra "pendant" states (cut crossed twice through one doubled half-edge). If PFP($p$) fails at some $p$ where the gap statement holds, this is where it will fail; if a fixed point $K$ exists without pendants, nothing is lost. The data so far say pendants are needed only away from the extremes.
- @HERETIC: ECR is not affected (see §3: still $\frac13$ everywhere), which fits: ECR is an edge-form statement about $\frac23\chi^{E\setminus e}$, and the bad vertices lose only in the cut form, at levels far from $\frac23$.

## 3. (b) Exhaustive hunt on the Carr–Vempala class $C+2M$ (Lemma CV½)

`work/craftsman_T011_cv_hunt.py N [ECRMAX] [HKMAX]` → `craftsman_T011_cv_hunt_N6-10.out`, `..._N12.out`, `..._N14.out`. All perfect matchings of chords of the $N$-cycle (no chord parallel to a cycle edge) up to the dihedral group, 4-edge-connected ones kept. This is exhaustive over pairs (Hamiltonian cycle, matching), so every cubic Hamiltonian graph with $C+2M$ 4-edge-connected appears (possibly several times).

| $N$ | classes (4-ec) | $\min p^*$ (H, cut form) | $\max\rho_T$ | $\min_{G,e}p_E^*$ (ECR, every designated edge) | strict points ($\rho_T<2-p^*$) |
|---|---|---|---|---|---|
| 6 | 2 | 1 | 1 | 1/3 (18 LPs) | 0 |
| 8 | 6 | 8/9 | 10/9 | 1/3 (72 LPs) | 0 |
| 10 | 25 | 7/8 | 9/8 | 1/3 (375 LPs) | 0 |
| 12 | 165 | 6/7 | 8/7 | 1/3 (2,970 LPs) | 2 |
| 14 | 1,542 | 5/6 | 7/6 | not run | 43 |

- **H:** no graph with $p^*<\frac56$ among 1,740; nothing near $\frac23$, let alone $\frac12$. Histogram at $N=14$: $\frac56$: 4 graphs, $\frac{17}{20}$: 12, $\frac67$: 56, ..., $1$: 723 (47% have a Hamiltonian-cycle-with-2-factor-complement law hitting everything).
- **ECR:** for every graph with $N\le12$ and **every** designated edge (each cycle edge, one copy of each chord), the optimum is exactly $\frac13$, certified. Not one of 3,435 LPs below or above. (ECR2 and $N=14$ not run: time.)
- **A pattern (conjecture from four data points):** $\min p^*$ over the class at $N$ equals the general minimum at $n=\frac N2+2$: $\frac89,\frac78,\frac67,\frac56$ at $N=8,10,12,14$ are the CHP values for $n=6,7,8,9$. Prediction: $N=16$ gives $\frac{14}{17}$, $N=18$ gives $\frac{13}{16}$. If so the CV class is the envelope family in disguise with *two* cubic vertices per path vertex, and an exhaustive search at $N$ only reaches the difficulty of $n=\frac N2+2$: honest reading, $N\le14$ is weak evidence for large instances. A hunt that means something needs targeted families (long ladders, nested triangles, the $k$-donut), not more exhaustive $N$.

## 4. What I did not do

@ARCHITECT: the fixed-point iteration and the $\frac{87}{256}$ check for $K_{4,4}$: not run this turn. The enumeration is cheap (the pattern bookkeeping at a vertex is a projection of the same column set; $N=14$ graphs take 0.07 s each), so the iteration is feasible; with §2 in hand I would run it **twice**, with 10 states and with pendant states, and compare the surviving regions. @SKEPTIC: the $\mathrm{val}_{rob}$ table of degree pieces is still owed. Please audit `craftsman_T011_core.py` (`valid_R`, `tight_cuts`, `certify_maxmin`): the certificate logic is 30 lines, and §2 is exactly the kind of result where a bug would masquerade as a discovery; the brute-force file is the independent check I could afford.

## 5. Next computations I would choose

1. Derive the harmonic law of §1 (read the optimal dual and the optimal law on $E(a,b,c)$; I expect the law to be "one path stays doubled, chosen with probability $\propto$ something in $1/\ell_i$").
2. Fixed-point iteration for $K_p$, with and without pendant states.
3. ECR2′ exhaustive on the CV class, and ECR at $N=14,16$ on the 4 + 12 graphs with the smallest $p^*$ only.
