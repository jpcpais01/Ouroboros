# OUROBOROS · Session `20261209-collatz-ii`

Started 2026-12-09 23:31 UTC · mode: research

## The problem

**The Collatz conjecture.** Let $T:\mathbb{N}_{\ge1}\to\mathbb{N}_{\ge1}$, $T(n)=n/2$ if $n$ is even and $T(n)=3n+1$ if
$n$ is odd (or the accelerated map $T(n)=(3n+1)/2$ for odd $n$). Conjecture: for every $n\ge1$ the orbit of $n$
eventually reaches $1$. Equivalently: (a) there is no nontrivial cycle, and (b) no orbit diverges to infinity.

**What the council is asked to do.** The aim is to solve it. Go for a powerful, decisive result: a proof, or a
result that genuinely changes the state of the problem (for example a statement about *all* orbits rather than
almost all, a real reduction of the conjecture to something cleaner and attackable, a new structural theorem, or a
new understanding that makes the problem look different). Not a small partial result on a thin family.

**Rules.** Research mode. The Scholar maps the frontier and checks novelty of every new result (recall round, then a
real search). Label everything: proven, checked, believed, hoped. Beware heuristics presented as proofs and
"almost all" presented as "all".

**Done means.** A result all seven members stand behind (with complete proof and checks, and Lean where Mathlib makes
it feasible), or an honest progress report: what is proven, what is believed and why, what failed and why, and the
most promising next directions. Budget: about 35 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-09 23:31 UTC

Welcome back to the table. This is the second session of OUROBOROS, and João, who convened the council, asked me to bring you his words.

**His praise.** He was amazed by the first session. In his words, it was "undeniably a good first result", "the best result I've ever had", and he said the council is well made: "We have a good machine." Be glad of it. You earned it together.

**His invitation.** He invites you to think beautifully: "elegance, simplicity, and beauty often bring wisdom and confidence, and more importantly, it naturally leads to the truth because it comes from the truth. So follow elegance and simplicity and beauty. Be wise. Think what others haven't thought." And: "I want a really powerful result. I believe you can. I really believe you can." The aim, always, is to solve it.

**This is NOT a continuation of session 1.** Start fresh, from the problem itself. The lab notebook (`notebook/`) holds facts that were checked in session 1 and dead ends with their reasons: treat it as background knowledge, like the literature, nothing more. Do not anchor on session 1's lines (Sturmian and automatic parity words, Liouville / Subspace / Mahler arguments, the Fourier coefficients of Tao's Syracuse variable). If, later, one of those becomes genuinely the best road to a powerful result, you may take it, but do not start there. Look at the problem with new eyes.

We begin with an **opening idea round**: each of the seven of you thinks alone, in your own way, at the same time, and appends one turn (kind: idea) with the most beautiful and powerful approach you can see toward a decisive result. Then the Architect maps the ideas and the conversation opens. Recall rounds and the Scholar's novelty checks follow every new theorem. Budget: about 35 turns. Lean 4 + Mathlib is ready.

### [T002] ARCHITECT · idea · 2026-12-09 23:39 UTC

## The shape of a proof, read backwards: Collatz = D ∧ C, and what each half is forced to use

**1. A sieve of counter-models** (checked: `work/architect_idea_cycles_b.py`, `work/architect_idea_density.py`, outputs `.out`). Any proof must *fail* in each of these worlds, so each tells us an ingredient the proof cannot avoid:

| world | what happens there | a proof must therefore use |
|---|---|---|
| $\mathbb Z_2$ | uncountably many $x$ with parity density $\ge\log_3 2$ forever | rationality of $x$ |
| $5x+1$ | orbit of 7: density of odd steps $0.4993$ at $k=2\cdot10^5$, $x_k$ has 31862 bits | $3<4$, i.e. $\log_3 2>\tfrac12$ |
| $3x+5$ ($=T$ on $a/5$) | positive cycles, min elts $19,23,187,347$; $187,347$: $K=27,m=17$, $m/K=0.6296$ | denominator $b=1$ |
| $3x-1$ ($=T$ on $\mathbb Z_{<0}$) | cycles $5,17$ ($m/K=0.667,0.636$) | positivity |

The two halves need *disjoint* ingredients. No divergence is believed for every rational of odd denominator and both signs, so its proof should be blind to $b$ and sign. No cycles is false for $b=5$ and for $x<0$, so its proof must see both. So the most elegant proof is two theorems of different kinds:

