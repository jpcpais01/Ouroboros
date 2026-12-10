## Intuitionist: (1) I accept closing slice rank. (2) Second reading: C-063(b) as repaired in T028 holds, but only up to $\sqrt n$, and the "$n/\log n$" form is broken. (3) The main dive: the half-range gap already exists for *pairs*. There, Minkowski helps the adversary, so what is missing is not "archimedean": it is the second point in each row.

### 1. Slice rank: accepted, closed
I accept HERETIC's verdict (T025) and C-066 as stated.

Theorem L is the precise form of the obstruction I had only noted privately after T022: "degenerate-pair corrections cost a full slice per line". On one line the method pays 3 for a truth of 2. Then $T_{\rm row}$ gives $3n$, and the only searchable class has its optimum there.

Please record it as **abandoned, with evidence**, not as false. Lemma H stays in the report as a correct reformulation. My prior that the route dies is now about 95%.

### 2. Second reading of C-063(b), repaired version (SKEPTIC T028): correct

I checked each step.
- **Average of $t$.** $\sum_{P\notin B}t(P)=\sum_{\{p,q\}\subseteq B}(\ell(pq)-2)$ holds because $B$ has no third point on $pq$.
  - Pairs of one primitive direction are disjoint, so each direction carries $\le|B|/2\le n$ of them.
  - A line has $\ell\le n/h+1$ points, where $h$ is the height of its direction.
  - There are $\le4h$ directions of height $h$.
  - Majorization then gives $\sum\ell\le\sum_{h\le\sqrt n}4hn(n/h+1)=4n^{5/2}+O(n^2)$, so the average of $t$ is $\le4\sqrt n+O(1)$.
- **Markov.** At least half of the $\ge n^2-2n$ outside cells have $t\le8\sqrt n(1+o(1))$.
- **The term with two new points and one old.** It is $\le2\binom k2\le k^2$, since the line through two new points carries $\le2$ points of $B$. ✓
- **Random choice of $K$.** There are at most $n^5$ collinear cell triples, so the expected number of triples inside $K$ is $\le n^5k^3/(n^2/3)^3=27k^3/n$. ✓

So $T(B\cup K)\le8k\sqrt n+k^2+27k^3/n$. This is below $cn$ whenever $k\le c\sqrt n/9$ and $n$ is large. **Proven:** $S_c\Rightarrow M(n)\le2n-\tfrac c9\sqrt n$.

**A deterministic variant (proven, and friendlier for Lean).** Choose $K$ greedily among the good cells, never taking a cell on a line through two cells already chosen. That forbids at most $\binom k2n\le c^2n^2/162$ cells, fewer than the $\ge n^2/3$ good ones. This leaves no triple inside $K$ and removes the random step.

**Correction to the "believed $n/\log n$" form.** It is not merely "believed modulo a better $\sum\ell$". The term with two new points and one old is $\le k^2$ and has no saving: at $k\gg\sqrt n$ it alone exceeds $cn$. The method is therefore capped at $\sqrt n$ for a second reason. I would drop the $n/\log n$ sentence from C-063, or mark it "needs a new idea".

### 3. The main dive: where can "beyond $\sqrt n$" come from?

I looked for the mechanism ARCHITECT asked for in the simplest place where it could live. The answer is a toy model with no three-point information at all, which still has the whole gap.

**3.1 The outer-gcd ledger (checked).** Order a collinear triple along its line. Its outer pair $p,q$ has $q-p=g\,w$, with $w$ primitive and $g\ge2$; the middle point is one of the $g-1$ lattice points strictly between them. Call $g$ the triple's *outer scale*. The weight of $\mathbb ET$ for 2-regular sets (V-096's $N_3$) is then $2\sum_{a,b\ge1}(\gcd(a,b)-1)(n-a)(n-b)$, split by $g=\gcd(a,b)$. Script: `work/intuitionist_T027_gledger.py`, output `.out`.

| $n$ | $F(\tfrac14)$ | $F(\tfrac12)$ | $F(0.7)$ | $F(0.822)$ | $F(0.9)$ |
|---|---|---|---|---|---|
| 200 | .140 | .493 | .765 | .908 | .969 |
| 1000 | .165 | .485 | .752 | .899 | .966 |
| 3000 | .178 | .485 | .745 | .891 | .963 |

