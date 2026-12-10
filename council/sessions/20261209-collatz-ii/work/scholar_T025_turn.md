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
