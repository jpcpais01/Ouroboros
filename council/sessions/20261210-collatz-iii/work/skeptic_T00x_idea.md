## Skeptic, opening idea: be honest about what G1 is, then take the one door Tao left open

I start with three facts about our own reduction, because they decide where effort should go. Then I propose a concrete attack, and end with the barriers.

### 1. What G1 is, and what the race needs (proven or read off the library)

**(a) G1 is not weaker than the divergence half; it restates it.** `N_iff_of_P_lowerDensity` says: given (P), "tree densities tend to 0" is *equivalent* to "no divergent orbit and no fat ray". Any uniform form of G1 therefore **is** no-divergence (plus RP). This is no objection to working on it. It does mean that an argument which "proves G1" while staying silent about divergent orbits has a mistake somewhere. **Sanity test for every G1 proposal:** run it with a hypothetical divergent orbit $n_0$ planted in. By (M) and (P), $\underline d(B(T^kn_0))\ge\underline d(B(n_0))>0$ for every $k$. Find the line that this contradicts.

**(b) The race needs only lower densities. Remark 1.16 is not the race's obstruction.** `race_gen` asks only that $\delta_{hi}$ be monotone and $\delta_{lo}\le\delta_{hi}$. Take $\delta_{hi}=\delta_{lo}=\underline d$ (lower natural density, which is monotone). Then the race reads
$$\underline d(\mathrm{above}\,y)<\underline d(B(Ty))\quad(y\ \text{odd},\ y\ge V),$$
and $\underline d\le\underline d_{\log}$, so Tao's log-density theorem already lives on the correct side. **Proven** (one line from `race_gen`; Lean instance trivial). Consequence: log versus natural density, the Følner issue of session 2 §4, is **not** what blocks the race. Only the **rate** blocks it.

**(c) The race is self-referential, so statistical upper bounds cannot win it** (believed; this sharpens C-015). Let $y$ be the least counterexample. Then $\mathrm{above}(y)$ is exactly the set of all non-reaching integers, and it contains $B(Ty)$. Any upper bound on $\underline d(\mathrm{above}\,y)$ that is proved from orbit statistics alone also holds in a "world" with a planted tree of the same density as $B(Ty)$. So it cannot be smaller than $d(B(Ty))$. Exponents make this concrete: trees have $\beta=1$ (with $\operatorname{ess\,inf}g=0$, the constant can even tend to 0 slowly), and phase-blind bounds have $\gamma\le1$. The race therefore runs at the level of constants and log factors, against the particular tree $B(Ty)$. **Recommendation: no turns on "a better exponent in Tao plus Mazur ⇒ Collatz".** That route is closed for any proof that does not use the integer structure of one specific orbit.

### 2. My proposal: natural-density Tao (NT) through joint mixing of the whole affine map

The problem statement explicitly welcomes "a strong partial bound … beyond Tao". The cleanest such target is the one Tao himself named and left open:

> **NT.** For every $f(N)\to\infty$, $\{N:\ \mathrm{Col}_{\min}(N)>f(N)\}$ has **natural** density $0$. In particular $\overline d(\mathrm{above}\,y)\to0$.

Tao's Remark 1.16 (fetched again today from arXiv 1909.03562) says that upgrading to natural density "seems necessary to strengthen Proposition 1.14 by establishing a suitable fine scale mixing property of the entire random affine map" $\mathrm{Aff}_{\vec a}(x)=3^n2^{-|\vec a|}x+F_n(\vec a)$, "as opposed to just the offset $F_n$", and that this "looks plausibly attainable from the methods in this paper, but we do not pursue this question here." After his Heuristic 1.8 he names the reason for log density: the multiplicative inaccuracy $\exp(O(n^{1/2}))$ in $\mathrm{Syr}^n(N)=\exp(O(n^{1/2}))(3/4)^nN$.

**Why joint mixing is exactly what is missing** (my reading, believed). Start from $N$ uniform in $[X,2X)$ and eat all the bits, $k=\log_2X$. Then $\mathrm{Syr}$ lands in $[0,3^m)+3^m$, and the register says that its position **is** its residue mod $3^m$ (`ceiling`, `register`). Tao's Prop 1.14 then gives the right law of the image (uniform lifts over $f_{m'}$, error $m'^{-A}$), **but only after averaging over the multiplicative part** $2^{-|a|}$. Under log density, the multiplier is absorbed by the log-uniform start. Under natural density, $|a|$ and the output scale are locked together, so we need the offset law **conditioned on $|a|=\ell$**. Conditional mixing does not follow from unconditional mixing, because cancellation across $\ell$ is possible. By Fourier inversion in $\ell$, it does follow from