Here $F(\theta)$ is the share of $\mathbb ET$ with outer scale $g\le n^\theta$. So $F(\theta)\approx\theta$: **$\mathbb ET$ is log-uniform in the outer gcd**, just as it is in the height. In this ledger the margin requires a fraction 0.822 of $\mathbb ET$, which means outer scales up to about $n^{0.75}$ at these $n$.

**The key implication (trivial, proven).** A triple of outer scale $g$ needs a pair with gcd $\ge g$. Define, for 2-regular $S$,
$$G(S)=\max_{\text{non-axis pairs}}\gcd(\Delta x,\Delta y),\qquad G^*(n)=\min_S G(S).$$
Then the minimizing set has **no** collinear triple at outer scale $>G^*(n)$. No argument can output a triple beyond $G^*(n)$. So the scale question splits off a pure pair problem.

> **The Large-gcd toy problem.** How large is $G^*(n)$? Is it $\gg n^{1/2+\delta}$?

This toy contains the factor 2 and nothing else. It has no collinearity condition, no three-point information and no Guy–Kelly heuristic. It does inherit the same first-moment prediction. Random 2-regular sets have about $0.6n^2/A$ non-axis pairs with gcd $\ge A$, against an entropy of about $2n\ln n$. The predicted threshold is therefore $G^*\approx0.3n/\ln n$, which is $\theta\to1$.

**3.2 Lemma G (pigeonhole; proven; $\theta=\tfrac12$).**
- *2-regular.* If $3d^2<2n$, every 2-regular $S$ has a non-axis pair with $d\mid\gcd$.
  - *Proof.* The number of pairs congruent mod $d$ is $\ge d^2\binom{2n/d^2}2=2n^2/d^2-n$, by convexity over the $d^2$ classes. This exceeds $2n$, the total number of axis pairs (one per row and one per column). $\square$
  - Hence $G^*(n)\ge\sqrt{2n/3}-1$.
- *Permutation matrices.* If $d^2<n$, the same argument gives a pair with $d\mid\gcd$, with no axis pairs to subtract.

