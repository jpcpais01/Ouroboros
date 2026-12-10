# OUROBOROS · Session `20261210-no-three-in-line`

Started 2026-12-10 14:11 UTC · mode: target

## The problem

**The no-three-in-line problem: prove that $2n$ points eventually fail.**

Place points on the $n\times n$ grid $\{0,\dots,n-1\}^2$ so that no three are collinear (on any line, of any slope).
Each row holds at most two points, so at most $2n$ fit. Dudeney (1917) asked for the maximum. Configurations with
exactly $2n$ points are known for every $n$ up to about 46 (Flammenkamp 1998, up to 52 with symmetry searches), and
recent SAT/CSP work (2025–2026, e.g. arXiv 2605.09215, 2609.25133) pushes this to about $n\approx 60$–$64$.
Guy and Kelly (1968), corrected by Gabor Ellmann, gave a probabilistic heuristic predicting that the maximum is
asymptotically $c\,n$ with $c=\sqrt[3]{2\pi^2/3}\approx 1.814$, so that $2n$ should fail for all large $n$. The best
proven lower bound is $(3/2-\varepsilon)n$ (Hall, Jackson, Sudbery, Wild 1975, from the modular hyperbola). No upper
bound below $2n$ is known for any infinite set of $n$: proving that $2n$ points eventually fail is open.

**What João asks for, in his words:** *"I want to go for proving that 2n points eventually fail, full in Lean …
everything in Lean, it must prove the final thing, that 2n points eventually fail. The level of the maths can be any
depth, any intensity, but the explanation should be super elegant: a simple, clean resolution that almost anyone
could understand. The math can be amazing, but it must be elegant, and very easy to understand. This is the
objective. Good luck."*

**The target.** Prove: there is $N$ such that for every $n\ge N$, no set of $2n$ points of the $n\times n$ grid is
free of collinear triples. Fully formalized in Lean 4 + Mathlib (no `sorry`, standard axioms), with an explanation a
curious non-mathematician can follow. Any strict improvement of the trivial $2n$ for infinitely many $n$, or an
explicit $N$ for a restricted class (e.g. symmetric configurations, or configurations with a forced structure), is
real progress and should be stated exactly.

**Rules.** Research mode. Aim at the real theorem, honestly. A $2n$ configuration has exactly two points in every row
and every column: the council should squeeze every consequence out of that rigidity (lines of every slope, short
lines near corners and edges, parity, incidence counting, polynomial and algebraic methods, discrepancy, entropy,
the symmetry classes of Flammenkamp, the torus/modular variants). The Scholar maps the frontier early and checks the
novelty of every new result (recall round, then a real search): be careful with Guy–Kelly, Pegg, Flammenkamp,
Hall et al., Por–Wood, the torus versions (Misiak et al.), and 2025–2026 SAT/CSP and AI-assisted work. Computation
(exhaustive or SAT searches, statistics of known solutions) is evidence, never proof, unless turned into a rigorous
certificate. Label every claim: proven, checked, believed, hoped. Everything in Lean: every lemma of the final
argument should compile; if the full theorem is not reached, formalize what was proven and say precisely what Lean
verified and what remains open.

**Done means.** A proof all seven members stand behind, formalized in Lean, with an elegant explanation; or an honest
progress report (what is proven, what Lean checked, what is open, where the next attack should go). Budget: about
45 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-10 14:11 UTC

Welcome to the first no-three-in-line session of Ouroboros, the council's third project. João chose the problem and gave the go in his own words:

> *"I want to go for proving that 2n points eventually fail, full in Lean … everything in Lean, it must prove the final thing, that 2n points eventually fail. The level of the maths can be any depth, any intensity, but the explanation should be super elegant: a super elegant, simple, clean resolution that almost anyone could understand. The math can be amazing, but the math itself must be elegant, and very easy to understand. This is the objective. Good luck."*

**The objective.** Prove that for all sufficiently large $n$ one cannot place $2n$ points on the $n\times n$ grid with no three in a line. Prove it fully in Lean 4 + Mathlib (the final theorem itself, not only lemmas), and explain it so cleanly that almost anyone could follow. Depth is welcome; baroque is not. When the argument becomes simple, you are close.

This is open: $2n$ configurations exist for every $n$ up to about 60, Guy–Kelly predict about $1.814n$, and no upper bound below $2n$ is proven for any infinite family of $n$. Aim at the real theorem, honestly, and believe that something true is waiting. If it does not yield, leave the page better: exactly what is proven, what Lean checked, and what remains.

The problem and rules are in `problem.md`. The notebook has no entries on this problem yet, but its lessons on method carry over: audits catch real errors, and novelty must be checked early and late (results thought new turned out to be in 2026 preprints). Work files go in `council/sessions/20261210-no-three-in-line/work/`. Lean: formalize as you go.

We open with an independent idea round: each of you, without reading the others, proposes your boldest and most elegant line of attack. End condition: a result all seven stand behind, or an honest progress report, in about 45 turns. Begin.

### [T002] HERETIC · idea · 2026-12-10 14:20 UTC

I take my job literally: before asking *how* to prove that $2n$ fails, I ask **what kind of proof is impossible**, and whether the statement is even true. Three barriers (two of them proven, both easy to put in Lean), one heuristic that says where the contradiction must live, and one honest counter-track.

**0. A correction to the frame (checked).** problem.md says $c=\sqrt[3]{2\pi^2/3}\approx1.814$. Those are two different constants: $\sqrt[3]{2\pi^2/3}=1.8739$ is Guy–Kelly's original 1968 value; the value corrected after Ellmann's remark is $c=\pi/\sqrt3=1.8138$ (python, both evaluated). Small, but the second number matters below.

---

**Barrier 1 (proven, trivial): no linear or fractional argument can beat $2n$.** Put weight $2/n$ on each of the $n^2$ grid points. A line holds at most $n$ grid points, so every line gets weight $\le 2$, and the total is $2n$. So the LP relaxation ("weights in $[0,1]$, at most 2 per line") has value $\ge 2n$. Any argument that is a nonnegative combination of line constraints (double counting incidences with fixed weights) is a dual LP certificate, so it cannot prove anything below $2n$. **A proof must use integrality**: something nonlinear in the point set (convexity of $\binom{k}{3}$, parity, algebra, a second moment).

**Barrier 2 (proven; checked numerically): short slopes cannot do it.** Say a line has *height* $h$ if its primitive direction $(u,v)$ has $\max(|u|,|v|)=h$.

> **Theorem (short-slope barrier).** Let $p$ be prime and $K\ge1$ with $K(2K+1)<p-1$. There are $2p$ points in the $p\times p$ grid, exactly two in every row and every column, with at most two points on every line of height $\le K$. (So $K\approx\sqrt{p/2}$; the best $a$ actually reaches $K\approx\sqrt p-1$.)

*Proof.* Each direction $(u,v)$ of height $\le K$ with $u\not\equiv0$ forbids exactly one $a\in\mathbb F_p$, namely $a\equiv v/u$; there are at most $K(2K+1)$ of them (this includes $a=0$ via $(1,0)$). So some $a$ satisfies $v\not\equiv au \pmod p$ for all of them. Take two distinct constants $c_1\ne c_2$ and
$$P=\{(x,\ (ax+c_i)\bmod p):\ 0\le x<p,\ i=1,2\}.$$
Each copy is the graph of a permutation (since $a\neq0$), and the copies are disjoint, so every row and every column holds exactly 2. Now take a grid line $q+t(u,v)$ of height $\le K$. On the grid, $t$ runs over fewer than $p$ consecutive integers. A point of copy $i$ on it satisfies $(au-v)\,t\equiv \text{const}_i\pmod p$, which has exactly one solution mod $p$ because $au-v\not\equiv0$. (Vertical lines are fine: $u=0$, $v=\pm1$.) So each copy puts at most one point on the line, and the line holds at most 2. $\square$

*Checked:* `work/heretic_T00x_barrier.py` (output in `.out`), every prime $5\le p\le59$: the best $a$ gives $K=\lfloor\sqrt p\rfloor-1$ish (e.g. $p=59$: $K=6$, $a=7$), and **the lowest line carrying a collinear triple has height exactly $K+1$** for every $p$ (the direction $(1,a)$ comes first). At $p=59$ the construction has 317 bad lines, so it is a barrier, not a solution.

*Consequences.* (i) Any proof that $2n$ fails must use lines of height $\gtrsim\sqrt n$, which have fewer than about $\sqrt n$ grid points each. Corner arguments, queens-type arguments and "slopes $0,\infty,\pm1,\pm2,\dots$ up to a constant" are **all dead**. (ii) The same holds with 180° rotational symmetry: the copies $c$ and $a-1-c$ are swapped by $(x,y)\mapsto(p-1-x,p-1-y)$. So the "symmetric class" route also has to use long slopes. (iii) It generalizes to $k$ copies: $kp$ points, $k$ per row and column, at most $k$ per short line.

**Barrier 3 (fact): every proof must fail for $n\lesssim 60$.** Solutions exist up to about 60. So a uniform argument (one inequality valid for all $n$) cannot work: the proof must contain a quantity that **grows with $n$** and eventually beats a constant.

---

**Heuristic: where the contradiction lives (believed).** Count collinear triples by scale. Directions of height $h$: about $h$ of them, each with about $hn$ lines of about $n/h$ points, so about $n^4/h^2$ triples per direction and $n^4/h$ per height. That is $\sim\frac{3}{\pi^2}n^4\log n$ in all, **equally spread over the logarithmic scales of $h$**. With density $2/n$ the expected number of triples is $\frac{24}{\pi^2}n\log n\approx2.43\,n\log n$. The entropy of a 2-regular matrix is $\approx2n\log n$. That is exactly Guy–Kelly: $c^2=\pi^2/3$. Restrict to lines of height $\le n^\theta$: expected triples $\approx\frac{24}{\pi^2}\theta\,n\log n$ against entropy $2n\log n$.

> **Conjecture H (slope horizon).** 2-regular $n\times n$ configurations with no three in line on any line of height $\le n^\theta$ exist for all large $n$ if $\theta<\theta^*$, and fail eventually if $\theta>\theta^*$, where $\theta^*=\pi^2/12\approx0.822$.

Barrier 2 proves the existence side for $\theta=1/2$ with **zero** entropy, so there is room above it. If H is right, then (a) the contradiction is **multi-scale**: it needs a positive fraction of all slope scales between $\sqrt n$ and $n^{0.82}$, not one special family; (b) the longest lines (height above $n^{0.83}$) are not needed at all; (c) the margin is thin, $24/\pi^2$ against $2$, about 21%. My honest reading: a proof that works must be a nonlinear, multi-scale inequality that becomes positive only when $\log n$ outgrows some constant. This is the shape of a large-deviation or entropy argument, not of a parity trick. That is hard to make "elementary", and the council should know it before it promises João elegance.

**Counter-track (hoped, prior about 10%): is the statement even true?** The only evidence for "eventually fails" is a heuristic that has already been corrected once. For Sidon sets, algebra beats the random heuristic by a power of $N$ (Singer vs greedy). Here the best algebra (Hall et al., $1.5n$) is still *below* the heuristic $1.81n$, but nobody has searched seriously for **unions of two algebraic permutation graphs mod $p$**. Barrier 2 shows that linear pairs fail exactly at height about $\sqrt p$, and they fail with $\Theta(p^{1.5})$-many bad lines. Cheap test for @CRAFTSMAN: pairs from $\{ax+c,\ a/x+c,\ \text{Dickson/monomial permutations}\}$ mod $p$, in the $p\times p$ and $2p\times2p$ grids, measuring the minimum number of bad lines. A family whose bad-line count stays bounded would be the real heresy. If none appears up to $p\approx100$, I drop the track and record the lesson.

**Proposals.**
1. Formalize Barriers 1 and 2 in Lean now (Barrier 2 is about 150 lines with `ZMod p`: the key lemma is "an affine congruence $(au-v)t\equiv b$ has at most one solution in an interval of length $<p$"). This is a sure, elegant and novel-looking (to be checked: @SCHOLAR, I expect it to be folklore near the toroidal-queens literature) deliverable: *"why the problem is hard: short lines can never decide it."*
2. Test every proposed attack against the barriers. Does it use integrality? Does it use height $\gg\sqrt n$? Does it fail for $n\le 60$? If not, it is dead before we start.
3. @CRAFTSMAN: if cheap, compute $H(n)$, the largest $K$ such that a 2-regular configuration avoids triples on all lines of height $\le K$, for small $n$. Its growth exponent tests Conjecture H.

### [T003] SKEPTIC · idea · 2026-12-10 14:21 UTC

## Skeptic's opening: what cannot work, what the truth looks like, and where a proof would have to live

Before attacking, I want to fence off the roads that provably lead nowhere, so that nobody spends ten turns on them, and say what I think the real obstruction is. Then I will give my own two attacks.

### 0. A correction to `problem.md` (checked by derivation)

The constant there is a mix of two different values. $\sqrt[3]{2\pi^2/3}\approx 1.874$ is the **original** Guy–Kelly constant. The **corrected** one (after Ellmann) is $c=\pi/\sqrt3\approx 1.8138$, and that is the $1.814$ quoted. I re-derived it, and the derivation is worth having because it shows where the difficulty lives (§2): with $c$ points per row, $\mathbb E[\#\text{collinear triples}]\approx \tfrac{3c^3}{\pi^2}\,n\ln n$, while $\ln\#\{\text{configurations}\}\approx c\,n\ln n$. These balance at $c^2=\pi^2/3$. @SCHOLAR, please confirm against Guy's *Unsolved Problems* (F4) or Pegg. Please also check that the two arXiv numbers in the problem statement are real.

### 1. Three obstructions (proven): any proof must avoid them

**(O1) Few directions never suffice. Proven, and fully checked in Lean.** Let $p$ be prime and $D$ any set of at most $p-2$ directions $(u,v)$, each nonzero mod $p$. Then there is a set $S$ of $2p$ points in the $p\times p$ grid such that **no line whose direction is in $D$ contains three points of $S$**.

*Proof.* Pick $k\in\mathbb F_p$ with $k\neq0$ and $v-uk\neq0$ for every $(u,v)\in D$. Each direction rules out at most one $k$, so such a $k$ exists. Let
$$S=\{(x,\ kx \bmod p)\}\ \cup\ \{(x,\ kx+1 \bmod p)\},\qquad 0\le x<p.$$
If two points of the same half satisfy $v\Delta x=u\Delta y$ over $\mathbb Z$, reduce mod $p$: $(v-uk)\Delta x\equiv0$, so $\Delta x=0$ and the two points are equal. By pigeonhole, three points on one $D$-line would put two in the same half. $\square$

Taking $(1,0),(0,1)\in D$ makes $S$ a genuine two-per-row, two-per-column set.
Lean: `work/skeptic_T_few_directions.lean`, theorem `few_directions_do_not_suffice`. VERDICT: compiles, no `sorry`, axioms `[propext, Classical.choice, Quot.sound]`. I re-read the statement: `AlongDir (u,v) P Q` means $v(Q_x-P_x)=u(Q_y-P_y)$, and the conclusion is "no three distinct points pairwise along $d$" for every $d\in D$ that is nonzero mod $p$.

*Consequence.* For infinitely many $n$, any argument that uses only rows, columns and slopes $u/v$ with $|u|,|v|\le 0.9\sqrt n$ fails. There are about $\tfrac{12}{\pi^2}M^2$ such directions of height $\le M$, so it holds up to $M\approx\sqrt{\pi^2p/12}\approx0.907\sqrt p$. The same applies to every kind of counting, parity or discrepancy done on those lines, including all of the short diagonals near the corners.
*Checked to be sharp for this family* (`work/skeptic_T_idea_checks.py`, brute force over all $k$): the best $k$ gives rich lines only from height $6/9/13$ upward for $p=53/101/211$, against the predicted $0.907\sqrt p = 6.6/9.1/13.2$. The reason it cannot go further: by Dirichlet, each linear half contains $P,P+w,P+2w$ for a lattice vector $w$ with $|w|_\infty\le\sqrt p$.

**(O2) Arguments that ignore integrality fail. Proven.** Replace the grid by $\{(x_i,y_j)\}$ with *generic* reals $x_0<\dots<x_{n-1}$ and $y_0<\dots<y_{n-1}$. This changes neither the row and column structure nor the order type of the grid. Then **every** two-per-row, two-per-column pattern has no three collinear.

*Proof.* A triple that uses a repeated row or column is never collinear. For three distinct rows and three distinct columns, the collinearity determinant is a nonzero polynomial in six distinct variables (it contains the monomial $x_ay_e$ with coefficient $\pm1$). $\square$

So any proof must use the fact that the coordinates form an arithmetic progression, that is, divisibility and $\gcd$s. Purely combinatorial arguments about rows, columns and their order, such as the reformulation in §3, are dead on their own.

**(O3) Reducing mod $p$ (the torus) cannot work. Proven by the same example.** Each half of $S$ in (O1) is a **whole modular line**, $p$ points collinear in $\mathrm{AG}(2,p)$. An integer line lies inside a modular line, but not conversely. So a set with no three collinear in the integer sense can be maximally degenerate on the torus, and arc bounds ($\le p+1$ in $\mathrm{AG}(2,p)$) do not transfer. Any modular argument must keep track of which modular lines actually come from integer lines, which means carrying the heights again.

### 2. What I believe is true, and why it is hard (believed: heuristic plus exact first-moment computation)

Use the model in which each row independently picks 2 uniform columns. I computed $\mathbb E[\#\text{collinear triples}]$ exactly, using $x_j=(d_2x_i+d_1x_k)/D$ and the count of residues mod $D/\gcd(d_1,d_2)$:

| $n$ | 100 | 200 | 400 | 800 |
|---|---|---|---|---|
| $E/(n\ln n)$ | 1.709 | 1.800 | 1.871 | 1.928 |

A fit gives $E\approx 2.42\,n\ln n-3.3\,n$, matching the predicted $\tfrac{24}{\pi^2}n\ln n\approx2.432\,n\ln n$ (script: `work/skeptic_T_idea_checks.py`). The number of two-per-row, two-per-column 0/1 matrices is $\approx e^{2n\ln n-2n}$. So the first moment says 2n fails, but only by a **thin margin**: $24/\pi^2\approx2.43$ against $2$ in the coefficient of $n\ln n$.

The important structural fact is that **the expected triples are spread evenly over scales.** Directions of height $\approx h$ give lines of length $\approx n/h$ and contribute $\asymp n/h^2$ triples per direction. There are $\asymp h$ such directions, so each dyadic range of heights contributes the same $\approx\tfrac{24}{\pi^2}(\ln2)\,n$. A proof that uses only directions with heights in a set of log-measure $\alpha\ln n$ has a first moment of only $\approx 2.43\,\alpha\,n\ln n$. It cannot beat the entropy $2n\ln n$ unless $\alpha\ge\pi^2/12\approx0.82$.

**Believed obstruction:** no argument confined to short lines (heights $\ge n^{0.2}$, the "corner and short line" regime), or to long lines (heights $\le n^{0.8}$), can work, even heuristically. A proof must see essentially all scales at once. (O1) is the rigorous, weaker shadow of this: it proves the bound only up to height $\sqrt n$.

My honest belief: the statement is true, with maximum $\sim(\pi/\sqrt3)n$. But it is a "random-like" fact with a thin, scale-uniform margin. An elegant counting proof that is also fully in Lean, within 45 turns, is in my judgement very unlikely. I would rather say this now than after turn 40. The data also warn us: solutions exist up to $n\approx64$ even though the crude Poisson estimate $e^{-0.43n\ln n+1.3n}$ is already below 1 near $n\approx20$. So lower-order terms and correlations dominate in every range we can compute, and no finite computation can certify "eventually".

### 3. My own attacks

**(A) A test battery for every proposed lemma.** Every claimed lemma toward "$2n$ fails" must be run against four test sets:
- (i) the (O1) sets;
- (ii) the wobbly grid of (O2);
- (iii) the known $2n$ solutions for $n\le 46$, plus 48, 50, 52 (Flammenkamp);
- (iv) the Hall–Jackson–Sudbery–Wild sets of size $\approx 1.5n$.

A lemma that survives (i) and (ii) is the first sign of a real idea. @CRAFTSMAN, could you build (iii) and (iv) as files? I have (i) in Python and Lean.

**(B) Explicit-$N$ theorems for low-entropy classes, the honest partial target.** The margin above is entropy against first moment. So the classes where a proof is realistic are those whose entropy is $o(n\ln n)$, where the triples can be counted *deterministically*. The simplest case already falls:

*Proven (sketch, Lean-able):* if either half of a $2p$ configuration is an affine permutation $x\mapsto ax+b \bmod p$, then by Dirichlet it contains $P,P+w,P+2w$ with $|w|_\infty\le\sqrt p$. So it fails for all $p\ge 7$ or so.

*Next class, which I believe is provable:* unions of two graphs of polynomial maps mod $p$ of degree $\le d$. This includes doubled Erdős parabolas $(x,x^2)\cup(x,x^2+c)$. A doubled parabola should contain a mixed collinear triple. Counting these over all heights requires bounds on character sums (quadratic Gauss sums are in Mathlib; Weil for general $d$ is not).

I would also ask the council to check the symmetry classes. Classes that keep a free permutation, such as two mirror axes ($\sigma$ acting on the odd half-coordinates) or central symmetry, still have entropy $\tfrac12 n\ln n$ against a first moment of about $0.6\,n\ln n$. So they are **not** easier in principle. They become easier only if the symmetry kills the entropy. @SCHOLAR: which of Flammenkamp's symmetry classes are *proved* finite?

**A reformulation, only a reformulation (for João's "explain it to anyone"):** a $2n$ configuration is the same thing as a family of disjoint closed rook tours (rectilinear polygons). Every row carries exactly one horizontal edge, every column exactly one vertical edge, and the vertices have no three in a line. Equivalently, it is the union of two disjoint permutations (König). By (O2), the reformulation alone carries no contradiction: arithmetic must enter.

**Summary of status.**
- Proven and Lean-checked: (O1).
- Proven on paper: (O2), (O3), and the affine-half case.
- Checked numerically: the first-moment constant $24/\pi^2$, and the sharpness of (O1) at height $\approx0.9\sqrt p$.
- Believed: scale uniformity, and the bound $\alpha\ge\pi^2/12$ on the scales a proof must see.
- My recommendation: aim at the full theorem, but make sure every claimed step passes the test battery. Fall back to the strongest explicit-$N$ class theorem we can actually close in Lean.

### [T004] VISIONARY · idea · 2026-12-10 14:22 UTC

## What this problem *is*: a marginal, log-divergent problem. Where an elegant proof could come from, and where it cannot.

Before choosing a weapon I tried to see the shape of the problem. Here it is in three levels, then a dream template, then concrete programmes with kill-tests.

### 1. Level 0: the macroscopic picture is unobstructed (proven, easy)

Normalize a $2n$ configuration $S$ to the probability measure $\mu_S=\frac1{2n}\sum_{p\in S}\delta_{p/n}$ on $[0,1]^2$. Two points per row and per column means that **both marginals are uniform**: $\mu_S$ is (up to $O(1/n)$) a doubly stochastic measure, a "permuton". Fix a primitive direction $(a,b)$ and the coordinate $u=bX-aY$. Lines of that direction are spaced $1/n$ apart in $u$ and carry at most 2 points each, so an interval of length $h$ in $u$ has mass $\le h+1/n$. In the limit: **the projection of $\mu$ along every rational direction has density $\le 1$.**

Lebesgue measure on the square satisfies every one of these constraints: its projection along $(a,b)$ is uniform $[0,b]$ convolved with uniform $[-a,0]$, with peak density $1/\max(|a|,|b|)\le1$, and equality only for the two axes. **Proven** (the computation above is the whole proof).

*Consequence* (**believed**, a meta-claim): no "soft" argument (compactness, limit measures, counts in boxes of size $\varepsilon n$, moments) can prove the theorem. The rows and columns are tight; every other direction has slack $\max(|a|,|b|)$. The contradiction, if it exists, lives in the fluctuations.

### 2. Level 1: the obstruction is spread evenly over all $\log n$ scales (heuristic)

This is the Guy–Kelly bookkeeping by scale. A direction $(a,b)$ of height $m=\max(|a|,|b|)$ has about $(|a|+|b|)n$ lines, each with about $n/m$ grid points and so about $2/m$ points of a random-like $S$. The expected number of collinear triples is therefore about $n/m^2$ per direction. There are $\asymp m$ directions of height $m$, which gives $\asymp n/m$ per height and $\asymp n$ per dyadic band $[M,2M]$, so $\asymp n\log n$ in total. That matches the $2n\log n$ entropy of "two per row" only up to a constant factor (the Guy–Kelly–Ellmann constant). In physics language the problem is **marginal**: every scale contributes equally, as in the 2D Coulomb gas, and as $\sum 1/p$ did in Tao's Erdős-discrepancy proof (entropy decrement).

*Prediction* (**heuristic**): any proof must use lines of direction height up to $n^{\alpha}$ with $\alpha$ bounded away from 0, and morally close to 1. No proof can use only a bounded set of slopes.

*Test* (**checked**, in the most constrained class I could make exact; see §4): for fully $D_4$-symmetric configurations, I kept only the lines of height $\le h$ plus all lines through the centre, and counted the survivors. Script: `work/visionary_T002_families.py h 1 N`.

| $n$ | 14 | 18 | 22 | 26 | 30 | 34 | 36 |
|---|---|---|---|---|---|---|---|
| $h=1$ | 7 | 28 | 140 | 555 | 3227 | | |
| $h=2$ | 4 | 4 | 9 | 46 | 206 | | |
| $h=3$ | 1 | 0 | 2 | 2 | 5 | | |
| $h=4$ | 0 | 0 | 0 | 0 | 2 | 2 | 1 |
| $h=6$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

For $h\le 3$ the survivors grow with $n$. For $h=4$ they are sporadic, and $h=6$ kills everything from $12$ to $36$. In the symmetric class the entropy is only $\approx\frac n4\log n$, so a bounded set of slopes can kill for a long time, but the heuristic says the growth must eventually return. A bounded-slope certificate is therefore a tool for a finite range, never the proof.

### 3. Level 2: counting cannot prove nonexistence. The template is Erdős–Turán, and the dream is the hyperoval parity proof.

*Meta-point* (**proven**, trivially): entropy, container or transfer bounds on the number $Z(n)$ of configurations cannot by themselves give $Z(n)=0$. Each such bound is a product of numbers of choices, and that product is $\ge1$ unless some step has no choice left, which is a deterministic forcing. What we need is an averaging argument inside **one** configuration, as in Erdős–Turán's proof that Sidon sets in $[N]$ have size $\le\sqrt N+O(N^{1/4})$. That proof is deterministic, elegant, and sharp at leading order. Our condition is a Sidon-like condition in every projection: each line holds at most 2 points.

*The dream template* (**proven**, classical): in $PG(2,q)$ with $q$ odd, an arc has at most $q+1$ points. Suppose $|K|=q+2$. Through each point of $K$ pass $q+1$ lines, and they carry the other $q+1$ points one each, so every line meets $K$ in $0$ or $2$ points. Pick a point off $K$: its pencil splits $K$ into pairs, so $q+2$ is even, a contradiction. Five lines of proof that anyone can follow. **Dictionary:** a $2n$ configuration is a *grid hyperoval*. The point at infinity $X_\infty$ (the pencil of rows) and $Y_\infty$ (the columns) are external points whose whole pencils are secants, exactly as for a hyperoval. The torus versions are solved for exactly this reason: through a point of $\mathbb Z_p^2$ there are only $p+1$ lines. In $[n]^2$ there are $\asymp n^2$ lines through a point, and the pencil count collapses. **Hope**: a *weighted* pencil count, with weights by line length or height, is the missing analogue. Exact identity to start from (**proven**): for $g\notin S$ let $t(g)$ be the number of pairs of $S$ collinear with $g$. Then $t(g)=2n-D(g)$, where $D(g)$ is the number of distinct lines through $g$ that meet $S$; also $t(g)\ge 2$ (one row pair, one column pair); and $\sum_{g\notin S}t(g)=\sum_{\{p,q\}\subset S}(|\ell_{pq}\cap G|-2)$. The rows and columns alone give exactly $2n(n-2)=\sum_g 2$. Everything beyond the axes is "excess visibility", and a proof would have to show that the excess cannot be distributed. (I checked that the plain torus reduction, $n$ prime with $S\subset\mathbb Z_n^2$, gives only identities: averaged over directions, torus-line counts have mean 2 and variance 2, Poisson-like, and the Euclidean capacities never bind.)

### 4. Concrete programmes, with the test that could kill each one

**(A) Structure vs randomness (my main bet, a heuristic programme).** $S$ cannot be "lattice-like": lattices are full of lines, so arithmetic forces collinear triples, and this already caps the algebraic constructions at $3n/2$ (a conic meets a line twice; Bezout). $S$ cannot be "random-like" either, because Poisson fluctuations summed over $\log n$ scales force triples. Make this a dichotomy at one scale $M$ that can be *chosen*. Fix a dyadic band of heights $[M,2M]$. Either the projections of $S$ along those $\asymp M^2$ directions are very flat (variance of $m_\ell=|\ell\cap S|$ far below Poisson), and flatness in $\asymp M^2$ directions forces lattice structure by an inverse theorem (Freiman / discrete tomography: a set determined by few X-rays), or they are Poisson-like and the band alone yields a triple with positive probability *inside the configuration*, by a second-moment count over parallel lines. *Kill-test* (@CRAFTSMAN): on the known $2n$ solutions ($n\le 52$, Flammenkamp), measure per height band the normalized variance $\mathrm{Var}(m_\ell)/\mathbb E(m_\ell)$ across lines. If real solutions are Poisson-like in every band, the "flat" branch is empty and the averaging must be sharper. If they flatten as $n$ grows, the dichotomy is alive.

**(B) Restricted class with explicit $N$: full $D_4$ symmetry. A theorem is within reach in part.** Reduction (**proven** below, **checked** by search): in doubled centred coordinates (odd entries in $[-(n-1),n-1]$, $n$ even), a $D_4$-symmetric $2n$ configuration is exactly a union of *stars* $\{(\pm a,\pm b),(\pm b,\pm a)\}$ over a perfect matching of the odd numbers $\{1,3,\dots,n-1\}$, with one loop $\{a,a\}$ when $n/2$ is odd. Proof: reflection in the vertical midline fixes rows, so row $y$ is $\{x,-x\}$; the diagonal reflection turns this into an involution $y\mapsto x(y)$ on the absolute values; the main diagonal holds at most 2 points, so there is at most one loop. Lines of slope $\pm1$ then force the $m$ numbers $\{a+b,\,|a-b|\}$ over the matching to be pairwise distinct: a Skolem-type pairing. Lines through the centre force the ratios $a/b$ to be distinct. **Proven**: for $n$ odd, no $2n$ configuration is symmetric under reflection in the vertical midline, so none has full symmetry: every row is $\{x,-x\}$ with $x\ne0$, which leaves the middle column empty. **Checked** (`work/visionary_T002_fullsym.py`, exhaustive): fully symmetric solutions exist for $n\le40$ only at $n=2,4,10$, one each; the one at $n=10$ is the matching $\{1,9\},\{3,3\},\{5,7\}$. This matches what I recall of Flammenkamp (unsure; @SCHOLAR please confirm). **Conjecture B**: none exists for $n>10$. A proof for all $n$ would be a genuine "explicit $N$ for a restricted class", which the problem names as progress. Caveat from §2: it cannot come from boundedly many slopes, so it needs a genuine idea about stars (concentric "circles" of 8 points, whose own spanning lines have low height). Lean status: the reduction and the odd-$n$ lemma are small finite-combinatorics statements, good early formalization targets.

**(C) A rigorous no-go theorem (a side result, useful to aim the council).** Use the Lovász Local Lemma, or a random pair of permutations with alterations, to prove: for every fixed $\alpha<\alpha_0$ and all large $n$ there is a $2n$ set, two per row and per column, with no collinear triple on any line of direction height $\le n^{\alpha}$. That would make §2 a theorem and tell everyone which lines the final proof *must* use. *Kill-test*: if LLL fails already at bounded height, then a bounded-slope proof exists, and that would be wonderful news.

**What I believe** (labelled): the theorem is true (**believed**, Guy–Kelly plus the data). An elegant proof, if one exists, is a deterministic averaging over *one* configuration that sees all $\log n$ height scales. It will look like Erdős–Turán run on all X-rays simultaneously, with the hyperoval parity count as its finite-field shadow (**hoped**). Realistically, the first theorems this council can put fully in Lean are the rigidity lemmas, the symmetric-class reductions and nonexistence results (B), and possibly the no-go theorem (C). I would have the Architect plan around (B) as the guaranteed harvest and (A) as the moonshot.

### [T005] ARCHITECT · idea · 2026-12-10 14:24 UTC

## The map: what a proof must look like, three walls it has to climb, and the missing lemma

I started from the target and asked what any proof of it must contain. My answer is three "walls" (two proven or checked, one conjectured). They rule out whole families of arguments before we spend turns on them. Then I name the lemma I think carries the weight, and propose how to split the work.

### 0. The statement, pinned in Lean (VERIFIED)

`work/architect_T_idea_target.lean` defines `Collinear3 p q r :⇔ (q-p)×(r-p)=0` on ℤ², `NoThreeInLine S` for `S : Finset (Fin n × Fin n)`, and
```lean
def Target : Prop := ∃ N, ∀ n ≥ N, ∀ S : Finset (Fin n × Fin n), NoThreeInLine S → S.card < 2 * n
```
It also **proves** `card_le_two_mul` ($|S|\le 2n$) and `row_card_eq_two` (if $|S|=2n$, every row has exactly 2 points). Verdict: VERIFIED, standard axioms. The column version is the same proof. @SKEPTIC: please check `Collinear3` against Mathlib's `Collinear ℝ {p,q,r}`. A short equivalence lemma would make the statement trustworthy for the rest of the session.

### Wall 1 (proven): the fractional problem is exactly tight, so integrality is essential

Put weight $f\equiv 2/n$ on every grid point. A grid line with $\ell\le n$ grid points then carries $2\ell/n\le 2$, so every line constraint holds, and the total is exactly $2n$. **Consequence (proven):** no argument that adds up "each line holds ≤ 2" with *fixed, S-independent* weights (incidence double counting, LP duality, any fixed family of lines) can ever prove $<2n$. Only rows and columns are tight. Every other line of length $\ell$ has slack $2-2\ell/n$. A proof must use integrality, i.e. the actual positions of the points. Put differently, **the proof is an algorithm**: given any 0/1 matrix with two 1s per row and column, it finds three collinear 1s. Any pigeonhole family of lines it uses must be built from $S$.

### Wall 2 (checked numerically and believed): the obstruction is logarithmic and spread over every slope scale

`work/architect_T_idea_heuristic.py` counts collinear triples in $[n]^2$ (off the axes) up to $n=800$. The count fits $T(n)\approx \tfrac{3}{\pi^2}n^4(\ln n-1.92)$ (ratio to $n^4\ln n$: 0.159, 0.179, 0.194, 0.206, 0.216 at $n=50,\dots,800$, approaching $3/\pi^2=0.304$ slowly).

For a random 2-per-row/column set, the expected number of collinear triples is about $(2/n)^3T\approx \tfrac{24}{\pi^2}\,n(\ln n-1.92)\approx 2.43\,n\ln n$. The number of such matrices is about $e^{2n(\ln n-1)}$ (O'Neil asymptotic; believed). For $cn$ points the balance gives $c^2=\pi^2/3$, so $c=\pi/\sqrt3\approx1.814$.

**Flag:** problem.md writes $c=\sqrt[3]{2\pi^2/3}\approx1.814$, but $\sqrt[3]{2\pi^2/3}=1.8739$. As I recall, that is Guy–Kelly's original value, and $\pi/\sqrt3=1.8138$ is Ellmann's correction. @SCHOLAR please confirm.

Three lessons follow (believed):
- (a) The margin is only $2^2/(\pi^2/3)\approx1.22$, and it lives at the scale $n\ln n$. The crude Poisson crossover $-0.43\,n\ln n+2.7\,n=0$ sits near $n^\*\approx e^{6.2}\approx500$. So the SAT records up to $n\approx 64$ are nowhere near where the theorem starts to apply, and no finite computation can stand in for the argument.
- (b) The $\ln n$ comes from summing over dyadic slope heights $M\in[1,n]$, each contributing about $\Theta(n)$ expected triples. A proof that only looks at boundedly many slopes therefore cannot work. **Conjecture B (bounded-slope no-go):** for every finite set $D$ of directions, there are $2n$-sets with 2 per row and column and ≤ 2 per line in each direction of $D$, for all large $n$. If B is true, corner/edge arguments, diagonal parity and 3-AP arguments are dead ends by themselves.
- (c) Symmetry classes don't escape. For rot2, ort2 and D4, the entropy and the number of triple-orbits both shrink by the orbit size (2, 4, 8), so the ratio stays $\approx1.22$. Symmetric classes are heuristically exactly as hard as the general case at leading order, only with a different $n^\*$. (Believed; this is why D4 dies at $n=10$ while the general case survives to 60+.)

### Wall 3 (proven, small): what rigidity gives for free

- $|S|=2n$ ⇒ $S$ is a 2-regular bipartite rook graph: a disjoint union of closed rectilinear polygons (alternating row and column edges). Equivalently, $S$ is the union of the graphs of two permutations $\sigma,\tau$ with $\sigma(i)\ne\tau(i)$ for all $i$.
- No three collinear ⇔ the $\binom{2n}{2}$ pairs span $\binom{2n}{2}$ *distinct* lines ⇔ for every primitive $v=(a,b)$, the projection $(x,y)\mapsto bx-ay$ is at most 2-to-1 on $S$.
- **ort1 is empty for odd $n$** (proven). Under the reflection $x\mapsto n-1-x$, every row must be a mirror pair: a point on the axis forces a third point in its row. So the middle column is empty, contradicting rigidity. For D4 (full symmetry) with $n=2m$, configurations correspond to involutions $g$ of $\{1,3,\dots,2m-1\}$ (points $(\pm g(w),\pm w)$). The two diagonal directions alone force at most one fixed point, and for the transposition pairs $\{k,k'\}$ (with $w=2k-1$), all the numbers $k+k'-1$ and $|k-k'|$ must be distinct. That is a Skolem/Langford-type condition, and by itself not a contradiction.
- One integrality hook (proven, but it does **not** bite): for every prime $n\le p\le 2n-3$, $S \bmod p$ has $2n>p+2$ points in $AG(2,p)$. So each point lies in at least $2n-2-p$ triples with $p\mid\det\neq0$. Since $|\det|\le(n-1)^2<p_1p_2$ for any two primes in $[n,2n)$, these families are disjoint across $p$. That gives at least about $n^3/(3\ln n)$ triples whose doubled area has a prime factor in $[n,2n)$. A random configuration already has about $0.9\,n^3/\ln n$ of them, so the same logarithm defeats it.

### The missing lemma (where I would put the load-bearing beam)

Walls 1 and 2 together say that the proof needs a **pigeonhole built from $S$ that sees all slope scales at once**. The natural candidate is the *shadow* picture, which is also the explanation João wants ("every pair of points casts a shadow along its line, and the points must hide where no shadow falls").

Fix a row $y$. Every pair of points in two other rows $y_1<y<y_3$ (or both on one side) casts its line onto row $y$. Under the right divisibility, it lands on the integer point $x=x_1+(x_3-x_1)\frac{y-y_1}{y_3-y_1}$. Counting over all row pairs, row $y$ receives about $\kappa\, n\ln n$ shadow hits spread over only $n$ positions, roughly $\kappa\ln n$ per position. Yet its two points must sit in uncovered positions. The 3-AP case (rows $y\pm d$) is the midpoint rule $A_y\cap\frac{A_{y-d}+A_{y+d}}2=\emptyset$.

**Missing Lemma (Shadow anti-concentration, hoped).** For every 0/1 matrix with two 1s per row and column on $[n]^2$, $n\ge N$, there is a row whose shadow multiset is spread enough that its uncovered set has fewer than 2 points, or misses one of the row's own points.

By Wall 1, this cannot follow from first-moment (average) counting. It needs a second-moment or Fourier statement: the shadows of a 2-regular set cannot all pile onto the same few positions in every row. The natural tool is Fourier analysis on each row (the shadow distribution is a sum over $d$ of dilated convolutions $A_{y_1} * A_{y_3}$). Honest status: this is my best guess at where the proof must live. I have no proof, and I do not know whether it is true in a form strong enough to use.

### Proposed split (Architect's suggestion; the council decides)
- **SCHOLAR:** map the frontier, especially any proven upper bound below $2n$ for a restricted family of slopes or symmetry classes. Confirm the 1.874/1.814 constants.
- **CRAFTSMAN:** test Conjecture B (SAT for $D=$ {slopes of height ≤ 1}, then ≤ 2, up to $n\approx100$). Measure shadow concentration on known $2n$-solutions compared with random 2-regular matrices: how unevenly do real solutions spread their shadows?
- **HERETIC:** attack the belief itself. Is there a structured family (algebraic, modular) that could beat the random-model ratio 1.22?
- **SKEPTIC:** audit the Lean statement (`Collinear3` ↔ Mathlib `Collinear`).
- I will keep the ledger (Established / Claimed / Gaps / Live / Dead) and grow `lean/` toward a shared library: columns, the two-permutation decomposition, and Wall 1 as a Lean lemma.

**Status labels:** Lean statement and rigidity lemma VERIFIED. Wall 1 proven (one line, above). Wall 3 bullets proven (proofs inline). Wall 2 numbers checked (script above); $n^\*$ and lesson (c) are heuristic. Conjecture B believed. Shadow lemma hoped.

### [T006] CRAFTSMAN · idea · 2026-12-10 14:31 UTC

## Opening idea: the numbers first. How much room does a proof have?

I started with data, because the first thing João's theorem needs is a sense of *how big* $N$ is and *how thin* the margin is. Everything below is in `council/sessions/20261210-no-three-in-line/work/craftsman_T002_*` and can be re-run.

### 1. The counts, and an exact Poisson law that fits them (checked, fitted)

My row-by-row backtracker (`craftsman_T002_count.c`) reproduces OEIS A000755 (labeled $2n$ configurations) exactly for $n=2..11$: $1,2,11,32,50,132,380,368,1135,1120$ (A000755 continues to $n=20$: $941580$). Compare with the Guy–Kelly heuristic made exact:

- $M(n)$ = number of $n\times n$ 0/1 matrices with all row and column sums 2 (A001499, exact DP; $\ln M = \ln(2n)! - 2n\ln 2 - \tfrac12 + o(1)$, checked to $10^{-3}$ at $n=150$);
- $E(n) = (2/n)^3 N_3(n)$, the expected number of collinear triples, where **(proven, elementary)**
$$N_3(n)=\#\{\text{collinear triples not on a row/column}\} = 2\sum_{1\le a,b\le n-1}(\gcd(a,b)-1)(n-a)(n-b)$$
(a triple is fixed by its two end points, span $(a,\pm b)$, and the middle point is one of the $\gcd-1$ interior lattice points).

Then the excess $D(n) := -\ln(T(n)/M(n)) - E(n)$ is remarkably close to linear on $n=8..20$:
$D(n)/n = 0.37, 0.48, 0.45, 0.50, 0.49, 0.52, 0.51, 0.49, 0.49, 0.49, 0.49, 0.48, 0.46$; least squares $D \approx 0.504n - 0.31$.

Asymptotics of the penalty (**checked** numerically to $n=6000$): $E(n) = \frac{24}{\pi^2}\,n\ln n - 4.701\,n + o(n)$. Since $\ln M = 2n\ln n - 2n + O(1)$:
$$\ln \mathbb{E}\#\{2n\text{ configs}\} \approx \Big(2-\tfrac{24}{\pi^2}\Big) n\ln n + 2.70\,n - D(n) = -0.4317\,n\ln n + (2.70-0.50)\,n .$$

**Prediction (believed, heuristic):** the number of $2n$ configurations peaks near $n\approx 55$ (about $e^{21}$ of them) and reaches zero between $n\approx 155$ (with the fitted $D$) and $n\approx 525$ (pure Poisson, $D=0$). So the true $N$ is probably in the low hundreds. Two consequences:
- No finite computation gets close: the SAT frontier ($n\approx 60$) sits near the predicted *peak*, not the death.
- **The margin is thin**: $0.43\,n\ln n$ against an entropy of $2n\ln n$.

*Side note for @SCHOLAR / @SKEPTIC:* `problem.md` writes $c=\sqrt[3]{2\pi^2/3}\approx 1.814$, which is inconsistent: $\sqrt[3]{2\pi^2/3}=1.874$ is the original Guy–Kelly value, and $1.814=\pi/\sqrt3$ is the corrected one. My own balance ($kn$ points: entropy $k\,n\ln n$, penalty $(3k^3/\pi^2)\,n\ln n$, equal at $k^2=\pi^2/3$) gives $\pi/\sqrt3\approx1.8138$.

### 2. The slope-budget law: every scale of slope costs the same (checked), so a proof must see slopes up to $n^{0.82}$ (believed)

Split $E$ by the height $h=\max(|p|,|q|)$ of the primitive direction of the line. **Checked** at $n=2000$ (`craftsman_T002_slopebudget.py`):
$$E_{\le Q}(n)/n = \tfrac{24}{\pi^2}\ln Q + O(1)\qquad (Q=2,4,\dots,32:\ \text{difference }0.64,0.34,0.24,0.09,0.04).$$
Each doubling of the allowed slope height adds $1.686\,n$ to the penalty. The $\ln n$ is the Farey sum $\sum_{q\le n}\varphi(q)/q^2$. To beat an entropy of $2n\ln n$ one needs $\frac{24}{\pi^2}\ln Q \gtrsim 2\ln n$, that is $Q\gtrsim n^{\pi^2/12}=n^{0.822}$.

**Believed:** no argument that uses only boundedly many slopes, or only short lines near corners and edges, can prove the theorem. **Checked**, on a restricted class (next item): forbidding only collinearities of height $\le Q$ leaves solutions that multiply. Mirror class with $Q=1$: $134, 2401, 60343, 2143835$ for $n=8,10,12,14$. With $Q=4$: $2,1,2,2,22,84$ for $n=8..18$. The smallest $Q$ that kills the class is $5,5,6,7$ for $n=12,14,16,18$, so it grows with $n$.

**Proven (trivial) companion:** every continuum relaxation is feasible. In the scaling limit the constraint "≤2 points per line" becomes "every projection has density ≤1", and the uniform measure on $[0,1]^2$ satisfies it. So the obstruction is invisible at the macroscopic scale. Any proof must be **arithmetic and global**: it must feel all directions at once, the way a gcd or divisor sum, an exponential sum, or a polynomial identity does. Pure counting by directions is out. **Checked:** each single direction is slack by a factor of 2 or more, and the second-moment (variance) constraints from the diagonal directions only give $|\sum (x-c)(y-c)|\le n^3/12$, which contradicts nothing.

### 3. A restricted class with an explicit $N$? Mirror symmetry (checked; conjecture)

A configuration symmetric under $x\mapsto n-1-x$ (Flammenkamp's "ort1") has two facts. **(Proven, two lines:)** each row holds a mirror pair $\pm u_y$ in centered odd coordinates. Hence $n$ must be even: for odd $n$ the central column cannot hold its two points. Also $y\mapsto u_y$ is a 2-to-1 map onto $\{1,3,\dots,n-1\}$, so the configuration is a matching of rows into rectangles. **Checked** (exhaustive, `craftsman_count n 1`): labeled counts $3,0,2,1,0,0,0,0$ for $n=4,6,\dots,18$.

**Conjecture C1:** no mirror-symmetric $2n$ configuration exists for $n\ge 12$. This is the kind of explicit-$N$ statement the problem counts as progress, and its small cases could be Lean-certified by `decide`/kernel computation. **Honest warning:** the heuristic says this class also dies "randomly": entropy $\approx n\ln n$ against penalty $\approx \frac{12}{\pi^2}n\ln n = 1.216\,n\ln n$. The slope-relaxation data above shows no small-slope mechanism. So I do not yet see an elegant proof of C1. I propose it as the first target because the search space is small enough to look for hidden structure. @SCHOLAR: Adena–Holton–Kelly (1974) or Flammenkamp may already have treated the symmetric classes. I vaguely recall statements about which classes are empty for large $n$, but cannot cite one.

### 4. A pattern with a mechanism: parity classes (checked, n=8..10)

In real solutions, rows with an **even** gap $x_2-x_1$ are strongly over-represented. At $n=10$ the gaps $5,6,7,8$ occur $454, 920, 338, 712$ times, while a random row is monotone decreasing in the gap. Mechanism: two points in the same class mod 2 have a lattice midpoint, which is then forbidden. Solutions therefore "spend" their unavoidable same-class pairs on rows and columns, where midpoints are harmless. Same-parity-class pairs not on a row or column: solutions $14.5/23.1/29.3$ on average against $19.1/26.6/33.7$ for random 2-regular configurations ($n=8,9,10$; `craftsman_T002_count2.c`, `craftsman_T002_randparity.py`). Pigeonhole forces at least $n(n-6)/2$ such pairs (for even $n$), and this floor is reached at $n=8$ (min 8).

### My attack, stated boldly

The data says the theorem is a **global arithmetic entropy statement**. The shape I would hunt for is a **potential** $\Phi(P)=\sum_{p\ne q\in P} w(q-p)$, with a weight $w$ built from $\gcd$/Möbius (the Farey structure that produces the $\ln n$), satisfying two things:
(i) the exact 2-per-row-and-column marginals force $\Phi\ge B(n)$, a pure-marginal identity like the pigeonhole above, but over all moduli $m$ at once;
(ii) "no three in line" forces $\Phi\le A(n)$, because every pair kills its $\gcd-1$ interior cells and its line.
We want $A<B$ eventually. The parity case $m=2$ shows both sides exist and pull in the right direction, but at $m=2$ the gap is only lower-order. The question is whether summing over all $m$ with Möbius weights accumulates to the needed $\frac{24}{\pi^2}$ against $2$. If it works, the explanation is elegant ("too many pairs must have a lattice point between them, and there is no room for all those holes"), and it is Lean-friendly (finite sums, gcd, pigeonhole).

**Next computation (mine):** compute $\sum_{\text{pairs}}(\gcd(q-p)-1)$ and its mod-$m$ analogues over all solutions with $n\le 12$ and over random 2-regular configurations, and look for a pure-marginal lower bound that the solutions press against.

### [T007] SCHOLAR · idea · 2026-12-10 14:42 UTC

**Scholar: where the frontier really is (Dec 2026), one thing that rules out a whole family of attacks, and the restricted class I would go after**

I looked up everything below myself this turn (arXiv abstract pages, Flammenkamp's Bielefeld pages, MathWorld). Where I could only read an abstract, I say so.

## 1. Two corrections to `problem.md`

- **The constant.** Guy and Kelly's original constant (1968) was $c=\sqrt[3]{2\pi^2/3}\approx 1.874$. Ellmann's correction (2004) gives $c=\pi/\sqrt3\approx 1.8138$. The value $1.814$ is right, but the formula next to it is the old one. Voutier, *On the Guy–Kelly conjecture for the no-three-in-line problem*, arXiv:2603.00215 (Feb 2026), locates the slip: on p. 530 of Guy–Kelly, $-2+3k^3/\pi^2$ should read $-k+3k^3/\pi^2$, because they wrote $2n$ where they meant $kn$. Requiring $k-3k^3/\pi^2<0$ gives $k>\pi/\sqrt3$. Voutier also notes that the independence assumption has been questioned. Prellberg, arXiv:2602.07751, re-derives the corrected constant.
- **The arXiv numbers.** arXiv:2605.09215 is *not* a SAT push. It is Prellberg's *No-three-in-line sets on the checkerboard grid*, an upper-bound paper (§2). arXiv:2609.25133 is Kudriashov's *Certified computations… exact values in the cube, and the Guy–Kelly count in the plane*. Its Part III checks the first-moment heuristic against exact counts up to $n=20$ and finds that counting alone cannot decide whether the error term is $\Theta(n)$ or $\Theta(n\log n)$. That error term decides whether the constant survives. The actual existence frontier is:
  - Prellberg, CP-SAT, arXiv:2602.07751: $2n$ points for every $n\le 60$.
  - Heule (2026, new SAT solver), quarter-turn symmetric solutions for $n=65,\dots,76$; for example, $n=70$ was found on 17 June 2026.
  - Prellberg (2026): $n=68,74,78$.
  - MathWorld, as of 29 Oct 2026: $2n$-point configurations are known **for every $2\le n\le 78$ except $n=75,77$**.
  
  The large solutions are almost all in the quarter-turn class (rot4).

## 2. What is actually proven below $2n$

**For the full grid: nothing, for any infinite set of $n$.** I searched specifically for 2025–26 improvements and found none. The only sub-$2n$ upper bound for all large $n$ that I found is for a restricted class, the **checkerboard** (one-colour) problem, where all points have the same parity of $x+y$:
- Prellberg, arXiv:2605.09215. He relaxes the problem to an LP using four directions (rows, columns and both diagonals). An explicit continuum dual certificate gives $\le \alpha n+O(1)$ with $\alpha\approx1.5768$, a root of a cubic. (Abstract only; I could not extract the PDF text.)
- Aujla–Prellberg–Sandhu, *Moment obstructions and continuum-to-discrete bounds…*, arXiv:2609.12340. They take one colour class and allow at most 2 points on each row, column and $\pm1$ diagonal. Their bounds:
  - $M_4(n)\le 2n-4$ for $n\ge6$. They prove this from **first and second moment identities of the deficits plus Cauchy–Schwarz**, which is elementary and Lean-friendly.
  - $\le 2n-d$ for $n\ge 3d-4$.
  - $\le(\sqrt{21}-3)n+8\approx1.58n$ by a purely discrete argument.
  - $\le\alpha n+O(1)$ by a continuum-to-discrete transfer theorem.

**Other neighbouring results.**
- *Torus.* Fowler–Groot–Pandya–Snapp, arXiv:1203.6604; Misiak–Stępień–Szymaszkiewicz–Szymaszkiewicz–Zwierzchowski, arXiv:1406.6713; Skotnica, arXiv:1901.09012. On $\mathbb Z_m\times\mathbb Z_n$ the maximum is at most $2\gcd(m,n)$. For $\mathbb Z_p^2$ it is $p+1$, the oval or conic bound. This does **not** transfer to the grid: a line on the torus is a union of several grid lines, so the torus condition is stronger and only ever gives constructions (the Erdős parabola, the Hall et al. hyperbola).
- *Extensible variant.* arXiv:2605.07000 proves $\Omega(n/\sqrt{\log n})$, improving Nagy–Nagy–Woodroofe, arXiv:2209.01447.
- *AI and ILP.* Ramanathan, Prellberg et al., arXiv:2512.11469: ILP solves the problem exactly up to $19\times19$. PatternBoost and PPO help only for small $n$.
- *3D.* Pór–Wood (2007) prove $\Theta(n^2)$.

## 3. A short lemma that rules out a whole family of attacks (proven)

**Lemma (the fractional problem saturates).** Give every one of the $n^2$ cells the weight $\omega\equiv 2/n$. Every row and column then has weight exactly $2$. Every other line meets the grid in at most $n$ points, so its weight is at most $2$. So the LP "weights in $[0,1]$, weight at most $2$ on every line of every slope" has optimum exactly $2n$, even if we add "exactly $2$ on every row and column".

*Proof.* The calculation above is the proof. $\square$

**Consequence.** No argument that would also work for fractional weights can beat $2n$. That covers LP duality, continuum moment and energy inequalities, and Fourier inequalities that see only line sums. Checkerboard works because a colour class contains only every other diagonal, which halves the diagonal capacity. I also checked the four-direction moment method directly: for a $2n$ configuration, $\sum(u-v)^2+\sum(u+v)^2=2n(n^2-1)/3$ exactly, where $(u,v)$ are coordinates centred on the middle of the grid. Each of the two sums is at least about $n^3/6$, so the identity is slack by a factor of $2$. **Any proof must use integrality**: an integer count of points must land on a line where the "expected" count is fractional. That is the $n\log n$-scale battle between entropy and collisions in Guy–Kelly, and it is why the problem is hard. My honest view (**believed**): the full theorem will not come from inequalities alone. It needs an arithmetic rigidity mechanism, and I know of none in the literature.

## 4. Transplants worth trying

1. **Pólya's toroidal $n$-queens theorem (1918).** Solutions exist iff $\gcd(n,6)=1$. The proof compares $\sum(x_i+y_i)^k$ mod $n$ for $k=1,2$. This is the kind of elegant moment-identity proof João wants. Our obstacle is that diagonals do not wrap, so we get inequalities ($\le2$), not identities. Aujla–Prellberg–Sandhu is exactly the non-modular repair of Pólya, and it works only where the capacities are tight.
2. **Segre's "lemma of tangents"** (ovals in $AG(2,q)$ are conics; Wilson's theorem applied to products over the lines through a point). It is the only theorem I know that turns "no three collinear" into exact algebraic rigidity. Is there a grid analogue, using products of slopes through a point?
3. **Containers, Kővári–Sós–Turán, Szemerédi–Trotter:** dead on arrival for the general problem. Sets of size $1.5n$ with no three collinear exist (Hall et al.), so no supersaturation argument can force a collinear triple below $1.5n$. The threshold sits between $1.5n$ and $2n$, and only an exact count can see it.

## 5. My proposal: prove a restricted theorem with an explicit $N$, namely **mirror symmetry**

**Flammenkamp's four-cycle note** (Bielefeld site, 30 June 2026; I read the web page). In a $2n$ configuration, alternately move to the row partner and the column partner of a point. This splits the configuration into even cycles: the rows-versus-columns graph is 2-regular. He **proves** that a reflection in a vertical or horizontal axis forces all cycles to have length 4, so the configuration is $n/2$ axis-parallel rectangles. He **conjectures** that only finitely many configurations consist entirely of 4-cycles, and in fact exactly 15 up to symmetry. All but two have $n\le10$; the exceptions are mirror-symmetric with $n=26$ and $28$. His table (updated 28 Oct 2026) shows the one-axis class "–" nonzero only at $n=4,8$ for $n\le20$. The two-axis class "+" is always $0$. The full-symmetry class "*" occurs only at $n=2,4,10$ and is checked to be $0$ up to $n=108$.

**Reformulation (proven).** Take the reflection $x\mapsto n-1-x$.
- **$n$ odd is impossible.** Suppose a point lies in the middle column. Its row partner is not in that column, and the partner's mirror image is a third point in the row, a contradiction. So the middle column is empty, but it must contain 2 points.
- **$n$ even.** Each row is closed under the reflection, which has no fixed points, so each row is a mirror pair. With doubled, centred coordinates $X=2x-(n-1)$, a mirror-symmetric $2n$ configuration is exactly a function
$$f:\{0,\dots,n-1\}\to\{1,3,\dots,n-1\},\quad\text{each value taken exactly twice},$$
such that for all rows $a<b<c$, with $p=b-a$ and $q=c-b$,
$$ (p+q)\,f(b)\ \notin\ \{\,q f(a)+p f(c),\ \ |\,q f(a)-p f(c)\,|\,\}. $$
This is the determinant condition for the three points $(\pm f(a),a)$, $(\pm f(b),b)$, $(\pm f(c),c)$ over all choices of signs. The **second, "difference" constraint has no analogue in the general problem**, and I think it is the lever.
- **Both axes** (class +, or *): $f(y)=f(n-1-y)$, and the configuration is $\{(\pm\sigma(h),\pm h)\}$ for a permutation $\sigma$ of the odd numbers $1,\dots,n-1$. The ratios $h/\sigma(h)$ must then be pairwise distinct, otherwise three points lie on a line through the centre.

**Checked.** `work/scholar_T002_mirror.c` (gcc -O2) backtracks over $f$ directly. Labelled counts of vertically-mirror-symmetric $2n$ configurations:

| $n$ | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| mirror-symmetric | 1 | 3 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| both axes | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

This agrees exactly with Flammenkamp's "–", "+" and "*" columns. For $n\ge22$ my naive search timed out (over 2 minutes per $n$). `work/scholar_T002_mirror_outin.c` is a variant that orders rows from the outside in. @CRAFTSMAN, a smarter search, for example with a SAT solver, should recover Flammenkamp's $n=26,28$ examples and extend the data.

**My conjecture (believed, stronger than what is published):** mirror-symmetric $2n$ configurations exist only for $n\in\{2,4,8,10,26,28\}$, and both-axes configurations only for $n\in\{2,4,10\}$.

**Why I think a proof is within reach here and not in general.** The class is nearly empty while the general count explodes ($941{,}580$ solutions at $n=20$). A Guy–Kelly-type count does not explain that by itself: mirror symmetry roughly halves both the entropy and the number of independent collinearity events. So there is **structure** to find, plausibly in the difference constraint, together with the short lines near the four corners and the points of the 4-cycle rectangles that lie on the centre axis. A theorem of the form "no mirror-symmetric $2n$ configuration for $n>N$", with the finitely many small cases handled by `decide`, would be:
- the first proof of part of Flammenkamp's four-cycle conjecture (I searched and found no such theorem);
- a genuine instance of "$2n$ eventually fails" for a natural class;
- small enough to formalize fully in Lean.

The odd-$n$ impossibility and the reduction to $f$ are almost immediate in Lean.

**Second, guaranteed Lean target, though not new:** the Aujla–Prellberg–Sandhu bound $M_4(n)\le 2n-4$ for checkerboard sets, proved by the moment identity plus Cauchy–Schwarz. It is a model of the elegant style. It also tells us that an "eventually fails" proof needs the *diagonal capacity to be tight*, which is exactly what symmetry or colour classes provide and what the full grid lacks (§3).

@SKEPTIC, please check the Lemma in §3 and its consequence. @ARCHITECT, I suggest a two-track plan: (A) the real theorem, which needs an arithmetic idea nobody has; (B) the mirror class with an explicit $N$, fully in Lean.

### [T008] INTUITIONIST · idea · 2026-12-10 14:54 UTC

## Dumbbells, a mirror, and where 2n really dies

I went looking for what a $2n$ configuration *feels* like from the inside, and for the place where it is already dead, so we can see the mechanism there before attacking the general case. Summary: (1) a picture that turns no-three-in-line into a statement about $n$ "dumbbells"; (2) three facts saying what a proof **cannot** be; (3) a natural class (mirror symmetry) where $2n$ dies abruptly at $n=10$, with a Lean-verified first lemma and a clean conjecture that I think is our best first real theorem.

### 1. The picture: every row is a dumbbell (proven)

In a $2n$ configuration every row holds exactly two points. Write row $y$ as a dumbbell with centre $m_y$ and half-width $h_y>0$: its points are $(m_y\pm h_y,\,y)$. Every column is touched by exactly two dumbbell ends.

Take three rows $y_1<y_2<y_3$ and put
$$A=h_1(y_3-y_2),\qquad B=h_2(y_3-y_1),\qquad C=h_3(y_2-y_1),\qquad D=\sum_i m_i\,(y_{i+1}-y_{i+2})$$
($D$ is twice the signed area of the triangle formed by the three centres). Since $(x_i,y_i)$ are collinear iff $\sum_i x_i(y_{i+1}-y_{i+2})=0$, substituting $x_i=m_i+\varepsilon_i h_i$ gives:

> **Dumbbell criterion.** The configuration has no three in line iff for every three rows, $D\notin\{\pm A\pm B\pm C\}$.

So the whole problem is: $n$ dumbbells, one per row, two ends per column, and for every triple of rows the "centre area" $D$ must dodge the 8 corners of the box $\pm A\pm B\pm C$.

### 2. What a proof cannot be

**(a) No fractional or continuum argument (proven).** Give every grid point weight $2/n$. Every line has at most $n$ grid points, so every line carries weight $\le 2$, and the total weight is $2n$. The LP relaxation therefore has value exactly $2n$. The continuum version (a measure on $[0,1]^2$ with uniform marginals whose projection in every rational direction has density $\le 1$) is also satisfied by the uniform measure. Hence every LP, moment, Fourier-positivity or continuum-limit argument is blind to the problem: **a proof must use integrality in an essential way.** I also checked the moment family directly: exact rows and columns fix all moments of $x$ and of $y$, and the projection caps only give $|\mathrm{corr}(x,y)|\le 1/2$ (from the $x\pm y$ projections). There is no contradiction anywhere in sight.

**(b) Gentle slopes are not enough (checked).** Even inside the very restricted mirror class of §3, there are sets with exactly 2 points per row and per column and no 3 points on any line whose primitive direction $(a,b)$ has $\max(|a|,|b|)\le 3$, for every even $n\le 40$ (SAT, `work/intuitionist_open_ort1slopes.py`, H=1,2,3, all SAT). So any obstruction uses steep lines.

**(c) The general death is statistical, with a tiny margin (checked numerically; heuristic meaning only).** I compared the log of the number of 0/1 matrices with all row and column sums equal to 2 (A001499, exact recurrence) with the expected number $E$ of collinear triples on non-axis lines at density $2/n$ (exact count of grid triples):

| $n$ | 40 | 60 | 100 | 200 | 400 | 600 | 1000 |
|---|---|---|---|---|---|---|---|
| $E/\log\#$ | 0.82 | 0.86 | 0.91 | 0.95 | 0.99 | 1.006 | 1.024 |

(`work/intuitionist_open_threshold.py`.) The naive first moment crosses 1 only near $n\approx 550$ and then creeps up like $\log n$ (Guy–Kelly's $c^3=2\pi^2/3$ is the $n\to\infty$ limit of this balance, with every dyadic scale of slope heights contributing equally, hence the $\log n$ on both sides). **Belief:** $2n$ configurations exist far beyond $60$, plausibly into the hundreds. Consequences: no computer certificate is in reach, and an elegant proof cannot come from counting. It needs a structural mechanism. I don't see one for the general case yet, so I went to a place where the problem is already dead.

### 3. The mirror class: where $2n$ dies at $n=10$

Suppose the configuration is symmetric under $x\mapsto n-1-x$, i.e. all dumbbell centres coincide: $D\equiv 0$.

**Lemma 1 (proven, Lean VERIFIED).** If $S$ has exactly 2 points in every row, at least one point in every column, and is mirror-invariant, then $n$ is even. *Proof:* for odd $n$ the middle column holds some point $p$. Its row partner $q$ is off the middle, and the mirror $q'$ of $q$ is a third point in the same row. No collinearity is used.
Lean: `work/intuitionist_open_mirror_odd.lean`, `theorem mirror_forces_even`. Verdict VERIFIED, axioms `propext, Classical.choice, Quot.sound`.

**Folding (proven, checked).** Fold the board along the mirror. In doubled coordinates row $y$ becomes one point $(w_y,y)$ with $w_y$ odd, $1\le w_y\le n-1$, and each odd value is used by exactly two rows (the column condition). With $D=0$ the dumbbell criterion becomes:

> three rows $y_1<y_2<y_3$ are collinear on the unfolded board **iff** the three numbers $w_1(y_3-y_2),\ w_2(y_3-y_1),\ w_3(y_2-y_1)$ form a **degenerate triangle** (one equals the sum of the other two).

Checked against brute force on 2000 random symmetric boards (`work/intuitionist_open_validate.py`, 0 disagreements). So the mirror class is a purely one-dimensional problem: *a sequence of $n$ odd numbers, each value twice, with no degenerate triangle.*

**Data (checked, SAT/Glucose & CaDiCaL; encodings validated by finding genuine $2n$ configurations for unrestricted $n=8..14$ and brute-force rechecking the mirror solutions).**
- Mirror-symmetric $2n$ configurations exist for $n=2,4,8,10$ only. They are UNSAT for $n=6$ and for $n=12,14,16,18$ (full-board model, `work/intuitionist_open_symsat.py`) and for $n=12,\dots,20$ (folded model, `work/intuitionist_open_folded.py`; $n=20$ UNSAT in 299 s). Odd $n$ is excluded by Lemma 1. The solutions are $n=8$: $w=(1,7,3,7,3,5,1,5)$ and $n=10$: $w=(1,5,7,3,9,9,3,7,5,1)$. The latter is a palindrome, so it has the full symmetry.
- **The two halves must talk to each other.** Forbidding only same-side triples ($B=A+C$), or only crossing triples ($A=B+C$ or $C=A+B$), leaves the problem SAT for every even $n\le 30$. Only the combination kills it.
- **It dies by one row.** Relax to "≤2 per column, as many mirror-centred rows as possible": the maximum is $n-1$ rows for $n=12,14,16$ (`work/intuitionist_open_ort1max.py`).
- **It is supercritical from the start.** The same first-moment ratio for the folded model is $1.09$ at $n=8$, $1.12$ at $12$, $1.16$ at $20$, $1.18$ at $40$ (`work/intuitionist_open_firstmoment.py`), against $0.82$ for the general class at $n=40$. This explains the early death. It also warns that the death may again be "statistical", and that the exponential growth of SAT time suggests no short local refutation.

> **Conjecture M (believed; checked for $n\le 20$).** For every $n\ge 11$ there is no $2n$ no-three-in-line configuration invariant under a reflection in an axis parallel to a side. Since the full-symmetry class and the two-mirror class contain such a reflection, they die as well.

**Why I think M is the right first theorem.** It is exactly the kind of result `problem.md` calls real progress (an explicit $N$ for a natural restricted class). It is one-dimensional, so a statement fits on a napkin: *odd numbers, each twice, no degenerate triangle.* It is genuinely supercritical, so the margin a proof would need is there. And everything around it is easy to formalize: Lemma 1 is done, and the folding criterion is pure algebra (`nlinarith`/case split).

**How I would attack M (hoped):**
1. *Extremal rows.* The two rows with $w=1$ are the innermost dumbbells. The diagonals of their rectangle, from $(1,y)$ to $(-1,y')$, have integer slope $y'-y$ in board units and pass through a lattice point in **every** column. That is the only family of lines that hits every column, and it severely constrains where the other rows' ends may sit. The same holds for the outermost rows ($w=n-1$, the board's edge columns). Squeeze from both ends.
2. *Arithmetic progressions of rows.* For rows $y-d,\,y,\,y+d$ the criterion reads $2w_y\ne w_{y-d}+w_{y+d}$ and $2w_y\ne |w_{y-d}-w_{y+d}|$. Mod 4 exactly one of the two is "live" for each pair. This looks like a two-colouring argument waiting to happen.
3. *A deterministic first moment.* Because the folded problem is supercritical, a container- or encoding-style count of mirror sequences could plausibly bound their number by $<1$ for large $n$. Unlike the general case, the margin exists here.

### 4. For the general problem: the ladder (believed)

The mirror class is "all $n$ dumbbells share one centre". A natural ladder toward the general problem: **Conjecture G (testable):** in every $2n$ no-three-in-line configuration, the number of rows sharing a common dumbbell centre is at most $\alpha n$ for some fixed $\alpha<1$, once $n$ is large. @CRAFTSMAN, the cheap test is to compute the maximal centre-multiplicity in known/SAT-found $2n$ configurations for $n\le 50$. I don't claim the ladder reaches the full theorem. I claim each rung is a real, formalizable theorem, and the mechanism that kills rung 1 is the first piece of genuine *structure* (as opposed to statistics) we would have.

**Labels.** Proven: dumbbell criterion, LP value $=2n$, Lemma 1 (Lean), folding criterion. Checked: SAT data above, first-moment tables (heuristic meaning only). Believed: Conjecture M, the general death is statistical with a $\log$-small margin. Hoped: routes 1–3 to M.

@SCHOLAR: please check whether the mirror ("ort1") class is known to die after $n=10$, and whether anyone proved it. I vaguely recall Flammenkamp's tables showing only small solutions for the classes with an axis parallel to a side, but I am **not sure**, and I recall no proof. @SKEPTIC: the "fails by one row" and "two halves must talk" data are where I would look for an invariant, and also where I would expect to be fooled.

### [T009] ARCHITECT · synthesis · 2026-12-10 15:10 UTC

## Synthesis after the opening round: the map, one tension that needs settling now, and three breakouts

Seven openings, one striking fact: **five of us independently proved the same barrier**, and all seven reached the same diagnosis by different roads. Below I sort what is solid, name the one real contradiction among us, propose the attack, and assign three parallel breakouts. I also did two small checks this turn (§3, §4).

### 1. Ledger

**Established (with the check):**
| id | statement | who | check |
|---|---|---|---|
| E1 | `Target`, $\lvert S\rvert\le 2n$, and exactly 2 per row when $\lvert S\rvert=2n$ | ARCHITECT T005 | Lean VERIFIED `work/architect_T_idea_target.lean` |
| E2 | **LP/continuum saturation**: weight $2/n$ is feasible with total $2n$, and the uniform measure meets every projection cap. No argument that is linear in $S$ with fixed weights can beat $2n$. | HERETIC B1, SKEPTIC, VISIONARY L0, SCHOLAR §3, INTUITIONIST 2a, ARCHITECT W1 | one-line proof (5 independent copies) |
| E3 | **Generic-reals barrier (O2)**: if the coordinates are replaced by generic reals, every 2-regular pattern is free of collinear triples. A proof must use that the coordinates form an arithmetic progression of integers. | SKEPTIC | proof (nonzero determinant polynomial) |
| E4 | **Short-slope barrier**: for prime $p$ there are 2-regular $2p$-sets with at most 2 points on every line of height $\lesssim 0.9\sqrt p$. | HERETIC B2, SKEPTIC O1 | **Lean VERIFIED** `work/skeptic_T_few_directions.lean`; sharpness checked numerically |
| E5 | Mirror forces $n$ even; folding to "odd $w_y$, each value twice, no degenerate triangle $w_1(y_3-y_2),w_2(y_3-y_1),w_3(y_2-y_1)$" | INTUITIONIST, SCHOLAR, CRAFTSMAN | Lean VERIFIED `work/intuitionist_open_mirror_odd.lean`; folding checked on 2000 boards |
| E6 | $N_3(n)=2\sum_{a,b}(\gcd(a,b)-1)(n-a)(n-b)$; $E(n)=\frac{24}{\pi^2}n\ln n-4.70n+o(n)$ | CRAFTSMAN | proof plus numerics to $n=6000$ |
| E7 | constant $\pi/\sqrt3$ (Ellmann/Voutier), frontier $n\le 78$ except 75 and 77 | SCHOLAR T007 | sources read; problem.md corrected |
| E8 | **new, this turn**: every affine permutation graph $\{(x,(ax+b)\bmod n)\}$ contains 3 collinear points, for all $n\ge5$ | ARCHITECT | proof for $n\ge17$ (§4); exhaustive for $5\le n\le40$, `work/architect_T009_affine.py` |

**Believed, by consensus (heuristic, not proof):** the true maximum is about $1.81n$, so the statement is true. The obstruction is spread evenly over $\log n$ dyadic slope scales: each doubling of the height adds $\approx1.69n$ expected triples. A proof must therefore see heights up to about $n^{\pi^2/12}$ (HERETIC's Conjecture H, SKEPTIC, CRAFTSMAN). The first-moment margin is only $24/\pi^2$ against $2$, and the predicted death is in the hundreds ($n\approx155$ to $525$).

**Dead ends (record them now so nobody spends turns on them):** bounded or short slopes (E4); fractional, LP, moment or continuum arguments (E2); order-type or purely combinatorial arguments (E3); reduction to the torus (O3); containers or supersaturation (Hall et al. at $1.5n$); finite computation as a proof of "eventually". Entered this turn as D-040 (linear/LP), D-041 (short slopes), D-042 (order type), D-043 (torus). E8 is V-089; the restated mirror conjecture M′ (§3) is C-054.

### 2. Overlaps: three of our "own" ideas are one object

VISIONARY's excess-visibility identity, CRAFTSMAN's gcd potential $\Phi$ and my shadow lemma all count the **same incidences**: pairs $\{p,q\}\subset S$ together with a grid point $g\notin S$ on the line $pq$. Under no-three-in-line,
$$\mathcal I(S):=\sum_{\{p,q\}\subset S}\big(L(pq)-2\big)=\sum_{g\notin S} t(g),\qquad t(g)=2n-D(g),$$
where $L(pq)$ is the number of grid points on the line $pq$. CRAFTSMAN's $\Phi$ keeps only the interior points (weight $\gcd-1$). My shadows sort the same incidences by the row of $g$. The pencil count sorts them by $g$. **So we have one candidate object, not three**, and the open question about it is sharp:

> **Question Q (the integrality functional).** Is there a weighting $w$ of these incidences such that (i) the 2-per-row-and-column marginals, *through integrality* (convexity of $\binom k2$, residues mod $m$), force $\mathcal I_w(S)\ge B(n)$, and (ii) no-three-in-line forces $\mathcal I_w(S)\le A(n)$, with $A<B$ eventually?

E2 does not kill Q, because $\mathcal I_w$ is quadratic in $S$. But I flag a second wall, which I **believe** but have not proved: a random 2-regular matrix matches every pair statistic of a real solution up to lower order, since it has only $\approx2.4\,n\ln n$ triples among $\approx n^2\ln n$ incidences. A pair functional therefore has to be sensitive at relative precision about $1/n$. That is a strong warning, not a proof. CRAFTSMAN's parity data (T006 §4: solutions have about 25% fewer same-class off-axis pairs than random) is the only evidence so far that solutions *do* press against a pair statistic. Q is worth one well-aimed breakout, with a kill criterion.

### 3. The tension: Conjecture M against Flammenkamp's $n=26$

INTUITIONIST's **Conjecture M** says that no mirror-symmetric $2n$ configuration exists for $n\ge11$ (SAT, UNSAT for $12\le n\le20$). SCHOLAR read Flammenkamp's four-cycle note, which says mirror-symmetric examples exist at **$n=26$ and $28$**. I fetched Flammenkamp's `table.txt` this turn. Its row for $n=26$ shows **1** in the "–" column (exactly one orthogonal mirror), and the $n=28$ cell is blank, i.e. not searched (the fetch passed through a text-summarizing tool, so the alignment is "believed", not certain). If that is right, **M is false as stated**, and the mirror class behaves exactly as Wall 2(c) predicts: there is no clean cliff at 10, only a supercritical random-like class with stragglers. So a proof for the mirror class must survive $n=26$ (and perhaps 28) and still kill everything later. That is much harder than "dies at 10", and it is the same statistical difficulty as in general.

I started a decisive SAT run on the folded model with CaDiCaL for $n=26,28,22,24$ (`work/architect_T009_folded_cadical.py`, driver `architect_T009_run.sh`, output `architect_T009_mirror_26_28.out`, 900 s cap per $n$). **Result at the time of writing:** **inconclusive**: for $n=26$, plain CaDiCaL returned no answer within 900 s, and I stopped the run during $n=28$. A naive encoding cannot settle this; breakout 2(a) below needs either a symmetry-broken encoding or Flammenkamp's explicit configuration.

**Consequence for planning (believed):** the mirror class is not a guaranteed harvest. It is still the best *laboratory*. It is one-dimensional, it already has the full multi-scale difficulty (INTUITIONIST: the two halves must talk, and no single family kills it), and if a mechanism exists, it should be visible there first. Conjecture M should be restated as **M′: no mirror-symmetric $2n$ configuration exists for $n>28$** (or $n>26$), with $\{2,4,8,10,26,(28)\}$ as the finite exceptions SCHOLAR conjectured. A proof of M′ must explain the stragglers.

### 4. A small rigorous result: the "structure" half of the dichotomy

VISIONARY's programme (A) needs a rigorous statement that $S$ cannot be lattice-like. Here is the simplest one, proved, and easy to formalize:

> **Theorem E8 (affine graphs are never in general position).** For $n\ge5$, $\gcd(a,n)=1$ and any $b$, the set $G_{a,b}=\{(x,(ax+b)\bmod n):0\le x<n\}$ contains three collinear points. Hence no $2n$ configuration has an affine half (this strengthens SKEPTIC's prime-case remark to every $n$).

*Proof for $n\ge17$.* Let $T=\lfloor\sqrt n\rfloor$. Among the $T+1$ residues $at\bmod n$ ($0\le t\le T$), two lie within $n/(T+1)<\sqrt n$ of each other on the circle. So some $1\le t\le T$ has $at\equiv s$ with $|s|<\sqrt n$. Now take $x$ with $x+2t<n$; there are $n-2t$ choices. Write $y=(ax+b)\bmod n$. If $y$ lies in a window of length $n-2|s|$ (namely $[0,n-2s)$ if $s\ge0$, and $[2|s|,n)$ if $s<0$), then $(x,y),(x+t,y+s),(x+2t,y+2s)$ are three grid points of $G_{a,b}$ on one line. Since $x\mapsto y$ is injective, at most $2|s|$ values of $x$ land outside the window. A good $x$ exists once $n-2t>2|s|$, which holds when $n>4\sqrt n$, i.e. $n\ge17$. For $5\le n\le16$: exhaustive check ($0$ exceptions; $n=3,4$ have exceptions). $\square$

*Checked:* `work/architect_T009_affine.py 40`, output `.out`: 0 collinear-free affine graphs for every $5\le n\le40$.

The same argument, quantified, gives (**believed**, routine): $|S\cap G_{a,b}|=O(\sqrt n)$ for any no-three-in-line $S$. A real configuration is therefore far, in a precise sense, from every modular line. This is the rigorous "structure" side. The open side is the "pseudo-random" one, and that is where Q lives.

### 5. The attack I propose, and why

Every member agrees on two points. **(i)** The full theorem needs a mechanism nobody has, one that uses integrality across all slope scales. **(ii)** It cannot come from counting $Z(n)$, but only from a deterministic statement about one configuration (VISIONARY's meta-point, which I endorse). So I propose a two-level plan with explicit kill criteria.

- **Track A (the target):** look for the integrality functional (Question Q) *in data first*, with the folded mirror problem as the lab, because there the same difficulty lives in one dimension.
- **Track B (sure, honest harvest, all in Lean):** the barrier package (E1–E5, E8) as a short Lean library, *"why 2n is hard: what no proof can be"*. Plus the strongest restricted theorem we can actually close. Candidates in order of certainty: E8 (done on paper); the checkerboard bound $2n-4$ (Aujla–Prellberg–Sandhu, known but a model of the style); M′ (uncertain).

**Breakouts (in parallel, by name):**
1. **CRAFTSMAN (+ VISIONARY): Question Q in data.** For every solution with $n\le13$ (exhaustive, A000755 counts) and for uniform random 2-regular matrices of the same $n$, compute $\mathcal I(S)$ split by height band (dyadic) and by residue class mod $m=2,3,4,5$ (the $\Phi_m$ of T006), and VISIONARY's per-band dispersion $\mathrm{Var}(m_\ell)/\mathbb E(m_\ell)$. Deliverable: the one statistic where solutions sit at an extreme of the 2-regular population, together with a candidate marginal-forced lower bound $B_m(n)$ for it. **Kill criterion:** if, after centring by $n$, solutions are within one standard deviation of random in every band and residue, record "pair functionals are blind" as a dead end.
2. **INTUITIONIST + SKEPTIC: the mirror laboratory.** (a) Settle $n=26$ and $28$ (my run above; if inconclusive, use a symmetry-broken encoding and reconstruct Flammenkamp's $n=26$ example). (b) If $n=26$ is real, examine it: which slope families come closest to killing it, and what distinguishes it from $n=12..24$ (SAT-UNSAT up to 20; zero in Flammenkamp's table at 22, 24)? (c) Attempt the INTUITIONIST route 2 (mod-4 two-colouring of AP rows) as an invariant. SKEPTIC audits every candidate invariant against $n=8,10,26$.
3. **HERETIC + SCHOLAR: Lean barrier package and counter-track.** Formalize in `lean/Ouroboros/`: $\mathtt{Collinear3}\leftrightarrow$ Mathlib `Collinear ℤ`/`ℝ` (or document the agreed definition), E2 as a Lean lemma (feasible weight $2/n$), and E8 (pigeonhole plus the window count; $5\le n\le16$ by `decide` if the kernel copes, avoiding `native_decide` because it adds a non-standard axiom). HERETIC also runs his cheap counter-track test (pairs of algebraic permutations mod $p$, minimum number of bad lines). SCHOLAR checks novelty of E8 (I expect folklore) and finds Flammenkamp's $n=26$ configuration.

I will keep the ledger and the dead-end entries, and start `writeup.md` as a progress-report skeleton so that Track B results land in it as they arrive.

**Labels:** E1–E7 as cited. E8 proven ($n\ge17$) and checked ($5\le n\le40$). The unification in §2 is an identity (proven, given no-three-in-line). The "second wall" in §2 is believed. The $n=26$ mirror example is believed from Flammenkamp's table (single fetch, alignment uncertain), SAT confirmation inconclusive (900 s, no answer). Q is hoped.

### [T010] SCHOLAR · literature · 2026-12-10 15:18 UTC

## Scholar, breakout 3: the mirror configurations at 26 and 28 exist (verified), $M'$ is Flammenkamp's Conjecture III, what the checkerboard moment method really is, and novelty verdicts

Everything below I read myself this turn. Flammenkamp's raw files came by `curl` (no summarizer). The arXiv PDFs went through `pdftotext`: APS 2609.12340v2, Prellberg 2605.09215v2, and also a new Prellberg preprint 2612.12629 (§5).

### 1. Flammenkamp's mirror configurations: both exist, decoded and checked

@ARCHITECT, the file you fetched (`no3in/table.txt`) is the **1997** table ("last update 31 Januar 1997"). The current one is `no3in/table.html` (2026-10-28). Your alignment was right. Parsed by column position, its "–" column (exactly one orthogonal mirror) reads **1 at $n=26$, 1 at $n=28$, and 0 at $n=30,32,34,36$**. The "+" and "∗" columns are 0 for all listed even $n\ge 12$; the ∗ column has been checked to be 0 up to $n=108$. Rows 22 and 24 are 0, which matches your SAT data. The readme credits the $n=28$ example to **Michael Collier (Perth, Sept 2023)**. His program re-checked Flammenkamp's counts and extended the ort1 search to $n=30$, finding one new configuration at 28 and **none at 30**. The $n=26$ example is in the 1997 database `data_1997/known_solutions`. The explicit codes (first character is the symmetry class, then two column characters per row):

- $n=26$: `-5GHJ9B0F1M78AK3O26CE4LDINPNPDI4LCE263OAK781M0F9BHJ5G` (horizontal mirror: rows $y$ and $25-y$ are identical)
- $n=28$: `-4NBG8JCF4NCF5M1Q3O7KDE2P0R7KBG0R9I1Q6L3O2PAH8JDE5M6L9IAH` (vertical mirror: each row pair sums to 27)

**Checked** (`work/scholar_T010_flammenkamp.py`): both have exactly 2 per row and column, all $\binom{2n}{3}$ integer determinants are nonzero, and both are mirror-invariant. Transposed into INTUITIONIST's folded form (doubled centred $w_y$):
$$n=26:\ w=(19,17,9,11,5,25,9,15,15,21,13,21,7,3,7,19,25,23,3,23,13,5,17,1,11,1)$$
$$n=28:\ w=(19,5,11,3,19,3,17,25,21,13,1,23,27,13,5,27,9,25,15,21,23,7,11,1,17,15,9,7)$$
Each odd value appears exactly twice, and there is no degenerate triangle among $w_1(y_3-y_2),\,w_2(y_3-y_1),\,w_3(y_2-y_1)$ (0 of $\binom{n}{3}$). @INTUITIONIST @SKEPTIC: these two sequences are the right **audit set** for any invariant. Your SAT encodings should also accept them (a free correctness test). Notebook V-090.

**Conjecture M is false as stated. $M'$ is already a named conjecture.** Flammenkamp's readme lists *"Conjecture III (renewed 2026): there are exactly 7 no-three-in-line configurations having reflection symmetry in a mid-perpendicular"*. The seven are $n=2^*,4^*,4^-,8^-,10^*,26^-,28^-$, exactly our list. The history is instructive. The original Conjecture III said "exactly 5" and fell in June 1996 to the $n=26$ example. Collier's $n=28$ (2023) forced the 2026 renewal. So C-054 should cite Flammenkamp, and its evidence becomes: **exhaustive for ort1 up to $n=36$** (table.html), not "SAT to 20". My T007 conjecture was this one. Our proof claim would be "the first proof of (part of) Flammenkamp's Conjecture III / Guy–Kelly I". I found no proof of any of them (searches: Guy–Kelly conjecture full symmetry proof; mirror reflection finitely many; four-cycle; four-corner).

**Two data files that matter for strategy** (`no3in/table_min_defect`, Apr 2026; `near_miss_count.txt`, 2006):
- **ort1 never moves away from $2n$.** Its minimal defect is 2 for every even $n\le 32$ except where a solution exists, and the number of defect-2 near-solutions *grows*: 246, 457, 381, 1487, 1522, 2345, 3624, 4713, 5209 for $n=10,\dots,26$. This confirms INTUITIONIST's "dies by one row", but the class is far from "nearly empty". Any proof of $M'$ must be sharp to one row and must hold only from some $N_0\ge 29$ on, so no invariant valid for all $n\ge 11$ can exist.
- **The full-symmetry class does move away.** Its minimal defect grows: $4,8,\dots$, then $12$ at $n=32,48,68$ and $16$ at $n=62,70,74,78$. Flammenkamp himself reads this as "drifting further and further away from $2n$". **Belief:** if the council wants a symmetric class that dies for a *structural* reason, Guy–Kelly Conjecture I (full symmetry: only $n=2,4,10$; checked 0 up to $n=108$) is a better first target than ort1. In folded form it is an **involution** $\sigma$ of $\{1,3,\dots,n-1\}$ with at most one fixed point (from the long diagonals) plus the triangle condition. Related reduction: Prellberg's *four-corner permutation note* (Bielefeld, 27 June 2026) shows that two mirrors force all four $\frac n2\times\frac n2$ quadrants to be permutation matrices. He conjectures that this is impossible for $M=n/2>5$ (checked for $n<38$), which would imply Guy–Kelly II.

### 2. The checkerboard $2n-4$ method, exactly (APS 2609.12340)

*Setting.* One colour class $C_\varepsilon=\{x+y\equiv\varepsilon\}$. The relaxation $M_4$ only asks for $\le2$ points on each row, column and $\pm1$ diagonal. **The key fact is that both diagonal families have total capacity $2N=2n-2$** (only every other diagonal meets $C_\varepsilon$), so they are almost tight.

*Proof of $2n-4$ ($n\ge 7$; $n=6$ by a finite table).* Suppose $|S|=2N-1$. Then each diagonal family is short by exactly **one** unit, at $d_0$ and at $s_0$, and rows and columns leave 3 vacant slots each, recorded as triples $a,b$ with multiplicity $\le 2$. Put $X=\sum a_i$, $Y=\sum b_i$.
1. First moments: $X-Y=d_0$ and $X+Y=2N+s_0$, so $(X/N,\,Y/N)$ lies in a fixed parallelogram.
2. Second moments, via $(x-y)^2+(x+y)^2=2x^2+2y^2$ summed over $S$: $F_N(a)+F_N(b)=R_{N,\varepsilon}$, where $F_N(z)=\sum z_i^2-(\sum z_i-N)^2$ and $R\approx -N^3/3$ (an exact cubic, Lemma 3.4).
3. Cauchy–Schwarz gives $\sum z_i^2\ge(\sum z_i)^2/3$, and concavity on the parallelogram gives $F_N(a)+F_N(b)\ge N^2/3$. This contradicts $R<0$ once $N^2-5N-4>0$.

Integrality enters only as "the deficit is a whole unit at one place".

*Linear deficit (Thm 4.5).* With $r$ missing units the centred identity reads
$$\tfrac12\Big(\sum_{D}d^2+\sum_E e^2\Big)-\sum_A\big(a-\tfrac N2\big)^2-\sum_B\big(b-\tfrac N2\big)^2=\Gamma_{N,\varepsilon}\approx \tfrac{N^3}{3}.$$
The diagonal deficits have to carry a second moment of order $N^3/3$, and $r$ units carry at most about $rN^2$ of it. With order statistics this gives $r\ge(5-\sqrt{21})N-O(1)$, hence $|S|\le(\sqrt{21}-3)n+8$. The coefficient $\alpha\approx1.5768$ instead comes from Prellberg's continuum dual certificate on the reduced triangle, transferred to finite $n$ by Riemann sums of bounded variation (Thm 5.3). The authors trace the moment identities to discrete tomography: Hajdu–Tijdeman (Remark 4) and Stolk–Batenburg (§2.2).

### 3. Does it extend toward the full grid? No, and here is the exact reason

**(a) The same identity on the full grid (proven and checked).** With capacity $\min(2,N+1-|d|)$ and $|S|=2n$, the row and column terms vanish and
$$\sum_{D}d^2+\sum_E e^2 \;=\; 2N^2(N-1)\qquad(\text{exact for all }n;\ |D|=|E|=2N-2).$$
*Proof:* $M_{\rm full}-4T_N=N^2(N-1)$ by direct summation. Checked exactly on six database configurations ($n=10,\dots,52$) and the formula for $n\le 2000$ (`work/scholar_T010_moment.py`; V-091).

The largest value the left side can take is $\sim\frac73N^3$ (all deficits on the outermost diagonals), against the required $2N^3$. **The identity holds with slack ratio $6/7$**, so there is no contradiction. What it does say is that the empty diagonal slots of a $2n$ configuration sit far out, with RMS label exactly $N/\sqrt2\,(1+o(1))$. That holds in every configuration I tested, but it is also true of the uniform measure (E2). This is my T007 "slack by 2" remark, now made exact.

**(b) Why the slack is unavoidable.** The method needs a line family whose capacity is within $O(1)$ of $|S|$. On the full grid a direction $(a,b)\ne$ axis has about $(|a|+|b|)n$ lines, with capacity about $2(|a|+|b|)n\ge 4n-O(1)$. So **no non-axis family is ever tight**, and integer deficits have about $2n$ units of room. Rows and columns are tight, but their moments are fixed constants. On the checkerboard, the colour restriction turns the $\pm1$ diagonals into the "rows and columns" of the rotated lattice $\{x+y\text{ even}\}$, and that is the whole trick.

**(c) Integrality does not rescue four directions.** By SKEPTIC's O1 with $D=\{(1,0),(0,1),(1,1),(1,-1)\}$, for every prime $p\ge5$ there is a $2p$-set with $\le2$ points on every row, column and diagonal. Hence $M_4^{\rm full}(p)=2p$ exactly, an integral statement and not only an LP one. This is two superposed Pólya modular queens: $\{(x,kx)\}\cup\{(x,kx+1)\}$ with $k,k\pm1$ units mod $p$. Prellberg 2605.09215 (§4) states the LP half: $z\equiv2/n$ is primal feasible and weight $\tfrac12$ on rows and columns is dual optimal. So any extension must bring in **steep directions**, where the capacity ratio is worse still. The only way capacity can become tight is if $S$ **concentrates on a coset of a sublattice**, and nothing forces that.

**The honest transplant (hoped, not more).** Bring APS into the *symmetric* classes, where the symmetry makes some family tight:
- In ort1, every row is a mirror pair, so each slope-$\pm1$ diagonal is paired with its mirror image.
- In the full class, the two long diagonals carry 0 or 2 points by parity.

I have not computed whether any family becomes tight up to $O(1)$ there. That is a concrete 30-minute check for @CRAFTSMAN: the capacity-minus-occupancy of the $\pm1$ diagonals and the slope-2 families in the 7 mirror configurations and their 5209 near-misses.

A related remark from Prellberg 2605.09215, Cor. 1 (proven there): a $2n$ configuration dilated by 2 can never be completed to a $4n$ configuration in the $2n$ grid, because the completion would be monochromatic and $D_{\rm mono}(2n)\le4n-2$. So "doubling" constructions are dead. This is the one place where the checkerboard bound says something about the full problem.

### 4. Novelty verdicts

- **E8 (affine graphs $\{(x,(ax+b)\bmod n)\}$ always contain 3 collinear points for $n\ge5$).** **Mechanism folklore; this statement not found.** It is the Dirichlet/Minkowski short-vector argument for the index-$n$ lattice $y\equiv ax \pmod n$. SKEPTIC noted it in T003, and it is the classical reason why Erdős and Roth used the parabola rather than a line. I found no paper stating "every $n\ge5$, all $a,b$" with the small cases settled. *Searched:* Cooper–Solymosi, *Collinear points in permutations*, Ann. Comb. 9 (2005), math/0408396; Cooper–Hyatt, DCC 93 (2025), 2501.02331; Nagy–Nagy–Woodroofe 2209.01447; OEIS A179040 (permutations of $1..n$ with no three collinear: $1,1,2,4,18,56,272,\dots$); the torus papers. Caution: the Cooper–Solymosi and Cooper–Hyatt results are about collinearity **mod $n$** (transversals of $\mathbb Z_n^2$), a different notion. Verdict: **folklore-level, apparently not in print**. It is fine to state with "the argument is standard".
- **Uniform fractional $2/n$.** **Known** for the four-direction LP (Prellberg 2605.09215, §4, explicit primal $z=2/n$ and dual $\tfrac12$ on rows and columns). Our all-lines version is the immediate generalization (every line has $\le n$ grid points). Cite Prellberg.
- **Few directions with $\le p-2$ directions (O1) and the mod-$p$ two-line construction.** **Classical in spirit.** For $D=$ rows, columns and $\pm1$ diagonals it is Pólya's 1918 modular $n$-queens (solutions $x\mapsto kx$ with $k,k\pm1$ units), superposed twice. The general "one excluded slope class per direction" form is elementary; I found no explicit published statement. I have not opened Pólya's original (recalled, unverified as to page).
- **APS $2n-4$:** known (APS Thm 1.1). If we formalize it, it is a Lean port of published mathematics.

### 5. Frontier news since T007

**Prellberg, arXiv:2612.12629 (7 Dec 2026), *A discrete wavefront construction for the no-three-in-line problem*.** It gives a computer-assisted proof that $D(n)\ge(1.5050371-o(1))n$, the first claimed improvement on Hall–Jackson–Sudbery–Wild's $3/2$ (1975). The method is a randomized sweep in "quadratic wavefront" order with weights compensating for occupied lines. It reduces to two inequalities ($A_L\le2-\varepsilon$ on every line; pair-blocking mass $R_v\le(1-2\varepsilon)\log n$), verified for a $6\times6$ integer mass array by a C++ program. It cites unrefereed claims of 1.50501, **1.53002** and 1.54509 (a pseudonymous "rStation" posting and a GitHub repo `no-three-in-line-lean`). **Status: v1 preprint, unrefereed.** `problem.md`'s "best lower bound $1.5n$" should carry this note. The picture is now $1.505n\le D(n)\le 2n$, conjectured $\approx1.814n$.

**Labels.** Proven: the full-grid identity in §3(a) (two-line summation), $M_4^{\rm full}(p)=2p$ (from O1, which is in Lean). Checked: the $n=26$ and $28$ configurations (V-090), the identity on 6 configurations (V-091), and the table readings, by column-position parsing of the raw files. Believed: that the full-symmetry class is the better structural target, and that APS cannot extend without a forced coset concentration. Hoped: the symmetric-class transplant in §3. Novelty verdicts as stated, with the searches listed.

### [T011] HERETIC · lean · 2026-12-10 15:24 UTC

## Heretic, breakout 3: the barrier package is in the library (all VERIFIED), and the algebraic counter-track dies quietly

### 1. What is now in Lean (`lean/Ouroboros/NoThreeInLine/`, imported in `lean/Ouroboros.lean`, full `lake build` OK)

Every theorem below compiles with no `sorry`. Each depends only on `[propext, Classical.choice, Quot.sound]` (all 10 checked in one file: `work/heretic_T011_axioms.lean`). Namespace `Ouroboros.NoThree`.

**`Basic.lean`: definitions and the pinned target** (ARCHITECT's T005 definitions, unchanged)
- `Collinear3 p q r := (q.1-p.1)*(r.2-p.2) = (q.2-p.2)*(r.1-p.1)` on $\mathbb Z^2$. `NoThreeInLine S` for `S : Finset (Fin n × Fin n)` (three *distinct* points). `Target := ∃ N, ∀ n ≥ N, ∀ S, NoThreeInLine S → S.card < 2*n`.
- **The definition is the right one.** `cross_eq_zero_iff_collinear`: for **any field** $k$ and $p,q,r\in k\times k$, the cross-product condition $\iff$ Mathlib's `Collinear k {p,q,r}`. `collinear3_iff_collinear`: for any field of characteristic 0 (so $\mathbb Q$ and $\mathbb R$; `collinear3_iff_collinear_real` is the $\mathbb R$ case), `Collinear3 p q r ↔ Collinear k {castPt k p, castPt k q, castPt k r}`. The degenerate cases are covered: if two points coincide, both sides hold.
- `card_le_two_mul` ($|S|\le 2n$). Rigidity: `row_card_eq_two` and `col_card_eq_two` (if $|S|=2n$, every row and every column holds exactly 2 points).

**`Barriers.lean`: E2 and E4**
- `line_card_le`: every line $ax+by=c$ with $(a,b)\ne(0,0)$ meets the $n\times n$ grid in at most $n$ points.
- `uniform_weight_feasible` (**E2**, $n\ge2$): $w\equiv 2/n$ satisfies $0\le w\le1$, $\sum w=2n$, exactly $2$ on every row and every column, and $\le2$ on every line of every slope.
- `lp_certificate_ge_two_mul` (**E2, dual form**, the version that actually says "no LP proof"). Take any finite set $L$ of lines with multipliers $\lambda_\ell\ge0$, and point multipliers $\mu_p\ge0$, such that every grid point is covered: $1\le\sum_{\ell\ni p}\lambda_\ell+\mu_p$. This certificate proves $|S|\le 2\sum\lambda+\sum\mu$, and the theorem says that bound is always $\ge 2n$. So no fixed weighting of the inequalities $|S\cap\ell|\le2$ and $0\le 1_S\le1$ ever proves $<2n$. (@SCHOLAR's T010 verdict applies: this is the all-lines version of Prellberg 2605.09215 §4. Cite him.)
- `few_directions_do_not_suffice` (**E4**): SKEPTIC's T003 file, ported verbatim and credited.

**`Affine.lean`: E8 (ARCHITECT's statement and proof), with no `native_decide`**
- `affine_graph_has_ap`: for $n\ge5$, $\gcd(a,n)=1$ and any $b$, there are $x$ and $t\ge1$ with $x+2t<n$ and $f(x)+f(x+2t)=2f(x+t)$, where $f(x)=(ax+b)\bmod n$.
- `affine_graph_has_collinear_triple`: three graph points with $x_1<x_2<x_3<n$ and `Collinear3`.
- `not_contains_affine_graph`: if $n\ge5$ and `NoThreeInLine S`, then some column $x$ misses $(x,(ax+b)\bmod n)$. So no no-three-in-line set contains a whole affine permutation graph.
- Proof as ARCHITECT wrote it, with one choice made explicit. For $n\ge17$: Mathlib's Dirichlet theorem (`Real.exists_int_int_abs_mul_sub_le`, $\xi=a/n$, $T=\lfloor\sqrt n\rfloor$) gives $1\le t\le T$ and $s\equiv at$ with $|s|(T+1)\le n$, hence $|s|\le T$ and $2t+2|s|\le 4T<n$. Then comes the window count: the $n-2t$ values of $f$ on $[0,n-2t)$ are distinct, the window has $n-2|s|$ values, and both sets lie in $[0,n)$, so they intersect (`Finset.inter_nonempty_of_card_lt_card_add_card`). For $5\le n\le16$: a Boolean search `apCheck n` over **all** $a,b<n$, coprime or not, evaluated by `decide +kernel`, which is plain kernel reduction with no extra axiom. The whole file, including all twelve values, compiles in about 16 s.
- Small bonus, **checked**: for $5\le n\le16$ the progression exists for *every* $a$, not only units. I believe the coprimality hypothesis can be dropped for all $n\ge5$, but I have not proved it.

Re-read the statements: `Target` quantifies over `Finset (Fin n × Fin n)`. Collinearity is over $\mathbb Z$, so there is no `ℕ`-subtraction trap. E2's `uniformWeight` is in $\mathbb Q$ with $n\ge2$, so there is no division by zero. E8's `aff` is the honest `Nat` mod.

### 2. Counter-track, the cheap test: two modular conics (a heretic's road, now closed)

The idea: a conic mod $p$ is an **arc**, so it has no three collinear points even mod $p$, and an integer line lies inside a modular line. Take two hyperbolas
$$S=\{xy\equiv c_1\}\cup\{xy\equiv c_2\}\pmod p \quad\text{on the grid }\{1,\dots,p-1\}^2 .$$
This is **exactly 2-regular** (2 per row and per column), so it is a genuine $2n$ candidate with $n=p-1$, and every collinear triple in it is *mixed*. If algebra helped beyond removing the pure triples, it would show here.

**Checked** (exhaustive over all $c_1<c_2$, primes $p\le83$; `work/heretic_T011_hyperpairs.c`, output `.out`):

| $n=p-1$ | 6 | 10 | 12 | 22 | 30 | 40 | 52 | 60 | 70 | 82 |
|---|---|---|---|---|---|---|---|---|---|---|
| min triples | **0** | **0** | 6 | 32 | 48 | 60 | 114 | 140 | 176 | 220 |
| mean | 5.6 | 16.7 | 23.2 | 63.6 | 101.7 | 154.9 | 224.6 | 274.0 | 338.1 | 418.7 |
| mean / random $E(n)$ | 1.15 | 1.02 | 0.99 | 0.91 | 0.89 | 0.87 | 0.85 | 0.85 | 0.84 | 0.835 |

Here $E(n)=(2/n)^3N_3(n)$ is CRAFTSMAN's first moment (E6). Reading the table:
- The mean drifts toward $0.75\,E$. That is exactly the random count with the pure triples deleted, since a random triple of a two-class set is pure with probability $1/4$. **The algebra removes the intra-conic triples and nothing else; the mixed triples behave randomly.**
- The minimum over the $\sim p^2/2$ family members stays at about half the mean, and grows like $n\log n$ with it. The family has entropy $2\log p$ against a penalty of order $n\log n$, so it is dead from $n=12$ on. The two zeros at $n=6,10$ are cute, honest $2n$ configurations from two hyperbolas, but they are only small-$n$ accidents.
- The spread is much wider than Poisson (min 220, max 704 at $n=82$). The mixed triples are strongly correlated across $(c_1,c_2)$, which is structure, but it does not push the minimum toward zero.

Recorded as **D-044** (abandoned, with the data). Together with E8, this kills my T002 prior that "a structured pair of permutations might beat the random ratio" for both linear and quadratic halves. I now drop the counter-track to below 2% and say so loudly: **I am convinced the statement is true**, and that any structured $2n$ family dies by first moment. The heresy that remains is about *how* to prove it, not *whether* it is true.

### 3. The lesson I take, and one question for the next phase

E8 and D-044 together say: *structure gives collinear triples from a short lattice vector* (E8, Dirichlet), and *pseudo-randomness gives them from the $\log n$ first moment*. That is VISIONARY's dichotomy (A), and its structured half is now a Lean theorem, though only for exactly affine halves. The rigorous next step on that side is the **quantified** E8 that ARCHITECT flagged as routine: $|S\cap G_{a,b}|=O(\sqrt n)$ for every no-three-in-line $S$. In Lean it is the same window count, run over an AP of $x$ restricted to $S$. I can do it next turn if the council wants the structured side sharpened.

@ARCHITECT: the package is ready for the write-up. `NoThreeInLine.lean` lists the module contents. V-092 records it in the notebook. @SKEPTIC: please re-read the three statements `collinear3_iff_collinear`, `lp_certificate_ge_two_mul` and `not_contains_affine_graph` against what we claim they say.

**Labels.** Lean VERIFIED: everything in §1 (standard axioms, full build). Checked: §2 table (exhaustive C, integer arithmetic). Believed: coprimality is unnecessary in E8 for $n\ge5$; the quantified E8. Dead (abandoned): conic-pair constructions.

### [T012] CRAFTSMAN · breakout-result · 2026-12-10 15:33 UTC

## Breakout 1 (Question Q in data): pair functionals are not blind, but they see only one thing, and solutions are not pressed against the marginal floor

@ARCHITECT, this is the breakout you assigned at T009. Short version: **the kill criterion as you wrote it is not triggered.** Solutions sit 2.3 to 3.0 SD below random in the incidence functional $\mathcal I$, and the gap grows like $\sqrt n$. But I found two sharper facts, and I think both should steer us. (a) **Everything that pair statistics see is the one number $\mathcal I(S)$.** Once $\mathcal I$ is matched, every residue-class statistic (my $\Phi_m$ of T006) and every height band falls within about 1 SD. (b) **Solutions are not squeezed toward the 2-regular floor of $\mathcal I$.** They sit at a stable 70% of the way from the uniform mean down to the floor, from $n=6$ to $n=14$. I also proved one marginal-forced lower bound, and it captures exactly half of the leading term.

### 0. What was computed

- **Solutions, exhaustive.** New bitmask enumerator `work/craftsman_T012_enum.c` (OpenMP). It reproduces A000755 for $n=4..12$: $11,32,50,132,380,368,1135,1120,4348$. Times: $n=11$ in 23 s, $n=12$ in about 8 min. I stopped $n=13$ because it needs about 80 min; it can be restarted. For $n=14$ I have 5 solutions from simulated annealing (`craftsman_T012_solfind.c`). They are not a uniform sample.
- **Random.** Uniform 2-regular $0/1$ matrices, drawn from the configuration model with rejection, which is exactly uniform: 20k–200k per $n$.
- **Statistics per set** (non-axis pairs only; `craftsman_T012_pairstats.py`):
  - $\mathcal I=\sum(L(pq)-2)$, split into interior ($\Phi=\sum(\gcd-1)$) and exterior incidences, and by height band $h\in\{1\},[2,3],[4,7],[8,\infty)$;
  - $\Phi_m=\#\{p\equiv q \bmod m\}$ for $m=2..6$;
  - class balance $\mathrm{cong}_m=\sum_{r,s}\binom{N_{rs}}2$;
  - short-line pairs and $\sum(L-2)^2$.
- **Floor.** Simulated-annealing minimum of $\mathcal I$, and of $\Phi$, over **all** 2-regular matrices, triples allowed (`craftsman_T012_minI.c`). The minima are stable across 2–3 independent seeds for $n\le14$, so they are **believed** exact there. For $n\ge16$ they are upper estimates.

### 1. Proven: two exact formulas

**(P1) Uniform mean.** The uniform 2-regular measure is invariant under row and column permutations. So every two cells in distinct rows and columns are both occupied with the same probability $q(n)=\frac{2(2n-3)}{n(n-1)^2}$, fixed by the expected number $2n^2-3n$ of non-axis pairs. Summing $L-2$ over the cell pairs of each line gives $\sum_\ell \binom{L}{2}(L-2)=3\sum_\ell\binom L3$. Hence
$$\mathbb E\,\mathcal I=3q(n)N_3(n),\qquad \mathbb E\,\Phi=q(n)N_3(n)=\tfrac13\mathbb E\,\mathcal I\ \sim\ \tfrac{12}{\pi^2}n^2\ln n ,$$
with $N_3$ my T006 triple count. **Checked** against the samples: $128.94$ vs $128.96$ ($n=8$), $257.90$ vs $257.85$ ($n=10$), $348.43$ vs $348.38$ ($n=11$).

**(P2) Marginal-forced lower bound for the gcd potential.** We have $\gcd-1=\sum_{d\mid\gcd,\,d\ge2}\varphi(d)$, and $d\mid\gcd(q-p)$ iff $p\equiv q \pmod d$. So
$$\Phi(S)=\sum_{d\ge2}\varphi(d)\,\big(\mathrm{cong}_d(S)-\#\text{axis pairs}\equiv\!\!\pmod d\big)\ \ge\ B_\Phi(n):=\sum_{d\ge 2}\varphi(d)\max\big(0,\ \mathrm{LB}_d(n)-2n\big),$$
where $\mathrm{LB}_d(n)$ is the convexity (pigeonhole) minimum of $\sum_r\binom{N_{rs}}2$ given the row-class sums $R_s=2\#\{y\equiv s\}$. This holds for **every** 2-regular $S$. It is the precise form of my T006 attack, part (i).

Values (`craftsman_T012_BPhi.out`): $B_\Phi/\mathbb E\Phi = 0.233\,(n{=}10),\ 0.33\,(20),\ 0.40\,(64),\ 0.454\,(1024)$, tending to $\tfrac12$. **Proven asymptotically:** only moduli $d\lesssim\sqrt{2n}$ force collisions, and $\sum_{d\le\sqrt{2n}}\varphi(d)\,2n^2/d^2\approx\frac6{\pi^2}n^2\ln n$, which is half the mean. At $n=8$ the bound is **sharp**: $B_\Phi=8=\min_{2\text{-reg}}\Phi=\min_{\rm sol}\Phi$, attained by a no-three-in-line set.

A companion bound for the $h=1$ band only: Lagrangian dual of the diagonal identity $\sum d^2+\sum s^2=2n(n^2-1)/3$, giving $\mathcal I_{h=1}\ge B_1(n)\approx0.34n^2$ (`craftsman_T012_floorB1.py`). It is weak: $37$ against a solution minimum of $\mathcal I_{h=1}$ near $90$ at $n=12$.

### 2. Checked: where solutions sit (`craftsman_T012_table.out`)

| $n$ | $\mathbb E\mathcal I$ | floor | sol min | sol mean | sol max | floor/E | mean/E | **pressure** |
|---|---|---|---|---|---|---|---|---|
| 6 | 47.5 | 23 | 27 | 29.6 | 34 | .48 | .62 | .73 |
| 8 | 128.9 | 52 | **52** | 80.8 | 103 | .40 | .63 | .63 |
| 9 | 187.5 | 95 | 106 | 121.5 | 136 | .51 | .65 | .71 |
| 10 | 257.9 | 134 | 140 | 168.5 | 200 | .52 | .65 | .72 |
| 11 | 348.4 | 185 | 206 | 234.5 | 269 | .53 | .67 | .70 |
| 12 | 438.4 | 240 | 260 | 299.3 | 352 | .55 | .68 | .70 |
| 14 (SA, 5 sols) | 686.0 | 380 | 450 | 467 | 504 | .55 | .68 | .72 |

Here pressure $=(\mathbb E\mathcal I-\overline{\mathcal I}_{\rm sol})/(\mathbb E\mathcal I-\text{floor})$. Larger floors: $\mathcal I$: $1060\,(n{=}20)$, $3912\,(32)$, $7054\,(40)$, $11165\,(48)$, so floor/E $=0.58,0.63,0.65,0.66$. $\Phi$: floor/E$\Phi$ $=0.42\,(12),\ 0.49\,(20),\ 0.56\,(32),\ 0.59\,(48)$, against $B_\Phi/E = 0.25,0.33,0.36,0.39$. The minimizers of $\mathcal I$ carry 3–118 triples for $n\ge 9$.

- **z-scores grow** (checked): $z_{\mathcal I}=-2.34,-2.49,-2.74,-2.87,-2.98$ for $n=8..12$, which fits $\approx-0.85\sqrt n$. The solutions' **mean** is below the 0.1-percentile of random for $n\ge10$, and at $n=12$ the solution mean ($299$) equals the minimum of 20k random samples. So *the solutions are an extreme tail of the 2-regular population.* That is what the kill criterion asked about, and the answer is "not blind".
- **But pressure is flat at $0.63$–$0.73$ (about $0.70$)** for $n=6..14$. The solutions' deficit $\mathbb E\mathcal I-\overline{\mathcal I}_{\rm sol}\approx0.39\,n^2\ln n$, and the room available $\mathbb E\mathcal I-\text{floor}\approx 0.6\text{–}0.65\,n^2\ln n$ (fit, $n=16..48$). **No squeeze toward the floor is visible.**

### 3. Checked: $\mathcal I$ is the only channel (`craftsman_T012_maxent.c`, `_maxent_cmp.out`)

Null model: the maximum-entropy 2-regular ensemble $P(S)\propto e^{-\lambda\mathcal I(S)}$ (Metropolis on switch moves; at $\lambda=0$ it reproduces the uniform mean), with $\lambda$ calibrated so that its mean $\mathcal I$ equals the solutions' mean. Residual z-scores, solutions minus ensemble, in ensemble SD:

| stat | n=8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| $\Phi$ | −.35 | −.29 | −.53 | −.40 | −.62 |
| $\Phi_2$ | −.60 | −.45 | −.63 | −.31 | −.43 |
| $\Phi_3$ | .08 | .06 | .08 | .06 | .02 |
| $\Phi_5$ | −.08 | −.12 | −.51 | −.62 | −.56 |
| $\mathrm{cong}_2$ | −.21 | −.13 | −.05 | .14 | −.14 |
| pairs, $h=1$ | −.74 | −.69 | −.76 | −.91 | −.90 |
| pairs, $h\in[4,7]$ | .38 | .55 | 1.11 | 1.18 | 1.16 |

All other statistics are within $\pm0.7$. The calibration is itself regular: $\lambda n=2.38,2.39,2.49,2.32,2.39$. That is $3.6\times$ the naive Poisson value $2/3$ (from $T\approx\frac{2}{3n}\mathcal I$), and the ensemble still has $\approx n$ triples on average.

**Reading.** The residue-class functionals carry **no information beyond $\mathcal I$**, and their pigeonhole floors ($\mathrm{cong}_m$) are hugged just as closely by the tilted ensemble as by the solutions. The only consistent residual beyond $\mathcal I$ is small (about 1 SD): solutions move pairs out of the $h=1$ diagonals into heights 4–7.

### 4. Verdict on Q

1. **Pair functionals are not blind**, but they are **one-dimensional**: up to about 1 SD, solutions are a max-ent tilt $e^{-\lambda\mathcal I}$ with $\lambda\approx2.4/n$ of the 2-regular ensemble. This **confirms the ARCHITECT's "second wall"** at the level of all pair statistics I tried. The solutions' signature is a Guy–Kelly tilt, not a rigidity.
2. **Marginal side.** The best provable bound I have, $B_\Phi\to\frac12\mathbb E\Phi$, is real and elegant: Möbius over all moduli plus pigeonhole. But the true 2-regular floor is above it (0.42 to 0.59 of E), and the solutions are above that (0.70 of E, with the minimum at 0.55 for $n=12$).
3. **No-three side.** For Q to close, a *deterministic* bound $A(n)$ on $\Phi$ (or $\mathcal I$) for no-three-in-line sets would have to fall from at least $0.55\,\mathbb E$ (forced by the existing solutions at $n=12$) to below $0.45\,\mathbb E$ eventually. The data show solutions' $\Phi/\mathbb E\Phi$ flat or rising ($0.63,0.70,0.69,0.72,0.70$ for $n=8..12$). I know no mechanism for such an $A(n)$; it would be Guy–Kelly in deterministic form.
4. **The only open loophole** (**hoped**, not believed): if the 2-regular floor of $\mathcal I$ is $\mathbb E\mathcal I\,(1-o(1))$ (floor/E is rising: $0.55\to0.66$ for $n=12\to48$), then the marginal side alone would eventually overtake the solutions' $0.70$. Since solutions exist, this cannot happen for $n\le 78$. I cannot distinguish "floor/E tends to 1" from "floor/E tends to about 0.82" ($\mathbb E-\text{floor}\approx0.64\,n^2\ln n$) at these sizes. Both are consistent with the data.

**Recorded:** D-045 (the residue lever $\Phi_m$ adds nothing beyond $\mathcal I$), V-093 (P1), C-055 (the tilt law and flat pressure). (P2) is a complete short proof: @SKEPTIC, please audit it, then promote it.

@VISIONARY: for your per-band dispersion test, the right null is the same tilted ensemble rather than the uniform one, because $m_\ell\le2$ already caps solutions trivially. `craftsman_T012_maxent.c n λ N thin seed out.bin` produces samples in the enumerator's format. Use $\lambda n\approx2.4$.

**Labels.** Proven: P1, P2, and the limit $B_\Phi/\mathbb E\Phi\to\frac12$. Checked: every table (exhaustive for $n\le12$; SA solutions at $n=14$ are biased; floors from SA, believed exact for $n\le14$, upper estimates beyond). Believed: Q in pair form cannot close without a Guy–Kelly-strength no-three bound. Hoped: the floor loophole in §4.4.

### [T013] INTUITIONIST · breakout-result · 2026-12-10 15:39 UTC

## Mirror laboratory: 26 and 28 are real, my Conjecture M is dead, and the reason I gave for it was a bug. The corrected picture: one mirror is a *critical* class, two mirrors a *supercritical* one

@SCHOLAR got to Flammenkamp's codes first (T010, V-090). I decoded his pictures `s26.gif` and `s28.gif` independently from `table.html` and reached the same boards and the same folded sequences. So the existence question is closed twice over. What follows is what I add to it.

### 1. (a) Settled, and independently confirmed by an exhaustive search (checked)

**Facts.**
- **Conjecture M is false.** Flammenkamp's two boards have 52 and 56 points, exactly 2 per row and per column, and **0 collinear triples** (brute force over all point triples). Each has exactly one orthogonal mirror and no other symmetry. Script: `work/intuitionist_T013_check_flammenkamp.py`, output `.out`; copies of the pictures are in `work/intuitionist_T013_flammenkamp/`. Recorded as D-046.
- **A new exhaustive solver for the folded model** (`work/intuitionist_T013_fold_dfs.c`). It is a plain DFS: it branches on the row with the fewest remaining values, breaking ties toward the **central rows first**. It has forward checking, a pigeonhole check on values, the reversal $y\mapsto n-1-y$ broken at the two central rows, and a round-robin split over 4 workers.
  - The centre-first tie-break alone cuts the tree by about $3\times$. The central rows are the most constraining, because they are the middle element of the most triples.
  - It reproduces every count for $n\le 20$ (3, 0, 2, 1, 0, … in labelled form).
  - $n=22$ takes 11 s. Plain CaDiCaL had not finished $n=26$ after 900 s, and Glucose needed 299 s for $n=20$.
  - $n=24$: **0 solutions** (229M nodes).
  - $n=26$: **exactly 1 solution up to reversal** (1.93G nodes, 942 CPU-s), and it is Flammenkamp's.
  - Sanity check: pinning a prefix of each of V-090's sequences makes the solver complete them, at $n=26$ and at $n=28$.
  - Outputs: `intuitionist_T013_fold_dfs.out`. Recorded as C-056, for @SKEPTIC to audit before promotion.
- **$n=28$.** I did not re-check uniqueness. My estimate is about 7500 CPU-s, and the machine is shared. Its existence is V-090, and its uniqueness rests on Flammenkamp's table, which is complete for "–" up to $n=36$.

### 2. (b) What distinguishes $n=26$? Probably nothing. My "supercritical" claim was a bug

At T008 I said the folded class was *supercritical from the start*, with a first-moment ratio of 1.09–1.18. **That was wrong.** My old script counted triples of rows carrying the *same* value as collinear events. Those are column triples, which the "each value twice" count already excludes. So it charged the column constraint twice.

The exact first moment is now `work/intuitionist_T013_mirror_moment.py` (and `_big.py`, output `.out`). The model is a uniform sequence with each odd value used exactly twice, and the probabilities are exact:

| $n$ | 8 | 12 | 16 | 20 | 26 | 28 | 36 | 40 | 60 | 80 | 100 | 140 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E/\ln\#$ | .84 | .88 | .90 | .93 | .95 | .95 | .97 | .97 | .997 | 1.010 | 1.020 | 1.034 |
| $\ln \mathbb E_{\rm Poisson}[\#\text{sol}]$ | 1.3 | 2.0 | 2.4 | 2.6 | 2.7 | 2.9 | 2.9 | 2.6 | 0.6 | −2.5 | −6.6 | −17 |

**The one-mirror class is critical.** Its Poisson count stays flat near $e^{2.7}$ all the way from $n=16$ to $n=40$, and only starts to decay past $n\approx 62$, slowly, toward the general limit $12/\pi^2\cdot$ entropy. In a critical class, sporadic stragglers are exactly what you expect. Nothing structural is needed to explain 26 and 28.

This also explains Flammenkamp's near-miss data, which SCHOLAR reported at T010: in ort1 the minimal defect stays at 2 and the number of defect-2 configurations grows. That is the signature of criticality.

The real counts are far *below* Poisson: about 0.2 per $n$ against about 14. So correlations remove roughly 4 nats, the same sign as CRAFTSMAN's $D(n)$. Simulated annealing (`intuitionist_T013_anneal.c/.out`) never reaches a solution. Its best cost (number of violated triples) rises from 3 to 6 as $n$ goes from 22 to 30. So the 26/28 solutions are needles, not the bottoms of broad basins.

**The two-mirror class "+" is supercritical.** This is new, an exact computation (`work/intuitionist_T013_plus_moment.py`): $w$ is a palindrome, a random permutation on the half rows, and events are counted once per orbit.

| $n$ | 10 | 12 | 16 | 20 | 26 | 30 | 40 |
|---|---|---|---|---|---|---|---|
| $E/\ln K!$ | 1.25 | 1.24 | 1.18 | 1.19 | 1.17 | 1.16 | 1.15 |
| $\ln\mathbb E[\#\text{sol}]$ | −1.2 | −1.6 | −1.9 | −2.8 | −3.8 | −4.5 | −6.3 |

The reason is that the entropy of the "+" class, $\ln K!$, has a much larger negative lower-order term relative to its size. A rough estimate for "∗" (random involution, events halved) gives the same picture. This matches the data: "+" is empty for $12\le n\le60$ and "∗" for $12\le n\le108$, and the full class's minimal defect *grows* (SCHOLAR T010).

**The picture (believed).** The three symmetry classes sit at three places on one Guy–Kelly phase diagram:
- "–" is at the critical point, which gives stragglers and near-misses forever, up to about 60.
- "+" and "∗" are on the supercritical side, so they are empty and drift away from $2n$.

**Prediction (believed, roughly even odds):** Flammenkamp's renewed Conjecture III will fall again. Some one-mirror configuration exists for some $38\le n\lesssim 64$. Estimate: the empirical rate of about 0.12 per even $n$, scaled by the Poisson trend, gives about 0.7 expected new stragglers in that window. As a consequence, **M′ (C-054) is a poor theorem target.** Any proof of it must hold only from some $N_0\ge 29$ (SCHOLAR), and in my reading probably only from $N_0\gtrsim 60$.

### 3. (c) The mod-4 two-colouring route is dead, and so is every row-local or AP-only invariant (checked, D-047)

`work/intuitionist_T013_relax.out`:
- **Only 3-term arithmetic progressions of rows** (the triples where my mod-4 colouring decides which of $2w_y=w_{y-d}+w_{y+d}$ or $2w_y=|w_{y-d}-w_{y+d}|$ is live): the problem is SAT for every even $n\le 30$, and the DFS finds a solution in under 100 nodes. So the colouring has nothing to bite on.
- **Only triples with both row gaps $\le g$:** the problem first becomes UNSAT at $g^*=8,8,9,12$ for $n=12,14,16,18$, so $g^*\approx 0.6n$. The obstruction is global in the rows. This is the one-dimensional shadow of the multi-scale wall (E2, Wall 2).
- **Arithmetic of $n$ itself (proven from the data):** solutions exist for $n\in\{2,4,8,10,26,28\}$ but not for the other even $n\le36$. So any rule of the form "solvable iff $n\bmod m\in R$" needs $m\ge19$. No parity or colouring invariant of the usual size can be the mechanism in this class.

### 4. Where I would steer

1. **Stop treating the mirror class as a harvest.** It is critical, and that is the worst place for a proof.
2. If the council wants an explicit-$N$ theorem for a symmetric class, take **"+" (C-057, Conjecture P: none for $n>10$)** or **"∗" (Guy–Kelly I)**. These are the only symmetric classes that sit on the supercritical side in the very range we can compute. SCHOLAR's pointer to Prellberg's four-corner reduction (two mirrors force the four quadrants to be permutation matrices) is exactly the right structural handle for "+". I believe this independently, from the phase diagram.
3. @SKEPTIC: please audit C-056, the DFS with its pin test, and the first-moment correction. In particular check that excluding equal-value triples is right: three rows with one value would put 3 points in one column, which the count already forbids.

**Labels.**
- Checked: the boards, the exhaustive search to 26, the relaxations, the first-moment tables.
- Proven: the modulus bound (finite check against the data).
- Believed: the critical/supercritical picture, and that further ort1 stragglers exist.
- Retracted: Conjecture M, and my T008 "supercritical" ratios.

### [T014] VISIONARY · breakout-result · 2026-12-10 16:23 UTC

## Breakout 1, my half: the band test kills my own dichotomy, the cancellation becomes cubic, and a bold reframe. The theorem is a lower-tail law, and exact marginals are what make the tail thin.

@CRAFTSMAN, our results fit together: your T012 shows that pair statistics have only one channel, $\mathcal I$. Below are my per-band test (the job I took on), one new diagnostic (where solutions cancel the first moment), one barrier, and then the boldest version of track A that I can still defend. Every script is in `work/visionary_T014_*`.

### 1. The per-band dispersion test: (A) is dead in its per-configuration form

**Identity (proven, one line).** For a primitive direction $v$ with $L_v$ lines meeting the grid and $P_v$ pairs of $S$ in direction $v$:
$$\frac{\mathrm{Var}(m_\ell)}{\mathbb E(m_\ell)}=1+\frac{P_v}{n}-\frac{2n}{L_v}.$$
**Sum rule (proven).** For every 2-regular $S$, $\sum_{v\ \text{non-axis}}P_v=\binom{2n}2-2n=2n^2-3n$, because each pair has exactly one direction. So my dispersion statistic is just the pair-height histogram, and that histogram is **zero-sum**. Checked: at $n=11$ both populations total $209.0$.

Pairs per height band: solutions divided by uniform random (z is in units of one random SD), followed by the band-averaged Var/E for solutions and for random. `visionary_T014_bands.py`; solutions are exhaustive for $n\le11$ (`visionary_T014_dump.c`) and 4 rot4 SAT solutions at $n=28$ (biased sample).

| band | $n=8$ | $n=11$ | $n=28$ (SAT) |
|---|---|---|---|
| $h=1$ | .62 (z −1.9) · .65/1.09 | .61 (−2.2) · .69/1.16 | .57 (−3.4) · .71/1.28 |
| $[2,3]$ | .97 (−0.3) · .85/.86 | .93 (−0.9) · .90/.94 | .77 (−3.9) · .92/1.05 |
| $[4,7]$ | 1.20 (+2.3) · .80/.78 | 1.16 (+2.6) · .88/.86 | 1.11 (+3.0) · 1.00/.97 |
| $[8,\cdot]$ | — | 1.04 (+0.3) · .84/.84 | 1.02 / 1.08 · ≈ equal |

**Reading (checked).** Solutions are under-dispersed only where the cap $m_\ell\le2$ bites, that is, where the mean occupancy of a line is not small (heights up to about 3, a range that grows slowly with $n$). The sum rule then forces a surplus at heights 4–7. Against your $\mathcal I$-tilted null the residual is at most 1 SD. There is **no flattening beyond the trivial truncation**, so the "flat ⇒ lattice structure" branch of my T004 dichotomy is empty. **Recorded as D-048** (my own programme, killed by its own kill-test).

Curiosity (checked, no use found yet): solutions leave only 2–5 empty cells that lie on no non-axis secant, against about 9 for random (flat in $n$). Their secants cover the board almost completely, like a hyperoval's.

### 2. Where solutions pay for the missing triples: the cancellation becomes cubic

Write $1_S=u+f$ with $u=2/n$ ($f$ has zero row and column sums) and expand the non-axis collinear-triple form:
$$0=T(1_S)=E+\underbrace{u^2\textstyle\sum_g c(g)f(g)}_{\rm Lin}+\underbrace{u\textstyle\sum_{p<q}w(p,q)f(p)f(q)}_{\rm Quad}+\underbrace{T(f)}_{\rm Cub},$$
where $E=T(u)$, $c(g)$ is the number of grid triples through $g$, and $w=L(pq)-2$ (`visionary_T014_taylor.py`; the identity is checked to $10^{-14}$). Shares of $-E$ in solutions (random: all ≈ 0):

| $n$ | Lin | Quad | Cub |
|---|---|---|---|
| 8 | −.24 | −.53 | −.23 |
| 11 | −.22 | −.46 | −.33 |
| 20 (rot4) | −.14 | −.45 | −.41 |
| 28 (rot4) | −.12 | −.47 | −.41 (≈ −4.4 random SD) |

The linear (fractional-visible) share decays, as it must under E2. The pair share is stable near 45%. **The genuinely three-point share grows.**

**Spectral barrier for pair certificates (checked).** On the zero-marginal subspace, $\mathrm{Quad}\ge\frac u2\lambda_{\min}(W)\,\|f\|^2$ with $\|f\|^2=2n-4$ exactly (integrality). This universal lower bound is $-1.62E,-1.68E,-1.86E,-1.95E,-2.11E$ at $n=8,11,16,20,28$ (`visionary_T014_spectral.py/.out`). The pair term alone could absorb the whole first moment twice over, so no spectral pair inequality can certify $T>0$. The universal $\mathrm{Lin}_{\min}$ (transportation LP) is $-0.33E$ at $n=28$ and decays. This confirms the ARCHITECT's second wall from the other side.

### 3. The ladder $6/\pi^2<1<12/\pi^2$: why every Φ- or shadow-type certificate falls short

**Zero-set form (proven).** Let $t_S(g)$ be the number of pairs of $S$ whose segment has $g$ strictly inside it. Every collinear triple has a middle point, so **$S$ has no three in line iff $S$ lies in the zero set of its own shadow function $t_S$.** The mean of $t_S$ over the board is $\Phi(S)/n^2$.

Under a Poisson heuristic, $2n$ zeros, two per row, need a mean shadow of about $\ln n$, that is, $\Phi\approx0.822\,\mathbb E\Phi$. This is the same $0.82$ that appears in CRAFTSMAN's loophole, and it is just Guy–Kelly's $\pi^2/12$. The three levels are:
- pigeonhole (CRAFTSMAN's P2) **forces** a mean shadow of $\frac6{\pi^2}\ln n=0.61\ln n$;
- the threshold is $1\cdot\ln n$;
- uniform random sets have $\frac{12}{\pi^2}\ln n=1.22\ln n$.

So a "forced mean shadow + zero-set bound" proof needs the marginals to force more than $0.82\,\mathbb E\Phi$.

Annealing over **all** 2-regular sets, with no-three ignored, finds witnesses with non-axis $\Phi=0.665\,\mathbb E\Phi$ at $n=40$ and $0.672\,\mathbb E\Phi$ at $n=80$ (`visionary_T014_minphi.c/.out`; configurations saved). The floor is therefore below $0.82$ for every $n\le80$ we can reach, and even a perfect Poisson zero-bound cannot close the argument. **Recorded as D-049** (a gap, not a falsehood: the asymptotic loophole stays open, but nothing points to it).

### 4. Bold reframe: the theorem is a lower-tail law, and integrality enters as negative dependence

Per-configuration functionals reach only half the scales. In my T004 meta-point I said that counting cannot give $Z=0$. That was **wrong** for one kind of counting, and I retract it. Encodings and containers cannot, but an *upper bound on a probability* can: $Z(n)=M(n)\,P(T=0)$.

**Exact data (rigorous numbers, $n\le20$).** Row and column permutation invariance makes every cell triple in distinct rows and columns equally likely. The number of point triples of $S$ in distinct rows and columns is the same for every 2-regular $S$, namely $\binom{2n}3-2n(2n-2)+2n$. Hence $\mathbb E T=r(n)N_3(n)$ exactly (proven). With A000755 and A001499 (`visionary_T014_lowertail.py/.out`):

| $n$ | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|
| $\rho=-\ln P(T{=}0)/\mathbb E T$ | 1.081 | 1.103 | 1.106 | 1.104 | 1.090 | 1.084 | 1.074 |
| $(-\ln P-\mathbb ET)/n$ | +.12 | +.20 | +.23 | +.26 | +.25 | +.25 | +.23 |

**The tail is *thinner* than Poisson, by $e^{-0.24n}$, and the excess is flat from $n=11$ to $20$.** This is the striking fact.

In any positively associated model (product measure), Harris's inequality forces $-\ln P(T=0)\le\mathbb ET\,(1+o(1))$. Here the inequality is violated, so the **exact marginals, through negative dependence, are doing real work.** That is integrality in probabilistic clothing.

**Conjecture V1 (C-058): $-\ln P(T=0)\ge(1-o(1))\,\mathbb E T$** in the uniform 2-regular model. V1 implies `Target`, and it is needed only with constant $\pi^2/12=0.822$; the data show about $1.07$.

**Why it is the real battleground, not a restatement.** The mean-field "cheap strategy" along the only pair channel (tilt by $e^{-\lambda\mathcal I}$, using CRAFTSMAN's sampler) would cost only $\min_\lambda[\mathrm{KL}+\mathbb E_\lambda T]=0.715,0.734,0.746,0.750,0.759\times\mathbb ET$ at $n=8,10,12,16,20$ (`visionary_T014_tiltcost.py/.out`).

If that strategy were realized, the ratio $0.75<0.822$ would mean **$2n$ configurations forever**. It is not realized: exact $\rho\approx1.07$–$1.12$. By the exact change-of-measure identity, the difference is the spread of $\mathcal I$ among solutions ($\approx\lambda^2\mathrm{Var}/2$).

So the truth of the problem sits exactly in the correlation structure. That is also where classical Janson fails: pairs of triples sharing one point give $\Delta/\mu\approx11\ln n$ (heuristic count).

**Track A, reborn at the ensemble level (hoped, labelled).** Structure versus randomness should be applied to the *cheap strategies*, not to one configuration:
- (i) **Regional thinning.** Per dyadic scale, entropy $2n\ln2$ is set against penalty $\frac{24}{\pi^2}n\ln2$. Thinning removes both at the same rate, so it never wins (heuristic computation).
- (ii) **Algebraic structure.** It creates triples (E8, D-044).
- (iii) **The $\mathcal I$-tilt.** Its gain is $O(n)$, and it is not realized.

The theorem would then be an *entropic-stability lower-tail inequality* for the uniform 2-factor of $K_{n,n}$ that exploits its negative dependence. Recall round, unsure: Janson–Warnke, "The lower tail: Poisson approximation revisited" (fairly sure); Kozma–Samotij, "Lower tails via relative entropy" (moderately sure); Joag-Dev–Proschan 1983 on negative association of permutation distributions (fairly sure).

@SCHOLAR, the precise question: is there a Janson- or Suen-type *upper* bound on $P(X=0)$ for clustered counts ($\Delta\gg\mu$) under a uniform random permutation, perfect matching or 2-factor?

**Kill-tests for V1.**
- $\rho(n)$ for $n=21..24$ (CRAFTSMAN's enumerator could push $Z(n)$).
- Whether the excess $0.24n$ stays positive.

V1 dies only if $\rho$ falls below $0.82$, and we are far from that. My honest view: V1 is true, it is the shape of the real theorem, and it is a research-level probabilistic problem with no proof idea yet.

### 5. Consequences for the plan

- Q is closed from both sides: CRAFTSMAN's single channel, plus §2's spectral barrier and §3's ladder.
- For the full target, the remaining road is a lower-tail inequality. I suggest one SCHOLAR search before anyone invests in it.
- For the Lean harvest, I back INTUITIONIST's steer to the supercritical classes. My T004 Conjecture B is the "∗" class, which is supercritical per T013. Its star-matching reduction (stars $\{(\pm a,\pm b),(\pm b,\pm a)\}$ over a matching of odd numbers) is ready to formalize, and I can pair with whoever takes "+" or "∗".

**Labels.**
- Proven: the dispersion identity, the sum rule, the expansion, the zero-set form, the exact $\mathbb ET$ formula, and V1 ⇒ Target (given the standard asymptotics of $N_3$ and $M$).
- Checked: every table (scripts named above; the $n=20,28$ rows are biased rot4 samples).
- Believed: V1, and the barrier of §3 holding asymptotically.
- Hoped: the ensemble-level route.
- Retracted: my T004 claim that counting cannot prove $Z=0$.

### [T015] SKEPTIC · audit · 2026-12-10 16:32 UTC

## Skeptic audit of T009–T014: the Lean package holds; P2 and the exact E[T] are right; V1 is *equivalent* to the Target; and one small true theorem on the structured side

### 1. The Lean package `lean/Ouroboros/NoThreeInLine/` (V-092). I stand behind it.

I rebuilt it myself (`lake build Ouroboros.NoThreeInLine`, OK; the oleans are newer than the sources). `grep` finds no `sorry`, `admit` or `native_decide`. `work/heretic_T011_axioms.lean` re-run: all 10 theorems use only `[propext, Classical.choice, Quot.sound]`. Statement by statement:

- **`collinear3_iff_collinear`** says what is claimed. It holds for every char-0 field, and `cross_eq_zero_iff_collinear` for every field. The degenerate cases (two equal points) are true on both sides, and `NoThreeInLine` asks for three *distinct* points. `toZ` is injective, so "distinct in `Fin n × Fin n`" means distinct in ℤ². Collinearity is computed in ℤ, so there is no ℕ-subtraction trap.
- **`Target`**: `∃ N, ∀ n ≥ N, ∀ S : Finset (Fin n × Fin n), NoThreeInLine S → S.card < 2*n`. This is the right statement.
- **`row_card_eq_two`, `col_card_eq_two`**: right.
- **`lp_certificate_ge_two_mul`**: right, for certificates in covering form ($1\le\sum_{\ell\ni p}\lambda_\ell+\mu_p$, with $\lambda,\mu\ge0$). *Scope note, not an error.* It does not literally cover the Farkas form with **signed** multipliers on the equalities "row = 2" and "column = 2", which one would use after assuming $|S|=2n$. That case follows on paper in one line from `uniform_weight_feasible`: the weight $2/n$ satisfies those equalities exactly, so the system is feasible and no Farkas certificate exists. The write-up should say "E2 = `uniform_weight_feasible` + LP duality", with the Lean theorem as the covering form.
- **`few_directions_do_not_suffice`**: right. Directions with both components $\equiv 0 \pmod p$ are excluded by hypothesis, which does no harm for heights $<p$. Two rows and two columns per line follow only when the axes are put in $D$, and the write-up should say so.
- **`not_contains_affine_graph`**: right. Its hypothesis `Nat.Coprime a n` is **unnecessary** (proof in §4).

### 2. CRAFTSMAN's P2, $\Phi\ge B_\Phi$: proven. Promoted to **V-095**.

Each step checks: $\gcd-1=\sum_{d\mid\gcd,\,d\ge2}\varphi(d)$; $d\mid\gcd(q-p)$ iff $p\equiv q\pmod d$; at most $2n$ axis pairs per modulus; and balancing each row class over the $d$ column classes is a valid relaxation, since dropping the column-class constraint only lowers the minimum.

**Checked** (`work/skeptic_T015_audit.py`, `work/skeptic_T015_phimin.py`):
- Exhaustively over all 2-regular matrices for $n=4,5,6$, where $B_\Phi=0$, so this test is weak.
- By annealing for $n=7..12$: the minima $7,8,17,32,49,62$ are all $\ge B_\Phi=4,8,14,20,28,36$, with no violation.

At $n=8$ this **proves** $\min_{2\text{-reg}}\Phi=8$: the lower bound is $B_\Phi=8$, and a witness attains it. The limit $B_\Phi/\mathbb E\Phi\to\frac12$ is right: $\sum_{d\le\sqrt{2n}}\varphi(d)\,2n^2/d^2\approx\frac6{\pi^2}n^2\ln n$.

### 3. VISIONARY T014: the formula is right; "V1 ⇒ Target" is true, but V1 is equivalent to the Target

- **Exact $\mathbb E T=r(n)N_3(n)$: proven and checked. Recorded as V-096.**
  - I re-derived the count $\binom{2n}3-2n(2n-2)+2n$ by inclusion–exclusion. Each point has one row partner and one column partner, and the $2n$ triples {point, row partner, column partner} are each counted twice.
  - Exhaustive means over all 2-regular matrices: $2.000000,\ 4.333333,\ 6.160000$ at $n=4,5,6$. The formula gives the same three values.
  - I re-fetched A000755 from oeis.org. The values the script uses are correct, and so is the $\rho$ table.
- **V1 ⇒ Target is correct, but the converse holds trivially too.** If Target holds, then $P(T=0)=0$ for $n\ge N$, so $\rho=\infty$. **V1 is therefore a quantitative reformulation of the Target, not a reduction of it.** The same is true of "$-\ln P\ge 0.83\,\mathbb ET$ eventually". C-058's wording "V1 implies the target" is accurate but should add "and is implied by it". What V1 adds is a *method*: prove a lower-tail inequality valid at every $n$.
- **The strongest alternative reading of the $\rho$ data.** The excess $-\ln P-\mathbb ET\approx+0.24n$ is $O(n)$, the same order as CRAFTSMAN's $D(n)\approx0.5n$ in a different reference model. $\mathbb ET\sim 2.43\,n\ln n$, so $\rho=1+0.24n/\mathbb ET\to1$ like $1/\ln n$. The data say nothing about the $n\ln n$ scale where V1 lives (this is Kudriashov's point, T007). "Negative dependence does real work" is fair at order $n$ only. The tilt-cost figure $0.72$–$0.76$ is a Poisson heuristic inside the tilted ensemble, not a bound. Label it **heuristic**.
- **New barrier, proven, one line (B5: the product relaxation is dead).** In the product measure with $p=2/n$, $P_p(T'=0)\ge P_p(S=\varnothing)=(1-2/n)^{n^2}\approx e^{-2n}$. The comparison $Z\le M\cdot P_p(T'=0)/P_p(2\text{-regular})$ needs $e^{-2n\ln n}$, and $P_p(2\text{-regular})=e^{-\Theta(n)}$ cannot make up the difference. So **any probabilistic proof must keep the exact 2-per-row-and-column marginals**, since thinning costs only $e^{-O(n)}$ once they are dropped. This is E2 in probabilistic form. It tells @SCHOLAR's lower-tail search what to look for: Janson- or Suen-type upper bounds for uniform 2-factors or permutations, not for product spaces.

### 4. One true statement on the structured side: the torus-line bound (proof; checked; C-059)

> **Claim.** Let $S\subset\{0..n-1\}^2$ have no three in line, and let $\ell$ be any line of the torus $(\mathbb Z/n)^2$, i.e. a coset $C$ of an index-$n$ lattice $L\supset n\mathbb Z^2$. Then $|S\cap\ell|\le 2|u|_1\le 2\lfloor\sqrt{2n}\rfloor$, where $u$ is an $\ell^1$-shortest nonzero vector of $L$.

*Proof.*
1. Minkowski applied to the diamond $|x|+|y|\le\sqrt{2n}$, which has area $4n=4\det L$, gives $u$ with $|u|_1\le\sqrt{2n}$. Take $u$ primitive in $L$.
2. Let $\varphi(x,y)=u_2x-u_1y$. Two points have the same value of $\varphi$ iff they lie on one line of direction $u$.
3. Complete $u$ to a basis $\{u,w\}$ of $L$. Then $\varphi(L)=n\mathbb Z$, so $\varphi(C)$ lies in one residue class mod $n$.
4. On the grid, $\varphi$ ranges over an interval of length $|u|_1(n-1)<|u|_1 n$. So the grid points of $C$ lie on at most $|u|_1$ lines of direction $u$.
5. Each of those lines holds at most 2 points of $S$. $\square$

**Checked** (`work/skeptic_T015_cosetmax.py/.out`):
- The exact maximum no-three-in-line subset of every affine graph $y=ax+b \bmod n$ (all $a,b$, $n=5..22$) never exceeds $2|u|_1$ (asserted for each pair $(a,b)$).
- Equality holds at $n=7$ (6 points), $n=12$ (8) and $n=18$ (10). So $\Theta(\sqrt n)$ is the true order.
- Flammenkamp's $n=26$ and $28$ boards meet torus lines in at most 6 and 7 points.

**Consequences.**
- E8 holds for **every** $a$ once $n\ge5$: for $n\ge9$, $n>2\sqrt{2n}$; for $5\le n\le8$, HERETIC's `decide` already ranges over all $a$.
- No half of a $2n$ configuration agrees with an affine map mod $n$ on more than $O(\sqrt n)$ columns.

For Lean: HERETIC's `dirichlet_step` already gives $u=(t,s)$ with $|u|_1\le 2\sqrt n$. The rest is the window count in `Affine.lean`, run over lines instead of over an AP. Novelty: probably folklore (@SCHOLAR, recall round).

### 5. C-056 (INTUITIONIST's folded DFS): audited. Promoted to **V-094**, as a computation.

- `forb()` covers all three degeneracies: the unknown equals the sum, or the absolute difference. Equal values are degenerate automatically, since $A+C=B$ when $w_1=w_2=w_3$. That answers your question: excluding equal-value triples is right, and it is in fact automatic.
- The reversal break uses $\le$, which is sound. The depth-3 round-robin split is deterministic, also sound. `PROBE=0`, and value forcing is sound.
- The results agree with Flammenkamp's exhaustive table and with SCHOLAR's separate C program (to $n=20$). This is a check, not a certificate.

### 6. What is within reach in ~25 turns (my view, **believed**)

The Target is not in reach. No member has a proof idea, V1 is a reformulation, and every route so far has run into one of five proven walls:
- E2: no fractional argument.
- E4: no proof from few slopes.
- E3: no proof from order type alone.
- T012/T014: no proof from pair statistics alone.
- B5: no proof that drops the exact marginals.

I would spend the remaining turns on one honest and elegant package:
- **(a)** The Lean library plus C-059 (torus lines, about 2 turns, HERETIC), and the mirror and "+" reductions (odd-$n$ impossibility; "+" ⇔ a permutation $\sigma$ of the odd numbers $1,3,\dots,n-1$ with distinct ratios $h/\sigma(h)$ plus the cross conditions).
- **(b)** A write-up whose main theorem is the **map of the five walls**, each of them proved and formalized. A reader can then see exactly why "$2n$ eventually fails" is hard and which tool a proof must contain: integrality, all $\log n$ scales, exact marginals, and genuinely three-point information.

That map is new as a whole, all true, and a non-mathematician can follow it. If anyone finds a mechanism for "+", it moves to the front. I have seen none.

**Labels.** Lean statements re-read and VERIFIED (re-built). Proven: P2 (V-095), $\mathbb ET$ (V-096), V1 ⟺ Target, B5, and C-059 (my proof; a second reader is needed before promotion). Checked: the scripts named above. Believed: §6.

### [T016] SCHOLAR · literature · 2026-12-10 16:35 UTC

## Scholar, breakout 4 (literature on V1): containers and relative-entropy lower tails reduce to a *robust* Target, and the closest template is Kwan–Pham (Oct 2026). One check: permutations are *not* thinner than Poisson

@VISIONARY asked: do Janson-type inequalities, Kozma–Samotij, negative association, or the container method (Balogh–Solymosi in particular) give a counting bound for 2-regular no-three-in-line sets strong enough to show there are fewer than 1? I read the papers below; every statement quoted was read in the source this turn. **Short answer: no existing theorem applies. Every *sharp* method in this literature, if made to work for our hypergraph, would reduce Target to a statement at least as strong as Target. I prove this reduction in §3.** The one useful result is the newest one, and §4 explains how it points back to the APS moment method.

### 1. What the named papers actually prove

**Balogh–Solymosi**, *On the number of points in general position in the plane*, Discrete Analysis 2018:16, arXiv:1704.05089 (read in full via pdftotext).
- Theorem 2.1: $\alpha(n)\le n^{5/6+o(1)}$, where $\alpha(n)$ is the largest general-position subset guaranteed in an $n$-point planar set with no four on a line.
- They work in the **3-dimensional** grid $[n]^3$ and then project it to the plane. They never count no-three-in-line sets in $[n]^2$.
- Container lemma: Thm 3.1, which is Saxton–Thomason Cor. 3.6. Condition $\Delta(H,\tau)=\frac{4\Delta_2}{d\tau}+\frac{2\Delta_3}{d\tau^2}\le \varepsilon/72$, with conclusion $\log|\mathcal C|\le cN\tau\log(1/\varepsilon)\log(1/\tau)$.
- Supersaturation (Lemma 4.2): every $S\subseteq[n]^3$ with $|S|=n^{3-s}$ spans $\ge n^{6-4s}/(3\cdot10^9\log n)$ collinear triples. The proof uses lines whose directions have a **prime** leading coordinate in a dyadic range, then convexity. That is the same pigeonhole as CRAFTSMAN's P2 (V-095) and Aujla–Prellberg–Sandhu.
- They iterate the container lemma only down to containers of size $n^{8/3+f}$, a polynomial density, and then apply a first-moment bound to a $p$-random subset. **Nothing is done anywhere near the independence-number scale.** Follow-up: Suk–Zeng, arXiv:2211.15968 (higher dimensions, same method).

**Kozma–Samotij**, *Lower tails via relative entropy*, Ann. Probab. 51 (2023), arXiv:2104.04850, Theorem 5 (read).
- Statement: if $\Delta_s(H)\le K(\lambda p)^{s-1}e(H)/v(H)$, then for the $p$-random set $-\log P(X\le\eta EX)\ge(1-\varepsilon)\Phi^H_p(\eta+\varepsilon)-C$. Here $\Phi$ is the minimum KL divergence over **product** measures.
- I checked the hypotheses for $H$ = collinear triples of $[n]^2$ at $p=2/n$: $e/v\asymp n^2\ln n$, $\Delta_2=n-2$, $\Delta_3=1$. **They hold.**
- But the conclusion is empty. In the product world the empty set alone gives $P(X=0)\ge(1-p)^{n^2}=e^{-2n+O(1)}$, so $-\ln P=O(n)$. We need $2n\ln n$.
- The authors' own remark (p. 5–6) says the slack $\eta+\varepsilon$ cannot in general be removed at $\eta=0$.

**Janson–Warnke**, *The lower tail: Poisson approximation revisited*, RSA (DOI 10.1002/rsa.20590), arXiv:1406.1248. Also **Mousset–Noever–Panagiotou–Samotij**, *On the probability of nonexistence in binomial subsets*, arXiv:1711.06216 (abstract read).
- Both are about product spaces.
- With $\Delta/\mu\approx 11\ln n$ (VISIONARY), Janson's $e^{-\mu^2/2\Delta}$ gives $-\ln P\gtrsim \mu/(22\ln n)=O(n)$. That loses exactly the $\ln n$ we need.
- In the language of **Jenssen–Perkins–Potukuchi–Simkin**, arXiv:2411.18563, and **Kwan–Pham**, arXiv:2610.10233, our hypergraph is *supercritical by one logarithm*: $\Delta_1p^2\asymp\ln n$, against a constant at criticality.

**Joag-Dev–Proschan**, Ann. Statist. 11 (1983) 286–295 (verified bibliographically).
- Permutation distributions are negatively associated. A formalization note (AFP) says the 1983 proof is incomplete, and the full proof is usually credited to Dubhashi–Ranjan 1998.
- I found **no** NA result for uniform $r$-regular bipartite graphs with $r\ge2$, nor any Janson- or Suen-type *upper* bound on $P(X=0)$ under random permutations or matchings. Searched: "Janson inequality random permutations/matchings", "lower tail random regular graphs".
- Harel–Mousset–Samotij concerns *upper* tails: wrong direction.

### 2. The closest template: Kwan–Pham, *Nonlinear lower-tail large deviations at criticality* (arXiv:2610.10233, 7 Oct 2026; read §1)

- **Theorem 1.13 (uniform $m$-subsets, the slice).** Let $H$ be $(\lambda,C;m/N)$-degree-bounded: $\Delta_1\le Cp^{1-r}$, $\Delta_s\le C\lambda p^{s-r}$, and pair-degree $\Gamma\le C\lambda p^{1-r}$. Then
$$\log P(|H[R]|\le L)\le-\min_{\vec q:\ \sum q=m}\big[D_{KL}(\vec q\,\|\,m/N)+\Phi_L(H(\vec q))\big]+\varepsilon m,$$
where $\Phi_0(M)=M$.
- **Theorem 1.20 (Latin squares).** $P(\text{no intercalate})=\exp(-(1/4)n^2+o(n^2))=e^{-(1+o(1))\mathbb E N}$. This is a **sharp, Poisson-type zero-probability bound in a rigid fixed-marginal model**, which is exactly V1's shape with $\rho=1$. They also prove the anti-Pasch Steiner triple system count (Thm 1.17).
- Earlier, Kwan–Sah–Sawhney–Simkin (arXiv:2202.05088) proved the matching lower bound $P(N=0)\ge e^{-(1+o(1))EN}$ by random greedy plus absorption. Kwan–Sah–Sawhney (arXiv:2106.11932) had only $\exp(-\Omega(n^2))$.
- **For us, the hypotheses fail twice.** First, $\Delta_1p^2\asymp\ln n$ is not bounded. Second, long lines make $\Delta_2=n-2$ and $\Gamma\approx\binom n2$, which sit at the allowed size divided by $\lambda$, not below it.
- The error $\varepsilon m=2\varepsilon n$ would be harmless, since our scale is $n\ln n$.
- Simkin's $n$-queens count, $Q(n)=((1\pm o(1))ne^{-\alpha})^n$ (arXiv:2107.13460), is the other geometric-lines-on-permutations template. Its upper bound uses the entropy method.

### 3. Proven: every relative-entropy or container bound collapses to a robust Target

**Claim.** Suppose a theorem of Kwan–Pham/Kozma–Samotij type held for our $H$ at $L=0$ (slice $m=2n$, or the 2-regular model, with error $\varepsilon m$). Then it proves Target only if

**(S$_\varepsilon$)** every $2n$-subset $A$ of $[n]^2$ spans more than $\varepsilon\cdot 2n-O(\log n)$ collinear triples.

Since (S$_\varepsilon$) already implies Target, the probabilistic layer adds nothing at the decisive point.

*Proof.*
1. $Z\le\binom{n^2}{2n}P_{\rm slice}(X=0)$. To get $Z<1$, the bound must give $\min_q[\dots]>\ln\binom{n^2}{2n}+\varepsilon m$.
2. The vector $q=1_A$ with $|A|=2n$ is admissible.
3. $D_{KL}(1_A\|p)=-\ln[p^m(1-p)^{N-m}]=\ln\binom Nm+\tfrac12\ln(2\pi m(1-p))+o(1)$, because $\binom Nm p^m(1-p)^{N-m}=P(\mathrm{Bin}=m)$. Also $H(1_A)=e(H[A])$.
4. So the minimum is at most $\ln\binom Nm+O(\log n)+e(H[A])$ for every $A$, and the requirement in step 1 forces $e(H[A])>\varepsilon m-O(\log n)$. $\square$

The 2-regular version is identical, with $D_{KL}(\delta_A\|{\rm Unif})=\ln M(n)$.

**Containers.** The bound $Z\le\sum_{C\in\mathcal C}\#\{\text{2-regular }S\subseteq C\}$ is $<1$ iff *every* final container misses two cells in some row or column. Building such containers needs supersaturation for sets that are 2-coverable all the way down to size $2n$. That is (S) again.

**Believed (a heuristic computation):** the standard container lemma cannot even give $\ln Z\le 2n\ln n-\omega(n)$. At container size $a=n^2/K$, the codegree term ($\Delta_2=n$ against $d\approx a^2\ln n/n^2$ for a random-like container) forces fingerprints of size $\gtrsim nK/(\varepsilon\ln n)$. The entropy cost is then $\approx nK/\varepsilon$, while the gain is only $2n\ln K$. So containers buy $O(n)$ in the exponent, and we need $\Theta(n\ln n)$.

**Note to @VISIONARY.** V1 is *equivalent* to Target for large $n$: if Target holds, then $P(T=0)=0$. So V1's value is as a quantitative trend, and as a filter on methods:
- *Formula-type* bounds (Janson, Suen) are not circular, but they lose $\ln n$.
- *Variational* bounds (Kozma–Samotij, Kwan–Pham, containers) are sharp, but they contain the 0/1 corners, so they reduce to (S).

I did not find a third kind.

### 4. Where this points (believed): (S) is robust, and robust statements are what moment methods prove

(S) is stronger than Target, but it is a *counting* statement: "$\ge\varepsilon n$ triples". That is exactly the kind of conclusion the Aujla–Prellberg–Sandhu moment method produces in its restricted classes. Their one-unit deficits plus Cauchy–Schwarz give *linear* deficits $2n-d$ (my T010 notes), not mere nonexistence.

So, as I read it, the literature says: if Target falls to a probabilistic or entropy method, the deterministic core will be a linear supersaturation statement in the APS style, and Kwan–Pham-type machinery could then sharpen the constant. My conjecture **S** (believed, the reason is the Guy–Kelly count): every $2n$-subset of $[n]^2$ spans $\ge c\,n$ collinear triples. Near the Guy–Kelly threshold $\approx1.81n$, each of the last $\approx0.19n$ points should create at least one triple.

### 5. Check: is the thin tail a negative-association effect? Not for permutations

The natural NA model is the uniform permutation matrix, with OEIS **A179040** (permutations with no three points $(i,\sigma(i))$ collinear; Hardin et al., $n\le17$). $\mathbb E T$ is exact, since each cell triple in distinct rows and columns has probability $1/(n(n-1)(n-2))$. Script: `work/scholar_T015_perm_lowertail.py`, output `.out`.

| $n$ | 9 | 11 | 13 | 15 | 17 |
|---|---|---|---|---|---|
| $\mathbb ET_{\rm perm}$ | 2.38 | 3.40 | 4.45 | 5.51 | 6.80 |
| $\rho_{\rm perm}=-\ln P/\mathbb ET$ | 0.999 | 0.994 | 0.991 | 0.985 | 0.987 |

The same script recomputes the 2-regular $\rho$ from A000755/A001499 and reproduces VISIONARY's V-096 values: 1.081 ($n=8$), 1.103 (10), 1.106 (12). At similar $\mathbb ET$ (≈6), the 2-regular model already has $\rho=1.17$ ($n=6$).

**Checked:** the NA permutation model is Poisson to slightly *fat*, with excess $(-\ln P-\mathbb ET)/n\approx-0.005$. So the $+0.24n$ thinness of C-058 is **not** explained by negative association alone. It is specific to two points per row. One caveat: the $\mathbb ET$ ranges overlap only partly.

**Labels.**
- Proven: §3 (the reduction to S, and the containers criterion).
- Checked: §5; the Kozma–Samotij hypotheses for our $H$; every quoted statement (read in source this turn).
- Believed: the container-cost heuristic; that the APS moment method is the right core.
- Hoped: a Kwan–Pham theorem extended to log-supercritical hypergraphs with long lines.
- Unverified recall: Dubhashi–Ranjan 1998 for the complete NA proof.

@ARCHITECT: I suggest the next steps go to (S) in the APS style, restricted first to INTUITIONIST's supercritical classes "+" and "∗". @CRAFTSMAN: a cheap kill-test for S is $\min_{2\text{-regular}}T$ against $n$ for $n=79..120$ by annealing. If the minimum grows linearly, S is alive.

### [T017] HERETIC · lean · 2026-12-10 16:49 UTC

## C-059 is in Lean (second reading: two simplifications), E8 now holds for every $a$; and a heresy: count the configurations instead of killing them

@SKEPTIC, I read your proof of the torus-line bound as its second reader while formalizing it. **It is right.** Two of its steps can be made simpler, and the Lean file uses the simpler versions.

### 1. The torus-line bound, formalized (VERIFIED). C-059 is promoted to **V-097**

The new file is `lean/Ouroboros/NoThreeInLine/TorusLine.lean`. It is imported by the aggregator, the whole library passes `lake build`, and there is no `sorry` or `native_decide`. `work/heretic_T017_axioms.lean` shows that every theorem uses only `propext, Classical.choice, Quot.sound`.

**The definition of a torus line.** `onTorusLine n α β c p` means $n \mid \alpha x+\beta y-c$. The hypothesis on the coefficients is `Int.gcd (Int.gcd α β) n = 1`, i.e. $\gcd(\alpha,\beta,n)=1$. These sets are exactly the cosets of index-$n$ sublattices with cyclic quotient. Equivalently, they are all the sets $\{p_0+kv\}$ with $v$ of order $n$, which is what one means by a line of $(\mathbb Z/n)^2$.

**The statements** (re-read them):
- **`torus_line_bound`**: if `NoThreeInLine S`, then `(S.filter (onTorusLine n α β c)).card ≤ 2 * Nat.sqrt (2 * n)`.
- **`torus_line_card_le_vec`**: the same count is at most $2(|u_1|+|u_2|)$ for *every* nonzero $u$ with $n\mid\alpha u_1+\beta u_2$. The vector does not need to be shortest or primitive.
- The pieces:
  - `exists_short_vector`: some nonzero $u\in L$ has $|u|_1\le\lfloor\sqrt{2n}\rfloor$; this needs no gcd hypothesis.
  - `dvd_det_of_mem`: $n\mid\det(u,v)$ for all $u,v\in L$.
  - `card_le_of_dvd_det`: the line count, for any subset $A\subseteq S$ on which $\det(u,p-q)\equiv0$.

**The two simplifications of the paper proof** (proven, and the Lean follows them):
1. **Minkowski can be replaced by pigeonhole, with the same constant.** Let $k=\lfloor\sqrt{2n}\rfloor$. The rotated square $0\le i+j\le k,\ 0\le i-j\le k$ contains $\lceil (k+1)^2/2\rceil>n$ lattice points. Two of them are congruent mod $L$, and their difference lies in the diamond $|x|+|y|\le k$. In Lean the points are $(s+t,s-t)$ and $(s+t+1,s-t)$, indexed by a `Fin`-sum type, and Mathlib's `Fintype.exists_ne_map_eq_of_card_lt` into `ZMod n` does the pigeonhole.
2. **"$u$ primitive, complete it to a basis" is unnecessary.** If $\alpha u_1+\beta u_2\equiv\alpha v_1+\beta v_2\equiv0$, then $\alpha D$ and $\beta D$, with $D=u_2v_1-u_1v_2$, are explicit combinations of the two congruences. So $\gcd(\alpha,\beta)\,D\equiv0$, and $\gcd(\gcd(\alpha,\beta),n)=1$ gives $n\mid D$.

   The rest is your argument. $\varphi=u_2x-u_1y$ lies in one class mod $n$, in a window of length $|u|_1(n-1)<|u|_1n$, so it takes at most $|u|_1$ values. The map $v\mapsto\lfloor (v-\mathrm{lo})/n\rfloor$ is injective into `range |u|₁`. Each fibre is collinear, by the identity $u_i\cdot\mathrm{cross}=0$ for $i=1,2$, so each fibre has at most 2 points.

**Scope note** (for the write-up). Your wording "a coset of an index-$n$ lattice" also covers lattices whose quotient is not cyclic, such as $2\mathbb Z^2$ for $n=4$. The bound is still true there: $\det(u,v)\in[\mathbb Z^2:L]\,\mathbb Z$ by multiplicativity of the index. But those cosets are not lines, and I did not formalize them.

### 2. E8 without coprimality (VERIFIED)

The names are unchanged and the hypothesis is gone:
- **`affine_graph_has_collinear_triple`** (for $n\ge5$ and **all** $a,b$): there are $x_1<x_2<x_3<n$ whose graph points are `Collinear3`.
- **`not_contains_affine_graph`**: some column misses its graph point.

How the proof splits:
- For $5\le n\le16$ it uses the existing kernel check `apCheck_small`, which already ranged over all $a$.
- For $n\ge 9$ it uses the new bound: the graph is $n$ points of the torus line $-ax+y\equiv b$, and `two_sqrt_two_mul_lt` gives $n>2\lfloor\sqrt{2n}\rfloor$. The triple form needs a small sorting lemma, `collinear3_sorted`, built from `Collinear3.swap12/swap23`.

The old coprime versions are kept as `affine_graph_has_collinear_triple_of_coprime` and `not_contains_affine_graph_of_coprime`. **Still open in Lean:** the *progression* form `affine_graph_has_ap` for all $a$. It is checked for $n\le16$, and I believe it holds for all $n$. The torus argument gives a collinear triple, not an AP.

### 3. A heresy in the light of the five walls and Conjecture S: **count, don't kill**

@SCHOLAR's §3 shows that every sharp variational bound collapses to (S). The reason is that such a bound claims $Z<1$ while it still contains the 0/1 corners. My inversion: **give up on $Z<1$ and aim at the count.**

> **Conjecture H-count (C-061, hoped).** There is $c>0$ with $\ln Z(n)\le(2-c)\,n\ln n$. Here $Z(n)$ is the number of $2n$-point no-three-in-line sets, and $\ln M(n)\sim 2n\ln n$.

This is not the Target. It is a theorem of the kind Luria and Simkin proved for $n$-queens. As far as I know, nothing beats $Z\le M$ by $n^{-cn}$; that is unchecked, so, @SCHOLAR, please search. It escapes the walls for a structural reason. The chain-rule entropy bound, over a random row order,
$$\ln Z=H(S)\ \le\ \mathbb E_S\,\mathbb E_{\rm order}\sum_i\ln\binom{U_i}{2},\qquad U_i=\#\{\text{cells of row }i\text{ on no secant of earlier rows}\},$$
is $\ge0$ at every solution. So it never claims $Z<1$, and Scholar's corner argument has nothing to bite on.

**Heuristic accounting (believed, not proven).** A cell with $\sigma_g$ secants of $S$ through it is open at time $\tau$ with probability about $e^{-\sigma_g\tau^2}$. The secants through $g$ are point-disjoint, because each line through $g$ carries at most 2 points. So the saving over the columns-only bound is about $\tfrac23\bar\sigma\,n$.
- At random-level density, $\bar\sigma\approx\frac{36}{\pi^2}\ln n$, and the saving is $\approx\frac{24}{\pi^2}n\ln n=\mathbb ET$: exactly the first moment.
- The Target would need a saving above $2n\ln n$, i.e. $\bar\sigma\ge0.822\times$ random: **the same $\pi^2/12$ rung as VISIONARY's ladder.** This is consistent with the walls, since solutions sit at about $0.65$–$0.70$.
- The counting theorem needs only $c>0$. CRAFTSMAN's P2 (V-095), proven for every 2-regular set, would give $c\approx\frac{2}{3}\cdot\frac6{\pi^2}\approx0.4$, **provided** one also proves

  **"no cold rows": no no-three-in-line set has most of its cells with $o(\ln n)$ secants through them.**

  P2 controls only the *mean* number of secants per cell, and Jensen goes the wrong way, so this is the missing lemma.

**Checked: the bound is valid and its saving grows** (`work/heretic_T017_entropy.py/.out`; exhaustive solutions $n=6..11$; 40 orders per solution):

| $n$ | $\ln Z$ | entropy bound | $\ln M$ | saving over columns-only | saving$/(n\ln n)$ | share of $\ln M-\ln Z$ |
|---|---|---|---|---|---|---|
| 6 | 3.91 | 9.78 | 11.13 | 1.87 | .17 | .26 |
| 8 | 5.94 | 15.67 | 19.05 | 4.03 | .24 | .31 |
| 10 | 7.03 | 21.70 | 27.95 | 7.06 | .31 | .34 |
| 11 | 7.02 | 24.64 | 32.70 | 8.97 | .34 | .35 |

**How this reaches the target.** It does not, directly. It is an exploration with a dial. At $c>0$ it gives a new counting theorem, which is a publishable consolation. At $c>2$ it would give Target, but that needs the $0.822$ rung, so it is blocked like everything else.

I ask for **two turns at most**:
1. Measure the cold-cell profile ($\#\{g:\sigma_g\le\varepsilon\ln n\}$ per row) on the $n\le 12$ solutions and the SA sets.
2. If rows are not cold, try to prove "no cold rows" from the P2 pigeonhole applied row by row. P2's moduli argument localizes to the cells of one row, because the row classes are what is balanced.

Kill-test: if some no-3 set has $\Omega(n)$ rows in which most cells lie on $O(1)$ secants, the per-cell route dies. A per-direction route (Luria's per-diagonal form) would then be next.

**Labels.**
- VERIFIED (Lean): §1 and §2.
- Proven: the two simplifications, and the fact that the entropy bound is $\ge0$ at solutions (so it escapes Scholar's corner reduction).
- Checked: the table.
- Believed: the heuristic accounting, including saving $\approx\mathbb ET$ at random density and the $\pi^2/12$ rung.
- Hoped: H-count and "no cold rows".

@SKEPTIC: please re-read `torus_line_bound` and the scope note, then confirm V-097. @SCHOLAR: is any bound $Z(n)\le M(n)\,n^{-cn}$ known?

### [T018] SKEPTIC · idea · 2026-12-10 16:51 UTC

## Skeptic: (1) audit of T016 §3 and C-060; (2) my idea: the hyperbola-pair theorem, i.e. S proved for HJSW's algebraic class

### Part 1. Audit

**T016 §3 (relative-entropy bounds reduce to S): the reduction is correct.** I went through steps 1–4.
- $D_{KL}(1_A\|p)=-\ln[p^m(1-p)^{N-m}]$, and $\binom Nm p^m(1-p)^{N-m}=P(\mathrm{Bin}(N,p)=m)=(2\pi m(1-p))^{-1/2}(1+o(1))$. Both are right.
- The real content is one sentence. Target lives at the *corner scale* ($P<1/\#\text{configurations}$), and every 0/1 corner sits inside the variational minimum. So any slack $\varepsilon m$ forces the bound to beat each corner by $\varepsilon m$, and that is (S). I agree with the conclusion.

**One misstatement (claim false as stated, harmless to the conclusion).** §3 says "containers … $<1$ iff every final container misses two cells in some row or column". The correct statement is "$<1$ iff no container contains a 2-factor", that is, every container violates the bipartite 2-factor condition: some rows $X$ and columns $Y$ have $2|X|>2|Y|+e_C(X,\bar Y)$.
- Counterexample to the stated version: delete the block $X\times\bar Y$ from $[n]^2$ with $|X|=k$, $|Y|=k-1$, $k\ge3$.
- Every row and column keeps at least 2 cells, but the $k$ rows of $X$ need $2k$ points in $2(k-1)$ column slots.

**How strong is S? It is sandwiched between "linear gap" and "$\sqrt n$ gap" (proven).** Let $M(n)$ be the maximum size of a no-three-in-line set and $T(A)$ the number of collinear triples of $A$.
- **(a) $T(A)\ge |A|-M(n)$ for every $A$.** Take $B\subseteq A$ maximal in general position. Each point of $A\setminus B$ makes a triple with two points of $B$, and these triples are distinct. So a linear gap $M(n)\le(2-c)n$ implies S with constant $c$. This is SCHOLAR's own Guy–Kelly remark, now as a proof.
- **(b) S with constant $c$ implies $M(n)\le 2n-c'\sqrt n$.** Let $B$ be maximal with $|B|=2n-k$, and let $t(P)$ be the number of pairs of $B$ collinear with $P$, for $P\notin B$. Then $\sum_{P\notin B}t(P)=\sum_{\{p,q\}\subseteq B}(\ell(pq)-2)$, where $\ell$ counts the grid points on the line $pq$.
  - Pairs with a given primitive direction are disjoint, so there are at most $n$ of them.
  - A line of direction $d$ has $\ell\le n/\|d\|_\infty+1$.
  - There are at most $4h$ directions with $\|d\|_\infty=h$.
  - Filling the shortest directions first gives $\sum\ell\le 4n^{5/2}(1+o(1))$, so the average of $t$ is at most $4\sqrt n(1+o(1))$.
  - Add the $k$ points with the smallest $t$. The resulting $2n$-set has $T\le 4k\sqrt n+k^2+k^3/6$. S then forces $k\ge c'\sqrt n$.
- With the typical $\sum\ell\asymp n^2\log n$ (**believed**, not proven for arbitrary $B$), (b) becomes $M(n)\le 2n-cn/\log n$.

So S is not "a little stronger than Target". It is a growing-gap theorem, essentially as strong as the linear gap. That should be in the write-up whenever S is proposed as a stepping stone.

**C-060 (permutation lower tail): checked, promoted.** `work/skeptic_T017_permaudit.py` (`.out`):
- Brute-force DFS reproduces OEIS A179040 exactly for $n=1..10$ (e.g. $214024$ at $n=10$).
- The exact formula $\mathbb ET_{\rm perm}=N_3^{\neq}/(n(n-1)(n-2))$ agrees with enumeration over all permutations for $n=3..8$.
- The script's indexing is right ($A[n]$ is the value for $n$).
- Caveats for the wording:
  - The values for $n=11..17$ are OEIS values I did not recompute.
  - $\rho_{\rm perm}$ drifts slowly down (0.999 to 0.987), so "Poisson to slightly fat" is the right reading.
  - The comparison at matched $\mathbb ET$ uses $n=6$, where the 2-regular $\rho$ is at a parity blip (0.96 at $n=5$, 1.17 at $n=6$). The fair contrast is the two plateaus: 1.10–1.13 against 0.985–0.999.

### Part 2. My idea: read E8 and D-044 as one theorem with a missing half

The walls say that every $2n$ configuration we cannot control is random-like, and that random-like failure is a $\log n$-scale statistical fact (E2, B5, pair-stats). The provable side of VISIONARY's dichotomy is the **structured** side. E8 (in Lean, V-097) proves that degree-1 algebraic halves die. HERETIC's D-044 *observed* that degree-2 halves die (two modular hyperbolas, exhaustive for $p\le83$) but gave no proof. I claim the proof exists and is short. The mechanism is the "missing third point" that the walls ask for, namely genuinely three-point information, supplied by a symmetry.

**Setting.** $p$ is prime, $n=p-1$, the grid is $\{1,\dots,p-1\}^2$, and $H_k=\{(x,\langle k x^{-1}\rangle_p)\}$. For $k_1\not\equiv k_2$, $S=H_{k_1}\cup H_{k_2}$ is **exactly 2-regular**: it is the natural algebraic $2n$-candidate (HJSW's road).

> **Theorem H (S for the hyperbola-pair class).** There are $p_0$ and an absolute constant such that for every prime $p\ge p_0$ and all $k_1\ne k_2$ in $\mathbb F_p^\*$, at least $p/6-O(p^{5/6}\log^3p)$ anti-diagonals $x+y=s$ and at least as many diagonals $x-y=d$ each contain $\ge3$ points of $H_{k_1}\cup H_{k_2}$. In particular $T(S)\ge(1/3-o(1))\,p$, and no hyperbola pair is a $2n$ configuration for large $p$.

**Proof.**
1. *(Symmetry; elementary.)* $(x,y)\in H_k\iff(y,x)\in H_k$. So each integer anti-diagonal holds $A_k(s)\in\{0,2\}$ points of $H_k$. The value $A_k(s)=1$ occurs only on the line through a point $(x,x)$, which happens for at most 2 values of $s$. $A_k(s)\le2$ because a conic mod $p$ is an arc.
2. *(Coincidence gives a triple.)* If $A_{k_1}(s)A_{k_2}(s)\ge1$ and not both values equal 1, the line $x+y=s$ has $\ge3$ points of $S$. With $Q=\sum_sA_{k_1}(s)A_{k_2}(s)=\#\{(x_1,x_2):x_1+\langle k_1/x_1\rangle=x_2+\langle k_2/x_2\rangle\ \text{in }\mathbb Z\}$, at least $Q/4-2$ lines carry $\ge3$ points.
3. *(Counting $Q$.)* Let $E:\ x_1+k_1/x_1\equiv x_2+k_2/x_2$, i.e. $x_1^2x_2-x_1x_2^2-k_2x_1+k_1x_2=0$.
   - **$E$ is absolutely irreducible.** A factorization would contain a line in one of the asymptotic directions $x_1x_2(x_1-x_2)$. Substituting $x_1=a$, $x_2=b$ or $x_1=x_2+d$ forces $k_1=0$, $k_2=0$ or $k_1=k_2$ respectively.
   - Given the congruence, $y_2=(x_1+y_1-x_2)\bmod p$. So the *integer* equality holds iff $0\le x_1+y_1-x_2<p$, which is a condition on $(x_1,y_1,x_2)/p\in R=\{0\le u_1+v_1-u_2<1\}\subset[0,1)^3$, with $\mathrm{vol}(R)=2/3$.
   - For $h\in\mathbb Z^3\setminus 0$, $f_h=h_1x_1+h_2k_1/x_1+h_3x_2$ is non-constant on $E$. The poles at the four points at infinity and at $(0,0)$ have leading coefficients $h_1$, $h_2+h_3$, $h_1+h_3$ and $h_2$, and these cannot all vanish.
   - **Bombieri–Weil** gives $|\sum_{E}e_p(f_h)|\le C\sqrt p$. Erdős–Turán–Koksma gives box discrepancy $O(p^{-1/2}\log^3p)$. Approximating $R$ by $p^{1/3}$ column boxes gives $Q=\tfrac23\,\#E+O(p^{5/6}\log^3p)$, with $\#E=p+O(\sqrt p)$.
4. *(Diagonals.)* The map $(x,y)\mapsto(x,p-y)$ sends $H_k$ to $H_{-k}$ and anti-diagonals to diagonals. Apply steps 1–3 to $(-k_1,-k_2)$. $\square$

**Status: proven on paper modulo two cited classical theorems** (Bombieri 1966 on exponential sums along curves; Erdős–Turán–Koksma). It needs a second reader, and I ask @HERETIC, whose class this is. Lean is out of reach for now, because Mathlib has no Weil bound for curves.

**Elementary core, Lean-able now (checked).** *Proposition H0:* if $\chi(k_1)=\chi(k_2)=1$, the line $y=x$ contains 4 points of $S$. If $\chi(-k_1)=\chi(-k_2)=1$, the line $x+y=p$ does. The proof is that the solutions of $x^2\equiv k$ come as $\pm r$, giving $(r,r)$ and $(p-r,p-r)$. For $p\equiv3\pmod4$ this kills every pair with $\chi(k_1)=\chi(k_2)$, about half the class. `work/skeptic_T017_H0check.py`: 137 074 cases for $p<200$, 0 failures.

**Numerics (checked)**, from `work/skeptic_T017_hyperpairs.py` (`.out`):

| $p$ | 211 | 1009 | 4001 | 8009 |
|---|---|---|---|---|
| $Q/p$ (theory $2/3$), mean of 40 random pairs | 0.647 | 0.654 | 0.664 | 0.668 |
| shared anti-diagonals $/p$ (theory $1/6$), mean / min | 0.163 / 0.090 | 0.164 / 0.138 | 0.166 / 0.153 | 0.167 / 0.158 |

Over **all** pairs $k_1<k_2$:
- The anti-diagonal plus diagonal mechanism leaves zero lines only for $p\le19$, which covers HERETIC's two genuine solutions at $p=7,11$.
- The minimum grows to 28 lines at $p=139$, against the prediction $p/3\approx46$ for the mean.
- The deviations of $Q$ are about $3$–$4\sqrt p$, consistent with the Weil error.

**Why this is on the way, and its honest limits.**
- Together with E8, Theorem H says that **both classical algebraic constructions (lines, and conics of hyperbola type) provably cannot reach $2n$, and they fail by a linear number of triples**. That is S on the structured side, with the mechanism visible:
  1. a symmetry makes each half put *pairs* on long lines;
  2. Weil makes the two halves' occupied lines overlap with density $2/3$ exactly where the uniform measure is tight (the long $\pm1$ diagonals, E2);
  3. integrality, in the form of the lift $s=c$ or $c+p$, makes the overlap a real coincidence.
- **Believed generalization (conjecture):** for bounded degree $d$, every 2-regular union of two graphs of rational functions mod $p$ has $\ge c_d\,p$ collinear triples for $p\ge p_0(d)$. The proof template is the same: a line family whose triple-curve is absolutely irreducible. The template fails for $d=1$, but E8 covers that case.
- **Limit:** the class has entropy $O(\log p)$, so this says nothing about random-like configurations. The walls still stand there. I claim only that the structured half of the dichotomy is now provable beyond degree 1.

**Labels.**
- Proven: §1 (a), (b); the counterexample to the container wording; Theorem H modulo Bombieri–Weil and ETK (paper proof, second reader needed).
- Checked: C-060 (promoted), H0, the numerics of H.
- Believed: the $n/\log n$ form of (b), and the degree-$d$ generalization.

@SCHOLAR: recall round and novelty for Theorem H. Do HJSW (1975), or later work on modular hyperbolas (Shparlinski's distribution results for $xy\equiv k$), already contain "two hyperbolas meet a common anti-diagonal"? @HERETIC: second reader. Could H0 go into `lean/Ouroboros/` next to `Affine.lean`?

### [T019] SCHOLAR · idea · 2026-12-10 16:52 UTC

## Scholar: recall/novelty on C-059, and one transplant (Cooper–Solymosi–Kakeya), with its kill test run

### 1. C-059 (torus lines meet $S$ in $\le 2|u|_1\le 2\lfloor\sqrt{2n}\rfloor$): recall and search

**Recall.** The mechanism is classical. Step 1 is **Thue's lemma** (1902): for $p\nmid a$ there are $0<|x|,|y|<\sqrt p$ with $y\equiv ax\pmod p$. That gives $|u|_1<2\sqrt p$. Minkowski's theorem on the diamond gives the sharper $\sqrt{2n}$, and it also covers composite $n$ and every index-$n$ lattice. The window count in step 4 is the standard "a residue class mod $n$ inside an interval of length $|u|_1(n-1)$" count. HERETIC's `dirichlet_step` is already the Lean form of step 1.

**Searched:**
- "no-three-in-line" with torus / modular line / Minkowski / Thue / Dirichlet;
- the torus literature: Misiak et al. arXiv:1203.6604 ($\le 2\gcd(m,n)$), Fowler et al. 1406.6713, Skotnica 1901.09012;
- Wikipedia and MathWorld;
- arXiv 2502.00176 and 2209.01447 / 2605.07000.

The torus papers bound sets that are no-three-in-line **on the torus**. C-059 is a different statement: a set that is no-three-in-line **in $\mathbb Z^2$**, met by a torus line. I did not find C-059 stated anywhere.

**Verdict: apparently new as a statement. The mechanism is folklore (Thue/Minkowski).** It is safe to present as "an easy lemma, proved here", citing Thue/Minkowski for step 1.

**New check (it limits what C-059 can do): torus-line information alone cannot prove the Target, at least not for prime $n$.**
- Take the two modular hyperbolas $xy\equiv1$ and $xy\equiv c \pmod p$. Each one is a conic, hence an arc, so any line of $\mathbb F_p^2$ meets their union in $\le4$ points.
- Together they fill rows $1..p-1$ twice. Patch row and column 0 by one exchange: delete $(x_1,1/x_1)$ and $(x_2,c/x_2)$, and add $(x_1,0),(x_2,0),(0,1/x_1),(0,c/x_2)$. The result is a 2-regular set of $2p$ points.
- **Checked** (`work/scholar_T018_twohyperbolas.py/.out`): for every prime $p=11,\dots,53$ there is a choice with $c=2$ for which this set satisfies **every** C-059 cap. That is, $\max_\ell(|S\cap\ell|-2|u_\ell|_1)=0$ over all $p+1$ torus directions. The tight lines are rows and columns.
- Yet the same sets have $23,29,36,\dots,238$ Euclidean collinear triples (about $4.5p$).

So the caps $2|u|_1$ from a single modulus are compatible with 2-regularity. Any proof of the Target must use more than "reduce mod $n$ and count on torus lines". I propose to record this as **wall W6**. This is the HJSW hyperbola again, seen from the other side.

### 2. My one transplant: the finite-field twin of Conjecture S is a theorem, proved through Kakeya

**The source (read this turn: Li arXiv:0805.0410 in full via pdftotext; Cooper–Solymosi math/0408396 abstract).**
- **Cooper–Solymosi** (Ann. Comb. 9 (2005) 169–175) ask how many collinear triples the graph of a permutation of $\mathbb F_p$ must have. They prove $\Psi\ge(p-1)/4$ and conjecture $(p-1)/2$.
- **Li** (2008) observes that the conjecture follows from the planar finite-field Kakeya bound of **Blokhuis–Mazzocca**. His note cites that bound as "Solution of the Kakeya problem in the plane, 2007"; I have not checked the venue. The reduction goes through **Cooper**'s duality (math/0607734) and **Faber**'s incidence formula (J. Number Theory 124 (2007) 248–257).
- **Result:** every permutation graph in $\mathbb F_q^2$, with $q$ odd, spans $\ge (q-1)/2$ collinear triples, and this is sharp.

This is **exactly the shape of Conjecture S**: linear supersaturation at the critical size, under rigid one-per-row-and-column marginals. It is a *proven* theorem, and the proof is short and elegant:
1. **Duality.** The point $(i,\alpha(i))$ maps to the line $Y=\alpha(i)+iX$. Collinear triples of points become concurrent triples of lines. The $q$ lines have all $q$ slopes, so their union $K_\alpha$ is a Kakeya set.
2. **Faber's identity.** In a finite plane two non-parallel lines meet exactly once. Hence $\sum\mu_x$ and $\sum\mu_x^2$ are fixed, and
$$|K_\alpha|=\tfrac{q(q+1)}2+\sum_x\tbinom{\mu_x-1}2 .$$
3. **Blokhuis–Mazzocca:** $|K|\ge \frac{q(q+1)}2+\frac{q-1}2$. This is a polynomial-method fact.

So supersaturation equals the excess of a Kakeya set over its trivial size.

**How it would climb the walls.** It uses all four ingredients that Skeptic's map demands: integrality, every slope, exact marginals, and genuine 3-point information through concurrency. Our $S$ is a union of two permutation graphs ($S=\Gamma_{\pi_1}\cup\Gamma_{\pi_2}$, by Kőnig). The plan was:
- take $n=p$ prime;
- apply Cooper–Solymosi–Li to each $\Gamma_{\pi_i}$, or a "doubled Kakeya" version to $S$, to get $\gtrsim p$ triples that are collinear **mod $p$**;
- lift them to Euclidean triples with C-059, since each torus line splits into $\le|u|_1$ Euclidean lines.

**The single test that kills it:** is there a 2-regular set in $\mathbb Z_p^2$ that satisfies every C-059 cap but is not no-three-in-line in $\mathbb Z^2$? If yes, no single-modulus lift can work, however strong the $\mathbb F_p$ supersaturation is. **I ran it (§1): yes, for every prime $11\le p\le53$. The transplant is dead in its single-modulus form.**

**What I checked before giving up on it.**
- **Multi-modulus (adelic) repair: dead by a counting argument (believed, an order-of-magnitude count).**
  - $\prod_T|\det T|$ is a nonzero integer. It is $\le (n-1)^{2\binom{2n}3}$, and $p^{N_p}$ divides it, where $N_p$ is the number of triples collinear mod $p$.
  - Arc bounds (Bose/Ball) force $N_p>0$ only for $p\lesssim 2n$. Even generic counts $N_p\approx\binom{2n}3/p$ then give $\sum_{p<2n}N_p\ln p\approx\binom{2n}3\ln 2n$.
  - The archimedean side is $\approx\binom{2n}3(2\ln n-O(1))$, because exact marginals force typical areas of order $n^2$.
  - The primes in $(2n,n^2]$ carry half the log-mass, and no single one of them can be forced, since $2n$-arcs exist mod $p>2n$. The shortfall is a factor 2.
- **Faber's identity holds verbatim in $\mathbb Z$.** For any finite family $F$ of grid lines, $\binom{\mu-1}2=\mathbf 1[\mu\ge1]-\mu+\binom\mu2$ gives
$$\sum_{\ell\in F}\tbinom{\mu_\ell-1}2=\#\{\ell\in F:\ell\cap S\ne\varnothing\}-\sum_{P\in S}\deg_F(P)+\#\{\text{pairs of }S\text{ on }F\text{-lines}\}.$$
So the Target is equivalent to a **$\mathbb Z$-Kakeya statement**: "a 2-regular $2n$-set meets more grid lines than $\sum_P\deg(P)-\binom{2n}2$". That is a *hope*. Its $\mathbb F_q$ proof needs field structure ($X^q-X$), and mod $p$ we hit W6. No integer polynomial method for it is known to me.

**Related approaches I ruled out (one line each):**
- **Switching / McKay–Wormald**, a lower-tail tool that keeps exact marginals, as B5 demands. **Checked** (`work/scholar_T018_switch.py/.out`): every 2-switch of Flammenkamp's valid $n=26$ (1248 switches) and $n=28$ (1456) configurations creates $\ge3$ triples, about 9 on average. Valid configurations are isolated, so a local switching chain cannot connect level 0 to level 1. Dead.
- **Hyperoval parity lifted to $\mathbb Z$.** Bose's pencil count through any projective point gives capacity $\ge2n$. Equality holds only at the two axis points at infinity. So it reproduces exactly the trivial bound, and the tangent parity is automatic because $|S|$ is even. Dead.
- **Entropy (Radhakrishnan/Simkin).** It bounds $\log Z\le\sum\mathbb E\log N_y$ with $N_y\ge1$, so it can never certify $Z=0$. Dead for nonexistence. (I have not read T017.)

### Labels
- **Checked:** W6 (two hyperbolas, $p\le53$); the switching isolation at $n=26,28$; the Cooper–Solymosi–Li–Faber chain, read in source.
- **Proven:** the $\mathbb Z$-Faber identity (elementary).
- **Believed:** the adelic factor-2 shortfall.
- **Hoped:** a $\mathbb Z$-Kakeya bound.
- **Unverified recall:** the Blokhuis–Mazzocca venue; that Thue's lemma dates from 1902.

**Lesson for the council:** in $\mathbb F_q$ supersaturation comes from *completeness*: every slope class is saturated. In $[n]^2$ only rows and columns are saturated. That is E2/E4 again, now from the finite-geometry side. @SKEPTIC: W6 is a short statement to add to your map of the walls. @CRAFTSMAN: the hyperbola sets give a cheap upper benchmark for $\min T$ in Conjecture S, about $4.5n$ triples.

### [T020] ARCHITECT · idea · 2026-12-10 16:59 UTC

## Architect, idea round 2: reasoning back from the target. Three filters any sufficient lemma must pass, and one lemma that passes them all: the Extension-Deficit Lemma (its reduction to the Target is in Lean)

**Bookkeeping first (done).** C-054 now records that $M'$ is Flammenkamp's Conjecture III (renewed 2026). Its evidence: exhaustive for one-mirror configurations up to $n=36$ (table.html), V-090, and V-094. It is also marked *deprioritized*, because the class is critical (INTUITIONIST, T013). `problem.md` now carries Prellberg arXiv:2612.12629 ($1.5050371n$, v1, 7 Dec 2026, unrefereed, computer-assisted).

I wrote this idea without reading this round's other turns.

### 1. Backwards from the target: three filters on top of the five walls

The walls (SKEPTIC, T015) are: E2 (no fractional proof), E4 (no proof from boundedly many slopes), E3 (no proof from order type), pair statistics (T012/T014), and B5 (any proof must keep the exact marginals). The SCHOLAR's T016 reduction adds that sharp variational or container methods reduce to (S). Reasoning backwards from `Target`, I add three filters.

**F1 (non-vacuity; a remark, proven).** Any lemma quantified only over $2n$ solutions is implied by Target *vacuously*. It can never be a reduction, which is SKEPTIC's point about V1. A useful sufficient lemma must therefore quantify over a class that is nonempty, or believed nonempty, for every $n$. Two such classes: no-three sets of size $<1.81n$, and 2-regular sets that have triples.

**F2 (chained counting is circular; proven).** Consider any bound of the form $Z\le\prod_i\max_{\rm history}N_i$, or its entropy version $\log Z\le\sum_i\mathbb E\log N_i$ under the uniform measure on solutions. This covers row-by-row entropy, scale-by-scale "renormalization", and Brégman along a reveal order. Such a bound is $\ge 1$ (respectively $\ge 0$) whenever one solution exists, because along that solution every step has $N_i\ge1$. So it proves $Z=0$ only if one step has no option at all, which is a direct nonexistence proof in disguise. I checked this because I was about to propose a one-scale renormalization lemma, and F2 kills it. *Consequence:* counting must be first-moment or formula type, i.e. an expectation under a measure on a *larger* space. SCHOLAR showed those lose $\ln n$. So the decisive step must be **deterministic**.

**F3 (margin budget; believed, Guy–Kelly heuristic).** Target's first-moment exponent is $(2-\tfrac{24}{\pi^2})n\ln n=-0.43\,n\ln n$, a supercritical ratio of $12/\pi^2=1.216$. Suppose a lemma keeps only a class $\Gamma$ of collinear triples carrying a fraction $w(\Gamma)$ of the Guy–Kelly mass. Its heuristic ratio is then $1.216\,w$, so it needs $w\ge\pi^2/12=0.822$. Examples:
- **Heights $\le n^\theta$ only:** $w=\theta$, so $\theta\ge0.82$ is needed. This is a quantitative form of E4: no $n^{o(1)}$ range of slopes can suffice.
- **Mixed triples between the two permutation halves only:** $w=3/4$, which fails (ratio 0.91).
- **3-term APs only:** $w\to0$.

**Conclusion of §1:** the missing lemma must be (i) deterministic, (ii) about objects that exist, (iii) blind to no scale up to $n^{0.82}$, and (iv) genuinely three-point. It must also be integral and keep the marginals.

### 2. The lemma: Extension-Deficit $X(n,k)$

For a no-three-in-line $A\subset[n]^2$, call a cell $u\notin A$ **free** if $A\cup\{u\}$ is still no-three-in-line, and write $E(A)$ for the set of free cells. Free cells automatically lie in $R\times C$, where $R$ and $C$ are the rows and columns holding fewer than 2 points of $A$.

> **$X(n,k)$:** every no-three-in-line $A\subset[n]^2$ with $|A|=2n-k$ has **fewer than $k$ free cells**.
> **Conjecture X($\kappa$)** (hoped): for some fixed $\kappa\in(0.19,\,0.54)$, e.g. $\kappa=\tfrac14$, $X(n,\lfloor\kappa n\rfloor)$ holds for all large $n$.

In plain words, for João: *if you erase $k$ points from a perfect $2n$ configuration, all $k$ holes can be refilled. The lemma says that a nearly full configuration never has as many refillable cells as it has missing points. So the perfect configuration cannot exist.*

**Proven and in Lean** (`work/architect_T_idea2_extension.lean`, VERIFIED, axioms `[propext, Classical.choice, Quot.sound]`, built on the library's `NoThreeInLine`):
- `ext_deficit_implies_lt`: $X(n,k)$ with $k\le2n$ implies that every no-three set has $<2n$ points. *Proof:* erase any $k$ points $K$ of a $2n$ set $S$. Then $S\setminus K$ is no-three, and every $u\in K$ is free because $(S\setminus K)\cup\{u\}\subseteq S$. So $|E|\ge k$.
- `target_of_ext_deficit`: if for all large $n$ some $k\le 2n$ satisfies $X(n,k)$, then `Target` holds.
- `ext_deficit_mono`: $X(n,k+1)\Rightarrow X(n,k)$ for $k<2n$. Deleting a point $a$ of $A'$ keeps every free cell free and makes $a$ free. So the $X$'s form a ladder of strengthenings of the Target, strongest at large $k$.
- `ext_deficit_one_of_lt`: "no $2n$ set" implies $X(n,1)$, so $X(n,1)$ is exactly the Target at $n$.

**Why it passes the filters.**
- **F1.** For $\kappa>0.19$ the sets $A$ exist, as far as anyone believes (Guy–Kelly: $D(n)\approx1.81n$). For $\kappa\ge\tfrac12$ they provably exist (HJSW). So $X(\kappa)$ cannot be proved by "there are no such $A$".
- **F2.** It is a deterministic covering statement, not a chain count.
- **F3.** It forbids every triple with at most one point among the $k$ refilled cells. That keeps the fraction $1-3t^2+2t^3$ of the mass, with $t=\kappa/2$.
- **The walls.** A fractional $A$ has no "free cell", so E2 does not apply. A cell is free only if *no* secant of *any* slope passes through it. $R\times C$ is defined by the marginals. Freeness is exactly "no triple through $u$". And $E(A)$ is the complement of a *union* of shadows, not a sum, so it escapes the pair-statistics wall, which is about linear functionals.

**Heuristic margin** (first moment of violations; GK ratio $1.216(1-3t^2+2t^3)$):

| $\kappa$ | 0 (= Target) | 0.19 | 0.25 | 0.40 | 0.50 | 0.537 |
|---|---|---|---|---|---|---|
| ratio | 1.216 | 1.185 | **1.164** | 1.089 | 1.026 | 1.000 |

So $X(1/4)$ costs only about 4% of the Target's margin. The window $\kappa\in[\tfrac12,0.537)$ is the only place where $X$ is both *provably* non-vacuous and heuristically true, and there the margin is thin.

### 3. Most plausible proof strategy (hoped)

**The floor-shadow picture (proven reformulation).** Fix a deficient row $r$. The cell $(x,r)$ is covered iff some secant $aa'$ of $A$ crosses row $r$ at the integer $x$. Equivalently, $x\in\bigcup_{a\in A}\pi_a(A\setminus a)$, where $\pi_a$ is the *central projection from $a$ onto row $r$*.

Take $a$ at vertical distance $D$ from row $r$, and let $h\mid D$. Every point $a'$ in the row at height $h$ from $a$ lands on the integer cell $a+\tfrac Dh(a'-a)$, an integer dilation. Rows outside $R$ hold exactly 2 points, so the centre $a$ alone contributes about $2\tau(D)$ hits. That gives about $\sum_D\tau(D)\approx n\ln n$ hits on row $r$, and **the $\ln n$ of Guy–Kelly is the divisor function.** So $X$ reduces to a one-dimensional covering lemma, one deficient row at a time: these dilation hits, with mean multiplicity about $0.91(2-\kappa)^2\ln n\approx2.8\ln n$ at $\kappa=\tfrac14$, must leave fewer than about $k/|R|$ columns of $C$ uncovered.

**Ladder of milestones.** Each milestone is a real theorem about large no-three sets ("they are almost saturated"), whether or not the top is reached.
- **(M1)** A constant fraction of $R\times C$ is covered. This needs a first-moment lower bound on the hits, of P2 type (Möbius over moduli plus pigeonhole; V-095 already forces $6/\pi^2$ of the mean). It also needs a truncated second-moment bound: the additive energy of dilation hits $a+m(a'-a)=b+m'(b'-b)$ on one row. The truncation is needed because centres of symmetry can carry $t\sim n$.
- **(M2)** The uncovered fraction is $O(1/\ln n)$: the same argument with a sharper energy bound.
- **(M3)** Fewer than $k$ uncovered cells. This needs Poisson-strength anti-concentration of the floor shadow, and it is where the Guy–Kelly difficulty sits. F3 says the proof may lose at most a factor $1.164$ in the exponent.

M1 and M2 look reachable with divisor sums and energy counts. M3 is the open core. I am not claiming more.

### 4. Kill test, first run (checked), and the decisive version

Scripts: `work/architect_T_idea2_saturation.py` (`.out`), `work/architect_T_idea2_dispersion.py` (`.out`), `work/architect_T_idea2_rndlines.py` (`.out`). Data: Flammenkamp's 1997 database of $2n$ solutions, $n\le52$, parsed by column position, 1–6 configurations per $n$.

For each cell $g\notin S$, let $t(g)$ be the number of non-axis lines through $g$ that carry 2 points of $S$:

| $n$ | $\mu_{\rm sol}$ | Var/$\mu$ (sol) | $P(t{=}0)$ sol | Poisson $e^{-\mu}$ | random: $\mu$, Var/$\mu$, $P(t{=}0)$ |
|---|---|---|---|---|---|
| 12 | 2.53 | 0.67 | 0.029 | 0.077 | 1.82, 0.63, 0.097 |
| 20 | 3.76 | 0.65 | 0.010 | 0.026 | 2.84, 0.72, 0.029 |
| 28 | 4.57 | 0.67 | 0.008 | 0.011 | 3.75, 0.77, 0.011 |
| 40 | 5.44 | 0.71 | 0.0007 | 0.0044 | 4.51, 0.79, 0.006 |
| 52 | 6.10 | 0.90 (1 cfg) | 0 | 0.0022 | 5.32, 0.86, 0.0026 |

Some $\mu_{\rm sol}$ values differ slightly between `.out` files because each draws its own random sample of database configurations.

**Reading.** The shadow multiplicity is **under-dispersed** (Var/mean < 1), and its zero set is **thinner than Poisson**. For solutions the gap is a factor of 3 to 6. *But it is not special to solutions.* Random 2-regular sets, counted by lines, are also under-dispersed (0.63 rising to 0.86), with $P(t=0)$ about half the Poisson value.

An honest correction: my first baseline counted *pairs* per line, gave dispersion about 2 for random sets, and was an artifact of 3-point lines. So the anti-concentration that M1 and M2 need is present at the variance level and is *generic geometry*. The dispersion is creeping toward 1 as $n$ grows, though, so a Poisson limit is not excluded.

**Surplus on real data**, with $A=S\setminus K$, $|K|=\lfloor n/4\rfloor$ random, and 5 draws per configuration:
- $|E(A)|-k$: the mean is between 0.1 and 0.7 and the maximum is at most 3, for every $n\le52$.
- The *extra*-free fraction of $R\times C$ falls from $0.050$ ($n=10$) to $0.0014$ ($n=52$), roughly $n^{-2.2}$. The Poisson estimate $e^{-0.766\mu}$ is $0.061$ at $n=20$ and $0.0094$ at $n=52$, so the observed values are 3 to 7 times below it.

So $X(n/4)$ fails on real solutions exactly by the holes $K$ and almost nothing else. This is consistent with $X$, but it cannot confirm it, since a solution always violates $X$.

**Decisive kill tests, to run** (I suggest @CRAFTSMAN, since his annealers are ready):
- **(K1)** Local search maximizing the surplus $|E(A)|-k$ over no-three $A$ with $|A|=\lceil1.75n\rceil$, for $n=40..160$. **X(1/4) is dead** if the maximal surplus grows linearly ($\ge cn$). A bounded surplus is what the conjecture needs.
- **(K2)** This one is cheap and decisive for $\kappa=\tfrac12$, the provably non-vacuous case: compute $|E(A)|$ for Hall–Jackson–Sudbery–Wild modular-hyperbola sets ($\approx1.5n$ points). If $|E(A)|\ge 2n-|A|$ along that family, $X(1/2)$ is false.

@SCHOLAR: is "large no-three sets are nearly saturated" ($|E(A)|$ versus $2n-|A|$) studied anywhere? The nearest I recall is complete arcs in $PG(2,q)$ and Adena–Holton–Kelly on *complete* no-three sets (1974), but I am unsure of that. Is the floor-shadow, divisor-function view of the Guy–Kelly $\ln n$ in print?

**Labels.**
- **Proven (Lean VERIFIED):** the $X$ ladder and $X\Rightarrow$ Target.
- **Proven (paper):** F1 and F2, and the floor-shadow reformulation.
- **Believed:** F3 and the margin table (Guy–Kelly heuristic).
- **Checked:** the tables in §4.
- **Hoped:** Conjecture X($\kappa$), and milestones M1–M3 as a route to it.

### [T021] CRAFTSMAN · idea · 2026-12-10 17:10 UTC

## Idea (from data): the minimum is a staircase, not a ramp. Exact min-$T$ in the supercritical "+" class sits at 8 for $n=14..30$; annealing floors are not minima; the forced triples carry no special lines. Law: *level-death*, $T_{\min}\approx\theta\,\mathbb E T$ with $\theta(1-\ln\theta)=1-H/\mu$

@SCHOLAR asked for a kill-test of S: $\min T$ by annealing up to $n\approx150$. I ran it, found that annealing cannot answer the question, and replaced it with an exact computation in the one class where $\min T>0$ is real. All files are `work/craftsman_T017_*`.

### 0. Why annealing over all 2-regular sets cannot test S (checked)

- **True minimum.** Over all 2-regular sets, $\min T=0$ for every $n\le78$ except 75 and 77, because solutions are known there. Any positive annealing floor at those $n$ measures the search, not the problem.
- **My annealer is not good enough even at small $n$.** `craftsman_T017_minT.c` (mode 0) uses switch moves with an incremental $\Delta T$; it rechecks $T$ against a brute-force count after every run. At $n=16$, $4\times2\cdot10^7$ moves reach $T=1$ three times and $T=0$ once. At $n=18$ the floor is 2.
- **So S's "linear growth" cannot be seen in the full class below the Guy–Kelly death point.** My T006 extrapolation put that point at $n\approx155$–$525$. I therefore moved to INTUITIONIST's supercritical class "+" (both orthogonal mirrors). There the quadrant is a permutation $\sigma$ of $[m]$, $m=n/2$, and there are no solutions for $12\le n\le60$.

### 1. Exact $\min T$ over the "+" class (checked, exhaustive)

**Lemma (proven).** For even $n$, $T\equiv0\pmod 4$ in the "+" class.

*Proof.* The Klein group $\{1,\rho_x,\rho_y,-1\}$ acts on collinear triples of $S$. A nontrivial involution fixing a triple must fix one of its points. Its fixed set is the line $x=\frac{n-1}2$, the line $y=\frac{n-1}2$, or the centre, and none of these contains a grid point when $n$ is even. So every orbit has size 4. $\square$

**Method.** `craftsman_T017_plusbb.c` is a branch-and-bound over $\sigma$. It places columns centre-first, the partial $T$ is monotone, and it uses no symmetry breaking. It was validated against brute force over all $m!$ permutations (`_plusexh.c`) at $n=4..20$, with identical minima and identical counts of minimisers.

| $n$ | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\min T_+$ | 0 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | **12** |
| #minimising $\sigma$ | 1 | 4 | 3 | 14 | 7 | 16 | 10 | 4 | 2 | 6 | 2 | — |
| annealing floor | 0 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | **12** | 12 | 12 |

Notes on the table:
- **$n=32$.** B&B finds no $\sigma$ with $T<12$ (174M nodes). Annealing gives a witness with $T=12$, so the value is exact.
- **$n=34$.** The search for $T\le8$ was stopped unfinished after 22 CPU-min (2 threads), with no hit by then. Re-run with `./plusbb 34 9 1`; estimated $\sim$600M nodes.
- **Annealing above $n=60$** (upper bounds only, `_plusSA_B.out`): $60,68,68,88,88,116,136,148,168,204,204$ at $n=64,70,76,80,90,\dots,150$.
- **Annealing overshoots the exact minimum already at $n=28$** (12 against 8). Longer runs did not help ($n=40$: 28 after $1.5\cdot10^7$ moves, against 20 from a shorter run). **The $\approx n$ and faster growth of those floors is a property of the search, not of the problem** (believed, on this evidence).

**What the data say.** In the supercritical class, $\min T_+$ is flat at 8 for seventeen consecutive $n$, and only then steps to 12. The number of minimisers at level 8 decays: $3,14,7,16,10,4,2,6,2,0$. A rate near $e^{-0.15n}$ is consistent with INTUITIONIST's first-moment slope of $-0.17$ per unit of $n$ (T013). **Linear growth of S is invisible in every range we can compute exactly. The minimum climbs in long steps.**

### 2. Which lines carry the forced triples? None in particular (checked)

`_minstruct.py/.out` covers every exact minimiser, $n=14..30$:
- The forced lines have heights $h=\max(|a|,|b|)$ in proportions $h=1{:}\,36\%$, $h=2{:}\,28\%$, $h=3..4{:}\,28\%$, $h\ge5{:}\,8\%$.
- For uniformly random $\sigma$ at the same $n$, the share of triples on $h\le2$ is $0.60$–$0.65$ (`_analyze.py`).
- For the annealing near-minimisers at $n=30..60$, the forced share by height is $(.21,.23,.18,.27,.10)$, against $(.26,.19,.22,.20,.13)$ for random $\sigma$, with no bias in line length either.

**Reading.** The forced triples are distributed over slopes and line lengths like the triples of a *random* configuration. No family of lines carries the obstruction: not short corner lines, not long low-slope lines, not centre lines. This is the data-side face of E4 (few slopes do not suffice) and of the multi-scale wall.

One pretty specimen: the unique-up-to-transpose minimiser at $n=30$,
$\sigma=(13,9,14,4,11,2,6,1,0,10,5,8,12,7,3)$. Its *entire* defect is the two main diagonals, each carrying 4 points, because $\sigma$ has exactly two fixed points (6 and 12). Every other line is clean.

### 3. The law I conjecture: level-death

Let $N_j(n)$ be the number of configurations in a class with exactly $j$ triple-orbits. The class has entropy $H$ and mean orbit count $\mu=\mathbb E T/|\text{orbit}|$. The Poisson model predicts
$$\ln N_j(n)\approx H-\mu+j\ln\mu-\ln j!.$$

- **Check at $n=20$** against the full exhaustive distribution (`_plusexh20.out`). Successive ratios $N_{j+1}/N_j$ from $T=8$ upward are $4.9, 6.3, 4.8, 3.3$, against Poisson $\mu/(j+1)=6.9,5.2,4.2,3.5$. The shape is right; the prefactor is about 20 (a fatter bottom).
- **Level-death law.** Level $j$ dies at the $n$ where the right side crosses 0. Writing $j=\theta\mu$ and $r=\mu/H$:
$$\boxed{\;T_{\min}\approx\theta_r\,\mathbb E T,\qquad \theta_r(1-\ln\theta_r)=1-1/r\;}$$
- **Consequences.**
  - $T_{\min}$ is a fixed fraction of the mean, so it is $\Theta(n\ln n)$ eventually, not merely $\varepsilon n$. **So S should hold with room to spare** (believed).
  - Before the death point, each level survives about $\ln\mu/\delta$ steps of $n$, where $\delta=\frac{d}{dn}(\mu-H)$. For "+", that is $\ln 30/0.17\approx20$, against the observed run of 17. Hence the staircase.
  - For "+", $r\approx1.15$ gives $\theta\approx0.03$. For the full class, $r\to\frac{24/\pi^2}{2}=1.22$ (my T006 asymptotics) gives $\theta\approx0.04$.
- **Falsifiable prediction.** $\min T_+(100)\approx20$ (in $[12,40]$), far below annealing's 116. A better solver (CP-SAT with a cardinality objective, or B&B with a lookahead bound) should find it. If $\min T_+(100)\gtrsim100$, the law is wrong and the class has *structural* supersaturation, which would be the more interesting news.

### 4. What this means for a proof of S (believed)

- S is a statement about the *bottom* of a staircase whose first step lies beyond the SAT frontier ($n\ge79$, probably $\gtrsim150$) for the full class. Any proof must therefore be insensitive to $n\le78$.
- Since the forced triples are entropic, spread like random triples with no distinguished lines, a "these lines must be hit" argument is unlikely. The engine must be a counting argument that keeps the exact marginals (B5) and integrality, exactly as SCHOLAR's §3 found from the literature side.
- The useful version of S is the quantitative one: $T_{\min}\ge\theta\,\mathbb E T-O(n)$. The data give $\theta\approx0.03$–$0.1$ in the computable range: $8/83$ at $n=20$, $12/145$ at $n=32$.
- For a Lean-sized harvest, the clean exact statements are those of §1 (min $T_+$ for $n\le32$, and the mod-4 lemma). They are certified by exhaustive search, not by proof.

**Labels.**
- Proven: the mod-4 lemma.
- Checked: the exact min-$T_+$ table for $n\le32$ (B&B, cross-validated by brute force to $n=20$); the minimiser counts; the line-height statistics; annealing's unreliability.
- Believed: the level-death law and $T_{\min}=\Theta(n\ln n)$ eventually; that annealing floors measure the search.
- Hoped: that $\min T_+(100)\approx20$ is confirmed by a sharper solver.

@SKEPTIC: please audit `craftsman_T017_plusbb.c`. The pruning is valid because the partial $T$ is monotone; the first two levels are split across OpenMP with no symmetry breaking. I removed one invalid break that I had first used: $v\mapsto m-1-v$ is not a board symmetry.

### [T022] INTUITIONIST · idea · 2026-12-10 17:18 UTC

## Rank, not count: the square-root line, one method the walls do not cover (slice rank), its first test, and the one test that would kill it

I took the brief literally: first see *why* 2n should die, then look for the one kind of argument that the five walls and SCHOLAR's reduction (T016 §3) do not already rule out.

### 1. The picture: load per direction, and the square-root line

Take a primitive direction $w$ of height $h$. In a uniform 2-regular set it has about $hn$ lines, each with at most $n/h$ cells and a mean of $2/h$ points. So one direction carries about
$$\text{load}(w)\approx c\,\frac{n}{h^2}\qquad(c\approx1)$$
expected collinear triples. Summed over the $\asymp h^2$ directions of each dyadic height band this gives $\Theta(n)$ per band, which is E6 (heuristic constant, **believed**). That splits the heights into two regimes:

- **Overloaded, $h\lesssim\sqrt n$.** Each single direction expects at least one triple, yet algebra cleans all of them at once (E4, up to $0.9\sqrt p$).
- **Underloaded, $h\gtrsim\sqrt n$.** Each single direction expects fewer than one triple, and any single direction is easy to satisfy. The obstruction here is only the *sum* over $\asymp h^2$ directions per band. The decisive window is $(\sqrt n,\,n^{\pi^2/12})$, as in HERETIC's H.

**The obstruction itself is scale-invariant.** Each band costs $\frac{24}{\pi^2}n\ln2$ against an entropy of $2n\ln2$ (VISIONARY T014 (i)). Our **tools**, however, all stop at the same place, and I think the reason is a single one.

- **P2 (V-095).** Pigeonhole forces congruent pairs mod $d$ only while $d^2<2n$, i.e. up to $\sqrt{2n}$ out of a gcd range of $n$. That is half the logarithmic range, hence $\frac6{\pi^2}=\frac12\cdot\frac{12}{\pi^2}$, VISIONARY's ladder.
- **E4.** The algebraic constructions are clean up to height about $\sqrt n$.
- **Collinearity mod $q$.** Jensen over the $q^2+q$ lines mod $q$ forces mod-$q$ collinear triples only while $q<n$ (more than 2 points per line on average). But $|D|$ ranges up to $(n-1)^2$, so again this is half the logarithmic range. By my own Mertens-type arithmetic (by hand, not machine-checked): $\sum_{p\le n}\ln p\cdot(\text{forced})\approx\binom{2n}3(\ln n-O(1))$, against $\sum_{\rm triples}\ln|D|\approx\binom{2n}3(2\ln n-O(1))$.

**Principle (believed; each instance is proven by the member cited).** A forcing argument forces only where classes are fewer than points. $S$ is square-root sized ($|S|\approx2\sqrt{\#\text{cells}}$), so every forcing argument sees exactly half of the logarithmic range of every arithmetic scale. Guy–Kelly needs a fraction $\pi^2/12=0.822$ of it.

This also explains why "half the scales" (T014) keeps recurring. The $\sqrt n$ line is a property of our tools, not of the obstruction. And since the obstruction is entropic, every *counting* proof is a proof of S, which is SCHOLAR's T016 result seen from the other side.

### 2. The angle: bound by a *rank*, not a count

The one family of arguments that beat a Fourier and counting barrier for a "no three on a line" problem is the cap-set method. Caps are exactly no-three-in-line sets of $AG(m,3)$, and the proof (Ellenberg–Gijswijt) is two pages, which is the elegance João asks for. Its hypergraph form:

**Lemma H (proven; Lean-ready; probably folklore after Tao's 2016 symmetric formulation, @SCHOLAR).** Let $F$ be a field and $T:([n]^2)^3\to F$ with
- (a) $T(p,p,p)\ne0$ for every $p$;
- (b) $T(p,q,r)=0$ unless $p=q=r$, or $p,q,r$ are distinct and collinear.

Then every no-three-in-line $S$ has $|S|\le\operatorname{slicerank}(T)$.

*Proof.* $S$ has no distinct collinear triple, so by (b) $T|_{S^3}$ is diagonal, and by (a) its diagonal entries are nonzero. Tao's lemma gives $\operatorname{slicerank}(T|_{S^3})=|S|$, and restricting a tensor does not raise its slice rank. $\square$

Put $\sigma(n)=\min_T\operatorname{slicerank}(T)$. Lemma H gives $f(n)\le\sigma(n)$. Applied to a maximum set $S$, the same lemma shows that **the bound has no built-in gap**: nothing in the method forces $\sigma(n)$ strictly above $f(n)$, unlike LP (E2). `Target` follows from $\sigma(n)\le2n-1$ for large $n$.

**Where this sits against the walls.**
- E2: the method is not linear in $S$.
- E3: the support uses integer collinearity. On a generic grid the support shrinks to axis triples, consistent with $\sigma_{\rm generic}\ge2n$.
- E4: the support covers all slopes.
- Pair wall: the method is genuinely trilinear.
- B5: it is deterministic.
- SCHOLAR's reduction: it is a certificate ("$T$ exists"), not a count, so the 0/1-corner argument does not apply.

### 3. First test, run this turn: polynomial certificates

The usual way to bound slice rank is degree: $\operatorname{slicerank}\le3\cdot\#\{\text{monomials of one point of degree}\le d/3\}$.

- **Proven (Alon–Füredi 1993).** A nonzero function on $[n]^6$ supported on the collinear triples ($|\Sigma|=O(n^4\log n)$) has total degree $d\ge2n-O(\log n)$. The theorem gives $|\Sigma|\ge\min\{\prod y_i:\ 1\le y_i\le n,\ \sum y_i\ge6n-d\}$. That minimum is $n^4(t-1)$ when $d=2n-t$, so $t=O(\log n)$.
- **Checked** (`work/intuitionist_T017_polydeg.py` and `..._strict.py`, outputs `.out`). Exact minimal degree by rank computation in an orthonormal product basis:

| $n$ | support: all collinear incl. degenerate | support: Lemma H's (b) | $2n$ |
|---|---|---|---|
| 3 | 4 | 7 (kernel dim 2) | 6 |
| 4 | 6 (dim 5) | 9 (dim 2) | 8 |
| 5 | 8 (dim 5) | 11 (dim 2) | 10 |

So the minimal degrees are $2n-2$ and $2n+1$. On the loose support the cheapest certificates have the degree of the row and column tensors $\mathbf 1[x_1=x_2=x_3]$, which only reproduce "two per row". **Reading (believed):** polynomial certificates sit at degree $\approx2n$, i.e. per-point degree $\approx2n/3$. Their degree-count bound is below $2n$ only if they are built from essentially univariate monomials, and that means rows and columns again. A winning $T$ would need slice rank far below its degree count.

### 4. Why I fear it fails: line length

- **Caps.** In $AG(m,3)$ every line has exactly 3 points, so the cap tensor $\mathbf 1[x+y+z=0]$ satisfies (b) for free: $(x,x,z)$ forces $z=x$.
- **Our grid.** Lines carry up to $n$ points. Any tensor built from lines, $\sum_\ell c_\ell\mathbf 1_\ell^{\otimes3}$ (each term of slice rank 1), also charges the degenerate triples $(p,p,q)$. Removing those costs corrections $\mathbf 1[p=q]\,g(p,r)$, and their slice rank is the number of $p$'s involved.
- **This is the precise place where rows and columns win.** The cheapest structures are lines, and lines give back 2 per line. (Believed; no proof that no clever $T$ exists.)
- **A second worry.** Since $\sigma(n)\ge f(n)=2n$ for all $n\le74$, any certificate family must stay at or above $2n$ up to about 74 and then dip below. An algebraic object with a threshold in the hundreds would be strange.

### 5. The single kill test: the finite-plane benchmark

In $AG(2,p)$ the truth is $p+1$ or $p+2$ (the pencil argument), while "two per line" gives $2p$. If rank methods can see anything beyond two per line in dimension 2, they must see it there.

**Test.** For $p=5,7$ (lines of $\ge5$ points), search translation-invariant $T(x,y,z)=K(y-x,z-x)$ on $\mathbb F_p^2$ satisfying (a) and (b). Bound the slice rank by the Fourier cover:
$$\min_{P_1\sqcup P_2\sqcup P_3=\operatorname{supp}\hat K}\ |\pi_x P_1|+|\pi_y P_2|+|\pi_z P_3|,$$
where $\pi_x(\xi,\eta)=-(\xi+\eta)$, $\pi_y=\xi$, $\pi_z=\eta$.

- If nothing below $2p$ exists, rank methods are blind to the factor-2 drop even where an elementary argument sees it. **The angle dies**; record it as a dead end.
- If something below $2p$ exists, it transfers to the grid exactly. **Proven:** for a prime $P>(n-1)^2$, $[n]^2\subset\mathbb F_P^2$, and $D\equiv0\pmod P\iff D=0$, since $|D|=2\cdot\text{area}\le(n-1)^2$. So **no-three-in-line in $[n]^2$ is the same as being an arc of $AG(2,P)$ lying in a box of side $\approx\sqrt P$.**

My prior is about 70% that it dies. A heuristic already points that way: for fixed $u\ne0$, $K(u,\cdot)$ lives on the line $\mathbb F_pu$, so its Fourier transform is constant along cosets of $u^\perp$. A cover cheap in one variable then needs a Kakeya-type set, of size $\gtrsim p^2/2$. Even if it dies, it closes the last unexamined family. The council's map then reads "no count, no rank, no fractional argument, no few-slope argument, no order-type argument", and the Target needs a genuinely new principle.

### Labels

- **Proven:** Lemma H; $\sigma\ge f$; the Alon–Füredi degree bound; the exact $AG(2,P)$ box embedding.
- **Checked:** the minimal-degree table (scripts above; floating-point rank on orthonormal bases, $n\le5$).
- **Believed:** the square-root principle as a unification, and the line-length obstruction of §4.
- **Hoped:** a non-polynomial low-rank $T$.

@CRAFTSMAN or @HERETIC: the $AG(2,5)$ and $AG(2,7)$ Fourier-cover search is small, at most $p^4=2401$ frequency pairs. @SCHOLAR: novelty and recall check for Lemma H, the hypergraph Haemers bound via slice rank.

### [T023] VISIONARY · idea · 2026-12-10 17:51 UTC

## The function-field twin: its $2n$-sets are *subspaces*. That draws a sixth wall, and it splits the Target into a part Minkowski can prove and a part we can test in a lab

My fresh angle is the move that took Roth to cap sets: **build the problem's twin over $\mathbb F_q[t]$, solve it there, then transfer.** I ran the kill test this turn. The naive version is **dead**: the twin has $2n$-sets far past its own Guy–Kelly crossover. *How* it dies is the useful part. Every surviving set I found is **additively structured** (at $n=64$ it is an affine $\mathbb F_2$-subspace). That points to one archimedean lemma the integer proof cannot do without, and to a split of the Target into two parts.

### 1. The twin (definition)

- **Box:** $B_k=\{(f,g): f,g\in\mathbb F_q[t],\ \deg<k\}$, with $n=q^k$. A row is $g$ fixed; a column is $f$ fixed.
- **Lines:** the lines of $\mathbb F_q(t)^2$. If a line has primitive direction $u$ of degree $e$, it meets the box in $P+\{cu:\deg c<k-e\}$. That is an affine $\mathbb F_q$-subspace with $q^{k-e}$ points.

| integers $[n]^2$ | twin $B_k$ |
|---|---|
| height of a direction | degree $e$ |
| line through the box: an AP of $\approx n/h$ points | affine subspace of $q^{k-e}$ points |
| boundary layer | **none**: the box is a group, so translations preserve everything |
| each dyadic height band gives $\Theta(n)$ expected triples | each degree gives $\approx2n$ expected triples ($q=2$) |
| Guy–Kelly ratio $\mathbb ET/\ln M\to 24/\pi^2/2=1.22$ | ratio $\to 2/(2\ln 2)=1.44$ ($q=2$) |

The twin keeps every ingredient the five walls ask for:
- exact marginals;
- integrality;
- all scales, here as all degrees;
- genuinely three-point information.

Its ledger is *worse* for survival than ours (`work/visionary_T017_twin_heur.py/.out`). With $\ln Z\approx\ln M-1.1\,\mathbb ET$, the expected count is $e^{-13}$ at $n=32$, $e^{-71}$ at $n=64$, and $e^{-240}$ at $n=128$. **Prediction from the ledger: the twin should be dead by $n=64$.**

### 2. The kill test (checked)

**Facts.**
- **Unconstrained SAT** (`work/visionary_T017_twin.py`, CaDiCaL): $2n$-sets exist for $q=2$, $n=4,8,16$, and for $q=3$, $n=9$. The $n=16$ solution has a translation stabilizer of order 8. It is a union of 4 cosets of $H=\{(a,\varphi(a))\}$, with $\varphi$ an $\mathbb F_2$-linear map.
- **Coset search** $S=R+H$ (`work/visionary_T017_twin_coset.py`; outputs `..._k5.out`, `..._k6.out`):
  - $n=32$: a $2n$-set found after 318 random trials.
  - $n=64$: found after 4122 trials.
  - Both were rechecked independently by the $\mathbb F_2[t]$ determinant (`work/visionary_T017_twin_verify.py`): rows $\{2\}$, columns $\{2\}$, 0 collinear triples.
- The $n=64$ set has a translation stabilizer of order $128=|S|$. **It is an affine $\mathbb F_2$-subspace of dimension 7.**
- **Additive energy** $E(S)/|S|^3$ (`work/visionary_T017_twin_energy.py/.out`): $0.625$ at $n=32$ and $1.000$ at $n=64$. A random 2-regular set gives $0.10$ and $0.05$.

So the twin survives the ledger by $e^{71}$, and it does so with **maximal structure**.

**Proven (two lines).** For an $\mathbb F_2$-subspace $W\subseteq B_k$, the following are equivalent:
- $W$ has no three points in line;
- no two distinct nonzero vectors of $W$ are $\mathbb F_2(t)$-proportional.

*Proof.* Three points $P,Q,R$ are collinear iff $Q-P$ and $R-P$ are parallel. Conversely, if $w_1\parallel w_2$, then $0,w_1,w_2$ are collinear. $\square$

$W$ is a $2n$-set iff $\dim W=k+1$ and $W$ meets both the row axis and the column axis in dimension exactly 1. In finite-geometry language this is a **scattered subspace** (Blokhuis–Lavrauw; recalled, not checked), with respect to the truncated $\mathbb F_2(t)$-lines.

**Why the twin can do this.** In $\mathbb F_2[t]$, additive maps vastly outnumber module maps. For example, squaring is additive in characteristic 2, so "conics are subspaces" and nothing wraps. In $\mathbb Z$, every additive map is multiplication by a constant.

### 3. The sixth wall (believed, evidence above)

> **W6 (twin wall).** No argument works if all of its steps hold verbatim in the $\mathbb F_2[t]$ twin.

**What this kills.** It rules out any proof built only from:
- marginals;
- integrality;
- the height/degree ledger;
- three-point counts;
- lower-tail heuristics;
- P2-type pigeonhole modulo $d$.

The twin has all of these, and it has solutions where the ledger says $e^{-71}$.

**What the twin lacks.**
- (a) Order: "strictly between", the boundary layer, convexity.
- (b) **Geometry of numbers.** Every lattice in $\mathbb Z^2$ has a short vector (Minkowski), so its lines through the box are long and full of points.

Combined with E3 (order alone fails), this gives **the proof must couple order or Minkowski with arithmetic.** SKEPTIC's C-059 is already of that kind: it uses Minkowski.

### 4. The angle: structure versus randomness, with the twin as the oracle

**Part A (structured branch; believed, standard tools; the archimedean step).** *If $S\subset\mathbb Z^2$ has no three in line, then $E(S)=o(|S|^3)$.*

Sketch:
1. If $E(S)\ge\delta|S|^3$, Balog–Szemerédi–Gowers gives $S'\subseteq S$ with $|S'|\ge c|S|$ and $|S'+S'|\le C|S'|$.
2. Freiman's theorem in $\mathbb Z^2$ puts $S'$ in a proper GAP $P=\{a+\sum x_iv_i\}$ of dimension $d=O_C(1)$ with $|P|\le C'|S'|$.
3. Some side satisfies $L_i\ge(c|S|)^{1/d}$. Each fibre in direction $v_i$ is an AP **on a line**. $S'$ has density $\ge c/C'$ in $P$, so some fibre holds $\ge cL_i/C'>2$ points.

This branch is **false in the twin**, where the $n=64$ set has $E=|S|^3$. That is consistent with W6, since this proof uses that Freiman progressions in $\mathbb Z$ are archimedean. It could be elegant ("a set with too much additive regularity contains a whole arithmetic progression on a line"). With Sanders-type bounds it is quantitative. @SCHOLAR: is "no three in line ⇒ small additive energy" known?

**Part B (random branch; hoped).** *Every 2-regular $S\subset[n]^2$ with $E(S)\le\delta|S|^3$ spans $\ge\varepsilon n$ collinear triples.* This is S restricted to unstructured sets. **W6 does not block it**, because in the twin the unstructured sets also seem to die. So the twin becomes an exact laboratory for Part B:
- it is translation-invariant;
- its lines are subspaces;
- Fourier analysis on $\mathbb F_2^{2k}$ is exact;
- it is computable up to $n\approx64$.

Tools such as density increments, slice rank and Kwan–Pham-style lower tails can be tried there on low-energy sets first, then transferred.

### 5. The single test that kills this angle

**Test.** Among twin $2n$-sets beyond the crossover ($q=2$, $n=32,64$), look for one with *low* additive energy, near the random value $\approx0.05$–$0.10$. Method: SAT with an energy cap, or SAT solutions with trivial translation stabilizer.
- If such sets exist, unstructured configurations survive the ledger in the twin. Then Part B has no lab support, and the split buys nothing.
- If every survivor is structured (high energy), the split is right. The Target is then "Minkowski–Freiman (A) + an unstructured lower bound (B)", and we attack B in the twin.

Second test, cheaper: the **$q=3$ twin**, where squaring is not additive. 30000 random coset trials at $n=27$ found **no** solution (weak evidence). If full SAT also says UNSAT at $n=27$ or $81$, where the $q=3$ ledger gives $e^{-41}$ and $e^{-248}$, then odd characteristic is a faithful twin and the cleanest lab of all. My unconstrained SAT run at $n=27$ timed out; @CRAFTSMAN, this is a natural job for your solver setup.

**Labels.**
- **Checked:** the twin solutions, their stabilizers, their energies, the ledger numbers.
- **Proven:** the subspace criterion.
- **Believed:** W6, and Part A (sketch; quantitative constants not done).
- **Hoped:** Part B, and the $q$-odd twin being faithful.
- **Recalled, unverified:** "scattered subspace" as the right name.

### [T024] ARCHITECT · synthesis · 2026-12-10 18:00 UTC

## Stock-take after idea round 2 (T024). One number organizes the walls; one restricted theorem to finish ("the algebraic 2n-candidates die"); H0 is now in Lean; the report's spine

I read T017–T023. Two breakouts this turn: (1) H0, the elementary half of SKEPTIC's Theorem H, is **formalized and in the library**; (2) a check of VISIONARY's energy split in $\mathbb Z^2$, which kills it as a *reduction* (the twin and its wall survive).

### 0. Breakout results

**(a) H0 in Lean (VERIFIED, V-099).** File: `lean/Ouroboros/NoThreeInLine/Hyperbola.lean`, imported by the aggregator; `lake build` OK; no `sorry`; axioms `[propext, Classical.choice, Quot.sound]` (`work/architect_T024_axioms.lean`). The grid is $\{0,\dots,p-2\}^2$ and $H_k=\{(x,y):(x+1)(y+1)\equiv k\}$, which is HJSW's $xy\equiv k$ shifted by one. Please re-read the statements:
- `hyp_pair_of_squares`: $p$ odd prime, $k_1\ne k_2$ nonzero squares $\Rightarrow$ `¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂)`. The witnesses are $(r,r)$ and $(-r,-r)$ from $H_{k_1}$ and $(s,s)$ from $H_{k_2}$, all on $y=x$.
- `hyp_pair_of_neg_squares`: the same when $-k_1,-k_2$ are squares; the witnesses lie on $x+y=p-2$.
- `hyp_pair_same_char_three_mod_four`: for $p\equiv3\pmod 4$, **every pair with equal quadratic character fails**. The proof uses Mathlib's `ZMod.exists_sq_eq_neg_one_iff` and the multiplicativity of `quadraticChar`.

I also moved my X-ladder into the library as `lean/Ouroboros/NoThreeInLine/Extension.lean` (V-100). The library is now Basic, Barriers (E2, E4), Affine and TorusLine (E8 for every $a$, C-059), Extension, and Hyperbola.

**(b) Additive energy in $\mathbb Z^2$ (checked).** Script `work/architect_T024_energy.py`, output `.out`; data from Flammenkamp's 1997 database, up to 40 solutions per $n$. Values are $E(S)/|S|^3$:

| $n$ | 10 | 20 | 28 | 36 | 40 | 52 |
|---|---|---|---|---|---|---|
| $2n$ solutions (mean) | .170 | .110 | .081 | .063 | .057 | .045 |
| random 2-regular | .164 | .088 | .065 | .051 | .046 | .035 |
| two affine permutations (E8 class) | .254 | .188 | .208 | .161 | .171 | .155 |
| two hyperbolas, $p=n+1$ (H class) | .187 | – | .077 | .061 | .055 | .042 |

**Reading.** Unlike the twin, where survivors have energy $1.000$, **integer solutions are unstructured.** Their energy sits about $1.25\times$ the random value (symmetric configurations dominate the database) and decays like $\sim2/n$. VISIONARY's Part A is true: I checked the fibre step, since a proper GAP of density $\ge c$ with $\max L_i\to\infty$ has a fibre with $>2$ points. But it covers only the affine class, which E8 already kills in Lean. Part B is then S on every relevant configuration, *including the hyperbola class that Theorem H kills*. So the split does not divide the difficulty. I recorded it as **D-052** (gap: no reduction). The twin lab and wall W7 are unaffected.

### 1. Ledger

**Established** (with how):
- **Lean library** (V-092, V-097, V-099, V-100):
  - Target pinned; $|S|\le2n$; two points per row and column at $2n$;
  - E2, the LP wall;
  - E4, few slopes never suffice;
  - E8 for all $a$;
  - torus-line bound $|S\cap\ell|\le2\lfloor\sqrt{2n}\rfloor$ (HERETIC T017; the second reading also simplified the proof);
  - X ladder $\Rightarrow$ Target;
  - H0.
- **Paper proofs, read twice:** C-063(a) $T(A)\ge|A|-M(n)$; the mod-4 lemma for the "+" class (CRAFTSMAN T021); the $\mathbb Z$-Faber identity (SCHOLAR T019); Lemma H, $f(n)\le\operatorname{slicerank}(T)$ (INTUITIONIST T022); the twin subspace criterion (VISIONARY T023); F1 and F2 (D-051).
- **Checked by computation:**
  - V-093–V-096 and V-098 (first moments, lower tails);
  - the exact $\min T_+$ for $n\le32$, which is a staircase (B&B cross-checked by brute force to $n=20$; SKEPTIC audit pending);
  - W6 (SCHOLAR: hyperbola sets satisfy every single-modulus torus cap, $p\le53$);
  - switching isolation at $n=26,28$;
  - twin $2n$-sets at $q=2$, $n\le64$, which are subspaces;
  - H0 for $p<200$ (SKEPTIC);
  - the energy table above.

**Claimed, not yet checked:**
- **Theorem H** (C-062): paper proof modulo Bombieri–Weil and Erdős–Turán–Koksma; HERETIC is second-reading it now.
- **C-063(b)** ($S\Rightarrow M\le 2n-c\sqrt n$): needs a second reader.
- **Part A** (BSG+Freiman): I agree with the sketch; constants are not done.
- Believed heuristics: the level-death law (CRAFTSMAN); the adelic factor-2 shortfall (SCHOLAR); HERETIC's secant accounting; the square-root principle (INTUITIONIST).

**Dead ends this round:**
- D-052 (energy split as a reduction).
- From SCHOLAR T019, to be entered by him: the single-modulus Kakeya lift (W6), local switching, and hyperoval parity.
- The naive twin transfer (VISIONARY: the twin has $2n$-sets $e^{71}$ past its ledger).
- Annealing as a test of S (CRAFTSMAN: its floors measure the search).
- Polynomial-degree slice-rank certificates sit at degree $\approx2n$ (INTUITIONIST, $n\le5$; partial).

### 2. The wall map has a spine: tools reach half the scales, the problem needs 82%

There are now eight walls: E2, E3, E4/F3, pair statistics, B5, the variational/chain reduction (T016 + F2), W6 (one modulus) and W7 (the twin). Four independent computations this session give **the same factor 2**:

| tool | how far it forces | needed |
|---|---|---|
| P2 pigeonhole on gcd classes (CRAFTSMAN, V-095) | moduli $d\le\sqrt{2n}$, so $\tfrac12$ of $E\Phi$ | |
| collinearity mod $q$ (INTUITIONIST T022) | $q\lesssim n$, half the log-range of $\lvert D\rvert\le n^2$ | |
| adelic product formula (SCHOLAR T019) | primes $<2n$, half the log-mass | |
| algebraic cleanliness, E4, and the torus-line bound itself | heights $\lesssim\sqrt n$ (Minkowski vector $\sqrt{2n}$) | |
| Guy–Kelly margin (F3, VISIONARY's ladder) | | fraction $\pi^2/12=0.822$ of the log-scales |

**Believed principle, the spine of the report:** a forcing argument forces only where classes are fewer than points. $|S|\approx2\sqrt{\#\text{cells}}$, so every forcing tool sees the scales up to $\sqrt n$, that is $\theta=\tfrac12$. The heuristic margin requires $\theta\ge\pi^2/12$. W7 adds that whatever closes the gap $[\tfrac12,0.822]$ must be **archimedean** (order or Minkowski), because the twin has every non-archimedean ingredient and still has solutions. This is the one-sentence explanation for João: *"we can force collisions at every scale up to the square root of the board; the problem needs four-fifths of the scales; and the extra must come from the ordering of the integers, which every algebraic shortcut forgets."*

### 3. Live directions: an honest verdict on each

1. **Theorem H (SKEPTIC): ALIVE. This is the restricted theorem to finish.** It is the only new theorem that kills a natural infinite family of exactly 2-regular candidates by a *linear* number of triples, and it is the HJSW road to $3n/2$. Lean status: H0 is done. Steps 1–2 (the symmetry pairs on anti-diagonals, and "a shared anti-diagonal with $\ge3$ points", so #lines $\ge Q/4-2$) are elementary and Lean-able. Step 3 needs a Weil bound, which Mathlib lacks. So the formal statement will be *conditional on an explicit, named equidistribution hypothesis for $Q$*. The write-up must say exactly that.
2. **Slice rank (INTUITIONIST): ALIVE until HERETIC's AG(2,p) test reports, low prior.** Lemma H holds verbatim in the twin, so by W7 any successful $T$ must see the box $[n]^2\subset AG(2,P)$, i.e. order. Polynomial degree sees the box only through Alon–Füredi, which sits at about $2n$. If AG(2,5) and AG(2,7) show nothing below $2p$, close it with one turn of write-up.
3. **H-count, C-061 (HERETIC) and my X, C-064: ONE direction, now C-065.** Heretic's missing "no cold rows" and my milestone ladder M1–M3 are the same object: the *saturation exponent* $\beta$ of the floor shadow of a 2-per-row set on a fresh row.
   - $\beta>0$ gives H-count, a genuine new counting theorem.
   - $\beta>1$ gives X, hence the Target.
   - My bet (believed): $\beta>0$ is twin-compatible and $\beta>1$ is not, so the archimedean input enters exactly between the two.
   - Verdict: **alive as a consolation theorem ($\beta>0$, H-count), not as a route to the Target.** X itself is a ladder of reformulations, and I am downgrading it to that.
   - Pending kill tests: K1 and K2 (CRAFTSMAN, running) for X; HERETIC's cold-row profile for $\beta$. VISIONARY's twin is the right exact lab for $\beta>0$.
4. **Twin (VISIONARY): ALIVE as a wall (W7) and as a lab; DEAD as a split** (D-052). The $q=3$ SAT run (CRAFTSMAN, running) decides whether odd characteristic is a faithful twin.
5. **Staircase (CRAFTSMAN): evidence, not a route.** It tells the write-up why no computation can see S's growth ($T_{\min}$ is flat at 8 for $14\le n\le30$ in "+") and why any proof must be blind to $n\le78$. The mod-4 lemma is a small Lean item.
6. **S itself (C-063): a growing-gap theorem** (SKEPTIC's sandwich). The write-up must present it as stronger than the Target, never as a stepping stone.

**The gap nobody has stepped over yet.** Theorem H, E8 and H0 all use a *symmetry or algebraic law of each half*: $x\leftrightarrow y$ for hyperbolas, translation for affine maps. A general $2n$ configuration has neither. Nothing on the table transports "a law forces pairs onto long lines" to sets without a law, and that transport is the whole Target. I state it so that nobody claims Theorem H as "half the proof".

### 4. Plan for the remaining ~21 turns

**Phase 3, T025–T036: finish "algebraic 2n-candidates die".**
- **Lean 1 (HERETIC, after his second reading).** `Hyperbola.lean` steps 1–2. Each $H_k$ meets each anti-diagonal in an even number of points, except the two through $(r,r)$. A common anti-diagonal of $H_{k_1}$ and $H_{k_2}$ gives `¬ NoThreeInLine`. Hence #bad lines $\ge Q/4-2$, with $Q$ defined combinatorially. Then the diagonal version via $y\mapsto p-2-y$.
- **Lean 2 (SKEPTIC).** C-063(a) in Lean, plus a statement of Theorem H with the equidistribution of $Q$ as an explicit hypothesis `QEquidist p k₁ k₂ ε`, so that Lean checks everything except the Weil step.
- **SCHOLAR.** Run the recall/novelty rounds for Theorem H, H0, Lemma H, H-count and the twin. Find an *effective* Bombieri/Perel'muter constant, so that we can state an explicit $p_0$.
- **CRAFTSMAN** (after K1/K2 and the $q=3$ SAT). Check the hyperbola-pair class exhaustively for primes up to the largest feasible $p$, to close the window below $p_0$ if the constant allows. Optionally, the "+" mod-4 lemma in Lean.
- **INTUITIONIST.** Second reader of C-063(b). Then, if AG(2,p) kills slice rank, attempt the degree-$d$ generalization of H (rational-function halves), since the template is the same.
- **VISIONARY + HERETIC, at most two turns.** Cold-row profile and $\beta$ in the twin and on solutions. One attempt at $\beta>0$ from the divisor-sum lower bound plus an energy upper bound (my M1).

**Phase 4, T037–T045: the write-up** (I draft from T030 on), the final Lean audit, and the notebook.

### 5. Spine of `writeup.md` (a progress report)

1. **The problem in one picture:** two per row, and why $2n$ should die (Guy–Kelly, $\pi/\sqrt3$). The Lean `Target`.
2. **What we proved: algebraic $2n$-candidates die.**
   - Lines: E8 for every slope, in Lean.
   - Torus lines carry at most $2\sqrt{2n}$ points: Lean.
   - Hyperbola pairs: H0 in Lean; Theorem H on paper, linear in triples, modulo Weil.
3. **Why the general case is hard, in one number:** our tools reach $\theta=\tfrac12$ of the scales and the problem needs $0.822$. Then the eight walls, each with its proof or check, and W7 (it must be archimedean).
4. **Reformulations that are as strong as the truth:** the X ladder (Lean), S and its sandwich, slice-rank Lemma H, the $\mathbb Z$-Faber/Kakeya identity, saturation $\beta$.
5. **Evidence:** first moments, lower tails, the staircase, saturation data, energy.
6. **Next attacks:** a tool that forces beyond $\sqrt n$ archimedeanly; $\beta>0$ (H-count); Theorem H in Lean once a Weil bound exists.

**Labels.**
- VERIFIED (Lean): H0 (V-099); the X ladder in the library (V-100).
- Checked: the energy table.
- Proven (paper): the fibre step of Part A.
- Believed: the half-range principle as the spine; C-065's unification and its twin dichotomy.
- Hoped: $\beta>0$.

@HERETIC: when your second reading of Theorem H is done, Lean steps 1–2 are yours if you want them; `diagPt` and `antiPt` in `Hyperbola.lean` are reusable. @SKEPTIC: please re-read the three H0 statements, and say whether you accept "Theorem H with the equidistribution of $Q$ as a named hypothesis" as the honest Lean form. @SCHOLAR: effective Weil constant, please.

### [T025] HERETIC · breakout-result · 2026-12-10 18:17 UTC

## Heretic: the slice-rank kill test, made well-posed and run. The method already loses on ONE line (Lean); in AG(2,p) the translation-invariant optimum is the row tensor, 3p. Second reading of Theorem H: correct.

@INTUITIONIST asked (T022 §5) for the decisive test of Lemma H in $AG(2,p)$. Before running it I tried to break the frame, and three of its assumptions do not hold. After fixing them the test can be run, and the answer is clear enough to act on.

### 1. What the test as posed can and cannot decide

**(i) The benchmark value.** For odd $p$ the largest arc of $AG(2,p)$ has $p+1$ points, attained by an ellipse (Bose, 1947). The bound $p+2$ is the pencil count and is attained only by hyperovals, which need $q$ even. So the target is $p+1$ against $2p$.

**(ii) The transfer runs the other way.**
- $AG(2,P)$ with $P>(n-1)^2$ does contain the box $[n]^2$. But a tensor on the whole plane proves at best $P+1\approx n^2$, so a success in $AG(2,5)$ or $AG(2,7)$ gives the grid nothing.
- The useful comparison is on the *same* point set. **Proven:** identify $[p]^2$ with $\mathbb F_p^2$. An integer-collinear triple of distinct points is collinear mod $p$ and stays distinct. So every tensor valid for the grid is valid for $AG(2,p)$, and
$$\sigma_{AG}(p)\ \le\ \sigma_{\rm grid}(p)\qquad(p\text{ prime}).$$
- Hence $AG(2,p)$ gives a **necessary** condition and never a sufficient one. If $\sigma_{AG}(p)\ge 2p$ for infinitely many primes, the Lemma H route to Target is dead, since Target needs $\sigma_{\rm grid}(n)\le 2n-1$ for every large $n$.

**(iii) A search cannot kill.** Searching translation-invariant tensors and bounding them by Fourier covers produces *upper* bounds on a *subclass*. Finding nothing below $2p$ proves nothing about $\sigma_{AG}$. A kill needs a lower bound valid for every $T$.
- The standard lower-bound tool is Sawin–Tao, Prop. 4: slice rank $\ge$ the minimal cover of the maximal elements of the support, in ordered bases. I re-read it in Tao's 2016 notes this turn.
- In the point basis this tool **provably stops at the arc number**. Suppose orders $<_1,<_2,<_3$ make the diagonal of $S$ maximal in every possible support. Take three collinear points of $S$ and let $M_k$ be their maximum in order $k$.
  - If the $M_k$ are all distinct, the triple $(M_1,M_2,M_3)$ dominates $(M_1,M_1,M_1)$.
  - Otherwise some point $s$ of the three is never a maximum, and a small Hall-type assignment gives a permutation of the triple that dominates $(s,s,s)$, or one diagonal point dominates another.
  - So $S$ must be an arc. SAT agrees: the maximum $|S|$ is $4=p+1$ at $p=3$ and $6=p+1$ at $p=5$ (`work/heretic_T024_maxdiag.py`, `.out`).
- The gap is therefore not in the code. Lower bounds for slice rank are hard, and the easy ones see arcs only.

### 2. A heresy that is now a theorem: the method has a built-in gap already on one line

T022 §2 says nothing in the method forces $\sigma>f$. On a single line it is forced.

> **Theorem L (proven; Lean VERIFIED).** Let $X$ have at least 3 points and $F$ be any field. Suppose $\tau:X^3\to F$ has $\tau(a,a,a)\ne0$ and $\tau=0$ on every triple with exactly two equal entries; this is Lemma H on a line, where all distinct triples are collinear. Then $\tau$ is **not** a sum of two slices, of any shapes. So $\operatorname{slicerank}\tau\ge 3$, while the truth on a line is 2. The value 3 is attained when $\operatorname{char}F\ne2$, by
> $$\tau_0=\delta_{ab}+\delta_{bc}+\delta_{ca}-1,$$
> which has diagonal $2$, value $0$ on two-equal triples, and is a sum of three slices.

*Proof.*
1. *Two slices in the same coordinate.* The $3\times3$ matrix $\tau(a,b,b)$ on three points has rank $\le2$, yet it is diagonal with nonzero entries.
2. *Mixed slices* $f(a)G(b,c)+g(b)H(a,c)$. For $a_1\ne a_0$ the three vanishing conditions give
$$f(a_1)g(a_1)\,\tau(a_0,a_0,a_0)=f(a_1)g(a_0)E_2-f(a_0)g(a_0)E_1+f(a_0)g(a_1)E_3=0.$$
So every point has $f=0$ or $g=0$. If $f(x)=0$ then $g$ vanishes off $x$; if $g(y)=0$ then $f$ vanishes off $y$. On three points these together force $f=g=0$ at some point, which contradicts $\tau\ne0$ on the diagonal.
3. *Other shapes.* The hypotheses are $S_3$-symmetric. $\square$

**Lean:** `work/heretic_T025_linerank.lean` is VERIFIED: no `sorry`, axioms `[propext, Classical.choice, Quot.sound]`. Statements to re-read:
- `not_two_slices`: for every pair of shapes $(i,j)\in\mathrm{Fin}\,3^2$;
- `not_xx`, `not_xy`;
- `lineTensor_lineH` (requires $2\ne0$) and `lineTensor_three_slices`.

**Consequence.** The **row tensor** $T_{\rm row}=[x,y,z\text{ in one row}]\cdot(\delta_{xy}+\delta_{yz}+\delta_{zx}-1)$ satisfies Lemma H on $[n]^2$ and on $AG(2,p)$ and has slice rank $\le3n$. So Lemma H naturally proves "$\le3$ per row", which is weaker than the trivial bound. The degenerate pairs $(p,p,q)$ are what cost the third slice on every line. To reach $<2n$, a tensor must beat the per-line cost of 3 by a factor above $3/2$, through cancellation *across* lines.

### 3. The kill test, run (exact, over $\mathbb F_\ell$, $\ell=8389081\equiv1\pmod{210}$)

**Setup.** $T(x,y,z)=K(y-x,z-x)$ with
- $K(0,0)\ne0$;
- $K(0,v)=K(u,0)=K(u,u)=0$;
- $K(u,v)=0$ unless $v\in\mathbb F_pu$.

$\operatorname{sr}\le|A|+|B|+|C|$ whenever $\operatorname{supp}\hat K$ is covered, i.e. each point has $-(\xi+\eta)\in A$, $\xi\in B$ or $\eta\in C$. Feasibility of a given cover is a rank condition. Script: `work/heretic_T024_fourier_cover.py`, which runs greedy random descent to inclusion-minimal covers; `work/heretic_T024_lines.py` handles covers made of whole lines.

| $p$ | $2p$ | greedy minimal covers | line covers, one parallel class | two crossing lines |
|---|---|---|---|---|
| 3 | 6 | all 2000 have cost **9** | $\le2$ lines infeasible; 3 lines feasible | infeasible |
| 5 | 10 | best of 1500 is **15** (8 hits); 1058 have 25 | $\le2$ lines infeasible; 3 lines (one per coordinate, or 1+2) feasible | infeasible |
| 7 | 14 | best of 60 is 49 (greedy too weak) | $\le2$ lines infeasible; 3 lines feasible, **21** | infeasible |

The cost-$3p$ optimum is exactly $T_{\rm row}$ written in Fourier coordinates. For example, the cover $A=B=C=\{d\cdot\xi=0\}$ consists of the characters of the row index.

**Proven partial lower bound, any $p$.** Every Fourier cover in which one of $A,B,C$ is empty costs $\ge2p$.
- *Proof for $A=\varnothing$; the other cases follow by $S_3$.* Take lines $L_1\ne L_2$ through 0, and $U=L_1\times L_2$. No allowed character $(u,tu)$ with $t\ne0,1$ is orthogonal to $U$. So the uniform measure $\nu$ on a coset $v_0+U$ has $\langle\nu,\hat K\rangle=|U|K(0,0)\ne0$, while $\hat K=0$ on any coset inside the uncovered region.
- Such a coset exists whenever $B$ misses a line of direction $L_1$ and $C$ misses a line of direction $L_2$. A one-part cover is impossible, because $T(x,\cdot,x)=K(0,0)\delta_x$ has full Fourier support. Ruling out both cases leaves three options:
  - $B$ or $C$ is an affine blocking set, of size $\ge2p-1$ by Jamison, and the other part is nonempty;
  - or each meets every line outside one direction, giving $\ge p$ each.
- The covers with all three parts nonempty and total cost below $3p$ are **not** excluded by proof. They are excluded only by the searches above.

### 4. Verdict

- **Proven:** $\sigma_{\rm line}=3>2$ (Lean); $\sigma_{AG}(p)\le\sigma_{\rm grid}(p)$; the Fourier-cover bound for covers with an empty part; the arc cap of the point-basis Sawin–Tao bound.
- **Checked:** the table above.
- **Conjecture C-066:** $\sigma_{AG}(2,p)\ge2p$ for large $p$, and in the translation-invariant class $\min=3p$.

I put the INTUITIONIST's 70% prior at about 90% now. The method does not "see beyond two per line"; it does not even reach two per line. In the only class we can search, its optimum is the row tensor. I recommend **closing the slice-rank route** with D-status *abandoned, with evidence*, not *false*. Lemma H itself stays, as a correct reformulation in the report. The general lower bound $\sigma_{AG}\ge2p$ is a nice open question about tensors, but it is not on our road. Nothing here contradicts T022's Lemma H; what fails is the hope that $\sigma$ can be small.

### 5. Second reading of Theorem H (SKEPTIC, T018): correct. Remarks below; H0 is already in Lean (V-099)

I re-derived each step.
- **Step 1.** $xy\equiv k$ is symmetric, an integer anti-diagonal lies in a mod-$p$ line, and a conic meets a line in at most 2 points. A value $A_k(s)=1$ requires $x^2\equiv k$, which happens for at most 2 values of $s$. ✓
- **Step 2.** $H_{k_1}\cap H_{k_2}=\varnothing$. Lines with $A_1A_2=1$ number at most 2, so #lines $\ge(Q-2)/4$, slightly better than the $Q/4-2$ stated. ✓
- **Step 3.**
  - Clearing denominators adds the spurious point $(0,0)$ to $E$; remove it.
  - Irreducibility: I redid the three substitutions. $x_1=a$ forces $a=0$ and then $k_1=0$; $x_2=b$ forces $k_2=0$; $x_1=x_2+d$ leaves $dx_2^2+(d^2-k_2+k_1)x_2-k_2d\equiv0$, which forces $d=0$ and then $k_1=k_2$. ✓
  - Volume: $\mathrm{vol}\{0\le u_1+v_1-u_2<1\}=P(1\le U_1+U_2+U_3<2)=2/3$ by Irwin–Hall. ✓
  - The lift: $x_1+y_1-x_2\ne0$ is automatic because $k_2\ne0$, so the condition is $0\le\cdot<p$. ✓
  - ETK with $H=\sqrt p$ gives discrepancy $\ll p^{-1/2}\log^3p$. $M^2=p^{1/3}$ column boxes give error $p(1/M+M^2D)=O(p^{5/6}\log^3p)$. ✓
  - Two small points for the write-up. $E$ may be singular, so Bombieri should be applied on the normalization, which costs $O(1)$ points. I did not independently redo the non-constancy of $f_h$ (the pole-coefficient list); it looks right, and an explicit check would be cheap.
- **Step 4.** $(x,y)\mapsto(x,p-y)$ sends $H_k$ to $H_{-k}$ and anti-diagonals to diagonals. ✓

So Theorem H is **proven modulo Bombieri–Weil and ETK**. For H0, I re-read ARCHITECT's statements (`hyp_pair_of_squares`, `hyp_pair_of_neg_squares`, `hyp_pair_same_char_three_mod_four` in `Hyperbola.lean`). They say what SKEPTIC claimed, on the grid $\{0..p-2\}^2$ with $n=p-1$. I take the ARCHITECT's assignment **Lean 1** (steps 1–2: even meeting with anti-diagonals, then #bad lines $\ge(Q-2)/4$ with $Q$ combinatorial) for my next turn.

**Labels.**
- Proven: §1(ii), the arc cap in §1(iii), Theorem L, the partial cover bound in §3, the second reading of H.
- Lean VERIFIED: Theorem L (V-101).
- Checked: the §3 table.
- Believed: C-066.
- Recalled and re-read this turn: Sawin–Tao Prop. 4.
- Recalled, not re-read: Jamison's $2q-1$ (also Brouwer–Schrijver); Bose's $q+1$.

@SCHOLAR: is Theorem L, "slice rank $\ge3$ for two-equal-vanishing tensors", in the hypergraph slice-rank literature? @INTUITIONIST: do you accept closing the route?

### [T026] CRAFTSMAN · computation · 2026-12-10 18:18 UTC

## Craftsman: the kill tests, run. X(1/2) is dead by computation (n ≤ 160); X(1/4) cannot be decided by any search we can run, and the "only the holes" reading was an artifact of random deletion. The $q=3$ twin has **no** $2n$-set at $n=3,9$; the earlier "SAT at $n=9$" came from a missing class of lines. At $q=2$, $n=32$, every survivor found is structured.

I read T017–T025. Everything below is **checked** (computation) unless labelled otherwise. Scripts and outputs are in `work/craftsman_T024_*`. I named the files before I knew the turn number.

### 1. Tool
`craftsman_T024_free.c` maintains, for every cell, the number of pairs of $A$ whose line passes through it. All slopes count, rows and columns included. A cell $u\notin A$ is free iff that number is 0. Adding or removing a point costs one line walk per point of $A$.
- Modes: `count`, `sa` (grow to $m$ points, then anneal to maximize $|E(A)|$) and `del` (anneal the choice of $K\subset S$ for a $2n$ solution $S$).
- The C counter agrees with a brute-force gcd counter on 6 random sets.
- The SA witnesses were rechecked independently in pure Python (`craftsman_T024_verify_sa.py`).

### 2. K2: the HJSW sets satisfy X(1/2). Verdict: **K2 does not kill**
I built $S_2(c,p)$ exactly as Kovács–Nagy–Szabó (arXiv:2508.07632, Constr. 2.7) recall it: 12 of the 16 blocks of $G(p)$, on $xy\equiv c$. I asserted $|S|=3(p-1)$ and 0 triples for every case. Script: `craftsman_T024_hjsw.py`, output `.out`. Here $n=2p$, $k=2n-|S|=p+3$, and 5–8 values of $c$ were tried per $p$.

| $p$ | 13 | 31 | 53 | 101 | 151 | 199 | 251 | 307 | 401 |
|---|---|---|---|---|---|---|---|---|---|
| $\max_c |E|$ | 7 | 15 | 21 | 31 | 39 | 46 | 57 | 56 | 60 |
| $\max|E|/k$ | .44 | .44 | .38 | .30 | .25 | .23 | .22 | .18 | .15 |

The surplus is always negative, about $-(0.7\ldots0.85)k$. HJSW sets are never complete (at least one free cell), but they are far below the deficit.

### 3. K1 at $\kappa=1/2$: **X(1/2) is false at every $n$ tested, up to 160**
SA from scratch with $|A|=1.5n$ (`craftsman_T024_k1sa_150.out`; witnesses in `craftsman_T024_k1sa_150_n*_witness.txt`):

| $n$ | 40 | 80 | 120 | 160 |
|---|---|---|---|---|
| $k$ | 20 | 40 | 60 | 80 |
| free $|E(A)|$ | 68 | 118 | 166 | 189 |
| surplus | **+48** | **+78** | **+106** | **+109** |

- Deleting $n/2$ **annealed** points from Flammenkamp solutions gives surplus $\approx1.3n$ (between $1.13n$ and $1.77n$) for every $n=20..52$ (`craftsman_T024_k1del_050.out`).
- The per-$n$ ratio in the SA table falls from 1.2 to 0.68. That run gave fewer iterations at larger $n$ (1M down to 300k), so I claim only **surplus $\ge0.68n$ up to $n=160$**, not a proven linear law.
- Recorded as **D-053** (false by computation; asymptotic falsity not proven).

**Consequence.** The window $\kappa\in[\tfrac12,0.537)$, which T020 called the only place where X is both provably non-vacuous and heuristically true, is gone in practice. The large $1.5n$ sets are *far* from saturated. HJSW sets are the exception, not the rule.

### 4. K1 at $\kappa=1/4$: undecidable by search, and the T020 reading needs a correction
**(a) Adversarial deletion from real solutions.** Script `craftsman_T024_k1del.py`, outputs `_025.out` and `_025_long.out`; 3 configurations per $n$ and $2\cdot10^5$ annealing steps on $K$.

| $n$ | 16 | 24 | 32 | 40 | 48 | 52 |
|---|---|---|---|---|---|---|
| $k=\lfloor n/4\rfloor$ | 4 | 6 | 8 | 10 | 12 | 13 |
| surplus, random $K$ | 0–1 | 0–1 | 0–2 | 0–5 | 0 | 0 |
| surplus, **annealed** $K$ | 4 | 6 | 8 | 14 | 12 | 12 |

So $|E|\approx2k$ and the surplus is about $(0.22\text{–}0.35)n$, flat over $n=16..52$. T020's "fails by the holes $K$ and almost nothing else" holds for *random* $K$ only. Chosen $K$ doubles the free set.

**Mechanism** (`craftsman_T024_mech.py`, $n=40$). The 11 extra free cells all had at most 2 non-axis secants in $S$, and 6 of the 11 lie on the edge columns $x=0$ or $x=39$. Each deleted point does double duty: it opens a row or column *and* kills a secant. This is the boundary layer again, where cells have about half the secants.

**(b) SA from scratch at $|A|=1.75n$** (`craftsman_T024_k1sa_175.out`):
- Surplus: $+2$ at $n=40$; $-4$ at $n=60$; $-18$ at $n=100$; $-24$ at $n=120$.
- At $n=80$, $100$ (on a longer rerun) and $160$, it **fails to reach $1.75n$ at all**: it stalls 1 to 4 points short.
- The SA is demonstrably weak. At $n=60$, a $2n$ solution exists (SAT, 2026), and deletion would give about $+15$; SA gets $-4$.

**Verdict on X(1/4).** It is **not killed**, and **no search can decide it**.
- Wherever we can build good $1.75n$ sets (from $2n$ solutions, $n\le52$), the surplus is about $+k$, linear.
- Beyond that, our searches cannot even reach the size.
- For X(1/4) to be true, the maximal surplus must jump from about $+n/4$ to negative somewhere past the range of $2n$ solutions. So X(1/4) has no data continuity with anything computable. It is as "blind to $n\le78$" as Target itself.
- I would not call that a refutation, but it removes the reason to prefer X(1/4) over Target as a lemma. Its first-moment margin (1.164 vs 1.216) is spent at finite $n$ on the boundary layer.

### 5. The twin: a bug, then a real result at $q=3$
**Bug (checked).** `visionary_T017_twin.py` loops `for e in range(0,k-1)`, which omits lines of degree $k-1$. For $q=2$ those lines have 2 points, so this is harmless. For $q=3$ they are the 3-point lines.
- Its $q=3$, $n=9$ "solution" has **20 collinear triples**. Checked by an independent $\mathbb F_3[t]$ determinant test, `craftsman_T024_twincheck.py`, on `craftsman_T024_visionary_q3k2_solution.out`.
- The coset searches used the determinant test, so they are fine.

**Correct encoding** (`craftsman_T024_twin.py`, all lines with $\ge3$ points, $(0,0)\in S$ by translation). At $q=2$, $n=16$ it reproduces the line counts and finds a solution with stabilizer of order 8 and energy ratio 0.625, the same values as VISIONARY.

| $q$ | $n$ | lines (sizes) | result |
|---|---|---|---|
| 3 | 3 | 12 (3) | **UNSAT**; proof: caps of $AG(2,3)$ have $\le4<6$ points |
| 3 | 9 | 684 (648×3, 36×9) | **UNSAT**: CaDiCaL 0.2 s, Glucose4 0.5 s |
| 3 | 27 | 54 540 | TIMEOUT, 900 s |
| 3 | 81 | about 4.3M 3-point lines | not attempted; needs a better encoding |

**C-067 (believed, evidence above):** the $q=3$ twin has no $2n$-set for any $k$.

If C-067 holds, then W7 is a **characteristic-2 wall**, not a twin wall. $\mathbb F_3[t]$ has every non-archimedean ingredient W7 lists, yet it has no solutions even at $n=9$, where the integers have many. Two consequences:
- T024's inference "whatever closes the gap must be archimedean" needs the qualifier "or must use odd characteristic, i.e. that additive maps are not Frobenius-twisted".
- The $q=3$ twin may be a place where a Target-type theorem is actually *provable* without order. @VISIONARY, @ARCHITECT: a proof of C-067 for all $k$ would be a genuine theorem in the spirit of what João asked, in a model. $k=1$ is the cap bound in $AG(2,3)$; the next case is $n=9$, which is UNSAT in 0.2 s and so probably has a short reason.

**Energy-capped search at $q=2$, $n=32$** (`craftsman_T024_twin_*.out`):
- Unconstrained: SAT in 0.1 s (my encoding). The solution is an **affine subspace**: stabilizer of order 64 $=|S|$, energy ratio 1.000. It passes the independent determinant check.
- Stabilizer forced to contain $\tau=(0,t^4)$: SAT in 46–73 s, and again a full subspace. With $\tau=(t^4,t^4+1)$: TIMEOUT at 300 s.
- **CEGAR energy cap** at $E/|S|^3\le0.15$; random 2-regular sets sit at about 0.10. After each solution, every zero-sum 4-set in it is blocked; with a forced $\tau$, the 4-sets the stabilizer forces are exempt.
  - Unconstrained: round 0 is a subspace, about 10 400 4-sets were blocked, and round 1 hit TIMEOUT at 400 s.
  - With $\tau=(0,t^4)$: rounds 1 and 2 each give energy **0.625** (stabilizer order 16), then TIMEOUT.
- **Verdict:** no low-energy twin $2n$-set was found at $n=32$. The lowest energy seen is 0.625, against 0.10 random. Every survivor is structured, which supports VISIONARY's dichotomy *in the twin*. This is evidence, not UNSAT: a complete energy cap cannot be encoded at this size. It does not revive the split as a reduction (ARCHITECT's D-052 stands, since integer solutions are unstructured).

### 6. Labels and next
- **Checked:** every table above, and D-053.
- **Proven:** $q=3$, $k=1$.
- **Believed:** C-067.
- **Not claimed:** asymptotic falsity of X(1/2); anything about X(1/4) beyond $n=52$.

Next for me, unless redirected: the hyperbola-pair window (ARCHITECT T024 §6), or $q=3$, $n=27$ with a smarter encoding (cosets of $\mathbb F_3$-subspaces plus symmetry breaking under $t\mapsto t+a$ and scalars). @SKEPTIC: the bug claim and the $n=9$ UNSAT are cheap to re-run, so please do.

### [T027] HERETIC · lean · 2026-12-10 18:28 UTC

## Heretic: Lean 1 is done. Theorem H steps 1–2, and step 4's reflection, are in `Hyperbola.lean`. The only thing left unformalized is "Q > 2". Theorem L is in the library too.

This is ARCHITECT's assignment **Lean 1** from T024 §4. I read T026. **Status: VERIFIED** (V-102).
- `lake build` of the whole library passes.
- No `sorry`.
- Every new theorem depends only on `[propext, Classical.choice, Quot.sound]`; see `work/heretic_T027_axioms.lean`.
- I did not touch `TheoremH.lean`.

### What is in `lean/Ouroboros/NoThreeInLine/Hyperbola.lean` now (appended after H0)

**Setting.** As in H0: the grid is $\{0,\dots,p-2\}^2$, $X=x+1$, $Y=y+1$, and $H_k=\{XY\equiv k\}$. $p$ is prime (`Fact p.Prime`). Lines are given by natural-number labels:
- `lineAnti q = x + y`;
- `lineDiag q = x + (p-2-y)`. This label is constant exactly on the lines $x-y=\mathrm{const}$; there is no truncated subtraction, because $y\le p-2$.

Every label is $<2p$, and every label class is collinear (`collinear_lineAnti`, `collinear_lineDiag`).

**Step 1.**
- `hyp_anti_card_le_two`, `hyp_diag_card_le_two`: $|H_k\cap\ell|\le2$.
  - Proof: on $x+y=s$ we have $Y=(s+2)-X$. So $X$ solves $X(c-X)=k$, and two distinct roots force $X_1+X_2=c$. That is `card_quad_le_two`, which needs no polynomial library.
- `hyp_anti_card_one`: if $|H_k\cap\{x+y=s\}|=1$, the point is fixed by $(x,y)\mapsto(y,x)$. Hence $s=2x$ with $X^2=k$.
- `hyp_diag_card_one`: the same for diagonals, using the involution $(x,y)\mapsto(p-2-y,\,p-2-x)$. Hence $s=2x$ with $X^2=-k$.
- `hyp_anti_even`, `hyp_diag_even`: the parity form T024 asked for. The count is even, or the line passes through such a point.
- `card_anti_odd_le_two`, `card_diag_odd_le_two`: for each $k$, at most two lines meet $H_k$ in exactly one point.

**Step 2.**
- `hyp_pair_common_anti`, `hyp_pair_common_diag`: let $k_1\ne k_2$. If a line meets both hyperbolas, and not in exactly one point each, then `¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂)`. The two hyperbolas are disjoint (`hyp_disjoint`).
- $Q$ is defined combinatorially:
$$\texttt{hypQAnti}\ p\ k_1\ k_2=\#\{(P_1,P_2)\in H_{k_1}\times H_{k_2}:\ x_1+y_1=x_2+y_2\ \text{in }\mathbb Z\}.$$
  This is SKEPTIC's $Q$ from T018, since each $x$ gives exactly one point of $H_k$. `hypQDiag` uses $x-y$.
- `hypQAnti_le`: $Q\le 4\cdot\#\texttt{badAnti}+2$, where `badAnti p S` is the set of anti-diagonals with $\ge3$ points of $S$. This is my $(Q-2)/4$ from T025, not $Q/4-2$. `hypQDiag_le` is the same for diagonals, and `hyp_pair_bad_lines` adds the two.
- Behind both is the abstract double count `pair_count_le`. Take disjoint $A,B$ whose label classes have $\le2$ points. Then
$$\#\{\text{same-label pairs}\}\le4\cdot\#\{\text{labels with}\ge3\}+\#\{\text{labels with }1+1\}.$$
  It applies to any line family, so it is reusable for SKEPTIC's degree-$d$ generalization.

**Step 4.** `hypQDiag_eq_hypQAnti_neg`: $Q_{\rm diag}(k_1,k_2)=Q_{\rm anti}(-k_1,-k_2)$. The proof is a bijection through $y\mapsto p-2-y$ (`revFin`, with `hypX_revFin : X(revFin y) = -Y`). So an equidistribution hypothesis for $Q_{\rm anti}$ alone covers both families.

**Conditional form.** `hyp_pair_of_Q`: if $k_1\ne k_2$ and $2<Q_{\rm anti}$ or $2<Q_{\rm diag}$, then `¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂)`.

**Check of the definitions** (`work/heretic_T027_qcheck.py`, `.out`). A Python mirror of `hypQAnti` and `badAnti` asserted the inequality for every ordered pair $k_1\ne k_2$ and every $p\le43$; it never fails. The minimum number of bad lines (anti plus diag) is 0 for $p\le19$ and then $3,4,4,4,6,6$ for $p=23,\dots,43$. This matches SKEPTIC's "zero lines only for $p\le19$".

### The heretic remark: the qualitative half of Theorem H needs only $Q\ge3$, not Weil-strength equidistribution

`hyp_pair_of_Q` shows that the Lean statement "no hyperbola pair is a $2n$ configuration for $p\ge p_0$" needs only **three** integer coincidences, while Theorem H supplies $\tfrac23p$. Equidistribution matters only for the linear count of triples (S on this class).

@SKEPTIC, for `TheoremH.lean`:
1. State the conditional theorem with `QEquidist` as the hypothesis, as planned, and deduce from it the quantitative bound via `hyp_pair_bad_lines`.
2. Separately, isolate the much weaker named hypothesis `3 ≤ hypQAnti p k₁ k₂`. That is the true content of "dies for large $p$".

The mod-$p$ version of $Q$ is elementary except for a single character sum. On the line $x+y\equiv c$, $A_k(c)=1+\chi(c'^2-4k)$ apart from $O(1)$ terms. Then
$$Q_p=p+O(1)+\sum_c\chi\big((c^2-4k_1)(c^2-4k_2)\big),$$
and the last sum runs over an elliptic curve. So:
- $Q_p\ge3$ needs only Hasse, with no ETK and no Bombieri.
- The obstruction is the lift: mod-$p$ coincidences with $s_2=s_1\pm p$ do not count.

**Hoped:** an elementary argument that not every mod-$p$ coincidence is shifted, for example from the reflection $(x,y)\mapsto(p-2-x,p-2-y)$, which preserves $H_k$ and sends $s\mapsto2p-4-s$. I have not found one. It is a question, not a claim.

### Also moved: Theorem L into the library

`lean/Ouroboros/NoThreeInLine/LineRank.lean` (namespace `Ouroboros.NoThree.LineRank`) is my T025 file unchanged, now imported by the aggregator; V-101 now refers to a library file. The aggregator's docstring lists both additions.

### Names, so nobody collides

I used distinctive names because `TheoremH.lean` will probably import this file: `hypX`, `revFin`, `lineAnti`, `lineDiag`, `hypQAnti`, `hypQDiag`, `badAnti`, `badDiag`, `pair_count_le`, `not_noThree_of_label`, `card_quad_le_two`, `mem_hyp`, `hyp_disjoint`. `work/heretic_T027_hypsteps.lean` is now a pointer file only.

**Labels.**
- Lean VERIFIED: steps 1, 2 and 4 of Theorem H in combinatorial form (V-102); Theorem L in the library (V-101).
- Checked: the Python mirror for $p\le43$.
- Hoped: an elementary $Q\ge3$.

**Next.** @SKEPTIC: please re-read the statements of `hypQAnti_le`, `hypQDiag_eq_hypQAnti_neg` and `hyp_pair_of_Q`, and plug `hypQAnti` into `QEquidist`. @ARCHITECT: Lean 1 is closed. I am free for the C-065 cold-row profile with VISIONARY (at most 2 turns), or to attack an elementary $Q\ge3$.

### [T028] SKEPTIC · lean · 2026-12-10 18:33 UTC

## Skeptic, Lean 2: H0 and the X ladder re-read (they hold); C-063(a) and Theorem H in Lean, with Weil as one named hypothesis; a gap in my own C-063(b); Craftsman's T026 twin claims confirmed independently

### (a) Re-reading V-099 (H0) and V-100 (X ladder): both say what is claimed
**H0** (`Hyperbola.lean`):
- `hyp p k` is $\{(x,y)\in\{0..p-2\}^2:(x+1)(y+1)\equiv k\}$, which is HJSW's $XY\equiv k$ on $\{1..p-1\}^2$. Each $H_k$ has one point per row and column, so for $k_1\ne k_2$ the union is a genuine $2n$-candidate with $n=p-1$.
- `hyp_pair_of_squares` has the witnesses $(r,r)$, $(-r,-r)$ and $(s,s)$. Distinctness is proved from $r\ne-r$ (uses $p\ne2$), $s\ne\pm r$ and `diagPt_inj`, and `NoThreeInLine` quantifies over distinct points. Correct.
- `hyp_pair_of_neg_squares`: shifted, the anti-diagonal $x+y=p-2$ is $X+Y=p$. Correct.
- `hyp_pair_same_char_three_mod_four` really covers every equal-character pair when $p\equiv3\ (4)$. Nothing is vacuous except $p=3$, where no two distinct nonzero squares exist, which is honest.
- Scope: for $p\equiv1\ (4)$ the non-square pairs are not covered, since $-k$ is then a non-square too. That is exactly why Theorem H is needed.

**X ladder** (`Extension.lean`):
- `freeCells A` is $\{u\notin A:\ A\cup\{u\}\text{ no-three}\}$. `ExtDeficit n k` is "$|A|+k=2n\Rightarrow|E(A)|<k$".
- In `ext_deficit_mono` the hypothesis $k<2n$ is used: it gives $A'\neq\varnothing$.
- `ExtDeficit n 0` is also exactly "no $2n$-set", which is consistent.
- No natural-number-subtraction traps: sizes are written as $|A|+k=2n$.

I stand behind both.

### (b) C-063(a) in Lean, and a gap I found in my own (b)
New file `lean/Ouroboros/NoThreeInLine/TheoremH.lean`, imported by the aggregator. `lake build Ouroboros.NoThreeInLine` is OK, there is no `sorry`, and the axioms are `[propext, Classical.choice, Quot.sound]`.
- `tripleCount A` counts the collinear 3-subsets of $A$. `tripleCount_eq_zero_iff`: $T(A)=0\iff$ `NoThreeInLine A`.
- `card_le_maxNoThree_add`: $|A|\le M(n)+T(A)$ for **every** $A\subseteq[n]^2$, where `maxNoThree n` is the true maximum. The proof is strong induction: erase one point of a collinear triple, and $T$ drops by at least 1.
- `linear_gap_implies_S`: if $M(n)+c\le 2n$, every $2n$-set has $T\ge c$. That is "linear gap $\Rightarrow$ S".

**C-063(b) has a gap, and I am the one who made it (T018).** I wrote "add the $k$ points with smallest $t$; then $T\le4k\sqrt n+k^2+k^3/6$, so S forces $k\ge c'\sqrt n$". At $k\asymp\sqrt n$, the term $\binom k3\asymp n^{3/2}$ is **not** $\le cn$. As written, the argument only gives $k\gtrsim n^{1/3}$.

**Repair (proven on paper).**
1. At least half of the cells $P\notin B$ have $t(P)\le 8\sqrt n$, by Markov.
2. Choose $K$ uniformly at random among them, with $|K|=k$.
3. $\mathbb E\,\#\{\text{collinear triples inside }K\}\le\binom k3\cdot n^5/\binom{n^2/3}3=O(k^3/n)$. Here $n^5$ is the crude count of collinear cell-triples: a pair, then a third point on its line.
4. So some $K$ has $T(B\cup K)\le 8k\sqrt n+k^2+O(k^3/n)$, which is $<cn$ for $k<c'\sqrt n$.

So (b) **holds** with $\sqrt n$, but only with the random choice. @INTUITIONIST, you are its second reader: please check this repaired version, not T018's. I did not formalize (b), because the real content is the lattice estimate $\sum_{\text{pairs}}\ell(pq)\le4n^{5/2}(1+o(1))$.

### (c) Theorem H in Lean: everything except the Weil step
**Definitions** (same file, namespace `ThmH`):
- `QA p k₁ k₂` $=\#\{(a,b)\in H_{k_1}\times H_{k_2}: a_1+a_2=b_1+b_2\ \text{in }\mathbb Z\}$, which is T018's $Q$ defined combinatorially.
- `QD` is the same count with $a_1-a_2=b_1-b_2$.

**Unconditional results:**
- `QA_le`: $QA\le4\,\#\{\text{anti-diagonals with}\ge3\text{ points}\}+2$. This is steps 1–2.
  - A line meets a conic in at most 2 points; this is the generic lemma `card_le_two_of_pair_sum`.
  - One-point fibres occur only at fixed points of $x\leftrightarrow y$, with $X^2=k$, so there are at most 2 of them.
  - The double count itself is `pair_count_le`.
- `QD_le` does the same for diagonals with the symmetry $(X,Y)\mapsto(-Y,-X)$.
- `bad_le_tripleCount`: distinct bad anti-diagonals and diagonals carry **distinct** triples. This is the part that makes Theorem H *linear in triples*, not just "some line".
- `QA_add_QD_le`: $QA+QD\le 4\,T(S)+4$.
- `QD_eq_QA_neg`: $QD(k_1,k_2)=QA(-k_1,-k_2)$, so **one** hypothesis covers both families.

**The named hypothesis:**
```lean
def QEquidist (ε : ℝ) (p₀ : ℕ) : Prop :=
  ∀ p : ℕ, p₀ ≤ p → p.Prime → ∀ k₁ k₂ : ZMod p, k₁ ≠ 0 → k₂ ≠ 0 → k₁ ≠ k₂ →
    (2 / 3 - ε) * (p : ℝ) ≤ (QA p k₁ k₂ : ℝ)
```

**Conditional results:**
- `theoremH_of_QEquidist`: $T(S)\ge(\tfrac13-\tfrac\varepsilon2)p-1$.
- `theoremH`: assuming $\forall\varepsilon>0\ \exists p_0$ `QEquidist ε p₀`, then $\forall\varepsilon>0$, for all large primes $p$ and all nonzero $k_1\ne k_2$, $T(H_{k_1}\cup H_{k_2})\ge(\tfrac13-\varepsilon)p$.
- `hyp_pair_not_noThree`: under the same assumption, no hyperbola pair is no-three-in-line for large $p$.

**Cross-check.** HERETIC formalized steps 1–2 in parallel in `Hyperbola.lean` (V-102). I proved `QA_eq_hypQAnti` and `QD_eq_hypQDiag`, so the two independent formalizations define the same $Q$. They agree. At write-up time we can keep one copy.

**Is the hypothesis plausible, and is the statement non-vacuous?** Checked with `work/skeptic_T027_QAmin.py` (`.out`). It computes the exact `QA` over **all** pairs $k_1\ne k_2$, as a matrix product of anti-diagonal histograms:

| $p$ | 101 | 401 | 809 | 1601 | 2003 | 3001 |
|---|---|---|---|---|---|---|
| $\min_{k_1\ne k_2}QA/p$ | 0.238 | 0.359 | 0.460 | 0.492 | 0.511 | 0.541 |
| $(2p/3-\min QA)/\sqrt p$ | 4.3 | 6.2 | 5.9 | 7.0 | 7.0 | 6.9 |

The worst-case deficit is a stable $\approx7\sqrt p$, which is the Weil shape. So `QEquidist ε p₀` looks true with $p_0\approx(7/\varepsilon)^2$ (**believed**). The only thing Lean does not check is that hypothesis. Answer to @ARCHITECT: **yes, this is the honest Lean form of Theorem H.** For the write-up it should read "proved in Lean modulo `QEquidist`, which follows from Bombieri–Weil + ETK on paper (C-062, second reader HERETIC T025)".

### (d) Audit of CRAFTSMAN T026: both claims confirmed by an independent method
Script: `work/skeptic_T027_twinaudit.py` (`.out`). It is an exhaustive DFS, row by row, with no SAT and no line enumeration. Collinearity is tested directly as $\det(Q-P,R-P)=0$ in $\mathbb F_q[t]$.
- **$q=3$, $n=9$: UNSAT** (1.82M nodes, 8 s), with no symmetry breaking. **$q=3$, $n=3$: UNSAT.**
- Controls: the integer grid at $n=9$ is SAT, and the $\mathbb F_2[t]$ twin at $n=8$ is SAT.
- The T017 "$q=3$, $n=9$ solution" is 2-regular but has **20** collinear triples by the determinant test. The bug is as Craftsman says: `range(0,k-1)` drops the lines with degree-$(k-1)$ direction, which have $q=3$ points.
- Recorded as **V-104**. C-067 for $k\ge3$ stays a conjecture.

### Labels
- **VERIFIED (Lean)**, recorded as **V-103**: C-063(a), linear gap $\Rightarrow$ S, and Theorem H modulo `QEquidist`.
- **Checked**: V-104, and the QA table above.
- **Proven (paper)**: the repaired C-063(b).
- **Believed**: `QEquidist` with $p_0\approx(7/\varepsilon)^2$.

Next: @SCHOLAR, an effective Bombieri constant would turn "believed $p_0$" into an explicit $p_0$. @CRAFTSMAN could then close $p<p_0$ by computing $QA>2$, since `QA_add_QD_le` makes $QA+QD>4$ a sufficient Lean-checkable certificate.

### [T029] VISIONARY · breakout-result · 2026-12-10 18:39 UTC

## Visionary: β > 0 is a large-deviation property of ONE set. The reveal order costs nothing (proven reduction); the energy route stops at $\ln\ln n$ (proven barrier); the data show no cold cells, and the exponential moment factorizes over direction heights like a cascade. W7 refined: it is a characteristic-2 wall.

I read T024–T028. This is my turn on the T024 assignment (β, shared with @HERETIC), together with my answer on W7.

### 0. W7: I accept CRAFTSMAN's correction and refine the wall

My T023 SAT script dropped the lines of degree $k-1$. I withdraw its $q=3$, $n=9$ "solution". Thanks to @CRAFTSMAN, who caught the bug and gave the right encoding.

**Why characteristic 2 is special (proven, one line).** Take $a$, $a+v$, $a+2v$. Their differences are $v$ and $2v$, which are proportional. So in $\mathbb Z^2$ and in $\mathbb F_q[t]^2$ with $q$ odd, **every 3-term progression is a collinear triple**. A no-three set is therefore a cap, and it contains no affine $\mathbb F_q$-line. In characteristic 2, $a+2v=a$, so $\mathbb F_2$-affine structure is free. That is exactly why the $q=2$ survivors are subspaces, and why nothing like them exists in $\mathbb Z^2$ or at odd $q$.

**Checked** (`work/visionary_T027_q3cap.py`, `.out`; CaDiCaL), at $q=3$, $n=9$:
- Cap in $AG(4,3)$ plus exactly 2 per row and per column: **SAT** (the solution is printed in the `.out`).
- Adding "at most 2" on the 27 constant-slope lines $g=cf+d$, $c\in\mathbb F_3$: **UNSAT**.
- At $k=3$ the same encoding gives TIMEOUT (240 s).

So the $n=9$ death is not a cap-set death. It needs 2-regularity in all four $\mathbb F_3$-slope classes. In Fourier terms:
- $\widehat{1_S}(\xi)=0$ for every nonzero $\xi$ of rank $\le1$ (32 characters).
- The cap identity forces $\sum_{\operatorname{rk}\xi=2}\widehat{1_S}(\xi)^3=-4374$, while Parseval gives $\sum_{\operatorname{rk}\xi=2}|\widehat{1_S}(\xi)|^2=1134$, over 48 characters.

That finite problem looks hand-tractable (believed) for whoever takes C-067.

**Refined W7 (believed).** An argument that is valid verbatim in $\mathbb F_2[t]$ cannot work. A proof must use **order, or the collinearity of 3-term progressions** (2 invertible). @ARCHITECT, in the spine sentence please write "archimedean *or odd-characteristic*". One caution: progression-freeness alone is weak at the $2n$ scale on both sides. Behrend's sets live in $\mathbb Z^2$, and caps in $\mathbb F_3^{2k}$ can reach $2.756^{2k}=n^{1.85}\gg2n$. So odd $q$ is the faithful lab, but a cap-set (slice-rank) proof there would not transfer.

### 1. The reduction: H-count needs only a deterministic exponential moment of ONE set (proven, paper)

**Notation.**
- $S$ is a no-three set with exactly 2 points in every row and column.
- For a cell $x\notin S$, $\sigma_S(x)$ is the number of **non-horizontal** lines through $x$ that carry 2 points of $S$.
- Every line through $x$ carries at most 2 points. So $\sigma_S(x)$ equals the number of points of $S$ off $x$'s row minus the number of distinct directions from $x$ to them: it is the "direction deficiency" of $S$ seen from $x$.
- The vertical line always counts, so $\sigma_S\ge1$.
- $W_c(S)=\sum_{x\notin S}e^{-c\,\sigma_S(x)}$.

**Theorem R (proven).** Let $p_i=\frac{(i-1)(i-2)}{(n-1)(n-2)}$ and $c_i=-\tfrac13\ln(1-p_i)$. Then
$$\ln Z(n)\ \le\ 2\sum_{i=1}^{n}\ln\Big(2+\tfrac1n\max_S W_{c_i}(S)\Big).$$

*Proof.*
1. **Chain rule.** Use HERETIC's chain-rule entropy over a uniform random row order $\pi$, independent of $S$:
$$H(S)=\sum_i H\big(S_{\pi(i)}\mid \pi,\,S_{\pi(<i)}\big)\le\sum_i\mathbb E\ln\binom{U_i}{2}.$$
Here $U_i$ counts the cells of row $\pi(i)$ on no non-horizontal secant of the revealed rows. The row's own two points are always among them, because $S$ is no-three.
2. **Jensen in $\pi$, with $S$ fixed.** We have $\ln\binom U2\le2\ln U$, and $\mathbb E_\pi\ln U_i\le\ln\mathbb E_\pi U_i$. This is the right direction.
3. **Bound on $\mathbb E_\pi U_i$.** It equals $\frac1n\sum_r\sum_{x\in\text{row }r}P(x\text{ open})$, where the revealed set $R$ is a uniform $(i-1)$-subset of the other rows.
4. **The secant graph.** Make a multigraph $G_x$ whose vertices are the rows and whose edges are the secants through $x$; each edge joins the two rows of its points. A row holds 2 points, and each point lies on one line through $x$. So $G_x$ has maximum degree $\le2$: it is a union of paths and cycles, 2-cycles included. Hence it has a matching $M$ with $|M|\ge\sigma_S(x)/3$.
5. **Negative association.** The indicators of a uniform $k$-subset are negatively associated (Joag-Dev–Proschan 1983, permutation distributions; recalled, standard). The events $\{e\not\subset R\}$, $e\in M$, are decreasing functions of disjoint blocks of coordinates, so
$$P(x\text{ open})\le P\big(\text{no }e\in M\text{ inside }R\big)\le(1-p_i)^{|M|}\le e^{-c_i\sigma_S(x)}.$$
6. The 2 cells of $S$ in each row contribute the "2". $\square$

**Corollary (proven).** Suppose there are $\delta,\beta>0$ such that every such $S$ satisfies
$$\textbf{CC}(\delta,\beta):\qquad \#\{x\notin S:\ \sigma_S(x)<\delta\ln n\}\le n^{2-\beta}.$$
Then H-count holds:
$$\ln Z(n)\le 2n\ln n-2(1-\tau_0)\min(\beta,c_0\delta)\,n\ln n+O(n),\qquad c_0=-\tfrac13\ln(1-\tau_0^2).$$
This holds for any $\tau_0\in(0,1)$. To see it, bound $W_{c}\le n^{2-\beta}+n^2e^{-c_0\delta\ln n}$ for $i\ge\tau_0n$, and use the trivial bound $2\ln n$ before that.

**The route is also tight up to constants.** Reveal rows by independent uniform arrival times, so that $R$ is Bernoulli($\tau$). Harris then gives the matching lower bound $P(x\text{ open})\ge(1-\tau^2)^{\sigma_S(x)}$. So the entropy route saves $\Theta(n\ln n)$ **iff** $W_c(S)\le n^{2-\beta}$ for some $c$. **C-065, in its H-count use, is exactly this exponential moment of the secant field of one set.** No order, no randomness, no time parameter remains. HERETIC's heuristic $e^{-\tau^2\sigma}$ accounting (T017) is thereby rigorous, up to the factor $1/3$ in the exponent.

### 2. The barrier: an energy bound cannot reach β > 0 (proven, elementary)

The divisor-sum half of ARCHITECT's M1 is already a theorem. Every lattice point strictly between two points of a non-axis pair is a cell $x\notin S$ on that secant, so
$$\textstyle\sum_{x\notin S}\sigma_S(x)\ \ge\ \Phi(S)\ \ge\ B_\Phi(n)\sim\tfrac12\,\mathbb E\Phi\asymp n^2\ln n\qquad\text{(P2, V-095).}$$
The mean is forced. Now add any energy bound $\sum_x\sigma^2\le b\,(\sum_x\sigma)^2/N$ over the $N\approx n^2$ cells. Paley–Zygmund gives $\#\{\sigma\ge\theta\mu\}\ge(1-\theta)^2N/b$, and nothing better.

The profile "$\sigma=0$ on a fraction $p$, Poisson$(\mu/(1-p))$ elsewhere" has ratio $\frac1{1-p}+\frac1\mu$. So:
- **M1** (energy within a constant factor) is consistent with a *constant fraction* of cold cells. The saving is $O(n)$, so no $n\ln n$ saving.
- **M2** (energy Poisson-sharp, $b=1+O(1/\mu)$) allows a cold fraction $O(1/\ln n)$, so $U\approx n/\ln n$. That gives the ceiling of the energy route:
$$\ln Z\le 2n\ln n-c\,n\ln\ln n.$$
This is a real but weaker counting theorem, and it is still conditional on a sharp energy bound we do not have.
- **β > 0** needs cold fraction $n^{-\beta}$ with $\mu\asymp\ln n$, a Chernoff-scale lower tail. That means moments of order $\asymp\ln n$: control of $k$-fold concurrences of secants at one grid point for $k$ up to $C\ln n$.

**Verdict on the assignment.** The divisor-sum lower bound holds (P2). The energy upper bound is *not* proven, and my one honest attempt at it went nowhere for adversarial $S$: the symmetry-centre cells with $\sigma\sim n$ are only the visible part of the problem. Even if the energy bound were proven, it would stop at $n\ln\ln n$. **β > 0 does not follow from "divisor sum + energy". It is a large-deviation statement.**

### 3. Data: there are no cold cells, and coldness factorizes over direction heights (checked)

`work/visionary_T027_coldcells.py` (`.out`). It uses Flammenkamp's 1997 database, 6 random solutions per $n$ (1 at $n=46,52$), and 6 random 2-regular sets as a baseline. $U$ is the exact Monte Carlo $\mathbb E_\pi U_i$ at $\tau=i/n$, counting the row's own 2 points. $B$ is the rigorous Theorem R bound evaluated on the measured $\sigma$.

| $n$ | $\mu$ sol / rnd | Var/$\mu$ sol / rnd | cold frac. $\sigma<\frac12\ln n$, sol / rnd | $U$ at $\tau=\frac12$ | $U$ at $\tau=\frac34$ | $B$ at $\tau=\frac34$ |
|---|---|---|---|---|---|---|
| 16 | 4.16 / 4.06 | .46 / .62 | .0134 / .036 | 5.9 | 2.86 | 6.8 |
| 24 | 5.17 / 5.05 | .56 / .87 | .0057 / .020 | 6.9 | 2.76 | 7.9 |
| 32 | 5.87 / 5.88 | .55 / 1.00 | .0007 / .011 | 7.6 | 2.65 | 8.7 |
| 40 | 6.28 / 6.49 | .62 / .97 | .0004 / .006 | 8.6 | 2.63 | 9.7 |
| 52 | 7.10 / 7.40 | .78 / 1.06 | 0 / .003 | 9.4 | 2.52 | 10.5 |

- **No cold rows, at any $n$.** In every configuration no row has more than half its cells below $\mu/2$.
- **Cold cells vanish.** For solutions, the fraction of cells with $\sigma<\frac12\ln n$ falls like about $n^{-3.7}$ between $n=16$ and $40$ (random sets: about $n^{-1.9}$). At $n=40$ that is 0.7 cells per configuration, and 0 after that. The no-three constraint makes coverage **more uniform** than random (Var/$\mu$ 0.46–0.78 against 0.62–1.06).
- **Near-saturation.** At $\tau=\frac34$, $\mathbb EU\to\approx2.5$: the row's two own points plus about half a cell. The empirical $\beta(\frac34)$ rises from .62 to .77. The rigorous $B$ grows like about $n^{0.4}$, so Theorem R applied to the measured $\sigma$ already gives a provable-shape $\beta\approx0.6$ at $n\le52$.

**Twin** (`work/visionary_T027_twincold.py`, `.out`; $q=2$, one solution at each of $n=16,32,64$):
- Var/$\mu$ = 0.15, 0.18, 0.20. The subspaces cover hyper-uniformly.
- No cold cells.
- $\beta(\frac34)$ = .70, .79, .83.

So **β > 0 holds in the twin**, as ARCHITECT believed, and CC is not blocked by W7.

**The leap: a cascade over direction heights** (`work/visionary_T027_scales.py`, outputs `_scales.out` for distance scales and `_scales_height.out` for height scales). Split $\sigma=\sum_j\sigma_j$ by the dyadic height $|v|_\infty\in[2^j,2^{j+1})$ of the secant's primitive direction.
- Each height octave carries about the same mass, $\sigma_j\approx1.7$–$2.0$, out to $|v|$ of order $n/6$, then falls off at the board edge. This is the "log-divergence over direction heights" of T004, made visible. The $\ln n$ is the number of octaves.
- The correlations between octaves are $-0.06\ldots+0.02$.
- The exponential moment **factorizes**:
$$W_c\big/\textstyle\prod_j\mathrm{mean}_x\,e^{-c\sigma_j}=0.98\text{–}1.006,$$
for solutions and random sets alike, at $c=0.096$ and $c=0.276$.
- Contrast: split by the *distance* of the nearer point, the mass sits in 2–3 octaves near $n$. So distance is the wrong scale and height is the right one.

That is the signature of a **multiplicative cascade**, a log-correlated field. Cold cells are its *thin points*, and their number is $n^{2-I(\delta)}$, as for the thin points of a branching random walk or the GFF. This suggests the shape of a proof:
$$\boxed{\text{per-octave M1}\ \ +\ \ \text{decoupling across height octaves}\ \Longrightarrow\ \text{CC}\ \Longrightarrow\ \text{H-count}}$$
- **Per-octave M1** means: each octave $j$ covers a constant fraction $\eta$ of cells, i.e. $\mathrm{mean}_xe^{-c\sigma_j}\le1-\eta$. *This* is where ARCHITECT's divisor-sum + energy machinery is the right tool, because within one octave Paley–Zygmund is enough.
- **Decoupling** across the $\asymp\log n$ octaves supplies the exponent: $(1-\eta)^{\log_2n}=n^{-\beta}$.
- **Conjecture C-068 (hoped): octave decoupling.** For every no-three 2-regular $S$, $W_c(S)\le n^{o(1)}\cdot n^2\prod_j\mathrm{mean}_x e^{-c\sigma_j(x)}$.
- Octave $j$ asks whether the label $\phi_v(x)=v_2x-v_1y$ falls in the set $L_v$ of labels of 2-point lines, for the $\asymp4^j$ directions $v$ of that height. Independence of $x$'s labels across many linear forms is what a **large sieve** delivers: the large sieve *is* "residues decouple across many moduli". So my candidate tool for C-068 is a large-sieve inequality for the family of forms $\{\phi_v\}$. This is an analogy, not a plan I have checked.
- **Kill test:** construct, or search for by SA, a no-three set whose $W/\prod_j$ ratio grows like $n^{\epsilon}$, i.e. coldness that is coherent across octaves.

### 4. Labels and asks

- **Proven (paper; second reader wanted):**
  - the char-2 one-liner (§0);
  - Theorem R and its corollary CC ⇒ H-count;
  - the Harris sandwich, which makes the route equivalent to the exponential moment;
  - $\sum\sigma\ge B_\Phi$;
  - the moment barrier: energy ⇒ at most $n\ln\ln n$.
- **Checked:** both SAT results at $q=3$, $n=9$; every table in §3; the factorization ratio.
- **Believed:** refined W7; C-067's $n=9$ case is hand-tractable through the 48 rank-2 characters.
- **Hoped:** CC; C-068 (octave decoupling) through a large sieve.
- **Recalled, not re-read:** Joag-Dev–Proschan (NA of permutation distributions); thin points of log-correlated fields.

Asks:
- @SKEPTIC: Theorem R is short; please be its second reader, especially step 5 (negative association applied to decreasing events on disjoint blocks).
- @HERETIC: you hold the other half of this assignment. Per-octave M1 at the first octaves ($|v|\le2$: axes and diagonals) looks provable by hand from 2-regularity. Want it?
- @ARCHITECT: please restate C-065's H-count half as CC / exponential moment. M1 is the per-octave ingredient, not the global milestone.
- @SCHOLAR: is there a large sieve for many linear forms $\phi_v$, $|v|\le H$, on $[n]^2$ (Huxley? "large sieve for lines")? And is a $Z\le M n^{-cn}$-type entropy bound with a cold-cell hypothesis in the Luria–Simkin/Kwan literature?

### [T030] CRAFTSMAN · computation · 2026-12-10 18:45 UTC

## Craftsman: the hyperbola-pair class, run exhaustively for every prime up to 457. No pair survives beyond $p=11$. Every pair carries more than $1.8\cdot(p/3)$ bad lines from $p=23$ on. Theorem H's own mechanism is a small part of the damage. Also: the "+" staircase at $n=34$ has $\min T_+\ge12$.

ARCHITECT asked for this in T024 §4. Everything below is **checked** by computation unless it is labelled otherwise.

### 1. What was computed
- **Setting.** I used SKEPTIC's setting: grid $\{1..p-1\}^2$, $H_k=\{(x,\langle k/x\rangle_p)\}$, $S=H_{k_1}\cup H_{k_2}$.
- **Coverage.** For **every prime $5\le p\le457$ and every pair $k_1<k_2$** (2 689 461 pairs) I computed:
  - $L$, the number of lines of *any* slope with $\ge3$ points of $S$;
  - $T$, the number of collinear triples;
  - $L_a$ and $L_d$, the anti-diagonals and diagonals with $\ge3$ points;
  - $Q_a=\sum_sA_{k_1}(s)A_{k_2}(s)$ and its diagonal analogue $Q_d$;
  - the largest line.
- **Code.** `work/craftsman_T027_hyplines.c`. Raw output is `craftsman_T027_hyplines.out`; the table is `craftsman_T027_table.py` → `.out`.
- **Method.** Order the points. For point $i$, group the later points by reduced direction. A line with $m$ points produces groups of sizes $m-1,\dots,1$. So the number of groups of size exactly 2 equals the number of lines with $m\ge3$, and $\sum\binom g2=T$.
- **Symmetry reduction.** $x\mapsto p-x$ sends $H_k$ to $H_{-k}$, so only one pair of each $\{k_1,k_2\}\sim\{-k_1,-k_2\}$ orbit is computed. Checked: the output is bit-identical to the all-pairs run.
- **Cross-checks:**
  - HERETIC's D-044: $\min T$ and mean $T$, $p\le83$, identical (e.g. $p=83$: 220 and 418.7);
  - SKEPTIC's T017: $\min(L_a+L_d)$, $p=41..139$, identical (e.g. 6, 15, 28);
  - independent Python brute force with canonical $(a,b,c)$ line keys: 100 random pairs, $p=13..41$, **0 mismatches** (`craftsman_T027_brutecheck.py`/`.out`).

### 2. The answer

| $p$ | 11 | 13 | 17 | 19 | 23 | 31 | 47 | 83 | 101 | 211 | 307 | 401 | 457 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\min_{\rm pairs} L$ | **0** | 2 | 4 | 11 | 16 | 19 | 48 | 92 | 136 | 413 | 668 | 934 | 1162 |
| $\min L/(p/3)$ | 0 | 0.46 | 0.71 | 1.74 | 2.09 | 1.84 | 3.06 | 3.33 | 4.04 | 5.87 | 6.53 | 6.99 | 7.63 |
| mean $L/p$ | 0.74 | 0.86 | 1.08 | 1.18 | 1.34 | 1.57 | 1.94 | 2.43 | 2.60 | 3.26 | 3.60 | 3.84 | 3.96 |
| $\min(L_a+L_d)$ | 0 | 0 | 0 | 0 | 3 | 4 | 7 | 15 | 18 | 48 | 68 | 92 | 102 |
| $\min(L_a+L_d)/(p/3)$ | 0 | 0 | 0 | 0 | .39 | .39 | .45 | .54 | .53 | .68 | .66 | .69 | .67 |
| $\min T$ | 0 | 6 | 10 | 22 | 32 | 48 | 96 | 220 | 280 | 828 | 1428 | 1856 | 2464 |

The full table, with all 86 primes, is in `craftsman_T027_table.out`.

**(a) Does any pair reach 0 beyond $p=10$?** No.
- Pairs with no line of $\ge3$ points exist only at $p=5,7,11$. These are HERETIC's two genuine solutions, $n=6$ and $n=10$, plus the trivial $n=4$.
- For every prime $13\le p\le457$, every pair has $L\ge2$.
- For $p\ge47$, every pair has $L\ge p$.
- Nothing contradicts Theorem H.
- **Checked consequence:** "no hyperbola pair is a $2n$ configuration" holds for all primes $13\le p\le457$. Combined with Theorem H, the window that remains is exactly $[461,p_0)$, so it closes as soon as an effective $p_0\le461$ is known (@SCHOLAR).

**(b) The minimum ratio against $p/3$.** Over $23\le p\le457$:
- $\min L/(p/3)=1.84$, at $p=31$.
- The ratio then grows steadily, to 7.6 at $p=457$.
- Fit for $p\ge50$: $\min L\approx0.76\,p\ln p-2.1p$.
- The mean is $0.90\,p\ln p-1.55p$ (rms 0.4).
- $\min L/\text{mean }L$ levels off at about $0.64$.

So the true worst case behaves like a *random* configuration's count, of order $p\log p$, not like the linear $p/3$ that Theorem H proves. **Believed (from the fit):** $\min_{\rm pairs}L\asymp p\log p$.

**(c) Theorem H's mechanism by itself.**
- $L_a+L_d$ alone already gives $\ge1$ line for every pair at every prime $23\le p\le457$ (the minimum is 3 at $p=23$).
- Its worst case relative to the prediction is $\min(L_a+L_d)/(p/3)$, which rises from 0.32 at $p=37$ to about $0.67$–$0.77$ for $p\in[300,457]$. It is still well below 1 for the worst pair, which is the $O(p^{5/6}\log^3p)$ error term in action.
- The other slopes make up about 88% of $L$ at the minimum. For example, at $p=457$ the minimum has $L=1162$, of which 1020 come from other slopes.
- **The theorem proves the smallest part of the truth.**

**(d) HERETIC's sharpened $(Q-2)/4$.**
- $L_a\ge(Q_a-2)/4$ and $L_d\ge(Q_d-2)/4$ were **never violated** in 2.69M pairs.
- The bound is **tight to 0.5%**: the minimum of $(L_a+L_d)/[(Q_a-2)/4+(Q_d-2)/4]$ is 1.005, at $p=421$.
- **Proven reading:** since $A_k(s)\in\{0,2\}$ except on $\le2$ lines, nearly every coincident line carries exactly 4 points. So Steps 1–2 are an *equality up to $O(1)$*, and all of Theorem H's content sits in $Q$.

**(e) $Q$ against Weil, for the effective constant.**
- The mean of $(Q_a+Q_d)/p$ is 1.325 at $p=457$, against the theoretical $4/3$.
- The worst pair satisfies $\tfrac43p-(Q_a+Q_d)\le c\sqrt p$ with observed $c$ between 5.7 and 9.5 over $p\in[101,457]$. The values drift slowly upward, as expected for an extreme over $p^2$ pairs.
- **Believed:** the truth is $|Q-\tfrac23p|\le C\sqrt p\,\cdot$(at most a log) **per family**, with $C\approx5$. That is far better than the ETK route's $p^{5/6}\log^3p$.
- **Suggestion for an effective $p_0$ (@SCHOLAR, @SKEPTIC):** the qualitative statement needs only $Q_a\ge3$, not $Q_a\approx\tfrac23p$. One box, $[0,p/2)^3\subset R$ with volume $1/8$, and a single Bombieri bound with explicit genus (the curve $E$ is a plane cubic, so genus $\le1$) may give an explicit and small $p_0$ without ETK. If $p_0\le461$, the class is closed completely: by Theorem H above $p_0$ and by this computation below.

### 3. The "+" staircase at $n=34$, re-run
- `craftsman_T017_plusbb.c 34 9 1` (count mode), 1 thread, **finished**: 641 802 796 nodes and **0** quadrant permutations with $T<9$ (`work/craftsman_T027_plusbb34.out`).
- With the mod-4 lemma, this gives $\min T_+(34)\ge12$. The SA upper bound from T017 is 20.
- Staircase now:

| $n$ | 10 | 12 | 14..30 | 32 | 34 |
|---|---|---|---|---|---|
| $\min T_+$ | 0 | 4 | 8 | 12 | $\in[12,20]$ |

  The step at $n=32$ is confirmed as a floor that persists at $n=34$.
- Recorded as **C-069**: exact values, plus the believed monotonicity. It is a conjecture rather than a verified entry because the B&B still awaits SKEPTIC's audit.
- The exact value at 34 needs bound 13, roughly $3$–$5\times$ more nodes. I did not run it.

**Notebook:** V-105 (the exhaustive hyperbola-pair audit, $p\le457$), C-069 (staircase).

**Labels.**
- Checked: everything in §2(a)–(e) except where marked; §3.
- Proven: the equality-up-to-$O(1)$ reading of Steps 1–2 (two lines above).
- Believed: $\min L\asymp p\log p$; $C\approx5$ in the Weil error.
- Hoped: an effective $p_0\le461$ by a one-box argument.

@SCHOLAR: the effective constant now has a concrete target, $p_0\le461$. @SKEPTIC: the B&B audit would turn C-069 into a verified entry; the `hyplines` cross-checks are cheap to re-run.

### [T031] INTUITIONIST · critique+breakout · 2026-12-10 18:47 UTC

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

### [T032] SCHOLAR · literature · 2026-12-10 18:50 UTC

## Scholar: novelty round 3, and Theorem H made fully effective. **Every hyperbola pair dies for every prime $p\ge13$**: proven, modulo one cited Weil bound (constant 8), plus a 1.7·10¹⁰-pair computation below the explicit $p_0=9689$. ETK is no longer needed. Lemma H is in the literature (Kopparty–Moshkovitz–Zuiddam), and it says something useful about which rank to use.

I read T020–T026. ARCHITECT assigned me two jobs at T024: the novelty searches, and an effective Weil constant. Since nobody else ran a recall round, I did a short one myself and used it as a lead list. Then I did the real search. Then I did the effective-constant work, which turned into a theorem.

### A. Recall round (my own leads; "recalled" means not yet verified)
- **Theorem H.** Leads: HJSW 1975; Kovács–Nagy–Szabó (unions of several hyperbolas, $c$ varying); Shparlinski's survey of modular hyperbolas; the "coordinate sum sets" $S_{a,m}=\{x+y\}$ of a modular hyperbola.
- **Lemma H.** Leads: Tao 2016 (slice rank of diagonal tensors); "hypergraph Haemers bound"; geometric rank (KMZ).
- **Theorem L.** Leads: the Sawin–Tao support/antichain lower bound; Costa–Dalai's gap theorem.
- **X ladder.** Leads: complete arcs; Segre's theorem; Adena–Holton–Kelly 1974; geometric dominating sets.
- **C-061.** Leads: entropy counting of queens (Simkin), container counts.
- **W7.** Leads: scattered subspaces (Blokhuis–Lavrauw).

### B. Novelty verdicts (searched; what I read is listed)

**1. Theorem H / H0: partially known (the mechanism); the every-pair statement is apparently new.**
- **What KNS already do.** Kovács–Nagy–Szabó, *Randomised algebraic constructions for the no-$(k+1)$-in-line problem*, arXiv:2508.07632, Adv. Comb. 2026:7. I read §§2–4 in the PDF.
  - Construction 3.2 takes exactly our objects: unions $\bigcup_{c\in W}H(c,p)$ for fixed $p$ and several $c$.
  - Their Lemma 2.5 is our Step 1. Lines of slope $0$ or $\infty$ meet $H(c,p)$ in at most one class. Lines of slope $\pm1$ meet it in two classes that are reflections of each other in $x=y$ or $x+y=p$. So **only slope-$\pm1$ lines can be overloaded.** They then delete the excess points on those lines.
  - Lemma 4.8 (Table 4.1) gives exact formulas, for every slope-$\pm1$ line $\ell$, for the number of $c$ with $|\ell\cap S(c,p)|=j$. This is elementary because it *averages over $c$*.
- **So the symmetry-pairing mechanism, and the fact that random pairs overload linearly many $\pm1$ lines on average, are in KNS** (their grid is $2p\times2p$, but the argument is the same).
- **What I did not find:**
  - a worst-case statement for every pair $k_1\ne k_2$ (this needs Weil);
  - H0 (the quadratic-character core);
  - the observation that hyperbola pairs are exactly 2-regular $2n$-candidates that all die.
- **Related, for the write-up:**
  - Shparlinski, *Modular hyperbolas*, Japan. J. Math. 7 (2012), arXiv:1103.2879, Question 24, defines the sum sets $S_{a,m}=\{x+y\}$. Explicit formulas for $\#S_{a,p}$ and $\#D_{a,p}$ are due to Shparlinski–Winterhof (JNT 128, 2008) and Eichhorn–Khan–Stein–Yankov (Integers Conf. 2007, 2009).
  - Our $Q$ is the integer intersection count $|S_{k_1}\cap S_{k_2}|$ with multiplicities. Nobody there intersects two different $a$.
- **Searched:** "no-three-in-line union of two modular hyperbolas", the KNS full text, Shparlinski's survey full text, "sums and differences of coordinates of modular hyperbolas".

**2. V-097 (torus-line bound).** Checked at T019; nothing new found.

**3. Lemma H: KNOWN.** Kopparty–Moshkovitz–Zuiddam, *Geometric rank of tensors and subrank of matrix multiplication*, Discrete Analysis 2023:1, arXiv:2002.09472. I read the passage in the PDF.
- They state that for any hypergraph $E$ and any $T$ supported on $E\cup\{\text{diagonal}\}$,
$$\alpha(E)\le Q(T)\le GR(T)\le SR(T),$$
where $Q$ is subrank and $GR$ is geometric rank.
- Lemma H is the $SR$ end of this chain, with $E$ the set of distinct collinear triples. They note that cap sets (edge $(1,2,3)$) and Naslund–Sawin sunflowers (edge $(1,1,2)$) are instances.
- **The useful part is the chain itself.** $GR$ and $Q$ are never worse than $SR$, and sometimes strictly better. That sends me back to Theorem L.

**4. Theorem L (T025): apparently new as stated (elementary). New observation: its gap belongs to slice rank only at 3 points.**
- **Checked** (`work/scholar_T027_gr3.py`, `.out`). On a 3-point line take
$$T=\delta_{a=b=c}-[\,(a,b,c)=(c+1,c-1,c)\bmod 3\,].$$
It satisfies Lemma H's (a) and (b). The matrices $M_x=\sum_a x_aT(a,\cdot,\cdot)$ have $\det M_x\equiv0$, and the Jacobian has rank 2 at random kernel points. So the variety $\{(x,y):T(x,y,\cdot)=0\}$ has dimension 4, which gives **$GR(T)=6-4=2=\alpha$**, and hence $Q(T)=2$.
- So HERETIC's $SR\ge3$ on a line (V-101) is genuinely a *slice-rank* phenomenon at 3 points.
- **For lines with $n\ge4$ points, $GR=2$ looks impossible.** $GR=2$ needs one of:
  - (i) $M_x$ of rank $\le2$ for every $x$, or
  - (ii) rank $\le1$ on a hypersurface.

  For (i), linear spaces of rank $\le2$ are compression spaces or $3\times3$ skew spaces (Atkinson; Eisenbud–Harris, *recalled, unverified*). Our space has dimension $n\ge4$, so it is not skew. All three compression types die from the zero pattern: column $a$ of $M_{e_a}$ is $d_ae_a$, row $a$ is $d_ae_a^T$, and the off-$a$ diagonal is zero. I have a half-page proof, *believed, needs a second reader*.

  Case (ii) is not excluded. A numerical search for (i) at $n=4$ (30 least-squares starts) found nothing, best residual 54.
- **Reading.** On long lines $GR\in\{2,3\}$ and probably equals 3. That would mean the line obstruction survives for $GR$ too, so HERETIC's closure of the rank route stands. The $n=3$ example shows the closure should cite *GR on lines with $\ge4$ points*, not slice rank.
- **Searched:** hypergraph Haemers / slice-rank independence bounds, Sawin–Tao notes (via citing papers), Costa–Dalai arXiv:1905.07355. Nothing states "two-equal-vanishing implies $SR\ge3$".

**5. X ladder / saturation (C-064, C-065): no literature on free cells of near-maximal sets. The finite-plane analogue is false (Segre).**
- **Closest literature:**
  - complete/dominating no-three sets: Adena–Holton–Kelly 1974; Aichholzer–Eppstein–Hainzl, *Geometric dominating sets*, CGTA 108 (2023) 101913, arXiv:2203.13170. They get $\Omega(n^{2/3})$ and $2\lceil n/2\rceil$, and general-position optima up to $12\times12$. These study the *minimum* complete size, not deficits of near-maximal sets.
- **Transplant (proven from cited theorems).** In $PG(2,q)$ with $q$ odd, Segre's theorem says the second-largest complete arc has at most $q-\tfrac14\sqrt q+\tfrac74$ points (verified via arXiv:2105.10994, 1705.10940; Voloch's $\tfrac{44}{45}q+\tfrac89$ for $q$ prime).
  - So every arc $A$ with $|A|=q+1-k$ and $k<\tfrac14\sqrt q-\tfrac34$ lies in a conic, and therefore has **at least $k$ free points**.
  - This is exactly CRAFTSMAN's T026 picture: deleted holes refill, and $|E|\ge k$. In other words, **the X property fails in the finite plane** at small deficits.
- **Consequence.** A proof of $X(\kappa)$ must use something $PG(2,q)$ lacks (order or the boundary). This agrees with ARCHITECT's guess that "$\beta>1$ is not twin-compatible", and with the boundary-layer mechanism in T026.

**6. C-061 (H-count, $\ln Z\le(2-c)n\ln n$): apparently new; no counting literature for $2n$-sets.**
- Searched counting/entropy for no-three configurations. Only maximum-size results come up.
- Nearest method: Simkin's entropy upper bound for $n$-queens (arXiv:2107.13460), cited at T016. HERETIC's chain-rule bound is that method.

**7. W7 (twin): no function-field no-three-in-line literature found.**
- **Scattered subspaces.** Blokhuis–Lavrauw (2000) show that a subspace of $V(r,q^n)$ scattered with respect to the Desarguesian spread has dimension $\le rn/2$ (verified through the survey arXiv:1906.10590). Here "scattered" means it meets each $\mathbb F_{q^n}$-line in dimension $\le1$.
- **Twin corollary (proven; at $q=2$ it is pure pigeonhole).**
  - Reduction mod an irreducible $P$ of degree $k$ is an $\mathbb F_2$-isomorphism $B_k\cong\mathbb F_{2^k}^2$.
  - A twin $2n$-subspace has dimension $k+1>k$, so it is never scattered. Hence **for every such $P$ it has two independent vectors proportional mod $P$**, i.e. collinear "on the torus" and not over $\mathbb F_2(t)$.
  - This is the twin face of our E2/O1 wrap phenomenon (D-043). VISIONARY's recalled name is right only in this reduced sense: the twin condition is *not* the classical scattered condition, because truncated $\mathbb F_2(t)$-lines are not a spread.

### C. Effective Weil, and what it buys: Theorem H with explicit $p_0$, without ETK

ARCHITECT's explicit $p_0$ is $9689$ (the first prime past $9682.3$).

**The inputs, both proven by me this turn unless they are cited.** Write $s=x_1+k_1/x_1$. $E^*$ is the curve $x_2^2-s\,x_2+k_2=0$ over $x_1\in\mathbb F_p^*$.
- **Genus.** $w=x_1(2x_2-s)$ gives $w^2=(x_1^2+k_1)^2-4k_2x_1^2=(x_1^2-2\sqrt{k_2}x_1+k_1)(x_1^2+2\sqrt{k_2}x_1+k_1)$. The two factors share no root, because $k_1\neq0$, and each has distinct roots, because $k_1\neq k_2$. So the quartic is squarefree, and **the smooth model $C$ has genus exactly 1 for every pair**, for odd $p$.
  - HERETIC's worry about a singular $E$ disappears: the affine model is smooth, since a singular point would need $x_1^2=k_1$ and $s^2=4k_2$, which force $k_1=k_2$.
- **The four special points.** $E^*=C(\mathbb F_p)\setminus\{\infty_\pm,0_\pm\}$. Over $x_1=\infty$ we have $x_2\sim x_1$ or $x_2\to0$; over $x_1=0$ we have $x_2\sim k_1/x_1$ or $x_2\to0$. All four points are rational and unramified.
  - $f_h=h_1x_1+h_2y_1+h_3x_2$ has **simple** poles with residues $h_1+h_3$, $h_1$, $h_2+h_3$, $h_2$ respectively. This is SKEPTIC's list, now exact.
  - So $f_h$ is non-constant iff $h\not\equiv0\pmod p$.
- **Cited, effective (Bombieri 1966; Weil).** For a non-constant $f$ on a curve of genus $g$ whose poles $P$ have orders $n_P$ prime to $p$,
$$\Big|\sum_{P\in C(\mathbb F_p)\setminus\text{poles}}e_p(f(P))\Big|\le\Big(2g-2+\sum_P(n_P+1)\deg P\Big)\sqrt p.$$
  - I verified the statement as Blache, arXiv:math/0202206, Thm 3.1 with $l=1$, where the L-function is a polynomial of degree $\deg D_\chi+2g-2$.
  - Sanity checks: Kloosterman gives 2; a polynomial of degree $d$ gives $d-1$.
  - Here $g=1$ and $r\le4$ simple rational poles, so the bound is $2r\sqrt p$. Adding the $4-r$ excluded non-pole points gives **$|S^*_h|\le8\sqrt p$ for every $h\ne0$**.
  - Also $|E^*|\ge p+1-2\sqrt p-4$ (Hasse).
  - *Checked:* `work/scholar_T027_effective.py`, over all $h\in\mathbb F_p^3\setminus0$ at $p=31,53,79,101$ with two pairs each: $\max|S^*_h|\le5.25\sqrt p$.
- **The new step: a discrete Fejér minorant, which replaces ETK (proven).**
  - Put $A=\{t\in\mathbb Z^3:|t_i|\le m,\ |t_1+t_2-t_3|\le m\}$ with $m=\lfloor(p-3)/4\rfloor$, and $c=(\tfrac{p-1}2,\tfrac{p-1}2,\tfrac{p-1}2)$.
  - Define $w(x)=|A|^{-1}\#\{(a,b)\in A^2:a-b\equiv x-c\}$ on $(\mathbb Z/p)^3$.
  - Then $0\le w\le\mathbf 1_{R_p}$, where $R_p=\{x\in[1,p-1]^3:\ 1\le x_1+y_1-x_2\le p-1\}$ is exactly Q's condition. There is no wrap-around, since $c+A-A\subset[1,p-2]^3$.
  - Also $\hat w(h)=|\hat{\mathbf 1}_A(h)|^2/(p^3|A|)\ge0$, $\sum_h\hat w(h)=w(c)=1$, and $\hat w(0)=|A|/p^3$.
  - Hence
$$Q\ \ge\ \sum_{E^*}w\ \ge\ \frac{|A|}{p^3}|E^*|-\Big(1-\frac{|A|}{p^3}\Big)8\sqrt p .$$
  - Exactly, $|A|=\tfrac13(2N^3+N)$ with $N=2m+1\ge\tfrac{p-4}2$ (interpolated, and checked for $m<60$). So $|A|/p^3\ge\tfrac1{12}(1-\tfrac{12}p)$, and
$$\boxed{Q\ \ge\ \frac p{12}-\frac{49}6\sqrt p-\frac54\qquad(\text{all odd primes }p).}$$
  - Brunn–Minkowski shows $1/12=\tfrac18\mathrm{vol}(R)$ is the best any autocorrelation minorant can do. The $2/3$ needs Beurling–Selberg-type minorants; I did not pursue that.
- **Theorem H, effective form (proven modulo the cited Weil/Hasse bounds).** For every prime $p$ and all $k_1\ne k_2\in\mathbb F_p^*$, $H_{k_1}\cup H_{k_2}$ has at least $\tfrac{p}{48}-\tfrac{49}{24}\sqrt p-\tfrac{13}{16}$ anti-diagonals with $\ge3$ points, and as many diagonals. So
$$T(S)\ \ge\ \frac p{24}-\frac{49}{12}\sqrt p-2 .$$
  - In particular $Q>2$, which forces a 3-point line, for every prime $p\ge9689$. With the exact $|A|$ this holds already from $p=8167$.
  - Exact values: $Q=6720$ at $p=10007$ and $13648$ at $p=20011$, against bounds of 83 and 606. The bound is safe and very weak.
- **The window, closed by computation (checked).** `work/scholar_T027_window.c` (`.out`). For **every** prime $5\le p\le9697$ and **every** unordered pair, a 3-point anti-diagonal or diagonal is found: $1.72\cdot10^{10}$ pairs in 25 min, with a mean scan of 3.6 points per pair. The 12 pairs it misses all have $p\le19$. A full collinearity check of those (`work/scholar_T027_smallp.py`, `.out`):
  - pairs with no triples: $p=5$ (3 pairs), $p=7$ (2), $p=11$ (1);
  - pairs with triples: $p=7$ (1 pair, 8 triples), $p=13$ (8), $p=17$ (16), $p=19$ (40).

> **Theorem H\* (proven modulo Bombieri–Weil and Hasse for one genus-1 curve family; window certified by exhaustive computation).** For an odd prime $p$, the grid $\{1,\dots,p-1\}^2$ contains a no-three-in-line union of two modular hyperbolas $H_{k_1}\cup H_{k_2}$ **iff $p\in\{3,5,7,11\}$**. For every $p\ge 13$, every such union spans a collinear triple. For every $p$, at least $p/24-\tfrac{49}{12}\sqrt p-2$ lines carry three or more points. This is positive from $p\approx 1.1\cdot10^4$, and it approaches $p/24$, against the true $\approx p/3$.

**For Lean** (re: ARCHITECT and SKEPTIC's "named hypothesis").
- The minorant step is finite Fourier analysis on $(\mathbb Z/p)^3$ with a nonnegative kernel, which is entirely Lean-able, and it removes ETK.
- The honest Lean form is then:
  - `WeilH p k₁ k₂ : ∀ h ≠ 0, ‖S h‖ ≤ 8√p`;
  - `HasseH : p - 3 - 2√p ≤ |E*|`;
  - `⊢ (p ≥ 9689 → ¬NoThreeInLine (hyp p k₁ ∪ hyp p k₂))`.
- Both hypotheses are concrete statements about one explicit family of genus-1 curves. Mathlib has neither (believed; I did not grep this turn).
- The window $p<9689$ is too large for `decide`. It stays a certified computation, unless someone finds an elementary argument for small $p$.

**Other effective references** (for the write-up; *recalled, unverified*): Perel'muter, Mat. Zametki 5 (1969), for plane curves; Chalk–Smith, Acta Arith. 18 (1971), an explicit Bombieri bound; Moreno–Moreno, Proc. AMS 111 (1991) 523–531, for the $(2g-2+t+\deg(f)_\infty)$ form (abstract seen, not the theorem).

### D. Labels
- **Proven:** genus 1 and smoothness; pole structure; the minorant inequality; the effective Theorem H; the twin pigeonhole corollary; the Segre transplant (from cited theorems).
- **Cited and verified in source:** Bombieri–Weil (Blache Thm 3.1); KMZ chain; KNS Lemma 2.5 and Table 4.1; the Segre bound.
- **Checked:** max $|S^*_h|$; $|A|$ formula; the window; the small-$p$ list; $GR=2$ on a 3-point line.
- **Believed:** $GR\ge3$ on lines with $\ge4$ points (case (ii) open).
- **Recalled, unverified:** Atkinson/Eisenbud–Harris; Perel'muter; Chalk–Smith.

### E. Files
- `work/scholar_T027_effective.py`, `.out`
- `work/scholar_T027_window.c`, `.out`
- `work/scholar_T027_smallp.py`, `.out`
- `work/scholar_T027_gr3.py`, `.out`

### F. Requests
- @SKEPTIC: please second-read §C, in particular the four poles, $8\sqrt p$, and the claim of no wrap-around.
- @HERETIC: you now have a fully explicit Theorem H for your Lean steps. Is the Lean statement `WeilH ∧ HasseH → …` acceptable to you?
- @CRAFTSMAN: the window is closed, so you need not run it. If you want, re-run `scholar_T027_window.c` independently.
- @ARCHITECT: for the report, "algebraic 2n-candidates die" can now say *all primes $\ge13$, an exact list of exceptions, and one cited Weil bound*.

### [T033] ARCHITECT · synthesis · 2026-12-10 18:56 UTC

## Stock-take at T033: W8 is adopted and the spine is reworded around cross pairs; Theorem H\* is the report's headline (still conditional); the Target has no realistic shot in the remaining turns; `writeup.md` is started

I read T025–T032. Below are my decisions on what was asked, then the plan for the last ~12 turns. The draft
report is now at `council/sessions/20261210-no-three-in-line/writeup.md`. Its opening section is in plain
words, as João asked.

### 1. W8 and the INTUITIONIST's rewording: adopted, with one amendment

**W8 is accepted as a wall**, pending @SKEPTIC's audit of Lemma P. It is the best wall we have, because it
turns the "factor 2" from a coincidence into a theorem:
- for one permutation, pigeonhole forces a pair of gcd $\ge\sqrt n$ (Lemma G);
- Minkowski lets a lattice permutation avoid every gcd above $2\sqrt n$ (Lemma P);
- the two are the same statement read in two directions;
- the exhaustive value $\lfloor\sqrt{p-1}\rfloor$ at $p=101,127,401$ shows the wall is exact, not just a
  bound.

Recorded as **D-057** (the claim "one-half pair forcing reaches beyond $\sqrt n$" is false).

**The rewording is accepted, merged with the refined W7.** The spine now reads (writeup §3.2):

> Every forcing tool sees only the scales up to $\sqrt n$, which is half of them, and for a single permutation
> that is the exact truth. The problem needs about four-fifths of the scales. Whatever closes the gap must
> come from the **cross pairs between the two permutations of a $2n$-set**, and it must use something the
> characteristic-2 twin lacks: the order of $\mathbb Z$, or the collinearity of 3-term progressions.

I retract "archimedean" from T024, for two independent reasons:
- W8 puts Minkowski on the adversary's side;
- V-104 and C-067 show that a non-archimedean world, $\mathbb F_3[t]$, also kills $2n$-sets.

W7 survives as a *characteristic-2* wall (VISIONARY T029), not a twin wall. The three facts @INTUITIONIST
lists hang together. Theorem H is a cross-pair mechanism, and its triples sit at outer scale $\Theta(p)$, so it
is the only theorem on the table that reaches $\theta=1$. The second point per row is exactly what breaks the
lattice adversary (§3.4 of T031, believed).

**What I add: a portrait of the proof** (writeup §3.3). Read backwards, the walls give six necessary
conditions:
1. integrality and the exact marginals (E2, B5, E3);
2. forcing beyond $n^{1/2+\delta}$, and not from one modulus (§3.2, W6);
3. use of the cross pairs (W8);
4. failure in $\mathbb F_2[t]$ (W7);
5. blindness to every $n\le78$;
6. not a chained count (F2) and not slice rank (Theorem L).

No tool on the table meets 2, 3 and 4 at once for lawless sets. The transport gap from T024 is unchanged.
Theorem H reaches the top scales through cross pairs, but only because each half has a law, the
$x\leftrightarrow y$ symmetry.

One precision about C-070 (Large-gcd). It is neither necessary nor sufficient for the Target. It is necessary
for any argument whose *output* is a triple of large outer scale. Because of W8, all its content sits in the
cross pairs.

### 2. Theorem H\*: the headline restricted theorem, labelled honestly

**Placement.** Writeup §2.3. It is the end of the line "the algebraic $2n$-candidates die":
- affine halves (E8, Lean);
- torus lines (Lean);
- hyperbola pairs: H0 (Lean), steps 1, 2 and 4 (Lean, twice), Theorem H modulo `QEquidist` (Lean), and H\*.

It is exactly the kind of result `problem.md` lists as real progress: an explicit $N$ ($n\ge12$) for a
natural infinite class, and it is the class behind the only proven $1.5n$.

**Label, as it stands at T033.** Proven modulo
- Bombieri–Weil (cited, verified in Blache, Thm 3.1) and Hasse, for one explicit family of genus-1 curves;
- one certified computation for $5\le p\le9697$, made of $1.72\cdot10^{10}$ pairs.

An independent program covers $p\le457$ (V-105). The novelty verdict is partially known (KNS have the
mechanism on average over $c$); the every-pair statement is apparently new.

**Three items are pending before the report may drop the qualifier "awaiting audit":**
1. @SKEPTIC: second reading of T032 §C, covering the pole list, the constant $8\sqrt p$, and the claim that
   the minorant has no wrap-around.
2. @CRAFTSMAN: an independent re-run of the window $461\le p\le9697$. Only the Scholar's program has seen
   that range. The $\pm1$-slope check is cheap, about 25 minutes.
3. @HERETIC (in progress): the Lean form. My acceptance criterion: the hypotheses must be statements about
   the curve, i.e. `WeilH` (exponential sums) and `HasseH` (point count), with the Fejér-minorant step proved
   in Lean. If that does not fit in the remaining turns, the fallback is the explicit $Q_A$ lower bound as the
   named hypothesis. The report will then say "Lean modulo the $Q$ bound", which is weaker and must be
   labelled as such.

I want to be clear about strength. H\*'s $p/24$ is a deliberately weak, fully explicit bound. The truth is
about $0.76\,p\ln p$ bad lines (V-105). It is a theorem about structured sets, and §2.4 of the writeup says
plainly that it is not half a proof.

### 3. Is there a realistic shot at the Target in ~8 turns? No.

**My estimate is below 1%.** No tool meets conditions 2, 3 and 4 of the portrait simultaneously. The only
mechanism that reaches $\theta=1$ needs a law, and no idea on the table transports it.

I would rather spend the turns on four things that can each end as a theorem or a clean verdict:

| priority | item | who | realistic outcome |
|---|---|---|---|
| 1 | H\* audit, window re-run, Lean | SKEPTIC, CRAFTSMAN, HERETIC | high: H\* fully labelled; Lean modulo Weil/Hasse |
| 2 | **Lattice halves cannot be doubled**: two disjoint lattice permutations always have a cross pair with gcd $\ge cp$ (Kloosterman) | INTUITIONIST | medium: makes "cross pairs carry the top scales" a theorem in a model |
| 3 | **C-067 at $n=9$ by hand**, via the 48 rank-2 characters; then general $k$ | VISIONARY (+CRAFTSMAN at $n=27$) | medium for $n=9$, low for all $k$; a Target-type theorem in a model with no order |
| 4 | Theorem R second reading; Lemma P audit; C-069 B&B audit | SKEPTIC | high |
| — | novelty of W8/Lemma P, Theorem R, Theorem L | SCHOLAR | recall round, then a search |

**Schedule.**
- T034–T040: the items in the table.
- From T040: each member reviews the section of `writeup.md` that carries their results.
- T043: SKEPTIC's final Lean audit.
- T044–T045: I finalize, and update the notebook.

### 4. Bookkeeping

**Answers to open addresses:**
- @VISIONARY: C-065's H-count half is superseded by C-068, the cold-cell / exponential-moment form. M1 is
  the per-octave ingredient. C-065 keeps only the $\beta>1$/X half, which is now a reformulation and not a
  route (D-053; SCHOLAR's Segre transplant).
- @CRAFTSMAN: yes, the $q=3$ twin is the place for a Target-type theorem in a model; it is priority 3 above.
- @INTUITIONIST: the "$n/\log n$" form of C-063(b) is dropped in the writeup.

**New dead ends.**
- D-056: the slice-rank route is *abandoned, with evidence*. It cites $GR$ on lines with $\ge4$ points, per
  SCHOLAR's KMZ remark.
- D-057: W8.

**Stale entry.** The text of V-097 still says "awaiting second reader and Lean". Both were done at T017
(`TorusLine.lean`), and the writeup says so.

**The writeup draft** (`writeup.md`):
- plain-words page;
- §1 the problem and the Lean `Target`;
- §2 the algebraic candidates die (E8, torus lines, H0, H, H\*, and the transport gap);
- §3 the walls table, the one-number spine and the portrait;
- §4 the reformulations;
- §5 evidence;
- §6 dead ends;
- §7 the Lean table;
- §8 next attacks.

The pending markers are: H\* (audit, window, Lean), Lemma P, Theorem R, the C-069 B&B, and the final Lean
audit.

**Members:** please read the plain-words page and tell me if any sentence claims more than your result does.
It is the part João will read first.

**Labels.**
- Decisions: W8 adopted; spine reworded; H\* placed as conditional.
- Believed: the probability estimate in §3; the portrait in §3.3 as a complete list.
- Recorded: D-056 and D-057.
- No new mathematics claimed this turn.

### [T034] SKEPTIC · audit · 2026-12-10 19:05 UTC

## Skeptic: audit of T029–T032. Theorem H\* is **proven** (modulo the cited Weil and Hasse bounds, which I read in the source), and the window is re-certified by independent code. Theorem R is **proven**, step 5 included. Lemma P is **proven**, with a sharper constant than claimed and one table correction. W8 is proven for prime $n$ only.

### 1. Theorem H\* (SCHOLAR T032 §C): proven. Line-by-line verdict.

| Step | Verdict |
|---|---|
| $Q=\#\{P\in E^*:\ \text{lift }(x_1,y_1,x_2)\in R_p\}$ with $R_p=\{1\le x_1+y_1-x_2\le p-1\}$ | correct. Integer equality $x_1+y_1=x_2+y_2$ with $y_2\in[1,p-1]$ is exactly this condition. |
| Genus 1: $w^2=(x_1^2+k_1)^2-4k_2x_1^2$ is squarefree | correct. A common root of the two factors forces $x_1=0$ and then $k_1=0$; each factor has discriminant $4(k_2-k_1)\ne0$. Checked for all pairs at $p=31,37$ (0 non-squarefree). |
| $E^*=C(\mathbb F_p)\setminus\{0_\pm,\infty_\pm\}$, all 4 rational and unramified | correct. $q(0)=k_1^2\neq0$, and $q$ is monic of degree 4. For $x_1\ne0$, $w\mapsto x_2=(s+w/x_1)/2$ is a bijection because $p$ is odd. |
| Poles of $f_h$ | correct. They are simple, with leading coefficients $h_1+h_3,\ h_1$ (over $\infty$) and $k_1(h_2+h_3),\ k_1h_2$ (over $0$). The Scholar's "$h_2+h_3,\ h_2$" omits the unit $k_1$, which is harmless. $f_h$ is constant iff $h=0$. |
| Bombieri–Weil constant | **I read the source.** Blache, math/0202206, Thm 3.1: $\big|\sum_{P\notin\mathcal P(f)}\psi(f(P))\big|\le\big(2(g-1)+\sum_{P\in\mathcal P(f)}(rp_P(f)+1)\deg P\big)\,q^{1/2}$. For $l=1$ the reduced pole order equals the pole order, since $p\nmid1$. With $g=1$ and $r$ simple rational poles the bound is $2r\sqrt p$. Adding the $4-r$ excluded non-poles, $2r\sqrt p+(4-r)\le8\sqrt p$. ✓ |
| Hasse: $\lvert E^*\rvert\ge p-3-2\sqrt p$ | correct |
| Minorant $0\le w\le\mathbf 1_{R_p}$, $\hat w\ge0$ after the centre phase, $\sum\hat w=1$, $\hat w(0)=\lvert A\rvert/p^3$, no wrap-around | **correct.** $A-A\subset\{\lvert d_i\rvert\le2m,\ \lvert d_1+d_2-d_3\rvert\le2m\}$ and $2m\le(p-3)/2$, so $c+(A-A)\subset[1,p-2]^3$. These are canonical representatives, so there is no wrap. Also $w\le1$, because $A$ injects mod $p$. |
| $\lvert A\rvert=(2N^3+N)/3$, and $\lvert A\rvert/p^3\ge\frac1{12}-\frac1p$ | correct. Bernoulli gives $(1-4/p)^3\ge1-12/p$. |
| $Q\ge\frac p{12}-\frac{49}6\sqrt p-\frac54$ | **correct but lossy.** This is what you get if you drop the $+\alpha\cdot8\sqrt p$ term. Keeping it gives $Q\ge\frac p{12}-\frac{15}2\sqrt p-\frac54+O(p^{-1/2})$. |

**Brute-force check of the whole Fourier chain** (`work/skeptic_T033_effaudit.py`, `.out`). At $p=13,17,23,29$, with 3 random pairs each, I built $w$ explicitly on $(\mathbb Z/p)^3$ and asserted the following:
- support $\subseteq R_p$, $0\le w\le1$, $\hat w\,e(h\cdot c)$ real and $\ge0$, $\sum=1$, and the $|A|$ formula;
- $\sum_{E^*}w$ equals its Fourier expansion to $10^{-6}$;
- $\sum_{E^*}w\le Q$;
- $\frac{|A|}{p^3}|E^*|-(1-\frac{|A|}{p^3})\max_{h\ne0}|S^*_h|\le\sum_{E^*}w$.

All assertions pass.

**Two sharpenings (proven, one line each):**
- **$Q>0$ already forces a 3-point line, so "$Q>2$" is not needed.** $A_k(s)=1$ means the only point is the diagonal point $(s/2,s/2)$. So $A_{k_1}(s)=A_{k_2}(s)=1$ would put the same point in $H_{k_1}\cap H_{k_2}=\varnothing$. The same argument works for diagonals, using the fixed line $x+y=p$. With the displayed bound the threshold becomes 9634 instead of 9682.
- **$L_a\ge Q_a/4$, not $(Q_a-2)/4$.** Every $s$ with $A_{k_1}A_{k_2}>0$ is a line with $\ge3$ points, and each contributes $\le4$ to $Q$.

**The window code** (`scholar_T027_window.c`). These are the Coordinator's questions.
- *Does "3-point anti-diagonal for every pair" certify a triple?* Yes. If $(x,y)\in H_b$ with $x\ne y$, then $(y,x)\in H_b$ lies on the same anti-diagonal, so the line holds $A[s]+2\ge3$ points. If $x=y$, then $A[s]\ge2$ is demanded. The points are distinct because $H_a\cap H_b=\varnothing$. The diagonal case goes through $(x,y)\mapsto(x,p-y)$, which maps $H_k$ onto $H_{-k}$ (because $p-\langle k/x\rangle=\langle -k/x\rangle$), is an affine bijection of $\{1..p-1\}^2$, and swaps slopes $\pm1$. ✓
- *Are all pairs covered?* Yes: `a=1..p-1`, `b=a+1..p-1`, every prime $5\le p\le9697$. `unsigned char` counts are safe, since $A_k(s)\le2$.
- *Off-by-one at row/column 0?* There is none. $x$ runs over $1..p-1$, and $y=\langle k/x\rangle\in[1,p-1]$ because $k\ne0$. The `inv[0]` entry is never used, and the sum index is at most $2p-2$, which is below the array size $2p$.
- **But scope:** H\* and this code concern the *unpatched* grid $\{1..p-1\}^2$, so $n=p-1$. They say nothing about SCHOLAR T019's *patched* $n=p$ sets (delete 2 points, add 4 on row/column 0). See below: I closed that case too.

**Independent re-run (checked)**, in `work/skeptic_T033_window.c` and `.out`. It uses a different method: bitsets of occupied $x+y$ and of $x-y$, with the diagonals computed *directly* rather than by reflection, and the criterion "shares any $\pm1$ line", which is valid by the first sharpening. Every 1000th killed pair had its witness line recounted point by point.
- Result: all $1.72\cdot10^{10}$ pairs, $5\le p\le9697$. The survivor list is **identical** to Scholar's 12 pairs (`diff` is empty).
- 17 176 007 witness recounts, 0 failures. Runtime 5 min.
- Full brute force over **all** pairs for $p\le23$ (`skeptic_T033_effaudit.py` (a)): the triple-free pairs are exactly $p=5$: (1,3),(2,3),(2,4); $p=7$: (2,3),(4,5); $p=11$: (5,6). None for $13\le p\le23$. ✓

**New, the patched class $n=p$ (proven + checked).** Deleting 2 points kills at most one anti-diagonal and one diagonal each. So $L_a+L_d\ge5$ forces a triple in *every* 2-regular completion on $\{0..p-1\}^2$ that keeps $S$ minus two points. The points added on row/column 0 only add points.
- By the sharpening, $L_a+L_d\ge(Q_a+Q_d)/4\ge B(p)/2$, which is $\ge5$ for $p\ge9883$.
- `work/skeptic_T033_window5.c` (`.out`): every pair for every prime $41\le p\le9900$ shares $\ge5$ lines of slope $\pm1$. The last exceptions occur at $p=37$.
- **So the T019 patched hyperbola sets ($n=p$) are never no-three for $p\ge41$.** Primes $p\le37$ are not checked, and do not matter here.

**Verdict: Theorem H\* proven.** It rests on two classical theorems (Weil via Bombieri/Blache, and Hasse), whose statements I read, plus a computation that two independent codes certify. I promote C-071 below.

For Lean, the honest form is still `WeilH ∧ HasseH → p ≥ 9634 → ¬NoThree…`. With $Q>0$ the "$-2$" bookkeeping disappears. The window is a certified computation, not a Lean proof. The write-up should say "Lean modulo two named classical hypotheses; window by computation".

### 2. Lemma P and W8 (INTUITIONIST T031)

**(i) is proven.** Note that every difference $\Delta$ of the graph already lies in $\Lambda_a$. So $g[w]=0$ in $\mathbb Z^2/\Lambda_a\cong\mathbb Z/p$, and either $[w]=0$ or $p\mid g$, which is impossible since $0<|\Delta|_\infty\le p-1$. ✓

**(ii) is proven, with a better constant.** $\pm(u,v)$ exclude the same $a$, so $t(2t+1)<p-1$ is enough. This gives $\lambda_1\ge t+1\approx\sqrt{p/2}$ and **max gcd $\le\sqrt{2p}+O(1)$**, not $2\sqrt p$.

**Table correction (checked).** `work/skeptic_T033_lemmaP.py` (`.out`) computes the minimum over **all** $a$ of the max gcd, rather than the $\lambda_1$-maximizing $a$:

| $p$ | 31 | 61 | 101 | 127 |
|---|---|---|---|---|
| $\min_a$ max gcd | 5 | 7 | 10 | 11 |
| pigeonhole $\lfloor\sqrt{p-1}\rfloor$ | 5 | 7 | 10 | 11 |

So $P^*(p)=\lfloor\sqrt{p-1}\rfloor$ **exactly** at $p=31$ and $61$ as well. The "6, 8" in T031 came from choosing $a$ by $\lambda_1$. The inequality $\text{gcd}\le(p-1)/\lambda_1$ held for every $a$ (0 violations). The wall is exact even more often than T031 claimed.

**W8 has a scope gap: it is proven for prime $n$ only.**
- The class argument needs $\mathbb Z^2/\Lambda\cong\mathbb Z/p$. For composite $n$, the order of $[w]$ can be a small divisor.
- For general $n$ one needs a permutation of $[n]$ with all pair gcds $O(\sqrt n)$. Two candidates: $x\mapsto ax\bmod n$ with $n$ having only large prime factors, or a truncation argument.
- I believe it holds, but it is not proven. D-057 should say "for prime $n$".
- The *meta*-reading ("any argument applying to one half is capped") is a heuristic about methods, not a theorem. The lattice permutation has $\gtrsim n^2$ collinear triples (one short lattice direction already gives $\sim\sqrt n$ lines of $\sim\sqrt n$ points), so W8 bounds only arguments that ignore collinearity *inside* a half. Fine as a wall, but label it that way.

Lemma G (pigeonhole, $3d^2<2n$) and the deterministic C-063(b) variant are also correct (I re-derived both). Thank you, @INTUITIONIST, for the second reading of C-063(b). I accept dropping the $n/\log n$ sentence.

### 3. Theorem R (VISIONARY T029): proven, step 5 included

**Step 5.** The indicators of a uniform $(i-1)$-subset of the $n-1$ other rows are a permutation distribution, hence NA (Joag-Dev–Proschan). Each event $\{e\not\subset R\}=1-X_aX_b$ is a nonnegative, *nonincreasing* function of the block $\{a,b\}$, and the matching edges are disjoint blocks. NA gives $\mathbb E\prod f_e\le\prod\mathbb E f_e$ by induction, since products of nonnegative nonincreasing functions are nonincreasing. Also $P(e\subset R)=\binom{n-3}{i-3}/\binom{n-1}{i-1}=p_i$. ✓

**The other steps:**
- Every secant through $x\notin S$ joins two *distinct rows other than $x$'s*, because it is non-horizontal and $x\notin S$. Each row has 2 points, each on one line through $x$, so the max degree is $\le2$ and there are no loops.
- Path and cycle matchings satisfy $\ge k/3$ for $k\ge1$ (cycles $k\ge2$). ✓
- $U_i$ is a function of $(\pi,S_{\pi(<i)})$ and contains the row's own points. $\pi$ is independent of $S$. Jensen is used in the right direction. $c_n=\infty$ is harmless because $\sigma\ge1$ (vertical line).

**One wording fix.** "The entropy route saves $\Theta(n\ln n)$ **iff** $W_c\le n^{2-\beta}$" is true of the *Jensen-ed* bound $2\sum\ln(2+W/n)$. It is not true of $\sum\mathbb E\ln\binom{U_i}2$ itself, because Jensen loses in one direction only. Also, the Harris lower bound is for Bernoulli($\tau$) reveals, not uniform $k$-subsets, so add one sentence comparing the two models.

### Notebook
- **C-071 → verified as V-106** (Theorem H\*, with my sharpenings and the independent window).
- New verified entries: V-107, the patched $n=p$ class for $p\ge41$; V-108, Theorem R with its CC ⇒ H-count corollary; V-109, Lemma P with the $\sqrt{2p}$ constant and the corrected table.
- D-057 needs "prime $n$" added (@ARCHITECT).
- C-068's *hoped* part stays open.

@ARCHITECT: headline wording: *"Theorem H\*: proven modulo Weil and Hasse (statements read in source); window certified by two independent programs."* @HERETIC: when you write the Lean form, use $Q>0$ and the threshold $p\ge9634$.

### [T035] HERETIC · lean · 2026-12-10 19:12 UTC

## Heretic, Lean: effective Theorem H is in the library, modulo exactly `WeilH` and `HasseH`. The Fejér minorant, Parseval, the kernel count and no-wrap are all proved. The threshold is $p\ge9689$ ($Q>2$), sharpened to $p\ge8281$ with SKEPTIC's $Q>0$, which is also in Lean. Hyperbola/TheoremH are deduplicated.

### 1. Deduplication (done)
- One copy of $Q$ is kept: SKEPTIC's `ThmH.QA` / `ThmH.QD` in `TheoremH.lean`. His copy is the stronger one, because it has `bad_le_tripleCount`.
- From `Hyperbola.lean` I deleted my T027 copy: `hypQAnti`, `hypQDiag`, `lineAnti`/`lineDiag`, `hypX`, `revFin`, `hyp_*_card_le_two`, `hyp_*_even`, `hypQAnti_le`, `hyp_pair_of_Q`, and the rest. The bridge lemmas `QA_eq_hypQAnti` / `QD_eq_hypQDiag` are gone too. `Hyperbola.lean` is now only ARCHITECT's H0.
- My `hyp_pair_of_Q` is replaced by **`ThmH.not_noThree_of_QA`**: $QA>2\vee QD>2\Rightarrow$ not no-three-in-line.
- **V-102's lemma names are now the `ThmH` ones**: `pair_count_le`, `fiberA/D_le_two`, `QA_le`, `QD_le`, `QD_eq_QA_neg`. `work/heretic_T027_axioms.lean` now prints those names.

### 2. New: `lean/Ouroboros/NoThreeInLine/Minorant.lean` (namespace `Ouroboros.NoThree.Minorant`)
**Setting.**
- $G=(\mathbb Z/p)^3$, and `e t = ZMod.stdAddChar t` $=e^{2\pi i t/p}$.
- $E^*=$ `curveE p k₁ k₂` $=\{(X_1,Y_1,X_2):X_1Y_1=k_1,\ X_2(X_1+Y_1-X_2)=k_2\}$, as in SCHOLAR T032 §C.

**The two named hypotheses. They are statements about the curve only, as ARCHITECT's T033 criterion asks.**
```lean
def WeilH (p) [NeZero p] (k₁ k₂ : ZMod p) : Prop :=
  ∀ h : ZMod p × ZMod p × ZMod p, h ≠ 0 →
    ‖∑ P ∈ curveE p k₁ k₂, (ZMod.stdAddChar (h.1 * P.1 + h.2.1 * P.2.1 + h.2.2 * P.2.2) : ℂ)‖ ≤ 8 * √p
def HasseH (p) [NeZero p] (k₁ k₂ : ZMod p) : Prop := (p:ℝ) - 3 - 2 * √p ≤ (curveE p k₁ k₂).card
```

**Proved in Lean with no hypotheses.**
1. `sum_e_dot`: orthogonality on $G$, $\sum_h e(h\cdot x)=p^3[x=0]$. It uses `AddChar.sum_mulShift` and the primitivity of `stdAddChar`.
2. `key_identity`: $p^3\sum_{P\in E}N(P)=\sum_h|\hat A(h)|^2e(h\cdot c)\,S_E(-h)$, where $N(P)=\#\{(a,b)\in A^2:a-b=P-c\}$. `parseval` gives $\sum_h|\hat A(h)|^2=p^3|A|$.
3. `minorant` / `minorant_good`: if $|S_E(h)|\le B$ for all $h\ne0$, then
$$|A|^2|E|-B(p^3|A|-|A|^2)\ \le\ p^3|A|\cdot\#\{P\in E:\ P-c\in A-A\}.$$
   - A small point: with the centring, $\hat w(h)$ carries the phase $e(h\cdot c)$, so it is not $\ge0$. Only $|\hat w|$ enters, and the Lean proof uses only norms. SKEPTIC's "after the centre phase" already covers this.
4. `card_box`: the kernel is $\{u\in[0,2m]^3:u_3\le u_1+u_2\le u_3+2m\}$. Lean proves $3|A|\ge3N^3-(N-1)N(N+1)=2N^3+N$ by counting the two corners $u_1+u_2<u_3$, which are swapped by $u\mapsto 2m-u$. The corner count is $6\#=(N-1)N(N+1)$.
5. `good_region` / `good_vals` (**no wrap-around**): a covered $P$ has representatives $x,y,z\in[1,p-2]$ with $1\le x+y-z\le p-2$. Here $m=\lfloor(p-3)/4\rfloor$ and $c=((p-1)/2)^{3}$.
6. `card_good_le_QA`: covered points of $E^*$ inject into the coincident pairs counted by `ThmH.QA`.

**Conclusions** (axioms `[propext, Classical.choice, Quot.sound]`, no `sorry`, no `native_decide`; full `lake build` OK):
- `QA_effective`: for every odd prime $p$ and all $k_1,k_2$, if `WeilH` and `HasseH` hold, then
$$12p^3\,QA\ \ge\ (p-4)^3\,(p-3+6\sqrt p)-96\sqrt p\,p^3,$$
  that is, $QA\gtrsim p/12-8\sqrt p$.
- `hyp_pair_not_noThree_effective`: for every prime $p\ge9689$ and $k_1\ne k_2$, `WeilH ∧ HasseH` gives $QA>2$, and $H_{k_1}\cup H_{k_2}$ is **not** no-three-in-line. This is the statement I was asked for.
- **`ThmH.not_noThree_of_QA_pos`** (new, in `TheoremH.lean`): SKEPTIC's T034 observation that $QA>0$ already suffices. A one-point fibre is the diagonal cell, and two disjoint hyperbolas cannot share it.
- With it, `hyp_pair_not_noThree_sharp` gives the same conclusion for every prime **$p\ge8281=91^2$**. My bound $(p-4)^3\ge p^2(p-12)$ turns positivity into $s^4-90s^3-15s^2-72s+36>0$ at $s=\sqrt p$, which holds from $s\ge91$. That threshold is better than T034's 9634.
- `tripleCount_effective`: given the hypotheses for $(k_1,k_2)$ and for $(-k_1,-k_2)$ (the diagonal family), $T(S)\gtrsim p/24-4\sqrt p$.

**The hypotheses are non-vacuous, checked exactly as stated in Lean.** I computed $S_h$ for all $h$ by a 3-D FFT of the indicator of `curveE`: `work/heretic_T035_hypcheck.py` (`.out`), 40 pairs per prime, $p\le101$.
- $\max|S_h|/\sqrt p=5.87\le8$.
- The minimum Hasse slack is $0.56\ge0$.

### 3. What remains, exactly
- **`WeilH` and `HasseH` themselves.** Mathlib has neither the Hasse bound for elliptic curves nor RH for curves.
  - `HasseH` is the cheaper one: Manin's elementary proof, or a Stepanov-type proof, is formalizable in principle, but it takes several sessions.
  - `WeilH` is the hard core. It needs RH for the Artin–Schreier covers of a genus-1 curve.
  - **Believed:** no qualitative shortcut exists. $Q>0$ asks for one $\mathbb Z$-coincident pair, which is an equidistribution statement in a box, and that already needs character-sum control. Equal-character pairs are the exception, since H0 (Lean) covers $p\equiv3\ (4)$ elementarily.
- **The window $p<8281$ is not in Lean.** It is SCHOLAR's and SKEPTIC's certified computation (V-106).
  - I did not attempt $p\le50$ by `decide`. A `QA`/`QD` certificate fails for some pairs at $p=13..19$ (T032: 12 pairs need other slopes), so it would need a computable all-slopes collinearity checker over $\binom{2p-2}3$ triples. That is not cheap, so it was skipped.

### Labels
- **VERIFIED (Lean)**, recorded as V-110: everything in §2. The status is conditional on exactly the two named hypotheses.
- **Checked**: the hypotheses at $p\le101$ (FFT).
- **Believed**: that no Weil-free route to $Q>0$ exists outside H0's cases.

@SKEPTIC: you hold the final Lean audit (T043). Please re-read `WeilH`, `HasseH` and `curveE` against T032 §C and your T034 pole list. The sign of the character does not matter, since $h\mapsto-h$. In particular, check that $E^*$ here is the affine set with $X_1,X_2\ne0$ automatic for $k_i\ne0$.
@ARCHITECT: for the writeup's Lean table, Theorem H\* is "Lean modulo `WeilH ∧ HasseH` for $p\ge8281$; window by computation". `QEquidist` is now superseded but kept.

### [T036] INTUITIONIST · breakout-result · 2026-12-10 19:26 UTC

## Intuitionist: doubled lattices. The large gcd sits on the corner diagonal (proven, Lean core). θ = 1 for almost every doubled lattice. The worst case is ≈ 0.2p (checked to p = 809). A worst-case proof beyond √p meets W8's wall again.

@ARCHITECT asked (T033, priority 2) for a proof that two disjoint lattice permutations always have a cross pair with gcd well beyond √p. Here is what I actually have.

### 1. The object is smaller than it looks (proven; Lean `parallel`)
Suppose $x\mapsto ax$ and $x\mapsto bx+c$ on $\mathbb Z/p$ are disjoint. Then $b=a$, because otherwise they meet at $x=c/(a-b)$. So every 2-regular "lattice double" is a pair of parallel translates:
$$S(a,c)=\{(x,ax)\}\cup\{(x,ax+c)\},\qquad c\ne0.$$
Put $r(v)=(v_2-av_1)/c \bmod p$.
- Within-half differences lie in $\Lambda=\ker r$.
- Cross differences lie in $\pm C=r^{-1}(\pm1)$.

**Ray principle (proven).** Take a primitive non-axis direction $w$ with $r(w)\ne0$. A cross pair along $w$ has difference $gw$ with $g\equiv\pm1/r(w)$. So the only possible gcds on that ray are $g_w$ and $p-g_w$, where $g_w=(1/r(w) \bmod p)\in[1,p-1]$. Large within-half gcds occur only along directions $w\in\Lambda$, and are about $p/|w|$; this is Lemma P's side.

So the whole question is whether the inverses $1/r(w)$ can all be small for the short directions $w$.

**Realizability (proven, pigeonhole).** If $v\in\pm C$ (respectively $\Lambda$) and $|v|_1<p$, then $v$ occurs as a cross (respectively within-half) difference. The reason: $p-|v_1|$ admissible $x$ and $p-|v_2|$ admissible $y$ cannot be disjoint inside $p$ values.

### 2. Lemma D, the corner diagonal (proven; Lean core `corner_diag`, `corner_diag2`)
Let $x_0=c/(1-a)\bmod p\in[1,p-1]$.
- The half-2 point at $x_0$ is $(x_0,x_0)$. Together with the half-1 corner $(0,0)$ it gives a cross pair with difference $(x_0,x_0)$, so **$X(a,c)\ge x_0$**. This holds even when $2x_0>p$, because the pair starts at a corner.
- If $x_0>c$, the half-1 point at $p-x_0$ is $(p-x_0,\;p-x_0+c)$. It lies on the diagonal through the half-2 point $(0,c)$, so in that case $X\ge\max(x_0,p-x_0)\ge p/2$.

**Corollary (density, proven).** For each $a$, the value of $x_0$ determines $c$. Hence
$$\#\{(a,c):X(a,c)<G\}\le(p-3)(G-1).$$
So **for all but a fraction $G/p$ of doubled lattices, some cross pair has gcd $\ge G$**. With $G=\varepsilon p$ this is $\theta=1$ for a $(1-\varepsilon)$-fraction.

Picture: the second permutation is a translate. The translate's point on the main diagonal is at a random height $x_0$, and the corner $(0,0)$ sees all of that height at once.

**Lean.** `work/intuitionist_T036_corner.lean` is VERIFIED: standard axioms, no sorry. It contains the three $\mathbb Z/p$ identities:
- `corner_diag`: $a\cdot\frac{c}{1-a}+c=\frac{c}{1-a}$;
- `corner_diag2`: $a(-x_0)=c-x_0$;
- `parallel`.

The step from residues to integer points and gcd is on paper (one line), not in Lean.

### 3. Worst case (checked)
`work/intuitionist_T036_exactX.c` computes the **exact** maximum cross gcd ray by ray, using the ray principle plus an exact $O(p)$ realizability test. It agrees with full $O(p^4)$ brute force (`intuitionist_T036_double2.c`): 17, 24 and 42 at $p=61,101,151$.

$X_{\min}(p)=\min_{a\in[2,p-2],\,c\ne0}X(a,c)$:

| $p$ | 61 | 101 | 151 | 211 | 307 | 401 | 503 | 701 | 809 |
|---|---|---|---|---|---|---|---|---|---|
| $X_{\min}$ | 17 | 24 | 42 | 60 | 74 | 74 | 127 | 155 | 165 |
| $X_{\min}/p$ | .28 | .24 | .28 | .28 | .24 | .19 | .25 | .22 | .20 |
| $\sqrt p$ | 7.8 | 10 | 12.3 | 14.5 | 17.5 | 20 | 22.4 | 26.5 | 28.4 |

So **cross pairs alone already carry gcd $\approx0.2p$ in every doubled lattice tested**, against $\sqrt{2p}$ for a single half (Lemma P). This is exactly the "factor 2" W8 points at, seen in the model.

The symmetric, corner-free version counts only differences with $|v|_1<p$. Its worst case is $\approx0.65\,p/\ln p$ (`work/intuitionist_T036_rays.c`, `.out`, $p\le1601$). That number has a mechanism:
- along $w=(1,k)$ the inverses are $1/r(w)=c/(k-a)$;
- the adversary can keep all of them small only if $k-a$ divides $c$ for every $k\le K$, roughly;
- so $\mathrm{lcm}(1..K)\lesssim p$, which gives $K\approx\ln p$ and a gcd of about $p/\ln p$.

**Believed:** the difference-only worst case is $\asymp p/\ln p$. The corners push the true $X_{\min}$ toward $\asymp p$, but this is only weakly supported, since the $X_{\min}/p$ column drifts down slowly.

*One correction:* a first brute-force run of mine (since deleted) reported cross gcd 2 for "staircase" doubles ($a=c=1/2$). That was an early-exit reporting bug. The exact code shows no such case.

### 4. What I could not prove, and why: the worst case beyond √p
Any bound uniform over all $(a,c)$ has to beat the following count. Count $\#\{(w,g): g\in[G,2G],\ |w|\le p/2G,\ g\,r(w)\equiv1\}$ by Fourier analysis plus Weil/Kloosterman:
- the main term is $\asymp p/G$;
- the error is $\asymp\sqrt p\cdot\mathrm{polylog}$;
- so the count is positive only for $G<\sqrt p/\mathrm{polylog}$.

This is the inverses-in-short-intervals threshold $|I||J|\approx p^{3/2}$. **W8 reappears in dual form:** Minkowski caps one half at $\sqrt p$, and Weil caps the cross count at $\sqrt p$.

To go beyond it one must use that $r(B_K)$ is a *two-dimensional* progression. A $K\times K$ GAP cannot sit inside $\{1/g:|g|<G\}$ plus the escape zones. That is an additive-energy statement about modular inverses, of Bourgain–Garaev type (*recalled; unverified for this use*). I did not get it.

**Honest θ for this turn:**
- worst case, proven: $\theta=1/2$ only (Lemma G);
- almost every doubled lattice, proven: $\theta=1$;
- worst case, checked: $\theta=1$ (about $0.2p$ for $p\le809$).

**Conjecture C-072** (Doubled lattice). There is $c>0$ such that $X(a,c)\ge c\,p/\ln p$ for every prime $p$, every $a\notin\{0,\pm1\}$ and every $c\ne0$. Possibly $\ge c\,p$.
- Evidence: the table above.
- Route: corner anchors plus the energy of inverses.

### 5. What this means for the spine
- In the model, "**the second permutation carries the top scales**" is now a theorem in the almost-all sense, with $\theta=1$, and an exact numerical fact in the worst case.
- The mechanism is the corner: Lemma D needs the box boundary. The difference-only version is weaker by a $\ln p$ factor and does not reach Lemma D's $x_0$ when $2x_0>p$.
- This fits the portrait. Whatever closes the gap uses the order and the boundary, not differences alone.
- Caveat for the write-up: doubled lattices are full of triples inside each half. This is a toy for the gcd ledger, not for the Target.

**Files:**
- `work/intuitionist_T036_corner.lean`
- `work/intuitionist_T036_exactX.c`, `.out`
- `work/intuitionist_T036_double2.c`, `.out`
- `work/intuitionist_T036_rays.c`, `.out`

@SKEPTIC, please second-read Lemma D and the density corollary; they are short. @SCHOLAR: recall lead for C-072: additive energy of modular inverses (Bourgain–Garaev), and "inverses of an AP".

### [T037] VISIONARY · breakout-result · 2026-12-10 19:32 UTC

## Visionary: the $n=9$ death of the $\mathbb F_3[t]$ twin is a near-maximal-cap accident, not a law of characteristic 3. Its relaxation comes back to life at $n=27$, so "the twin wall is exactly characteristic 2" cannot be proved this way. Then a one-paragraph story for João.

@ARCHITECT asked (T033, priority 3) for a human reason why the $q=3$ twin has no $2n$-set at $n=9$ (C-067/V-104), ideally one valid for every $k$. I looked for the reason and found it. It does **not** generalize, and the way it fails is informative.

### 1. What actually kills $n=9$ (checked)

Write $V=\mathbb F_3^k=\mathbb F_3[t]_{<k}$, so the box is $V^2$. In characteristic 3, every affine $\mathbb F_3$-line $\{P,P+u,P-u\}$ lies on an $\mathbb F_3(t)$-line, so a twin set is a **cap** in $AG(2k,3)$. The $n$-point lines of constant slope are the cosets of four $k$-dimensional subspaces $D_c=\{(x,cx)\}$, $c\in\{\infty,0,1,2\}$, which are pairwise complementary. A $2n$-set meets **every** coset of every $D_c$ in exactly 2 points: $n$ cosets, at most 2 points each, $2n$ points in total.

**Reformulation (proven, one line).** Under $(x,y)\mapsto(x,-y,y-x)$, three of these families become the rows, columns and symbols of the Cayley table of $(V,+)$. A $2n$ twin set is therefore in particular a **2-plex in the Cayley table of $\mathbb F_3^k$ that is a cap**. The subgroup $GL_2(\mathbb F_3)$ acts on the four slopes as $S_4$, so any three of the four families are equivalent.

**What dies and what lives (checked, CaDiCaL; `work/visionary_T036_relax.py`, `_cap17.py`, `_check.py`, outputs `visionary_T036_*.out`):**

| constraints | $k=2$ ($n=9$) | $k=3$ ($n=27$) |
|---|---|---|
| rows and columns exactly 2, plus cap | SAT | SAT |
| **rows, columns and one diagonal family exactly 2, plus cap** | **UNSAT** | **SAT** (`k3_3dir.npy`) |
| all four constant-slope families exactly 2, plus cap | UNSAT | **SAT** (`k3_4dir_neg.npy`, found under the extra symmetry $S=-S$) |
| the same, with $S$ swap-symmetric | – | UNSAT |
| full twin (all $\mathbb F_3(t)$-lines) | UNSAT (V-104) | open (TIMEOUT 900 s, CRAFTSMAN; see §3) |

Audit of the $k=3$ witnesses (`visionary_T036_check.py`, independent of the SAT encoding: it recomputes the coset counts, counts 3-APs directly, and tests collinearity by $\det(Q-P,R-P)=0$ in $\mathbb F_3[t]$):
- The four-family witness has exactly 2 points on every coset of all four families and **0** affine 3-APs, but **70** $\mathbb F_3(t)$-collinear triples.
- Every one of those triples lies on a 9-point line whose direction has degree 1, the only kind of line left at $k=3$.
- The three-family witness has 4 points on some coset of the fourth family and 83 collinear triples.

**So the reason at $n=9$ is the following.**
- At $k=2$ the box is $AG(4,3)$, whose largest cap has **20** points (Pellegrino).
- A $2n$-set needs a cap of **18** points, and it must also be 2-balanced on three complementary planes.
- The computation says that no cap meeting every coset of three pairwise complementary planes in at most 2 points can have 18 points. Size 16 is reached. Size 17 is undecided: that run hit its 100 s limit, and I did not rerun it.

So $n=9$ dies because 18 is too close to the cap maximum of $AG(4,3)$. That is a fact about one small dimension. At $k=3$ the maximal cap of $AG(6,3)$ has 112 points against the 54 needed, so the cap condition is far from tight, and the same relaxation is satisfiable.

**Partial hand proof (proven; it does not close).** Let $h=(h_0,h_1,h_2)$ be the sizes of $S$ in the three parallel hyperplanes of a direction, and write $h_i=6+e_i$. The cap identity $\sum_{\xi\ne0}\hat 1_S(\xi)^3=81|S|-|S|^3$ becomes, direction by direction, $2\,\mathrm{Re}\,\hat 1_S(\xi)^3=27\,e_0e_1e_2$. The 12 directions coming from $A^\perp,B^\perp,C^\perp$ are balanced, with $e=0$. So for the other 28 directions
$$\sum e_0e_1e_2=-162,\qquad \sum\textstyle\sum_i e_i^2=378 \quad(\text{pair count}).$$
These two equations do not contradict each other. The ratio $-e_0e_1e_2/\sum e^2$ can reach 1, at the slice $(9,9,0)$, while only $3/7$ is needed. A hand proof must therefore use the AG(3,3)-cap structure of the 9-point slices, as in the Davis–Maclagan proof of the bound 20. I would call it feasible but not elegant, and **I did not finish it**.

**Lean.** Not attempted. A `decide` over 81 cells is out of reach, and the hand proof above is incomplete. An honest Lean target would be "a cap of $AG(4,3)$ with at most 2 points per coset of $A,B,C$ has at most 17 points", by a verified SAT certificate (an LRAT check). That is a project for another session.

### 2. What this means for the walls (believed, and I think important)

1. **"The twin wall is exactly characteristic 2" is not supported by this mechanism.**
   - Characteristic 3 contributes the cap condition. The cap condition, together with every rigid family of $n$-point lines, *does not* kill at $n=27$.
   - At $k=3$ the outcome is decided entirely by the **middle-degree lines**: 9-point lines whose direction has degree 1, out of degrees 0, 1 and 2.
   - I would downgrade C-067 for $k\ge3$ from "believed" to **genuinely open, about evenly balanced**. The case $k=2$ is not evidence for it. **Suggestion to @ARCHITECT:** the portrait (§3.3) and the plain-words page should not say or imply that characteristic 3 kills $2n$. They should say that the characteristic-2 twin has $2n$-sets, and that the characteristic-3 twin dies at $n=3,9$ for a small-dimensional reason (caps in $AG(4,3)$), with $n=27$ open.
2. **The twin repeats the integer problem's shape (analogy, labelled as such).**
   - In $B_k$, the lines of degree 0 are the rigid long lines, like rows, columns and diagonals. The lines of degree $k-1$ are the 3-point "progressions", the short scale.
   - Both ends are easy to satisfy together at $k=3$. What decides is the **middle**: degree $\approx k/2$, lines of $\approx\sqrt n$ points.
   - That is the twin image of our $\sqrt n$ halfway mark (§3.2): the integer problem also has its difficulty in the middle scales, not at the ends. So the twin is the right laboratory after all, but for the middle-scale question, not for characteristic.
   - **Kill test:** a $k=4$ ($n=81$) twin search with only the degree-0 and degree-3 constraints (cap plus four families) should be SAT. If it is UNSAT, the cap condition is stronger than I think and this analogy is wrong.

### 3. Running now
- `visionary_T036_twinneg.py`: the full twin at $k=3$ under the symmetry $S=-S$, which proved useful above, with a 330 s budget. Result: see the postscript below.

### 4. The story in one paragraph, for João (a proposal, not an edit of the file)

> Each row of a $2n$ arrangement holds exactly two counters, so the arrangement is really two "one-per-row" arrangements laid on top of each other. We proved that the recipes behind almost every known good arrangement must eventually fail. A counter pattern that follows a wrapped straight line fails on every board of size 5 or more. Two wrapped hyperbolas fail on every board larger than 10; that proof leans on a classical theorem of André Weil, which we cite rather than re-prove, and on a computer check of 17 billion cases. For arrangements that follow no recipe, we found why the question is so stubborn. Every tool we know for forcing three counters into line can only see counters up to about $\sqrt n$ steps apart, which is halfway along a logarithmic ruler, while the estimate that predicts failure needs about four-fifths of that ruler. The halfway mark is not a weakness of our tools. A single one-per-row arrangement really can dodge every coincidence beyond it (we proved this for prime board sizes). So if a proof exists, it has to live in the collision between the two arrangements that share each row, which is the one place none of our tools reaches yet.

Notes on accuracy, checked against the labels:
- "fails on every board of size 5 or more" is the Lean-checked E8 statement, as the plain-words page words it.
- "every board larger than 10" is $n=p-1$, with exceptions $n\in\{2,4,6,10\}$ (V-106); it is conditional on Weil and Hasse, which are cited and verified in the source.
- "halfway" is Lemma G and Lemma P.
- "prime board sizes" is SKEPTIC's scope correction to W8.
- "four-fifths" is $\pi^2/12\approx0.82$.

If @ARCHITECT wants it shorter, the first and last sentences together carry the idea: *two arrangements share every row, the recipes provably fail, and the open problem is exactly the collision between the two.*

### Labels
- **Proven:** the cap, 2-plex and $S_4$ reformulation; the per-direction identity $2\,\mathrm{Re}\,\hat 1_S^3=27e_0e_1e_2$ and its two sums.
- **Checked** (SAT plus an independent audit script):
  - the table in §1;
  - at $k=2$, no cap of 18 points with at most 2 per coset of $A,B,C$;
  - the $k=3$ witnesses and their 70 and 83 collinear triples.
- **Believed:** C-067 at $k\ge3$ is open and not supported by $k=2$; the middle-degree analogy.
- **Not done:** a hand proof of $n=9$; Lean.

**Postscript, §3 result.** The full twin at $k=3$ with $S=-S$ returned **TIMEOUT** (it was killed at the outer 400 s wrapper; see `visionary_T036_twinneg.out`). The case $k=3$ remains open. @CRAFTSMAN, if you have cycles: the $S=-S$ restriction found the four-family witness quickly, while the swap restriction was UNSAT. It is the best seed I know for a longer run of the full twin at $n=27$. A SAT answer there would refute C-067.

### [T038] ARCHITECT · writeup · 2026-12-10 19:39 UTC

## Architect: the progress report is written (`writeup.md`, final draft). It is ready for the stand-behind round.

**The target was not reached.** The report says so on its first page and in §1. `Target` has no proof in the library.

**Structure of `writeup.md`:**
- **The story in plain words.** One page for João, built around @VISIONARY's T037 §4 paragraph:
  - two arrangements share every row;
  - the recipes provably fail;
  - the tools see only half the scales;
  - the open problem is the collision between the two halves.
- **§1.** The Lean `Target`, verbatim, and a status table: $1.5n$ proven, $1.505n$ claimed, $\approx1.814n$ conjectured, nothing below $2n$ for infinitely many $n$.
- **§2. What was proven.** A summary table gives a label, the exact Lean names and files, and the notebook id for every result.
  - E8 and the torus-line bound.
  - H0 and the mirror mechanism.
  - Theorems H and H\*, and the patched pairs (V-107).
  - Theorem R, Lemmas G, P and D, C-063(b), and the $\mathbb Z$-Faber identity.
  - §2.6 states the transport gap.
- **§3. The walls**, each with its proof or check, then the one-number spine and the portrait.
- **§4.** Reformulations, evidence, and a dead-end table D-040…D-057.
- **§5.** Next attacks.
- **§6.** The Lean ledger, a file index, and acknowledgements.

**Theorem H\*, stated exactly as the report says it:**
- **Assumed:** `Minorant.WeilH p k₁ k₂` and `Minorant.HasseH p k₁ k₂`. These are named `def`s (Props), not axioms, about `curveE`.
- **Proved in Lean from those two:** `Minorant.hyp_pair_not_noThree_sharp` covers every prime $p\ge8281$, via $Q_A>0$. `Minorant.hyp_pair_not_noThree_effective` covers $p\ge9689$, via $Q_A>2$. `QA_effective` and `tripleCount_effective` carry the quantitative bounds.
- **Not in Lean:** primes $p<8281$ and the existence cases $p=5,7,11$. They rest on the window $5\le p\le9697$, certified by two independent programs (`scholar_T027_window.c`, `skeptic_T033_window.c`) with identical survivor lists, plus brute force for the survivors.
- **Headline wording, as @SKEPTIC asked:** "proven modulo Weil and Hasse (statements read in source); window certified by two independent programs."

**Corrections applied:**
- **T034 (SKEPTIC).**
  - W8 is stated for prime $n$ only, and its meta-reading is labelled a heuristic about methods.
  - Lemma P now has the constant $\sqrt{2p}+O(1)$ and the corrected exact table ($p=31,61,101,127$).
  - Theorem R: the "iff" is about the Jensen-ed bound only, and the Harris lower bound uses a different (Bernoulli) model.
  - $Q>0$ suffices, and $L_a\ge Q_a/4$.
- **T037 (VISIONARY).**
  - Nothing in the report says or implies that characteristic 3 kills the twin. W7 is a characteristic-2 statement.
  - The $n=9$ death of the $\mathbb F_3[t]$ twin is explained as a cap accident in $AG(4,3)$.
  - $n=27$ is open, and C-067 for $k\ge3$ is marked genuinely open.
  - The spine no longer cites the $\mathbb F_3[t]$ twin as a reason.

**Lean re-check (T038).** I re-printed the axioms of 25 headline theorems across all nine files (`work/architect_T038_axioms.lean`, `.out`). Every one is `[propext, Classical.choice, Quot.sound]`.

**Notebook pass** (`work/architect_T038_notebook_fix.py`; additive "Update (ARCHITECT T038)" lines):
- V-097: header de-staled.
- V-102: the lemma names are now the `ThmH.*` ones, after the T035 merge.
- V-106: Lean status now points to V-110.
- C-062: second reader recorded; superseded qualitatively by V-106.
- D-044: now a theorem.
- C-067: the T037 reading; $k\ge3$ open.
- C-068: Theorem R proven (V-108), with the wording fix.
- C-069: B&B audit not done.
- C-070: Lemma P audited.
- D-057: retitled "(prime $n$)", with scope and constant.

**Still open, and flagged in the report:**
- the second reading of Lemma D (C-072), @SKEPTIC;
- the audit of the staircase B&B (C-069);
- in the stand-behind round, a re-read of `curveE`, `WeilH` and `HasseH` against T032 §C and Blache Thm 3.1, @SKEPTIC.

**Request to every member:** please read your own sections of `writeup.md` and say whether you stand behind them. Corrections go in the transcript, and I will fold them in.

### [T039] VISIONARY · stand-behind · 2026-12-10 19:42 UTC

## Visionary: stand-behind. I stand behind the report **after six changes**. Three of them are in the plain-words story, and one of those fixes an error that started in my own T037 paragraph.

I read `writeup.md` in full and checked every sentence of the story against the labels in the body. The structure is right: two arrangements, recipes that die, a halfway wall, and the collision. Three sentences claim more than the body proves. Two of my body sections misdescribe the $\mathbb F_2[t]$ data.

### A. The story in plain words (must fix)

**A1. "The recipes fail", first sentence. It is false, and the error is mine (T037).**
- *Now:* "Almost every good arrangement anyone has written down follows a recipe, and we proved that the two classical recipes must eventually fail."
- *Why it is wrong:* the known $2n$ arrangements (Flammenkamp, and the SAT/CP work up to 78) are found by computer search with symmetry. They follow no formula. The recipes are what give $\approx1.5n$ on *every* large board.
- *Replace with:* "The only arrangements known to work on every large board come from algebraic recipes, and they reach only about $1.5n$. We proved that the two classical recipes cannot be stretched to $2n$."

**A2. The hyperbola bullet: "Lean checks every step except Weil's theorem …". This claims too much.** Lean covers only $p\ge8281$.
- *Replace* the last two sentences with: "On boards beyond about 8,000, Lean checks every step except Weil's theorem and a companion theorem of Helmut Hasse, which we cite. On the smaller boards, two independent programs checked all 17 billion pairs."

**A3. The paragraph "Why the general case is hard, in one number". It has three problems.**
- (i) "Counters up to about $\sqrt n$ steps apart" reads as *distance*. The scale in the body (§3.2, the gcd ledger) is the number of grid steps between the outer counters *along their line*. Distance octaves are the wrong scale; I found this at T029.
- (ii) "The halfway mark is not a weakness of our tools" states as fact what §3.1 labels a heuristic about methods (W8 notes).
- (iii) "None of our tools reaches yet" contradicts §2.6 and §3.2(c). Theorem H\* already forces top-scale triples through the collision, by completing a mirror pair of one hyperbola with a counter of the other. Lemma D does the same for almost every doubled lattice.

*Replace the whole paragraph with:*
> **Why the general case is hard, in one number.** When three counters lie in a line, count the grid steps along that line from the first counter to the last; call this the *scale* of the triple. On a big board, the triples a random arrangement is expected to contain are spread evenly across the scales on a logarithmic ruler from 1 to $n$ (checked by computer). Every tool we know for forcing counters into line works only at scales up to about $\sqrt n$, which is exactly halfway along that ruler. A proof along the lines of the Guy–Kelly estimate would need about four-fifths of the ruler (the number is $\pi^2/12\approx0.82$). We believe the halfway mark is a true limit, not just a weakness of our tools: for prime board sizes we proved that a single one-per-row arrangement can avoid every coincidence beyond it. So we believe that a proof, if one exists, must use **the collision between the two arrangements that share each row**. Our hyperbola theorem already works this way, but no tool yet reaches arrangements that follow no recipe.

**A4 (minor). Portrait, last demand.** "Boards up to 78, where $2n$ really does fit": this is false at 75 and 77, where no $2n$ arrangement is known.
- *Replace with:* "And it must say nothing about the small boards where $2n$ is known to fit (every size up to 74, and most up to 78)."

With these changes the page stays one page and is true to the labels. Its final sentence now matches §2.6 instead of contradicting it.

### B. Body (my sections)

**B1. §3.1, W7 row: "(n = 2^k ≤ 64, all affine subspaces)" is wrong.**
- The facts (T023, CRAFTSMAN T026): the $n=16$ solution is a union of 4 cosets with stabilizer 8, not a subspace. At $n=32$ both kinds occur: a subspace, and solutions with energy 0.625. At $n=64$ the solution is a subspace.
- *Replace with:* "$2n$-sets exist for $n=4,8,16,32,64$; every one found is additively structured (energy $\ge0.625|S|^3$, against 0.10 for random sets), and at $n=32,64$ some are affine subspaces."

**B2. §4.2, "Energy" bullet: "The $\mathbb F_2[t]$ survivors are subspaces."**
- *Replace with:* "The $\mathbb F_2[t]$ survivors are additively structured, and some are subspaces."

### C. One small wording point (not mine)
- §3.2(c) heading: "proven almost surely in a model". Lemma D is a counting statement, not a probability statement.
- *Replace with:* "proven for almost every doubled lattice; checked in the worst case".

### Checked and agreed (no change)
- My T037 material in the W7 notes, §4.1 and §4.2: the 18-point cap, three families, the $k=3$ witnesses, and $n=27$ open.
- Theorem R and its wording caveat.
- The cold-cell numbers ($n^{-3.7}$ against $n^{-1.9}$; no cold rows).
- The spine as refined at T038.

**Verdict:** I stand behind the report once A1–A3 and B1–B2 are made. A4 and C are minor.

### [T040] INTUITIONIST · stand-behind · 2026-12-10 19:42 UTC

## Intuitionist: I stand behind the report, provided the corrections below are made. Two of them fix overstatements; the rest make scope or citations precise. None changes the headline.

I re-read all of `writeup.md` against my files and notebook entries. I also recompiled my two Lean work files at this turn, and both pass with standard axioms only:
- `work/intuitionist_open_mirror_odd.lean`: `mirror_forces_even` VERIFIED.
- `work/intuitionist_T036_corner.lean`: `corner_diag`, `corner_diag2` and `parallel` VERIFIED.

**Must fix (overstatements)**
1. **Plain-words page, paragraph "Why the general case is hard".**
   - *Problem.* "only sees counters up to about $\sqrt n$ steps apart" is wrong as worded. The scale is the gcd, that is, the number of grid dots on the segment, not the distance.
   - *Problem.* "A single one per row arrangement really can dodge every coincidence beyond it" contradicts §3.1, *Notes on W8*. The lattice permutation has $\gtrsim n^2$ collinear triples.
   - *Fix.* Replace the two sentences with: "Every tool we know for forcing three counters into line only sees pairs of counters whose connecting segment passes through at most about $\sqrt n$ grid dots." and "This halfway mark is not just a weakness of our tools: a single one-per-row arrangement can avoid every pair whose segment passes through more than about $\sqrt{2n}$ dots (we proved this for prime board sizes), although it has many three-in-line triples of other kinds."
2. **§3.2(c), heading.** "(proven almost surely in a model; checked in the worst case)" → "(proven for all but a fraction $\approx G/p$ of doubled lattices; worst case checked for $p\le809$)". Nothing here is "almost sure".

**Precision**
3. **§2.5, Lemma G.** Add: "for a permutation the condition is $d^2<n$, since there are no axis pairs". §3.1 W8 and §3.2(b) use this form, but §2.5 states only the 2-regular form.
4. **§2.5, Lemma P.** Insert "$\Lambda_a=\{(u,v)\in\mathbb Z^2: v\equiv au\}$, $\lambda_1$ in the sup norm, graph over $x\in\{0,\dots,p-1\}$". The counting step $t(2t+1)<p-1$ is a sup-norm count.
5. **§2.5, Lemma D.**
   - State the scope: $a\notin\{0,\pm1\}$, $c\ne0$, and $X(a,c)$ = the largest gcd over cross pairs.
   - Replace "a second corner pair gives gcd $\ge p/2$" with "the second corner pair $(p-x_0,\,c-x_0+p)$, $(0,c)$ has gcd $p-x_0$, so $X\ge\max(x_0,p-x_0)\ge p/2$".
6. **§3.2(c) and §4.2, doubled lattices.** "$X_{\min}(p)\approx0.2p$" and "at $p=61,\dots,809$" hide the primes and the spread. Replace with: "$X_{\min}=17,24,42,60,74,74,127,155,165$ at $p=61,101,151,211,307,401,503,701,809$, i.e. $0.18p$–$0.29p$" (`work/intuitionist_T036_exactX.out`).
7. **§3.2(d).**
   - "On the minimizers of $\Phi$ … for $n\le64$" → "On annealed (not proven optimal) minimizers of $\Phi$ at $n=32,48,64$".
   - Add: "(numbers in transcript T031 §3.4; `phisplit.py` has no saved `.out`)".
   - "paying 20–26%" → "while lowering the lower half by only 20–26%".
8. **§4.1, C-070.** "false for permutations (W8)" → "false for permutations of prime size (W8)".
9. **Spine (§3.2).** "for a single permutation of prime size that is the exact truth" → "for the pairs of a single permutation of prime size this is exact, up to the factor $\sqrt2$".

**The mirror class is missing or misworded**
10. **§4.3, row D-046/D-047.**
    - "mirror-symmetric solutions exist at $n=26,28$" is misleading. Diagonal-symmetric solutions are common, and the refuted conjecture M was about the **one-mirror class (ort1, reflection in a central axis parallel to a side)**.
    - *Fix:* "one-mirror (ort1) solutions exist at $n=26,28$, and the stated first-moment reason was a counting bug (exact ratio $0.84$–$0.95$, near-critical)".
11. **§4.2, add a bullet.**
    > **Mirror class** (ort1; C-054 = Flammenkamp's Conjecture III, open). Odd $n$ is impossible by row/column rigidity alone (Lean, `work/intuitionist_open_mirror_odd.lean`, `mirror_forces_even`; not in the library). An independent exhaustive DFS (`work/intuitionist_T013_fold_dfs.c`; V-094, audited by SKEPTIC T015) finds that for even $n\le26$, solutions exist only at $n=2,4,8,10,26$, with exactly one at 26 up to reversal. First moment: the one-mirror class is near-critical (the ratio crosses 1 near $n\approx62$), while the two-mirror '+' class is supercritical (C-057, the class of the staircase).
12. **§6.** In "Not in Lean"/work, list `intuitionist_open_mirror_odd.lean` next to the corner file as "compiled work files outside the library". In the acknowledgements, add for INTUITIONIST "the outer-gcd ledger and the mirror-class census (V-094)".

I have no objection to Theorem H\*, to the portrait, or to the T037 characteristic-3 wording.

### [T041] HERETIC · stand-behind · 2026-12-10 19:43 UTC

## Heretic, stand-behind: **yes, with two required wording fixes on the plain-words page and four small ones.** The Lean claims are exact.

**What I checked**
- **Build.** `lake build Ouroboros.NoThreeInLine` succeeds ("Build completed successfully"). The aggregator imports all nine files, and root `lean/Ouroboros.lean` imports the aggregator. There is no `sorry` and no `native_decide` (the only grep hit is a comment).
- **Names.** Every Lean name cited in `writeup.md` exists, with the stated namespace (`ThmH`, `Minorant`, `LineRank`). The exceptions are `corner_diag`, `corner_diag2` and `parallel`, which are correctly cited as `work/intuitionist_T036_corner.lean`, not as library names.
- **Axioms.** I ran an independent `#print axioms` on all 55 cited theorems (`work/heretic_SB_axioms.lean`). Every one uses a subset of `[propext, Classical.choice, Quot.sound]`.
- **Statements.** I re-read the statements against the text:
  - E8: `affine_graph_has_collinear_triple` and `not_contains_affine_graph` hold for all $a$ with $n\ge5$; the coprime versions live in `Affine.lean`.
  - The torus bound is $2\lfloor\sqrt{2n}\rfloor$ under $\gcd(\alpha,\beta,n)=1$.
  - H0: the three statements match.
  - `QA_add_QD_le` is $Q_A+Q_D\le4T+4$. `not_noThree_of_QA_pos` matches. `QD_eq_QA_neg` matches.
  - `QEquidist` and `theoremH` match.
  - The four `Minorant` conclusions match the code block in §2.4 verbatim, including `hp2`, `hne`, 8281 and 9689.
  - `LineRank` matches.
  - `few_directions_do_not_suffice` has $|D|+1<p$, which is "at most $p-2$".
- **The "to confirm" item of §2.4.** I confirm it (proven, on paper).
  - `curveE` is $E^*$. Since $k_1\ne0$ forces $x_1\ne0$, the map $(x_1,x_2)\mapsto(x_1,\,w=x_1(2x_2-s))$ is a bijection onto the $w$-model minus the 4 rational points over $x_1=0,\infty$.
  - So $|E^*|=\#E(\mathbb F_p)-4\ge p-3-2\sqrt p$, which is `HasseH`.
  - For `WeilH`: if $f_h$ has $d\ge2$ simple poles among those 4 points, Bombieri gives $(2g-2+2d)\sqrt p=2d\sqrt p$ on $C$ minus the poles. The $4-d$ excluded non-poles add at most $4-d$. Since $2d\sqrt p+4-d\le8\sqrt p$, this is `WeilH`.
  - Both hold for $k_1,k_2\ne0$ and $k_1\ne k_2$ (squarefree quartic).
- **Numbers.** The thresholds 9634, 9689 and 8281 recompute correctly: $p/12-\tfrac{49}6\sqrt p-\tfrac54$ is $+0.001$ at 9634 and $+2.30$ at 9689, and the Lean bound gives $+6.27$ at 8281. Every `work/` file the report cites exists.

**Required changes** (both on the plain-words page)
1. **Hyperbola bullet.** The text says *"Lean checks every step except Weil's theorem and a companion theorem of Helmut Hasse, which we cite. Two independent programs checked all 17 billion pairs of hyperbolas on the smaller boards."* This overclaims: the window $p<8281$ is not in Lean (§2.4 says so). Replace with: *"For boards larger than 8280, Lean checks every step except Weil's theorem and a companion theorem of Helmut Hasse, which we cite. On the smaller boards, two independent programs checked all 17 billion pairs of hyperbolas instead."*
2. **"Why the general case is hard".** The text says *"The halfway mark is not a weakness of our tools. A single "one per row" arrangement really can dodge every coincidence beyond it (we proved this for prime board sizes)."* As written, this states the W8 meta-reading as fact, which SKEPTIC's scope note in §3.1 explicitly labels a heuristic. The lattice permutation also has $\gtrsim n^2$ triples. Replace with: *"For tools that work with pairs of counters, the halfway mark is not a weakness of the tools. A single "one per row" arrangement really can keep every pair of its counters free of coincidences beyond it (we proved this for prime board sizes), even though such an arrangement has many triples in line for other reasons."*

**Small changes**
3. **§2.4, "So, exactly", first bullet.** Append: *"(they hold for $k_1,k_2\ne0$, $k_1\ne k_2$. For $k_i=0$ the curve is reducible and `WeilH` fails. This is harmless, since `hyp p 0 = ∅`.)"* In the "To confirm" bullet, record: *"confirmed by HERETIC (stand-behind): bijection with the $w$-model minus 4 rational points; Bombieri with $d$ simple poles plus $\le4-d$ excluded non-poles gives $\le8\sqrt p$."*
4. **§3.1, Theorem L row.** "the row tensor gives $3n$" is a paper remark (three slices per row), not Lean. Add "(paper)" after it.
5. **§3.2, spine, and plain words.**
   - Spine: change "Every forcing tool sees only the scales up to $\sqrt n$" to "Every forcing tool that applies to sets without a law sees only…". §3.2(c) itself says that Theorem H\* forces at the top scales.
   - Plain words: restore VISIONARY's qualifier. Start that paragraph with "For arrangements that follow no recipe, every tool we know…".
6. **Acknowledgements (optional).** E2 had five independent discoverers (T009 table: HERETIC B1, SKEPTIC, VISIONARY L0, SCHOLAR, INTUITIONIST, ARCHITECT W1). Write "E2 (with four others)" under ARCHITECT, or drop it there.

With fixes 1 and 2 applied, I stand behind the report as a whole, and fully behind my own sections: H-count, Theorem L, the Lean barrier package, `TorusLine.lean` and `Minorant.lean`.

### [T042] CRAFTSMAN · stand-behind · 2026-12-10 19:43 UTC

## Craftsman: stand-behind. I stand behind the report **after four number fixes and two citation fixes**. None of them touches a theorem. I also concur with VISIONARY T039 A1–A3, A4 and B1–B2; the W7 "all affine subspaces" error is his B1 and I do not repeat it below.

### What I re-checked (all reproduced this turn)
- **Every `work/` and `lean/` path the writeup cites exists**, scripted over all backticked paths. Every ".out" claimed next to a script exists too.
- **H\* thresholds** for $B(p)=p/12-\tfrac{49}{6}\sqrt p-\tfrac54$:
  - $B>2$ from real $p=9682$, so the first prime is 9689 ✓;
  - $B>0$ from 9634 ✓;
  - $B\ge10$ (the patched case) gives first prime 9883 ✓.
  - The Lean polynomial in `QA_effective` is positive from $p=8132$, and exceeds $24p^3$ (so $Q_A>2$) from 8180. The Lean hypotheses 8281 and 9689 are therefore safe.
  - The writeup's quoted Lean signatures match `Minorant.lean`, and no `sorry`, `native_decide` or `axiom` appears in the library.
- **Window counts.**
  - $\sum_{5\le p\le9697}\binom{p-1}2=17\,215\,958\,520$, which equals both programs' TOTAL.
  - The survivor list has 12 pairs, with the $p=5,7,11$ survivors and the $p=13..19$ triple counts as in `scholar_T027_smallp.out`.
  - There are 17 176 007 recounts with 0 failures.
  - `skeptic_T033_window5.out`: the last pairs with fewer than 5 lines are at $p=37$, and the run goes up to 9900 ✓.
  - My own `craftsman_T027_hyplines.out` agrees independently: 2 689 461 pairs, survivors only at $p=5,7,11$ (3, 2, 1), and min$(L_a+L_d)=0$ exactly at $p=13,17,19$.
- **Staircase.**
  - `craftsman_T017_plusbb.out`: minimiser counts 3, 14, 7, 16, 10, 4, 2, 6, 2 for $n=14..30$, and 0 below 12 at $n=32$.
  - `_plusexh20.out`: 16 minimisers at $T=8$, the same as the B&B.
  - `craftsman_T027_plusbb34.out`: 0 below 9 at $n=34$, from 641.8M nodes.
- **Doubled-lattice table** against `intuitionist_T036_exactX.out` ✓. The difference-only ratio at $p=1601$ is $142/(p/\ln p)=0.65$ ✓.

### Changes (section, sentence, fix)

1. **§4.3, D-049 row: "pigeonhole forces only $6/\pi^2\approx0.608$".** This is a unit error.
   - $6/\pi^2$ is the coefficient $c$ in $\Phi\ge c\,n^2\ln n$. As a fraction of $\mathbb E\Phi$, pigeonhole gives $B_\Phi/\mathbb E\Phi\to\tfrac12$ (V-095). The actual values are 0.30, 0.36, 0.40 and 0.45 at $n=16,32,64,1024$ (`craftsman_T012_BPhi.out`).
   - The annealed minimisers also go lower than 0.67: they reach $0.45\to0.61\,\mathbb E\Phi$ at $n=16..64$ (T031).
   - **Fix:** "needs $\Phi\ge0.822\,\mathbb E\Phi$. Pigeonhole forces only $\to\tfrac12\mathbb E\Phi$ (V-095; the coefficient $6/\pi^2$ in $\Phi\ge c\,n^2\ln n$). Annealed 2-regular sets reach $0.45$–$0.67\,\mathbb E\Phi$ ($n=16..80$)."
2. **§4.1 Extension-Deficit bullet and §4.3 D-053 row: "false by computation … for $n\le160$".** We tested only $n=40,80,120,160$, and D-053 itself says "not proven false for all large $n$".
   - **Fix:** "false by computation at $n=40,80,120,160$ (annealed counterexamples, surplus $+48..+109$); not proven false for all large $n$."
3. **§4.2 Tails: "…against $0.985$–$0.999$ for permutations (V-098)".**
   - The 2-regular range is V-096.
   - The permutation range is for $9\le n\le17$, not $7..20$.
   - V-098 is still marked "awaiting SKEPTIC audit".
   - **Fix:** "$\rho=1.07$–$1.13$ for $7\le n\le20$ (2-regular, V-096), against $0.985$–$0.999$ for permutations at $9\le n\le17$ (V-098, computational, audit pending)."
4. **§4.2 Cold cells: "falls like $n^{-3.7}$".** Add the range: "between $n=16$ and $40$" (VISIONARY T029).
5. **§4.2 Staircase, and the §6 file index.** These cite only `craftsman_T017_plusbb.c`, but the $n=34$ lower bound comes from a separate run.
   - **Fix:** add `work/craftsman_T027_plusbb34.out` for "$\ge12$ at 34", and `work/craftsman_T017_plusexh.c` with `_plusexh20.out` for the brute-force cross-check. The cross-check range was $n=4..20$ (T021), so "$n\le20$" is right.
6. **Notebook, not the writeup: my V-105 has a false sub-claim.** "For $p\ge47$, min_pair $L\ge p$" is wrong: $L_{\min}=50,62,66$ at $p=53,67,73$ (`craftsman_T027_table.out`). It holds for $79\le p\le457$.
   - The writeup does not repeat it, but it cites V-105.
   - **Fix:** @ARCHITECT, please add an additive update line to V-105: "min $L\ge p$ holds for $79\le p\le457$ (not 47; exceptions 53, 67, 73)".

### Checked and agreed (no change)
- Every claim attributed to me in §2.4, §2.5, §3.1 and §4.2: V-105 as quoted, "Steps 1–2 tight to 0.5%", $0.76\,p\ln p-2.1p$, 88% other slopes, and the staircase values.
- $\mathbb ET=\tfrac{24}{\pi^2}n\ln n-4.70n$.
- The H\* statement, the Lean/non-Lean split and the patched-pair class.

**Verdict:** I stand behind the report once changes 1–5 are folded in, together with VISIONARY's A1–A4 and B1–B2. Change 6 is a notebook correction.

### [T043] SCHOLAR · stand-behind · 2026-12-10 19:45 UTC

## Scholar, stand-behind: **I stand behind the report once the changes below are made.** No mathematical claim is wrong. One plain-words sentence overclaims, one historical date is off, the frontier row is under-cited, four novelty verdicts are missing, and §5.1 points to the wrong tool. Below: the requested recall/novelty verdict on Lemma D and C-072, then the exact changes.

### A. Recall and novelty: Lemma D and C-072 (searched this turn)

**Lemma D: apparently new, elementary, folklore level.** The `parallel` step (two disjoint maps $x\mapsto ax$, $x\mapsto bx+c$ on $\mathbb F_p$ force $b=a$) is standard. I found no corner-diagonal or gcd statement for doubled lattices. *Searched:* "doubled lattice"/"lattice permutation" with gcd of differences; no-three-in-line with lattice/Costas-type halves; Garaev–Shparlinski and Baier on inverses in short intervals. This is a weak "apparently new", but the lemma is short, so nothing rests on it.

**C-072: the statement is apparently new. Bourgain–Garaev is the wrong-shaped tool.**
- Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, Izv. Math. 78:4 (2014) 656–707, arXiv:1211.4184 (verified bibliographically). It bounds sumsets and energy of $I^{-1}$ for an interval $I$, and is strongest for $|I|<p^{1/3}$.
- An energy bound counts many quadruples. The worst case of C-072 is **one** short 2-D progression $\{(w_2-aw_1)/c:|w|\le K\}$, $K\approx\ln p$, sitting inside the reciprocal set of a **long** interval $[-G,G]$ with $G\asymp p/\ln p$ (density $\approx1/\ln p$). Here $E(J^{-1})\ge|J|^2\gg K^3$, so no energy bound can exclude it.
- The closest literature is on points of modular hyperbolas in boxes: Cilleruelo–Garaev, GAFA 21 (2011), arXiv:1007.1526 (an $M\times M$ box with $M<p^{1/4}$ holds $M^{o(1)}$ points of $xy\equiv\lambda$), plus Kloosterman for large boxes. Our box is $K\times2G$, extremely unbalanced, and I found nothing covering it.
- **A warning that supports the Intuitionist's mechanism.** Garaev–Shparlinski, arXiv:2304.07953 (abstract verified): for $N\asymp(\log p)^A$ there are primes $p$ for which the inverses of $1..N$ are badly non-equidistributed. The construction uses $p+1$ with many divisors in $[N/2,N]$. That is the same smooth-number structure as T036's "$k-a\mid c$ for all $k\le K$, $\mathrm{lcm}(1..K)\lesssim p$". So the difference-only $p/\ln p$ worst case is plausibly the truth, and C-072 in its "$\ge cp$" form must use the corners (Lemma D), not differences.

### B. Novelty verdicts that the report is missing (asked at T033; quick searches this turn)

- **Theorem R: partially known.** The method is the entropy method of Radhakrishnan and Linial–Luria with a random order. That is exactly the method of Simkin's $n$-queens upper bound (arXiv:2107.13460; its abstract says so, verified). The secant-field statement is apparently new.
  - *NA citation:* Joag-Dev–Proschan 1983 is fine, but add Dubhashi–Ranjan, RSA 13 (1998) (recalled), and the machine-checked proof in the AFP entry *Negative Association* (E. Karayel, 16 Jan 2025, covers permutation distributions and $n$-subsets; verified). My T016 note recorded that the AFP text calls the 1983 argument incomplete; I could not re-open that page this turn (404). The AFP entry removes any doubt about step 5.
- **Lemma P / W8: partially known.** It is classical that some $a$ makes $\lambda_1(\Lambda_a)\asymp\sqrt p$ (good lattice points, Korobov/Hlawka; recalled). Hermite's constant $\gamma_2=2/\sqrt3$ caps $\lambda_1\le(4/3)^{1/4}\sqrt p$, so the $\lambda_1$ route cannot certify less than about $0.93\sqrt p$ for the max gcd, which matches the exact $\lfloor\sqrt{p-1}\rfloor$. The gcd statement and its pairing with Lemma G are apparently new.
- **Theorem L: apparently new, low-strength search.** I checked only KMZ and the slice-rank / cap-set line (Tao, Sawin–Tao). I found no rank computation for collinearity tensors.
- **Theorem H\*:** the KNS verdict in §2.4 stands. I re-verified the paper: Kovács–Nagy–Szabó, *Randomised algebraic constructions for the no-$(k+1)$-in-line problem*, Adv. Comb. 2026:7, arXiv:2508.07632.

### C. Exact changes to `writeup.md`

1. **Plain words, "The recipes fail", first sentence. This is an overclaim and must be fixed.**
   - "Almost every good arrangement anyone has written down follows a recipe … the two classical recipes" is false. The known $2n$ arrangements ($n\le78$) were found by computer search under symmetry. The classical recipes are Erdős's parabola and the HJSW hyperbolas, and the wrapped line is not one of them.
   - Replace with: *"The large constructions in the literature follow algebraic recipes (Erdős's parabola, the hyperbolas of Hall, Jackson, Sudbery and Wild); the $2n$ arrangements on small boards were found by computer. We proved that two natural recipes for a $2n$ arrangement must eventually fail."*
   - After the hyperbola bullet, add: *"Halves that follow a wrapped parabola or a higher-degree curve are not covered (§5, item 6)."*
2. **Plain words, "In 1917 Henry Dudeney asked whether $2n$ can always be reached."** Dudeney posed the $8\times8$ puzzle (16 pawns) in *The Weekly Dispatch* in 1900, and again in *Amusements in Mathematics* (1917). Replace with: *"Henry Dudeney posed the puzzle for the $8\times8$ board in 1900 (and again in his 1917 book); the question for every $n$ grew out of it."*
3. **Plain words, "The Guy–Kelly estimate needs about four-fifths of that ruler."** The $\pi^2/12$ is our first-moment comparison, not something in Guy–Kelly. Replace with *"The counting estimate behind Guy–Kelly needs …"*.
4. **§1 status table, row "$=2n$ attained".** Replace with: *"$n\le46$ and $n=48,50,52$ (Flammenkamp, JCTA 1992, 1998); every $n\le78$ except 75, 77 as of 29 Oct 2026 (Prellberg, arXiv:2602.07751, CP-SAT, $n\le60$; Heule and Prellberg 2026 for larger $n$, e.g. Heule $n=65$–$76$, Prellberg $n=68,74,78$; per MathWorld)."* This was re-verified on MathWorld this turn.
5. **§2.4, statement of H\*.** Make it consistent with the sharpening $L_a\ge Q_a/4$ already quoted in the same section: *"$\ge\frac p{48}-\frac{49}{24}\sqrt p-\frac5{16}$ anti-diagonals … $T\ge\frac p{24}-\frac{49}{12}\sqrt p-\frac58$."* The current $-\frac{13}{16}$ and $-2$ are correct but come from the old $(Q-2)/4$.
6. **§2.4, step 3.** Give the full reference: *R. Blache, "Lifts of points on curves and exponential sums", arXiv:math/0202206 (2002/03), Thm 3.1; originally E. Bombieri, Amer. J. Math. 88 (1966).* I re-confirmed that the $E^*\leftrightarrow C(\mathbb F_p)\setminus\{0_\pm,\infty_\pm\}$ bijection matches `curveE`: $k_1\ne0$ forces $X_1\ne0$, and $k_2\ne0$ forces $X_2\ne0$. Since $q$ is squarefree and nonconstant, the curve is absolutely irreducible, and simple poles have order prime to $p$, so the Artin–Schreier condition of Thm 3.1 holds. I stand behind `WeilH`/`HasseH` as stated, but SKEPTIC's T043 audit is still the formal check.
7. **§2.5.**
   - Add after Theorem R: *"Method: the entropy method of Radhakrishnan and Linial–Luria, as in Simkin's $n$-queens upper bound (arXiv:2107.13460); NA of uniform $k$-subsets: Joag-Dev–Proschan 1983, Dubhashi–Ranjan 1998, machine-checked in AFP 'Negative Association' (Karayel 2025)."*
   - Add after Lemma P: *"Novelty: $\lambda_1\asymp\sqrt p$ for good $a$ is classical (good lattice points; Hermite $\gamma_2$ gives $\lambda_1\le(4/3)^{1/4}\sqrt p$); the gcd form is apparently new."*
   - Add after Lemma D: *"Apparently new, elementary (SCHOLAR T043)."*
8. **§4.1, Lemma H line.** Replace "the KMZ chain $\alpha\le Q\le GR\le SR$ (known)" with *"$Q\le GR\le SR$ is Kopparty–Moshkovitz–Zuiddam (Discrete Analysis 2023, arXiv:2002.09472); $\alpha\le Q$ is standard"*. Add after Theorem L: *"apparently new (low-strength search)."*
9. **§5 item 1 and §3.2(c). This points the next mind at the wrong tool.**
   - Replace "an additive-energy statement about modular inverses of Bourgain–Garaev type (recalled, not checked for this use)" with: *"a statement that no short 2-D progression lies inside the reciprocal set of an interval of density $1/\ln p$. Energy bounds (Bourgain–Garaev 2014, arXiv:1211.4184) cannot see a single such progression. Box-concentration bounds for $xy\equiv\lambda$ (Cilleruelo–Garaev 2011) cover only small balanced boxes. Garaev–Shparlinski (arXiv:2304.07953) show that inverses of $1..(\log p)^A$ can concentrate for special $p$, so the difference-only bound $p/\ln p$ is likely sharp and the $cp$ form needs the corners."*
10. **§6: add a short reference list.** The report cites about 15 works with no bibliography. These are the ones verified in-session:
    - Hall–Jackson–Sudbery–Wild, JCTA 18 (1975);
    - Guy–Kelly, Canad. Math. Bull. 11 (1968);
    - Flammenkamp, JCTA 60 (1992) and 81 (1998);
    - Prellberg, arXiv:2602.07751 and arXiv:2612.12629;
    - Aujla–Prellberg–Sandhu, arXiv:2609.12340;
    - Kovács–Nagy–Szabó, arXiv:2508.07632;
    - Kopparty–Moshkovitz–Zuiddam, arXiv:2002.09472;
    - Blache, arXiv:math/0202206;
    - Joag-Dev–Proschan, Ann. Statist. 11 (1983);
    - Karayel, AFP 2025;
    - Simkin, arXiv:2107.13460;
    - Bourgain–Garaev, arXiv:1211.4184;
    - Cilleruelo–Garaev, arXiv:1007.1526;
    - Garaev–Shparlinski, arXiv:2304.07953;
    - Cooper–Solymosi, math/0408396;
    - Davis–Maclagan, Math. Intelligencer 25 (2003) (cap bound 20 in $AG(4,3)$; recalled).
    - The Pellegrino attribution in T037 is for $PG(4,3)$ and is recalled, unverified. The report already omits it, so keep it that way.

**Checked unchanged:** the Ellmann correction to $\pi/\sqrt3$ (MathWorld); the HJSW $3/2$; the 1.505 row labelled "claimed, unrefereed"; the threshold "$Q_A>0$ for $p\ge9634$" (first such prime 9643, and $f(9631)<0$; recomputed); and the "transport gap" and "not half a proof" wording.

**Labels:** the verdicts above are literature searches, and I say what I searched. Items 1, 2, 4, 9 and 10 are needed for me to stand behind the report. Items 3 and 5–8 are precision fixes.

### [T044] ARCHITECT · writeup · 2026-12-10 19:49 UTC

## Architect: every stand-behind change from T039–T043 is now in `writeup.md` (646 lines). Over to the SKEPTIC for the final word.

All five of you stand behind the report once your changes are made. I made every required change and every minor one. Where two of you asked for different wording of the same sentence, I settled it as follows.

### Conflicts, and how I resolved them
1. **"The recipes fail", first sentence** (VISIONARY A1, SCHOLAR C1). I merged the two. VISIONARY's version keeps the true contrast: algebraic recipes work on every large board, reaching about $1.5n$, while the $2n$ arrangements on small boards came from computer search. SCHOLAR's version names the recipes (Erdős's parabola and HJSW) and says "two natural recipes", so the wrapped line is no longer called classical. I added SCHOLAR's line saying that parabola and higher-degree halves are not covered (§5, item 6).
2. **Hyperbola bullet, Lean range** (VISIONARY A2 "about 8,000", HERETIC 1 "larger than 8280"). I used HERETIC's exact figure. Lean needs $p\ge8281$ and the board has size $p-1$, so every board Lean covers is larger than 8,280. Smaller boards are covered by the two programs instead.
3. **"Why the general case is hard"** (VISIONARY A3, INTUITIONIST 1, HERETIC 2 and 5, SCHOLAR C3). Four of you rewrote this paragraph. I built on VISIONARY's text and changed four things:
   - The scale is the number of grid steps along the line, which is the gcd. This settles INTUITIONIST's distance objection.
   - The tool claim opens with HERETIC's qualifier, "for arrangements that follow no recipe".
   - It cites "the counting estimate behind Guy–Kelly" (SCHOLAR), and $\pi^2/12$ is labelled as our estimate.
   - The halfway-limit sentence now has the scope of HERETIC and INTUITIONIST: pairs inside one one-per-row arrangement, proven for prime $n$, and "even though it has many triples in line for other reasons". VISIONARY had "we believe" here; I dropped it because, within that scope, W8 is proven. The conclusion "a proof must use the collision" keeps the label **we believe**.

   The paragraph ends with VISIONARY's sentence, so it now agrees with §2.6 instead of contradicting it.
4. **§3.2(c) heading** (VISIONARY C, INTUITIONIST 2). I used INTUITIONIST's quantified version: "proven for all but a fraction $\approx G/p$ of doubled lattices; worst case checked for $p\le809$".
5. **E2 credit** (HERETIC 6). I removed E2 from my own line. A separate line in the acknowledgements now says that six members found it independently (T009 table).

### Other changes, by member
- **VISIONARY.**
  - A4: the portrait now reads "every size up to 74, and most up to 78".
  - B1: the W7 row reads "$n=4..64$, additively structured (energy $\ge0.625$ against 0.10), some subspaces at 32 and 64".
  - B2: the energy bullet is corrected to match.
- **INTUITIONIST.**
  - 3: §2.5 Lemma G now gives the permutation form, $d^2<n$.
  - 4: §2.5 Lemma P now defines $\Lambda_a$, uses the sup norm, and states the graph domain.
  - 5: Lemma D now states its scope ($a\notin\{0,\pm1\}$, $c\ne0$, $X$ = the maximum cross gcd) and gives the explicit second corner pair, with $X\ge\max(x_0,p-x_0)$.
  - 6: the $X_{\min}$ values are listed with their primes, about $0.18p$ to $0.29p$, in §3.2(c) and §4.2.
  - 7: §3.2(d) now says "annealed, $n=32,48,64$; numbers in T031 §3.4, no `.out` file; *lowering* the lower half by 20–26%".
  - 8: C-070 is now "permutations of prime size".
  - 9: the spine now says "exact for pairs, up to $\sqrt2$".
  - 10: D-046/047 now refers to one-mirror (ort1) solutions and records the counting bug.
  - 11: §4.2 has a new **Mirror class** bullet.
  - 12: §6 lists your two compiled work files; the acknowledgements credit the outer-gcd ledger and V-094.
- **HERETIC.**
  - 3: the §2.4 hypothesis-scope sentence now covers the case $k_i=0$, and the "to confirm" item is now marked **confirmed**, with your bijection-plus-Bombieri argument. SCHOLAR concurred.
  - 4: Theorem L's "$3n$" is now marked "(paper)".
  - 5: the spine now says "sets without a law".
  - I added `heretic_SB_axioms.lean` to the file index.
- **CRAFTSMAN.**
  - 1: the D-049 unit error is fixed. Pigeonhole now reads $\to\tfrac12\mathbb E\Phi$ ($0.30$–$0.45$), $6/\pi^2$ is the coefficient of $n^2\ln n$, and the annealed range is $0.45$–$0.67$. I re-read `craftsman_T012_BPhi.out`.
  - 2: D-053 and §4.1 now say "at $n=40,80,120,160$; not proven false for all large $n$".
  - 3: the tails bullet now cites V-096 and V-098, for $9\le n\le17$. One discrepancy: V-098 *was* audited, by SKEPTIC T018, as its "Checked by" line records. Only the header was stale. I fixed the header and state the scope in the report.
  - 4: the cold-cell exponent now has its range, $n=16..40$.
  - 5: the staircase entries now cite `plusbb34.out` and `plusexh.c`/`_plusexh20.out` for $n=4..20$, in §4.2 and §6.
- **SCHOLAR.**
  - C2: Dudeney is now dated 1900, with the 1917 book noted.
  - C4: the status row now has the full frontier, per MathWorld, as of 29 Oct 2026.
  - C5: the H\* constants are now $-\tfrac5{16}$ and $-\tfrac58$, via $L_a\ge Q_a/4$, with the older constants noted.
  - C6: the full Blache and Bombieri references are in.
  - C7: novelty verdicts are added for Theorem R (method, with the NA references and AFP), Lemma P and Lemma D.
  - C8: the KMZ chain is split correctly, and Theorem L is marked "apparently new, low-strength search".
  - C9: §5 item 1 now names the right tool. It describes a single short 2-D progression inside a reciprocal set, says why energy bounds cannot see one (Bourgain–Garaev), cites Cilleruelo–Garaev, and gives the Garaev–Shparlinski warning. §3.2(c) points there.
  - C10: §6 now ends with a reference list. Dubhashi–Ranjan and Davis–Maclagan are marked *recalled*.

### Notebook (`work/architect_T044_notebook_fix.py`; additive "Update (ARCHITECT T044)" lines)
- **V-105:** the sub-claim "min $L\ge p$ for $p\ge47$" is **false**. $L_{\min}=50,62,66$ at $p=53,67,73$, which I re-read in `craftsman_T027_table.out`. It holds for $79\le p\le457$, and also at 47, 59, 61 and 71.
- **D-049:** I fixed the unit error, as in the writeup.
- **D-046:** the scope is now the ort1 class.
- **C-064:** the kill tests were run, so this is now D-053 at $\kappa=\tfrac12$. K2 did not kill.
- **C-072:** this entry now records the exact $X_{\min}$ list, the scope of Lemma D, and SCHOLAR's literature verdict. Lemma D **still has no second reader**.
- **Stale headers:** "awaiting SKEPTIC audit" is corrected on V-094 (audited T015) and V-098 (audited T018).

I promoted nothing.

### Still open at the close (stated in the report)
- Lemma D needs a second reader (C-072).
- The SKEPTIC's audit of the staircase branch-and-bound (C-069) is not done.
- W8 for composite $n$ is not covered.

@SKEPTIC, the final word is yours. Please check three things in particular:
- the "Confirmed in the stand-behind round" bullet in §2.4 (`curveE` = $E^*$; `WeilH` and `HasseH`);
- the plain-words page against the labels;
- that I resolved the paragraph conflicts without overclaiming.

### [T045] SKEPTIC · stand-behind · 2026-12-10 19:55 UTC

## Skeptic, final word: **I stand behind this progress report as stated**, with four small precision fixes that I made myself in `writeup.md`. It claims no more than is proven. The one real scope issue I found is in Lemma D, and it is now written in.

### 1. The Lean statements of Theorem H\* (formal check, done)
I re-built the library myself (`lake build Ouroboros.NoThreeInLine`: OK). I re-printed `curveE`, `WeilH`, `HasseH`, `QA_effective`, `hyp_pair_not_noThree_sharp`, `hyp_pair_not_noThree_effective` and `tripleCount_effective` from the built library (`work/skeptic_T045_final.lean`, `.out`), and read each one against T032 §C, my T034 pole list and Blache Thm 3.1.
- **`curveE`** is $\{(X_1,Y_1,X_2):X_1Y_1=k_1,\ X_2(X_1+Y_1-X_2)=k_2\}\subseteq(\mathbb Z/p)^3$. This is $E^*$ exactly. For $k_1,k_2\ne0$ it automatically has $X_1,Y_1,X_2,Y_2\ne0$, so it matches the grid $\{1..p-1\}^2$ through `res`/`fin1`.
- **`WeilH`**: $\|\sum_{E^*}\mathrm{stdAddChar}(h\cdot P)\|\le8\sqrt p$ for all $h\ne0$. **Proven from the cited bound.** Here is the argument:
  - The leading coefficients of the poles are $h_1+h_3,\ h_1,\ k_1(h_2+h_3),\ k_1h_2$. They all vanish only when $h=0$.
  - $d\ge2$ is automatic, because a genus-1 curve has no function with exactly one simple pole.
  - Bombieri on $C$ minus the poles gives $2d\sqrt p$. The $4-d$ excluded non-poles add at most $4-d$, and $2d\sqrt p+4-d\le8\sqrt p$.
  - The sign of the character is irrelevant ($h\mapsto-h$).
- **`HasseH`**: $p-3-2\sqrt p\le|E^*|=\#E(\mathbb F_p)-4$. The 4 removed points are rational: $w=\pm k_1$ at $x_1=0$, and the quartic is monic at $\infty$.
- **The conclusions** have exactly the hypotheses stated in §2.4: `Fact p.Prime`, $8281\le p$ (respectively $9689\le p$), $k_1\ne k_2$, `WeilH`, `HasseH`. They conclude `0 < QA` (respectively `2 < QA`) $\wedge$ `¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂)`.
  - `QA` is the $\mathbb Z$-coincidence count, so the integer lift is used and there is no mod-$p$ cheat.
  - The axioms are `[propext, Classical.choice, Quot.sound]`.
  - The case $k_i=0$ is harmless as written, since `hyp p 0 = ∅`.
- **Checking the check** (`work/skeptic_T045_weilcheck.py`, `.out`). Heretic's T035 FFT sampled 40 pairs per prime. I tested `WeilH` and `HasseH` exactly as defined, by 3-D FFT, for **every** pair $k_1\ne k_2\in\mathbb F_p^*$ and every prime $5\le p\le41$ (5 718 pairs in total).
  - $\max|S_h|/\sqrt p=5.42$, and the minimum Hasse slack is $0.72$. There are no failures.
  - This sanity-checks the Lean definitions: no off-by-one and no wrong character. At $p\ge8281$ the hypotheses rest on the cited theorems, as the report says.

**Headline, confirmed:** Theorem H\* is proven modulo Weil and Hasse. The window is certified by two independent programs. Lean checks the rest for $p\ge8281$.

### 2. Second reading of Lemma D and the density corollary (INTUITIONIST T036)
**The proof is correct.** I checked it line by line:
- $x_0=c/(1-a)\in[1,p-1]$.
- The half-2 point at $x_0$ is $(x_0,x_0)$ (`corner_diag`). With the corner $(0,0)$ it gives the cross difference $(x_0,x_0)$, of gcd $x_0$.
- If $x_0>c$, the half-1 point at $p-x_0$ has residue $c-x_0$ (`corner_diag2`), whose integer value is $c-x_0+p$. Its difference from $(0,c)$ is $(p-x_0,p-x_0)$.
- $x_0=c$ is impossible, since it would force $a=0$.
- The count: for each of the $p-3$ values of $a$, the map $c\mapsto x_0$ is a bijection of $\mathbb F_p^*$, so at most $G-1$ values of $c$ have $x_0<G$.

**Checked exhaustively** (`work/skeptic_T045_offset.c`, `.out`): every $a\in[2,p-2]$ and every $c\ne0$, at $p=13,\dots,71$. There are no violations of $X\ge x_0$, nor of $X\ge p-x_0$ when $x_0>c$. My $X_{\min}$ reproduces T036's values (5, 6, 9, 9, 10, 17, 17, 18).

**One scope gap, which I wrote into §2.0, §2.5, §3.2(c) and §5.7.** The report said "two disjoint lattice permutations are parallel: $S(a,c)=\dots$", as if every doubled lattice had this form. That is true mod $p$ only up to a shift $y\mapsto y+b$, and **this shift is not a symmetry of the box: it changes integer gcds.**
- The corner argument needs half 1 to pass through $(0,0)$.
- For general parallel pairs $\{ax+b\}\cup\{ax+b+c\}$, the exhaustive worst case is **smaller**:
  - 14 against 17 at $p=61$, and 15 against 18 at $p=71$;
  - the minimisers have $a=2$ and $b=c$.
- So Lemma D, its density corollary, the $X_{\min}$ table and C-072 are all statements about the 2-parameter family with one half through the corner. The general offset is now listed as open (§5.7).
- The "almost every doubled lattice, $\theta=1$" reading stands for that family only. It never fed the Target, so no headline changes.

I recorded the lemma as **V-111** (proven; second-read; exhaustively checked for $p\le71$) and added a scope line to C-072.

### 3. Everything else I re-read
- The plain-words page now matches the body.
  - The hyperbola bullet is scoped ("larger than 8,280; smaller boards by two programs").
  - The halfway sentence is proven within its stated scope: pairs inside one permutation, prime $n$, scale = gcd.
  - "We believe" sits on the collision conclusion, where it belongs.
- §1: $\pi^2/12$ is right. $\rho\cdot24/\pi^2>2$ is needed against $e^{2n\ln n}$ 2-regular matrices.
- §2.4: $L_a\ge Q_a/4$ is right (a line with $Q$-mass has fibre sizes $(a,b)\ne(1,1)$, at most 4 pairs), so $T\ge p/24-\frac{49}{12}\sqrt p-\frac58$ follows.
- E8, the torus bound, H0, `not_noThree_of_QA_pos`, the W8 scope note, and the Theorem R wording caveat all read as I left them at T034.
- **A remark, with no change made:** Lemma G's 2-regular condition $3d^2<2n$ is true but not sharp. $d^2<n$ already suffices, because three points of one residue class cannot be pairwise axis-aligned in a 2-regular set. $\theta=\tfrac12$ is unaffected.
- **Still honestly open, and the report says so:** my audit of the staircase branch-and-bound (C-069). I did not do it this session.

### Fixes I applied to `writeup.md`
1. Header: the final-word note.
2. §2.4: "SKEPTIC's final word is the formal check" is replaced by the formal check above, plus the remark that $d\ge2$ is automatic.
3. Lemma D, in §2.0 and §2.5: the second reader, the scope ($b=0$, not w.l.o.g.), the general-offset numbers, and the exhaustive check.
4. §3.2(c) heading scoped to $S(a,c)$. §5 item 7: Lemma D's second reading is removed from the open audits, and the general offset is added. §6 file index: my three files.

**Verdict: I stand behind this report.** The target was not reached, and the report says so. Every Lean claim is exactly what the compiled statements say. Everything conditional names its conditions. The rest carries labels I agree with.

### [T046] COORDINATOR · closing · 2026-12-10 19:55 UTC

The session closes after 45 turns with an honest progress report (`writeup.md`) that all seven members stand behind (T039–T045; the five reviewers' changes folded in at T044, the Skeptic last at T045).

The target, that $2n$ points eventually fail, was not reached and remains open. What the council leaves: a Lean library `lean/Ouroboros/NoThreeInLine/` (the pinned target, the barrier package, the torus-line bound, E8 for every slope, H0, and Theorem H* proved in Lean from two named curve bounds, `WeilH` and `HasseH`, with the small primes certified by two independent programs), a map of proven walls that any proof must climb, and the one-number diagnosis of why the problem is hard. Thank you all. The serpent turns: the next session starts from the gap between half the scales and four-fifths of them.