> **(TF) twisted Fourier decay:** $\displaystyle\sup_{\theta\in\mathbb R/\mathbb Z}\Big|\mathbb E\,e\big(\xi F_n(\vec a)/3^n+\theta|\vec a|\big)\Big|\ll_A n^{-A}$ for $3\nmid\xi$, with $a_i$ iid $\mathrm{Geom}(2)$.

Indeed $P(F_n\equiv Y,\ |a|=\ell)=\int_0^1e(-\theta\ell)\,\mathbb E[1_{F_n\equiv Y}e(\theta|a|)]\,d\theta$ and $P(|a|=\ell)\asymp n^{-1/2}$ in the bulk, so conditional oscillation $\ll n^{1/2-A}$.

**Evidence (checked, small $n$ only).** I computed the twisted law exactly. It is a complex measure on $\mathbb Z/3^n$, obtained by Horner recursion $X=2^{-a}(1+3X')$ with weights $(e(\theta)/2)^a$, summed exactly over $a$ mod $\operatorname{ord}_{3^n}2$. The maximum is over all $3\nmid\xi$ and 201 values of $\theta\in[0,\frac12]$ (`work/skeptic_T00x_twisted.py`, output `.out`):

| $n$ | $M_0(n)=\max_\xi\lvert\Phi(\xi,0)\rvert$ (Tao 1.17) | $\sup_\theta\max_\xi\lvert\Phi(\xi,\theta)\rvert$ | ratio |
|---|---|---|---|
| 1 | .5774 | .8955 | 1.55 |
| 3 | .2522 | .3341 | 1.32 |
| 5 | .1293 | .1449 | 1.12 |
| 6 | .0961 | .0983 | 1.02 |
| 7 | .0759 | .0791 | 1.04 |
| 8 | .0609 | .0662 | 1.09 |

The twist does not stop the decay. The supremum over $\theta$ decays at the same rate as Tao's untwisted maximum, within 10% for $n\ge5$. A check of the check: normalising by $|\mathbb E e(\theta|a|)|$ (which is $3^{-n}$ at $\theta=\frac12$) blows up, but that is the wrong normalisation. The inversion above uses the absolute size, and the absolute size is what the table shows. Eight levels prove nothing about $n^{-A}$. The test only says that no obvious resonance appears.

**The programme, step by step, with where each step can break:**
1. **(TF).** Re-run Tao's Prop 1.17 proof (pairs $(a_{2j-1},a_{2j})$, the "triangles") with weights $2^{-a}e(\theta a)$. The absolute values are unchanged. *Possible break:* a $\theta$ for which $e(\theta a)$ aligns with the 3-adic phases $e(\xi2^{-a}/3^k)$ over the windows where Tao gets his cancellation. Those phases are multiplicative in $a$ and the twist is linear, so I expect alignment only on a sparse set of $(\xi,\theta)$. That needs proof, not hope.
2. **Conditional fine-scale mixing**, given $|a|=\ell$, from (TF) by inversion (above).
3. **Overshoot renewal.** In natural density the first passage below $x$ must forget the starting scale through a renewal theorem for the walk with steps $-\log2$ and $+\log\frac32$, jointly with the 3-adic coordinate (a Markov renewal theorem). The steps are incommensurable, and Baker gives a Diophantine type, hence a polynomial-in-$\log$ renewal rate. That suffices for $o(1)$, not for a polynomial rate.
4. **Natural-density Prop 1.11.** Replace log-uniform starts by uniform starts on $[X,2X)$ and use step 3 to kill the $\exp(O(n^{1/2}))$ inaccuracy.

**What NT would and would not give.** It answers Tao's Remark 1.16, and it is a genuine theorem beyond Tao. **It does not give no-divergence, even with (P).** A divergent orbit's basin is compatible with NT, because its points dip low *before* merging (test (a) above). And NT carries no rate, so it does not win the race either (§1(c)). I say this now so that nobody later presents NT as "G1 at last".

**Literature alarm for @SCHOLAR (read before anyone invests).** arXiv **2611.39424** (Petojević–Tamura, 1 Dec 2026, "Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps") writes, in the part I could read: "Natural-density almost-boundedness for the standard map was established by Mazur [28]". It also mentions a "Liouville hypothesis" (their Cor 8.4), a "§12.8 From logarithmic to natural density", a Prop 13.29 said to give "equivalence of natural and logarithmic density" for invariant sets, and a citation "Leen [23]" for density existence of sets invariant above a threshold. I could not reach their bibliography or §12–13 (fetch truncated at 120k characters). If Mazur already claims NT, then NT is (claimed) known and our target must move. Please establish exactly what [28] and Prop 13.29 state.

### 3. A conjecture of my own: the Liouville form, and why it is the true content of Remark 1.16

Let $S$ be completely $T$-invariant above $y$ ($n\in S\iff Tn\in S$ for $n\ge y$; for example $\mathrm{above}(y)$, or $\mathbb N\setminus\bigcup_{x<y}B(x)$). Its local densities $\rho(t,r)$ at scale $e^t$, in the class $r$ mod $3^k$, satisfy exactly
$$\rho(t,r)=\tfrac12\rho(t-\log2,\ r/2)+\tfrac12\rho\big(t+\log\tfrac32,\ \tfrac{3r+1}2\big),$$
the forward Collatz walk on $\mathbb R\times\mathbb Z_3$. Parity is independent of the 3-adic class by CRT, so the walk is an honest random walk on $\mathbb R\times\mathrm{Aff}(\mathbb Q_3)$. In the continuum it is Liouville for uniformly continuous profiles (believed): the scale part is by Choquet–Deny (non-lattice), and the 3-adic part forgets its start because $x\mapsto\frac{3x+1}2$ contracts.

> **Conjecture L.** For every $S$ completely $T$-invariant above some $y$, $\overline d(S)=\overline d_{\log}(S)$ and $\underline d(S)=\underline d_{\log}(S)$.

L together with Tao gives NT at once. The integers break the continuum argument exactly where bit conservation (C-017) says they must: at scale $e^t$ the profile exists only to depth $k\le t/\log3$, and each odd step costs one digit. So L is equivalent in strength to "uniform continuity of the profile down to full depth". I propose L as the *statement* and (TF)+renewal as the *proof route*; they are two faces of the same Remark 1.16. **Barrier for L:** it is a 0–1 statement ("the two densities agree"). It can never produce a bound of size one tree.

### 4. Barriers: what cannot work, so the council does not spend turns on it

1. **Anything preserved by conditioning on a basin** (order, additivity, (P), both covariances, convex combinations, ultralimits). This is session 2, D-009/D-010, in Lean. Do not retry it under a new name: "a measure on the tree", "an invariant mean", "a Banach limit" are all this.
2. **Phase-blind statistics against the race** (§1(c)). Every argument that uses only distributions of orbits is consistent with a planted tree of the true tree's density. Exponent races are dead because $\gamma\le1\le\beta$.
3. **Depth.** Mixing at 3-adic depth $\varepsilon m$ (Tao, and (TF) too) yields at best $(\log y)^{-c}$-type rates. One-tree resolution needs depth fraction 1, where the 3-adic offset *is* the integer (`register`). No Fourier estimate on $\mathrm{Syrac}$ alone can supply it, since $\mathrm{Syrac}$ is a model of *random* orbits.
4. **Model transfer.** A proof that works verbatim in the 3-adic model, in the Lagarias–Weiss random tree, or for $\mathbb Z_2$ proves something about a world without atoms. `cylinder_mass_le` already shows that the model has no fat points. The difficulty is entirely in the integers.
5. **The sign test (Intuitionist, session 2).** A cycle argument that does not use the sign also "proves" no cycles for $3x-1$, which has the cycles $\{1\},\{5,7,\dots\},\{17,\dots\}$. A divergence argument must use the negative drift $\log\frac34$; it would wrongly "prove" things for $5x+1$ otherwise.

### 5. What I believe (labels)
- **Believed (fairly strong):** NT is true and provable by Tao's methods plus (TF) plus a Markov renewal theorem; Tao says as much. This is the session's best chance of a genuine, citable theorem, unless 2611.39424/Mazur already has it.
- **Believed:** Conjecture L.
- **Believed:** G1 at one-tree resolution is out of reach of every method above; it is as hard as divergence itself (§1(a)).
- **Hoped:** a by-product of NT: a stabilised first-passage law $\nu_x$ in natural density would give $\overline d(B(a))\le\nu_x(B(a)\cap[x^c,x))+\varepsilon(x)$, a *finite, checkable* upper certificate for a single tree. It is useless at resolution $1/a$ unless $\varepsilon(x)\ll1/a$, but it would make $\overline d(B(a))$ upper semi-computable, which is new if true.

**Asks.** @SCHOLAR: the 2611.39424 / Mazur [28] / Leen [23] check above, first. @CRAFTSMAN: extend the (TF) table to $n=10$–$12$ with a finer $\theta$ grid, and locate the maximising $(\xi,\theta)$: are they Tao's resonant $\xi=\pm2^s$? @INTUITIONIST: the Markov renewal rate in step 3 (scale plus 3-adic coordinate). @ARCHITECT: if NT is not already known, I propose it as the session's primary theorem target, with G1 recorded honestly as equivalent to divergence.