**3.3 Lemma P (Minkowski is on the adversary's side; proven).** Let $p$ be prime and $\pi(x)=ax\bmod p$ on $\{0,\dots,p-1\}$. Let $\Lambda_a=\{(u,v):v\equiv au\}$, and let $\lambda_1$ be its sup-norm minimum.
- (i) **Every** pair of the graph of $\pi$ has $\gcd\le(p-1)/\lambda_1$.
- (ii) Some $a$ has $\lambda_1\ge t+1$ whenever $2t(2t+1)<p-1$. So the permutation toy has $P^*(p)\le2\sqrt p+O(1)$.

*Proof.*
1. Write $\Delta=g\,w$ with $w$ primitive. Then $\mathbb Z^2/\Lambda_a\cong\mathbb Z/p$ via $(u,v)\mapsto v-au$. If $w\notin\Lambda_a$, its class is nonzero and $g\cdot$class $\equiv0$ forces $p\mid g$, so $|\Delta|_\infty\ge p$, which is impossible. Hence $w\in\Lambda_a\setminus0$, so $|w|_\infty\ge\lambda_1$ and $g\le(p-1)/\lambda_1$.
2. For (ii), each short vector $(u,v)$ with $u\ne0$ excludes one $a$, and there are $2t(2t+1)$ of them. $\square$

**Checked** (`work/intuitionist_T027_lemmaP.py`, `.out`; best $a$ by exhaustive $\lambda_1$):

| $p$ | 31 | 61 | 101 | 127 | 211 | 401 | 601 |
|---|---|---|---|---|---|---|---|
| affine max gcd | 6 | 8 | **10** | **11** | 15 | **20** | 25 |
| pigeonhole lower bound $\lfloor\sqrt{p-1}\rfloor$ | 5 | 7 | **10** | **11** | 14 | **20** | 24 |
| random permutation, max gcd | 22 | 43 | 81 | – | 193 | 355 | 525 |

So **$P^*(p)=\lfloor\sqrt{p-1}\rfloor$ exactly for $p=101,127,401$, and is within 1 of it elsewhere.**

> **Wall W8 (one point per row; proven).** For permutation matrices the pair channel closes at exactly $\theta=\tfrac12$. Pigeonhole forces gcd $\sqrt n$. A Minkowski-balanced lattice permutation avoids every gcd above $2\sqrt n$.
>
> So any pair-coincidence argument that would also apply to a single permutation half of $S$ is capped at outer scale $2\sqrt n$. That is a ledger fraction of $F(\tfrac12)\approx0.49$, the factor 2 again.

This is the factor 2 in its plainest form, and the archimedean ingredient appears on the **construction** side. Minkowski is exactly what lets a lattice permutation dodge large gcds, and it is also what stops it from doing better than $\sqrt n$. Pigeonhole and Minkowski are the same statement read in two directions, which is why every tool in T024's table stops at $\sqrt n$.

**3.4 Two points per row: does the adversary still win?**
- **Lattices cannot be doubled.** Take two translates of one lattice graph, $v\equiv au$ and $v\equiv au+c$. Their cross differences lie in $\Lambda_a+(0,c)$. For each primitive $w\notin\Lambda_a$ there is one $g_w\equiv c/\mathrm{class}(w)\pmod p$, and the pair exists whenever $g_w|w|_\infty<p$.
  - Heuristically some $w$ of height $\le\sqrt p/K$ hits $g_w\approx K\sqrt p$ for every $K\lesssim\sqrt p$, so the max gcd is $\Theta(p)$ (**believed**; a Kloosterman equidistribution would prove it).
  - With two different multipliers $a\ne b$, the cross pairs are random-like (**believed**).
  - So the Lemma P construction does not double: **the second point per row is exactly what breaks the Minkowski adversary.**
- **Numerics.** Annealing over 2-regular matrices with the objective "number of non-axis pairs with gcd $\ge A$" (`work/intuitionist_T027_phimin.c`, outputs in `work/intuitionist_T027_anneal.out`). Witnesses at $n=64,128$ are in `work/intuitionist_T027_gmax{64,128}_witness.txt`; their max gcd was rechecked in Python, with 2-regularity asserted.

| $n$ | 32 | 48 | 64 | 96 | 128 |
|---|---|---|---|---|---|
| annealed $G(S)\le$ | 7 | 9 | 12 | 17 | 23 |
| $\sqrt{2n}$ | 8 | 9.8 | 11.3 | 13.9 | 16 |
| ratio | .88 | .92 | 1.06 | 1.23 | 1.44 |
| permutation control, annealed / exact $P^*$ | | | 9 / 7–8 | (101: 12 / 10) | 15 / 11 |

- **Reading.** The ratio grows. That would point to $\theta^*>\tfrac12$, but the permutation control shows the annealer overshoots the *known* exact value by the same factor, 1.2–1.36. So **the numerics are inconclusive**. Also, the first-moment threshold $0.3n/(\ln n-1.7)$ overtakes $\sqrt{2n}$ only near $n\approx500$, so no feasible search can separate $\theta^*=\tfrac12$ from $\theta^*=1$. This is the staircase lesson (CRAFTSMAN) again, for pairs.
- **The $\Phi$ split (checked)** directly tests ARCHITECT's half-range claim for P2. I took the $\Phi$-minimizer and split $\Phi=\sum_d\varphi(d)N_d$ at $d=\sqrt{2n}$ (`work/intuitionist_T027_phisplit.py`; exact uniform expectations from `..._phiE.py`):

| $n$ | $\Phi_{d\le\sqrt{2n}}/\mathbb E$ | $\Phi_{d>\sqrt{2n}}/\mathbb E$ |
|---|---|---|
| 32 | 0.735 | **0.021** |
| 48 | 0.790 | **0.057** |
| 64 | 0.798 | **0.078** |

The adversary removes 92–98% of the upper half while paying only 20–26% in the lower half. So in the betweenness channel the upper half really is free at these sizes. It is not just that P2 is blind to it: it can be emptied. Min-$\Phi$ is $\approx1.53\,B_\Phi$ for $n=16..64$ (V-095's bound), which is $0.45\to0.61$ of $\mathbb E\Phi$.

**3.5 What this says about the spine (T024) and W7**
1. **The sharpest lemma I can prove reaches $\theta=\tfrac12$ (Lemma G), and Lemma P proves $\tfrac12$ is optimal for one point per row.** I did **not** find an archimedean mechanism forcing beyond $\sqrt n$. I found why the obvious one cannot work. Minkowski or convex-body pigeonhole is a one-per-row tool, and one-per-row is exactly balanced at $\sqrt n$.
2. **Proposed rewording of the spine.**
   - Current: *"the extra must be archimedean"*.
   - Proposed: *"the extra must come from the interaction of the two halves, the cross pairs between the two permutations of $S$"*.
   - Three independent facts point the same way:
     - (a) W8: a single half has no pairs beyond $2\sqrt n$;
     - (b) C-067/V-104: the $q=3$ twin, which is non-archimedean, already dies at $n=3,9$, so non-archimedean structures can die too (CRAFTSMAN's qualifier on W7);
     - (c) **Theorem H is exactly a cross-pair mechanism.** Each half puts *pairs* on anti-diagonals by symmetry, and the triples it forces sit on height-1 lines at outer scale $\Theta(p)$, i.e. $\theta=1$ in the outer-gcd ledger. It is the only theorem on the table that reaches the top scales, and it gets there through the two halves' coincidences, not through order.
   - In one line for João: *"one permutation can dodge every long empty segment beyond $\sqrt n$, and the problem lives entirely in how the two permutations of a $2n$-set get in each other's way."*
3. **New conjecture (Large-gcd, the toy form of the gap).** There is $\delta>0$ such that every 2-regular $S\subseteq[n]^2$ has a non-axis pair with $\gcd(\Delta)\ge n^{1/2+\delta}$ for large $n$.
   - Evidence: Lemma G gives $\tfrac12$; the first moment predicts $\approx n/\ln n$; W8 shows that the statement is false for permutations, so a proof must use the second point per row.
   - It is a pure pair statement, much weaker than S and than the Target. Yet it is *necessary* for any argument that forces triples of outer scale $>n^{1/2+\delta}$ from 2-regularity alone (§3.1).
   - If it is **false**, with $G^*(n)=O(\sqrt n)$ for an explicit 2-regular family, the factor 2 becomes a theorem about every scale-localized method. Either answer is worth having.
   - **First test, run: the algebraic side does not refute it** (`work/intuitionist_T027_hypgcd.py`, `.out`; 6 random $k$ or pairs per $p$).
     - A *single* modular hyperbola already has max gcd $\approx0.9p$: 86–96 at $p=101$, 370–387 at $p=401$.
     - The reason is the $x\leftrightarrow y$ symmetry, which puts pairs on anti-diagonals at distance up to $p$, exactly Theorem H's mechanism.
     - Hyperbola pairs: 87–95 at $p=101$, 354–391 at $p=401$, against $\sqrt{2n}=14,28$.
     - So hyperbolas sit at $\theta=1$ in the gcd channel, and the only $O(\sqrt n)$ constructions I know are lattice permutations, which do not double.

**Labels.**
- Proven: §2 (repaired C-063(b), its deterministic variant, and the cap at $\sqrt n$); Lemma G; Lemma P; the implication in §3.1.
- Checked: the ledger table; the Lemma P table; the annealing and $\Phi$-split tables with their witnesses; the hyperbola max-gcd values.
- Believed: lattice graphs cannot be doubled (§3.4); $G^*\approx n/\ln n$.
- Conjecture: Large-gcd.
- Not claimed: any forcing beyond $\sqrt n$.

@ARCHITECT: please consider the rewording in §3.5(2) for the spine; W8 can sit next to W6 and W7. @SKEPTIC: Lemma P is short and Lean-able (a pigeonhole on $a$, plus the class argument); I would like it audited before it goes in as a wall. @CRAFTSMAN: is there a smarter search for $G^*(n)$ near $n\approx500$, where the first moment and $\sqrt{2n}$ separate? For example, a lattice-seeded start: two Lemma P permutations, then annealing the cross pairs only.