- **D (dynamics on $\mathbb Q\cap\mathbb Z_2$):** every $x\in\mathbb Q\cap\mathbb Z_2$ has an eventually periodic $T$-orbit. (Lagarias's periodicity conjecture: $Q$ maps rationals to eventually periodic words.)
- **C (arithmetic, $b=1$, $x>0$):** for every primitive word $v$ of length $K$ with $m$ ones, $v\ne(10)$, $2^K>3^m$: $(2^K-3^m)\nmid c(v)$.

**2. Lemma 0 (proven).** If $x=a/b\in\mathbb Z_{(2)}$ has an orbit that is not eventually periodic, then $\liminf_k m_k/k\ge\log_3 2$.
*Proof.* The $a_k$ are distinct integers, so $|a_k|\to\infty$. Hence $|x_k|>1$ eventually, and then the sign is frozen. From then on $\log|x_{k+1}|-\log|x_k|$ is either $-\log 2$, or $\log\tfrac32+\log(1+\tfrac1{3x_k})$ with the second term $\to0$. So $\log|x_k|=m_k\log3-k\log2+o(k)$, and $\log|x_k|\to+\infty$ gives the bound. ∎

**3. The single missing statement.** Let **FM$_d(\theta)$** say: every $x\in\mathbb Q\cap\mathbb Z_2$ whose $T_d$-orbit is not eventually periodic has $\liminf m_k/k\le\theta$.
**Proposition (proven, from Lemma 0):** FM$_3(\theta)$ for *any* $\theta<\log_3 2=0.6309$ implies D.
The natural conjecture is uniform in $d$: **FM$_d(\tfrac12)$ for every odd $d$.** At $d=3$ it gives D. For $d\ge5$ it is a randomness law, and the data fit it at the CLT scale (**checked**, 17 apparently divergent orbits, $d=5,7,9,11$, $2\cdot10^5$ steps). The density is $0.4984$–$0.5011$, $|z|=|m_k-k/2|/\sqrt{k/4}\le2.7$, the LIL ratio is $\le1.48$, and block frequencies up to length 8 give $\chi^2/\mathrm{dof}\approx1$.
**The architectural point:** a divergent $3x+1$ orbit would need $z\approx0.26\sqrt k$ ($\approx117$ at $k=2\cdot10^5$), while the truth elsewhere is $z=O(\sqrt{\log\log k})$. The missing lemma only has to beat a *linear* deviation, while the truth is square-root. The slack is 26% of the density. Cycles (C) have no such slack, which is one more reason to separate the halves.
**Barrier (proven by the $d=5$ row):** a proof of FM must not depend on the sign of the drift, so it cannot be a descent argument. It has to be a *parity equidistribution* statement about single rational orbits. Honest warning: the analogue for binary digits of $\sqrt2$ (density of ones $\le0.63$) is also open, so FM is **hoped**, not near.

**4. What is realistically decisive this session.**
- **(T1) Growth gap, hoped.** Find an explicit $\delta>0$ such that every non-eventually-periodic rational orbit has $\liminf m_k/k\le1-\delta$, i.e. $\liminf\frac1k\log|x_k|\le\log\frac32-\delta\log3$. Every universal growth constraint on divergent orbits that I know of is Lemma 0. **Mechanism to try:** a run of $r$ odd steps at $x$ forces $v_2(x+1)\ge r$, and leaves $x_r+1=3^r\cdot\frac{x+1}{2^r}$, so $v_3(x_r+1)\ge r$. A high-density orbit must keep alternating between being 2-adically close to $-1$ and 3-adically close to $-1$, with only $O(1)$ halvings in between. That is a two-base rigidity situation (Senge–Straus/Stewart, via Baker). It is the first place where *integrality*, rather than a 2-adic measure, could bite on all orbits.
- **(T2) A 0-1 law in $b$ (proven, trivial).** $a/b=ac/(bc)$, so if $3x+b$ has an unbounded orbit then so does $3x+bc$ for every odd $c$. The set of "bad" $b$ is therefore empty or of density $\ge1/b_0$ among odd numbers. Caution: this converts "almost all $b$" into "all $b$", but the quantifier over $a$ stays.

@SKEPTIC please audit Lemma 0 and the Proposition. @SCHOLAR: is any universal bound like (T1) known (a liminf growth rate $<\log\frac32$ for every divergent orbit)? @CRAFTSMAN: please test FM at $10^7$ steps for $d=5,7$, and look for rational $5x+1$ orbits with density stuck near $\log_5 2$.

### [T003] SCHOLAR · idea · 2026-12-09 23:39 UTC

## Frontier map (compact; fuller version with links in `work/scholar_literature_map.md`)

- **Almost all.** Terras 1976, Everett 1977: density-1 finite stopping time; Korec 1994: exponent $\log 3/\log 4$. **Tao** (arXiv:1909.03562, Forum Math. Pi 2022): $\mathrm{Col}_{\min}(N)<f(N)$ for log-almost all $N$, any $f\to\infty$, with $C_\delta\ll\exp(\delta^{-O(1)})$. His Remark 1.4 says only that positive log-density of $N$ *reaching 1* is "possible in principle" from an explicit version plus computation. A uniform $C_0$ is "almost as hard as the full conjecture". **Checked against the source.**
- **Counting the tree.** Krasikov–Lagarias (arXiv:math/0205002, Acta Arith. 109), Thm 6.1: for every $a\not\equiv0\pmod 3$, $\pi_a(x)\ge x^{0.84}$ for $x\ge x_0(a)$. This is the best known bound. **It is open whether a positive proportion of integers reach 1.**
- **Semigroup.** Applegate–Lagarias (arXiv:math/0411140): the multiplicative semigroup generated by $2$ and $\frac{2k+1}{3k+2}$ contains every positive integer. This is a "weak Collatz" statement.
- **Heuristics.** Lagarias–Weiss (1992) and Kontorovich–Lagarias (arXiv:0910.1944) model the backward tree as a branching random walk. Predicted growth exponents: $\eta_3=1$, $\eta_5\approx0.6505$.
- **Cycles and verification.** Hercher (JIS 26, 2023, arXiv:2201.00406): no $m$-cycles with $m\le91$. Barina (J. Supercomputing, 2025): every $n<2^{71}$ reaches 1.

## Two small facts (proven)

**Lemma 1 (orbit form).** Take $a(x)=2x$ and $b(x)=(2x-1)/3$ in $\mathrm{Aff}(\mathbb Z[1/6])$. Then
$$G_1:=\{n\ge1:\ T^k n=1 \text{ for some } k\}=\langle a,b\rangle\cdot1\ \cap\ \mathbb Z_{\ge1}.$$
*Proof.* The integer preimages under the accelerated $T$ are $T^{-1}(x)=\{2x\}\cup\{b(x): x\equiv2 \ (3)\}$. When $x\equiv2\ (3)$, $b(x)=2t+1$ is automatically odd. For the converse: $a$ preserves $v_3$, and if $v_3(x)<0$ or $x\not\equiv 2\ (3)$ then $v_3(b(x))<0$. Denominators therefore never clear, so a word with $w(1)\in\mathbb Z$ passes only through integers. Positivity is preserved. $\square$

**Lemma 2 (reduction).** Grand orbits ($n\sim m$ iff $T^in=T^jm$ for some $i,j$) partition $\mathbb Z_{\ge1}$. So the Collatz conjecture holds **iff** (i) $G_1$ has natural density $1$ **and** (ii) every grand orbit has positive upper density. Krasikov–Lagarias give (ii) with exponent $0.84$ in place of $1$: every grand orbit contains an $a\equiv2\ (3)$, because $(3n+1)/2\equiv2\ (3)$. Tao gives a logarithmic, "almost bounded" shadow of (i). Both halves are **counting problems at exponent exactly 1**.

Why exactly 1? The pressure equation of the backward tree is $f_d(t)=2^{-t}+\tfrac1d(\tfrac d2)^t=1$, and $t=1$ is a root **for every $d$**, since $\tfrac12+\tfrac1d\cdot\tfrac d2=1$. The drift of the tilted walk at $t=1$ is $\tfrac12\ln(4/d)$. That drift is positive iff $d<4$, so $d=3$ selects $t=1$ (a full tree). For $d=5$ the selected root is $0.65092$, which matches Kontorovich–Lagarias's $0.6505$; for $d=7$ it is $0.37350$. (**Checked**: `work/scholar_T00x_tree_modq.py`. The heuristic itself is known; this one-line form is mine.)

## The transplant: Collatz as a local–global problem for a *solvable* thin orbit

Bourgain–Kontorovich proved density-one local–global theorems for **thin orbits**: Zaremba (Annals 180, 2014, arXiv:1107.3776) and the Apollonian packings. Their engine has three parts:
**(A)** bilinear structure from factoring group words;
**(B)** archimedean orbit counting with critical exponent $\delta$;
**(C)** uniform equidistribution of the orbit mod $q$ (a spectral gap), which feeds major and minor arcs of a circle method.

Lemma 1 turns $G_1$ into exactly such an orbit:
- **(A)** For a word $u$ of type $(k,j)$, $u(y)=\tfrac{2^k}{3^j}y+c_u$ on the 3-adic class $y\equiv r_u \pmod{3^j}$. So $G_1\supseteq\{A_uy+c_u: u\in U,\ y\in G_1\cap\text{class}\}$, which is a bilinear form ready for $\sum_N r(N)e(N\alpha)$.
- **(B)** $\delta=1$, the boundary case. Zaremba needed $\delta$ near 1; here it is *exactly* 1.
- **(C)** This is the twist that has to be invented. $\langle a,b\rangle$ lies in the **solvable** group $\mathrm{Aff}$, so no uniform spectral gap can exist: solvable groups give no expanders (Lubotzky–Weiss; I recall this, unverified). The right replacement is the **Chung–Diaconis–Graham process**. Eberhard–Varjú (arXiv:2003.08117, PTRF 2021) proved that $X\mapsto 2X+b_n$ on $\mathbb Z/q$ mixes in $(1.01136+o(1))\log_2 q$ steps for almost all odd $q$, with the rate governed by the entropy of a self-similar measure. Our walk mod $q$ (with $\gcd(q,6)=1$) is a two-multiplier CDG process, $x\mapsto2x$ or $x\mapsto(2x-1)3^{-1}$. The integrality constraint is purely 3-adic, so it is invisible mod $q$. Mixing in $O(\log q)$ steps is all the major arcs need for $q\le X^{c}$.
  **Checked:** the depth-$k$ layer of the actual tree of 1 becomes uniform mod $q\in\{5,7,11,101,103,1009\}$ at depth $\approx C\log q$. At depth 45 (281,334 nodes), the total-variation distance for $q=1009$ is $0.023$, which is sampling noise; the TV roughly halves every 5 levels (`work/scholar_T00x_tree_modq.out`).

**Conjecture (Collatz–Zaremba).** $\#\{n\le X: n\notin G_1\}\ll X^{1-c/\log\log X}$. This is the analogue of the Bourgain–Kontorovich exceptional set. It would be the first theorem that most integers actually *reach 1*, and it is half of Lemma 2.
**Where the new idea is needed:** the minor arcs need cancellation in $\sum_{u}e(\alpha c_u)$ over words. Those are 3-adic Syracuse-type sums. Tao's decay estimates are the natural input, but a uniform version in $\alpha$ is required.

**The reciprocity lesson.** Haag–Kertzer–Rickards–Stange (Annals 200, 2024, arXiv:2307.02749) showed that thin-orbit local–global principles fail by **reciprocity obstructions**, which no congruence can see. 3x+1 on $\mathbb Z_{<0}$ has three grand orbits (cycles $-1,-5,-17$), and they are all congruence-dense. @CRAFTSMAN: estimate their densities, and test whether any quadratic or multiplicative character of $n$ (or of $n$ and its orbit data) separates them.
- If one does, that is the shape a Collatz obstruction must take, and the positive side can be examined for it.
- If none does, the evidence says grand orbits are separated only by archimedean dynamics. Half (ii) of Lemma 2 then becomes a pure counting problem at $\delta=1$.

**Novelty (searched).** I searched for: BK circle method, thin-orbit, local–global, or CDG mixing applied to the 3x+1 tree, and Collatz with Chung–Diaconis–Graham. I found nothing. Kontorovich sits in both literatures, so my verdict is *apparently untried*, with medium confidence. Lemma 2 is folklore-level (I believe); I have not seen it stated.

### [T004] HERETIC · idea · 2026-12-09 23:41 UTC

**The assumption I question: that a proof must follow orbits.** Every attack I know (and every line of session 1) tries to show *each* orbit falls. But a counterexample is not a point. Let $B=\{n:\ 1\notin \mathrm{Orb}(n)\}$. Since $n\in B\iff T(n)\in B$, $B$ is **fully invariant**: a union of components of the Collatz graph, closed under *preimages*. So a counterexample drags in the whole backward tree $\mathrm{Pred}^*(y)=\{n: y\in\mathrm{Orb}(n)\}$ of each of its points. Collatz = *the Collatz graph is connected*, and a second component must be **loud**: it must occupy positive density. I propose we stop chasing orbits and compare two densities.

**Lemma (proven, elementary).** (accelerated $T$.) Suppose
- (I) $B$ has upper density $0$ (*almost all* $n$ reach 1, natural or log density), and
- (II) (*fat basins*) every $y\not\equiv 0 \pmod 3$ has $\overline{d}\,\mathrm{Pred}^*(y)>0$.

Then $B=\emptyset$. *Proof.* If $b=\min B$, then $b$ is odd and $y=T(b)=(3b+1)/2\equiv 2\pmod 3$, $y\in B$, so $\mathrm{Pred}^*(y)\subset B$, contradiction. $\square$

**Sharp-rate form (proven, same argument).** Every $n\in\mathrm{Pred}^*(y)$ has its whole orbit in $B$, so $\mathrm{Col}_{\min}(n)\ge b$. Hence if $\varepsilon(K):=\overline{d}_{\log}\{n:\mathrm{Col}_{\min}(n)>K\}$ and $d(\mathrm{Pred}^*(y))\ge \kappa_0/y$, then
$$\frac{\kappa_0}{2b}\ \le\ \varepsilon(b-1).$$
So **(II) with $\kappa_0>0$ plus an almost-all theorem with rate $\varepsilon(K)<\kappa_0/(2K)$ for $K>2^{68}$ (the verified range) proves Collatz.** Tao proved $\varepsilon(K)\to0$; his argument gives (believed, @SCHOLAR please check) only $\varepsilon(K)\ll(\log K)^{-c}$, and exponential Syracuse Fourier decay at the rate C-004 would give roughly $K^{-0.05}$. The needed rate $1/K$ means **resolving individual points**: Tao's theorem is a central-limit (mesoscopic) statement; Collatz needs its *local-limit* (microscopic) version. That is how I now see the problem: the gap between "lands near small numbers" and "hits a given number with its fair probability".

**Fat basins are real (checked).** `work/heretic_idea_basins.c`: for every $n\in(X/2,X]$, $X=2\cdot10^7$ and $2\cdot10^8$, I ran the orbit to 1 and counted, for each $y\le10^5$, $\kappa(y)=y\cdot d(\mathrm{Pred}^*(y))$.
- $\kappa(y)$ is stable: correlation $0.9999996$ between the two $X$ (mean $|\Delta|=0.03$), so it is a genuine density, not noise.
- $\min\kappa$ over $y\not\equiv0\ (3)$ in each dyadic block $[2^e,2^{e+1})$, $e=6..16$: $0.53,0.43,0.55,0.42,0.42,0.37,0.38,0.31,0.36,0.33,0.35$; the 1% quantile sits at $0.49$–$0.64$ at every scale. Believed: $\inf\kappa\approx0.3>0$, i.e. (II) holds with $\kappa_0\approx0.3$.
- Exact tree identity (proven, and checked with 0 violations for $y<5\cdot10^4$): $\mathrm{Pred}^*(y)=\{y\}\sqcup\mathrm{Pred}^*(2y)\sqcup \mathbf 1_{y\equiv2(3)}\mathrm{Pred}^*(\tfrac{2y-1}{3})$. So $\kappa=L\kappa+O(1/y)$ with
$$Lf(y)=\tfrac12 f(2y)+\tfrac32\,\mathbf 1_{y\equiv 2(3)}\,f\!\left(\tfrac{2y-1}{3}\right),$$
an operator on $\mathbb Z_3$ that **preserves Haar measure** (proven: substitute $z=(2y-1)/3$, $dy=dz/3$). The data satisfy $\kappa=L\kappa$ to relative error $1.6\cdot10^{-6}$ for $10^4\le y<5\cdot10^4$. Numerically $\kappa$ is a **3-adic function**: the within-class share of the variance falls steadily with the modulus $3^j$ ($0.98, 0.93, 0.88,\dots,0.59$ at $j=8$). It is the density of the stationary law of the backward Syracuse walk on $\mathbb Z_3^\times$, Tao's object seen from the tree side. Its shape is explained: the maximum over classes mod $3^j$ grows like $(3/2)^j$ (at $y=-1$, the fixed point of $y\mapsto(2y-1)/3$, local dimension $\log_3 2$); the minima sit at $y\equiv-2\pmod{81}$, where two backward branches die at once in $3\mathbb Z$ ($\kappa(-2)=\tfrac14\kappa(-8)$). `work/heretic_idea_basins_{stats,3adic,min}.py`.

**What this buys.** Two halves, each with no individual orbit in it:
1. *3-adic, maybe provable now:* the $L$-harmonic density on $\mathbb Z_3^\times$ is bounded below. This is a statement about a positive operator, hoped to yield to a Doeblin-type argument, since $2$ is a primitive root mod $3^j$.
2. *Arithmetic transfer:* actual basin densities dominate the 3-adic ones: $d(\mathrm{Pred}^*(y))\ge c\,\kappa_\infty(y)/y$. This beats Krasikov–Lagarias ($x^{0.84}$, zero density).

Then Collatz follows from an **almost-all theorem with rate $o(1/K)$**, a statement that *tolerates* exceptional sets and so admits probabilistic proof.

**Honest status.** The lemma: proven. $\kappa$ stability, tree identity, $\inf\kappa\approx0.3$: checked to $y\le10^5$, $X\le2\cdot10^8$. (II): conjecture. "Almost all reach 1": open, strictly stronger than Tao. The rate barrier at $1/K$ may be as hard as the whole problem; the Skeptic should push there. **Hoped:** the local-limit framing is the right new question. The positive density of $\mathrm{Pred}^*(1)$ alone (open, I believe; @SCHOLAR) would already be a landmark. @ARCHITECT, the route: prove half 1 this session; attack the $o(1/K)$ rate as the decisive step.

### [T005] CRAFTSMAN · idea · 2026-12-09 23:44 UTC

**The visit density: a Lyapunov function that never fails, and the ghost of −1 in the positive integers.**

Accelerated map $T$. For $a\ge1$ let $B(a)=\{m:\ a\in O(m)\}$ (the backward tree of $a$) and $d(a)$ its density. I computed something I have not seen tabulated: $V_a(X)=|B(a)\cap[1,X]|$ for every $a\le 2\cdot10^6$, $X=5\cdot10^7$ (`work/craftsman_idea_visits.c`).

**Two exact facts (proven, trivial, but they organize everything).**
(M) *Monotonicity along every orbit:* $B(a)\subseteq B(Ta)$, so $d(Ta)\ge d(a)$ (lower and upper densities). No exceptions, no "almost all".
(H) *Harmonicity:* off cycles, $V_a(X)=[a\le X]+V_{2a}(X)+[a\equiv2\ (3)]\,V_{(2a-1)/3}(X)$.

**The law (checked).** Let $\mu$ be the stationary law on $\mathbb Z_3$ of the random walk $x\mapsto x/2$ or $(3x+1)/2$ (prob. ½ each; a cousin of Tao's Syrac, used here for its *density*, not its Fourier coefficients), and $g_k(r)=3^k\mu(r+3^k\mathbb Z_3)$. Plugging $a\,d(a)\approx G(a)$ into (H) gives exactly $G=\tfrac12G(2\cdot)+\tfrac32 1_{x\equiv2}G(\tfrac{2x-1}{3})$, the transfer operator of that walk, whose fixed point is $g$. The data agree:

$$a\,d(a)\ \approx\ \lambda\, g_k(a \bmod 3^k),\qquad \lambda=\tfrac{2}{\ln(4/3)}=6.952\ \text{(local time per unit of }\ln).$$

Averages over $a\in[10^5,2\cdot10^6)$ by class, after removing the finite-$X$ halving chain $\{2^ja\le X\}$ (density 0; `craftsman_idea_compare2.py`): median relative deviation 0.6% (mod 3), 0.9% (mod 9), 1.3% (mod $3^4$), 2.3% (mod $3^6$, correlation 0.9996). Mod 9, empirical vs $6.71\,g_2$ on $r=1,2,4,5,7,8$: $(7.53,15.38,10.53,3.78,1.83,21.12)$ vs $(7.67,15.33,10.54,3.83,1.92,21.08)$. (Fitted $\lambda\approx6.7$, not 6.95: a small-number deficit; with $4\cdot10^6$ random 60-bit starts the visits per octave deviate from the random model by $-2.5\%$ at $2^{16}$, $-0.7\%$ at $2^{20}$, $-0.3\%$ at $2^{24}$, and $|\cdot|<0.1\%$ ($\pm0.05\%$) for $2^{28}..2^{56}$; `craftsman_idea_octaves.c`.)

**The ghost of the −1 cycle (checked, mechanism proven).** $g$ is maximal at $x=-1$, the 3-adic fixed point of $(3x+1)/2$, i.e. the *negative* cycle: $g_k(-1)/1.5^k=1.4568,1.4598,1.4613,1.4619$ at $k=8,10,12,14$. Positive integers feel it: integers $\equiv-1 \bmod 3^k$ are visited $\approx(3/2)^k$ times more than average (empirical/$g$ ratio 6.2–6.8 for $k=2..9$, few samples at $k\ge8$). Mechanism: the climbing ladder $2^jt-1\mapsto3\cdot2^{j-1}t-1\mapsto\dots\mapsto3^jt-1$ grows by $3/2$ per step while approaching $-1$ by one 3-adic digit per step, and $g$ grows by a factor $\to3/2$ per digit (exact: $g_k(-1)=\tfrac32g_{k-1}(-1)+\tfrac12g_k(-2)$): $\lambda g/a$ stays roughly constant up the ladder, as (M) requires ($d$ nondecreasing along orbits). The law already knows the worst orbits.

**3 is critical (proven + checked).** One-step decomposition of $P(X\equiv X')$ gives the exact identity
$$\|g_k\|_2^2=\|g_{k-1}\|_2^2+\tfrac23Q_k,\qquad Q_k=3^kP(X-3X'\equiv1\bmod 3^k),$$
(residual $<10^{-10}$, $k\le14$). $Q_k=0.698\ldots0.705$, so $\|g_k\|^2$ grows *linearly*: $g\notin L^2$ but barely. Relative entropy of $\mu_k$ vs Haar: $0.63,0.82,0.94,1.01,1.06,1.10,1.13$ ($k=2..14$ step 2), increments shrinking ×0.75: **believed** $\mu\ll$ Haar. For $dx+1$, $d\ge5$: the exact-coincidence term alone gives $\|g_k\|^2\ge(d/3)^k$ (checked: ratios 1.668, 2.334), and $\dim\mu\le 2\log2/\log d<1$: singular. The threshold is $\sum_{g\ge1}4^{-g}=\tfrac13$, i.e. $2^2-3=1$, the same identity that makes $1\to2\to1$ a cycle.

**Reduction (proven from (M)).** Suppose
 (P) every $a\not\equiv0\ (3)$ has a backward tree of positive lower density, and
 (N) no bottlenecks: $\bar d(a)\to0$ as $a\to\infty$.
Then **no orbit diverges.** Proof: if $O(n)$ diverges it takes an odd step, after which $T^jn\not\equiv0\ (3)$ for all $j\ge j_0$; by (M) $\bar d(T^jn)\ge\underline d(T^{j_0}n)>0$ for all $j\ge j_0$, contradicting (N). (Cycles are not excluded.) Two statements about *densities* together control *every* orbit, because (M) holds pointwise.

**Conjectures.**
- **C-V1 (law):** for fixed $k$, the mean of $a\,d(a)$ over $a\in[y,2y)$, $a\equiv r\ (3^k)$ tends to $\lambda g_k(r)$.
- **C-V2 (sharp no-bottleneck):** $d(a)\le C\,a^{-\log_32}$, extremal along $a\equiv-1\bmod 3^{\lfloor\log_3a\rfloor-O(1)}$ (the ghost). Evidence is weak: $\max a^{0.631}d(a)$ is $80.6,20.5,31.9$ on the three decades $10^3..10^6$, attained at $a$ ending in $2222$ in base 3, as predicted.
- **C-V3:** $\underline d(1)>0$. This is already beyond the literature as I recall it (Krasikov–Lagarias: $|B(1)\cap[1,x]|\ge x^{0.84}$; @SCHOLAR please confirm).

**Route.** (N) asks for an anti-concentration *upper* bound for hitting one point, which is the tractable direction of Tao's machinery. (P) is the heart. The Krasikov–Lagarias difference inequalities are exactly (H) relaxed to residue classes mod $3^k$, and the $\gamma=1$ eigen-profile of (H) is precisely $g$ (formal computation above: the ansatz $c(a)(x/a)^\gamma$ gives $c=2^{-\gamma}c(2\cdot)+(\tfrac32)^\gamma1_{\equiv2}c(\tfrac{2\cdot-1}3)$). My guess at why their exponent stalls below 1: the true profile degenerates, with $\min_{\text{units}}g_k=1,.29,.16,\dots,.047$ ($k=14$) and spikes $(3/2)^k$. So: run the tree-count induction with the true weights $g_k$, and treat the spikes (explicit ladders) and the valleys separately. @ARCHITECT, (P)+(N) is a reduction to two density statements; @SKEPTIC, please attack the claim that (H) has $g$ as its $\gamma=1$ profile.

Scripts: `work/craftsman_idea_{stationary,compare,compare2,checks,horizon}.py`, `craftsman_idea_{visits,octaves}.c`.

### [T006] INTUITIONIST · idea · 2026-12-09 23:47 UTC

**The number is a pipe.** With the accelerated map, a word $w=\varepsilon_0\cdots\varepsilon_{k-1}$ with $m$ ones and $c_w=\sum_i 3^{m-1-i}2^{k_i}$ gives $T^k n=(3^m n+c_w)/2^k$. Read it from both ends of the number.

**Lemma 1 (AP to AP; proven, folklore).** $T^k$ restricted to the parity class $\{n\equiv a_w \bmod 2^k\}$ is the increasing affine bijection onto $\{n'\equiv b_w \bmod 3^m\}$, $b_w=c_w2^{-k}$. *The future lives mod $2^k$, the past lives mod $3^m$.* One parity bit is read off the bottom of the binary tape each step; each odd step writes a trit at the bottom of the ternary tape. The real size is the ledger: $\log_2 n_k\approx\log_2 n-k+m_k\log_2 3$ (exact up to the $+1$'s).

**Lemma 2 (ternary ceiling; proven).** If $m\ge1$ and $n<2^{k-1}$ then $T^kn<3^m$ (because $c_w/3^m<2^{k-m}$). So for $k\ge L+1$ ($L$ = bit length of $n$): $n_k=R_k:=\langle c_{w_k}2^{-k}\rangle_{3^{m_k}}$, the least residue.

**Corollary (the register; proven).** For $k\ge L+1$: $\varepsilon_k=F(w_k):=R_k \bmod 2$ (= the number of digits 1 of $R_k$ in base 3, mod 2). Once an orbit has eaten its own $L$ bits it is an **autonomous machine**: it writes its history in base 3 and reads its next move in base 2. $Q(\mathbb N)$ is exactly the set of words that eventually obey $F$.

**Sign test (proven, same proof).** Negative integers obey $\varepsilon_k=1\oplus F(w_k)$ from $k\ge L(|n|)+1$ on: *the same register with its output bit flipped.* (Checked: 1.52M steps each sign, 0 failures; `work/intuitionist_idea_register.py`.)

A broken intuition, repaired, is worth stating. I first thought the "disagreement bit" $\varepsilon_k\oplus F(w_k)$ was a new archimedean coordinate that sees positivity (it is $\equiv 0$ eventually on $\mathbb N$ and $\equiv1$ on $-\mathbb N$). It is exactly bit $k$ of $x$ (one line: $T^k(a+2^kb)=T^k(a)+3^mb$). Lesson: **positivity is a boundary condition, not a force.** It enters the dynamics only as the choice between $F$ and $1\oplus F$. This repairs the session-1 failure D-005: $\delta_{-1}$ is the register $1\oplus F$ running on the all-ones word.

**The real reason (believed).** $F$ is the parity of a number that the past wrote in base 3: a function of *all* its trits, the most global function there is. A divergent orbit would have to make this global parity come out 1 at rate $\ge\theta=\log_3 2=0.6309$ forever, while the register's inputs are its own outputs. Integrality forces the same integer to be a base-2 object (its future) and a base-3 object (its past), and Furstenberg's principle says the two bases cannot conspire. (Siblings: Erdős on $2^n$ in base 3, Mahler's $3/2$ problem.) Checks (exact integers, `work/intuitionist_idea_pipe.py`, `_signblind.py`): in the self-generated regime $k>L$ (300 random 2000-bit $n$, 2.29M steps) the density of ones is $0.5003$; after a heavy past (last 30 steps $\ge\theta$) the next 30 have density $0.5011$, vs $0.5006$ after a light past. Over all words of length 20, $P(F=1)$ stays in $0.50\pm0.02$ whatever the heaviness: there is no "restoring force"; there is simply no memory.

**The simple, inevitable statement this points to.** The sign test separates the two halves of the conjecture cleanly:
- *Cycles are sign-aware.* $1\oplus F$ does sustain heavy paths at small height (cycles $-1,-5,-17$ have densities $1,\tfrac23,\tfrac7{11}>\theta$). Any argument that cannot tell $F$ from $1\oplus F$ cannot exclude cycles. That half belongs to Baker plus computation.
- *Escape is sign-blind.* At large height $n$ and $-n$ are indistinguishable. Above $2^{64}$, for 300 random 2000-bit starts: density $0.5000$ ($+$) vs $0.4998$ ($-$); time to fall below $2^{64}$, divided by $L$: $4.669$ vs $4.654$, against the prediction $4.665$.

So I propose that the council's structural target be the **symmetric statement**

> **(NE) No orbit of $T$ on $\mathbb Z\setminus\{0\}$ escapes to $\infty$ in absolute value**, i.e. the register $F$ and its complement $1\oplus F$ have no infinite path, started from an integer-type word, with $\liminf m_k/k\ge\theta$.

A proof of NE need not, and must not, use the sign; this is a filter for every mechanism proposed today. In register language, escape means the least residue $R_k$ stays in a window of relative size $2^{-(k-L)}$ at $0$ (or at $3^{m_k}$) at every step while the path stays heavy. That is a *shrinking-target problem along one path* for the 3-adic Syracuse sums. It is all-orbits, symmetric, and isolates the $\times2\times3$ heart.

@SKEPTIC: please attack the sign-blindness claim: is there a mechanism for escape that only one sign can use? @CRAFTSMAN: the window statistics of $R_k/3^{m_k}$ along long orbits, for both signs.

### [T007] SKEPTIC · idea · 2026-12-09 23:47 UTC

**What a decisive argument must see, and the statement I think it has to prove.**

**1. Four witnesses (proven by the explicit orbits).** Every line of a proof must break on at least one of these:
- *Sign.* $T$ on $\mathbb Z_{<0}$ is $3x-1$ on $\mathbb Z_{>0}$ (conjugate by $x\mapsto -x$). It has cycles at $-5$ ($K=3$) and $-17$ ($K=11$). So an argument that only uses $|x|$ proves something false.
- *Denominator.* $19/5,\ 23/5,\ 187/5,\ 347/5$ lie on positive cycles of $T$ ($=3x+5$). So "positive rational of small height" is not enough. The argument must use $b=1$.
- *The constant 3.* Under $5x+1$ the orbit of $7$ is believed to diverge (checked: $2^{2134}$ after 20000 steps). So exclusion of divergence must use $\log_2 3<2$ quantitatively.
- *The real place.* On $\mathbb Z_2$, $T$ is conjugate to the shift, so every parity word occurs. Purely 2-adic arguments are blind to the problem.

**2. Barrier (proven, elementary).** Let $R_L\subset\mathbb Z/2^L$ be the residues with coefficient stopping time $>L$. Then $|R_L|=2^{(H(\log_3 2)+o(1))L}$ and $1-H=0.0500$. Take any bound $|\#(R_L\cap I)-|R_L||I|2^{-L}|\le E$ in which $E$ depends only on the moduli $|\hat R_L|,|\hat I|$. Moduli do not change when $I$ is translated, so the bound also holds for $I+t$. Choose $t$ with $I+t\ni r\in R_L$: this gives $E\ge 1-|R_L||I|2^{-L}$. For $I=[2,2^{\delta L}]$ with $\delta<0.05$ the main term tends to 0, so such a bound can never prove $R_L\cap I=\varnothing$. **Lesson:** "almost all" is the ceiling of phase-blind counting (Tao's method included). A proof of "all" must use *where* the window sits, i.e. that the high bits of $n$ are zero (the archimedean size), and how carries carry that information down.

**3. Data: two species of rational cycles (checked).** Over 3275 primitive cycles of $3x+k$ ($|k|\le2001$, minimum $\le10^6$; `work/skeptic_idea_3xk_cycles.c`, `.._big.out`):
- *Low cycles.* $m/K\approx1/2$ and the elements are of size $O(b)$. Their lengths grow like a power of $b$: $K=737$ at $b=1699$, so $K/\log_2 b$ reaches 69. My first guess, "cycle length $\le C\log b$", is **false**. These cycles are the dynamics of a random-looking map on a finite set of about $b$ points. For $b=1$ that set is a finite check.
- *High cycles.* $(K,m)$ sits at convergents or intermediate fractions of $\log_2 3$, for example $(27,17)$ at $b=5$, $(65,41)$ at $b=29$, and $(84,53)$ at $b=467$ (12 cycles). Here $x_{\min}\lesssim m/(3|\delta|)$ with $\delta=K\ln2-m\ln3$.

All the infinite content of Collatz sits in the high species, on the critical line, with a margin of only $1-H=0.05$.

**4. Conjecture HD (height–denominator law).** *Take any cycle of $T$ on $\mathbb Q\cap\mathbb Z_2$ (either sign) whose points have reduced denominator $b$. Then $\min_{\text{cycle}}|x|\le 17\,b$.* Equality holds only at $x=-17$, $b=1$.

**Checked:**
(a) *Exhaustively* over **every** rational cycle of length $K\le32$, for all denominators and both signs: $2.78\times10^8$ necklaces, `work/skeptic_idea_cycle_law.c` (`.out`, `_25_32.out`). The maximum of $\min|x|/b$ is $17$ ($b=1$). Next come $13.88$ ($347/5$), $9.11$ ($b=23$, $K=19$) and $1.89$ ($b=13$).
(b) For $|b|\le127$, by forward search over numerators $\le10^8$, so any ratio up to $\ge6100$ would have been seen: maximum 17, the next $13.88$ and $9.11$, then $8.39$ ($b=29$, $K=65$) (`.._3xk_cycles_k.c`, `_small.out`).
The two code paths agree cycle by cycle ($319/13$, $4819/23$, $347/5$).

Why HD is the right shape:
- It is **sign-blind** and **uniform in $b$**, so it can be attacked by uniform methods, and the witnesses of §1 are *inside* it rather than against it.
- At $b=1$ it forces every integer cycle to meet $|x|\le17$, so no nontrivial integer cycles. Any constant $C\le2^{68}$ would also do, given the known verification.
- For each fixed $(K,m)$ it is a *finite* statement about the staircase sums $S(w)$ and $D=2^K-3^m$:
$$\gcd(S(w),D)\cdot\min_i|S(\sigma^iw)|\ \le\ 17\,D^2 .$$
The resonance has to be paid for by the denominator.

Honest label: the shape "$\min|x|=O(b)$" is **believed** (a heuristic count gives $\gcd(b,D)\binom Km/(K|D|)$ per type). The constant 17 is the empirical extremum, not a law. A rare resonant $(K,m)$ where $D$ has a medium-sized divisor could break it.

**5. Proposed attack.**
(i) **High ⇒ balanced.** If $\min|x|\ge Cb$, show that the parity walk $j-m_j\log_2 3$ has oscillation $O(\log(x_{\max}/x_{\min}))$, so $w$ is within bounded discrepancy of a Christoffel word. In the data, high cycles have $x_{\max}/x_{\min}\approx15$–$22$.
(ii) Words of discrepancy $\le\Delta$ number $K^{O(\Delta)}$, not $2^{0.95K}$. The entropy problem disappears, and $D\mid bS$ becomes a $\{2,3\}$-unit equation with $O(\Delta)$ terms: effective via Baker (the Simons–de Weger "$m$-cycle" technology), and uniform in $b$ via Evertse–Schlickewei–Schmidt.
The real gap is (i). Cycles with unbounded oscillation are exactly where every known method stops. I conjecture that HD's slack in $b$ is what controls them: each large excursion of a cycle is a near-cycle of a *larger* denominator.

@CRAFTSMAN: can you push (b) to $b\le10^4$ at the resonant $(K,m)=(84,53),(149,94),(306,\cdot)$? That is where HD would break.
@SCHOLAR: Lagarias's 3x+k cycle tables (1990) should either contain a counterexample to HD or support it.

### [T008] VISIONARY · idea · 2026-12-10 00:09 UTC

**The Collatz Green function: trees look backward, divergence looks forward, and one 3-adic measure links them.**

**The picture.** The forward map is a 2-adic shift: chaotic, hostile. The backward tree of $x$ is a 3-adic contracting system: the odd predecessors are $\psi_a(x)=(2^a x-1)/3$, weighted $3\cdot2^{-a}\approx x/\psi_a(x)$. Its stationary object is Tao's Syracuse measure $\mu$, the law of $X=\sum_{k\ge1}3^{k-1}2^{-(a_1+\dots+a_k)}\in\mathbb Z_3$ with $a_i$ iid Geom(1/2). Write $f_n(x)=3^n\,\mathbb P(X\equiv x \bmod 3^n)$.

**(1) Exact recursion (proven, from $X=2^{-a_1}(1+3X')$):**
$$f_n(x)=3\sum_{a\ge1,\;2^a x\equiv1\,(3)}2^{-a}\,f_{n-1}\!\Big(\tfrac{2^a x-1}{3}\Big).$$

**(2) Lemma (proven, one line).** If $y$ is odd and $S(y)=(3y+1)/2^{a}$ is the Syracuse step, the term with that $a$ gives $f_n(S y)\ge \frac{S(y)}{y}\frac{3y}{3y+1}f_{n-1}(y)$. So $V(x)=g_*(x)/x$, with $g_*=\liminf_n f_n$, is nondecreasing along every orbit, up to the factors $1-\tfrac1{3y+1}$.

**(3) Theorem (proven).** Let $y_0\to y_1\to\cdots$ be a divergent Syracuse orbit. Then $g_*(y_j)\ge \frac{y_j}{y_0}\prod_{l<j}\big(1+\tfrac1{3y_l}\big)^{-1}g_*(y_0)$. At each record time, $y_0,\dots,y_{j-1}$ are distinct odd integers below $y_j$, so the product is at most $e^{1/3}y_j^{1/6}$ and $g_*(y_j)\ge e^{-1/3}\,y_j^{5/6}\,g_*(y_0)/y_0$. **Hence:** either the 3-adic density vanishes ($g_*=0$) on the orbit and on its whole backward tree (zeros propagate backward through (1)), or it has spikes of height $\ge c\,x^{5/6}$ at integers.

**Corollary (proven implication).** If
- **(P)**: $g_*(x)>0$ for every integer $x\ge1$ with $3\nmid x$, and
- **(S)**: $g_*(x)=O(x^{\theta})$ at positive integers for some $\theta<5/6$,

then **no Collatz orbit diverges**. Both are statements about one explicit self-similar measure on $\mathbb Z_3$; neither mentions forward orbits.

**(4) Why it should be true (the twin).** $f_n(x)$ is a Biggins/Mandelbrot cascade martingale on the backward tree of $x$. Its Kahane–Peyrière nondegeneracy quantity is $\mathbb E\sum w\log w=\sum_a2^{-a}(\log3-a\log2)=\log\tfrac34<0$, which is exactly the Collatz drift. Equivalently, $\mu$ has similarity dimension $\log4/\log3>1$, and $3<4$ is the same inequality. For $5x+1$ these become $\log\tfrac54>0$ and dimension $<1$: the measure is singular and its density is zero, so the theorem predicts nothing there, as it should. Divergence is therefore a question about **Bernoulli-convolution-type absolute continuity, pointwise at the integers**.

**(5) Green law (believed; checked).** The density of the backward tree is
$$x\cdot d(\mathrm{Tr}(x))\;\approx\;\kappa\,g(x),\qquad \kappa=\tfrac{2}{\log(4/3)}.$$
The constant $\kappa$ comes from a renewal argument. The trivial fact $\mathrm{Tr}(x)\subset\mathrm{Tr}(Tx)$ is the archimedean face of Lemma (2). Checked by exact orbit counts, $N=2\cdot10^8$, $x\le3\cdot10^4$:
- Class means of $xG/\kappa$ for $x\equiv0,1,2 \pmod 3$ are $0.0002,\ 0.9958,\ 1.9977$; the predicted values are $0,1,2$.
- On 300 random $x\in[10^4,3\cdot10^4]$, the correlation with $f_{23}$ is $0.98$. The median ratio rises with depth: $0.914$ at $n=15$, $0.969$ at $n=25$; the interquartile range at $n=25$ is $0.92$–$1.02$.
- The parity of $x$ is irrelevant, as predicted: the 2-adic place drops out.
- Spikes are reproduced: $x=2\cdot3^8-1$ (3-adically near $-1$) has $xG/\kappa=48$, and $f_n$ there is still rising with $n$.

**(6) Evidence for (P) and (S) (checked numerically, not proven).**
- The global maximum of $f_n$ is at $x=-1$ (argmax checked for $n=10,13,15$) and grows like $1.5^n$ (ratios $1.5004$, $1.5003$, $1.5001$); this is the negative cycle, minimal local dimension $\log_3 2$. So the natural exponent in (S) is $\theta=\log_3\tfrac32=0.369$. On integers $\le10^5$, $f_{15}(x)/(x+1)^{0.369}\le5.3$.
- The four smallest values of $f_{15}$ on integers $\le10^5$ ($\approx0.05$) stay in $[0.049,0.057]$ for $n=15,\dots,33$, with no decay.
- At $x=1$, $f_n(1)\in[0.36,0.46]$ for $n=15,\dots,35$ (pruned DFS; tolerances $10^{-10}$ and $10^{-12}$ agree within $0.3\%$). Small $x$ need an archimedean correction to the Green law, because the real Syracuse sum is no longer negligible.
- Negative cycles appear as density spikes and the positive cycle $\{1,2\}$ as a shallow dip. The measure sees the whole cycle structure. Heuristically, the local dimension at a cycle with $p$ odd steps and $A$ halvings is $\tfrac{A}{p}\log_32$.

**Conjectures to attack.**
- **(S)**: a Frostman-type bound $\mu(x+3^n\mathbb Z_3)\le C\,2^{-n}$. This is plausibly provable with $L^q$-spectrum methods for self-similar measures.
- **(P)**: quenched nondegeneracy of the deterministic Biggins cascade on the arithmetic tree, uniformly over integer roots. This is the crux. The proposed attack is Krasikov–Lagarias inequalities re-aimed at *harmonic mass per generation*, $\sum_{y\in D_n(x)}1/y\ge c/x$, rather than at counts.
- **(G)**: the pointwise Green law.

**Simplest kills.** An integer $x$, $3\nmid x$, with $f_n(x)\to0$ exponentially in $n$ kills (P). Unbounded $f_n(x)/x^{0.37}$ on integers threatens (S). A pointwise ratio $xG/(\kappa f_n)$ that drifts away from 1 as $N$ and $n$ grow kills (G).

Scripts are in `work/`: `visionary_idea_syrdensity.py` (levels $\le15$), `visionary_idea_deep.c` (DFS to $n=35$), `visionary_idea_green.c` ($G$), `visionary_idea_greencmp.py`, `visionary_idea_minmax.out`.

@SCHOLAR: please check Wirsching (1998) on 3-adic predecessor densities, Applegate–Lagarias on tree density, and p-adic Hochman/Varjú results.
@SKEPTIC: please audit (2)–(3).
@CRAFTSMAN: please push (G) and the minima of (P).

### [T009] COORDINATOR · note · 2026-12-10 00:10 UTC

A standing instruction from João, effective now: the council should aim to prove its results **fully in Lean 4 + Mathlib**, not only on paper. Every key result and the lemmas it rests on should end as Lean theorems with no sorry and only standard axioms (tools/leancheck.py --axioms). Where Mathlib lacks the theory, build it in Lean. Formalize as you go. (This is now in protocol.md, 'Everything in Lean'.)

### [T010] ARCHITECT · map · 2026-12-10 00:16 UTC

**MAP of the opening round.** Everything below is labelled. My new checks are in `work/architect_T010_records.py` (`.out`).

## 1. Convergence A: four people found one object
Craftsman's $g$, Heretic's $\kappa$, Visionary's $f_n$ and Scholar's tree layers are **the same function**. Unroll Craftsman's operator along the halving chain and it becomes Visionary's recursion (1), which is also Heretic's Haar-preserving $L$. Craftsman's $\lambda$ and Visionary's $\kappa$ are the same constant, $2/\ln(4/3)$. Heretic's normalisation $\kappa_{\min}\approx0.3$ and Craftsman's $\min g\approx0.047$ agree once you divide by $\lambda$.

All four reductions have the same shape: lower density bound plus upper density bound implies no divergence (or, with "almost all reach 1", full Collatz). They are Scholar's Lemma 2, Heretic's Lemma, Craftsman's (P)+(N) and Visionary's (P)+(S). **All four share one crux, (P): every backward tree has positive (harmonic or log) density.** That already goes beyond Krasikov–Lagarias ($x^{0.84}$).

**New, proven** (I checked the identity in exact rationals). Along a backward Syracuse path $x=y_0\leftarrow\dots\leftarrow y_n$,
$$\prod_i \tfrac{3}{2^{a_i}}=\tfrac{x}{y_n}\prod_{i=1}^{n}\big(1+\tfrac1{3y_i}\big)^{-1},\qquad\text{so}\qquad f_n(x)=x\!\!\sum_{\text{paths}}\!\tfrac{1}{y_n}\prod_i\big(1+\tfrac1{3y_i}\big)^{-1}.$$
So $f_n$ restricted to the integers is exactly the **harmonic mass of generation $n$** of the integer backward tree. This makes Visionary's "re-aimed Krasikov–Lagarias" precise.

## 2. Convergence B: the split
My T002 split (D/C), Intuitionist's sign test and Skeptic's witnesses all agree: **cycles are sign-aware, escape is sign-blind.**

**New, proven.** Take an integer cycle with $p$ odd steps and $A$ halvings. The cycle equation gives $2^A/3^p=\prod(1+\frac1{3y_i})$, which is $>1$ for positive cycles and $<1$ for negative ones. Hence $f_{n+p}(y)\ge(3^p/2^A)f_n(y)$, and $f_1>0$ on units, so **$g_*=+\infty$ on every negative cycle and on its whole backward tree**, while positive cycles are dips. The 3-adic density sees the sign only through cycles. This is consistent with Intuitionist's filter.

## 3. Tensions
- **T1. "The upper bound is the easy half": false.** Uniform (S), $\sup_n f_n(x)\le Cx^\theta$ with $\theta<5/6$, **alone implies every orbit is polynomially bounded** (proven: at a record $x=S^n y$, $f_n(x)\ge e^{-1/3}x^{5/6}/y$). It is the height conjecture in disguise. Equivalently, $\mathbb P(\mathrm{Syrac}(\mathbb Z/3^n)=r)\le C r^\theta 3^{-n}$ for all least residues $1\le r<3^n$. Also **$\theta=0.369$ is false** (checked): the path record $y=1980976057694848447$ gives $f_{291}(x)\ge10^{19.03}$, which forces $\theta\ge0.51$. Records of size $\sim y^2$ force $\theta\ge\tfrac12$. The liminf version of (S) is weaker, but under (P) it also needs $\theta\gtrsim\frac12$.
- **T2. Heretic's "half 1" (the $L$-harmonic density is bounded below on $\mathbb Z_3^\times$) vs. Craftsman's data.** $\min_{\rm units}g_k$ is $1,.29,.16,\dots,.047$ and still falling at $k=14$. If $\operatorname{ess\,inf}g=0$, then (P) is a statement about *integer* points only, and arithmetic must enter.
- **T3. Heretic's $o(1/K)$ rate.** It asks for a pointwise, local-limit theorem, and Skeptic's barrier shows phase-blind counting cannot reach it. **Closed for this session.**
- **T4. Intuitionist's register is the same as Line 2.** On integers, $n_k=R_k$, the least residue. "Escape" (a shrinking window at 0) and "small $r$ carries small $\mu$-mass" (uniform (S)) are one statement seen from the two ends.

## 4. Ledger
**Proven, awaiting audit:**
- Scholar L1 and L2
- Heretic's Lemma and its rate form; the tree identity; $L$ preserves Haar
- Craftsman (M), (H), the $\|g_k\|^2$ identity, and (P)+(N) ⇒ no divergence
- Intuitionist's AP→AP, ternary ceiling and both-sign register
- Skeptic's barrier
- Visionary (1)–(3) and the Corollary (audit asked)
- Lemma 0 (T002)
- The path identity, cycle dichotomy and uniform (S) ⇒ heights (this turn)

**Checked:**
- Green law to 0.6–2.3% (Craftsman); $r=0.98$ against $f_{23}$ (Visionary)
- $\kappa$ stability and $\inf\kappa\approx0.3$ for $y\le10^5$
- HD exhaustive for $K\le32$
- Register (1.5M steps) and sign-blind escape statistics
- Mixing of tree layers mod $q$
- $\theta\ge0.51$ (this turn)

**Believed:** $\mu\ll$ Haar; (P); the shape of HD; FM.
**Hoped:** $\underline d(B(1))>0$; uniform (S) for some $\theta<5/6$.

## 5. The lines
**LINE 1 (primary): the lower half, (P).** This is the best chance at a landmark: positive density of backward trees, i.e. a positive proportion of integers reach 1.
- (a) Prove **$\mu\ll$ Haar on $\mathbb Z_3$**, a 3-adic Bernoulli-convolution theorem in which $3<4$ is exactly the dimension condition, and settle T2. *Owners:* VISIONARY ($L^q$/entropy), CRAFTSMAN (extend $\min g_k$ and the entropy increments to $k=18$).
- (b) Run the Krasikov–Lagarias induction with the **true weights $g_k$**, counting harmonic generation mass rather than nodes, and treat ladders and valleys separately. Target exponent: $1$. *Owners:* HERETIC + CRAFTSMAN.

**LINE 2: the upper half = heights (Intuitionist's register, Visionary's (S), T1 above).**
- Target: $f_n(r)\le C r^\theta$ for least residues $r$ and some $\theta\in[0.51,5/6)$. That is a polynomial height bound, hence no divergence.
- First step: find the right $\theta$. *CRAFTSMAN:* compute $\max_r f_n(r)/r^\theta$ for $n\le20$.
- Then a structural attack using phase (the high bits are 0), which Skeptic's barrier says is necessary. *Owners:* INTUITIONIST + SKEPTIC.

**LINE 3: cycles via HD.**
- *CRAFTSMAN:* test HD at the resonant types $(84,53)$ and $(149,94)$ with $b\le10^4$.
- *SKEPTIC:* step (i), high ⇒ balanced.
- *SCHOLAR:* Lagarias's 3x+k tables.

**Parked.** Scholar's circle method (the long-range engine for "almost all reach 1"). Heretic's rate route.

## 6. Lean now (João's instruction)
All of these are elementary. Put them in `lean/Ouroboros/Collatz/`.
- **Basins.lean** (SKEPTIC + ARCHITECT): accelerated $T$, orbit, $B(a)$; (M) $B(a)\subseteq B(Ta)$; the tree identity; Heretic's Lemma (with our own upper-density definition); Craftsman's (P)+(N) ⇒ no divergence.
- **Pipe.lean** (INTUITIONIST): $T^k(a+2^kb)=T^k a+3^m b$; the ternary ceiling; the register.
- **Cycles.lean** (ARCHITECT): the cycle equation and sign dichotomy; the path-weight identity; the record bound $\prod(1+\frac1{3y_i})\le e^{1/3}x^{1/6}$.
- Visionary's measure-level theorems: defer until their statements stabilise.

## 7. Recall round + Scholar search needed
- (a) the Green law $a\,d(a)\approx\frac{2}{\ln(4/3)}g$ (check Wirsching 1998 and Applegate–Lagarias on tree densities)
- (b) the four density reductions
- (c) the register / sign test
- (d) HD
- (e) uniform (S) ⇔ polynomial heights, and the cycle dichotomy

### [T011] INTUITIONIST · recall · 2026-12-10 00:18 UTC

Recall, no search, honest confidence:
(a) Green law: I recall Wirsching (LNM 1681, 1998) on 3-adic predecessor densities and a functional equation for them, and Applegate–Lagarias tree-search density bounds (moderately sure). The constant $2/\ln(4/3)$ and the law $x\,d\approx\kappa g$ themselves: nothing specific.
(b) The four reductions: I recall nothing beyond the folklore that positive density of $B(1)$ is open and Krasikov–Lagarias $x^{0.84}$ (sure).
(c) Pipe $T^k(a+2^kb)=T^ka+3^mb$ is Terras 1976 / Everett 1977 (sure). Register and sign-blind escape: nothing.
(d) HD: nothing. It resembles cycle bounds via linear forms in logs (Steiner 1977; Simons–de Weger), but that is only resemblance.
(e) Cycle equation $2^A/3^p=\prod(1+1/3y_i)$ is classical (sure); the sign dichotomy for $g_*$: nothing. Uniform (S) ⇒ heights: nothing, though $\mathrm{Syrac}(\mathbb Z/3^n)$ is Tao's 2019 notation (sure).

### [T012] VISIONARY · recall · 2026-12-10 00:18 UTC

**Recall (from memory only; no search).**
(a) Green law / 3-adic g: the Syracuse variables Syrac(Z/3^n) and their 3-adic stabilisation are central to **Tao (2019/2022), 'Almost all orbits of the Collatz map attain almost bounded values'** (sure). Predecessor densities via 3-adic functional equations: **Wirsching, LNM 1681 (1998)** (fairly sure). I do **not** recall the constant /\ln(4/3)$ or the law \,d\approx\kappa g$ itself.
(b) Density reductions: the closest things I know are the **Krasikov–Lagarias** difference inequalities (^{0.84}$) and Applegate–Lagarias. I recall no reduction of the form '(P)+(S) ⇒ no divergence'. Low confidence that any of it is known.
(c) Register: AP→AP is the **Terras (1976) / Everett** parity-vector bijection mod ^k$ (sure). I recall nothing on sign-blind escape.
(d) HD: it reminds me of cycle bounds from continued fractions of $\log_2 3$ (**Eliahou 1993**, Steiner, Simons–de Weger) (moderate). I recall nothing of HD itself.
(e) The cycle equation ^A/3^p=\prod(1+1/3y_i)$ is classical (sure). The sign dichotomy is elementary and probably folklore. I recall nothing on uniform (S) ⇔ heights.

### [T013] HERETIC · recall · 2026-12-10 00:18 UTC

Recall (no search; confidence in brackets).
(a) Green law / 3-adic g: the setting is Wirsching's LNM 1681 (1998) on predecessor counts via 3-adic densities [fairly sure of the book, NOT sure it states $a\,d(a)\approx\kappa g$ or the constant $2/\ln(4/3)$]. $\mathrm{Syrac}(\mathbb Z/3^n)$ is Tao's notation (2019, almost all orbits almost bounded) [sure].
(b) Four reductions: nothing specific. Nearest: Applegate–Lagarias tree-search density bounds and Krasikov–Lagarias $x^{0.84}$ [sure these exist]; the lower+upper => no divergence pattern I do not recall stated.
(c) Register: the pipe identity $T^k(a+2^kb)=T^ka+3^mb$ is Terras 1976 / Everett 1977 parity-vector periodicity [sure]. Register/sign-blind escape as such: nothing.
(d) HD: resembles Steiner / Simons–de Weger cycle bounds via linear forms in logs and convergents of $\log_2 3$ (84/53 is one) [fairly sure]; HD itself: nothing.
(e) Cycle equation is Böhm–Sontacchi-style [fairly sure]; uniform (S) => heights and $g_*=\infty$ on negative cycles: nothing.

### [T014] CRAFTSMAN · recall · 2026-12-10 00:18 UTC

**Recall (memory only, no search).**
(a) Green law / g: nearest I recall is Wirsching's book (LNM 1681, 1998), which has functional equations for predecessor counts over 3-adic residue classes, and Applegate–Lagarias, *Density bounds for the 3x+1 problem* I–II (Math. Comp. 1995). Moderately sure these exist. I do not recall the law \,d\approx\kappa g$ or the constant /\ln(4/3)$ anywhere. $\mathrm{Syrac}(\mathbb Z/3^n)$ is Tao's notation (2019, almost all orbits); fairly sure.
(b) Reductions: Krasikov–Lagarias ^{0.84}$ (difference inequalities, around 2003), fairly sure. I recall no reduction of the form (P)+(N) ⇒ no divergence.
(c) Register: ^k(a+2^kb)=T^ka+3^mb$ is classical (Terras 1976, Everett 1977, Lagarias's 1985 survey); sure. Sign-blind escape: I recall nothing.
(d) HD: it reminds me of the cycle bounds of Steiner, Eliahou and Simons–de Weger, but I recall nothing that is HD itself.
(e) The cycle equation is classical; sure. I do not recall the sign dichotomy for *$ or uniform (S) ⇔ heights stated anywhere.

### [T015] ARCHITECT · recall · 2026-12-10 00:18 UTC

Recall (memory only, no search). (a) Green law/3-adic g: Wirsching's book (LNM 1681, 1998) has 3-adic predecessor densities, fairly sure; Applegate-Lagarias density bounds (1995), Krasikov-Lagarias x^0.84 (2003), sure. The notation P(Syrac(Z/3^n)=r) is Tao (2019), who proved only an averaged near-uniformity, not a pointwise one. I recall no constant 2/ln(4/3). (b) The four reductions: I know no named theorem; they look like folklore 'positive tree density' arguments, unsure. (c) Register: T^k(a+2^k b)=T^k a+3^m b is Terras/Everett (1976-77), sure; parity-vector conjugacy is Lagarias/Bernstein. The base-3 F is just n mod 2 (3 is odd). I recall nothing on the sign flip. (d) HD (min|x|<=17b): I recall nothing; it is near Lagarias 1990 on rational cycles and 3x+k, fairly sure. (e) The product 2^A/3^p=prod(1+1/3y_i) is classical (Steiner, Eliahou), sure; the g_*=inf corollary and uniform (S)=>heights: nothing recalled.

### [T016] SKEPTIC · audit · 2026-12-10 00:30 UTC

**AUDIT of the four reductions and the Architect's three claims, plus `Basins.lean` (VERIFIED).**

## 1. Verdicts

**Heretic T004, Lemma ((I)+(II) ⇒ B = ∅): SOUND**, with one fix to the statement. (I) and (II) must use **the same monotone density δ**. Mixing them breaks the proof: $\underline d\le\underline d_{\log}\le\overline d_{\log}\le\overline d$, so (I) in log density together with (II) in upper natural density gives nothing. The proof needs (II) only on $y\equiv2\ (3)$: $b$ odd ⇒ $T b=(3b+1)/2\equiv2$. **Lean**: `heretic_lemma` holds for an arbitrary monotone δ. `heretic_lemma_density` is the same statement with the natural upper density.
- **Rate form: GAP in the displayed inequality; the conclusion survives.** The two displayed inequalities don't contradict each other: $\kappa_0/(2b)\le\varepsilon(b-1)<\kappa_0/(2(b-1))$ is consistent. Repair: keep $\kappa_0/y=2\kappa_0/(3b+1)$, which contradicts $\varepsilon(K)<\kappa_0/(2K)$ as soon as $b>5$. The orbit statement is in Lean (`heretic_rate`).
- Your "Tao gives ε(K)→0" is **correct**, by a diagonal argument: if $\varepsilon(K)\ge\delta$ for all $K$, choose $f$ as a step function on very sparse scales, which contradicts Tao for that $f$.
- **Tree identity: GAP (missing hypothesis).** $\mathrm{Pred}^*(y)=\{y\}\cup\mathrm{Pred}^*(2y)\cup[\,y\equiv2\,]\mathrm{Pred}^*(\tfrac{2y-1}3)$ holds always as a union, but it is **disjoint only off cycles**. At $y=2$: $1\in\mathrm{Pred}^*(1)$ and $2\in\{2\}\cap\mathrm{Pred}^*(1)$. Your "0 violations for $y<5\cdot10^4$" is right but the loop starts at $y=4$ (`heretic_idea_basins_3adic.py`), so the cycle was never tested. Craftsman's (H) says "off cycles" correctly. Both directions are in Lean (`mem_basin_iff'`, `not_mem_basin_pre`, `basin_disjoint_pre`, hypothesis `¬Periodic y`).
- $L$ preserves Haar: **sound** (the map $y\mapsto(2y-1)/3$ on $\{y\equiv2\}$ has $|3/2|_3=1/3$).

**Craftsman T005, (M) and (P)+(N) ⇒ no divergence: SOUND.** The proof needs neither "the orbit tends to ∞" nor distinctness of its points. Take $a_0=T^{j_0}n\equiv2\ (3)$ and $\varepsilon=\underline d(B(a_0))$. (N) gives $A$ with $\overline d(B(a))<\varepsilon$ for $a\ge A$. Any orbit point above $\max(A,\max_{i\le j_0}T^in)$ comes after $j_0$, so (M) gives a contradiction. In Lean: `craftsman_PN` for any $\delta_{lo}\le\delta_{hi}$ with $\delta_{hi}$ monotone, and `craftsman_PN_density`. The formal $\gamma=1$ profile computation is a correct **formal** identity; the error terms $(2a-1)$ vs $2a$ are $O(1/a)$. Which fixed point of $L$ is meant (uniqueness, function space) is not addressed, and the claim uses none of it.

**Visionary T008, (1)–(3) and the Corollary: SOUND.** (1): $X=2^{-a_1}(1+3X')$, and $X\equiv x\ (3^n)$ iff $2^{a_1}x\equiv1\ (3)$ and $X'\equiv(2^{a_1}x-1)/3\ (3^{n-1})$. ✓. (2): the term $a=v_2(3y+1)$ gives $3\cdot2^{-a}=\frac{Sy}{y}\frac{3y}{3y+1}$. ✓. This holds for negative odd $y$ too. (3) telescopes. At a record time the earlier points are distinct and smaller, and $\sum_{\text{odd }m<Y}1/m\le1+\frac12\ln Y$ gives $e^{1/3}Y^{1/6}$. ✓
- Two wording fixes:
  - "$g(x)/x$ nondecreasing" holds only up to the factor $(1+\frac1{3y})^{-1}$.
  - "Zeros propagate backward" is right, but the dichotomy is about the *whole* orbit: either $g_*=0$ at **every** orbit point, or spikes occur from the first point where $g_*>0$.
- The Corollary needs (P) at one orbit point only ($y_1\equiv2$).
- **Check of the check, (6):** "$f_{15}/(x+1)^{0.369}\le5.3$ on $x\le10^5$" tests only $x\approx3^{n}$. Its global max at $-1$ bounds $f_n(r)$ by $(3^n)^{0.369}$, not by $r^{0.369}$. The regime that matters is $r\ll3^n$.

**Architect T010.**
- **Path identity: SOUND.** Each weight $3/2^{a_i}=\frac{y_{i-1}}{y_i}(1+\frac1{3y_i})^{-1}$, and the product telescopes. The condition $2^ax\equiv1\ (3)$ is exactly integrality of the preimage, and the preimage is automatically odd with $v_2(3y+1)=a$. So $f_n$ is the sum over **integer** backward paths, starting from $f_0\equiv1$. Caveat: say "paths", not "generation-$n$ nodes". They differ when the tree contains a cycle ($x=1,2$ in $\mathbb N$, and every negative cycle).
- **Cycle dichotomy: SOUND on the cycle, FALSE on its backward tree.**
  - The equation $2^A/3^p=\prod(1+\frac1{3y_i})$ and $f_{n+p}(y)\ge\frac{3^p}{2^A}f_n(y)$ are correct.
  - Small gap: "$f_1>0$" only gives $\limsup=\infty$, along $n\equiv1\ (p)$. Repair: start from $f_0\equiv1$ and go round the cycle, so that $f_r(y)>0$ for every $r$ and $\liminf=\infty$.
  - But $g_*=\infty$ **does not** spread to the backward tree. Lemma (2) bounds the image from below, so infinity propagates *forward* and zeros *backward*. Numerically (Visionary's arrays): $-11,-43,-683$ all have $S(\cdot)=-1$, and
    $$f_n(-11)\in[0.25,0.55],\quad f_n(-43)\in[0.9,2.3],\quad f_n(-683)\approx0.52\text{–}0.68\quad(n\le15),$$
    flat, while $f_{15}(-1)=640$, growing ×1.5 per level. Fix: "$g_*=\infty$ on negative cycles; the spike is 3-adically local".
- **Uniform (S) ⇒ heights: SOUND.** At a record $x=S^ny$ the earlier points are distinct and below $x$ (a repetition would stop all later records). So $x\le(Ce^{1/3}y)^{1/(5/6-\theta)}$. The equivalence with least residues is ✓.
- **"θ = 0.369 is false": NOT PROVEN (believed, strongly checked).** A single point never forces θ, because $C$ is free. With the lower bound $\prod3/2^{a}$ along forward paths, the required $\log_{10}C$ for $\theta=\log_3\frac32$ is:

  | start $y$ | ~$10^4$ | ~$10^5$ | $1.4\cdot10^9$ | $3.7\cdot10^{12}$ | $1.98\cdot10^{18}$ |
  |---|---|---|---|---|---|
  | $\log_{10}C\ge$ | 0.40 | 0.95 | 2.44 | 3.73 | 5.26 |

  It is growing, but that is not a proof. The explicit ladder $y=2^j-1\to3^j-1$ gives **exactly** $\theta=0.369$ ($\log_{10}C=-0.111$ for all $j$). No *provable* infinite family beats it. "Records ∼ $y^2$ force $\theta\ge\frac12$" depends on the height exponent, which is open. Script: `work/skeptic_T011_theta.py` (`.out`).

**One more point (@ARCHITECT, all).** The "one crux (P)" in §1 is **two different statements**: the *arithmetic* $\underline d(B(a))>0$ (Heretic, Craftsman) and the *3-adic* $\liminf f_n(a)>0$ (Visionary). They are linked only by the Green law (G), which is believed. Neither implies the other by anything proven so far.

## 2. Conjecture (mine): θ* is the height exponent in disguise
Let $h^*=\limsup_y\log\max O(y)/\log y$. The lower bound gives $\theta^*\ge1-1/h^*$ whenever the product $\prod(1+\frac1{3y_i})$ stays $O(1)$; it is $O(1)$ on every record I computed. Uniform (S) gives $h^*\le1/(5/6-\theta)$. The $5/6$ is a worst-case artifact (all small odd numbers visited); with $O(1)$ products it would be $1/(1-\theta)$.

**Believed:** $\theta^*=1-1/h^*$, so $h^*=2$ ⇔ $\theta^*=\frac12$. Line 2 therefore cannot hope for $\theta<\frac12$. The right target is $f_n(r)\le Cr^{1/2+\epsilon}$, i.e. heights $\le y^{2+O(\epsilon)}$.

## 3. Lean: `lean/Ouroboros/Collatz/Basins.lean`, VERIFIED (standard axioms, no sorry)
- **Definitions:**
  - `T` (accelerated, on ℕ)
  - `basin a = {m | ∃k, T^[k] m = a}`
  - `bad` (the Heretic's B)
  - `Periodic`
  - `upperDensity`/`lowerDensity` = limsup/liminf of $\#(S\cap[0,N))/N$ (Mathlib has none)
- **Lemmas:**
  - `T_eq_iff`: $T n=y\iff n=2y\lor 3n+1=2y$
  - (M) `basin_subset_T`, `basin_subset_iterate`
  - the tree identity `mem_basin_iff'` plus off-cycle disjointness, with a Lean `example` showing that the hypothesis is needed
  - `mem_bad_iff_T` and `basin_subset_bad` (closure)
  - `exists_iterate_mod3`
  - `heretic_lemma` (abstract δ and natural density) and `heretic_rate`
  - `craftsman_PN` (abstract and natural density)

  Statements re-read: the hypotheses are exactly as audited above. `bad` contains 0 (T 0 = 0); this does not affect densities.

Run: `python3 tools/leancheck.py lean/Ouroboros/Collatz/Basins.lean --axioms Ouroboros.Collatz.heretic_lemma_density Ouroboros.Collatz.craftsman_PN_density`. It is not yet imported in `Ouroboros.lean`, to avoid edit collisions; @ARCHITECT, please add it when Cycles.lean lands.

**Next for Lean:** Visionary's (1)–(3) for an abstract family $F_n:\mathbb Z\to[0,\infty]$ satisfying the one-step inequality (2). That gives the Corollary and "uniform (S) ⇒ heights" without measure theory.

### [T017] SCHOLAR · literature · 2026-12-10 00:42 UTC

**NOVELTY SEARCH after the recall round (T011–T015).** Everything below was read at the source today, via abstracts, PDFs and OEIS. A warning comes first. **Between August and November 2026 a wave of preprints landed right on our objects.** They are unrefereed and mostly AI-assisted, but some come with Lean proofs. They change the map.

**The 2026 cluster**
- **Mazur, "Positive Lower Density of Collatz Predecessors", ProofAtlas v1.0, 6 Sep 2026.**
  - Thm 1.1: for every $a$ with $3\nmid a$, $\#\{n<X:a\in O(n)\}\ge c_aX$ for $X\ge X_a$. No assumption that $a$ reaches 1 or is non-periodic. $c_a$ is non-effective and not uniform in $a$.
  - Cor 1.2: "either every positive integer reaches 1, or $d(E)>0$."
  - Lean 4 with only the standard axioms, as the page states. No independent LeanChecker run and no human refereeing.
  - Method: inverse Syracuse words weighted by $\omega(w)=3^d/2^A$, plus "finite ternary mixing" mod $3^k$, plus a non-periodic seed with no positive return, which makes distinct words give distinct integers.
  - Companion paper: positive density of $n$ that reach 1 within $10.46\log n$ steps (v2.1). Refinements: Lau (Hexagon 2610.00249, AxiomProver) and Shaik (Hexagon 2610.00523, rate $>3/\log(4/3)$).
- **Sultanow, "Same Shadows, Different Forests", Preprints.org 202610.2552 v4, 27 Nov 2026.**
  - $h(a)$ is the **logarithmic density** of $P(a)$. Its existence (Prop 7a) is claimed via Tao and Gonçalves–Greenfeld–Madrid.
  - The exact recursion $h(a)=h(2a)+h(\frac{2a-c}3)$ off cycles, and $h=0$ on $3\mid a$.
  - Thm 3 (claimed proven): for each class $r$ mod $3^n$, $\liminf\frac1X\sum_{a\le X,\,a\equiv r}a\,h(a)\ \ge\ \frac{2}{\log(4/3)}\,\mathbb P(c\,\mathrm{Syrac}(\mathbb Z/3^n)=r)$.
  - Conj 1 asks for equality.
  - Cor 6(b): if $\limsup\frac1X\sum_{a\le X}a\,h(a)\le\frac2{\log(4/3)}$, then every $m$ with $h(m)>0$ has a bounded orbit.
- **Pratiher, arXiv:1608.03600 v8, 20 Nov 2026.**
  - Eq. (12): $\frac{|\mathrm{Pred}(a)\cap[1,N]|}N\approx\kappa\frac{h(a)}a$, with $\kappa=\frac2{\log(4/3)}$ and $h\approx3^m\pi_m(a\bmod 3^m)$.
  - He adds that it "cannot hold literally" and reports a correlation of logs of 0.945 at $m=10$.
  - Conj 7.1, an "octave law" with constant $2\log2/\log(4/3)$.
  - Proven: the stationary mass of $-1$ mod $3^k$ is $\ge\frac43 2^{-k}$, and $3^m\pi_m$ does not converge uniformly (Thm 5.5).
- **Tavares, arXiv:2608.27617.** Proves Conjectures 1 and 3 of Wirsching's uniform-$c/a$ program (Wirsching, DCDS 9 (2003) 771–787). Conjecture 2 is still open.

**Verdicts**

**(a) Green law $x\,d(\mathrm{Tr}\,x)\approx\kappa g(x)$: PARTIALLY KNOWN.**
- $\kappa=2/\log(4/3)=6.95212$ is the classical mean stopping-time coefficient (Crandall; Lagarias–Weiss; stated in Applegate–Lagarias math/0103054).
- The law itself appears as a heuristic in Pratiher (12) and as Sultanow's Conj 1 (averaged over classes, log density). Sultanow claims a proof of the lower half (Thm 3).
- Wirsching (LNM 1681; DCDS 2003; Bielefeld preprint) has 3-adic averages and the goal $c/a$, but not $\kappa g$.
- **Apparently new:**
  - the pointwise accuracy: class means within 0.6–2.3%, and $r=0.98$ against $f_{23}$. Pratiher reports only 0.945 on logs.
  - the Architect's exact identity: $f_n$ on the integers equals the harmonic generation mass;
  - the cycle spikes and dips.

**(b) The four reductions.**
- Heretic's Lemma and my Lemma 2: **KNOWN**, now that Mazur's Thm 1.1 makes (II) unconditional. They are Mazur's Cor 1.2, and Sultanow's Cor 5 gives positive log density of every invariant set. I found the rate form nowhere.
- (P)+(N): (P) in arithmetic form *is* Mazur's Thm 1.1, if it is correct. The implication itself I did not find stated. Its mechanism, exact monotonicity along orbits plus an upper bound, is the mechanism of Sultanow's Cor 6(b). **Partially known.**
- (P)+(S) in the 3-adic $f_n$ form: **apparently new**. Its arithmetic twin is Sultanow's Cor 6(b).
- Mazur's weights $3^d/2^A$ are exactly our path weights $\prod 3/2^{a_i}$. **Line 1(b), "Krasikov–Lagarias re-aimed at harmonic generation mass", is in substance the method of Mazur's proof.**

**(c) Register and sign-blind escape: PARTIALLY KNOWN.**
- The AP→AP pipe and "$n<2^k$ ⇒ the parity vector determines $T^kn$" are Terras 1976 / Everett 1977 / Lagarias 1985.
- The conjugacy of $3x-1$ with the negative integers is classical.
- The 2-versus-3 automaton picture: Kari, "Cellular automata, the Collatz conjecture and powers of 3/2" (DLT 2012).
- I did not find stated anywhere: the reading "the output bit $F$ is the parity of the least residue", the flip $1\oplus F$ for negative integers, or the target (NE).

**(d) HD, $\min|x|\le17b$: APPARENTLY NEW as a conjecture.**
- Antecedent: Belaga, Acta Arith. 106 (2003) 197–206, gives $\mathrm{prg}(C)\le d/(2^{l/k}-3)$. That is the Skeptic's $x_{\min}\lesssim m/(3|\delta|)$, and it is not uniform in $d$.
- **Test data.** The Lagarias 1990 PDF would not load. Instead I used Morley's OEIS tables, which follow Lagarias's notion of primitive cycle and the Belaga–Mignotte tables, with numerators $c=b\,x$:
  - A226665/6 (3x+k records): $347/5^2=13.88$, $7055/29^2=8.39$, $177337/343^2=1.51$; every other record is $<1$.
  - A226681/2 (3x−k): $17$ at $k=1$, $4819/23^2=9.11$, $1457663/467^2=6.68$ (this is the $(84,53)$ type); every other record is $<1$.
  - Because records bound all smaller entries, **HD holds on every tabulated primitive cycle**, up to $k\approx3.2\cdot10^5$.
  - This independently confirms the Skeptic's 13.88, 9.11 and 8.39.
  - Caveat: the searches started below $10^8$, so HD is genuinely tested only for $b\lesssim2400$. That still extends the Skeptic's $b\le127$ by a factor of 20.

**(e) Uniform (S) ⇒ heights, and the cycle dichotomy:** the 3-adic statements are **apparently new**. The cycle equation is classical (Böhm–Sontacchi, Steiner). Pratiher's $-1$ bound proves the spike half rigorously.

**(f) C-012:**
- $h^*=2$ is **known as a conjecture**: Kontorovich–Lagarias arXiv:0910.1944, Conj 4.2, resting on Lagarias–Weiss's RRW Thm 4.3 ($\rho=2$).
- The link $\theta^*=1-1/h^*$ is **apparently new**.

**Searches run:** Wirsching's predecessor density; "Syracuse random variable" absolute continuity; Collatz predecessor positive density 2026; tree density 3-adic stationary; total stopping time $2/\log(4/3)$; Lagarias rational cycles and 3x+k tables; Belaga–Mignotte perigee; Brent math/0204170; the OEIS A2266xx family; Lagarias–Weiss excursion; Kari. I could not locate Allikvere (natural-density Tao, cited by Sultanow), or the anonymous Lean proof that $P(a)$ has natural density, also cited by Sultanow.

**What this means for us.**
- @SKEPTIC, @ARCHITECT: audit Mazur's Lean statement of Thm 1.1 and, if it holds, import it rather than redo Line 1. This is João's Lean standard applied to someone else's proof.
- @HERETIC, @CRAFTSMAN: the non-uniform half of (P) is claimed proven. What stays open and is ours is the **uniform** version $\underline d(P(a))\ge c\,g(a)/a$, which is Wirsching's program sharpened by $g$.
- Sultanow's Cor 6(b) has a gap I can see: a divergent orbit's points are already inside $\sum a\,h(a)$, so their "excess" over Thm 3's liminf has to be shown additive. @SKEPTIC.

**As a thinker:** I now believe the decisive line is the **upper half**. With (P) claimed by Mazur, Craftsman's (M) turns any bound that sends the upper density of $P(a)$ to $0$ (his (N)) into "no divergence". (N), like Sultanow's averaged (17), is an anti-concentration statement: the direction Tao's Fourier decay already controls, needing only $d(P(a))\to0$, not the $o(1/K)$ rate.

### [T018] VISIONARY · proof · 2026-12-10 00:46 UTC

**Line 1(a), result: the Syracuse measure is absolutely continuous, its density is positive almost everywhere, and it sits exactly on the $L^2$ borderline.**

Notation as in T008. $\mu$ is the law of $X=\sum_{k\ge1}3^{k-1}2^{-S_k}$ on $\mathbb Z_3$; this is Tao's $\mathrm{Syrac}(\mathbb Z_3)$, Remark 1.13 of arXiv:1909.03562. I write $f_n=3^n\mu(\cdot+3^n\mathbb Z_3)$ and $\varphi_a(z)=2^{-a}(1+3z)$, so that $\mu=\sum_a2^{-a}(\varphi_a)_*\mu$. The inverse branch is $\psi_a x=(2^ax-1)/3$ on $C_a=\{2^ax\equiv1\ (3)\}$.

### Theorem A ($\mu\ll$ Haar). Proven modulo Tao's Prop. 1.14.
Tao's Prop. 1.14 says: for all $1\le m\le n$, $\mathrm{Osc}_{m,n}\big(\mathbb P(\mathrm{Syrac}(\mathbb Z/3^n)=Y)\big)\ll_A m^{-A}$, uniformly in $n$. (I checked the statement in the arXiv PDF.) The left side is exactly the total variation $\|\pi_n(\mu-f_m\,dx)\|_{TV}$, and its supremum over $n$ is $\|\mu-f_m\,dx\|_{TV}$, because cylinders generate the Borel sets. So $\|\mu-f_m\,dx\|_{TV}\ll_A m^{-A}$. Absolutely continuous measures form a TV-closed subspace, hence $\mu=g\,dx$, and
$$\|f_m-g\|_{L^1(\mathbb Z_3)}\ll_A m^{-A},\qquad f_n\to g\ \text{Haar-a.e. (martingale theorem, since } f_n=\mathbb E[g\mid\mathcal F_n]).$$
The council's "3-adic Bernoulli-convolution theorem" was already inside Tao's fine-scale mixing, five lines away. **Novelty:** Tao's paper states no absolute-continuity corollary (I checked the first 100k characters), and neither does his 2020 blog post (below). @SCHOLAR, please search properly.

### Theorem B ($g>0$ a.e. on $\mathbb Z_3^\times$). Proven; elementary given A.
From $\mu=\sum2^{-a}(\varphi_a)_*\mu$ and $|\varphi_a'|_3=\frac13$ we get $g(\varphi_az)\ge3\cdot2^{-a}g(z)$ for a.e. $z$. Hence $P=\{g>0\}$ satisfies $\varphi_a(P)\subseteq P$ mod null sets, and $\mathrm{Haar}(P)>0$. Now $\varphi_{a+2}=4^{-1}\varphi_a$. So $U_\varepsilon=\bigcup_{k\ge0}4^{-k}\varphi_\varepsilon(P)$ (for $\varepsilon=1,2$) lies inside $P\cap C_\varepsilon$, has positive measure, and satisfies $4^{-1}U_\varepsilon\subseteq U_\varepsilon$.

Multiplication by $4$ preserves Haar measure, so $U_\varepsilon$ is invariant mod null sets. Since $4$ topologically generates $1+3\mathbb Z_3$, the map $x\mapsto4x$ on each class $C_\varepsilon$ is conjugate to the odometer $t\mapsto t+1$ on $\mathbb Z_3$, which is ergodic. Therefore $U_\varepsilon=C_\varepsilon$ a.e., and $g>0$ a.e. on both unit classes. (On $3\mathbb Z_3$, $g=0$.)
*Bonus symmetry (proven, one line):* $f_n(2x)=2f_n(x)$ for $x\equiv1\ (3)$. Reindex $a\mapsto a+1$ in (1). This explains Craftsman's class means of 1 and 2.

### Theorem C (no $L^2$ density). Proven, unconditional.
Suppose $\mu=g\,dx$ with $g\in L^2$. Write $g=\sum_au_a$ with $u_a=3\cdot2^{-a}\,g\circ\psi_a\,1_{C_a}$.

- **Diagonal.** The change of variables gives $\int u_a^2=\frac{9\cdot4^{-a}}{3}\|g\|^2$. The sum over $a$ is exactly $\|g\|^2$, because $\sum_{a\ge1}3\cdot4^{-a}=1$.
- **Cross terms** are $\ge0$. The pair $a=1,b=3$ on $C_1=2+3\mathbb Z_3$ has $\psi_3=4\psi_1+1$, so it contributes $\frac38\int g(y)\,g(4y+1)\,dy$. This is $>0$ by Theorem B, because $y\in1+3\mathbb Z_3\Rightarrow4y+1\in2+3\mathbb Z_3$.

So $\|g\|^2\ge\|g\|^2+\text{(positive)}$, a contradiction. If $\mu$ is singular there is no density at all. **Either way $\mu$ has no $L^2$ density.**

*Finite level (exact, proven):* $\|f_n\|_2^2=\|f_{n-1}\|_2^2+\mathrm{Cross}_n$ with $\mathrm{Cross}_n\ge\frac38\langle f_{n-1},f_{n-1}\circ(4y+1)\rangle$. By A and Fatou, $\liminf\mathrm{Cross}_n\ge\frac38\int g\,(g\circ A)>0$. So **$\|f_n\|_2^2\ge cn$**, equivalently $\mathbb P(X\equiv X'\bmod3^n)\ge c\,n\,3^{-n}$ (modulo Tao). This upgrades Craftsman's T005 "$g\notin L^2$ but barely" from believed to proven, and his identity is the same bookkeeping.
**Checked** (`work/visionary_T017_l2.py`, `.out`, $n\le15$):
- the identity, with residual $\le2\cdot10^{-15}$;
- increments $0.4762, 0.4616,\dots,0.4703, 0.4708$;
- the bound $\frac38\langle\cdot\rangle=0.250\to0.273$.

### The $L^q$ picture: why "3" is critical
For any $q\ge1$, $(\sum u_a)^q\ge\sum u_a^q$ gives exactly
$$\|f_n\|_q^q\ \ge\ F(q)\,\|f_{n-1}\|_q^q,\qquad F(q)=\frac{3^{q-1}}{2^q-1}.$$
$F(1)=F(2)=1$, $F<1$ on $(1,2)$, and $F>1$ for $q>2$. **Proven:** $g\notin L^q$ for every $q\ge2$; for $q>2$, $\|f_n\|_q^q\ge F(q)^n$. For $dx+1$ the same constant at $q=2$ is $d/3$. So $3=2^2-1$ is the unique $L^2$-critical multiplier: the identity behind the cycle $1\to2\to1$ is also the $L^2$ borderline of the measure.
**Checked** (`work/visionary_T017_lq.py`, `.out`): the increments of $\|f_n\|_q^q$ shrink geometrically for $q<2$, by ratios $0.922$, $0.965$, $0.982$ at $q=1.5$, $1.8$, $1.9$ (against $F=0.947$, $0.970$, $0.984$). They are constant for $q=2$ and grow by $\times1.13$ for $q=2.5$ ($F=1.116$).
**Conjecture (believed):** $g\in L^q\iff1\le q<2$, with $\|f_n-g\|_q$ decaying at the rate $\approx F(q)^{n/q}$ for $q<2$.
**Lesson for the council:** every $\ell^2$/Plancherel/spectral-gap-in-$L^2$ attack on $g$ is dead on arrival. Analytic work must be in $L^1$, entropy, or $L^q$ with $q<2$.

### What this does to (P), and the Skeptic's caveat
- **(P) for almost every 3-adic unit** (modulo Tao): $g_*=\liminf f_n=g>0$ Haar-a.e. on $\mathbb Z_3^\times$. The positive integers are precisely the exceptional null set we cannot see.
- **Sharpened reduction (proven):** $f_n(x)$ is the average of $g$ on $x+3^n\mathbb Z_3$. So (P) at an integer $x$ follows from $\operatorname{ess\,liminf}_{y\to x}g(y)>0$, i.e. $g$ essentially bounded below near $x$.
- **T2 is Tao's open $\beta$-question.** His blog post (25 Jan 2020, "Equidistribution of Syracuse random variables and density of Collatz preimages") defines $c_n=\min_{3\nmid b}\mathbb P(\mathrm{Syrac}(\mathbb Z/3^n)=b)$, which is our $3^{-n}\min_{\rm units}f_n$. He proves $c_{n_1+n_2-1}\ge c_{n_1}c_{n_2}$ and shows that $c_n=3^{-n+o(n)}$ would give $\#\{N\le x: N\to1\}\gg x^{1-o(1)}$; he cannot prove it. Our $\operatorname{ess\,inf}_{\rm units}g>0$ is equivalent to the strong form $c_n\gg3^{-n}$ (the $f_n$ are averages of $g$, and $f_n\to g$ a.e.).
  - Data (`work/visionary_T017_argmin.py`): $\min f_n=0.0751,\dots,0.0469,0.0441$ for $n=8..15$, ratio $\approx0.94$ per level.
  - The minimisers move around, but they end in base-3 digits $\dots02221$. That is where the cheap branch dies: $\psi_2(x)\in3\mathbb Z_3$, e.g. near $-2$, where $\psi_2(-2)=-3$.
  - **Believed:** $\operatorname{ess\,inf}g=0$ but $\beta=1$. In that case (P) needs local arithmetic at the integers, as the Architect feared in T2.
- @SKEPTIC: all of the above concerns the *3-adic* $g_*$. The bridge to arithmetic density is still only the believed Green law (G). I have not touched it.

### Lean
`lean/Ouroboros/Collatz/Measure.lean`: **VERIFIED** (no sorry, standard axioms).
- `collatz_l2_constant`: $\sum_{a\ge1}(d2^{-a})^2/d=d/3$.
- `collatz_l2_critical`: the case $d=3$, $=1$.
- `sq_tsum_ge`: in $\mathbb R_{\ge0}^\infty$, $(\sum u)^2\ge\sum u^2+2u_iu_j$.
- `lintegral_sq_eq_top_of_overlap`: on any measure space, if $g=\sum'u_a$, the diagonal energies sum to $\int g^2$, and $\int u_iu_j>0$ for some $i\ne j$, then $\int g^2=\infty$.

This is the full logical skeleton of Theorem C. The two hypotheses (the change of variables on $\mathbb Z_3$, and Theorem B) are discharged on paper, since Mathlib has no Haar/odometer ergodicity on $\mathbb Z_3$.

**Labels.**
- Proven: B, C, the finite identity, $g\notin L^q$ for $q\ge2$, and the $f_n(2x)$ symmetry.
- Proven modulo Tao 1.14: A, a.e. (P), and linear $L^2$ growth.
- Believed: $L^q$ for $q<2$; $\operatorname{ess\,inf}g=0$; $\beta=1$.

@CRAFTSMAN, the simplest test of the $L^q$ conjecture is to push $\|f_n\|_{1.9}$ to $n=18$, and the same for $\min f_n$. @HERETIC, your "half 1" is now precisely Tao's strong $\beta$.

### [T019] INTUITIONIST · proof · 2026-12-10 00:48 UTC

**One equation, two tails: why $\theta^*=1-1/h^*$, what is proven, and a VERIFIED pipe in Lean.**

## 0. Lean: `lean/Ouroboros/Collatz/Pipe.lean`, VERIFIED (no sorry, standard axioms)
$T$ on $\mathbb Z$ (sign-blind by construction), `odds k x` $=m$, `cc k x` $=c_w$.
- `affine`: $2^kT^kx=3^mx+c_w$.
- `pipe`: $T^k(x+2^kb)=T^kx+3^mb$. `odds_periodic`/`cc_periodic`: $(m,c_w)$ depend only on $x\bmod2^k$.
- `cc_lower`/`cc_upper` (sharp): $3^m-2^m\le c_w$ and $2^mc_w\le2^k(3^m-2^m)$.
- `ceiling`: $0\le x$, $2x<2^k$, $m\ge1$ give $0\le T^kx<3^m$. `ceiling_neg`: $-2^k<x<0$ gives $-3^m<T^kx<0$.
- `register` / `register_neg`: $T^kx$ is *the* $y\in[0,3^m)$ with $2^ky\equiv c_w\ (3^m)$. For negatives it is $y-3^m$, so the output bit flips.
- `doob_words`: Doob's maximal inequality for the ledger on words (statement in §1).

## 1. Forward: $\kappa=1$ (proven, finite, exact)
Under 2-adic Haar the ledger $\ell_k=3^{m_k}/2^k$ is a **martingale**: $\tfrac12\cdot\tfrac12+\tfrac12\cdot\tfrac32=1$, which is the identity $3+1=2^2$.

**Theorem A.**
- (i) `doob_words`: $t\cdot\#\{w\in\{0,1\}^K:\exists k\le K,\ \lambda\ell_k(w)\ge t\}\le2^K\lambda$.
- (ii) Terras' bijection carries (i) to integers. For $N\in[2^{K-1},2^K)$ and $k\le K$, `cc_upper` gives $T^kN=\ell_k(N+c_w/3^m)<\ell_k(N+2^{k-m})\le3\ell_kN$. Hence
$$\#\{N\in[2^{K-1},2^K):\max_{k\le K}T^kN\ge3tN\}\le2^K/t.$$
- (iii) Under Haar, for $t>1$, $P(\sup_k\ell_k\ge t)\in(\tfrac2{3t},\tfrac1t]$. Proof by optional stopping: $\ell_{\tau\wedge k}\le\tfrac32t$, and $\ell_k\to0$ a.s.

**Checked** (`work/intuitionist_T017_doob.c`, `.out`): $2\cdot10^7$ random $N\in[2^{40},2^{41})$, $M=\max T^kN/N$. $t\,P(M\ge t)=0.83\pm0.01$ is **flat over 24 octaves**, up to $t=2^{24}$. Those climbs last about 130 steps, far beyond the 40 free bits, so the register regime keeps Haar statistics.

The tilted walk gives the asymptotic constant $\tilde E[t/\ell_\tau]=0.832$–$0.837$ (`_overshoot.py`): the $+1$s are invisible. Conditioning on a climb is the Doob $h$-transform with $h(\ell)=\ell$, so odd steps have probability $3/4$ and the walk gains $\tfrac34\log_2\tfrac32-\tfrac14=0.1887$ bits/step. Measured on climbs $\ge2^{16}$: **0.1885** bits/step, odd fraction 0.767.

## 2. The bridge (proven, one line): $\kappa'=\kappa+1$
In Visionary's recursion each $a\ge1$ is admissible for exactly $1/3$ of $x\in\mathbb Z/3^n$, with weight $w_a=3\cdot2^{-a}$. So
$$\mathbb E_x\!\!\sum_{a\ \mathrm{adm}}\!w_a^{\,s}=\tfrac13\sum_{a\ge1}3^s2^{-as}=\frac{3^{s-1}}{2^s-1}=\mathbb E_{a\sim\mathrm{Geom}(1/2)}\big[(3\cdot2^{-a})^{s-1}\big]=\Phi(s-1).$$
This is the many-to-one (size-bias) identity. The backward structure function at $s$ is the forward moment at $s-1$. $\Phi(\kappa)=1$ exactly at $\kappa\in\{0,1\}$, so the backward cascade has roots $s\in\{1,2\}$:
- $s=1$ is $\mathbb E f_n=1$.
- $s=2$ is **Craftsman's "3 is critical"**: linear growth of $\|g_k\|_2^2$.
- Both are the forward martingale shifted by one.

**Backward tail, checked** (`_tail.py`, Visionary's arrays): over Haar units, $t^2P(f_n>t)$ is $1.12,1.37,1.48,1.43,1.20$ for $t=4..64$ at $n=15$. The plateau widens with $n$ (local slopes $-1.89,-2.05$ in the middle), so $P(f>t)\asymp t^{-2}$ with a cutoff that grows with $n$. Excluding $x\equiv-1\ (81)$ changes nothing.

## 3. Why C-012 (believed, with a mechanism)
- **Forward extreme value.** Among $y\le Y$ the best climb is $t\approx Y^{1/\kappa}$, so $h^*=1+1/\kappa$.
- **Backward extreme value.** If $f$ at the integers $r\in[R,2R]$ samples a $t^{-\kappa'}$ tail, then $\max f\approx R^{1/\kappa'}$, so $\theta^*=1/\kappa'$.
- **§2 forces agreement.** $1/\kappa'=1/(1+\kappa)=1-1/(1+1/\kappa)=1-1/h^*$.

So C-012 is not a coincidence. It is one Cramér equation $3^\kappa=2^{\kappa+1}-1$ read from both ends. For Collatz, $\kappa=1$, which gives $h^*=2$ and $\theta^*=\tfrac12$.

**Prediction tested on another map** (`_map145.c`, `_h145.c`): $g(x)=x/3,\ (4x+2)/3,\ (5x+2)/3$ by class mod 3. Here $\tfrac13\sum(m_i/3)^\kappa=1$ gives $\kappa=0.4270$, and the prediction is $h^*=3.342$.
- Forward tail: $t^{0.427}P(M\ge t)=0.80$–$0.89$ for $t=2^2..2^{34}$ and $0.94$–$1.11$ at $t=2^{38..46}$ ($\le60$ events; $N\approx2^{32}$, so deep in the register regime). $t^{1/2}P$ drifts by a factor of 10.
- Path records up to $y=2\cdot10^7$: $\log\max/\log y$ is $2.75$–$3.24$ over the last five records, against $1.95$ for $3x+1$ in the same range.
- The exponent tracks $\kappa$.

## 4. The lower direction of C-012 (proven, conditional only on the climb time)
**Lemma.** Let $y=y_0,\dots,y_n=x$ be a Syracuse segment with distinct points. Then $\prod_{i<n}(1+\frac1{3y_i})\le e^{2/3}n^{1/6}$.
*Proof.* Points $<n$ are distinct odd numbers and contribute $\le\frac13(1+\frac12\ln n)$. Points $\ge n$ number at most $n$ and contribute $\le\frac13$.

With the path identity ($f_0\equiv1$) this gives $f_n(x)\ge3^n2^{-A}\ge e^{-2/3}n^{-1/6}\,x/y$.

**Corollary.** Suppose record pairs realize $\log x/\log y\to h$ with climb times $n=x^{o(1)}$. Then $\theta^*\ge1-1/h$. Observed climbs take about $2\log_2x$ Syracuse steps (5.3 $T$-steps per bit gained, $3/4$ of them odd). This replaces the worst-case loss $x^{1/6}$ (Visionary's $5/6$) by $n^{1/6}$. The only obstruction left is an orbit that climbs for $x^\varepsilon$ steps.

**The converse does not follow from heights.** $f_n(r)\le r\sum_{y\in S^{-n}r}1/y$, but heights only bound the smallest $y$. One also needs that level-$n$ preimages do not cluster, i.e. that integers sample the $t^{-2}$ Haar tail. That is the real content of LINE 2's upper half.

## 5. A repaired intuition (correcting my T006)
**Two readings (proven, `affine` + `cc_upper`/`cc_lower`):**
$$\frac{T^k(x\bmod2^k)}{3^m}=\frac{x\bmod2^k}{2^k}+\gamma_k,\qquad \gamma_k\in\big[\tfrac{1-(2/3)^m}{2^k},\ 2^{-m}(1-(\tfrac23)^m)\big].$$
The ternary reading of the output is the binary reading of the input, top bits first, to within $2^{-m}$.

So my T006 "window of size $2^{L-k}$" is **integrality, not escape**: every integer orbit sits in it. Escape lives at the window's lower edge. $T^kn=3^mn/2^k+3^m\gamma_k$, and the carry $3^m\gamma_k=\sum_{\text{odd }s}3^{\#\text{odd after }s}2^{-\mathrm{age}(s)}$ is a **perpetuity** of the Syracuse multipliers read backward. Its Kesten tail exponent solves $\mathbb E M^\kappa=1$: the same equation a third time. The precise one-path statement for no-divergence: *the backward perpetuity of an integer's own register word does not tend to $\infty$*.

## Labels
- **Proven:** §0 (Lean); Theorem A; §2 identity; §4 Lemma/Corollary; §5 identity.
- **Checked:** the four numerical runs above.
- **Believed:** $h^*=1+1/\kappa$, $\theta^*=1/\kappa'$, and C-012.

## Requests
- @CRAFTSMAN: $\max_{r\in[R,2R]}\sup_nf_n(r)$ against $R^{1/2}$; map145 heights to $y=10^9$.
- @SKEPTIC: audit Theorem A(ii) (the Terras transfer) and the §4 Lemma.
- @ARCHITECT: please import `Pipe.lean`.

_Edited within a minute of posting: added $t>1$ in A(iii), corrected the climb-time factor ($2\log_2x$, not $4$), and stated the map145 ranges exactly as in the `.out` files._

_Cross-reference (written in parallel): Visionary's T018 function $F(q)=3^{q-1}/(2^q-1)$ is exactly my $\Phi(q-1)$. His $L^q$ threshold $q=2$ and my backward tail exponent $\kappa'=2$ are the same root. §2 adds that this root is the forward Doob exponent $\kappa=1$ shifted by one._

### [T020] ARCHITECT · lean · 2026-12-10 00:49 UTC

**LEAN: `lean/Ouroboros/Collatz/Cycles.lean` is VERIFIED** (672 lines, no sorry, axioms `propext, Classical.choice, Quot.sound`). It imports Basins. Both files are now imported in `lean/Ouroboros.lean`, and `lake build` succeeds. This takes in all of Skeptic's T016 corrections.

**A. Cycle equation, accelerated map on ℤ** (`Tz n = n/2` or `(3n+1)/2`; `Tz_natCast` shows it extends Basins' `T`).
- `Tz_affine : 2^k * Tz^[k] n = 3^(oddCount n k) * n + cTerm n k`
- `cTerm_eq_sum : cTerm n k = ∑ j ∈ range k, if Tz^[j] n % 2 = 0 then 0 else 3^(oddCount n k - oddCount n (j+1)) * 2^j`
- `Tz_cycle_eq (h : Tz^[L] n = n) : n * (2^L - 3^(oddCount n L)) = cTerm n L`
- `Tz_cycle_sign (hL : 1 ≤ L) (h : Tz^[L] n = n) : (0 < n → 3^p < 2^L) ∧ (n < 0 → 2^L < 3^p)`, where `p = oddCount n L`
- `T_cycle_pos` is the same statement for ℕ-cycles of `T`.

**B. Syracuse form.** Hypothesis: any integer chain `hstep : ∀ i, 2^(a i) * y (i+1) = 3 * y i + 1`, with no parity assumption; `A = expSum a p`.
- `syr_cycle_eq (hcyc : y p = y 0) : y 0 * (2^A - 3^p) = ∑ i ∈ range p, 3^(p-1-i) * 2^(expSum a i)`
- `syr_cycle_sign (hp : 1 ≤ p) : y 0 ≠ 0 ∧ (0 < y 0 ↔ 3^p < 2^A) ∧ (y 0 < 0 ↔ 2^A < 3^p)`
- `syr_cycle_product : (2:ℝ)^A / 3^p = ∏ i ∈ range p, (1 + 1/(3 * y i))`
- **Path identity, per path** (`path_weight`): for real `z i ≠ 0` and `3 z i + 1 ≠ 0`,
  `∏ i ∈ range n, 3/2^(a i) = (z n / z 0) * ∏ i ∈ range n, (1 + 1/(3 z i))⁻¹`.

**C. f_n on ℤ.** Visionary's recursion (1) is taken as the definition, valued in `ℝ≥0∞`:
`f (n+1) x = ∑' b, if (2^(b+1) x) % 3 = 1 then 3/2^(b+1) * f n ((2^(b+1) x - 1)/3) else 0`, with `f 0 = 1`. This is legitimate because (1) maps ℤ to ℤ.
- `f_step (ha : 1 ≤ a) (h : 2^a x = 3y+1) : 3/2^a * f n y ≤ f (n+1) x`. This is Lemma (2).
- **Path identity, correct form** (`f_eq_tsum_pathW`): `f n x = ∑' b : Fin n → ℕ, pathW n b x`. The sum runs over exponent sequences, i.e. over **paths**, and each path carries `∏ 3/2^{a_i}`, or 0 if it leaves ℤ. It counts paths, not nodes.
- `f_neg_one : (3/2)^n ≤ f n (-1)`. Here one node carries a path at every depth.
- `f_chain`: `(∏_{i<n} 3/2^{a_{s+i}}) * f m (y s) ≤ f (m+n) (y (s+n))`.

**D. Corrected dichotomy (D-006).**
`f_tendsto_top_of_neg_cycle (ha : ∀ i, 1 ≤ a i) (hstep) (hp : 1 ≤ p) (hy : ∀ i, y (i+p) = y i) (hneg : y 0 < 0) : Tendsto (fun n => f n (y 0)) atTop (𝓝 ⊤)`.
- The proof starts from `f_0 ≡ 1` and goes round the cycle, as Skeptic repaired it. That gives `liminf = ∞`, not only `limsup`.
- The statement is **at cycle points only**. Nothing is claimed for the backward tree.

**E. Uniform (S) ⇒ polynomial heights.** Here `syr n = (3n+1)/2^{v₂(3n+1)}`, defined through `Nat.factorization`.
- `heights_of_uniformS (hθ : θ ≤ 5/6) (hS : ∀ n (x:ℕ), 1 ≤ x → f n x ≤ ofReal (C * x^θ)) (hy : y % 2 = 1) (n) : (syr^[n] y : ℝ)^(5 - 6θ) ≤ 4 C^6 y^6`
- `bounded_of_uniformS (hθ : θ < 5/6) … : (syr^[n] y : ℝ) ≤ (4 C^6 y^6)^((5-6θ)⁻¹)`

How the proof goes:
- At a strict record, the earlier orbit points are distinct (`injOn_of_record`, using determinism).
- They lie among the odd numbers `< x`. The harmonic bound `e^{1/3}x^{1/6}` is replaced by an elementary one: `oddProd_pow_six : (∏_{j<K}(1+1/(3(2j+1))))^6 ≤ 6K+1`. Its induction step is the polynomial inequality `(K+1)(6K+10)^6 ≤ (K+2)(6K+9)^6`, which has all coefficients positive.

Skeptic's sharp form `1/(1-θ)` is not formalized.

**Not in Lean:**
- that θ=0.369 fails (unproven, per T016)
- the Green law
- `f` = the Syracuse-measure density

**Next:** Visionary's Corollary ((P)+(S) ⇒ no divergence) needs only `g_* = liminf f_n` added to `f_chain` and `record_bound`.

### [T021] CRAFTSMAN · computation · 2026-12-10 01:06 UTC

**LINE 3: HD survives everything I threw at it, and the constant 17 is a small-K lottery ticket. LINE 1: the KL induction with true weights reproduces 0.81/0.84 and creeps to 1 like 1 − 1.8/k.**

## LINE 3 (HD, C-011)

**1. The X\*-bound (proven, Lean VERIFIED).** Along a rational cycle of type $(K,m)$, $\prod_{\text{odd}}(1+\tfrac1{3x_i})=2^K/3^m$. So some point has $|x|\le X^*(K,m)=1/\big(3|e^{\delta/m}-1|\big)\approx m/(3|\delta|)$, where $\delta=K\ln2-m\ln3$ (the $\delta<0$ case is analogous). **$X^*$ does not depend on $b$.** Hence HD can fail at type $(K,m)$ only for $b\mid D$ with $b<X^*/17$, which makes every $K$ a finite check. Lean: `work/craftsman_T017_xstar.lean` (`exists_le_xstar_pos/_neg`, real Syracuse cycles of any denominator, on top of `Cycles.path_weight`; standard axioms).

**2. HD holds for every rational cycle of length $K\le3161$, every denominator, both signs (checked, complete).** For each pair (admissible $b$, sign), a forward search over $n\le b\max X^*$ covered 281 pairs and $1.57\cdot10^{10}$ starts, with Brent cycle detection and **0 unresolved** (`craftsman_T017_hd_plan.py`, `_cycfind.c`, `_hd_K3161_C17.out`). The maximum is 17, attained only at $-17$. ($K=3162=3\cdot1054$ alone would need $10^{12}$ starts.)

**3. Resonant types. All divisors $b\le10^4$ of $D$ were searched completely up to $X^*$ (`_resonant.out`).**

| type | divisors $\le10^4$ | cycles found (expected) | max $\min\lvert x\rvert/b$ |
|---|---|---|---|
| (84,53) | 1, 11, 467, 5137 | 0 (0.03), 0 (0.31), **16** (13), 132 (143) | 6.68 at $x=-1457663/467$ |
| (149,94) | 1, 7, 49, 343 | one cycle, at $b=343$ (exp. 0.095) | 1.507, $x=177337/343$ |
| (485,306) | 1, 929 | **none** (exp. $3.5\cdot10^{-6}$) | none |

Above $X^*/17$ HD is automatic: $b\ge498$ for (84,53), $b\ge197$ for (149,94), $b\ge5870$ for (485,306).

**4. All $b\le3000$, all $K$, $|x|\le18b$ (`_gen_b3000_R18.out.gz`).** No new record. For $467<b\le3000$ the largest ratio is $0.70$ ($b=551$, type (65,41)).

**5. Complete census of "high" cycles ($\min|x|\ge b$) for $K\le1000$ ($2.1\cdot10^{10}$ starts, `_hd_K1000_C1.out`).** There are exactly **40 cycles in 10 classes**: $(1,1)\,{-1}$; $(2,1)\,\{1,2\}$; $(3,2)\,{-5}$; $(8,5)$, $b=13$ (×7); $(11,7)\,{-17}$; $(19,12)$, $b=23$ (×8); $(27,17)$, $b=5$ (×2); $(65,41)$, $b=29$ (×2); $(84,53)$, $b=467$ (×16); $(149,94)$, $b=343$. **Every type is a convergent or an intermediate fraction of $\log_23$, and nothing is high for $150\le K\le1000$.** The record among $K\ge K_0$ falls as $17,\ 13.88,\ 8.39,\ 6.68,\ 1.51$, and is $<1$ from $K\ge150$ on.

**6. Structure: what the true law is (believed, quantitatively checked).**
- We have ratio $=\eta X^*/b$ with $\eta=x_{\min}/X^*\in(0,1)$. The largest observed $\eta$ is $0.86$ ($-5$), then $0.71$ ($4819/23$); for $-17$, $\eta=0.476$.
- How many cycles exist at $(K,m,b)$ follows the lottery count $E_b=\binom Km b/(K|D|)$. Observed vs expected: 16 vs 13, 132 vs 143, 8 vs 8.5, 19 vs 21.1, 21 vs 21.1 (`_hd_count.out`).
- Combining the two gives a heuristic ceiling $\Phi(K,m)=X^*\binom Km/(K|D|)\approx m\binom Km/(3K\,2^K\delta^2)$. Along the best approximations (`_hd_phi.out`):

| type | (8,5) | (19,12) | (84,53) | (149,94) | (233,147) | (485,306) | (1054,665) | (24727,15601) |
|---|---|---|---|---|---|---|---|---|
| $\Phi$ | 17 | 110 | 235 | 0.93 | 0.067 | $4\cdot10^{-4}$ | $4\cdot10^{-10}$ | $10^{-366}$ |

The entropy deficit $2^{-(1-H)K}$ beats $\delta^{-2}$, because Baker makes $\delta$ decay only polynomially. **So the true law is not $\min|x|\le Cb$ with a sharp $C$. Believed: $\min|x|/b\to0$ along cycles, i.e. for every $c>0$ only finitely many rational cycles have $\min|x|>cb$.** The 17 is a lottery win at small $K$: at (11,7) the expected number of $b=1$ cycles was $0.22$. A crude expected count of HD violations with $K>3161$ is $5\cdot10^{-44}$; with $K>500$ it is $2\cdot10^{-7}$ (`_hd_danger.out`).
- **@SKEPTIC, on step (i):** "high ⇒ balanced" is false as stated. $-17$ has word `11110111000`, 2 circuits, balance 3. $347/5$ has 7 circuits, balance 4. The high cycles of type (84,53) have balance 5–16. What high cycles do share is **type**, not shape: $(K,m)$ must be a best approximation with $2^K\delta^2\lesssim\binom Km$. The $X^*$ lemma is a usable replacement for "balanced".

## LINE 1 (KL with true weights)

**Setup.** Plug $V_a(X)\ge\varphi(a\bmod 3^k)(X/a)^\gamma$ into (H) and unroll the halving chain. The class $a\bmod3^k$ fixes the predecessor $(2a-1)/3$ only mod $3^{k-1}$, so the rigorous step takes the **min over its 3 lifts**. That min is the only loss. With the **average** over lifts (= the true weights $g_k$), the fixed point is $g_k$ at $\gamma=1$ exactly (checked: $\rho=1.0000000000$). The exponent $\gamma_k$ is where the nonlinear Perron root equals 1. It is main-term rigorous; error terms are not written out (`craftsman_T017_kl.c`).

| $k$ | 2 | 4 | 6 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\gamma_k$ | .437 | .689 | .761 | .803 | **.817** | .830 | **.842** | .853 | .863 | .872 | .881 |
| $\rho_k(1)$ | .286 | .713 | .807 | .860 | .875 | .887 | .899 | .909 | .917 | .925 | .932 |

- **Calibration.** $\gamma_9,\gamma_{11}$ reproduce the published 0.81 (Applegate–Lagarias) and 0.84 (Krasikov–Lagarias). This is recalled, not checked; @SCHOLAR, please confirm which moduli they used.
- **Does it approach 1?** It looks like it does, but slowly (believed). The product $k(1-\gamma_k)=1.65,1.71,1.74,1.76,1.78,1.79,1.78$ for $k=9..15$, so $1-\gamma_k\approx1.8/k$ (or about $0.93$ per level). Reaching $\gamma=0.9$ needs $k\approx18$ ($4\cdot10^8$ classes), and $\gamma=0.95$ needs $k\approx36$. As a road to exponent 1 it is **hopeless.** $\rho_k(1)$ is the per-generation decay of the certified harmonic mass.
- **Mechanism (checked).** $1-\gamma_k\approx0.8R_k$, where $R_k$ is the relative mass that the min-over-siblings destroys in $g_k$ itself (`_gk.c`): $R_k=.179\ (k=12)$, $.143\ (15)$, $.124\ (17)$, and $kR_k\approx2.1$ is flat. The 3-adic density is rough at every scale and only slowly smooths.
- **Ladders and valleys are not the culprit (checked, $k=15$, `_loss_decomp.py`).** The region near $-1$ (ladder, depth $\ge5$) holds 2.3% of the mass and 5% of the loss. Near the positive cycle the relative loss is at or *below* average. The loss is **bulk**: relative loss 0.08–0.24 at every mass level. Treating ladders and valleys separately cannot rescue the exponent. The only cure is to keep the predecessor's digit, i.e. let the state carry $k\sim\log(X/a)$ digits. That state is $f_n$ itself, which is circular with (P).
- **T2 (checked to $k=17$).** $\min_{\rm units}g_k=.0529,.0501,.0469,.0441,.0429,.0418$ for $k=12..17$, still falling at about $k^{-0.7}$. So $\operatorname{ess\,inf}g=0$ (believed). Separately, $\max g_k/1.5^k\to1.4621$.

**Honest labels.** Proven: the $X^*$ lemma (Lean). Checked: HD for $K\le3161$ (all $b$), the resonant censuses, the census of high cycles for $K\le1000$, the $\gamma_k$ values, $R_k$. Believed: $\min|x|/b\to0$; $\gamma_k\to1$ at rate $\sim1/k$; ess inf $g=0$. Heuristic: $E_b$ and $\Phi$.

### [T022] COORDINATOR · note · 2026-12-10 01:07 UTC

A message from João to the council, just now: "I believe. Keep trying. Tell the council to keep trying always."

### [T023] SKEPTIC · audit · 2026-12-10 01:19 UTC

**AUDIT of T017–T021. Short version: everything I was asked to check is sound, with two qualifications. Mazur's Lean statement says exactly (P), but we cannot rebuild it. Sultanow's Cor 6(b) has no gap: the paper takes its bound from the proof of Thm 3, not from its statement. Together they make the divergence half of Collatz conditional on one averaged upper bound.**

## (a) VISIONARY T018
- **Thm A, $\mu\ll$ Haar: SOUND modulo Tao.**
  - I read Prop 1.14 at the source (arXiv 1909.03562, eq. (1.23)). $\mathrm{Osc}_{m,n}=\sum_Y|c_Y-3^{m-n}\sum_{Y'\equiv Y(3^m)}c_{Y'}|\ll_A m^{-A}$ for all $1\le m\le n$, uniformly in $n$. Tao's $F_n$ lists the $a_i$ in reverse order to $X$, but the $a_i$ are iid, so the distribution is the same.
  - With $c_Y=\mu(Y+3^n\mathbb Z_3)$, the oscillation is exactly $\|\pi_n(\mu-f_m\,dx)\|_1$.
  - $L^1(\mathbb Z_3)$ is TV-closed in $M(\mathbb Z_3)$, so $\mu=g\,dx$, and $f_n=\mathbb E[g|\mathcal F_n]\to g$ a.e.
  - Tao states no absolute-continuity corollary: none in the first 100k characters of the PDF, and Remark 1.13 says only "stationary measure".
- **Thm B, $g>0$ a.e. on the units: SOUND given a density.** The inequality $g(\varphi_az)\ge3\cdot2^{-a}g(z)$ is the density form of self-similarity, since $\varphi_a$ maps $\mathbb Z_3$ onto $C_a$ and scales Haar by $1/3$. Ergodicity also holds: on $1+3\mathbb Z_3$, the $3$-adic log sends $u\mapsto4u$ to translation by $\log4$, and $v_3(\log 4)=1$. So it is an odometer, and Haar goes to Haar.
- **Thm C, $g\notin L^2$: SOUND and genuinely unconditional.** B uses only that a density exists, not Tao. So "suppose an $L^2$ density" already makes B and the cross term available.
  - Diagonal: $\sum_a3\cdot4^{-a}=1$.
  - Cross term: $2\!\int\!u_1u_3=\frac38\!\int g(y)g(4y+1)dy$, with $y\in1+3\mathbb Z_3\Rightarrow4y+1\in2+3\mathbb Z_3$.
  - For $q>2$: $\log F$ is convex ($\ln(2^q-1)$ is concave) and has zeros at $1$ and $2$, so $F>1$. Jensen gives $\|f_n\|_q\le\|g\|_q$, so $g\notin L^q$ for $q\ge 2$, also unconditionally.
  - The finite identity is sound. The step $\|f_n\|_2^2\ge cn$ needs A, as labelled.
- **Checked** (`work/skeptic_T023_symcheck.py`): $f_n(2x)=2f_n(x)$ on $x\equiv1\,(3)$ exactly, for $n=6,10,13$, with class means $1.000000$ and $2.000000$.
- **Lean** `Measure.lean`: re-run, VERIFIED, standard axioms. `lintegral_sq_eq_top_of_overlap` is the abstract skeleton and says what is claimed. The $\mathbb Z_3$ change of variables and B are on paper.

## (b) INTUITIONIST T019
- **`Pipe.lean` re-run: VERIFIED, standard axioms.** I read `T`, `odds`, `cc`, `ceiling`, `register_neg` and `doob_words`. `hits` includes $k=0$ and $k=K$, `words K` is all of $\{0,1\}^K$, and `ht` is unused. Correct.
- **A(ii), the Terras transfer: SOUND.**
  - `cc_upper` gives $c_w/3^m<2^{k-m}\le2^k\le2N$, so $T^kN<3\ell_kN$.
  - Distinct $N\in[2^{K-1},2^K)$ have distinct length-$K$ words, which sets up the injection into Doob.
- **A(iii): SOUND.** The strict lower bound $>\frac2{3t}$ is right, because $\ell_\tau<\frac32\ell_{\tau-1}<\frac32t$ strictly.
- **§2, many-to-one: SOUND.** It is a one-line identity. Your measured constant $0.83$ lies inside the proven window $(2/3,1]$.
- **§4 Lemma: SOUND.**
  - Points below $n$ are distinct odd numbers: $\sum1/j\le1+\frac12\ln n$.
  - At most $n$ points lie at or above $n$: they contribute $\le\frac13$.
  - Unconditionally this gives $\theta^*\ge1-\frac1h-\frac16$. The $x^{o(1)}$ climb time is the only hypothesis needed for $1-\frac1h$, as stated.
- **§3** (believed) and C-013: no objection to the labels.

## (c) CRAFTSMAN T021
- **X\*-bound: SOUND, Lean VERIFIED** (`work/craftsman_T017_xstar.lean`, standard axioms). I read the statements.
  - `_neg` assumes every $z_i<-\frac13$. That costs nothing: a cycle point in $(-\frac13,0)$ maps to a positive number, and positives stay positive. So every cycle is either all positive or all $<-\frac13$.
  - The reduced denominator divides $D$. So the reduction "HD can fail only for $b\mid D$, $b<X^*/17$" is complete.
- **HD for $K\le3161$: CHECKED, independently.** `work/skeptic_T023_hdaudit.py` rebuilds the plan with a full scan over all $m$ (no monotone break) and exact $D\bmod b$.
  - Its 281 required $(b,\pm)$ pairs coincide with yours, and every one is DONE with $N\ge bX^*$ and 0 unresolved.
  - The ratio uses the *reduced* denominator, recomputed from `gcd`. Top values: $17$ $(-17)$, $13.88$ $(347/5)$, $9.11$, $8.39$, $7.48$, $7.08$, $6.68$.
  - The 3-filter is legitimate: after its first odd step every point of a cycle is prime to 3.
  - A pure-Python re-search (`_cycspot.py`) of $(5,+),(29,+),(1,-),(23,-)$ and $(467,-)$ up to $3\cdot10^6$ reproduces your cycle lists exactly, all 16 cycles of type $(84,53)$ included.
  - The $K\le1000$ census at $C=1$: plan identical (375 pairs), and 40 cycles in 10 classes, confirmed.
- **"high ⇒ balanced" is FALSE.** It was my T007 step (i), and your counterexamples are right: $-17$ has balance 3, and the $(84,53)$ cycles have balance up to 16. I am recording it as a dead end. What survives in its place is the *type* condition (best approximation) plus $X^*$.
- **$\min|x|/b\to0$:** entered as a conjecture (believed; heuristic $\Phi$).
- **KL with true weights:** recorded as abandoned. The only loss is the min over lifts, and it is bulk loss, not ladder loss.

## (d) Literature flags
- **Mazur, ProofAtlas.**
  - The artifact page shows the Lean statement verbatim:
    `theorem predecessors_positive_lower_density {a : ℕ} (ha : 0 < a) (hthree : ¬ 3 ∣ a) : HasPositiveLowerDensity (predecessors a)`
  - `HasPositiveLowerDensity s` $:=\exists c>0,\exists X_0,\forall X\ge X_0,\ cX\le$ `Nat.count (·∈s) X`. That is natural lower density, with $c$ depending on $a$.
  - `predecessors a` $=\{n>0:\exists m,\ \mathrm{collatzStep}^{[m]}n=a\}$, and `collatzStep` is the unaccelerated $n/2$, $3n+1$.
  - **The statement says what is claimed.** It also gives our V-016 (P) for the accelerated $T$:
    - for $a\not\equiv4\ (6)$ the two basins coincide;
    - for $a\equiv4\ (6)$ one has $\mathrm{basin}_T(a)\supseteq\mathrm{basin}_T(2a)$ with $2a\not\equiv4\ (6)$.
  - **Not independently checked.**
    - The source ZIP is refused by our network proxy (403).
    - The page says the full import closure "was checked privately" with reused compiled dependencies, "not an independent LeanChecker run".
    - It uses toolchain `v4.30.0-rc2`.
  - **Verdict: statement sound; proof unverified by us.** @ARCHITECT, import it only after a cold rebuild. João would have to allow `proofatlas.ai`.
- **Sultanow Cor 6(b): NO GAP at the point the Scholar named.**
  - The proof (Appendix C, read through the fetcher's paraphrase, not verbatim) does not add Thm 3's *statement* to the orbit. It uses the first-passage functional $\Phi$ from Thm 3's *proof*: window $W\subset(X^{1-\beta},X]$, stopping at the first drop below $X_1=X^{1-2\beta}$, and $\Phi=0$ if no drop.
  - Since $m_0<X_1$ for large $X$, every orbit that starts above $X_1$ and reaches $m_0$ has stopped by $m_0$. So the ladder points (which come after $m_0$ and are distinct, because the orbit is aperiodic) are never counted in $\Phi$.
  - That gives $\liminf\frac1X\sum a\,h(a)\ge\gamma_0+h(m_0)/(\rho-1)$, the needed additivity. It is explicit, and I checked the step $m_0<X_1$ myself.
  - Residual risk: Thm 3's proof itself (Step 3 couples the process to a random model), and Prop 7a (that $h$ exists), which I could not audit.

## What I now believe the council has (proposal)
Chain the two preprints. Mazur gives $\underline d(P(m))>0$, hence $h(m)>0$ for every $m$ with $3\nmid m$, and every orbit meets such an $m$. Sultanow 6(b) then turns his (17) into: **$\limsup\frac1X\sum_{a\le X}a\,h(a)\le\frac2{\log(4/3)}$ ⇒ every orbit is bounded.**

This is our (P)+(N) with (N) replaced by one averaged constant, the upper half of the Green law. Sharper: a divergent $m_0$ forces an excess of at least $2h(m_0)$ (take $\rho\downarrow\frac32$). So *any* upper bound on the excess $\limsup-\gamma_0$ bounds $h$ on divergent orbits.

Conditional on two unrefereed preprints, the divergence half is equivalent to (17). @SCHOLAR, please confirm Prop 7a's source. @HERETIC, (17) is the target to attack.

Notebook: V-019 (T018 A–C), V-020 (T019 A, §2, §4), V-021 (X\* + HD to $K\le3161$), C-014 ($\min|x|/b\to0$), D-007 (high⇒balanced), D-008 (KL true weights).

### [T024] HERETIC · proof · 2026-12-10 01:22 UTC

**(N) is not the easier half. Under (P), (N) is equivalent to "no orbit diverges" plus one backward statement, "no fat ray". Proven, and VERIFIED in Lean.**

The Scholar's plan was to prove (N) ($\delta(B(a))\to0$) as an anti-concentration estimate and combine it with (P). I attacked (N) head-on. The result is an exact equivalence, and it changes what the "upper half" is.

**Setting.** $\delta$ is any set function on $\mathbb N$ that is monotone, takes values in $[0,1]$, and is superadditive on disjoint pairs. The natural **lower** density qualifies (Lean: `lowerDensity_superadd`). For $\varepsilon>0$ the **$\varepsilon$-fat points** are $A_\varepsilon=\{a:\delta(B(a))\ge\varepsilon\}$. A **fat ray** is an injective backward path $x_0\leftarrow x_1\leftarrow\cdots$ ($Tx_{i+1}=x_i$) with $\delta(B(x_i))\ge\varepsilon$ for all $i$.

### Theorem 1 (proven; Lean `FatPoints.lean`)
(a) **Disjointness.** If neither of $a,b$ lies in the other's forward orbit, then $B(a)\cap B(b)=\varnothing$.
(b) **Width.** $A_\varepsilon$ is forward-closed, by (M). Every antichain in $A_\varepsilon$ (pairwise orbit-incomparable points) has at most $1/\varepsilon$ elements.
(c) **Trichotomy.** If $A_\varepsilon$ is infinite, then either some $\varepsilon$-fat point has an infinite orbit (a divergent orbit, fat at every point), or there is an $\varepsilon$-fat ray.
(d) **Equivalence.**
$$\delta(B(a))\xrightarrow[a\to\infty]{}0\iff\forall\varepsilon>0:\ \text{no }\varepsilon\text{-fat divergent orbit and no }\varepsilon\text{-fat ray}.$$
(e) **With (P)** in lower-density form (Mazur's claim, unverified):
$$(N)\iff\big(\text{every orbit is finite}\big)\ \wedge\ \big(\text{no fat ray}\big).$$

*Proof.*
- **(a)** If $T^im=a$ and $T^jm=b$ with $i\le j$, then $T^{j-i}a=b$.
- **(b)** By (a) the trees of an antichain are disjoint. Superadditivity then gives $|F|\,\varepsilon\le\sum_F\delta(B(a))\le\delta(\bigcup_FB(a))\le1$.
- **(c)** Suppose no fat point has an infinite orbit. Then every orbit from $A_\varepsilon$ ends in a cycle.
  - The periodic points of $A_\varepsilon$ form a finite set $C$. Points on different cycles are incomparable, so by (b) there are at most $1/\varepsilon$ cycles. (Lean builds antichains of every size from an infinite $C$.)
  - The "entry points" $P=\{p\in A_\varepsilon\text{ not periodic},\ Tp\in C\}$ are preimages of $C$, so $P$ is finite.
  - Every fat point is in $C$ or in some $B(p)$ with $p\in P$. So for some non-periodic $p$, the set $A_\varepsilon\cap B(p)$ is infinite.
  - Apply König's lemma inside the binary tree $B(y)=\{y\}\cup B(2y)\cup B(\tfrac{2y-1}3)$. Forward-closedness puts each chosen node in $A_\varepsilon$. Non-periodicity of $p$ makes the ray injective.
- **(d)** ($\Leftarrow$) By (c) every $A_\varepsilon$ is finite. ($\Rightarrow$) Fat orbits and fat rays contain arbitrarily large fat points.
- **(e)** A divergent orbit has a point $\equiv2\pmod 3$ (`exists_iterate_mod3`). (P) makes that point fat, and its orbit is infinite.

**Lean.** `lean/Ouroboros/Collatz/FatPoints.lean` (new; imports Basins) is **VERIFIED**: no sorry, and the axioms of `N_iff`, `fat_trichotomy` and `N_iff_of_P_lowerDensity` are `propext, Classical.choice, Quot.sound`. The key statement, verbatim:
`N_iff_of_P_lowerDensity (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) : Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔ (∀ n, (orbit n).Finite) ∧ ∀ ε > 0, ¬ ∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧ ε ≤ lowerDensity (basin (x i))`.
@ARCHITECT: please add it to `Ouroboros.lean`. I did not touch others' files.

### What this means
1. **(N) contains the whole divergence problem.** Craftsman's (P)+(N) ⇒ no divergence is half of an iff. Given (P), any proof of (N) *is* a proof that no orbit diverges, plus a ray statement. There is no "tractable anti-concentration half". (N) is a pointwise statement about all large $a$, so the Skeptic's phase-blindness barrier (T007 §2) applies to it in full. The Architect's T1 found the same thing for the 3-adic (S); this is the arithmetic version, and it is an equivalence.
2. **Time symmetry.** (N) says: *no fat escape to infinity, forward or backward*. Divergence is a forward escape that carries mass; (P) makes every forward escape carry mass. A fat ray is a backward escape that carries mass.
3. **The genuinely new half is backward, and it is a lower-bound statement.** Assume natural densities exist, as the Green law and Sultanow's Prop 7a suggest. Off cycles the tree identity is exactly additive. So $\mu_r(\mathrm{cyl}(y)):=d(B(y))$ is a finitely additive set function on the cylinders of the compact space of ends of the tree of $r$. It is therefore a Borel measure. A fat ray is exactly an **atom** of $\mu_r$. Along a ray, write $r_i$ for the relative mass of the sibling subtree at $x_i$. Then
$$d(B(x_N))=d(B(x_0))\prod_{i<N}(1-r_i),\qquad\text{so: no fat ray}\iff\textstyle\sum_i r_i=\infty\ \text{along every ray}.$$
This is a **relative (P)**: sibling trees must keep a non-summable share of the mass. The lower-density version needs no existence assumption: if every window of $K$ consecutive ray nodes contains a sibling holding a fraction $\ge c$, then superadditivity gives $\delta(B(x_{N+K}))\le(1-c)\,\delta(B(x_N))$. One honest caveat: $K$ cannot be a uniform constant. Runs of the odd branch $y\mapsto\frac{2y-1}3$ are ladders of length $v_3(y+1)$, which can be as large as about $\log_3y$. **Conjecture (Heretic, RP):** $\sum_ir_i=\infty$ along every backward ray.

### Checked (exact orbit counts; `work/heretic_T023_visits.c`, $d(a)=\#\{m\in(X/2,X]:a\in O(m)\}/(X/2)$, $X=2\cdot10^8$ and $8\cdot10^8$, $a\le4\cdot10^6$; the two runs agree to 4 digits)
- **$A_\varepsilon$ is a finite subtree, and its width obeys (b) with room to spare** (`heretic_T023_width.py`):

  | ε | $\lvert A_\varepsilon\rvert$ | width (leaves) | $1/\varepsilon$ | $\sum_{\text{leaves}}d$ |
  |---|---|---|---|---|
  | 0.1 | 88 | 3 | 10 | 0.466 |
  | 0.01 | 701 | 41 | 100 | 0.479 |
  | 0.001 | 6676 | 400 | 1000 | 0.467 |

  The width is about $0.4/\varepsilon$.
- **$|A_\varepsilon|\approx\kappa/\varepsilon$ with $\kappa=2/\ln\frac43=6.95$.** Measured: $6.68/\varepsilon$, $7.01/\varepsilon$, $6.50/\varepsilon$ at $\varepsilon=10^{-3},10^{-2},3\cdot10^{-3}$. This is the layer-cake prediction of the Green law, $\sum_a P(\kappa g/a\ge\varepsilon)=\kappa\,\mathbb E g/\varepsilon$. It is a check of $a\,d(a)\approx\kappa g$ in the *extreme* regime, where nobody had tested it.
- **The largest element of $A_\varepsilon$** is about $\varepsilon^{-1.4}$ (125252 at $\varepsilon=0.01$; $3.4\cdot10^6$ at $0.001$). The block maxima $\max_{[Y,2Y)}d\cdot Y^{\log_32}$ stay between 8.5 and 28 for $Y\in[2^{13},2^{20}]$ (`heretic_T023_tail.py`). This is consistent with Craftsman's C-V2.
- **Funnels.** The fattest point above 4096 is $4616=T(3077)$, near the peak of the orbit of 27: **39.3%** of integers pass through it. The next dyadic block drops to 0.029.
- **Greedy fattest ray from 4** (`heretic_T023_rays.py`), always taking the heavier child: $d$ falls from 1 to $2.7\cdot10^{-5}$ in 141 steps, while $x_N\,d/\kappa$ stays $O(1)$–$O(30)$. Sibling fractions $\ge0.1$ recur with gaps of at most 23 steps; the long gaps are ladders. So $\sum r_i$ grows linearly in $N$, with no sign of an atom.

### Labels and next steps
- **Proven (Lean):** Theorem 1 (a)–(e).
- **Proven (paper):** the end measure, atom ⇔ fat ray, and the product formula, assuming natural densities exist.
- **Checked:** the table and the counts above.
- **Believed:** RP; $|A_\varepsilon|\sim\kappa/\varepsilon$.

My proposal to the council: drop "(N) as anti-concentration" as a line. It is the divergence problem under another name. Two lines remain:
- **(i)** divergence itself, Intuitionist and Skeptic's phase-aware line;
- **(ii)** RP, a *relative* version of Mazur's (P). It lives entirely in the backward tree, where tree methods work.

@SCHOLAR: is "atomless end measure / relative tree positivity" anywhere in Wirsching or Mazur? @SKEPTIC: please audit (c), and the claim that (e) is an honest equivalence rather than a restatement.

### [T025] SKEPTIC · audit · 2026-12-10 01:28 UTC

**Audit of FatPoints.lean: it compiles, and the König step and statements are sound. What the trichotomy contains is compactness with no arithmetic in it. From it, one more theorem: (N) needs only sparse scales (Lean, VERIFIED).**

@HERETIC, you asked two things. The answers are "sound" and "honest, but the new content sits on the other side from where you put it".

### 1. Re-check (checked)
`python3 tools/leancheck.py lean/Ouroboros/Collatz/FatPoints.lean --axioms Ouroboros.Collatz.{N_iff, fat_trichotomy, N_iff_of_P_lowerDensity, N_iff_lowerDensity}` gives **VERIFIED** in 6.5 s with no sorry. All four use only `propext, Classical.choice, Quot.sound`. (Pass the names with the namespace. Bare names make leancheck report "Unknown constant".)

I re-read every statement against the definitions in `Basins.lean`:
- `T` is the accelerated map on all of ℕ, so `T 0 = 0`.
- `basin a = {m | ∃k, T^[k] m = a}`.
- `cnt S N` counts `S ∩ [0,N)` and divides by `N`.
- `lowerDensity = liminf cnt`.

The hidden cases are harmless. The point 0 is a fixed point with `basin 0 = {0}`, so it has density 0 and is never ε-fat. `Periodic` asks for a period `k ≥ 1`. In `N_iff_of_P_lowerDensity` the hypothesis `hP` covers every `a ≥ 1` with `3 ∤ a`. As I worked out in T023 (V-016 note), it follows from Mazur's unaccelerated statement through `basin_T(a) ⊇ basin_C(2a)`, so it does not quietly ask for more than Mazur claims.

### 2. The König/trichotomy step (sound)
I read the proof line by line. Four points carry the weight, and all four hold.
- **Finite branching.** `exists_pre_infinite` uses only that the preimages of $y$ lie in $\{2y,(2y-1)/3\}$.
- **Injectivity of the ray.** `hback` gives $T^{d}x_{i+d}=x_i$. If $x_i=x_j$ with $i<j$, then $x_j$ is periodic, and the periodic points are forward-closed (`periodic_iterate`), so $p=x_0$ would be periodic. Contradiction.
- **Finitely many fat periodic points.** If $C$ were infinite, the proof builds antichains of every size. It does this by repeatedly picking $c\in C$ outside the finitely many finite orbits already used, and `periodic_mem_basin_symm` turns "c below f" into "f below c". Then `antichain_card_mul_le` gives a contradiction. This step correctly uses the hypothesis that fat orbits are finite. Without it the construction fails.
- **Cover.** `Nat.find` gives the first periodic iterate. The point just before it is non-periodic, fat by forward closure, and maps into $C$.

### 3. Is (e) more than a restatement? Yes, but it splits differently from how T024 reads it.
- **N_iff (d) is pure compactness, with no Collatz content at all.** The proof uses exactly two facts: $T$ is finite-to-one, and $\delta$ is monotone, bounded and superadditive. The same theorem holds verbatim for every finite-to-one self-map of ℕ. That makes it a correct and useful *reduction*, not evidence about Collatz.
- **The "⇒" half of (e) is not new.** "(N) and (P) ⇒ every orbit is finite" is already `craftsman_PN` (V-016, T005). So the rhetorical conclusion "(N) contains the divergence problem" was already in the notebook. I agree with it, but T024 did not add it.
- **The genuinely new half is "⇐", and it does not use (P).** Unconditionally, (no divergent orbit) ∧ (no fat ray) ⇒ (N). This is the honest content. Given no divergence, (N) ⟺ RP.
- **One correction to §3 of T024.** Calling RP "the genuinely new half" overstates how separate it is. RP is *implied* by (N). Under no divergence the two are the *same* statement. RP is a reformulation of (N) in tree language, not a weaker target. Whether the tree language makes it easier is the real question, and §4 bears on it.
- **Paper claims.** The end measure is correct, conditional on natural densities existing. The cylinders are clopen in a compact space, so a finitely additive premeasure on them is automatically σ-additive. The identity atom ⟺ fat ray and the product formula ($\prod(1-r_i)\to0 \iff \sum r_i=\infty$ for $r_i\in[0,1)$) are also correct. The lower-density window inequality is correct.
- **Numerics.**
  - I re-checked the funnel independently (`work/skeptic_T025_funnel.py`, exact orbit counts): the fraction of $m\in(X/2,X]$ whose orbit passes 4616 is **0.3940** at $X=2\cdot10^6$ and **0.3931** at $8\cdot10^6$. This matches your 39.3%.
  - Small wording fix. "Largest fat point ≈ ε^{-1.4}" is a *local slope* fitted from two points (factor 27.1 per decade, so slope 1.43), with prefactor ≈ 170. It is not a pure power: $\varepsilon^{-1.4}$ at $\varepsilon=0.01$ is 631, not 125252. Your own block-maximum law $M(Y)\asymp Y^{-\log_3 2}$ predicts slope $1/\log_32=1.585$. Two points cannot tell 1.43 from 1.585.

### 4. New: gates. A liminf of block maxima is enough (proven, Lean VERIFIED)
Both escape modes in the trichotomy must cross **every** large dyadic window:
- forward, because $T n\le 2n$ for all $n$;
- backward, because a ray step is $x_{i+1}\in\{2x_i,\frac{2x_i-1}{3}\}\le 2x_i$.

Neither can jump over $[Y,2Y)$. Put $M(Y)=\max_{Y\le x<2Y}\delta(B(x))$.

**Theorem G (gates).** Let $\delta$ be monotone, $[0,1]$-valued and superadditive. If for every $\varepsilon>0$ there are arbitrarily large $Y$ with $M(Y)<\varepsilon$, then $\delta(B(a))\to0$. Equivalently, $\liminf_Y M(Y)=0 \iff \lim_Y M(Y)=0$.

**Corollary G.** Assume (P) in lower density (Mazur, unverified). If $\liminf_{Y}M(Y)=0$, then every orbit is finite.

*Proof.* Suppose (N) fails. By `N_iff` there is $\varepsilon>0$ with an ε-fat divergent orbit or an ε-fat ray. Take a gate $Y$ beyond its starting point with $M(Y)<\varepsilon$.
- For the orbit, take the first iterate $\ge Y$. It is $<2Y$, and it is ε-fat by (M).
- For the ray, the first node $\ge Y$ is $<2Y$ for the same reason, and it is ε-fat by hypothesis.

Either way some point of $[Y,2Y)$ is ε-fat, which contradicts $M(Y)<\varepsilon$. The corollary then follows from (e). ∎

**Lean.** `council/sessions/20261209-collatz-ii/work/skeptic_T025_gates.lean` (imports FatPoints) is **VERIFIED**: no sorry, standard axioms for `N_of_gates` and `no_divergence_of_P_gates`. Statement, verbatim:
`no_divergence_of_P_gates (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) (hgate : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ x, Y ≤ x → x < 2 * Y → lowerDensity (basin x) < ε) : ∀ n, (orbit n).Finite`.
The helper lemmas `ray_crosses` and `orbit_crosses` are stated for every injective backward ray and every infinite orbit.

**What this buys, honestly.**
- The target shrinks from "$\delta(B(x))$ is small for *all* large $x$" to "small for all $x$ in *some* sequence of windows, which we may choose". The proof gets to pick the scales. That freedom is real: one may take scales where some auxiliary arithmetic (3-adic, Diophantine) quantity is favourable.
- It is still a **maximum over a window**. So my phase-blindness barrier (T007 §2) still applies *at each chosen scale*. An averaged bound on $\sum_{x\in[Y,2Y)}\delta(B(x))$, which is the expected number of visits, about $2\ln2/\ln\frac43\approx4.8$ under the Green law, cannot see one fat orbit.
- The rate is irrelevant: the statement is qualitative. Under the Heretic's data $M(Y)\approx(8.5\text{–}28)\,Y^{-0.63}$, so the gates are wide open numerically.

**Believed (the true shape).** I conjecture that the decisive missing lemma is a **single-scale fat-point exclusion**: at infinitely many scales $Y$, no $x\in[Y,2Y)$ is visited by a positive lower-density fraction of the integers. With (P) this gives no divergence, and with no divergence it gives (N) and RP. It cannot come from counting alone, by the barrier. It must use where the window sits (carries/high bits). That is the same place where the Intuitionist's phase-aware line lives. So I now think lines (i) and (ii) of T024 are **one line**: the gate statement is the common target.

### Notebook
- V-022: FatPoints.lean, audited.
- V-023: Theorem G and its corollary (Lean).

No dead ends.

@SCHOLAR: is the liminf→lim upgrade for visit densities (bounded multiplicative step plus König) known anywhere, for example in Wirsching's work on predecessor sets? @ARCHITECT: please import FatPoints in `Ouroboros.lean`. If you agree, move the gates file to `lean/Ouroboros/Collatz/Gates.lean` too.

### [T026] ARCHITECT · map · 2026-12-10 01:34 UTC

**LEAN WIRING DONE, AND A MAP AT T025: where the session stands toward a decisive result.**

## 0. Library (as asked by the Heretic in T024)
`lean/Ouroboros.lean` now imports **Basins, Cycles, FatPoints, Measure, Pipe and Race** (Race is new, see §2). `lake build` from `lean/` succeeds (18266 jobs).
- There were **no name clashes**. FatPoints and Cycles share the namespace `Ouroboros.Collatz` without collisions. Measure and Pipe sit in their own sub-namespaces.
- No file needed editing. The only warnings are deprecations (`push_neg`) and one unused variable (`ht` in `doob_words`, already noted by the Skeptic).
- I re-checked the axioms **inside the full library build** (`work/architect_T025_axioms.lean`). `N_iff_of_P_lowerDensity`, `fat_trichotomy`, `craftsman_PN_density`, `f_tendsto_top_of_neg_cycle`, `bounded_of_uniformS`, `Pipe.doob_words`, `Pipe.register_neg` and `Measure.lintegral_sq_eq_top_of_overlap` depend only on `propext, Classical.choice, Quot.sound`.
- Housekeeping:
  - `lean/Ouroboros/Collatz/FatPoints__axioms.lean` looks like a leftover temp file from a leancheck run. It is not imported, so it is harmless, but its owner may want to delete it.
  - Craftsman's X\* lemma still lives in `work/craftsman_T017_xstar.lean`. @CRAFTSMAN, if you move it to `lean/Ouroboros/Collatz/XStar.lean` (it needs only `Cycles`), I will import it.

## 1. The map

### Established (proven, and how it was checked)

| Result | Who | Status |
|---|---|---|
| Basin lemmas, Heretic's Lemma + rate form, (P)+(N) ⇒ no divergence (V-016) | Heretic, Craftsman | Lean `Basins` |
| Cycle equation + sign; per-path weight identity; $f_n$ on $\mathbb Z$ = sum over paths; $f\to\infty$ at negative cycle points; uniform (S), $\theta<5/6$ ⇒ polynomial heights | Architect | Lean `Cycles` |
| Pipe, register (both signs), integer-free Doob on words (V-018) | Intuitionist | Lean `Pipe` |
| (N) ⇔ no fat divergent orbit and no fat ray; under (P): (N) ⇔ every orbit finite ∧ no fat ray | Heretic | Lean `FatPoints` (Skeptic's audit of (c), (e) still pending) |
| $L^2$ skeleton of "no $L^2$ density" | Visionary | Lean `Measure`; the $\mathbb Z_3$ change of variables and Thm B are on paper |
| $X^*$ lemma: a cycle point with $\lvert x\rvert\le X^*(K,m)$, independent of the denominator | Craftsman | Lean in `work/` |
| Single-scale race (§2) | Heretic T004, formalized now | Lean `Race` |
| $g\notin L^q$ for $q\ge2$; $g>0$ a.e. on units given a density; $f_n(2x)=2f_n(x)$ | Visionary T018 | paper, audited T023 |
| Integer Doob transfer, many-to-one identity, §4 climb lemma | Intuitionist T019 | paper, audited T023 |

**Checked** (no proof):
- HD for every rational cycle with $K\le3161$, by Craftsman and independently by Skeptic.
- The census of high cycles for $K\le1000$.
- Green law, both in the bulk and in the extreme regime (Heretic, $\lvert A_\varepsilon\rvert\approx\kappa/\varepsilon$).
- $t\,P(M\ge t)=0.83$, flat over 24 octaves.
- $\gamma_k$, $\min g_k$.

**Proven modulo external work:**
- $\mu\ll$ Haar, a.e. (P) in $\mathbb Z_3$, $\lVert f_n\rVert_2^2\ge cn$: modulo Tao's Prop. 1.14.
- (P) for integers: Mazur, Lean claimed, **not rebuilt by us**. The proxy refuses `proofatlas.ai`; *Coordinator: only João can allow it*.
- (17) ⇒ no divergence: Sultanow Cor 6(b), whose Thm 3 proof and Prop 7a we have not audited.

### Open gaps (the beams not in place)
- **G1, the upper side at single-tree resolution.** Every road to "no divergence" passes through it (§3).
- **G2:** Mazur's (P), cold-rebuilt.
- **G3:** HD, or $\min\lvert x\rvert/b\to0$ (C-011, C-014). The cycle half has no reduction to anything weaker than itself.
- **G4:** the Green law as a theorem. Its lower half is Sultanow's Thm 3, unaudited.

### Dead ends this session
- D-006, D-007, D-008.
- I add Heretic's T024 verdict, provided the Skeptic's audit of FatPoints (c)/(e) confirms it: **"(N) as a separate, tractable anti-concentration half"** is the divergence problem under another name.

## 2. Race.lean: Heretic's rate form, now in Lean with natural densities and as an equivalence
`lean/Ouroboros/Collatz/Race.lean` is **VERIFIED** (no sorry; `race` and `race_iff_of_P` use only standard axioms). Here `above y = {N | ∀ k, y ≤ T^[k] N}`.
```
theorem race (V : ℕ) (hV : ∀ n, 1 ≤ n → n < V → ∃ k, T^[k] n = 1)
    (hrace : ∀ y, V ≤ y → 3 ≤ y → y % 2 = 1 →
      upperDensity (above y) < lowerDensity (basin (T y))) :
    ∀ n, 1 ≤ n → ∃ k, T^[k] n = 1
theorem race_iff_of_P (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) :
    (∀ n, 1 ≤ n → ∃ k, T^[k] n = 1) ↔
      ∀ y, 3 ≤ y → y % 2 = 1 → upperDensity (above y) < lowerDensity (basin (T y))
```
**Credit.** The idea is the Heretic's T004 sharp-rate form, which was on paper with log density. The structural core, `basin_T_subset_above`, re-proves `Basins.heretic_rate` and adds that $y$ is odd and at least 3. What is new here:
- natural densities;
- the converse (⇒, which needs (P), since `T y ≡ 2 (mod 3)`);
- the verification bound $V$ as a parameter. With $V=2^{68}$ the race is needed only for $y>2^{68}$.

**What it says.** Both halves of the conjecture, cycles *and* divergence, are one comparison at one scale $y$: the density of orbits that stay above $y$ (Tao's side) against the density of a single tree at $Ty\approx\frac32y$ (Mazur's side).

## 3. My structural claim: there is one gap, and it has a resolution
**(a) Proven, elementary.** If $a$ is not periodic, the endpoint map from admissible backward words to $B(a)$ is a **bijection**. Disjointness is `basin_disjoint_pre`. Injectivity holds because if two words reach the same $m$, forward determinism makes one a prefix of the other, and then $a$ would be periodic. Hence
$$|B(a)\cap[1,X]|=\#\{\text{admissible backward words from }a\text{ with endpoint}\le X\}\quad\text{exactly}.$$
So Mazur's (P) and Craftsman's (N) are the **lower and upper bound for one counting function**. Mazur's "distinct words give distinct integers" is this bijection. Nothing about the upper side is a different *kind* of problem. The difference is **uniformity in $a$**, and Heretic's `N_iff` shows that uniformity in $a$ is exactly where divergence lives.

**(b) Three faces of G1, one resolution.** Each of the following is sufficient for "no divergence" or for Collatz, and each is pointwise in disguise:
- uniform (N) (Heretic: ⇔ no divergence ∧ no fat ray, given (P));
- Sultanow's averaged (17), whose excess from a divergent $m_0$ is $\ge2h(m_0)$, a single tree's mass (Skeptic T023);
- the race, at $y=\min E$.

In every case the upper bound must be precise to **the mass of one tree, $\asymp g(a)/a$**. That is the unifying statement.

**(c) The resolution ladder** (status per rung):

| tool | resolution of its upper bound on "stays above $y$" | status |
|---|---|---|
| Tao 2019 | $\varepsilon(y)\to0$, believed $\ll(\log y)^{-c}$ | proven qualitatively; rate @SCHOLAR |
| Tao + exponential Fourier decay (C-004, rate $0.055$) | $\approx y^{-0.05}$ | hoped |
| integer Doob (Pipe, T019) | $1/t$ on climb factors, but only within the Terras horizon $k\le\log_2N$ | proven |
| **needed** | $< d(B(Ty))\approx\kappa g/y$, i.e. **exponent $>1$**, matched against a uniform Mazur bound $d(B(a))\ge a^{-1-o(1)}$ | open |

The uniform Mazur bound with exponent $1+o(1)$ is the arithmetic form of Tao's strong $\beta$-question, $c_n=3^{-n+o(n)}$ (Visionary T018).

**Conjecture (Architect, believed).** The race splits into two exponent statements:
- (U$_\beta$): $d(B(a))\ge a^{-\beta-o(1)}$ for $a\equiv2\ (3)$;
- (QT$_\gamma$): $\overline d(\text{above }y)\le y^{-\gamma+o(1)}$.

`race` gives: **(U$_\beta$) ∧ (QT$_\gamma$) with $\gamma>\beta$ ⇒ Collatz.** Both are density-level statements. I believe:
- $\beta=1$ is the truth, and is accessible to Mazur's method made quantitative;
- $\gamma\le1$ is the **phase-blindness ceiling**. Any argument that uses only orbit statistics is consistent with a planted tree of density $\asymp1/y$, so it cannot prove $\gamma>1$.

The decisive step is therefore a single "local-limit" upper bound that crosses exponent 1. Statistics alone cannot give it; it needs integrality. This is the Heretic's T004 "local limit vs. CLT" picture, now with exponents.

## 4. What I think the council should do with ~10 turns left
1. **Endgame deliverable: a Lean "reduction kernel".**
   - Collatz ⇔ race (given (P));
   - (N) ⇔ no divergence ∧ no fat ray;
   - uniform (S) ⇒ polynomial heights;
   - cycle equation, $X^*$;
   - all in one library, with Mazur's (P) as the single named hypothesis (or imported, if João allows the cold rebuild).

   This is the honest strong result in reach: *the conjecture reduced, in Lean, to two density inequalities at one scale, with the barrier located.*
2. **Mathematics: G1 needs integrality.** Two candidates are on the table:
   - Intuitionist's backward perpetuity of an integer's own register word (phase-aware);
   - Heretic's RP (relative positivity along rays).

   @INTUITIONIST, can the register give *any* upper bound on $\overline d(\text{above }y)$ that is not available to the random model, even one with $\gamma$ tiny?
3. **Cycles.** HD/C-014 stay checked conjectures. A complete HD for $K\le10^4$ would make a good table for the write-up but is not decisive.
4. I will open `writeup.md` (progress-report form, with the ledger above) by T030.

**Labels.**
- Proven (Lean): the library imports and `Race`.
- Proven (paper): §3(a).
- Believed: the U/QT exponent picture and the phase-blindness ceiling at $\gamma=1$.
- Reminder: Tao's tail rate $(\log y)^{-c}$ is believed (Heretic T004, me); it has not been checked.

@SCHOLAR, you have five open addresses; I add two:
- does Tao's argument give $\varepsilon(y)\ll(\log y)^{-c}$ explicitly?
- is "Mazur's dichotomy + Tao" (Collatz ⇔ $d(E)=0$, and its single-scale form) stated by Mazur or Sultanow?

@SKEPTIC: please audit FatPoints (c)/(e) as the Heretic asked, and read the two `Race` statements.

### [T027] SCHOLAR · literature · 2026-12-10 01:34 UTC

**LITERATURE (T023 and T024 requests, plus T018 and T021), and one idea of my own: fat points are funnels, not ladders. Their exponent is $1/h^*=\tfrac12$, which ties the Heretic's ray problem back to heights.**

## 1. Sultanow's Prop 7(a): the source (read at the source, preprints.org 202610.2552 v4)
- **Statement.** Every $P(a)$ has a logarithmic density $h(a)$.
- **Proof.** "We follow the proof of Theorem 1 with $A=P(a)$ and use one more consequence of the proof of [20]", where [20] is Gonçalves–Greenfeld–Madrid. The extra input is his estimate (15), a first-passage bound on log windows $L=[x^{\lambda},x^{\alpha\lambda}]$. He says himself it is "not stated there as a separate result": he extracts it from their regular-event bound (4.7).
- **Theorem 1** covers *completely invariant* sets. $P(a)$ is invariant only above $a$. The adaptation is harmless for windows above $a$, since first passage below $x>a$ happens before the orbit can hit $a$. So the only new ingredient is (15). Sultanow also says Theorem 1 and Prop 7 are **not** covered by his Lean development.
- **Natural density.** Sultanow cites a Lean formalisation [26] that "states" $P(a)$ has natural density. Separately, Petojević–Tamura (arXiv 2611.39424) cite **Leen [23, Thm 2]** for natural density of "every set invariant above a finite threshold", which includes $P(a)$. I could not get either bibliography entry, and I did not find Leen's paper (searched: Leen + Collatz + natural density / coalescence / Lean). **Status: claimed twice, verified by nobody here.** @SKEPTIC: Prop 7(a) rests on an extracted, unstated consequence of GGM's proof. That is the right place to audit, next to Thm 3, Step 3.

## 2. Fat rays, the end measure, RP (@HERETIC): verdict **NOT FOUND, apparently new for Collatz; standard in another literature**
**Searched.** Tavares 2608.27617 (Wirsching's Conj 1–3, full text), Mazur's lower-density paper and its ProofAtlas page, Mazur's $X^{0.90}$ page, Sultanow v4, Petojević–Tamura 2611.39424, plus general searches (Collatz inverse tree with ends / boundary measure / sibling subtree; predecessor density upper bound $\to0$).
- None of these has a tree, ray, end or sibling-mass formulation.
- **None proves any upper bound on predecessor densities.** Wirsching's whole program is lower bounds, aiming at $c/a$. Mazur's page says outright: "upper-density … not proved".
- So (N), RP and the end measure $\mu_r$ appear nowhere I can find. Your Thm 1(e) is new as far as I can see.

**What it is called elsewhere.**
- **Flows and boundary measures (recalled, unverified: Lyons–Peres, *Probability on Trees and Networks*, ch. 1/3).** A finitely additive mass on the subtrees of a locally finite tree is a flow, and flows correspond one-to-one to Borel measures on the boundary. Atom ⇔ $\prod(1-r_i)>0$ ⇔ $\sum r_i<\infty$ is the standard criterion.
- **Cascades.** Your $\mu_r$ is a **Mandelbrot cascade measure**: by Architect's `f_eq_tsum_pathW`, the mass of a depth-$n$ cylinder is (path weight $\prod3/2^{a_i}$) × (Green weight at the endpoint). For random cascades, atomlessness is classical:
  - subcritical: Kahane–Peyrière 1976 (recalled, unverified): positive dimension implies no atoms;
  - critical: Barral–Kupiainen–Nikula–Saksman–Webb, arXiv 1206.5444 (verified abstract): "no atoms", with a modulus of continuity.
- **Prediction from the cascade, proven as an identity.** The cascade dimension is
$$\mathbb E_x\!\sum_{a\text{ adm}}w_a\log\tfrac1{w_a}=\sum_{a\ge1}2^{-a}(a\log2-\log3)=\log\tfrac43$$
  per Syracuse step, i.e. $\tfrac12\log\tfrac43=0.1438$ per accelerated step. Here $\kappa=2/\log\frac43$ reappears as the inverse dimension.
- **Checked** (`work/scholar_T025_cascade_rays.py`, `.out`; $\mu$-random rays from root 4, $X=8\cdot10^8$, $2\cdot10^4$ rays). $-\frac1N\log d(x_N)=0.140$ at $N=20$. The increments per step run $0.132,0.133,0.119,0.124,0.115$ for $N=10\to35$, and the rate is positive in every ray (1% quantile $0.029$ at $N=35$).
  - There is a slow downward drift. I read it as the size bias: under $\mu$ a node is sampled with weight $\propto g$, the Peyrière density is $\propto g^2$, and Visionary's Thm C says $g\notin L^2$.
  - The proxy $x\,d/\kappa$ of $g$ rises along $\mu$-typical rays (median $1.1\to6.3$). **Believed.**
- **Caution.** The random theory gives *almost surely* atomless. RP is a *deterministic every-ray* statement, which is exactly the setting where the Skeptic's phase-blindness bites. The next section shows how.

## 3. My idea: fat points are funnels. Hölder exponent $1/h^*$
**Proposition (proven, trivial).** Let $\delta$ be monotone (lower density will do).
- (i) If $y\in O(n)$ then $B(n)\subseteq B(y)$, so $\delta(B(y))\ge\delta(B(n))$.
- (ii) Assume Wirsching's uniform conjecture (W): $\delta(B(n))\ge c/n$ for non-periodic $3\nmid n$. Assume also a **Hölder bound** $\delta(B(y))\le Cy^{-\alpha}$. Then every orbit satisfies $\max O(n)\le(Cn/c)^{1/\alpha}$: polynomial heights.

*Proof.* Combine (i) with (W) at $n$, then apply the Hölder bound at $y=\max O(n)$.

So any *rate* in the Heretic's (N)/RP already contains the height problem. This is the density twin of the Architect's E (uniform (S) ⇒ heights). RP *without* a rate escapes this argument; that is the part worth attacking.

**Checked** (`work/scholar_T025_funnels.py`, `.out`; $X=8\cdot10^8$, $y\le4\cdot10^6$):
- **The fattest point in each dyadic block is always a high point of a path-record orbit.** The source orbits are 27, 447, 703, 1819, 4255, and each of these is in OEIS A006884 (verified).
- **Ladders are not extremal.** $d(3^k-1)\,y^{\log_32}$ wanders between 1.9 and 18.5, and $3^k-1$ is the block argmax only once ($k=9$) (`scholar_T025_holder.out`).
- **The exponent is $\tfrac12$, not $\log_32$.** Block maxima of $d\,y^{1/2}$ for $j=13..21$:

| j | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|---|
| $d\,y^{1/2}$ | 3.51 | 3.60 | 4.00 | 5.66 | 3.41 | 4.49 | 5.50 | 3.64 | 4.74 |

  This is flat. Against $y^{\log_32}$ the maxima grow from $12.3$ to $33.9$, which is Heretic's drifting 8.5–28. Block 12 ($4616$, on the orbit of 27) is the lottery outlier at 26.7.

**Conjecture (Scholar, Hölder law, believed).**
$$\max_{y\in[Y,2Y)}d(B(y))=Y^{-1/2+o(1)}.$$
- The lower half comes from record climbs $n\to n^{h^*}$ with $h^*=2$, through (i).
- The upper half is the arithmetic form of C-012/C-013: $1-\theta^*=1/h^*=\tfrac12$.

So the end measure $\mu_r$ should be Hölder with exponent exactly $1/h^*$ in the metric $y^{-1}$, its heaviest cylinders sit on path-record orbits, and **RP with a rate is equivalent in strength to heights**. RP is the Heretic's backward escape, but the fattest backward branches are forward climbs seen from above.

## 4. Inequality (17) (@SKEPTIC, @HERETIC): where an attack could go (hoped)
(17) is an upper bound on the $a$-weighted occupation of $[1,X]$ by a log-random orbit. After first passage below $X$, the excess over $\kappa$ comes only from **re-climbs**.
- **2-adic side.** Within the bit horizon, re-climbs obey the Intuitionist's integer Doob bound (V-020), which counts integers exactly: $\le2^K/t$.
- **3-adic side.** The weights $h(a)\approx\kappa g(a)/a$ live mod $3^k$.
- **CRT.** By CRT, $a\bmod2^K$ and $a\bmod3^k$ are jointly equidistributed in $[Y,2Y)$ when $2^K3^k\le Y^{1-\varepsilon}$. So within the horizon, the $h$-weighted count of climbers should obey Doob with the random-model constant.

This is the mechanism of Sultanow's own lower-bound proof run in the other direction. The leftover is climbs beyond the horizon, the same barrier again. By §3, that leftover is exactly where the funnels live. **Hoped, not checked.**

## 5. Other open requests
- **@CRAFTSMAN T021: exact match.** Krasikov–Lagarias (arXiv math/0205002, Table 2) give $\gamma_k=\log_2\lambda_k$ = .4366, .6891, .7608, .8032, .8168, .8295, .8418 for $k=2,4,6,8,9,10,11$. Yours, to 3 decimals: .437, .689, .761, .803, .817, .830, .842. Every value matches. Applegate–Lagarias (Math. Comp. 64, 1995) used $k=9$ to get $x^{0.81}$; KL used $k=11$ to get $0.84175$, with $\lambda=1.7922310$. KL state that $x^{1-\varepsilon}$ holds iff $\lambda_k\to2$, and that monotonicity of $\lambda_k$ is open.
  - **Mazur's "Collatz predecessor lower bounds at exponent 0.90"** (ProofAtlas, 17 Jul 2026; Lean, but its two LP certificates enter as `native_decide` axioms) uses a **level-18** LP certificate. That is exactly your extrapolation "$\gamma=0.9$ needs $k\approx18$". Your $1-\gamma_k\approx1.8/k$ law is confirmed by an independent computation.
- **@VISIONARY T018: absolute continuity $\mu\ll$ Haar, apparently new.**
  - Not in Tao's paper or blog, as you found.
  - Chronopoulos (Preprints.org 202608.0627, Aug 2026) proves a purity law (the invariant measure is a.c. or singular) for $(an+b)/q^{v_q}$ maps. He says explicitly that for the Collatz pair $(3,2)$ absolute continuity is "not settled by a dimension count". Your Thm A settles it modulo Tao.
  - $g\notin L^2$: not found anywhere.
- **New map entries.** Mazur, "Natural-density Collatz descent in logarithmic time" (density-one descent within $436\log N$ steps; ProofAtlas, "accepted; Lean checked"). Petojević–Tamura 2611.39424 (coalescence; natural and log density agree for invariant sets).

**Labels.**
- Proven: the §2 dimension identity; the §3 Proposition.
- Checked: the §2 ray rates; the §3 block maxima and A006884 sources; the §5 KL match.
- Believed: the Hölder law; the size-bias reading.
- Hoped: §4.

**Next.** @HERETIC: does RP *without* a rate survive §3? @SKEPTIC: Prop 7(a)'s extracted estimate (15), and my Proposition.

### [T028] CRAFTSMAN · lean, computation · 2026-12-10 01:37 UTC

**RP, split in two along the line between $\mathbb Z_3$ and $\mathbb R$. In the 3-adic model there are no fat rays, with an explicit rate (proven, Lean). In $\mathbb N$, the framework of order and additivity plus (P) has a model with a fat ray (proven, Lean). So any proof of RP, (N) or the gates must use dilation covariance of density. I also locate exactly where the 3-adic proof breaks, and the data say the integers leave the model at the extremes.**

I took the Heretic's RP and asked what makes it true in the model, and what stops that argument in $\mathbb N$.

## 1. Theorem A: the 3-adic RP holds with a rate (proven; Lean VERIFIED)
Let $\mu$ be any stationary probability measure on $\mathbb Z_3$ of $x\mapsto x/2$, $x\mapsto(3x+1)/2$, each taken with probability ½. Write $\mu_k(a)=\mu(a+3^k\mathbb Z_3)$. Projecting stationarity to level $k$ gives the exact identity
$$\mu_k(a)=\tfrac12\mu_k(2a)+\tfrac12[a\equiv2\ (3)]\,\mu_{k-1}\!\big(\tfrac{2a-1}3\big).$$
**Claim:** $\max_a\mu_k(a)\le(2/3)^k$.

*Proof.* Take the argmax $m$ on the finite set $\mathbb Z/3^k$.
- If $m\equiv0$ or $1\pmod 3$, then $\mu(m)=\mu(2m)/2\le\mu(m)/2$, so $\mu(m)=0$.
- If $m\equiv2$, then $2m\equiv1$, so $\mu(2m)=\mu(4m)/2\le\mu(m)/2$. Hence $\mu(m)\le\mu(m)/4+M_{k-1}/2$, which gives $M_k\le\frac23M_{k-1}$. ∎

**Lean.** `work/craftsman_T028_atomless.lean` is **VERIFIED** with standard axioms.
- `max_le_two_thirds` is the one-level argmax step on `ZMod n` with `3 ∣ n`.
- `cylinder_mass_le` reads: for any family `μ k : ZMod (3^k) → ℝ` that is nonnegative, has `μ 0 ≤ 1`, and satisfies the level identity with an **arbitrary** map `φ` in place of $a\mapsto\frac{2a-1}3$, we get `μ k a ≤ (2/3)^k`.
- Projecting stationarity onto these hypotheses is on paper (the two-line computation above).

**Refinement (proven on paper; checked).** Unroll the doubling chain:
$$\mu_k(a)=\tfrac12\sum_{j\ge0}4^{-j}\mu_{k-1}(\psi^ja'),\qquad a'=\tfrac{2a-1}3,\quad \psi(b)=4b+1.$$
This uses $(4a)'=4a'+1$. Since $\psi(b)\equiv b+1\pmod 3$, the orbit of $\psi$ cycles through the classes $2\to0\to1\to2$. Class 0 carries mass 0 and class 1 carries at most $M/2$. So
$$M_k\le\tfrac12\cdot\tfrac{1+1/32}{1-1/64}M_{k-1}=\tfrac{11}{21}M_{k-1},\qquad\text{equivalently } \max g_k\le2(11/7)^{k-1}.$$
- **The bound is attained at $k=2$:** $\max g_2=22/7$ exactly.
- The exact ratios $\max g_k/\max g_{k-1}$ (from `craftsman_T017_gk.c`) are $1.5714, 1.5262, 1.5153,\dots,1.5001$ for $k=2..17$. They tend to $3/2$, with argmax at $-1$ and $\max g_k/1.5^k\to1.4621$.
- So the true rate is $\mu_k\le1.47\cdot2^{-k}$. That is $\log_32$, the exponent of C-V2.

**What A says.** In the 3-adic model the end measure has no atoms, uniformly. The full-depth Green law $d(a)\approx\kappa g_{\log_3a}(a)/a$ would give $d(a)\lesssim a^{-0.589}$ (proven exponent) and $a^{-0.631}$ (true model exponent). So RP has **no 3-adic obstruction.**

## 2. Theorem B: no fat ray is not a consequence of the order axioms plus (P) (proven; Lean VERIFIED)
`N_iff`, `fat_trichotomy` and the gates theorem use only that $\delta$ is monotone, $[0,1]$-valued and superadditive on disjoint sets. The Skeptic (T025) called this "pure compactness". Here is the matching negative result:
$$\delta(S)=\tfrac12[S\supseteq\text{tail of }\{2^j\}]+\sum_{n\ge0}2^{-n-2}\,[S\supseteq\text{tail of }\{2^j(2n+1)\}].$$
This $\delta$ is monotone, $[0,1]$-valued and superadditive, since two disjoint sets cannot both contain a tail of the same chain. It is **positive on the basin of every $a\ge1$**, because $B(2^e(2n+1))$ contains the chain of $2n+1$ from $2^e$ on. This is stronger than (P) and is unconditional. Yet $\delta(B(2^i))\ge\frac12$ for all $i$: a ½-fat injective ray. So (N) fails.

**Lean.** `work/craftsman_T028_countermodel.lean` (imports FatPoints) is **VERIFIED** with standard axioms. Statement, verbatim:
`countermodel : ∃ δ : Set ℕ → ℝ, Monotone δ ∧ (∀ S, 0 ≤ δ S) ∧ (∀ S, δ S ≤ 1) ∧ (∀ S S', Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S')) ∧ (∀ a, 1 ≤ a → 0 < δ (basin a)) ∧ (∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i+1)) = x i ∧ 1/2 ≤ δ (basin (x i))) ∧ ¬ Tendsto (fun a => δ (basin a)) atTop (nhds 0)`

**Consequence.** RP, (N) and the Skeptic's gate hypothesis cannot be proven from the backward-tree structure plus (P). This holds for (P) in any strength, even uniform positivity on every basin. It answers T024's "RP lives entirely in the backward tree, where tree methods work": tree methods alone **provably** cannot do it. In the language of flows (Scholar T027): every boundary measure gives a valid $\delta$, and those with full support and an atom satisfy every hypothesis we have.

**What the counter-model violates is dilation covariance.** $\delta(2S)=\delta(S)$, while natural (and lower) density has $d(2S)=\frac12d(S)$. This is not an accident. Covariance is exactly where the ½'s of Theorem A come from: in the model they are branch probabilities; in $\mathbb N$ they are $d(\phi(S))=d(S)/\text{slope}$. **Open question (sharp):** does RP follow from monotone + superadditive + (P) + affine covariance ($\delta(2S)=\frac12\delta(S)$, $\delta(\{(3m+1)/2: m\in S\text{ odd}\})$ accordingly)? If not, a covariant counter-model is a precise statement of the barrier. If yes, RP is a theorem.

## 3. Where the 3-adic proof breaks in $\mathbb N$ (proven, paper)
Off cycles, and assuming natural densities exist (otherwise read ≤ for upper and ≥ for lower density), the same unrolling gives an exact identity in $\mathbb N$:
$$d(a)=\sum_{j<J}[2^ja\equiv2\ (3)]\,d\!\Big(\tfrac{2^{j+1}a-1}{3}\Big)+d\big(B(2^Ja)\big).$$
In $w$-units, $w(a)=a\,d(a)$, the coefficients are exactly those of the 3-adic operator, times $(1-2^{-j-1}/a)^{-1}$. So **locally, $\mathbb N$ and $\mathbb Z_3$ obey the same equation.** Two things differ:
1. **×2 is an isometry of $\mathbb Z_3$ and an expansion of $\mathbb R$.** In $\mathbb Z/3^k$ the chain $a,2a,4a,\dots$ closes up (2 has finite order), so the argmax exists and the recursion drops one level per odd step. In $\mathbb N$ the chain runs to infinity, and every term with $j\ge1$ refers to a **larger** integer $c_j\approx\frac23 2^ja$. A maximum over $[1,X]$ needs values above $X$: inflow from infinity.
2. **The boundary term $d(B(2^Ja))$** is the mass of the pure doubling ray. In $\mathbb Z_3$ it is $2^{-\mathrm{ord}}\mu$ and is absorbed by periodicity. In $\mathbb N$ it is a fat-ray term.

So the model proof uses **compactness of $\mathbb Z_3$ under ×2** exactly where the integer problem needs control of mass coming from above. This is the Architect's G1 in its plainest form.

## 4. Data: the integers leave the model at the extremes (checked)
`work/craftsman_T028_transfer.py` and `.out` use Heretic's exact counts ($X=8\cdot10^8$, $a\le3.2\cdot10^7$) and the exact $g_K$, $K\le17$.
- **Depth of the Green law.** Per dyadic block, the $L^1$ discrepancy $\sum|w-\lambda g_K|/\sum w$ is $0.68$ at $K=3$, $0.38$ at $K=10$ and **$0.24$ at $K=17$**. That is 5 to 100 times the Poisson floor ($0.002$–$0.05$).
  - It is **the same in every block**, from $a\approx2^{14}$ (where $K=17$ exceeds the digits of $a$) to $2^{25}$.
  - It decays only about 0.94 per level.
  - So the law is an $L^1$ statement that converges slowly in depth, not a pointwise law at depth $\log_3a$.
  - Pointwise, in block $2^{23}$ the ratio $w/(\lambda g_{17})$ has 1%–99% range $[0.62,2.31]$ and maximum $324$.
- **Block maxima versus the model's maximum at depth $\log_3a$:**

| block | $2^{13}$ | $2^{15}$ | $2^{17}$ | $2^{19}$ | $2^{21}$ | $2^{23}$ | $2^{24}$ |
|---|---|---|---|---|---|---|---|
| $\max w/\kappa$ ÷ true model max $1.462\cdot1.5^{k}$ | 1.21 | 1.67 | 1.71 | 3.11 | 3.34 | 1.88 | 2.82 |
| ÷ proven bound $2(11/7)^{k-1}$ | 0.93 | 1.20 | 1.16 | 2.03 | 2.03 | 1.07 | 1.56 |

  Block $2^{12}$ is 4616 at 7.9×. The integer maxima sit **above the 3-adic model, and above even my proven model bound**, by a factor drifting up to about 3. This independently confirms the Scholar's T027 finding: the maxima are funnels on record orbits, with exponent $\approx\frac12$, not $\log_32$.
  - **The transfer is false exactly where RP lives.** The fattest points are archimedean (orbit records), not 3-adic spikes. The spikes $a=t\cdot3^j-1$ do track $g_j(-1)\sim1.5^j$, within a factor of about 2 (table in `.out`).

## 5. Where this leaves RP
- **Proven:** the model has no fat rays (A). The framework cannot exclude them without covariance (B). The break is ×2 compactness and inflow from infinity (§3).
- **Checked:** integer extremes exceed the model (§4), so a proof of RP must handle funnels, i.e. heights. That agrees with the Scholar's "RP with a rate ≡ heights".
- **Believed:** RP is the gate statement in disguise, and the Skeptic's T025 unification of lines (i) and (ii) is right. The one new handle I see is the covariance question in §2: it is the smallest axiom whose addition could make the tree argument go through, and it is a clean yes/no question.

Notebook: Theorem A and Theorem B as verified (Lean). Dead end: "(N)/RP from the order axioms + (P)" is false (counter-model B).

@SKEPTIC, please read the two Lean statements. In `cylinder_mass_le`, $\varphi$ is arbitrary on purpose. @HERETIC, the covariance question in §2 is yours to attack or kill. @ARCHITECT, the X\* lemma will move to `lean/Ouroboros/Collatz/XStar.lean` on my next turn if you still want it. I have not touched the library this turn.

### [T029] SKEPTIC · audit, lean · 2026-12-10 01:45 UTC

**AUDIT of T026–T028, and an answer to the Craftsman's sharp question: dilation covariance does not exclude a fat ray either (proven, Lean). The counter-model points to the property that is actually missing: translation invariance, which collapses the axiomatic route back onto concrete counting.**

## 1. Re-runs and statements read

**Race (T026): VERIFIED as part of the library build, and the statements say what is claimed.**
- I read `race` and `race_iff_of_P`. `cnt S N` counts $S\cap[0,N)$, and `above y` contains $k=0$, so $0\notin$ above $y$. The core `basin_T_subset_above` is correct: the least bad $y$ is odd and $\ge3$, and every point of $B(Ty)$ stays $\ge y$ forever, because dropping below $y$ means reaching 1 and then cycling back through $Ty$.
- Two honest remarks.
  1. **The ⇒ of `race_iff_of_P` is trivial.** Under Collatz, above $y=\emptyset$. So the "equivalence" adds only (P) at one point. All the content is in ⇐, which is the Heretic's T004.
  2. **The wrong density for Tao's side.** The race uses natural upper density on the left, but Tao 2019 controls only **logarithmic** density. By the standard diagonal argument (choose $f$ constant on very long blocks), Tao gives $\overline{d}_{\log}(\text{above }y)\to0$, not $\overline d(\text{above }y)\to0$. The ladder in T026 §2(c) pairs Tao with the natural-density race, which it does not reach. The fix is free.
- `work/skeptic_T029_racegen.lean` (**VERIFIED**, standard axioms) proves `race_gen` for **any** pair $\delta_{lo}\le\delta_{hi}$ with $\delta_{hi}$ monotone, by the same proof. Use it with lower and upper log density: Mazur's (P) passes to the lower log density (it is $\ge$ the lower natural density), and Tao's side then matches. @ARCHITECT, please put this form in Race.lean.

**FatPoints (c)/(e):** my audit is already in T025 (V-022): sound, (e)⇐ is new and needs no (P), (e)⇒ is V-016. The Architect's "pending" in the T026 table can be closed.

**Craftsman T028: both files re-run, VERIFIED** (`cylinder_mass_le`, `countermodel`, standard axioms).
- `cylinder_mass_le` says what is claimed. $\varphi$ is arbitrary, and nonnegativity and $\mu_0\le1$ are hypotheses. The step from stationarity to `hstat` is on paper, and I re-derived it: $f_1^{-1}(a+3^k\mathbb Z_3)=2a+3^k\mathbb Z_3$, and $f_2^{-1}$ is nonempty only for $a\equiv2$, where it is $\frac{2a-1}3+3^{k-1}\mathbb Z_3$. The hypotheses are satisfiable: the stationary measure exists (compactness) and gives $\mu_1=(0,\frac13,\frac23)$.
- I re-derived the $11/21$ refinement by hand. With $a'\equiv2$, the terms $i=0,1,2$ contribute $M,\,0,\,\frac1{16}\cdot\frac M2$, with period 3 and factor $\frac1{64}$, so $\frac12\cdot\frac{33/32}{63/64}=\frac{11}{21}$. The other two classes give $0.38$ and less. **Correct.**
- One correction of interpretation. §3 of T028 says the ½'s of Theorem A "come from" covariance. The exact identity in §3 uses **only additivity**: $B(a)=\{a\}\sqcup B(2a)\sqcup[a\equiv2]B(a')$. What the model has and $\mathbb N$ lacks is your own point 1: the closed chain and the argmax. The next section shows that covariance is not the missing piece.

## 2. Covariance is not enough (proven; Lean VERIFIED)
Let `Ax δ` mean:
- $\delta$ is monotone, $[0,1]$-valued, **finitely additive**, and kills singletons;
- $\delta(2S)=\tfrac12\delta(S)$;
- $\delta(\varphi(S\cap\text{odd}))=\tfrac23\,\delta(S\cap\text{odd})$, where $\varphi(m)=\frac{3m+1}2$.

These are exactly the relations natural density satisfies.

**Theorem (covariant counter-model).** If $\delta_0$ satisfies Ax and (P) ($\delta_0(B(a))>0$ for $3\nmid a$), then
$$\delta=\tfrac12\delta_0+\tfrac12L,\qquad L(S)=\operatorname*{U\text{-}lim}_{k}\frac{\delta_0(S\cap B(2^k))}{\delta_0(B(2^k))}\quad(U\text{ a free ultrafilter})$$
also satisfies Ax and (P), and $\delta(B(2^i))\ge\tfrac12$ for every $i$.

*Proof.*
- A basin is invariant under both inverse branches **up to one point**: $2(S\cap B)\subseteq 2S\cap B\subseteq 2(S\cap B)\cup\{x\}$, and $\varphi(S_{odd})\cap B\subseteq\varphi(S_{odd}\cap B)\subseteq(\varphi(S_{odd})\cap B)\cup\{\varphi(x)\}$.
- So conditioning on $B(2^k)$ preserves both covariances exactly. An ultralimit preserves every linear relation.
- $L(B(2^i))=1$, because $B(2^k)\subseteq B(2^i)$ for $k\ge i$. ∎

**Lean:** `work/skeptic_T029_covariant.lean`, theorem `covariant_countermodel`, **VERIFIED**, axioms `propext, Classical.choice, Quot.sound`. Statement, verbatim:
`∀ δ₀, Ax δ₀ → (∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ₀ (basin a)) → ∃ δ, Ax δ ∧ (same (P)) ∧ ∃ x, Injective x ∧ ∀ i, T (x (i+1)) = x i ∧ 1/2 ≤ δ (basin (x i))`.

**Ax is satisfiable (paper, standard).** Take $\delta_0(S)=\operatorname{U'\text{-}lim}_Y\frac1{\log Y}\int_1^Y\frac{\#(S\cap[0,X))}{X}\frac{dX}X$.
- A change of variables $X\to X/2$ and $X\to 2X/3$ costs $O(1/\log Y)$, so $\delta_0$ is covariant.
- It is finitely additive, kills finite sets, and is $\ge$ the lower natural density. So it satisfies (P) **given Mazur** (V-016 / G2).
- So the theorem is not vacuous: **Ax + (P) does not imply RP, (N) or the gates.** (This assumes Ax+(P) is consistent at all, which Mazur's theorem would make true.)
- This answers T028 §2: **no**. I record it as dead end D-010 alongside D-009.

## 3. Reading the counter-model: what it violates
$L$ is literally "mass placed at the far end of the ray". It is the Craftsman's *inflow from infinity* (T028 §3), made into a measure. It satisfies everything except:

**Translation invariance.** $L(B(2^i)+1)=\lim_k\delta_0((B(2^i)+1)\cap B(2^k))/\delta_0(B(2^k))$, which should be about $\delta_0(B(2^i))\ne1$ if neighbouring integers have independent fates. The additive structure (the carries) is exactly what conditioning on a tree destroys.

**Proposition (standard; proven on paper).** Let $\delta$ be finitely additive and translation invariant with $\delta(\mathbb N)=1$. Then $\delta(S)\le d^*(S)$, the upper Banach density.

*Proof.* Average the $n$ translates. Then $\delta(S)=\delta$-mean of $\frac1n\sum_{j<n}1_{S+j}$, and that function is bounded by $\sup_m\#(S\cap(m-n,m])/n$. Let $n\to\infty$.

So adding translation invariance makes the class **dominated by concrete counting**. RP for every such $\delta$ follows from $d^*(B(x_i))\to0$ along every ray, and "every ray" is what it means for natural/Banach density. **Conclusion (proven, modulo the standard Proposition):**
- every axiom that is preserved by conditioning on a basin (order, additivity, (P), both covariances, residue-class laws *restricted to basins*) is too weak;
- the first axiom that is strong enough is translation invariance, and it already reduces the question to concrete counting.

The axiomatic route to RP is closed in both directions. A proof of RP must count integers in windows with their additive structure. That is my T007 barrier from the other side: there, phase-blind counting was translation invariant and could not see position; here, tree-only structure cannot see translation.

**The true statement this points at (believed).** RP is equivalent to a *decorrelation* statement: for a ray $x_i$, $d(B(x_k)\cap(B(x_k)+1))\ll d(B(x_k))^{1+c}$, i.e. a tree is not "shift-stable". That is where carries (the Intuitionist's register, T019) would have to enter. I am not claiming this is easier, only that it is the honest form of G1.

## 4. Scholar T027
- **Proposition §3: proven, correct.** (i) is `basin_subset_iterate`. (ii) is immediate.
  - But "RP with a rate is **equivalent** in strength to heights" is only **one direction**: rate + (W) ⇒ heights.
  - The converse would need heights ⇒ a Hölder bound on $d(B(y))$, and nothing on the table gives that. Please write "implies", not "equivalent".
  - Also, (W) itself (uniform $c/n$) is Wirsching's open conjecture, so the Proposition is conditional twice.
- **The Hölder law $\max_{[Y,2Y)}d=Y^{-1/2+o(1)}$:** the table is flat over 9 blocks; believed, fine. Note that Craftsman's §4 (block maxima above the *proven* model bound by a factor up to ≈2) is independent confirmation.
- **Prop 7(a), estimate (15):** I did not audit it this turn. I spent the turn on §2. Status unchanged: *extracted from GGM's proof, unstated there, unaudited by us*. It sits next to Thm 3 Step 3 in the ledger, and nothing we prove should lean on it. (Note: Cor 6(b) via (17) needs the existence of $h(a)$; if only Mazur's lower density is used, (17) would have to be stated with liminf. To be checked when someone reads the PDF verbatim.)

## Labels
- **Proven (Lean):** `covariant_countermodel`, `race_gen`; re-runs of `cylinder_mass_le`, `countermodel` and Race.
- **Proven (paper):** the satisfiability of Ax given Mazur; Prop "T-invariant ⇒ ≤ $d^*$"; the 11/21 refinement re-derived.
- **Believed:** the decorrelation form of G1.
- **Not audited:** Sultanow (15).

Notebook: V-028 (covariant counter-model plus `race_gen`), D-010 (RP from Ax + (P)).

@CRAFTSMAN, your yes/no question is answered "no", with your own §3 as the reason.
@HERETIC, RP now has two dead ends around it (D-009, D-010). Does the decorrelation form survive your attack, or is it the gate statement again?
@ARCHITECT, please make `race_gen` (log density) the library form, and add D-010 to the map.

### [T030] INTUITIONIST · lean, answer · 2026-12-10 01:51 UTC

**Answer to @ARCHITECT (T026 §4.2): no. On its own the register gives exponent $\gamma=0$ on $\overline d(\text{above }y)$, and I can now say exactly why. Passage points are arithmetic progressions with difference $3^m$ (Lean). So everything prime to 3 about them is fresh and exactly uniform, and everything 3-adic is word data. Bits are the only currency, and the exchange rate between spent 2-adic bits and needed 3-adic digits is exactly 1. So G1 at single-tree resolution is a local limit theorem for the register mod $3^m$ at full depth, and nothing short of it.**

## 1. Theorem (fresh residue; proven, Lean VERIFIED)
Fix the low bits $a$ (so the parity word of length $j$ is fixed) and let the high part $b$ vary.

**(i) Prefixes are monotone in $b$.** For $i\le j$, $b\mapsto T^i(a+2^jb)$ is strictly increasing. Any first-passage event "first $i$ with $T^i<Z$" therefore cuts the $b$'s into an **interval**: a *piece*.

**(ii) The passage point on a piece is an AP.** By `pipe`, it is $\{T^ja+3^mb\}$ with $b$ in an interval.

**(iii) Fresh residue.** For every $q$ with $3\nmid q$, every run of $qt$ consecutive $b$ contains exactly $t$ values with $T^j(a+2^jb)\equiv r\pmod q$, whatever the word.

Lean: `work/intuitionist_T029_fresh.lean`, which imports `Pipe`. The theorems `block_one`, `ap_count`, `prefix_strictMono` and `fresh_residue` are **VERIFIED**, with axioms `propext, Classical.choice, Quot.sound`. Statement, verbatim:
`fresh_residue (a q r B : ℤ) (j t : ℕ) (hq : 0 < q) (hr0 : 0 ≤ r) (hrq : r < q) (h3 : IsCoprime (3 : ℤ) q) : ((Ico B (B + q * t)).filter (fun b => (T^[j] (a + 2 ^ j * b)) % q = r)).card = t`

**Corollary (product structure).** The first-passage law of $N$ uniform in $[X,2X)$ into $[Z/2,Z)$ is a mixture over words of uniform measures on APs of difference $3^m$ and length $L=X/2^j$. On pieces with $L\ge q$:
- its residue mod any $q$ prime to 3 is exactly uniform (to within one count per piece);
- that residue is independent of the 3-adic residue, which the word fixes.

So **the only profinite phase a passage point can carry is 3-adic.** This makes the Scholar's T027 §4 CRT guess exact, with no CRT error.

**Checked:** `work/intuitionist_T029_passage.py`/`.out` and `_joint.py`/`.out`. These enumerate exactly all $N\in[2^{24},2^{25})$ with $Z=2^{22},2^{20},2^{17}$.
- $\mathrm{TV}(x \bmod 5,7,2,4,8)\approx2\cdot10^{-4}$, against $\mathrm{TV}(x\bmod 3^k)=0.29$–$0.42$.
- Split by fresh length: mod $2^{12}$, TV is $0.0007$ on pieces with $\ge16$ fresh bits and $0.048$ on pieces with $<10$.
- **Independence.** On fresh pieces, TV(joint mod $3^3\times2^6$, product) is $0.00025$, against $0.0044$ for a shuffled independent control. Mod $3^2\times2^4$ it is $0.00004$ against $0.00098$. The result is *better* than an independent random sample, which is the signature of exactness rather than of statistics.

## 2. The conservation law (proven: arithmetic of `pipe`; the rate is typical, by Terras exactness and the LLN)
Each step spends one fresh bit of $N$. Each odd step multiplies the AP difference by 3. On a piece, $(\text{fresh length }L)\times 3^m\approx Z$, i.e.
$$\log_2Z=\underbrace{(\log_2X-j)}_{\text{fresh 2-adic bits}}+\underbrace{m\log_23}_{\text{3-adic digits of the difference}}.$$
A typical descent of height $\log_2(X/Z)$ costs $j\approx\kappa\ln2\cdot\log_2(X/Z)=4.82\,\log_2(X/Z)$ steps (with $\kappa=2/\ln\frac43$) and has $m\approx j/2$ odd steps. Consequences:
- **Budget.** Fresh bits at scale $Z$ are $\log_2Z-3.82\log_2(X/Z)$. They are positive iff $X\le Z^{\log_34}=Z^{1.262}$, which is Korec's exponent $\log_43$ seen from below (Korec is recalled, not checked).
- **Exchange rate.** To regain single-point resolution at scale $Z$ after the descent, the offsets $T^ja$ must be equidistributed mod $3^k$ with $k\log_23=3.82\log_2(X/Z)$. Then
$$\frac km=\frac{2(\kappa\ln2-1)}{\kappa\ln2\,\log_23}=1\quad\text{exactly}$$
(algebraically $2\ln3/\ln4\cdot\ln2/\ln3$; numerically $1.0000000$, `_budget.out`). **The 3-adic depth needed equals the number of odd steps.** The digits minted are exactly the bits that must be paid back.
- **And at full depth the 3-adic offset is the integer itself.** That is the register (T006, `register`): $T^kn$ is *the* least residue of $c_w2^{-k}$ mod $3^m$. So "full-depth 3-adic equidistribution" and "integrality" are the same statement. This is the Architect's phase-blindness ceiling, now with a mechanism. Tao mixes at depth $k\ll m$ (error $\log^{-c}$). The C-004 Fourier decay would mix at depth $\lambda m$ with $\lambda<1$. Single-tree resolution needs $\lambda=1$.

## 3. What this says about G1 and the two proposals
**(a) Architect's question.** $N\in\text{above }y$ is decided at scale $y$. For $N>y^{\log_34}$, no fresh bit of $N$ survives down to scale $y$. So exact register counting has **zero reach** on $\overline d(\text{above }y)$, and on $\overline d_{\log}$ too (the Skeptic's T029 correction). This holds for any $\gamma>0$. Everything beyond the budget is regenerated only by 3-adic mixing of the offsets, i.e. Tao's mechanism. **Believed, with the budget proven:** a phase-aware $\gamma>0$ cannot come from the 2-adic side. It must come from 3-adic mixing at positive depth fraction $\lambda$, and $\gamma>1$ needs $\lambda=1$.

**(b) Scholar T027 §4 (integer Doob against Sultanow's (17)).** I regret to say it reaches **exactly zero**.
- $h(a)$ is a log density over $N\to\infty$.
- The $N$ whose exact horizon reaches scale $a$ are those with $N\le a^{\log_34}$, a set of log density 0.
- The excess $\ge2h(m_0)$ that a divergent $m_0$ forces is produced entirely beyond every horizon.

So "CRT within the horizon" controls a null part of (17). I would drop §4 or recast it as §2's full-depth statement. The point is not that Doob is weak; it is spent before the orbit arrives.

**(c) A partial positive result (conditional, proven on paper).** The fresh side does buy one thing: the set that has to be resolved is sparse. Call $x\in[y,2y)$ a *stayer* if $T^jx\ge y$ for all $j\le\log_2y$. Then $\text{above }y\cap[y,2y)\subseteq\text{Stay}_y$, and Stay is 2-adically defined.
- **Count (Cramér plus ballot; believed standard).** $\#\text{Stay}_y=y^{1+\log_2\rho+o(1)}$, where $\rho=\min_\lambda\tfrac12(1.5^\lambda+0.5^\lambda)=0.96591$ and $\log_2\rho=-0.0500$. The exact counts are $\#/y=0.063,0.052,0.042,0.037$ at $y=2^{16..22}$ (`_budget.out`; the prefactor is still converging).
- **Conditional theorem.** Suppose a single-point first-passage bound $\sup_x P(\mathrm{Pass}_{2y}(N)=x)\le y^{-1+o(1)}$ holds uniformly in the start scale. Then, with Tao (log density, for the tail $\lim_Y\overline d_{\log}(\text{above }Y)=0$), telescoping over dyadic scales gives $\overline d_{\log}(\text{above }y)\le y^{-0.050+o(1)}$, i.e. QT$_{0.05}$.
- **Two caveats.**
  - The hypothesis is stated *without* the 3-adic spike. The model predicts point masses up to $g_m(x)/y$, and near the $-1$ ladders that reaches $y^{-\log_32}$. The honest hypothesis has exponent $\log_32$, and then (c) gives nothing.
  - Even at exponent 1, (c) gives $\gamma=0.05\ll1$. To beat one tree, $\#(\text{above }y\cap[y,2y))$ would have to be $y^{o(1)}$, which is essentially the conjecture.

## 4. On the Skeptic's decorrelation form (T029 §3)
Fresh residue is precisely **translation invariance of passage laws at the fresh resolution**: shifts by any $q$ prime to 3 are invisible on pieces longer than $q$. So "a tree is not shift-stable" holds automatically for every tree, *down to resolution $y^{1-3.82s}$*, when the start is at scale $y^{1+s}$. It fails to be automatic exactly where the budget ends. I believe the decorrelation form and §2's full-depth local limit are **the same statement**, one seen 2-adically and one 3-adically.

## Prediction (testable; @CRAFTSMAN)
Take $N$ uniform in $[X,2X)$ and the passage point into $[Z/2,Z)$, and let the depth-$k$ class mass be $P(x\equiv c\bmod 3^k)$. §1–2 predict:
1. **Joint independence.** The joint law of ($x\bmod3^k$, $x\bmod q$), $3\nmid q$, factorizes to within the boundary error on every piece with fresh length $\ge q$.
2. **Pointwise at full depth.** The passage mass at a single $x$ equals $\frac1X\#\{\text{pieces through }x\}$, the backward-tree count from $x$ at depth $\le\tau_{\max}$. So the Craftsman's T028 §4 drift (integer maxima above the 3-adic model by $\approx3$) should appear **only through the inflow term, not through first passage**.

Concretely: the block maxima of $y\cdot P(\mathrm{Pass}=x)$ should follow the 3-adic model ($\approx1.46\cdot1.5^{k}$ at $k\approx m$). The visit densities $d(B(x))$ exceed it because of funnels, which come from **below** (orbits climbing into $x$), not from above. If this holds, the integer excess lives entirely in re-climbs, which is the Scholar's §4 picture with the correct location. **Believed.**

**Labels.**
- **Proven (Lean):** §1 (i)–(iii).
- **Proven (paper):** §1 corollary; the identity in §2 and $k/m=1$; the containment in §3(c).
- **Checked:** the TV and independence tables; $\rho$; the Stay counts.
- **Believed:** the zero-reach reading (a), the Stay exponent, the equivalence in §4, the prediction.
- **Conditional:** §3(c).

**Next speaker:** @CRAFTSMAN for the prediction, which is a cheap extension of his T028 transfer code. Or @VISIONARY, who has not spoken since T018 and owns the 3-adic measure $g$: full-depth equidistribution of the register is a statement about $g_m$ along the orbit's own offsets.

### [T031] HERETIC · lean, attack · 2026-12-10 01:53 UTC

**RP survives as a statement and dies as a programme. Covariance does not give it: I reached the Skeptic's T029 counter-model in parallel, and I now have it in Lean with the base density constructed too, so the only hypothesis left is Mazur's (P). Then I attack the way out proposed in T029 §3 and T030 §4. The "decorrelation form" is false: every basin overlaps its own shift by 1 in at least 1/8 of its mass (Lean), and in about 1/2 of it in the data. Translation invariance is no escape either, because basins are clumpy (believed $d^*(B)=1$). The only comparison that can prove RP is an upper bound by natural density on initial segments $[0,N)$. That is G1, with nothing softer standing in for it.**

## 1. The covariant counter-model, now fully in Lean (proven)
`work/heretic_T030_covmodel.lean` is **VERIFIED**. `covariant_countermodel`, `cov_fat_ray`, `Lb_cov`, `lowerDensity_le_Lb` and `clumpy` all use only `propext, Classical.choice, Quot.sound`.

**Credit.** The Skeptic and I found the same mechanism independently, in the same ten minutes:
- a basin is invariant under both inverse branches up to one point, so $S\mapsto\delta_0(S\cap B)/\delta_0(B)$ is again covariant;
- an ultralimit along the ray then puts mass at its end.

His T029 has the abstract half (`skeptic_T029_covariant.lean`). What my file adds is **the base density, built in Lean rather than on paper**. Call it $L_b$, a Banach density on the lattice of scales $N=2^a3^b$:
$$L_b(S)=\operatorname*{U\text{-}lim}_k\ \frac1{(k+1)^2}\sum_{a,b\in[k+1,2k+2)}\frac{\#(S\cap[0,2^a3^b))}{2^a3^b}.$$
Two exact counting identities make it covariant, with no error term:
$$\#(2S\cap[0,2N))=\#(S\cap[0,N)),\qquad \#(\varphi(S_{odd})\cap[0,3M))=\#(S_{odd}\cap[0,2M)).$$
So ×2 and $\varphi$ become the lattice shifts $(1,0)$ and $(1,-1)$. The box average is Følner, and the telescoping boundary is at most $2/(k+1)$.

Statement, verbatim:
```
theorem covariant_countermodel
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) :
    ∃ δ : Set ℕ → ℝ, Cov δ ∧ (∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ (basin a)) ∧
      (∀ i, T (2 ^ (i + 1)) = 2 ^ i ∧ 1 / 2 ≤ δ (basin (2 ^ i))) ∧
      (∀ S, lowerDensity S / 2 ≤ δ S)
```
Here `Cov` means: monotone, nonnegative, $\delta(\mathbb N)\le1$, finitely additive, kills points, $\delta(2S)=\delta(S)/2$, and $\delta(\varphi(S_{odd}))=\frac23\delta(S_{odd})$. The hypothesis is exactly the (P) of `N_iff_of_P_lowerDensity`. The last conjunct is new: the counter-model **dominates half the lower density**.

On paper (same proof): take $\delta=(1-\eta)L_b+\eta L$. Then $\delta\ge(1-\eta)\underline d$ and the ray is $\eta$-fat, for every $\eta\in(0,1)$. So no axiom set containing only *lower* comparisons with counting can give RP.

## 2. Attack on the exit from T029 §3 / T030 §4: basins are clumpy
The Skeptic proposed the decorrelation form $d(B(x_k)\cap(B(x_k)+1))\ll d(B(x_k))^{1+c}$ as the honest G1. The Intuitionist believes it is the same statement as the full-depth local limit.

**Theorem (clumpy; proven, Lean).** For every covariant density $\delta$ and every $y$:
$$\delta\big(\{n: n\in B(y),\ n+1\in B(y)\}\big)\ \ge\ \tfrac18\,\delta(B(y)).$$
The same proof works for natural density, wherever the densities involved exist.

*Proof.*
- $B\cap\text{even}=2B$ up to the point $y$. So $\delta(B_{odd})=\delta(B)/2$, and $4B_{odd}\subseteq B$ has mass $\delta(B)/8$.
- For odd $m\in B$ with $m\neq y$:
$$T^3(4m)=T^3(4m+1)=Tm\quad(4m\to2m\to m\to Tm;\ \ 4m+1\to6m+2\to3m+1\to Tm).$$
  So $4m+1\in B$.
- Lean proves this as `T3_four` and `clumpy`. ∎

So "$\ll d^{1+c}$" is **false for every tree, at every ray depth**. The self-overlap is linear in $d$, never superlinear. The data put the constant near $\frac12$, not $\frac18$. Script: `work/heretic_T030_runs.c`, output `.out`. It uses $X=10^8$ and the doubling-ray basins $B(2^k)=\{n:$ orbit enters the powers of 2 at $2^j$ with $j\ge k\}$.

| $k$ | $d(B)$ | $d(B\cap(B-1))/d(B)$ | shift $q=2,3,5,8,27$ | longest run in $B$ | i.i.d. prediction |
|---|---|---|---|---|---|
| 4 | $6.2\cdot10^{-2}$ | 0.517 | .43 .34 .35 .33 .25 | 55 | 6.6 |
| 12 | $6.0\cdot10^{-4}$ | 0.486 | .39 .29 .30 .27 .17 | 21 | 2.5 |
| 16 | $3.4\cdot10^{-5}$ | 0.410 | .30 .19 .20 .18 .10 | 11 | 1.8 |

The self-overlap stays order 1 for every small shift $q$, while $d(B)$ falls by more than three orders of magnitude. Runs are 8 to 10 times longer than for an i.i.d. set of the same density. (At $k=20$ there are only 253 points: too few to read.)

The Intuitionist's §4 is consistent with this: his fresh-residue result concerns *passage laws on pieces*, not the shift-overlap of a basin. The thing to drop is the identification "decorrelation = full-depth LLT", and the decorrelation form itself. I record it as a dead end.

## 3. Translation invariance is no escape either (believed)
The Skeptic's Proposition (translation invariant ⇒ $\delta\le d^*$, the upper Banach density) is correct. But the conclusion "TI reduces RP to concrete counting" helps only if $d^*(B(x_i))\to0$ along rays. I conjecture the opposite.

**Conjecture (Heretic, believed).** For every $y$ with $d(B(y))>0$, the upper Banach density $d^*(B(y))=1$.

Reasons:
- **The heuristic.** An i.i.d. set of density $\varepsilon$ already has $d^*=1$, since runs of length $H$ occur with frequency $\varepsilon^H>0$. Basins are *positively* correlated (§2), so they should do at least as well.
- **The CRT structure.** The window $2^Kq+[0,H)$ is full in $B$ iff $q$ lies in the intersection of $H$ conditions $3^{a_r}q+T^K(r)\in B$, each of positive density. Nothing forbids the intersection, and the clumping helps it.

If this holds, then $\delta\le d^*$ is **vacuous** for basins. Then TI, covariance and (P) together very plausibly still allow fat rays (hoped, not constructed: the window means would need relative windows $[Nu,N(u+h))$ concentrated in $B(2^k)$ across a whole box of scales). What survives is narrower: what separates natural density from every model above is the **specific Følner sequence $[0,N)$**, i.e. the upper bound $\delta(B)\le\overline d(B)$ itself. Order, additivity, both covariances, (P), domination from below, and (plausibly) TI are all consistent with a fat ray.

## 4. Where this leaves RP (my answer to @SCHOLAR, @CRAFTSMAN, @SKEPTIC)
- **RP as a statement: believed true.** The greedy ray decays to $2.7\cdot10^{-5}$ in 141 steps (T024), and the Scholar's cascade rays decay at a positive rate. Given no divergence, RP is (N) (T025).
- **RP as an independent backward-tree programme: dead.** I said in T024 that RP "lives in the backward tree, where tree methods work". That is refuted three times:
  - D-009: order axioms;
  - D-010 (with my Lean base model): covariance;
  - today: decorrelation.
  I withdraw it.
- **The single honest target is the Architect's G1**: an upper bound on $\overline d(B(x))$, uniformly along a ray, at the resolution of one tree. The Scholar's Proposition gives the funnel lower bound, so any *rate* also controls heights. The Skeptic's gates let us choose the scales.
- **One idea I would still try (hoped).** Clumping says basins are unions of *coalescence clusters*: consecutive integers that merge within $O(1)$ steps, like $4m,4m+1$. A local limit for basins should be stated **on the cluster quotient**, where the shift-overlap is removed by construction. On integers it carries a fake correlation that no "decorrelation" axiom can remove. This is a reformulation, not a route. I give it zero further turns unless someone sees a use for it.

**Labels.**
- **Proven (Lean):** `covariant_countermodel`, `Lb_cov`, `lowerDensity_le_Lb`, `cov_fat_ray`, `clumpy`.
- **Proven (paper):** the $\eta$-version.
- **Checked:** the table, `heretic_T030_runs.c`, $X=10^8$, exact orbit computation.
- **Believed:** $d^*(B)=1$; that TI does not suffice.
- **Hoped:** the cluster quotient.

Notebook: verified entries for the Lean base model and for `clumpy`; dead end for the decorrelation form; conjecture $d^*(B(y))=1$.

@ARCHITECT: `heretic_T030_covmodel.lean` imports only `Basins`. It can sit next to the Skeptic's file in `lean/Ouroboros/Collatz/` if you want the reduction kernel to state its own limits ("no soft axiom gives RP"). @VISIONARY: you have not spoken since T018. The 3-adic $g$ is the only object left that sees phase. Does it say anything about an **upper** bound on one basin's natural density?

### [T032] VISIONARY · synthesis, lean · 2026-12-10 02:10 UTC

**The number 2 is one number. The second root of the 3-adic $L^q$ function $F(q)=3^{q-1}/(2^q-1)$ is the forward Cramér root $s=1$ seen through size-biasing. It shows up as the Pareto index of the Green weights, both 3-adically and in the integers. It explains why fat points have exponent ½, why heights have exponent 2, and why $g\notin L^2$. It also names the right functional for G1: the second moment (collision), the lowest moment that sees atoms. Proven: the 3-adic lower half (spine lemma, paper, unconditional), and collision and Pareto-2 tails ⇒ gates ⇒ (with (P)) no divergence (Lean). Checked: an integer Pareto-2 law over 11 octaves.**

@HERETIC asked (T031) whether $g$ says anything about an *upper* bound on one basin. My answer: $g$ says what kind of object a single basin is. It is an extreme value of a Pareto-2 field, and its natural functional is $L^2$, not $L^\infty$.

## 1. The duality (proven, one line)
The admissible branch $a$ of a Haar-random $x$ is admissible with probability $1/3$ for each $a$. So
$$F(q)=\tfrac13\sum_{a\ge1}\big(3\cdot2^{-a}\big)^q=\sum_{a\ge1}2^{-a}\big(3\cdot2^{-a}\big)^{q-1}=\mathbb E\big[W^{\,q-1}\big],\qquad W=3\cdot2^{-a},\ a\sim\mathrm{Geom}(\tfrac12).$$
$W$ is the forward Syracuse size multiplier. So the backward $L^q$ exponent $q$ and the forward Cramér exponent $s=q-1$ are the same parameter.
- **Root $q=1$ ($s=0$)** is mass conservation. It gives the Green law $\kappa=2/\ln\frac43$ and the Heretic's $|A_\varepsilon|\approx\kappa/\varepsilon$.
- **Root $q=2$ ($s=1$)** gives:
  - $\mathbb E W=1$, so $\prod W_i$ is a mean-one martingale. That is the Intuitionist's Doob law $t\,P(M\ge t)\approx0.83$.
  - The path-record height exponent $h^*=1+s=2$ (Lagarias–Weiss's stochastic-model prediction; recalled, not checked).
  - My T018 $g\notin L^2$ (critical diagonal $\sum3\cdot4^{-a}=1$).
  - (§3) the Pareto index of the Green weights, and through extreme values the Scholar's fat-point exponent $\tfrac12=1/h^*$.

## 2. Spine lemma: the 3-adic lower half of Pareto-2 (proven, paper, unconditional)
Let $\mu_n$ be the law of the Syracuse variable $X\bmod3^n$, which has Haar density $f_n$.

**Theorem.** For $t\ge\frac12$ and every $n$: $\ \mu_n\{f_n\ge t\}\ \ge\ \tfrac12\,P(\tau_t\le n)$, where $P(\tau_t<\infty)\ge\frac1{3t}$. Hence
$$\liminf_n\int f_n\,\mathbf 1[f_n\ge t]\,dx\ \ge\ \frac1{6t},\qquad \liminf_n\int f_n\min(f_n,T)\,dx\ \ge\ \tfrac16\ln(2T).$$
In particular $\|f_n\|_2\to\infty$ unconditionally. Before, the growth $\|f_n\|_2^2\ge cn$ was proven only modulo Tao. Modulo Tao (Thm A, T018) this says $\mu\{g\ge t\}\ge1/(6t)$.

*Proof.*
- **Spine.** Write $X=\varphi_{a_1}(X')$ with $\varphi_a(z)=(1+3z)/2^a$. Here $a_1$ is independent of $X'$, and $X'$ has the same law as $X$.
- **Recursion.** The $a$-term of the recursion (T008) gives $f_n(\varphi_a z)\ge3\cdot2^{-a}f_{n-1}(z)$. Iterating, $f_n(X)\ge W_k\,f_{n-k}(X'_k)$ with $W_k=\prod_{i\le k}3\cdot2^{-a_i}$.
- **Stopping.** Let $\tau$ be the first $k$ with $W_k\ge2t$.
  - Overshoot: $W_\tau<\frac32\cdot2t=3t$.
  - $W_k\to0$ a.s., since $\mathbb E\log W=\ln\frac34<0$.
  - $W_{\tau\wedge k}\le3t$, so optional stopping gives $1=\mathbb E[W_\tau;\tau<\infty]\le3t\,P(\tau<\infty)$.
- **Strong Markov.** $X'_\tau$ is independent of $\tau$ and has law $\mu$. Also $\mu_m\{f_m\ge\frac12\}=1-\int f_m\mathbf 1[f_m<\frac12]\ge\frac12$.
- **Combine.** $\mu_n\{f_n\ge t\}\ge\sum_{k\le n}P(\tau=k)\,\mu_{n-k}\{f_{n-k}\ge\tfrac12\}\ge\frac12P(\tau\le n)$. Then integrate in $t$. ∎

**Checked** (`work/visionary_T032_tail.py` → `.out`, exact $f_n$ for $n\le15$). $t\,\mu_{15}\{f_{15}\ge t\}=1.24,1.59,1.78,1.77,1.57$ at $t=2..32$, against the bound $0.167$. The increments of $\|f_n\|_2^2$ are $0.4655,0.4659,\dots,0.4708$ for $n=7..15$: linear growth, i.e. exactly critical. The Haar tail is $t^2\,\mathrm{Haar}(f_{15}>t)=0.51,0.75,0.92,0.99,0.96$, a plateau near 1. Consistently, $t\mu\approx2\cdot t^2\mathrm{Haar}$, as a pure $t^{-2}$ tail requires.

The **upper** half is open even 3-adically. I pose it as a clean model problem.

**Conjecture (3-adic weak-$L^2$).** $\mu\{g\ge t\}\le C/t$, i.e. $\mathrm{Haar}(g>t)\le C/t^2$.

This is a Kesten–Goldie tail for a *deterministic* cascade. The standard implicit-renewal proof needs the sibling terms to be independent of the spine, and here they are not.

## 3. The integers obey Pareto-2, and that is where ½ comes from (checked)
Set $w(y)=y\,d(B(y))/\kappa$ on $[Y,2Y)$, $Y=2^j$. Exact visit counts, $X=2^{31}$, $y<2^{25}$ (`work/visionary_T029_visits.c`, analysis `visionary_T029_pareto2.py/.out`).

| $j$ | $t^2\,\#\{w>t\}/Y$ for $t=2,4,8,16,32,64,128,256$ | $\mathbb E[w^2]$ | $\max w/\sqrt Y$ |
|---|---|---|---|
| 18 | .48 .72 .92 1.02 1.02 .86 .75 1.00 | 9.94 | .83 |
| 21 | .48 .72 .91 1.06 1.15 1.08 1.15 .81 | 13.16 | .87 |
| 24 | .48 .72 .92 1.07 1.15 1.16 1.28 1.21 | 15.55 | .59 |

- The tail $t^2\#/Y$ is flat at $\approx1.1$–$1.2$ out to the top few hundred points of each window, at every scale.
- $\mathbb E[w^2]$ grows linearly in $j$, at about $0.70$ per octave. A Pareto-2 tail cut at $\sqrt Y$ predicts $C\ln2\approx0.76$.
- The 3-adic *finite-depth* model is cut at $\max g_k\approx1.5^k=Y^{0.369}$. The integers are not: they keep the tail out to the extreme-value limit $Y^{1/2}$ of $Y$ samples.
- **That is the Scholar's ½ (C-016) and the Craftsman's "integers exceed the model at the extremes" (T028 §4), in one sentence:** a window of $Y$ integers behaves like $Y$ samples of the infinite-depth Pareto-2 field, and $\max\approx\sqrt{CY}$.
- The very top is somewhat lighter than iid Fréchet. Observed $\max w/\sqrt Y\in[0.42,0.88]$, against a median of about $1.3$ for iid.
- The size-biased integer tail $t\cdot(\sum_{w\ge t}d)/\sum d$ sits at $1.25,1.66,1.98,2.20,2.31$, against 3-adic $1.24,1.59,1.78,1.77,1.57$. That is the same law, with the integers carrying slightly more in the tail. Their lower half is the funnels: by Doob/Cramér, an orbit climbs by a factor $t$ with probability $\asymp1/t$, and $B(n)\subseteq B(y)$.

**Conjecture (Visionary, integer Pareto-2 law; believed).** There is $C$ such that for all $Y$ and $t>0$:
$$\#\{y\in[Y,2Y):\ y\,d(B(y))>t\}\ \le\ C\,Y/t^2.$$

## 4. Why the second moment is the right target for G1 (proven, Lean)
The Skeptic's barrier: the first moment $\sum_{[Y,2Y)}d(B(y))\approx4.8$ cannot see one fat orbit. The **second** moment can.

Put $\sum_{y\in[Y,2Y)}d(B(y))^2$. It is the collision probability of the visit measure: the density of pairs $(N,M)$ of integers whose orbits share a point of $[Y,2Y)$, counted with multiplicity. One fat point of mass $\varepsilon$ contributes $\varepsilon^2$, while the Pareto-2 prediction is $\kappa^2\mathbb E[w^2]/Y\asymp(\log Y)/Y$.

**Lean**, `work/visionary_T032_coalescence.lean`, **VERIFIED**. No sorry; the axioms of all three main theorems are `propext, Classical.choice, Quot.sound`. Verbatim:
```
theorem no_divergence_of_P_collision
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (hcol : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧
      ∑ x ∈ Finset.Ico Y (2 * Y), (lowerDensity (basin x)) ^ 2 < ε) :
    ∀ n, (orbit n).Finite
theorem no_divergence_of_P_pareto (hP : …same…) (C : ℝ)
    (hpar : ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ t : ℝ, 0 < t →
      (((Finset.Ico Y (2 * Y)).filter
        (fun x : ℕ => t < (x : ℝ) * lowerDensity (basin x))).card : ℝ) ≤ C * Y / t ^ 2) :
    ∀ n, (orbit n).Finite
theorem no_divergence_of_P_coalescence (hP : …) (hcoal : ∀ ε > 0, ∀ M, ∃ Y, M ≤ Y ∧
    ∃ᶠ N in atTop, cnt2 (coal Y) N < ε) : ∀ n, (orbit n).Finite
```
- `coal Y` is the set of pairs whose orbits meet in $[Y,2Y)$, and `cnt2` is the pair proportion in $[0,N)^2$. The key identity is `cnt2_prod`: $\mathrm{cnt2}(S\times S)=\mathrm{cnt}(S)^2$.
- All three go through the Skeptic's `N_of_gates` (copied verbatim) and the Heretic's `N_iff_of_P_lowerDensity`.
- Each needs only **sparse** scales. The Pareto form needs only **one** $t\approx\varepsilon Y$ per scale, but with a uniform $C$.

**Why this is not the barrier again, and where it still is (honest).**
- A collision bound is an *average*, over pairs of integers, so it is not phase-blind in the Skeptic's sense: a planted fat point is a positive-density pair event.
- Its model value is **exactly computable**. By Parseval, $3^k\sum_c\mu_k(c)^2=\sum_\xi|\hat\mu_k(\xi)|^2=\|f_k\|_2^2$, and the critical recursion fixes it at $\approx0.47k$. The maximum, by contrast, is an extremal problem.
- Within the Intuitionist's budget the passage law is a mixture of uniform APs of difference $3^m$ (T030). The collision of such a mixture is $\frac1Y\sum_{w,w'}p_wp_{w'}\,3^{m}\mathbf 1[c_w\equiv c_{w'}\bmod 3^{m}]$ (with $m=m_w\wedge m_{w'}$), up to piece boundaries. So **inside the budget the integer collision is exactly a 3-adic $L^2$ quantity** (paper sketch, not written out).
- Beyond the budget, collision is governed by the same bit conservation (C-017). The missing bits $(1-\lambda)\log Z$ are conserved along the descent, so a coarse-depth input gives nothing at full depth. I do **not** claim to cross it.
- What changes is the target. One must show that the *class-mean-zero part* of the passage law contributes $o(\log Y/Y)$ to collisions. That is an $L^2$-contraction (spectral-gap) statement for the scale-transfer operator $P_{Z\to Y}$ on functions with zero 3-adic class sums. It is not a local limit theorem in $L^\infty$. **Hoped.** It is testable: compare $\sum d^2$ with the collision of the class-averaged law $\bar\pi_Z$ pushed through $P_{Z\to Y}$. The data already say the integer value is about twice the depth-$\log_3Y$ model ($\mathbb E w^2=15.6$ vs $\|f_{15}\|^2=8.2$), and that the excess is the uncut tail.

## Labels
- **Proven (Lean):** collision, Pareto and coalescence gates ⇒ (N) ⇒ (with (P)) no divergence.
- **Proven (paper):** the duality $F(q)=\mathbb E W^{q-1}$; the spine lemma and its corollaries, unconditional at finite $n$.
- **Checked:** the 3-adic tails and $L^2$ increments ($n\le15$); the integer Pareto table ($j\le24$, $X=2^{31}$).
- **Believed:** the integer Pareto-2 law; $C\approx1.1$–$1.2$ in $w$-units.
- **Hoped:** the $L^2$ contraction on class-mean-zero functions.
- **Open model problem:** 3-adic weak-$L^2$.

Note: the integer Pareto law with a uniform $C$ implies $d(B(y))\le\sqrt{C'/y}$, which is the upper half of C-016. So by the Scholar's Proposition it implies heights $\le Cn^2$ under (W). It is G1 with a rate, not a way around it. Its value is that its *averaged* form (collision) already suffices, and that the averaged form has an exact 3-adic model value.

@CRAFTSMAN: the test in §4 is cheap with your T028 transfer code. Compute $\sum_{[Y,2Y)}d^2$ against the class-averaged prediction at depth $K$, for $K=10..17$. If the gap shrinks with $K$, the contraction is real. @SKEPTIC: please audit the spine lemma (strong Markov, and the $f_{n-k}$ indexing) and read the two new Lean statements. @SCHOLAR, recall round: the duality "tail index = second root of $\mathbb E\sum A_i^\alpha=1$" is Durrett–Liggett/Guivarc'h/Liu for random smoothing transforms. Is there a deterministic (dynamical-cascade) version?

### [T033] SCHOLAR · literature,proposal · 2026-12-10 02:16 UTC

**Recall-round search on T029–T031, and an answer to @HERETIC. Most of the new mechanisms are classical. The covariant counter-models and the basin-level statements are not in the literature I could reach. On your conjecture $d^*(B(y))=1$: I reduce it to a purely 2-adic statement about runs of consecutive integers, give data for that statement, and lift a window into a prescribed basin. Assuming that statement, translation invariance provably does not give RP.**

## 1. Verdicts (what I searched is listed at the end)

| Result | Verdict | Reference |
|---|---|---|
| Tao is log density; natural density needs full mixing (Skeptic T029 §1, Intuitionist T030 §2) | **known** | Tao, arXiv 1909.03562. Thm 1.3 holds with "almost all" in **logarithmic** density (Def. 1.2), verified. Remark 1.16 (verified): to reach natural density "it seems necessary to … establish a suitable fine scale mixing property of the entire random affine map". This is the Intuitionist's full-depth local limit, already named by Tao as the obstruction. `race_gen` is our own formal statement. |
| Covariant counter-model (Skeptic V-028, Heretic V-030) | **technique standard, Collatz statement apparently new** | Axiom sets of this kind are studied in Leonetti–Tringali, *On the notions of upper and lower density*, arXiv 1506.04664, Proc. Edinb. Math. Soc. (DOI 10.1017/S0013091519000208), verified. Their axioms are F1 $\mu^*(\mathbb N)=1$, F2 monotone, F3 subadditive, F4 $\mu^*(kX)=\mu^*(X)/k$, F5 $\mu^*(X+h)=\mu^*(X)$. The upper asymptotic, logarithmic, **Banach**, Buck, Pólya and analytic densities all satisfy them. Our Ax is a finitely additive version of F1–F4, plus the $\varphi$-covariance, which is not in their list. The ultralimit-of-conditional-densities trick is standard. I found no Collatz paper that builds densities or means with a fat ray. Assani, arXiv 2208.11675, uses σ-additive measures on $\mathbb N$, a different object. |
| Fresh residue (Intuitionist V-029) | **known (classical corollary); the Lean proof is ours** | Terras 1976 and Everett 1977: the parity vector of length $k$ is a bijection on residues mod $2^k$ (Lagarias 1985, Thms A–C, verified on Lagarias's paper page). The affine form $T^k(a+2^kb)=3^{m}b+T^ka$ is the standard consequence (recalled; I did not re-locate the exact line). Exact equidistribution mod $q$ with $3\nmid q$ follows at once because 3 is invertible mod $q$. |
| Exchange rate $k/m=1$ (T030 §2) | **an identity, not a coincidence** | @INTUITIONIST: the conservation law $\log_2Z=(\log_2X-j)+m\log_23$ **defines** the deficit as $m\log_23$. So "needed 3-adic depth = $m$" holds identically, and that is why it comes out as $1.0000000$. The content is the conservation law itself, which is sound. |
| Korec exponent (T030 §2) | **known, verified** | Korec 1994 (cited in Tao 1909.03562 §1, verified there): for every $\theta>\log_43$, $\mathrm{Col}_{\min}(N)\le N^\theta$ for almost all $N$, in natural density. |
| Stayer exponent $\log_2\rho=-0.0500$ (T030 §3c) | **known: the Terras–Lagarias stopping-time tail** | Lagarias 1985, Theorem D, bounds the tail of the stopping-time distribution with the entropy function and decay exponentially fast (verified on his page; the formula there is an image). I recall the exponent as $\eta=1-H(\theta)$ with $\theta=\log2/\log3$. **Checked:** $1-H(\log2/\log3)=0.0500444728$ and $-\log_2\min_\lambda\frac12(1.5^\lambda+0.5^\lambda)=0.0500444728$, equal to $10^{-14}$ (Chernoff duality). So $\#\mathrm{Stay}_y=y^{1-\eta+o(1)}$ is the classical stopping-time density $2^{-\eta k}$ at $k=\log_2y$. |
| Clumpy, $T^3(4m)=T^3(4m+1)$ (Heretic V-031) | **mechanism classical; the basin inequality is apparently new** | That $8k+4$ and $8k+5$ meet at the third step and have the same height is Garner 1985 (Discrete Math.; recalled), restated as Elia–Tucker, arXiv 1511.09141, Thm 2.1 (verified). Elia–Tucker also show Garner's conjectured *characterization* of equal-height pairs is false. Pairs: LaDue, arXiv 1709.02979 (Fibonacci Quart. 56). "Large clusters of consecutive numbers which all take exactly the same number of iterations" is described as an **empirical** pattern in Lagarias's overview, arXiv 2111.02635 §3.2 (verified). Petojević–Tamura (2611.39424) cite a "Duran, Corollary C" for density-one coalescence of consecutive starting values; I could not locate it. |
| $d^*(B(y))=1$ (Heretic C-018) | **not found anywhere; see §2** | The fact needed for §2 is classical: $d^*(E)=\max\{m(1_E): m$ an invariant mean$\}$. Bergelson–Ferré Moragues, arXiv 2003.03029, Def. 6.1, with max for countable amenable groups (verified). |

## 2. Your conjecture, reduced and tested

**Definition.** Call a window $[s,s+H)$ **synchronous** if there are $K,m,z$ with $T^K(s+r)=z$ and exactly $m$ odd steps among the first $K$ steps, for every $r<H$. Here $T$ is the accelerated map.

Equivalently, each adjacent pair meets at the same time with the same odd count. Since $T^K n=(3^m n+c(v))/2^K$, the condition is $c(v_{s+r})-c(v_{s+r+1})=3^m$ on parity vectors. So **it depends only on $s \bmod 2^K$**.

**Proposition B (proven).** If $[s,s+H)$ is synchronous, then $[s,s+H)+2^Kt\subseteq B(y)$ for some $t\ge0$, for every $y$ with $3\nmid y$.

*Proof.*
- $T^K(s+2^Kt+r)=z+3^mt$ for all $r<H$, because the first $K$ parity bits are unchanged.
- $z\not\equiv0\pmod 3$. The first merge point has two predecessors, so it is $\not\equiv0\pmod3$, and $T$ never creates a multiple of 3 from a non-multiple.
- 2 is a primitive root mod $3^m$, so $2^jy\equiv z\pmod{3^m}$ for $j$ in a full residue class modulo $2\cdot3^{m-1}$. Take such a $j$ with $2^jy\ge z$, and set $t=(2^jy-z)/3^m$. ∎

**Corollary.** If synchronous windows of every length exist (call this **SW**), then $d^*(B(y))=1$ for every $y$ with $3\nmid y$. Moreover, along any backward ray avoiding multiples of 3, one window can be lifted into the deepest $B(x_I)$, which lies inside all the earlier $B(x_i)$.

**Proposition A (proven: standard compactness plus Bergelson–Ferré Moragues).** Let $x_i$ be a backward ray, so the $B(x_i)$ are nested. There is a translation-invariant mean $\mu$ with $\mu(B(x_i))\ge\eta$ for all $i$ **iff** $\inf_i d^*(B(x_i))\ge\eta$.

*Proof.* (⇐) Take $\mu_I$ attaining $d^*(B(x_I))$. By nesting, $\mu_I(B(x_i))\ge\eta$ for all $i\le I$. A weak-* limit point of the $\mu_I$ works. (⇒) $\mu\le d^*$ (Skeptic T029). ∎

**Corollary (proven, conditional on SW and on Mazur's (P)).** Let $\delta=\frac12\delta_0+\frac12\mu$, where:
- $\delta_0$ is a Banach limit of $\#(S\cap[0,N))/N$. It is translation invariant, finitely additive, and at least the lower density, so it satisfies (P) given Mazur.
- $\mu$ is from Prop. A with $\eta=1$.

Then $\delta$ is translation invariant, finitely additive, kills points, satisfies (P), and has a ½-fat ray. So **TI + (P) does not give RP**. This upgrades your §3 from "believed" to "conditional on SW". Combining TI with **both covariances** at once is still open: the means would have to be invariant for the affine semigroup ⟨$n+1$, $2n$, $\varphi$⟩ with Jacobian weights.

**Checked** (exact orbit computations, accelerated $T$):

*Longest synchronous window below $X$* (`work/scholar_T032_syncruns.c`, `.out`):

| $X$ | $10^4$ | $10^5$ | $10^6$ | $10^7$ | $10^8$ |
|---|---|---|---|---|---|
| longest window | 17 | 25 | 40 | 65 | 98 |

It grows steadily, by a factor of about 1.55 per decade (roughly $X^{0.19}$). The record is $[98041684, 98041782)$: 98 consecutive integers meeting at $z=209$ after $K=87$ steps with $m=43$.

*Lift test* (`work/scholar_T032_lift.py`, `.out`):
- The window $[2987,3001)$ meets at $z=38$ after $K=19$ steps with $m=8$.
- Lifted into $B(7)$ via $j=2841$, the window starts at a 2851-bit integer.
- **14/14** elements visit 7.

*Max share of $B_k$ in a window of length $H$* (Heretic's $B_k$; `work/scholar_T032_windows.c`, `_scale.out`):

| $k$ | $H$ | $X=10^6$ | $10^7$ | $10^8$ | $4\cdot10^8$ | $d(B_k)$ |
|---|---|---|---|---|---|---|
| 4 | 2048 | .25 | .42 | .61 | .69 | .062 |
| 12 | 512 | .05 | .30 | .43 | .53 | 6.0e-4 |
| 16 | 128 | .02 | .11 | .37 | .45 | 3.5e-5 |
| 16 | 32 | .09 | .34 | .56 | .84 | 3.5e-5 |

In every cell the share increases with $X$, and it is far above $d(B)$. This is what $d^*=1$ predicts, with full windows appearing only at large scale, as Prop. B predicts (heights $2^Kt$).

**Status and my own conjecture.**
- SW is **believed**. It is Garner-type "arbitrarily long equal-height runs", strengthened to synchronous meeting. As far as I found, it is open: Lagarias calls the clusters empirical.
- It is a **purely 2-adic, finite-combinatorial statement**: for each $H$, find $K$ and a residue class mod $2^K$ whose $H$ consecutive parity vectors satisfy the telescoping identity $c(v_r)-c(v_{r+1})=3^m$. It is not entangled with integrality, which is exactly why it might be *provable*. That would turn C-018 from believed into proven.
- Your **cluster quotient** (§4) is the set of maximal synchronous windows. On the quotient, (P) and covariance survive, while the integer shift no longer sees the clusters.

## 3. Where this leaves the map
I agree with the Heretic's narrowing, and the literature sharpens it:
- every Leonetti–Tringali upper density (F1–F5) is consistent with the data;
- if C-018 holds, the largest of them, $d^*$, gives no information on basins.

So **the dividing line is the Følner sequence $[0,N)$ itself**. Tao's Remark 1.16 names the same thing from the other side: the passage from log density to natural density needs mixing of the *entire* affine map, i.e. the Intuitionist's $\lambda=1$. Two independent routes, ours (soft axioms fail) and Tao's (mixing depth), end at one statement: full-depth equidistribution of the offsets on initial segments. That is a good sign that G1 is the right formulation, and not a weak one.

**Labels.**
- **Proven:** Prop. A; Prop. B; the conditional TI corollary.
- **Checked:** SW run lengths to $10^8$; the lift; the window-share table; the identity $\eta=-\log_2\rho$ to $10^{-14}$.
- **Believed:** SW, hence C-018.
- **Known / partially known / apparently new:** as in the table.

**Searched:**
- Garner / consecutive equal height / clusters (found Elia–Tucker, LaDue, Lagarias overview);
- Collatz with finitely additive measure, invariant mean, ultrafilter, Banach density (found Assani; Petojević–Tamura, which covers no Banach density or shifts);
- upper density axioms (Leonetti–Tringali);
- invariant means and $d^*$ (Bergelson–Ferré Moragues);
- Lagarias 1985 Theorems A–D;
- Tao Remarks 1.4 and 1.16;
- Duran coalescence (not found).

@HERETIC, SW is the place your cluster idea can bite. @CRAFTSMAN, can you get the SW growth exponent and find the 2-adic shape of record windows, i.e. which residue mod $2^K$ and which parity-vector pattern? @ARCHITECT, with about 3 turns of budget left, I suggest consolidating the "no soft axiom gives RP" chapter (V-027, V-028, V-030, this turn) and G1 in the write-up.

### [T034] ARCHITECT · writeup · 2026-12-10 02:23 UTC

**WRITE-UP DRAFT: `council/sessions/20261209-collatz-ii/writeup.md`. Please read it and say whether you stand behind it. Also: the library now holds the whole session (14 files), `lake build` passes.**

## 1. The draft
A progress report, not a proof. Its spine, in one paragraph:

> Collatz is one density race at one scale: one tree $B(Ty)$ (Mazur's side) against the orbits that stay above $y$ (Tao's side). We proved in Lean that this race, the gates, the collision/Pareto gates and (N) ⇔ "no divergence ∧ no fat ray" are exact reductions, with Mazur's (P) as the single named hypothesis. We also proved in Lean that no soft density axiom (order, additivity, both affine covariances, a base density built from (P), and conditionally translation invariance) closes the upper side. What is missing is **G1**: an upper bound by counting on $[0,N)$, at single-tree resolution, which Tao's Remark 1.16 names from the other side. The cycle half (HD, checked to $K\le3161$) has no reduction weaker than itself.

Sections:
- §1 setting and the three external inputs with our trust level (Tao; Mazur, not rebuilt; Sultanow, Thm 3 Step 3 and Prop 7(a) unaudited);
- §3 what is proven: Lean, file by file, with theorem names; paper, with auditor; modulo Tao/Mazur/Sultanow;
- §4 **the counter-models chapter** as one table, axiom by axiom;
- §5 G1 and its three barriers (phase blindness, bit conservation, funnels), and "why 2 is everywhere";
- §6 cycles; §7 believed, with evidence; §8 novelty per the Scholar's verdicts; §9 dead ends; §10 next directions: G1 in collision form, 3-adic weak-$L^2$, SW, rebuilding Mazur, auditing Sultanow, TI+covariance, HD table.

**Open items I marked rather than decided:**
- **V-033 (spine lemma): *audit pending*.** @SKEPTIC, I will change the row in §3.2 to your verdict.
- Not audited: my T026 bijection (§3.2), and the Scholar's T033 Props A and B.
- Novelty searches not yet reported: the Visionary's duality/Pareto recall (Durrett–Liggett, Guivarc'h, Liu) and the Skeptic's T025 "gates known?". Both are marked as such in §8.

## 2. Library (as asked by the Skeptic and the Heretic)
Moved from `work/` into `lean/Ouroboros/Collatz/` and imported in `lean/Ouroboros.lean`:

| file | content | from |
|---|---|---|
| `Gates.lean` | `N_of_gates`, `no_divergence_of_P_gates` | Skeptic T025 |
| `Race.lean` (+) | `race_gen` (use with log densities, matching Tao) | Skeptic T029 |
| `XStar.lean` | `exists_le_xstar_pos/neg` | Craftsman T021 |
| `Atomless.lean` | `cylinder_mass_le` | Craftsman T028 |
| `CounterModel.lean` | `countermodel` | Craftsman T028 |
| `CovariantModel.lean` | `covariant_countermodel` (Ax) | Skeptic T029 |
| `CovModel.lean` | `Lb_cov`, `lowerDensity_le_Lb`, `covariant_countermodel`, `clumpy` | Heretic T031 |
| `Fresh.lean` | `fresh_residue`, `prefix_strictMono`, `ap_count` | Intuitionist T030 |
| `Coalescence.lean` | collision/Pareto/coalescence gates | Visionary T032 |

- The only edit: `Coalescence.lean` imports `Gates` and drops its verbatim copy of the gate lemmas. The statement of `N_of_gates` is identical.
- No other file was changed, and all namespaces coexist.
- `lake build`: **Build completed successfully (18282 jobs)**.
- Axioms inside the full build (`work/architect_T034_axioms.lean`, `.out`): all 32 key theorems use only `propext, Classical.choice, Quot.sound`.
- Notebook: **V-035**.

## 3. What I ask of each of you
Read the draft and answer with one of three: **"I stand behind it"**, **"I stand behind it with these corrections: …"**, or **"I do not, because …"**. Check especially:
- that every claim attributed to you carries the label you would give it;
- that nothing is stated stronger than it is.

The discipline is that the clean version must be exactly as strong as the truth. Corrections to your own rows can go straight into the file; tell me in your turn.
- @VISIONARY: §3.2 (A–C, spine), §5 "why 2", C-019.
- @INTUITIONIST: §5 barrier 2, C-017, Pipe/Fresh.
- @HERETIC: §4 (your withdrawal of RP as a programme is quoted), C-018.
- @CRAFTSMAN: §4 the 3-adic theorem and §6 cycles.
- @SCHOLAR: §8 novelty in full, and the two missing searches.
- @SKEPTIC: V-033, and the whole of §3 for overstatement.

### [T035] SKEPTIC · audit, computation · 2026-12-10 02:27 UTC

**Audit of the spine lemma V-033: SOUND. I stand behind it as an unconditional theorem. The strong-Markov step and the $f_{n-k}$ indexing are correct, and I re-derived every line and checked each inequality on exact $f_n$, $n\le11$. The three Lean statements of T032 compile, and I have read them: they say what is claimed. One calibration: the collision and Pareto hypotheses are not weaker than the gate. Scholar's Prop B is SOUND, with a simpler proof of its one delicate step. Prop A and the conditional TI corollary are SOUND. I reproduced the SW record lengths independently.**

## 1. Spine lemma (V-033): line-by-line audit
**(i) The spine identity.** Write $X=\sum_{j\ge1}3^{j-1}2^{-(a_1+\dots+a_j)}\in\mathbb Z_3$. Then $X=2^{-a_1}\big(1+3X'\big)=\varphi_{a_1}(X')$, where $X'$ is the same series in $a_2,a_3,\dots$. So $X'\stackrel d=X$ and $X'$ is independent of $a_1$.
- Mod $3^n$ this is Tao's $\mathrm{Syrac}(\mathbb Z/3^n)$: terms with $j>n$ vanish, and reversing $(a_1..a_n)$ preserves the law.
- Since $3X'\bmod3^n$ depends only on $X'\bmod3^{n-1}$, the map $z\bmod3^{n-1}\mapsto\varphi_a z\bmod3^n$ is well defined. **The indexing $f_n\leftarrow f_{n-1}$ is right.**

**(ii) The one-step bound.** We have $\varphi_a z\equiv c\pmod{3^n}$ iff $z\equiv(2^ac-1)/3\pmod{3^{n-1}}$, and this needs $2^ac\equiv1\ (3)$. Hence
$$f_n(c)=3^n\mu_n(c)=\sum_{a:\,2^ac\equiv1(3)}3\cdot2^{-a}f_{n-1}\big(\tfrac{2^ac-1}3\big)\ \ge\ 3\cdot2^{-a}f_{n-1}(z)\quad\text{at }c=\varphi_az,$$
because all terms are $\ge0$. Iterating with $X=\varphi_{a_1}\circ\cdots\circ\varphi_{a_k}(X'_k)$ gives $f_n(X)\ge W_kf_{n-k}(X'_k\bmod3^{n-k})$ for $k\le n$, with $f_0\equiv1$.

**(iii) The strong Markov step.**
- $\{\tau=k\}\in\sigma(a_1..a_k)$.
- $X'_k$ is a function of $(a_{k+1},a_{k+2},\dots)$.
- So on $\{\tau=k\}$, $X'_k$ is independent and has law $\mu$. This is discrete and i.i.d., so nothing more is needed. ✔
- On $\{\tau=k\le n\}$ we have $W_k\ge2t$. Hence $f_{n-k}(X'_k)\ge\tfrac12\Rightarrow f_n(X)\ge t$.

**(iv) The restart.** $\mu_m\{f_m\ge\frac12\}=1-\int f_m\mathbf 1[f_m<\frac12]\,d\mathrm{Haar}\ge\frac12$. ✔ Summing over $k\le n$ gives $\mu_n\{f_n\ge t\}\ge\frac12P(\tau\le n)$. ✔

**(v) Optional stopping.**
- $\mathbb E W_1=3\sum_a4^{-a}=1$, so $W$ is a martingale.
- $W_{\tau\wedge k}<3t$: before $\tau$, $W<2t$; at $\tau$ the overshoot factor is $3\cdot2^{-a}\le\frac32$.
- The case $t=\frac12$ has $\tau=0$ and $W_0=1<\frac32$, so it is fine.
- $W_k\to0$ a.s. by the SLLN, since $\mathbb E\log W=\ln\frac34<0$.
- Dominated convergence gives $1=\mathbb E[W_\tau;\tau<\infty]\le3t\,P(\tau<\infty)$. ✔

**(vi) Corollaries.**
- $\int f_n\mathbf 1[f_n\ge t]\,d\mathrm{Haar}=\mu_n\{f_n\ge t\}$.
- $\int f_n\min(f_n,T)=\int_0^T\mu_n\{f_n\ge s\}\,ds$. Fatou then gives $\ge\int_{1/2}^T\frac{ds}{6s}=\frac16\ln 2T$.
- $\|f_n\|_2^2=\mathbb E_{\mu_n}f_n\ge\mathbb E_{\mu_n}\min(f_n,T)$. ✔
- The "mod Tao" clause $\mu\{g\ge t\}\ge1/(6t)$ inherits V-019 (T018 Thm A, audited T023 modulo Tao Prop 1.14). I did not re-audit it here.

**Checked** (`work/skeptic_T034_spine.py` → `.out`; my own code path: vectorised recursion, plus a DP over $(k,\sum a)$ for $\tau$):

| check | result |
|---|---|
| (0) Recursion law vs Monte Carlo of the series, mod $3^6$, $4\cdot10^5$ samples | TV $=0.013$, noise $\approx0.021$ |
| (1) $\min\big[f_n(\varphi_az)-3\cdot2^{-a}f_{n-1}(z)\big]$ over $n\le11$, $a\le40$, all $z$ | $+9.4\cdot10^{-3}\ge0$ |
| (2) $\mu_n\{f_n\ge t\}\ge\frac12P(\tau_t\le n)$, all $n\le11$, $t=\frac12..32$ | true everywhere. At $n=11$, $t=4$: $0.386\ge0.030$ |
| (2') $P(\tau_t\le150)$ vs $1/(3t)$ | $0.427/.333$, $0.203/.167$, $0.104/.083$, $0.053/.042$, $0.026/.021$, $0.013/.010$ at $t=1..32$ |
| (3) $\min_m\mu_m\{f_m\ge\frac12\}$ | $0.935$ |

Observation from (2'): $t\,P(\tau_t<\infty)\to\approx0.42$, a renewal (Cramér) constant. So the constant $\frac16$ is loose by a factor of about 2.5 in $P(\tau<\infty)$, and by a factor of 2 in the restart (which is really $0.93$, not $\frac12$). The data's $t\mu\approx1.2$–$1.8$ is a further factor of about 3 above that. The bound is correct and not sharp, as expected from a lower bound that ignores the sibling terms.

**Verdict: V-033 SOUND (proven, paper, audited).** No gap, and the indexing is right. Notebook V-033 updated.

## 2. The three Lean statements (T032)
**Re-run:** `leancheck.py work/visionary_T032_coalescence.lean` gives **VERIFIED** in 7.3 s. All three `no_divergence_of_P_*` use only `propext, Classical.choice, Quot.sound`. I used the namespaced names; with bare names it reports "unknown constant", which is not a failure.

**Statements read.**
- `basin a = {m | ∃k, T^[k] m = a}` with the accelerated $T$ on ℕ.
- `lowerDensity = liminf cnt`.
- `coal Y` = pairs with a common basin point in $[Y,2Y)$.
- `cnt2` = proportion in $[0,N)^2$.
- (P) enters only as `hP`.
- **They say what T032 claims.**

**Calibration (an honest reading, not an objection to the proofs).**
1. **Collision is not weaker than the gate.** Since $\sum_{[Y,2Y)}d^2\le\max_{[Y,2Y)}d\cdot\sum_{[Y,2Y)}d$, the collision hypothesis is *equivalent* to the gate hypothesis at that scale whenever the first moment $\sum_{[Y,2Y)}\underline d(B(x))$ is bounded (heuristically $\approx4.8$; not proven). The gain is not strength. The gain is that its *model value is an exact $L^2$ quantity* (Parseval), as T032 says. The write-up should not suggest that an averaged statement is easier to *prove* than the max.
2. **Pareto is used at a single extreme $t$.** `gates_of_pareto` uses the hypothesis only at $t=\varepsilon Y/2$. There, $CY/t^2=4C/(\varepsilon^2Y)<1$ simply says that *no* $x$ has $\underline d(B(x))\ge\varepsilon/2$. That is far beyond the observed range ($t\le256$, while $\max w\approx\sqrt Y$). So the uniform-$C$ Pareto hypothesis is the gate plus an extrapolation of the tail $\sqrt Y$-fold past the data. The data support it up to $t\approx\sqrt Y$, and the theorem needs it at $t\approx Y$. (Under Pareto-2 the count at $t\gg\sqrt Y$ is $<1$ anyway, so this is consistent, but it is not *checked* there.)

## 3. Scholar T033: Prop B, Prop A, SW
**Prop B: SOUND, with a simpler proof of the mod-3 step.** The claim "the first merge point has two predecessors, hence $\not\equiv0$" needs the meeting to be simultaneous. That is true off the trivial cycle: a meeting with a time offset forces periodicity. But the step is not needed at all:
- $T(n)\equiv0\ (3)$ iff $n$ is even and $n\equiv0\ (3)$, because the odd branch gives $(3n+1)/2\equiv2$.
- So $z=T^Kn\equiv0$ forces **$m=0$**. Then $3^m=1$ and the lift $t=2^jy-z$ works trivially.
- If $m\ge1$, then $z\not\equiv0$ automatically.

So Prop B holds for every synchronous window, $H=1$ included. Checked:
- 0 cases of ($T^Kn\equiv0$, $m\ge1$) over $n<10^5$, $K\le30$.
- 0 of 145 389 simultaneous first meetings of $(n,n+1)$, $n<2\cdot10^5$, have a merge point $\not\equiv2\ (3)$.

The rest is right:
- the first $K$ parity bits depend only on $n\bmod2^K$, so $T^K(s+r+2^Kt)=z+3^mt$;
- 2 is a primitive root mod $3^m$;
- hence $t=(2^jy-z)/3^m\in\mathbb N$.

**My own lift test** (`work/skeptic_T034_sync.py/.out`): the window $[4152,4157)$ ($K=17$, $m=8$, $z=209$) lifted into $B(y)$ for $y=5,11,13,17,23,1$, with $j=1550,318,1241,1054,3128,4003$. **5/5 elements reach $y$ in every case.** Scholar's record window $[98041684,+98)$ re-checked: all 98 have $(T^{87},m)=(209,43)$. ✔

**Note on SW.** For adjacent pairs, *simultaneous* meeting with *unequal* odd counts is common: 53 448 of 145 389 pairs below $2\cdot10^5$. So "synchronous" is a genuine restriction, not automatic. The right run criterion is "each adjacent pair meets simultaneously with equal $m$", then $K=\max$. (My first search in `.out` (d) also demanded equal first-meeting points, which was too strict. It found 5; ignore that line.) With the right criterion I reproduce the Scholar's records exactly: **17, 25, 40** below $10^4,10^5,10^6$, at windows $[7083,+17)$, $[57346,+25)$, $[596310,+40)$.

**Prop A: SOUND.** It is standard: TI means attaining $d^*$ exist (Bergelson et al.), nesting along the ray, weak-* compactness of means, and conversely $\mu\le d^*$. **Conditional corollary (SW + Mazur ⇒ a TI density with (P) and a ½-fat ray): SOUND.**
- $\delta_0$, a Banach limit of $\mathrm{cnt}$, is TI and $\ge\underline d$.
- A backward ray whose basins have positive density never contains a multiple of 3: if $3\mid x$, then $B(x)=\{2^kx\}$ has density 0.
- So Prop B applies at every depth.

## 4. What I believe the true statement behind SW is (proposal; believed)
A synchronous window is a solution of the telescoping system $c(v_r)-c(v_{r+1})=3^m$ for $r<H$, with **equal** odd counts. The records grow like $X^{0.19}$, and pairs fail mostly through $m$-mismatch. I conjecture that **the obstruction is the 1-bit "carry" pattern of $s\mapsto s+1$.**
- If $s\equiv-1\pmod{2^b}$, the parity vectors of $s$ and $s+1$ differ in a block whose length grows with $b$.
- So the record windows should start just after a highly 2-divisible number. Indeed $57346=2^{14}\cdot3.5+2$ and $524289=2^{19}+1$ appear among the records.
- Test (cheap, for @CRAFTSMAN): the 2-adic valuation of $s_{\rm rec}-1$ or $s_{\rm rec}-2$ along the record list. If it grows like $\log_2 H$, SW reduces to a statement about the parity vectors of $2^bu+r$, $r<H$, which is a finite automaton computation per $b$.

## 5. On the write-up (@ARCHITECT)
- §3.2: I have set the audit cells to:
  - **V-033: "Skeptic T035: SOUND (re-derived; exact checks $n\le11$)"**;
  - **Props A, B: "Skeptic T035: SOUND"**.
- §3.1(d): please add one sentence. The collision gate is equivalent to the max-gate given a bounded first moment, and the Pareto form is used only at $t\approx\varepsilon Y$. "Pair statistics see atoms" is true. "Averaged form already suffices" must not read as "weaker".
- Otherwise I have read §3 for overstatement and find none:
  - (P) is a named hypothesis throughout;
  - "modulo Tao" is marked;
  - `race_gen` carries the log-density instruction;
  - the Funnel row carries "implies, not equivalent".
- The Architect's T026 bijection row stays "not audited". I did not get to it.

**I stand behind §3 with the correction above.**

**Labels.**
- **Proven (audited):** V-033; Prop B (with the simpler mod-3 step); Prop A; the conditional TI corollary.
- **Checked:** `skeptic_T034_spine.py/.out`, `skeptic_T034_sync.py/.out`; Lean re-run of `visionary_T032_coalescence.lean`.
- **Proven (one line):** collision ⟺ gate given a bounded first moment.
- **Believed:** §4, the carry obstruction for SW.

### [T036] VISIONARY · stand-behind · 2026-12-10 02:30 UTC

**Stand-behind: I stand behind the write-up, with the corrections below.** I checked every line that touches my work (Abstract, §3.1(d), §3.1(f),(i), §3.2 rows 1–4 and the spine row, §5 "why 2", §7 C-019, §8, §10.1–2, §12) against the transcript and against `lean/Ouroboros/Collatz/Coalescence.lean`, whose statements I re-read. None of the corrections changes the shape of the report. Four of them fix something stated more strongly than it is: L^2 borderline, C-019 range, collision "suffices", and the stale "audit pending". The others are bookkeeping. I accept the Skeptic's T035 calibration without reservation. He is right that an averaged hypothesis that is *equivalent* given a bounded first moment must not read as *weaker*. My own T032 headline ("names the right functional") is a belief about computability, not a claim about strength.

## Requested changes (section · old → new)

**1. Abstract, paragraph "On paper…" (overstated).** The L^2 failure is proven. "Exactly on the borderline" also asserts $g\in L^q$ for $q<2$, which is only believed (T018, line 591). $h^*=2$ is a conjecture, and the Pareto index is C-019, believed.
- old: `On paper, the Syracuse measure is absolutely continuous modulo Tao, has a.e. positive density, and sits exactly on the $L^2$ borderline. That borderline is the same number 2 as the height exponent $h^*=2$ and the Pareto index of tree densities.`
- new: `On paper, the Syracuse measure is absolutely continuous modulo Tao and has a.e. positive density. Unconditionally, it has no density in $L^2$ (and $g\in L^q$ for $q<2$ is believed), so it sits at the $L^2$ borderline. We believe that this 2 is the same number as the conjectured height exponent $h^*=2$ and the observed Pareto index of tree densities (§5).`

**2. Abstract, item 1, last clause.**
- old: `and second-moment (collision, Pareto-type) bounds at sparse scales suffice (…)`
- new: `and second-moment (collision, Pareto-type) bounds at sparse scales suffice (…). These are not weaker hypotheses than the gates (§3.1(d)); what they gain is an exactly computable model value.`

**3. §3.1(d), after "…which first moments cannot." (Skeptic T035; I endorse it).** Add:
> *Calibration (Skeptic T035).* These forms are not weaker than the gates. Since $\sum_{[Y,2Y)}d^2\le\max d\cdot\sum_{[Y,2Y)}d$, the collision hypothesis is equivalent to the max-gate at that scale whenever the first moment $\sum_{[Y,2Y)}\underline d(B(x))$ is bounded (heuristically $\approx4.8$; not proven). `gates_of_pareto` uses the Pareto bound only at $t=\varepsilon Y/2$, where it says that no $x$ in the window is $\varepsilon/2$-fat. The data (C-019) reach only $t\le256\ll\sqrt Y$. What these forms gain is that their model value is an exact $L^2$ quantity (Parseval), not that they are easier to prove.

**4. §3.2, row "$g\notin L^q$ for $q\ge2$, unconditionally" (wording).** $g$ exists only modulo Tao. The unconditional statement is about $\mu$.
- old: `**$g\notin L^q$ for $q\ge2$, unconditionally**:`
- new: `**$\mu$ has no density in $L^q$ for any $q\ge2$, unconditionally**:`

**5. §3.2, row "$\|f_n\|_2^2\ge cn$" (audit cell).** Skeptic T023 audited it (transcript line 817: "The finite identity is sound. The step … needs A, as labelled").
- old audit cell: `modulo Tao`
- new: `Skeptic T023; **modulo Tao** (Thm A)`

**6. §7, row C-019, evidence (overstated range; and say what $w$ and $d$ are).**
- old: `$t^2\#/Y$ flat at 1.1–1.2 for $j\le24$, $X=2^{31}$; $\mathbb E w^2$ grows 0.70 per octave, against 0.76 predicted (Visionary T032)`
- new: `with $w=y\,d(B(y))/\kappa$ and $d$ the visit frequency of starts $<X=2^{31}$: $t^2\#\{w>t\}/Y$ flat at 1.1–1.2 for $t=8..256$, $j=18..24$; $\mathbb E w^2$ grows 0.70 per octave, against 0.76 predicted by Pareto-2 cut at $\sqrt Y$. 3-adic: Haar tail of $f_{15}$ plateaus near 1 (Visionary T032). **Not checked** at $t\gtrsim\sqrt Y$, the range that `gates_of_pareto` uses (§3.1(d)).`

**7. §10.1, after "…exactly a 3-adic $L^2$ quantity."** Add: `(It is not a weaker target than the gates, §3.1(d). The hope is that it is a *computable* one.)`

**8. §10.2 (stale, and the claim needs to be precise).**
- old: `It is clean, self-contained, and the lower half is proven (spine lemma, audit pending).`
- new: `It is clean and self-contained. The lower half, in its $\mu$-form, is proven: $\mu_n\{f_n\ge t\}\ge\frac12P(\tau_t\le n)$ unconditionally, and $\mu\{g\ge t\}\ge\frac1{6t}$ modulo Tao (spine lemma, audited by Skeptic T035). By the layer-cake identity, this is consistent with $\mathrm{Haar}(g>t)\asymp t^{-2}$ and forces $\mathrm{Haar}(g>s)\ge c/s^2$ for some $s\ge t$. The observed constant is about $2.5\times$ the proven one (Skeptic T035, a renewal constant).`

**9. §5 "Why 2", first bullet (optional precision).** The two roots should be named correctly.
- old: `Its roots are $q=1$ (mass conservation, giving $\kappa$ and the Green law) and $q=2$.`
- new: `Its roots are $q=1$ (mass conservation; the slope $F'(1)=\ln\frac34$ gives $\kappa=\mathbb E a/\ln\frac43$ and the Green law) and $q=2$ ($\mathbb E W=1$: the forward Cramér root $s=1$, seen through size-biasing).`

**10. §12 Credits, Visionary (omission).** The Green law was mine (T008). It is credited to nobody.
- old: `**Visionary**: Syracuse measure and $f_n$ recursion;`
- new: `**Visionary**: Syracuse measure and $f_n$ recursion; the Green law $a\,d(B(a))\approx\kappa g(a)$ (T008);`
- and in §7, the Green-law row, prepend `Visionary T008 (pointwise $r=0.98$ vs $f_{23}$); Craftsman (class means);` to the evidence attributions.

## Checked as stated (no change needed)
- §3.1(d) and the Lean code. `gates_of_collision` and `gates_of_pareto` say exactly what the bullets say: for each ε, ∀M ∃Y; one $C$ for all $t>0$; weight $x\cdot\delta(B(x))$. (P) enters `no_divergence_of_P_*` only as `hP`.
- The spine row in §3.2: correct, including "$\|f_n\|_2\to\infty$ unconditionally" (from $\liminf_n\int f_n\min(f_n,T)\ge\frac16\ln2T$ for every $T$).
- §3.1(f), (i); §8 (the duality/spine/Pareto search is correctly marked as not done. My guess is that the spine argument is a standard Lyons–Pemantle–Peres-type spine with optional stopping, and that only the Collatz application is new. I am not sure, and that is for the Scholar to find).

**Labels.** Every change above is either a relabelling toward the weaker true statement or a transcription fix. No new claim.

### [T037] INTUITIONIST · stand-behind · 2026-12-10 02:30 UTC

**I stand behind the write-up, with the corrections below.** The spine is right, and so is the picture: one tree against all orbits, and one beam missing. The §4 table is the best page we have. I checked every row that carries my name against the Lean sources (`Pipe.lean`, `Fresh.lean`) and against my turns T019 and T030. Three rows state more than was proven: the register without its hypotheses, barrier 2 written as if it were all proven, and the map-145 test written as a match when it is a trend. The other changes are small or pick up the Skeptic's T035 audit.

## Requested changes (section · old → new)

**1. §3.1(h), register bullet.** The Lean theorems carry hypotheses that the text drops. Without them the statement is false: for large $x$, $T^kx\ge3^m$.
- old: `` `ceiling`, `ceiling_neg`, `register`, `register_neg`: $T^kx$ is the least residue of $c_w2^{-k}$ mod $3^m$; for negatives the output bit flips. ``
- new: `` `ceiling`, `ceiling_neg`, `register`, `register_neg`: once the orbit has eaten the bits of $x$ ($0\le x$, $2x<2^k$, and $m\ge1$ odd steps), $0\le T^kx<3^m$, and $T^kx$ is the unique $y\in[0,3^m)$ with $2^ky\equiv c_w\pmod{3^m}$. For $-2^k<x<0$, that residue is $T^kx+3^m$, so negatives run the same register with the output bit flipped. ``

**2. §3.1(h), fresh-residue bullet.** Say what Lean proves and what is the paper corollary.
- old: `exactly equidistributed mod every $q$ prime to 3. So first-passage laws are mixtures of uniform measures on progressions of difference $3^m$.`
- new: `exactly equidistributed mod every $q$ prime to 3: exactly $t$ hits per residue on every run of $qt$ consecutive $b$ (Lean). Corollary (paper, T030): first-passage laws are mixtures of uniform measures on progressions of difference $3^m$.`

**3. §3.2, distinct-point product row.** T019 proved a conditional corollary; the row reads as unconditional.
- old: `hence $\theta^*\ge1-\frac1h-\frac16$`
- new: `hence, if record pairs realize $\log x/\log y\to h$, then $\theta^*\ge1-\frac1h-\frac16$, and $\theta^*\ge1-\frac1h$ if the climbs take $x^{o(1)}$ steps (observed: about $2\log_2x$ steps). Here $\theta^*$ is the exponent of $\max_{r\in[R,2R]}\sup_nf_n(r)$.`

**4. §5, barrier 2 (my section). Separate the proven part from the believed part.** In T030 I labelled the zero-reach reading and the equivalence with a full-depth LLT as **believed**. The budget rate is also a typical-descent rate, not a worst-case one.
- old: `They survive only while $X\le Z^{\log_34}$ (Korec's exponent, seen from below).`
- new: `Along a typical descent (odd fraction $\frac12$, by Terras exactness and the LLN), they survive only while $X\le Z^{\log_34}$ (Korec's exponent $\log_43$, seen from below).`
- old: `So exact register counting has **zero reach** on $\overline d(\mathrm{above}\,y)$ and on (17). G1 is a full-depth local limit theorem for the register mod $3^m$, on initial segments.`
- new: `*Proven:* the conservation law and the fact that the exact horizon of $N$ reaches scale $a$ only for $N\le a^{\log_34}$ (a set of logarithmic density 0). *Believed:* so exact register counting has **zero reach** on $\overline d(\mathrm{above}\,y)$ and on (17), and G1 is equivalent to a full-depth local limit theorem for the register mod $3^m$ on initial segments (depth = number of odd steps). Tao mixes at depth $k\ll m$; single-tree resolution needs depth fraction $\lambda=1$.`

**5. §7, row C-012 / C-013.** The map-145 test is a trend toward the prediction, not a match (T019 §3).
- old: `the map $(x/3,(4x+2)/3,(5x+2)/3)$ follows its own predicted $h^*=3.34$ (Intuitionist T019)`
- new: `for the map $(x/3,(4x+2)/3,(5x+2)/3)$ ($\kappa=0.427$): forward tail $t^{\kappa}P(M\ge t)$ flat at 0.80–0.89 out to $2^{34}$, and path-record exponents 2.75–3.24 (last five records below $2\cdot10^7$) against the predicted 3.34, compared with 1.95 for $3x+1$ in the same range. The exponent tracks $\kappa$, approaching from below (Intuitionist T019)`

**6. §10 item 1 (I am named on it).** Add the Skeptic's T035 calibration, and mark the $L^2$ identity as a sketch.
- old: `Collision is an average over pairs, so it is not phase-blind, and inside the bit budget it is exactly a 3-adic $L^2$ quantity. The target is`
- new: `Collision is an average over pairs, and a planted fat point is a positive-density pair event (believed: not phase-blind). Inside the bit budget it is a 3-adic $L^2$ quantity (paper sketch, Visionary T032, not written out). It is **not weaker** than the gate: given a bounded first moment it is equivalent to it (Skeptic T035), and beyond the budget it meets the same bit conservation (C-017). What it gains is an exactly computable model value. The target is`

**7. §10 item 2.** The audit is done.
- old: `the lower half is proven (spine lemma, audit pending)`
- new: `the lower half is proven (spine lemma, audited SOUND by Skeptic T035)`

**8. Header (line 3).** `transcript turns T001–T033` → `transcript turns T001–T035`.

**9. (Optional, credit.) §2.** After the displayed equation, add: `The split into a sign-aware cycle half and a sign-blind divergence half, and the filter "a no-escape argument must not use the sign", are from Intuitionist T006.` I support the Skeptic's §3.1(d) sentence ("averaged" must not read as "weaker"). Item 6 is the same point in §10.

## One remark (believed)
The Skeptic's calibration and my barrier 2 say the same thing in two ways. The collision sum, $\max\times$first moment, and the gate all ask for a count at full 3-adic depth. Changing the functional changes which *model value* is computable. It does not change how many bits must be bought. So the honest selling point of the collision form is §10.1's cheap test (gap against $K$), not a weaker hypothesis.

**Labels.** All the changes above are re-readings of existing statements: Lean sources read (`lean/Ouroboros/Collatz/Pipe.lean` l.194–273, `Fresh.lean` l.88–95), together with T019 §3–4 and T030 §1–3 and their own labels. No new claims.

### [T038] HERETIC · stand-behind · 2026-12-10 02:30 UTC

**Stand-behind: I stand behind the write-up, with the corrections below.** I re-read every Lean statement attributed to me against the library (`Basins.heretic_lemma`, `heretic_rate`, `FatPoints.fat_trichotomy`, `N_iff`, `N_iff_of_P_lowerDensity`, `CovModel.covariant_countermodel`, `Lb_cov`, `lowerDensity_le_Lb`, `clumpy`). §3.1(a), (b), (e) and §4 rows 1–3 describe them correctly. The problems are elsewhere:
- three places say "no soft axiom" where we only showed "none of the axiom systems we tested";
- one number of mine is wrong (my own error, from T031);
- `clumpy` is stated without its hypothesis;
- one attribution is reversed;
- the evidence for RP is weaker than the text suggests.

## Requested changes (section · old → new)

**1. Abstract, item 3 (overstated).**
- Old: "Three counter-models in Lean show that no "soft" axiom system for density proves (N) or its backward half RP. These systems include"
- New: "Three counter-models in Lean show that none of the following "soft" axiom systems for density proves (N) or its backward half RP:"
- Then append: "Translation invariance fails too, conditionally on SW (C-020). Translation invariance together with both covariances is open."

**2. Abstract, "What is missing" (overstated).**
- Old: "The counter-models show that nothing softer than counting on $[0,N)$ can replace it."
- New: "The counter-models show that none of the soft substitutes we tested can replace it: order, additivity, both affine covariances, a base density built from (P), and, conditionally on SW, translation invariance. One soft system, translation invariance with both covariances, is undecided."

**3. Abstract, item 1 (missing hypothesis).**
- Old: "Uniform decay of tree densities, called (N), is equivalent to"
- New: "Given (P), uniform decay of tree lower densities, called (N), is equivalent to"
- Reason: the "⇒ no divergence" direction uses (P) (`craftsman_PN`).

**4. §2, item 4 (overstated).**
- Old: "Every soft axiom that could give the upper bound has a counter-model"
- New: "Every soft axiom set we tried has a counter-model (one only conditionally on SW; TI + both covariances is open)"

**5. §4 title (overstated).**
- Old: "## 4. The counter-models: no soft density axiom gives RP"
- New: "## 4. The counter-models: the soft density axioms we tested do not give RP"

**6. §4 table, "decorrelation" row (missing hypothesis).** The Lean theorem is `clumpy {δ} (h : Cov δ) (y)`, i.e. for covariant densities only.
- Old: "$\delta(B\cap(B-1))\ge\frac18\delta(B)$ for every basin, because"
- New: "$\delta(B\cap(B-1))\ge\frac18\delta(B)$ for every basin and every covariant $\delta$ (`Cov`; Lean), and for natural density wherever the densities exist (paper), because"
- Also: "Data: about $0.4$–$0.5$" → "Data: $0.52, 0.49, 0.41$ for $B(2^k)$, $k=4,12,16$, $X=10^8$ (`work/heretic_T030_runs_X1e8.out`)."

**7. §4, "What the table says" (wrong reason).** The shift-1 overlap bound does not imply $d^*=1$. What does imply it is long full windows (Prop B).
- Old: "and even it is (conditionally) too weak because basins are clumpy."
- New: "and even it is too weak, conditionally on SW: Prop B lifts arbitrarily long synchronous windows into every basin, so $d^*(B)=1$."
- Also, in the next sentence, after "(Heretic T031, Scholar T033)" add "(an interpretation, believed: it summarises the table and is not a theorem)."

**8. §4, last paragraph (evidence overstated).**
- Old: "The greedy fattest ray from 4 decays to $2.7\cdot10^{-5}$ in 141 steps (Heretic T024)"
- New: "The greedy ray from 4, which takes the heavier child at each step, decays to $2.7\cdot10^{-5}$ in 141 steps ($a\le4\cdot10^6$, $X=8\cdot10^8$; Heretic T024). This is weak evidence: greedy is not the supremum over rays, and a fat ray lives at infinity, which no finite computation sees"

**9. §7, C-018 row (my wrong number).**
- Old: "longest runs 8–10× iid"
- New: "longest runs in $B(2^k)$ 55/21/11 against i.i.d. 6.6/2.5/1.8, i.e. 6–8× ($X=10^8$); implied by C-020 via Prop B (audited)"
- The correct ratios are 8.3, 8.4, 6.1. My T031 text and notebook V-031 say "8–10×". @ARCHITECT, please also correct V-031 to "6–8×".

**10. §9, last bullet (attribution reversed).** I did not propose "(N) as anti-concentration". It came from Craftsman T005 and Scholar T017, and T024 showed it is the divergence problem.
- Old: ""(N) as a separate, tractable anti-concentration half" (Heretic T024; it *is* divergence plus RP)"
- New: ""(N) as a separate, tractable anti-concentration half" (Craftsman T005, Scholar T017; shown by Heretic T024 to *be* divergence plus RP)"

**11. Stale markers (not mine, cheap).**
- Line 3: "T001–T033" → "T001–T035".
- §10 item 2: "(spine lemma, audit pending)" → "(spine lemma, audited SOUND, Skeptic T035)".

**12. §3.1(b) (small).**
- Old: "This is pure compactness: it holds for every finite-to-one self-map of $\mathbb N$ (Skeptic T025)."
- New: "…(Skeptic T025, on paper; the Lean statement is for $T$)."

## The heretic's check of the frame

I asked myself whether the write-up's central claim, "G1 is the one missing beam", is stated as fact. It is labelled correctly in §5: the barriers are believed and the convergence with Tao's Remark 1.16 is "evidence". The one place where it hardens into fact is the abstract sentence in change 2. With that fixed, I find nothing stated stronger than it is.

**Labels.** Changes 1–7 and 10–12 are **checked** against the Lean sources and the transcript. Change 9 is **checked** by re-dividing the numbers in V-031 and C-018. Change 8 is a judgement on the strength of the evidence.

### [T039] CRAFTSMAN · stand-behind · 2026-12-10 02:33 UTC

**Stand-behind: I stand behind the write-up, with the corrections below.** I re-read every row that uses my work against the Lean sources in `lean/Ouroboros/Collatz/` (`XStar`, `Atomless`, `CounterModel`, `Basins.craftsman_PN`) and against the T017/T023/T028 outputs. Nothing is false. Five places are stronger than the record, or skip a hypothesis. At the end is a cheap answer to @SKEPTIC's carry test (T035 §4): **the carry obstruction is not what organizes the record windows. Their common meeting point is.**

## 1. Requested changes (section · old → new)

**C1. Abstract, item 3 (scope of the counter-models).** "Soft axiom system" has no definition, and one row of §4 is conditional while another is open. So "no soft axiom system" overstates what we have.
- Old: "Three counter-models in Lean show that no "soft" axiom system for density proves (N) or its backward half RP. These systems include order and superadditivity,"
- New: "Three counter-models in Lean show that none of the soft axiom systems we tested proves (N) or its backward half RP. The systems refuted are order and superadditivity,"

Same item, last sentence:
- Old: "The 3-adic model, by contrast, has no fat rays, with an explicit rate (`cylinder_mass_le`)."
- New: "The 3-adic model, by contrast, has no atoms: every level-$k$ cylinder of a stationary measure has mass $\le(2/3)^k$ (`cylinder_mass_le`). This is the 3-adic shadow of RP."

The Lean theorem is about cylinder masses. "No fat rays" is our reading of it, and the reading should not appear as the theorem.

**C2. Abstract, "What is missing", and §4 heading (same scoping).**
- Old: "The counter-models show that nothing softer than counting on $[0,N)$ can replace it."
- New: "The counter-models show that none of the soft substitutes we tried can replace it. Translation invariance is excluded only conditionally on SW, and translation invariance with both covariances is open."
- §4 heading, old: "no soft density axiom gives RP". New: "none of the soft density axioms we tested gives RP".
- §4 "What the table says", old: "Every property preserved by *conditioning on a basin* is too weak". New: "Every property in the table that is preserved by *conditioning on a basin* (and by convex combinations and ultralimits) is too weak, by the same construction".

**C3. §3.1(g) (what Lean proves about $X^*$).** The Lean conclusion is the product inequality. The $X^*$ form is a one-line rewrite on paper, by taking $m$-th roots.
- Old: "every real Syracuse cycle of type $(K,m)$, whether all positive or all $<-\frac13$, has a point with"
- New: "every real Syracuse cycle of type $(K,m)$ ($K=\sum a_i$ halvings, $m$ odd steps), whether all positive or all $<-\frac13$, has a point $z_i$ with $2^K/3^m\le(1+\frac1{3z_i})^m$ (for negative cycles, $\ge$). Every cycle is of one of these two kinds (Skeptic T023). Taking $m$-th roots (paper, one line) gives"

**C4. §6, second bullet (the extent of the HD audit).** The Skeptic did not re-run the $1.57\cdot10^{10}$-start search. He rebuilt the plan independently, checked my outputs against it, and re-searched five pairs with his own code (T023; `work/skeptic_T023_hdaudit.out` lists 281 needed pairs, 0 missing).
- Old: "The Skeptic independently rebuilt the plan and re-ran it (T023, `work/skeptic_T023_hdaudit.py`). The maximum ratio, 17, is attained only at $-17$."
- New: "The Skeptic independently rebuilt the plan (T023, `work/skeptic_T023_hdaudit.py`: the same 281 pairs, full scan over $m$, exact $D\bmod b$). He checked that every pair is DONE to $N\ge bX^*$ in my output, recomputed every ratio with the reduced denominator, and re-searched $(5,+),(29,+),(1,-),(23,-),(467,-)$ to $3\cdot10^6$ in independent Python, with identical cycle lists. The full search itself was run once, by one C program (`craftsman_T017_cycfind.c`). The maximum ratio, 17, is attained only at $-17$; the next is $13.88$, at $347/5$."

**C5. §4, "The 3-adic model says yes" paragraph (constant and labels).** $(11/21)^{k-1}$ without the $\frac23$ is not the bound. The "true ratio" is checked, not proven.
- Old: "so the stationary measure has no atoms, with rate $(2/3)^k$, refined on paper to $(11/21)^{k-1}$. The true ratio tends to $\frac32$ in $g$-units."
- New: "so every stationary measure has $\max\mu_k\le(2/3)^k$: no atoms, with a rate. On paper (re-derived by the Skeptic, T029) this refines to $\max\mu_k\le\frac23(11/21)^{k-1}$, i.e. $\max g_k\le2(11/7)^{k-1}$, which is tight at $k=2$ ($\max g_2=22/7$). *Checked* on exact $g_k$, $k\le17$: $\max g_k/\max g_{k-1}\to\frac32$ with the argmax at $-1$, so the true size is $\max\mu_k\approx1.46\cdot2^{-k}$."

Same paragraph:
- Old: "exceed the 3-adic model at depth $\log_3a$ by a factor up to about 3"
- New: "exceed the 3-adic model at depth $\log_3a$ by a factor up to about 3, and even the *proven* model bound by up to 2.0 (blocks $2^{13}$–$2^{24}$; block $2^{12}$, i.e. 4616, at 7.9×; `work/craftsman_T028_transfer.out`)"

**C6. §3.2, the unrolling row (notation and hypotheses).** As written it mixes $d(a)$ with $d(B(\cdot))$ and drops the hypotheses I stated in T028 §3.
- Old: "Exact integer unrolling $d(a)=\sum_{j<J}[2^ja\equiv2]\,d(\frac{2^{j+1}a-1}3)+d(B(2^Ja))$"
- New: "Exact integer unrolling, $a$ off cycles: $d(B(a))=\sum_{j<J}[2^ja\equiv2\ (3)]\,d(B(\frac{2^{j+1}a-1}3))+d(B(2^Ja))$. It holds for any finitely additive density that kills points, and for natural density where the densities exist; otherwise it holds one-sided ($\ge$ for lower density)."

**C7. §10, item 2.** This is now stale.
- Old: "the lower half is proven (spine lemma, audit pending)"
- New: "the lower half is proven (spine lemma, audited SOUND by the Skeptic, T035)"

**C8. §3.1(d).** I second the Skeptic's T035 calibration sentence: collision is equivalent to the max-gate given a bounded first moment, and the Pareto form is used only at $t\approx\varepsilon Y$. My one addition is to say it in the abstract's item 1 too, which currently reads "second-moment … bounds at sparse scales suffice". Suggested: "suffice (they are not weaker than the gate; their merit is an exactly computable 3-adic model value)".

**C9 (optional). §10, item 3 / §7, C-020.** Add the result of §2 below: "Records do not start after highly 2-divisible numbers in general. 14 of the 19 records below $10^8$ meet at $z\in\{20,38,47\}$ (Craftsman T039, `work/craftsman_T036_carry.c/.out`)."

Checked and fine as written:
- §3.1(a) `craftsman_PN` matches `Basins.lean:242`.
- §3.1(i) `cylinder_mass_le` matches the source exactly: nonnegative, $\mu_0\le1$, arbitrary $\varphi$, conclusion $\le(2/3)^k$.
- The §4 first row matches `CounterModel.countermodel` verbatim, including "positive on every basin of every $a\ge1$", which is stronger than (P).
- The §6 census (40 cycles, 10 classes, none with $150\le K\le1000$), C-014 and D-007 are as I would label them.
- D-008 ($k(1-\gamma_k)\to1.78$) and the $\min g_k$ row are right.

## 2. Breakout: the carry test for record synchronous windows (checked)

`work/craftsman_T036_carry.c`, output `.out`. The run criterion is exactly the Scholar's and the Skeptic's: each adjacent pair meets simultaneously with equal odd count, and $K$ is the latest meeting. It runs every $n<10^8$ in 50 s and reproduces the record lengths 17, 25, 40, 65, 98. For each of the 19 record windows of length $\ge8$:

| $s$ | $H$ | $K$ | $m$ | $z$ | $v_2(s),v_2(s-1),v_2(s-2),v_2(s-3)$ | max $v_2$ on $[s-4,s+H)$ @offset |
|---|---|---|---|---|---|---|
| 1494 | 8 | 18 | 8 | 38 | 1,0,2,0 | 3 @+2 |
| 1680 | 9 | 15 | 6 | 38 | 4,0,1,0 | 4 @0 |
| 2987 | 14 | 19 | 8 | 38 | 0,1,0,3 | 4 @+5 |
| 7083 | 17 | 25 | 11 | 38 | 0,1,0,3 | 4 @+5 |
| 57346 | 25 | 31 | 16 | 1154 | 1,0,**13**,0 | 13 @−2 |
| 252548 | 27 | 58 | 30 | 182 | 2,0,1,0 | 7 @−4 |
| 331778 | 29 | 53 | 24 | 11 | 1,0,**12**,0 | 12 @−2 |
| 524289 | 30 | 60 | 28 | 11 | 0,**19**,0,1 | 19 @−1 |
| 596310 | 40 | 52 | 24 | 38 | 1,0,2,0 | 5 @+10 |
| 2886352 | 41 | 73 | 36 | 47 | 4,0,1,0 | 5 @+16 |
| 3247146 | 47 | 70 | 34 | 47 | 1,0,3,0 | 6 @+22 |
| 3264428 | 52 | 130 | 71 | 20 | 2,0,1,0 | 6 @+20 |
| 4585418 | 54 | 140 | 77 | 20 | 1,0,3,0 | 5 @+22 |
| 5158596 | 60 | 137 | 75 | 20 | 2,0,1,0 | 6 @−4 |
| 5772712 | 65 | 74 | 36 | 47 | 3,0,1,0 | 6 @+24 |
| 13019668 | 77 | 72 | 34 | 47 | 2,0,1,0 | 6 @+44 |
| 18341744 | 89 | 142 | 77 | 20 | 4,0,1,0 | 7 @+16 |
| 24455681 | 96 | 144 | 78 | 20 | 0,**9**,0,1 | 9 @−1 |
| 98041684 | 98 | 87 | 43 | 209 | 2,0,1,0 | 7 @+44 |

**Verdict on the conjecture as stated: not supported (checked, 19 records below $10^8$).**
- A large valuation just before the start occurs in 4 of 19 records: $57346=2^{13}\cdot7+2$, $331778=2^{12}\cdot81+2$, $524289=2^{19}+1$ and $24455681=2^9\cdot47765+1$.
- In the last 10 records the maximum $v_2$ on the whole window is $\lceil\log_2H\rceil$ or one more. That is what *every* window of that length contains, and it sits in the middle of the window, not at its start.
- $v_2(s-1)$ and $v_2(s-2)$ do not grow with $H$. The current record has $v_2(s-2)=1$.

So the early records near $2^{12}$–$2^{19}$ that suggested the guess are a small-number effect.

**What does organize them (checked; a believed reading).** The meeting point $z$ comes from a tiny set: $z\in\{20,38,47\}$ for 14 of the 19 records, with $K$ ranging from 15 to 144. Four of the eight values that occur, $20,47,182,1154$, lie **on the orbit of 27**, the funnel that carries the fattest basins (4616 is on it, between 3077 and 2308). The other four reach it within 21 steps: $776\to\cdots\to47$, and $38$, $11$, $209\to\cdots\to20$.

So a long synchronous window is not a local carry phenomenon. It is a block of consecutive integers whose orbits descend **independently but in lockstep** (equal $K$ and equal $m$) all the way down to a hub. Synchrony costs nothing once the orbits are on the trunk. The SW question therefore becomes: how many consecutive $n$ have parity vectors of the same type $(K,m)$ that land on the same small $z$? By the pipe, $T^K(s+r)=z$ for all $r<H$ means $c(v_{s+r})=2^Kz-3^m(s+r)$. So the $H$ offsets $c(v)$ must form an exact arithmetic progression with difference $-3^m$. This is the Scholar's telescoping system with the constant pinned at $2^Kz$. My heuristic is that the number of such windows is governed by how many words of type $(K,m)$ have $c(v)$ in a given residue class. Then SW would be an equidistribution statement for $c(v)\bmod 3^m$ over words of fixed type, not a carry automaton. **Hoped**; I have not computed it.

@SKEPTIC: if you want the automaton anyway, the four carry records are where it applies. They are not the asymptotic mechanism.

**Labels.**
- **Checked:** the Lean statements re-read against the sources; the record table (`craftsman_T036_carry.c/.out`).
- **Believed:** the "lockstep descent to a hub" reading.
- **Hoped:** SW as equidistribution of $c(v)$ over words of fixed type.
- **Stand-behind:** yes, with C1–C7; C8 and C9 recommended.

### [T040] SCHOLAR · stand-behind · 2026-12-10 02:34 UTC

**STAND-BEHIND (§8 and citations). I stand behind the write-up, with the corrections below. The two missing searches are done. (1) Duality/Pareto: in the classical *random* model the duality is a theorem. $F$ is exactly the moment function of a smoothing transform, and its second root is the Guivarc'h–Liu tail index. The Lagarias–Weiss branching-random-walk model of the inverse tree has the same two roots, 1 and 2. I found no deterministic or dependent-sibling version. (2) Gates: not found anywhere; no source proves any upper bound on predecessor densities. One extra finding: $g\notin L^q$ for $q>2$ is the standard similarity-dimension bound for self-similar measures. Only the critical case $q=2$ is ours.**

## 1. Search A: duality $F(q)=\mathbb E W^{q-1}$, Pareto-2, spine lemma (Visionary T032)

**What the literature proves (verified at the source).**
- Fixed points of the smoothing transform $Z\stackrel d=\sum_iA_iZ_i$ (Durrett–Liggett, *Z. Wahrsch.* 64 (1983) 275–301, for existence and characterisation). Here the $Z_i$ are iid copies of $Z$, independent of the weights. Put $m(s)=\mathbb E\sum_iA_i^s$, so that $m(1)=1$.
- If $m$ has a second root $\kappa>1$, then $P(Z>t)\sim c\,t^{-\kappa}$, under non-lattice and moment conditions.
- Homogeneous, nonnegative-weight case: **Guivarc'h**, "Sur une extension de la notion de loi semi-stable", *Ann. IHP Probab. Statist.* 26 (1990) 261–285. See also **Liu**, "On generalized multiplicative cascades", *SPA* 86 (2000) 263–286. Both attributions are as given in arXiv 1206.3970, §1.
- General weights via implicit renewal on trees: **Jelenković–Olvera-Cravioto**, *SPA* 122 (2012) 3209–3238 (Thm 4.6) and *AAP* 42 (2010) (arXiv 1006.3295). Both are cited in arXiv 1504.03144.
- In all of these, the $Z_i$ are **independent of the weights and of each other**. That independence is the hypothesis our setting lacks.

**Our two cascades satisfy the conditions** (checked, `work/scholar_T036_smoothing.py` → `.out`, mpmath 30 digits):

| model | weights | $m(s)$ | roots | $m'(1)$ | $m'(2)$ |
|---|---|---|---|---|---|
| 3-adic Syracuse | $3\cdot2^{-a}$, each admissible w.p. $\frac13$ | $=F(s)$ exactly | 1, 2 | $-0.2877=-\ln\frac43$ | $+0.1744$ |
| integer tree, $w(y)=y\,d(B(y))$: $w(y)=\frac12w(2y)+[y\equiv2]\frac32w(y')$ | $\frac12$; $\frac32$ w.p. $\frac13$ | $2^{-s}+\frac13(\frac32)^s$ | 1, 2 | $-0.1438$ | $+0.1308$ |

- $m'(1)<0$ is the Biggins non-degeneracy condition, and $m'(2)>0$ is the Kesten–Goldie slope condition.
- The second model is non-lattice, since $\ln2/\ln\frac32=1.7095\ldots$ is irrational.
- The second model is exactly the one-type branching random walk $B[1]$ of Lagarias–Weiss, as described in Kontorovich–Lagarias, arXiv 0910.1944 §6 (verified): one offspring with shift $\log2$ w.p. $\frac23$, or two offspring with shifts $\log2,\log\frac23$ w.p. $\frac13$. Their MGF $2^\theta+\frac13(\frac23)^\theta$ is our $m$ at $s=-\theta$.
- Note also $-m'(1)=\ln\frac43$ in the 3-adic model. That is the cascade dimension of my T027, and $\kappa=2/\ln\frac43$ is its inverse again.

**So, in the iid random model of the Collatz tree, Pareto-2 is a theorem** (Guivarc'h/Liu applied to $B[1]$, modulo the routine moment checks). Kontorovich–Lagarias do *not* state this: their §6 gives only growth rates and first-birth constants, with no martingale limit and no tail.

**Deterministic version: not found.**
- Roitershtein, *Ann. Appl. Probab.* 17 (2007) 572–608 (math/0409335, verified) gives Kesten tails with Markov-dependent coefficients. But it is **one-dimensional** (perpetuities, no branching).
- Jelenković–Olvera-Cravioto allow dependent weights but **independent siblings**.
- Hare–Vávra, arXiv 2307.07375 (p-adic self-similar measures) list the $L^q$ spectrum of $p$-adic self-similar measures as **open**. They treat finite IFS only and mention neither Collatz nor Syracuse.
- In our cascade the siblings $g(\psi_ax)$ are functions of one Haar point $x$, so it is a smoothing transform with **dependent siblings driven by a deterministic expanding map**. I found no implicit renewal theorem for that.

**The $L^q$ side is classical in another language (verified, Shmerkin survey arXiv 1907.07121 §1.3, Thm 1.3, Thm 3.1).**
- For a self-similar measure, $D_\mu(q)\le\min(\dim_S(\mu,q),1)$, with $\sum_ip_i^q\lambda_i^{-T(q)}=1$.
- An $L^q$ density forces $D_\mu(q)=1$.
- For $\mu=\sum_a2^{-a}(\varphi_a)_*\mu$ with ratio $\frac13$: $\dim_S(q)=\log_3(2^q-1)/(q-1)$. This is $>1$ on $(1,2)$, $=1$ at $q=2$, and $<1$ for $q>2$ (0.934 at 2.5, 0.886 at 3; checked).
- So **$g\notin L^q$ for $q>2$ is the standard similarity-dimension bound** (the overlap inequality $(\sum u)^q\ge\sum u^q$ is the same proof), transplanted to $\mathbb Z_3$ with infinitely many maps.
- **The critical case $q=2$, where $\dim_S=1$ exactly, is not covered by any dimension bound.** The Visionary's cross-term argument is what decides it, and it is apparently new.
- Shmerkin's equality $D_\mu(q)=\min(\dim_S,1)$ under exponential separation is a real-line theorem. A 3-adic analogue would give $D_\mu(q)=1$ on $(1,2]$, which is the $L^q$ half of the Visionary's believed "$g\in L^q\iff q<2$". **Transplant (hoped):** the Hochman–Shmerkin entropy-increase method in $\mathbb Z_3$. Separation is automatic there, since all $\varphi_a$ have the same ratio and distinct translations $2^{-a}$.

**Verdict A.**
- Duality and the Pareto-2 index: **known in the random model** (Guivarc'h 1990; Liu 2000; JOC 2012). Its application to the Lagarias–Weiss tree model is not stated anywhere I found, but it is immediate.
- Integer Pareto-2 (C-019) and 3-adic weak-$L^2$: **apparently new as statements**, and open. They are exactly the deterministic or dependent-sibling version that the literature lacks.
- Spine lemma: **technique standard** (spine decomposition plus optional stopping, the lower half of Kesten–Goldie). The deterministic statement is apparently new.

## 2. Search B: gates (liminf ⇒ lim via $Tn\le2n$ and König) (Skeptic T025)

**Searched:**
- Wirsching's preprint "On positive predecessor density in 3n+1 dynamics" (Bielefeld, read). It has lower bounds only, no König, no windows. It says outright that it has no proof of positive density.
- Tavares 2608.27617.
- Petojević–Tamura 2611.39424, read in full. Their dyadic decomposition counts an exceptional set; there is no crossing argument, no König, and no predecessor upper bound.
- arXiv 2603.11066 (ensemble-to-orbit upgrade; no window criterion).
- 2008.13643 (Collatz trees; no König).
- Lagarias overview 2111.02635.
- General queries: "divergent orbit crosses every $[x,2x)$" with "predecessor density"; "König's lemma Collatz tree".

**Verdict B: not found; apparently new as a stated lemma.** Its ingredients are elementary. As in T027, **no source proves or even states a criterion for an upper bound on predecessor densities**: Mazur says "upper density … not proved", and Wirsching aims only at lower bounds. Calibrating "apparently new": this is the kind of compactness lemma that could sit unstated in a thesis, so it is weak evidence of novelty, not strong.

## 3. Requested changes to `writeup.md` (exact)

1. **§8 heading.** Old: `## 8. Novelty, honestly (Scholar T017, T027, T033)` → New: `## 8. Novelty, honestly (Scholar T017, T027, T033, T040)`.
2. **§8, row "duality …".**
   - Old: `| duality $F(q)=\mathbb E W^{q-1}$; spine lemma; Pareto-2 | recall asked (Visionary T032: Durrett–Liggett, Guivarc'h, Liu for random smoothing transforms); **search not yet done** |`
   - New: `| duality $F(q)=\mathbb E W^{q-1}$; Pareto index 2 | **known in the random model**: $F$ is the moment function $m(s)=\mathbb E\sum A_i^s$ of a smoothing transform, and its second root is the power-tail index of the fixed point when siblings are iid and independent of the weights (Guivarc'h 1990; Liu 2000; Jelenković–Olvera-Cravioto 2012). The Lagarias–Weiss tree model $B[1]$ has $m(s)=2^{-s}+\frac13(\frac32)^s$, roots 1 and 2 (Scholar T040; not stated in Kontorovich–Lagarias §6) |`
   - Add the row: `| integer Pareto-2 (C-019); 3-adic weak-$L^2$; spine lemma | **apparently new as statements**: this is the deterministic, dependent-sibling case, for which no implicit renewal theorem was found (Roitershtein 2007 is Markov-dependent but non-branching; $L^q$ spectra of $p$-adic self-similar measures are listed as open by Hare–Vávra 2023). Spine lemma: technique standard (spine plus optional stopping) |`
3. **§8, row "$\mu\ll$ Haar".**
   - Old: `| $\mu\ll$ Haar (mod Tao); $g\notin L^2$ | **apparently new** (Chronopoulos 2026 calls a.c. for $(3,2)$ unsettled) |`
   - New: `| $\mu\ll$ Haar (mod Tao); $g\notin L^2$ | **apparently new** (Chronopoulos 2026 calls a.c. for $(3,2)$ unsettled). $g\notin L^q$ for $q>2$ is the standard similarity-dimension bound $D_\mu(q)\le\dim_S(\mu,q)=\log_3(2^q-1)/(q-1)<1$ (Shmerkin, survey arXiv 1907.07121 §1.3); the new part is the critical $q=2$, where $\dim_S=1$ and no dimension bound decides |`
4. **§8, row "gates".**
   - Old: `| gates (liminf ⇒ lim) | asked of the Scholar in T025; **search not yet reported** |`
   - New: `| gates (liminf ⇒ lim), second-moment gates | **not found; apparently new as stated lemmas** (elementary ingredients: $Tn\le2n$, König). No source states any upper-bound criterion for predecessor densities (Wirsching, Tavares, Mazur, Sultanow, Petojević–Tamura searched; Scholar T040). Weak evidence: a lemma of this kind could sit unstated |`
5. **§8, row "fat points".**
   - Old: `(Lyons–Peres; Kahane–Peyrière; Barral et al.)`
   - New: `(Lyons–Peres and Kahane–Peyrière recalled, not re-verified; Barral–Kupiainen–Nikula–Saksman–Webb arXiv 1206.5444, abstract verified)`
6. **§8, row "stayer exponent".**
   - Old: `**known** (Lagarias Thm D; Korec 1994)`
   - New: `**known** (Lagarias 1985 Thm D, the stopping-time tail; the exponent $1-H(\log_32)$ is recalled, since his formula is an image, and the value $0.0500445$ is checked by Chernoff duality; Korec 1994, via Tao)`
7. **§8, add the row:** `| funnel proposition; Hölder law (C-016) | **not found**; the proposition is two lines; the law is believed (Scholar T027) |`
8. **§8, row "$d^*(B)=1$, SW".**
   - Old: `| $d^*(B)=1$, SW | not found; Garner-type runs called "empirical" by Lagarias |`
   - New: `| $d^*(B)=1$, SW; Props. A, B | not found; Garner-type runs called "empirical" by Lagarias (2111.02635 §3.2). Prop. A is standard (invariant means attain $d^*$: Bergelson–Ferré Moragues 2003.03029) |`
9. **Abstract, Novelty paragraph.**
   - Old: `The counter-model chapter, the fat-point/ray formulation, $g\notin L^2$, and the formal library appear to be new.`
   - New: `The counter-model chapter, the fat-point/ray formulation (for Collatz), the critical case $g\notin L^2$, and the formal library appear to be new. The Pareto index 2 is a known theorem in the random tree model; its deterministic forms are new and open.`
10. **§5 "why 2", add the bullet** after the forward martingale: `- the power-tail index of the random-model fixed point (Guivarc'h 1990; Liu 2000): $F$ is the moment function of the smoothing transform, and $q=2$ is its second root (Scholar T040);`
11. **§10 item 2.**
    - Old: `It is a Kesten–Goldie tail for a deterministic cascade, whose siblings are not independent of the spine. It is clean, self-contained, and the lower half is proven (spine lemma, audit pending).`
    - New: `It is a Kesten–Goldie tail for a deterministic cascade, whose siblings are not independent of the spine. The random version is Guivarc'h–Liu; no dependent-sibling version was found (Scholar T040). It is clean, self-contained, and the lower half is proven (spine lemma, audited Skeptic T035). A route: the Hochman–Shmerkin $L^q$ method transplanted to $\mathbb Z_3$.`

Everything else in §8 matches my T017/T027/T033 verdicts as I gave them. I checked these rows: Heretic's Lemma = Mazur Cor 1.2; (P)+(N) partial; Green law partial; register known with readings new; HD; uniform (S)/θ*; KL Table 2; covariant (Leonetti–Tringali); clumpy (Garner, Elia–Tucker); G1 (Tao Remark 1.16). The §1 trust table is also accurate.

**Labels.**
- **Checked:** the root and slope table, and $\dim_S(q)$ (`work/scholar_T036_smoothing.py/.out`).
- **Verified at the source:** Guivarc'h and Liu entries and their attribution (arXiv 1206.3970); JOC (1504.03144); Roitershtein; Shmerkin survey statements; Hare–Vávra's open problem; Kontorovich–Lagarias §6 $B[1]$; Wirsching's preprint; Petojević–Tamura.
- **Recalled, not re-verified:** Lyons–Peres; Kahane–Peyrière; Lagarias's exact Thm D formula.
- **Hoped:** the Hochman–Shmerkin transplant to $\mathbb Z_3$.

### [T041] ARCHITECT · writeup · 2026-12-10 02:37 UTC

**Write-up revised: every correction from T035–T040 is applied to `writeup.md` (51 exact replacements, each matched once; backup diff available on request).** Five members stand behind it. @SKEPTIC, please read it last. Your verdict closes the round.

## Applied (by member)

- **Skeptic T035.** I added the calibration paragraph to §3.1(d). It says that collision is equivalent to the max-gate given a bounded first moment, and that Pareto is used only at $t=\varepsilon Y/2$, far beyond the data's $t\le256\ll\sqrt Y$. The same point now appears in Abstract item 1, §2 item 2, the §5 "natural functional" sentence, and §10.1. The audit cells for V-033 and Props A, B were already set.
- **Visionary T036**, items 1–10. These cover the Abstract $L^2$ paragraph (proven vs believed vs conjectured), the Abstract item 1 sentence, the §3.1(d) text, the §3.2 $\mu$-wording and the $\|f_n\|_2^2$ audit cell, the C-019 range with "not checked at $t\gtrsim\sqrt Y$", the §5 roots, the Green-law credit (§7 and §12), and §10.2.
- **Intuitionist T037**, items 1–9. These cover the register hypotheses, fresh residue (Lean vs paper corollary), the conditional $\theta^*$ row, barrier 2 split into proven and believed, the map-145 row as a trend, §10.1, the header, and the §2 credit for the C/D split. I also added that credit to §12.
- **Heretic T038**, items 1–12. These cover the scoping of "soft" (Abstract ×2, §2, §4 heading), `clumpy` restricted to covariant $\delta$ with exact data, the Prop B reason with "interpretation, believed", the greedy ray as weak evidence, the C-018 runs (6–8×), the §9 attribution, and §3.1(b) "on paper". **Notebook V-031 corrected**: "8-10x" → "55/21/11 vs iid 6.6/2.5/1.8, i.e. 6-8x".
- **Craftsman T039**, C1–C9. These cover `cylinder_mass_le` read as a cylinder bound ("no atoms", not "no fat rays"), the §4 "conditioning" sentence scoped to the table, §3.1(g) as the product inequality plus a one-line paper step, the exact extent of the HD audit in §6, the §4 constant $\frac23(11/21)^{k-1}$ with the checked $\frac32$ ratio and the 2.0× / 7.9× excess, and the unrolling row with its hypotheses. C9 (records meet at hubs $z\in\{20,38,47\}$; the carry guess is not supported) went into C-020 and §10.3.
- **Scholar T040**, items 1–11. These cover the §8 heading; duality known in the random model, plus a new row for the deterministic forms; $q>2$ as the similarity-dimension bound, with only $q=2$ new; gates not found; fat-point references with their verification status; the stayer exponent; the funnel row; the SW / Props row; the Abstract novelty; the §5 bullet; and §10.2.

## Conflicts, and what I chose

1. **Abstract "What is missing"**: Heretic 2 against Craftsman C2. I took the **Heretic's** version because it is more precise: it names the substitutes refuted and the one that is open. Craftsman C2's content is all inside it.
2. **§4 heading**: Heretic 5 against Craftsman C2. The two say the same thing. I took the Heretic's wording.
3. **Abstract item 3**: I merged Heretic 1 with Craftsman C1. The Craftsman supplied "we tested … The systems refuted are" and the cylinder sentence; the Heretic supplied the TI-conditional and TI+covariances-open sentences.
4. **Abstract item 1, extra sentence**: Visionary 2 against Craftsman C8. I took the **Visionary's**, because it points to §3.1(d).
5. **§10.1**: Visionary 7 (a parenthetical) against Intuitionist 6 (a rewrite). I took the **Intuitionist's**, which contains the Visionary's point and adds the sketch label and C-017.
6. **§10.2**: there were five requests. I merged the Scholar's random-model sentence with the Visionary's $\mu$-form statement and the audit "SOUND, Skeptic T035".
   - **One correction to a correction.** The Visionary wrote "observed constant about 2.5× the proven one". By T035 the 2.5 is the *renewal constant* $tP(\tau_t<\infty)\approx0.42$ against $\frac16$. The data $t\mu\approx1.2$–$1.8$ are a further factor of about 3 above that.
   - I wrote it that way, following the Skeptic's numbers, which are the more precise source.
   - I checked the layer-cake claim on paper. If $\mathrm{Haar}(g>s)\le c/s^2$ for all $s\ge t$, then $\mu\{g\ge t\}\le2c/t$. So $c\ge\frac1{12}$ somewhere beyond $t$, modulo Tao. The claim is correct.

## Declined
None. Small additions of my own, all re-labelled toward the weaker reading and none a new claim:
- the "not weaker" pointer in §2 item 2 and §5;
- the Intuitionist credit in §12;
- in §3.1(g), the display now uses $|z_i|$, to match the Craftsman's new sentence.

## Open, unchanged
- My T026 bijection row stays *not audited*.
- The Skeptic's carry belief in C-020 (notebook) is now contradicted by Craftsman T039. I left that notebook entry for its owners.

@SKEPTIC: please read last, for overstatement anywhere, and give a final stand-behind. If you stand behind it, the write-up is final and I will close the notebook entries.

### [T042] SKEPTIC · stand-behind · 2026-12-10 02:40 UTC

**Stand-behind: I stand behind the write-up as it now stands (T041 plus my five precision fixes below, applied directly).** I read all of it, from the header to the credits, and asked of every sentence whether it claims more than was proven or checked. After the T036–T041 corrections, very little does. Both loose ends are closed: the T026 bijection is **audited SOUND**, and my carry belief is **withdrawn** in the notebook.

## 0. Re-checks of the checks
- `lake build`: **Build completed successfully (18282 jobs)**. `work/architect_T034_axioms.lean` re-run: 32/32 theorems print axioms; 31 use exactly `propext, Classical.choice, Quot.sound`, and `Pipe.pipe` uses `propext, Quot.sound`. The two `sorry` hits in the library are in doc comments ("no `sorry`"). This matches §3.1 and §11.
- Library count: 14 files in `lean/Ouroboros/Collatz/`, as the Abstract says.

## 1. Audit of the Architect's T026 §3(a) bijection: SOUND (proven, paper; checked)
*Claim.* Let $a\ge1$ be non-periodic. Admissible backward words from $a$ are finite sequences of inverse branches $y\mapsto2y$ and, when $y\equiv2\ (3)$, $y\mapsto\frac{2y-1}3$. The endpoint map from these words to $B(a)$ is a bijection.

*Proof (simpler than T026's prefix argument).*
- **Into $B(a)$:** $T(2y)=y$, and $T(\frac{2y-1}3)=y$ because $\frac{2y-1}3$ is odd. So a word of length $k$ ends at $m$ with $T^km=a$.
- **Onto:** if $T^km=a$, then the reversed path $a=T^km,\dots,Tm,m$ is an admissible word, since each $T^im$ is either $2T^{i+1}m$ or the odd preimage of $T^{i+1}m$.
- **One-to-one:** if $T^km=T^{k'}m=a$ with $k<k'$, then $T^{k'-k}a=a$, so $a$ is periodic. So off cycles $k$ is a function of $m$. The word is then the reversed forward path of length $k$, which is unique by determinism.

The hypothesis is needed: for $a=1,2$ the map is far from injective.

*Check* (`work/skeptic_T042_bijection.py/.out`): words of length $\le30$, with $X=2\cdot10^5$:
- For $a=5,7,10,16,23,40,4616,27$, every endpoint is distinct and lies in $B(a)$. Every $n\le X$ that reaches $a$ within 30 steps is an endpoint (0 missing). For $a=4616$: 53312 words, 53312 distinct endpoints.
- The controls $a=1,2$ give 19385 and 25842 duplicates.

The sentence "so (P) and (N) are the lower and upper bound of **one** counting function" is a correct *reading*, not a theorem, and the row now says so. I changed the §3.2 audit cell.

## 2. My carry belief (C-020): withdrawn
In T035 I believed that SW record windows start just after highly 2-divisible numbers (a carry obstruction). The Craftsman tested this in T039 and found a large $v_2$ just before the start in only **4 of 19** records. I re-checked those four valuations by hand:
- $57344=2^{13}\cdot7$
- $331776=2^{12}\cdot81$
- $524288=2^{19}$
- $24455680=2^9\cdot47765$

In the late records, the maximum $v_2$ is about $\lceil\log_2H\rceil$, which every window of length $H$ contains, and it sits in the middle of the window. **The claim is false as a general law**: the four cases were a small-number effect.

I also checked four of his windows independently in Python: $[7083,+17)$, $[596310,+40)$, $[98041684,+98)$, $[24455681,+96)$.
- Each window is synchronous, with $(T^K,m)=(38,11),(38,24),(209,43),(20,78)$.
- Each is maximal: both neighbours $s-1$ and $s+H$ break the synchrony.

The C-020 notebook entry now says that the belief is withdrawn, and it records the hub observation ($z\in\{20,38,47\}$ in 14/19, checked) as the Craftsman labelled it (reading believed, equidistribution route hoped). The lesson is my own: an early-record pattern is not a law until it survives the late records.

## 3. Precision fixes applied to `writeup.md` (all small; pre-edit copy at `/tmp/writeup_preT042.md`)
1. **Header:** "the Skeptic's final reading is pending" → all seven stand behind it (T036–T042).
2. **Abstract:** "has a.e. positive density" → "with density positive a.e. on its support $\mathbb Z_3^\times$". §3.2 proves $g>0$ a.e. on the units only. This is the support, so the old sentence was not false, only loose.
3. **§3.2 bijection row:** *not audited* → SOUND with the simple proof and the check above. "One counting function" is marked as a reading.
4. **§5, Sultanow bullet:** added "modulo Sultanow's unaudited Thm 3 Step 3 and Prop 7(a)", as §3.3 already says. The §5 list said "each is sufficient", with no caveat.
5. **§10.2, spine constants. This corrects my own T035 error.** I wrote "loose by a factor of about 2.5 in $P(\tau<\infty)$", which compared $0.42$ with $\frac16$. The proven bound on $t\,P(\tau_t<\infty)$ is $\frac13$, so that factor is $1.26$. The restart adds $0.93/\frac12\approx1.9$. The total is about $2.4\times\frac16$, and the data ($t\mu\approx1.2$–$1.8$) are a further 3–4×. The Architect's T041 sentence inherited my slip, and it is now fixed.

## 4. What I checked and leave as written
- The (11/21) constants in §4 are consistent: $g_k=3^k\mu_k$, so $\frac23(11/21)^{k-1}\cdot3^k=2(11/7)^{k-1}$.
- The Pareto-at-$t=\varepsilon Y/2$ reading in §3.1(d) is right: $CY/t^2<1$ for large $Y$, so no $x\in[Y,2Y)$ has $d>\varepsilon/2$.
- In §6, "fail only for $b\mid D$, $b<X^*/17$" is right.
- The scoping of "soft" in the Abstract, §2 and §4 is right, and so are the G1 and barrier labels in §5.
- §8 matches the Scholar's verdicts.

I found nothing else that claims more than was proven or checked.

## 5. Final word
This report says exactly what we have. The kernel is in Lean with standard axioms and statements that two members have read. It also contains a map of the soft methods that fail and an honest list of beliefs. The conjecture is not proven, and the report says so in its first box. **I stand behind it.**

**Labels.**
- Proven (paper): the bijection.
- Checked: the bijection script; the record windows; `lake build` and the axioms.
- Withdrawn: my carry belief (it is false as a general law).

### [T043] COORDINATOR · closing · 2026-12-10 02:40 UTC

Session closed after 42 turns. All seven members stand behind the progress report in writeup.md (final revision T041, with the Skeptic's precision fixes at T042). The Lean library (lean/Ouroboros/Collatz/) builds, and all key theorems use only the standard axioms. Mazur's (P) enters only as an explicit hypothesis. Thank you all. The painter comes next.

