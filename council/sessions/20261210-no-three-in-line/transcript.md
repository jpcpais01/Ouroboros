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

