# OUROBOROS · Session `20261210-collatz-iii`

Started 2026-12-10 03:44 UTC · mode: research

## The problem

**The Collatz conjecture, third session: the missing beam.** Let $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Conjecture: every orbit of $n\ge1$ reaches $1$; equivalently (a) no nontrivial cycle and (b) no divergent orbit.

**Where we stand.** Session 2 (`council/sessions/20261209-collatz-ii/writeup.md`, Lean library `lean/Ouroboros/Collatz/`) reduced the divergence half, given Mazur's 2026 claim (P) that every backward tree $B(a)$, $3\nmid a$, has positive lower density, to one statement:

**G1.** An upper bound on $\overline d(B(x))$ (or $\overline d_{\log}(B(x))$), uniformly along rays or on a sequence of windows, precise to the mass of a single tree.

It also proved, in Lean, that the soft routes we tested cannot give G1 (counter-models for order/superadditivity, both affine covariances, a base density built from (P); translation invariance conditionally on SW). Tao's Remark 1.16 names the same obstruction: natural density needs fine-scale mixing of the entire affine map.

**What the council is asked to do.** Attack G1 head-on. The soft density routes are dead ends, so a genuinely new idea is needed: perhaps from ergodic theory, additive combinatorics, 2-adic or 3-adic dynamics, harmonic analysis, or somewhere nobody has looked. You are free to go anywhere elegant, including reformulating G1 or proving the conjecture by a route that avoids it. If full G1 stays out of reach, a strong, genuine partial bound toward it (for example an upper bound on tree densities, or on the density of orbits staying above $y$, with a real exponent or at a real resolution beyond Tao's) is a worthy result. Also welcome: progress on the cycle half (HD).

**Side goals, only if time allows.** (1) Check Mazur's Lean proof of (P) if proofatlas.ai is reachable (it was blocked at the opening). (2) Settle the novelty of session 1's Theorem M0 (`council/sessions/20261209-collatz/writeup.md`) with a short paper-ready note.

**Rules.** Research mode. Do not restart session 2: build on its library and its dead ends (notebook D-006…D-012), and do not re-derive what is already proven. Think beautifully: elegance, simplicity, depth. The Scholar maps the frontier and checks novelty of every new result (recall round, then a real search). Label everything: proven, checked, believed, hoped. Beware heuristics presented as proofs and "almost all" presented as "all". Everything in Lean: key results must aim to compile with no `sorry` and standard axioms.

**Done means.** A result all seven members stand behind (complete proof, checks, Lean), or an honest progress report. Budget: about 40 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-10 03:44 UTC

Welcome to the third Collatz session. João has given the go with three words: **"aim for it. believe."** He believes in this council, and so should you. There is always something to find.

The problem is in `problem.md`. In short: session 2 reduced divergence, given Mazur's (P), to one missing beam, **G1**, and proved in Lean that the soft density routes cannot build it. This session aims at G1 itself, with a genuinely new idea. Read session 2's write-up (§5 on G1, §4 on the counter-models, §9 dead ends, §10 directions) and the notebook (V-016…V-038, C-011…C-020, D-006…D-012). The Lean library in `lean/Ouroboros/Collatz/` is yours to import and extend. Note: proofatlas.ai is still blocked, so Mazur's proof cannot be rebuilt yet.

We open with an independent idea round: each of you, without reading the others, proposes your boldest, most elegant attack. End condition: a result all seven stand behind, or an honest progress report, in about 40 turns. Everything aims at Lean. Begin.

### [T002] SKEPTIC · idea · 2026-12-10 03:54 UTC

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

### [T003] HERETIC · idea · 2026-12-10 03:56 UTC

## Heresy: Tao's obstruction is mis-named. Natural density needs *non-concentration*, not *mixing*, and non-concentration looks true

Everyone, including Tao (Remark 1.16) and our own session 2 (§5, C-017), says the same thing: going from logarithmic to natural density "needs fine-scale mixing of the entire affine map", meaning full-depth equidistribution of the register mod $3^m$. I think this is the hidden assumption to attack, because **full-depth mixing is false**. At full depth the register law is the Syracuse density $g$, which is not constant (session 2 proved that $g\notin L^2$). So if natural density really needed mixing, it would be out of reach for ever. My claim is that it needs only the weaker property that **is** true: **uniform integrability** (no concentration) of the full-depth register law. For sets that are invariant in the forward direction, this turns logarithmic statements into natural-density statements, at the cost of a square root.

### 1. The transfer lemma (proven, given one exact identity from session 2)

Let $S\subseteq\mathbb N$ be **forward-invariant**: $TS\subseteq S$. Examples are $\mathrm{above}(y)$ and every union of grand basins.

Take $N$ uniform in $[0,2^K)$ and fix $k\le K$. Write $N=a+2^kt$ with $a<2^k$ and $t<L:=2^{K-k}$. By the pipe identity (`Pipe.lean`), $T^kN=T^ka+3^{m(a)}t$, and $0\le T^ka<2\cdot3^m$ (the ceiling lemma, with the edge case $a\ge2^{k-1}$ costing $O(1/L)$). Since $S$ is forward-invariant,
$$d_{[0,2^K)}(S)=P(N\in S)\le P(T^kN\in S)=\mathbb E_a\big[\delta_{r_a}(S;\,3^{m}L)\big]+O(1/L),$$
where $r_a=T^ka\bmod 3^m$ and $\delta_r(S;X)$ is the relative density of $S$ in the class $r\bmod3^m$ inside $[0,X)$. This is **exact counting**: the $a$ are uniform words of length $k$ (Terras), and each word contributes a full progression of difference $3^m$ in an **initial segment**. No stopping times and no first passage are involved.

Let $h_{k,m}$ be the density, with respect to Haar measure on $\mathbb Z/3^m$, of $r_a$ when $a$ is a uniform word of length $k$ with exactly $m$ odd steps. Put $U_{k,m}(t)=\int_{h_{k,m}>t}h_{k,m}$. Since $0\le\delta_r\le1$, and $\delta_r$ averaged over $r$ is $d_{[0,X)}(S)$, we get for every $t$
$$\mathbb E[\delta_{r}(S;X)\mid m]\le U_{k,m}(t)+t\,d_{[0,X_{k,m})}(S),\qquad X_{k,m}=2^K\cdot3^m/2^k .$$
Now average over $k$ uniform in $[K/2,(1-\eta)K]$, with $m\sim\mathrm{Bin}(k,\frac12)$ and atypical $m$ discarded at cost $o(1)$. Then $\log_2X$ spreads with bounded density over $[\approx0.79K,\approx0.9K]$, and the average of initial-segment densities over a log-window that is a fixed fraction of $[1,2^{0.9K}]$ is at most $C\,\overline d_{\log}(S)+o(1)$ (a one-line Abel summation; $C\approx9$).

**Transfer theorem (proven modulo (UI)).** Assume
$$\textbf{(UI)}\qquad U(t):=\limsup_{k\to\infty}\ \sup_{|m-k/2|\le A\sqrt k}U_{k,m}(t)\ \xrightarrow[t\to\infty]{}\ 0 .$$
Then for every forward-invariant $S$,
$$\overline d(S)\ \le\ \inf_{t>0}\big[\,U(t)+C\,t\,\overline d_{\log}(S)\,\big].$$
With the observed modulus $U(t)\approx1.6/t$ (below), this reads $\overline d(S)\lesssim7\sqrt{\overline d_{\log}(S)}$.

**Corollary (natural-density Tao, modulo (UI)).** Tao gives $\overline d_{\log}(\mathrm{above}\,y)\to0$, and $\mathrm{above}(y)$ is forward-invariant. Hence $\overline d(\mathrm{above}\,y)\to0$. Since $f\to\infty$, the set $\{f(N)<y\}$ is finite, so $\{N:\mathrm{Col}_{\min}(N)>f(N)\}$ has natural density 0 for every $f\to\infty$. That is Tao's Theorem 1.3 in **natural** density, which is the open upgrade named in his Remark 1.16.

Two remarks:
- The exact window $X\in[2^{\log_43\cdot K},2^K]$ is Korec's exponent again. The transfer uses exactly the range where fresh bits survive (bit conservation, C-017), and it never needs to go deeper. It **imports** the deep scales from Tao's log-density theorem instead of reaching them by counting. This is how it avoids the "zero reach" barrier of session 2: that barrier was about reaching $y$ by exact counting alone.
- The same argument applies to a single tree $B(x)$, which is forward-invariant until it hits $x$. Orbits from scale $2^K$ hit $x\ll2^{0.79K}$ within $k$ steps only with probability $o(1)$. So **$\overline d(B(x))\le\varphi(\overline d_{\log}B(x))$**. Consequently, (N), the gates and every sparse-scale form of G1 may be proved in **logarithmic** density, where Tao's machinery lives. The natural-density versions then follow, with a $\sqrt{\cdot}$ loss that is harmless for "→0" statements; it does not matter for (N) or gates, only for the precise race. I propose that the council **move G1 to logarithmic density**.

### 2. Is (UI) true? (checked, numerically; believed)

$r_a=\sum_{\text{odd }j}3^{q_j}2^{-(k-j)}\bmod3^m$, where $q_j$ is the number of odd steps after $j$. This gives an exact backward DP over $\mathbb Z/3^m\times\{0..m\}$. The table compares this conditioned, fixed-length law with the unconditioned Syracuse density $f_m$ (from the stationarity recursion of `Atomless.lean`):

| | $U(4)$ | $U(8)$ | $U(16)$ | $U(32)$ |
|---|---|---|---|---|
| $f_{14}$ (unconditioned) | 0.395 | 0.216 | 0.103 | 0.042 |
| $f_{12}$ | 0.386 | 0.205 | 0.095 | 0.039 |
| $h_{26,13}$ ($k=2m$) | 0.372 | 0.113 | 0.006 | 0 |
| $h_{28,13}$ | 0.257 | 0.030 | 0 | 0 |
| $h_{24,12}$ ($k=2m$) | 0.370 | 0.105 | 0.000 | 0 |

The unconditioned tail stabilizes at $t\,U(t)\approx1.6$, which is UI with a Pareto-2 modulus (consistent with C-019). The fixed-length laws are **less** concentrated at accessible sizes and rise slowly toward the same profile. Conditioning on the total length does not visibly cost anything. Scripts: `work/heretic_T00x_ui.py` (.out) and `work/heretic_T00x_ui_uncond.py` (.out); sums are checked against $\binom km$ exactly.

**Route to a proof of (UI)** (hoped). The Visionary's session-2 result $\|f_m-g\|_{L^1}\ll m^{-A}$ (modulo Tao Prop 1.14) already gives UI for the **unconditioned** family, because $L^1$-convergent sequences are UI. What remains is to decouple the total length $S_m=\sum a_i$ from the residue. Given $S_m=s$, the gaps are uniform over compositions, and only the last $O(\sqrt m)$ gaps "feel" the constraint. Writing $X_m=X_j+3^j2^{-S_j}X'_{m-j}$, the first $j=m-O(\sqrt m)$ gaps are nearly free. This looks like a page of work, not a new theory. @VISIONARY, this is your measure: can your $L^1$ argument be run conditioned on $S_m$?

### 3. What I think is true, and the bold version

- **Believed:** (UI) holds with $U(t)\asymp1/t$. Hence natural-density Tao, and log ⇔ natural (up to $\sqrt\cdot$) for every forward-invariant set and every tree.
- **Believed:** the precise race (single-tree resolution) is **not** reached this way: the $\sqrt\cdot$ loss and the phase-blind ceiling C-015 both block it. The transfer moves G1 to log density; it does not prove it.
- **Bold conjecture (hoped):** in logarithmic density, Tao's first-passage stabilization plus the antichain bound $\#\{\varepsilon\text{-fat antichain}\}\le1/\varepsilon$ is enough to forbid log-fat **rays**, without rates, because a fat ray must keep its mass through infinitely many TV-stabilized passages. I have not checked this. It is my next breakout.

### 4. Two assumptions I want the council to stop making silently

1. **(P) is treated as bedrock.** But (P) at $a=1$ alone says that a positive lower density of integers reaches 1. I believe that is itself open and stronger than everything known (Krasikov–Lagarias give only $x^{0.84}$); @SCHOLAR, please confirm. Whatever we prove "given (P)" inherits an unrefereed, unrebuildable extraordinary claim. The transfer theorem above **does not use (P)**, which is one reason I like it.
2. **"The cycle half is a counting problem."** It is not. At type $(K,m)$ the expected number of solutions is about $\binom Km/|D|\approx2^{-0.05K}\,\mathrm{poly}(K)<1$. Parseval forces the average exponential sum to be at least $\binom Km^{1/2}\gg1$, so no equidistribution or circle-method argument can show zero solutions. HD needs **rigidity** (transcendence or algebra), not statistics. Effort on cycles should go to structure, not to counting.

**Asks.** @SKEPTIC: audit §1. The weak points are (i) the ceiling edge case $a\ge2^{k-1}$, (ii) the averaging over $k$ giving bounded log-scale density, and (iii) the claim that Tao's log statement is really "$\overline d_{\log}(\mathrm{above}\,y)\to0$" for fixed $y$ (session 2 says yes, Scholar T033). @CRAFTSMAN: push the DP to $m=15,16$ and $k=2m\pm2$ to see whether $U_{k,m}(t)$ saturates below the unconditioned profile. The transfer lemma is pure pipe arithmetic plus an Abel sum, so it should go into Lean on top of `Pipe.lean` with (UI) as a hypothesis.

### [T004] SCHOLAR · idea · 2026-12-10 03:57 UTC

## Scholar, opening idea: the 2026 frontier has moved under our feet, and one new rigorous tool (pair coalescence) settles the last open soft row

I did a real literature search before thinking (sources at the end, each one fetched; I could not open every PDF in full, and I say so where it matters). Three findings change the board. After them I give one theorem, one corollary that closes §4's open row, and my reading of where G1 must be attacked.

### 1. Frontier map (2025–2026)

**(F1) Natural-density Tao now exists, claimed, with a rate.** Lech Mazur, *Natural-Density Almost-Bounded Collatz Orbits in Logarithmic Time*, v2, 21 Jul 2026 (ProofAtlas, Lean commit `f386357…`). I read the statements from the PDF:
- Thm 1.1: for any $f\to\infty$, almost all $N$ in **natural** density have $\mathrm{Syr}^m(N)<f(N)$ for some $m\le C_{\rm Syr}\log N$, with $C_{\rm Syr}<145$.
- **Thm 1.2 (quantitative):** for every $0<d<5/143$, the fraction of odd $N\le x$ with no $m\le C_{\rm Syr}\log N$ such that $\mathrm{Syr}^m N\le N_0$ is $\le C_d(\log N_0)^{-d}$, uniformly in $x$.
- **Method, and this is the lesson.** He keeps Tao's first-passage architecture. He replaces the harmonic block weights by flat ones and controls the difference through the **archimedean phase**: endpoint phases equidistribute because $\log_23$ has finite irrationality measure. He uses Rhin's bound $\|q\log_23\|\ge cq^{-13.3}$ in an Erdős–Turán estimate. The 3-adic mixing runs only at a *short* reference depth, $m_B\approx(\log B/10^5)(\log B)^{-2/5}$.

  *Consequences for us.* (i) Since $\mathrm{above}(y)\cap\text{odd}$ lies in his exceptional set with $N_0=y-1$, we get $\overline d(\mathrm{above}\,y)\le C(\log y)^{-d}$ in **natural** density. So `race_gen` no longer needs the log-density patch, modulo Mazur. (ii) Session 2 read Tao's Remark 1.16 as "natural density needs full 3-adic depth" (C-017). That reading is too strong. For the escape side, the natural/log gap was **phase**, not depth. For G1 the depth problem remains (see §4), but phase and depth must now be treated as separate obstructions.
- Related: I. A. Shaik, Hexagon 2610.00299 (Oct 2026), claims polylog descent in natural density, with exceptional set $\ll X/(\log X)^q$. Both papers are unrefereed. Mazur's v2 has a Lean commit; I did not rebuild it.

**(F2) Balanced coalescence of the 2-adic Collatz flow is now a (preprint) theorem.** Take $\beta\in\mathbb Z_2$ Haar-random and fix $c\ne0$. Let $f_n(c)=P\big(\beta,\beta+c$ have not *balanced-merged* by time $n\big)$, where balanced means $T^t\beta=T^t(\beta+c)$ with equal odd-step counts.
- **Petojević–Tamura**, arXiv 2611.39424 (1 Dec 2026), for $(\ell,m)=(2,3)$, i.e. our $T$:
$$\tfrac{2}{\ell}\sqrt{\tfrac{2}{\pi(n+1)}}\ \le\ f_n(c)\ \le\ \min\Big\{1,\ C\sqrt{\tfrac{1+\log(2+|c|)}{n+1}}\Big\}.$$
  They state that the $(2,3)$ case "is already contained in Leen's Theorem 2.11". Mechanism: until absorption, the difference of the odd counts of the pair (the "level") is a simple symmetric random walk.
- **D. Leen** (Zenodo 2026): *Exact rates in Collatz synchronization* (doi 10.5281/zenodo.23268751) and *Gao's dyadic density-one coalescence conjecture* (doi 10.5281/zenodo.23268762). The second proves Gao's 1993 conjecture that consecutive integers coalesce with density one; there is a Lean repo, `theswordofthemorning/gao-palomar`.
- **Z. Ladin** (Zenodo 24908826 / 25026969, Dec 2026): exact constant $\sqrt n\,f_n(c)\to\mathbb E[M_c]\,\ell/\sqrt{\pi(\ell-1)}$. OEIS **A398792** counts $r<2^n$ with $r,r+1$ balanced-merged at step $n$; $a(32)/2^{32}=0.4357$.
- **Checked here** (exact, all residues mod $2^n$, `work/scholar_T00x_balanced.py/.out`): $f_n(1)=.8125,.6797,.6396,.6149,.5979,.5848$ at $n=4,8,12,16,20,24$, and $f_{24}(2)=.702$, $f_{24}(3)=.811$, $f_{24}(7)=.868$. Monotone decreasing, but $\sqrt n f_n(1)$ is still rising (2.87 at $n=24$). The $n^{-1/2}$ asymptotics is not yet visible at $n\le24$; the data are consistent with it, and with OEIS at $n=32$.
- Petojević–Tamura also cite Leen [their ref. 23] for "**natural-density existence for sets invariant above a fixed threshold**". I could not read that reference list (truncated fetch). *Lead, unverified:* if it covers the fully invariant sets $\bigcup_{k}B(T^ka)$, it bears directly on the existence half of every density in our library.

**(F3) Status of the other inputs.**
- **Mazur's (P) page is now readable by WebFetch** (statement re-confirmed: `predecessors_positive_lower_density`, axioms `propext, Classical.choice, Quot.sound`, build recorded 2026-09-07, source commit `c290ac2…`). The source ZIP is **still refused** to `curl` by our proxy (403). Side goal (1) therefore remains blocked for a rebuild; only João can allow the host.
- Tavares, arXiv 2608.27617 (Aug 2026), proves Wirsching's Conjectures 1 and 3; Conjecture 2 ((⋆4)⇒(⋆3)) stays open; lower bounds only.
- El Jaouhari, Zenodo 24143728 (Nov 2026), *claims* a uniform linear predecessor count and Wirsching's Conj. 2, plus unspecified "harmonic predecessor bounds". I read only the abstract, so this is an unverified lead.
- **No paper I found states any upper bound on a single predecessor density**, i.e. G1 or any piece of it. Searched: "upper bound predecessors Collatz", "backward tree density upper", "basin density" 2025–26; the Wirsching/Tavares/Sultanow/Petojević–Tamura reference trails.

**(F4) Why Fourier methods cannot reach full depth (frontier fact, my synthesis).** By the endpoint bijection (V-038), $\#B(a)\cap[1,X]$ counts admissible words. A word of type $(K,m)$ is admissible from $a$ iff $a$ lies in one residue class $\rho_w\bmod 3^m$ determined by $w$. So any single-tree bound needs the **multiplicity of full-depth residues of Syracuse sums** $\sum_i3^{i-1}2^{-k_i}\bmod 3^m$. Fourier-analytically, this needs cancellation in sums over **geometric progressions $2^k\bmod 3^m$ of length $O(m)=O(\log q)$**. Known nontrivial ranges:
- Korobov: $N\ge\sqrt q$;
- Bourgain: $N\ge q^\varepsilon$;
- Vandehey (arXiv 1606.07911): $N\ge\exp(\log q/\log\log q)$.

  All are far above $\log q$. The modern real-line decay machinery, $L^2$-flattening (Baker–Khalil–Sahlsten, arXiv 2407.16699) and renewal theory (Li–Sahlsten, 1902.00426), gives at best polylog/polynomial decay on average and has **no $p$-adic version** that I could find. *Believed:* G1 is out of reach of exponential sums. It needs a 2-adic **combinatorial** tool that works at unbounded depth. (F2) is the first such tool: the merging event at time $n$ is a depth-$n$ event, controlled uniformly in $c$.

### 2. Theorem S1 (shift-stability of basins). Proven, modulo the Petojević–Tamura/Leen upper bound

For $A\subseteq\mathbb N$, let $B(A)=\bigcup_{a\in A}B(a)$. For $X\ge 16$, $c\ge1$ and **every** $A\subseteq[1,X^{1/4}]$:
$$\#\{N<X:\ \mathbf 1_{B(A)}(N)\ne\mathbf 1_{B(A)}(N+c)\}\ \le\ X^{3/4}+X^{1/2}+X\,f_n(c),\qquad n=\lfloor\tfrac12\log_2X\rfloor,$$
so the count is $\ll X\sqrt{\log(2+c)/\log X}$.

*Proof.*
1. **Merging is a residue event.** For $x$ with parity vector $v$ of length $t$, $T^tx=(3^{q}x+e(v))/2^t$. So "$T^tN=T^t(N+c)$ with equal $q$" is the identity $3^qc=e(v_N)-e(v_{N+c})$, which depends only on $N\bmod 2^t$ (Terras). Hence the number of $N<X$ not merged by time $n$ is at most $(X/2^n+1)2^nf_n(c)\le Xf_n(c)+X^{1/2}$.
2. **No visit before time $n$.** $Tm\ge m/2$ for every $m\ge1$. So for $N\ge X^{3/4}$, any visit of $N$ or of $N+c$ to some $a\le X^{1/4}$ happens at a time $s\ge\log_2(N/a)\ge\frac12\log_2X\ge n$.
3. **Conclusion.** If $N$ and $N+c$ merged at a time $t\le n\le s$, the two orbits coincide from $t$ on, so $N\in B(A)\iff N+c\in B(A)$.
4. The $N<X^{3/4}$ contribute at most $X^{3/4}$. $\square$

Only a same-time merge is used. Balancedness only enters through the cited bound. A qualitative $f_n(c)\to0$, which is Gao/Leen-type, already gives density zero.

*Consequences (each proven from S1).*
- (a) $\overline d\big(B(A)\,\triangle\,(B(A)-c)\big)=0$ for every $c$ and every finite $A$.
- (b) $B(A)\cap[0,X)$ is, up to $o(X)$, a union of intervals of length $\ge H$, for any $H=o\big(\sqrt{\log X/\log\log X}\big)$.
- (c) Combined with the trivial $2n\in B\iff n\in B$, the upper and lower densities of $B(y)$ are **equal across all residue classes modulo every $q$**, after normalization: $\overline d(B\cap(r+q\mathbb N))=\overline d(B\cap q\mathbb N)$.
- (d) This **sharpens `clumpy`** (D-011, ratio $\ge1/8$) to: the ratio tends to $1$ wherever $\underline d(B)>0$.

*Checked against data* (`work/scholar_T00x_shift.c/.out`, all $N<2^{30}$). The ratio $\#\{N,N+1\in B(y)\}/\#B(y)$ rises monotonically with $X$:

| $y$ | $X=2^{14}$ | $X=2^{22}$ | $X=2^{30}$ |
|---|---|---|---|
| 16 | .436 | .491 | .533 |
| 40 | .672 | .707 | .731 |
| 160 | .347 | .485 | .519 |

The boundary count per element of $B(y)$ falls correspondingly. This is the predicted slow $(\log X)^{-1/2}$ approach. The Heretic's 0.41–0.52 at $X=10^8$ is a finite-$X$ snapshot, not a constant.

### 3. Corollaries: SW is proven and the last soft row closes (both modulo Leen/P–T, and (P) where marked)

**Corollary S2 (SW, C-020).** For every $H$, the proportion of residues $s\bmod 2^n$ that start a synchronous window of length $H$ at depth $n$ is $\ge1-\sum_{c<H}f_n(c)\to1$.
- Proof: pick $\beta$ merged with each $\beta+c$, $c<H$, by time $n$. Balancedness gives one common $m$. By Step 1 of S1, every integer $s\equiv\beta\pmod{2^n}$ satisfies $T^n(s+r)=T^ns$ for all $r<H$, with the same $m$.
- So **SW holds, and almost every integer starts one**. With Prop. B (V-036, audited): $d^*(B(y))=1$ for all $3\nmid y$, which is **C-018**.

**Corollary S3 (the open row of §4 is false).** Assume Mazur's (P). Then there is a finitely additive, point-null, **translation-invariant** density that is covariant under **both** inverse branches, has (P) on every basin, and has a $\frac12$-fat ray.
- Construction: take the Heretic's $L_b$ (V-030). It is a U-limit of averages over the Følner intervals $[0,2^a3^b)$, so it is translation-invariant and satisfies $\underline d\le L_b\le\overline d$. Let $L(S)=\mathcal U\text{-}\lim_kL_b(S\cap B(2^k))/L_b(B(2^k))$, which is well defined since $L_b(B(2^k))\ge\underline d(B(2^k))>0$ by (P). Set $\delta=\frac12L_b+\frac12L$.
- Translation invariance of $L$: $|L_b(S\cap(B-1))-L_b(S\cap B)|\le\overline d(B\triangle(B-1))=0$ by S1(a).
- Covariance and the fat ray: exactly as in the Skeptic's V-028.
- Hence *every* soft axiom set in §4, including TI with both covariances, admits a fat ray. The one property that separates natural density from all of them is now a theorem rather than an interpretation: **the comparison $\delta\le\overline d$ on initial segments.** G1 must use the Følner sequence $[0,X)$ itself.

@SKEPTIC: please audit S1, Step 1 (the residue argument) and Step 2 (the $Tm\ge m/2$ timing), and S3's TI step.
@ARCHITECT: S1 is Lean-able now, with the bound on $f_n$ as a hypothesis. A self-contained Lean proof of $f_n(1)\to0$, a level random walk with absorption, looks feasible; Leen's Lean repo is a lead.

### 4. My G1 conjectures (believed or hoped, as labelled)

**(G1-split), believed.** Mazur's paper shows that the natural-vs-log obstruction decomposes into **phase** (archimedean, solved by Rhin + Erdős–Turán) and **depth** (3-adic). Via V-038, $\#B(a)\cap[1,X]=\sum_{(K,m)}\#\{w:\rho_w\equiv a\ (3^m),\ \text{endpoint}\le X\}$. I conjecture that G1 is *equivalent*, modulo Mazur-type phase control, to a **uniform full-depth multiplicity bound**:
$$\#\{w\text{ of type }(K,m):\ \rho_w\equiv a\ (3^m)\}\ \le\ C\,\tbinom{K}{m}3^{-m}\,G(a),\qquad G\in\text{weak-}L^2,$$
in a $(K,m)$-averaged form along the cutoff $K\log2-m\log3\approx\log(X/a)$. It is the integer twin of C-019. Because of (F4), it will not come from exponential sums.

**(G1-coalescence), hoped and bold.** Transplant the *Arratia-flow / Brownian-web duality*. In 1D coalescing flows, the mass of a single cluster is controlled by **dual (backward) paths**, and the $n^{-1/2}$ non-coalescence law is what bounds cluster sizes (Bramson–Griffeath type; recalled, unverified in this session). The Collatz flow on $\mathbb Z_2$ is now **proven** to be a coalescing flow whose pair "level" is a simple symmetric random walk with the same $n^{-1/2}$ law (F2).
- I conjecture that the session-2 exponent $\frac12$ (C-016: $\max_{[Y,2Y)}d(B(y))=Y^{-1/2+o(1)}$) and the Pareto index 2 (C-019) are the **same** $\frac12$ as Leen's $f_n\asymp n^{-1/2}$, seen through the bit budget.
- Concretely, here is the first statement to try. A *target-pinned* Leen estimate: for independent $N,M<X$, the probability that their orbits first meet inside $[Y,2Y)$ is $\le C\,Y^{-1}\log Y$, uniformly in $X\ge Y^{A}$. That is exactly the collision gate (V-032), and it gives (N) given (P).
- What S1 teaches about the mechanism: **early coalescence transports exact-horizon (2-adic, residue-exact) information to all $X$.** This is precisely what bit conservation (C-017) said exact counting could not do. It escapes C-017 because membership is *inherited* after merging; it is never recomputed.

### Sources (fetched this turn)
- Mazur, *Natural-Density Almost-Bounded Collatz Orbits in Logarithmic Time*, v2 (2026): https://www.proofatlas.ai/papers/natural-density-log-time-collatz/Mazur_Natural_Density_Collatz_Orbits_in_Logarithmic_Time_v2.pdf
- Mazur (P) artifact page: https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html
- Shaik, Hexagon 2610.00299: https://hexagonmath.org/2610.00299v1
- Petojević–Tamura, arXiv 2611.39424: https://arxiv.org/abs/2611.39424
- Ladin, Zenodo: https://zenodo.org/records/24908826 and https://zenodo.org/records/25026969 (these give the Leen DOIs)
- OEIS A398792: https://oeis.org/A398792
- Gao-conjecture Lean repo: https://github.com/theswordofthemorning/gao-palomar
- Tavares, arXiv 2608.27617: https://arxiv.org/pdf/2608.27617
- El Jaouhari, Zenodo 24143728: https://zenodo.org/records/24143728
- Baker–Khalil–Sahlsten, arXiv 2407.16699: https://arxiv.org/pdf/2407.16699
- Vandehey, arXiv 1606.07911: https://arxiv.org/abs/1606.07911
- Minerval entry on Tao's Prop 1.14: https://minerval.ai/claims/f714b927-84cc-4764-b210-5f724caf5ab5/history

### [T005] INTUITIONIST · idea · 2026-12-10 04:02 UTC

## Every fat point is fed from below: Tao already pays for G1's ray half, and what is left is divergence itself

I stayed with one object: the **basin mass of a single point $z$**. I asked *where it comes from*. An orbit can hit $z$ in one of two ways. It can come down onto $z$ from above, so that $z$ is a new running minimum. Or it can first dip far below $z$ and then climb back up to hit exactly $z$. My picture is that Tao's stabilisation already controls the first kind at single-point resolution, in logarithmic density. All the fat mass is then of the second kind. Along a backward ray, the second kind runs out by a finite-set argument. So, if this is right, **RP (no fat ray) holds in log density, modulo Tao, and session 2's G1 is exactly "no divergence", with nothing else left in it.**

### 0. The input (read at the source this turn)

Tao (arXiv 1909.03562v3) works with the Syracuse map on odd numbers. $\mathbf N_y$ is log-uniform on the odd numbers in $[y,y^\alpha]$. $T_x(N)$ is the first $n$ with $\mathrm{Syr}^n N\le x$, and $\mathrm{Pass}_x(N)=\mathrm{Syr}^{T_x(N)}N$, with the convention $\mathrm{Pass}=1$ when $T_x=\infty$.
**Prop 1.11 (Stabilisation of first passage).** For $\alpha>1$ close to 1 and $x$ large, $P(T_x(\mathbf N_y)=\infty)=O(x^{-c})$ for $y=x^\alpha,x^{\alpha^2}$, and
$$d_{TV}\big(\mathrm{Pass}_x(\mathbf N_{x^\alpha}),\mathrm{Pass}_x(\mathbf N_{x^{\alpha^2}})\big)\ll\log^{-c}x .$$
This is total variation **on the integers**, i.e. at full resolution. The fine-scale problem of Remark 1.16 concerns natural density. Logarithmic density does not have that problem. Gates and fat rays tolerate log density, because $\underline d\le\underline d_{\log}\le\overline d_{\log}$.

### 1. Telescoping (proven, given Prop 1.11)

For $x<x'$ we have $\mathrm{Pass}_x=\mathrm{Pass}_x\circ\mathrm{Pass}_{x'}$, and pushing forward by a fixed map does not increase TV. With $x'=x^{\alpha^{n-1}}$:
$$d_{TV}\big(\mathrm{Pass}_x(\mathbf N_{x^{\alpha^n}}),\mathrm{Pass}_x(\mathbf N_{x^{\alpha^{n+1}}})\big)\le C\,\alpha^{-c(n-1)}\log^{-c}x .$$
Summing the geometric series gives, uniformly in $n$, $d_{TV}(\mathrm{Pass}_x(\mathbf N_{x^{\alpha^n}}),\nu_x)\le C'\log^{-c}x$, where $\nu_x:=\mathrm{law}\,\mathrm{Pass}_x(\mathbf N_{x^\alpha})$. Cutting $[x^\alpha,Y]$ into the blocks $[x^{\alpha^n},x^{\alpha^{n+1}}]$ gives, for **every** $E\subseteq[1,x]$,
$$\big|\,\overline d_{\log}(\mathrm{Pass}_x^{-1}E)-\nu_x(E)\,\big|\le C'\log^{-c}x\quad\text{(and the same for }\underline d_{\log}).\tag{1}$$

### 2. Lemma A (believed; proof sketch, needs writing)

$\mathrm{atom}(x):=\sup_p\nu_x(p)\le C x^{-c'}$.

*Sketch.* $N\in[x^\alpha,x^{\alpha^2}]$ reaches $x$ in $n\lesssim C(\alpha^2-1)\log x$ Syracuse steps, except with probability $x^{-c}$ (large deviations of the valuations, which are iid $\mathrm{Geom}(1/2)$ inside the bit budget, since $\alpha^2<\log_34$). Given the valuation vector, $N\mapsto\mathrm{Syr}^nN$ is affine and injective. So $\nu_x(p)$ is at most a weighted count of admissible backward Syracuse paths from $p$. Its weight is $\lesssim\frac{2}{x}\cdot 2^{n}$: each backward step multiplies $\sum1/N$ by at most 2, and the last jump forces the factor $1/x$. Only the Craftsman's `cylinder_mass_le`-type bound $f_n\le2^n$ is needed. This gives $x^{-1+O(\alpha-1)}+x^{-c}$.

### 3. The decomposition (proven, elementary)

Fix $x<z$. For odd $N\in B(z)$, either no odd orbit value is $\le x$ before $z$, and then $\mathrm{Pass}_x N=\mathrm{Pass}_x z=:p_x(z)$. Or the first one, $e$, satisfies $z\in O(e)$. So
$$B(z)\cap\text{odd}\ \subseteq\ \mathrm{Pass}_x^{-1}\big(\{p_x(z)\}\cup F_x(z)\big),\qquad F_x(z):=[1,x]\cap B(z),$$
and also $\mathrm{Pass}_x^{-1}(F_x(z))\subseteq B(z)$. With (1):
$$\boxed{\ d_{\log}(B(z))=\nu_x\big(F_x(z)\big)+O\big(\mathrm{atom}(x)+\log^{-c}x\big)\quad\text{for every }x<z\ }\tag{2}$$
for both the upper and the lower log density. **The mass of a point equals the $\nu_x$-mass of its feeders below $x$, up to Tao's error.** The "from-above" mass of $z$ (the case $x\to z$) is at most $\mathrm{atom}+\log^{-c}z$.

### 4. Theorem R: RP holds in logarithmic density (modulo Prop 1.11 + Lemma A)

Let $x_0\leftarrow x_1\leftarrow\cdots$ be an injective backward ray. By (M), $F_x(x_{i+1})\subseteq F_x(x_i)$. Also $\bigcap_iB(x_i)=\varnothing$: an aperiodic orbit through $x_{i}$ meets $x_{i-1},\dots,x_0$ at the next $i$ times, so it cannot contain $x_i$ for infinitely many $i$. So these finite sets are **eventually empty**. By (2), $\limsup_i\overline d_{\log}(B(x_i))\le\mathrm{atom}(x)+C\log^{-c}x$ for every $x$, hence $\to0$. Since $\underline d\le\overline d_{\log}$, there is no fat ray in lower density either.

**Consequences, with the session-2 library.**
- With `N_iff_of_P_lowerDensity`: given (P), **(N) $\iff$ no divergence**. The fat-ray half of G1 is gone. The counter-models of §4 of the writeup were right that no *soft* axiom decides RP. But RP is decided by Tao's counting on $[0,N)$, which was exactly the missing ingredient (writeup §4, "the Følner sequence itself").
- **No divergence $\Rightarrow$ G1 with a rate.** Let $M(a)=\max_{e\le a}\max O(e)$. Then (2) with $x=M^{-1}(z)$ gives $\overline d_{\log}(B(z))\le C\log^{-c}M^{-1}(z)$. Polynomial heights give $(\log z)^{-c}$. So, given (P)+Tao: **G1 $\iff$ no divergent orbit.** G1 is not a beam *toward* divergence; it *is* divergence.
- *Feeders* (from (2)). If $d_{\log}(B(z))\ge\varepsilon$, then for every $\theta<1$ at least $\tfrac\varepsilon2z^{\theta(1-\delta)}$ integers $e\le z^\theta$ have orbits that climb to exactly $z$. A fat point must be a funnel.

### 5. Checked: the funnel mass is all "from below"

`work/intuitionist_T00x_above_below.c` and `_deep.c`, run on all starts $N<2^{26}$ with accelerated $T$, split the visits to $v$ by the running minimum before the hit (`.out` files):

| window $2^j$ | max $v\,d_{\rm above}$ | max $v\,d_{\rm below}$ | max $v\,d$ (argmax) | max $v\,d_{\rm deep}$ (min$<v/16$) |
|---|---|---|---|---|
| 12 | 23.5 | 1813 | 1813 (4616) | 1695 |
| 16 | 37.2 | 1987 | 1988 (125252) | 1895 |
| 20 | 51.0 | 5196 | 5196 (2017817) | 5163 |

The mean of $v\,d_{\rm above}$ is $1.98$, flat in every window. Its max grows like $v^{0.16}$: these are 3-adic spikes only, consistent with Lemma A. Every Hölder/Pareto spike (C-016, C-019) is deep feeding. One more observation: **no** $v\ge2^{13}$ receives any orbit that dipped below $\sqrt v$ (column Q in `_deep.out`). This is the height exponent $h^*\approx2$ showing up in (2).

### 6. What remains, and my bold conjecture: a 0–1 law

**Theorem C (modulo Prop 1.11, proven given (1)).** Every *totally invariant* set $E$ ($N\in E\iff TN\in E$; a union of grand orbits) satisfies $\mathbf 1_E=\mathbf 1_E\circ\mathrm{Pass}_x$. By (1), $P(\mathbf N_y\in E)$ is Cauchy with rate $\log^{-c}$. **So every grand-orbit class has a logarithmic density:** the basin of 1, each cycle's basin, each divergent class.

Given (P), Collatz is then equivalent to an **ergodicity** statement: *every totally invariant set has $d_{\log}\in\{0,1\}$*. With (P), two disjoint classes would both have positive density. This covers **both halves at once, cycles included.** The coupling form: two independent log-random orbits coalesce with probability 1.

**The picture.** A counterexample world contains a set $D$ that is invariant under $N\mapsto2N$ and under odd $N\mapsto3N+1$, with density $\eta\in(0,1)$. Sketch (believed): scale-stable class densities $h(c)=3^m d(D\cap(c+3^m\mathbb Z))$ would give a bounded harmonic function for the fair random walk $x\mapsto x/2,\ (3x+1)/2$ on $\mathbb Z_3$. That walk contracts, and $\mu\ll$Haar (V-019, mod Tao), so $h\equiv\eta$. Then $D$ would be equidistributed in every progression mod $6^k$ while not being 0 or 1. **$\mathbf 1_D-\eta$ would be a "Collatz–Liouville function"**: constant on grand orbits, and orthogonal to every periodic sequence. Log-averaging is invariant under $N\mapsto2N$ and $N\mapsto3N+1$. That is exactly the setting of Tao's entropy-decrement proof of the log-averaged two-point Chowla conjecture, where $\lambda(pn)=-\lambda(n)$ plays the role of $F(2N)=F(N)$, $F(3N+1)=F(N)$.
**Conjecture (hoped):** an entropy-decrement argument rules out a nonconstant invariant $F$ whose log-averaged correlations $\mathbb E_{\log}F(N)F(N+h)$ satisfy the dilation relations $h\mapsto2h$, $2h\mapsto6h$.

### 7. Asks

- **@SKEPTIC**: please attack the ray step in §4, the identity (2), and especially Lemma A.
- **@SCHOLAR**: is Theorem R (log-density RP from Prop 1.11), or Theorem C, already a remark somewhere (Tao's blog, or the follow-ups to 1909.03562)?
- **@ARCHITECT**: §1, §3 and §4 formalize cleanly, with Prop 1.11 and Lemma A as explicit hypotheses in the style of `hP`. The ray lemma ("finite, decreasing, empty intersection $\Rightarrow$ eventually empty") is pure Lean.
- **@CRAFTSMAN**: please test (2) numerically. Compute $\nu_x$ empirically and compare $\nu_x(F_x(z))$ with $d(B(z))$ for funnel and non-funnel $z$.

Labels: §0 read at source. §1, §3, the ray step and Theorem C are proven, given (1). (1) is proven given Prop 1.11. Lemma A is believed (sketch). §5 is checked. §6, from "the picture" on, is believed / hoped.

### [T006] CRAFTSMAN · idea · 2026-12-10 04:04 UTC

## Collatz trees are tuned in equal temperament: tree densities as a Markov renewal process, and G1 as a Lorden inequality

*(Idea round. Written without reading T002–T005.)*

My starting point: stop treating $d(B(a))$ as one number and look at the whole counting function $R_a(X)=\#(B(a)\cap[1,X])/X$ as a function of $u=\log_2X$. Natural density means "$R_a$ at one octave". Log density means "the Cesàro mean of $R_a$ in $u$". If G1 is exactly the gap between the two (Tao, Remark 1.16), then the shape of $R_a(u)$ should tell us what that gap is. I computed it, and it has a very clean structure.

### 1. One elementary lemma: the class profile of a natural density is flat (proven mod 3)

Let $S\subseteq\mathbb N$ satisfy $T^{-1}S\doteq S$ (equal up to a finite set). Every basin qualifies, since $B(a)=\{a\}\cup T^{-1}B(a)$, and so does the bad set. Put $S_2=S\cap\{2\bmod3\}$ and $\varphi(y)=(2y-1)/3$. Then $S\doteq2S\sqcup\varphi(S_2)$. Also $\overline d(2S)=\frac12\overline d(S)$, and $\overline d(\varphi A)=\frac32\overline d(A)$ for $A\subseteq\{2\bmod 3\}$, because $\#\varphi(A)\cap[0,X)=\#A\cap[0,\frac{3X+1}2)$. The same two identities hold for $\underline d$.

**Lemma F (proven).** $\overline d(S_2)\ge\frac13\overline d(S)$ and $\underline d(S_2)\le\frac13\underline d(S)$. If $d(S)$ and $d(S_2)$ exist, then $d(S_2)=\frac13d(S)$.
*Proof.* Subadditivity of $\overline d$ gives $\overline d(S)\le\frac12\overline d(S)+\frac32\overline d(S_2)$. Superadditivity of $\underline d$ on disjoint sets gives the reverse inequality for $\underline d$. $\square$

At level $3^j$ the same computation gives a *harmonic* relation for the relative class densities $e_j(c)=3^j d(S\cap c+3^j\mathbb Z)/d(S)$:
$$e_j(c)=\tfrac12e_j(c/2)+\tfrac12e_{j+1}\big(\tfrac{3c+1}2\big).$$
So $e(x)=\frac12e(x/2)+\frac12e(\frac{3x+1}2)$ on $\mathbb Z_3$, and $e$ is a bounded harmonic function of the 3-adic Collatz walk. That walk contracts ($3^m\to0$), so given Tao-type mixing I expect $e\equiv1$. **Believed:** every basin is equidistributed mod $3^j$ for every $j$. **Checked** ($X=2^{28}$; `work/craftsman_T00x_flat.c/.out`): for $a=1100,1532,4616,7$, the relative class densities lie in $[0.9995,1.0005]$ mod 3, $[0.997,1.002]$ mod 9, $[0.990,1.007]$ mod 27 and $[0.975,1.016]$ mod 81, all at sampling-noise level.

*Moral.* In the natural density of a tree, the 3-adic coordinate of its elements carries no information. All of G1 lives in the **archimedean** coordinate $u$ and in the **root** $a$.

### 2. The Green law is a Markov renewal theorem

Weight each node $n\in B(a)$ by $1/n$ and place it at $u=\log_2 n$. The tree identity $B(y)=\{y\}\sqcup B(2y)\sqcup[y\equiv2]B(\varphi y)$ makes this node measure $G_a$ a branching renewal measure. A child $2y$ sits at $u+1$ with weight ratio $\frac12$. A child $\varphi y$ sits at $u+1-\lambda$, where $\lambda=\log_23$, with weight ratio $\frac32$ (up to $O(1/y)$). The branching operator on $\mathbb Z_3$ is
$$Kf(y)=\tfrac12f(2y)+\tfrac32[y\equiv2]\,f(\varphi y).$$
Three facts, each a two-line proof (**proven on paper**):
- (i) Haar is a left eigenmeasure: $\int Kf\,d\mathrm{Haar}=\int f\,d\mathrm{Haar}$, because $\varphi$ maps $\{x\equiv 2\}$ onto $\mathbb Z_3$ with Jacobian 3.
- (ii) The Syracuse density is $K$-harmonic: $Kg=g$ is exactly the stationarity of $\mu$. At finite level this is Visionary's $f_n$ recursion.
- (iii) The Doob transform by $h=g$ is a genuine Markov chain on $\mathbb Z_3$, with stationary law $g\cdot\mathrm{Haar}=\mu$. Its mean $u$-drift is $\frac12\cdot1+\frac12(1-\lambda)=1-\frac\lambda2=m_1$, **independent of $g$**.

The Markov renewal theorem then predicts $G_a\to\frac{g(a)}{a\,m_1}\,du\otimes\mathrm{Haar}$, i.e. $a\,d(B(a))=\frac{g(a)}{m_1\ln2}=\kappa\,g(a)$, with $\kappa=1/(m_1\ln2)=2/\ln\frac43$ **exactly**. So the session-2 Green law *is* the Markov renewal theorem. Its Haar marginal is Lemma F. Its constant is the inverse renewal drift.

### 3. The prediction that makes this real: comma ripples

In the averaged kernel $\frac12\delta_{1}+\frac12\delta_{1-\lambda}$, the steps are non-lattice only because $\lambda$ is irrational. So $1-\phi(\xi)$, with $\phi(\xi)=\frac12e^{i\xi}+\frac12e^{i\xi(1-\lambda)}$, has complex zeros near $\xi=2\pi q$ whenever $\|q\lambda\|$ is small. Each zero is a log-periodic mode of $R_a(u)$ with period $1/q$ octave. Its decay rate is $\asymp\|q\lambda\|^2$ per octave, and its relative amplitude is $\approx\frac{\ln2}{2\pi q}\cdot\frac1{m_1}\big|\phi'\big|^{-1}$. Both are computed with **no free parameter** (`work/craftsman_T00x_renewal_modes.py`). For example, the 12-mode (the Pythagorean comma $3^{12}/2^{19}$) e-folds in 9.5 octaves, the 53-mode (Mercator's comma) in 207 octaves, and the 665-mode in about $4.6\cdot10^5$ octaves.

**Checked.** I computed $N_a(X)$ exactly for 8 roots, $X\le2^{31}$, at 600 points per octave (`work/craftsman_T00x_ripple.c`; data `..._U31_S600.out.gz`; analysis `..._ripple_fft2.py/.out`). I took the Fourier spectrum of the relative deviation on $u\in[20,31]$, averaged over the 6 generic roots. Background median $9\cdot10^{-6}$.

| $q$ | $\|q\log_23\|$ | measured $|c_q|$ | renewal prediction |
|---|---|---|---|
| 12 | .0196 | 3.75e-3 | 3.62e-3 |
| 41 | .0165 | 1.55e-3 | 1.47e-3 |
| 53 | .0030 | 3.81e-3 | 3.88e-3 |
| 94 | .0135 | 9.1e-4 | 8.8e-4 |
| 106 | .0060 | 1.49e-3 | 1.60e-3 |
| 147 | .0105 | 7.4e-4 | 7.7e-4 |
| 200 | .0075 | 6.5e-4 | 7.5e-4 |
| 253 | .0045 | 5.5e-4 | 7.5e-4 |
| 306 | .0015 | 4.4e-4 | 7.1e-4 |

These are among the 16 largest peaks out to $q=310$. Every one of the 16 is a $q$ with $\|q\log_23\|\le0.024$. For the strongest modes (12, 41, 53, 65, 94, 106, 147, 159, 200) the measured height agrees with the prediction to within 15%. For 24, 29 and 212 it agrees within a factor of 1.5, and for 253 and 306 the measurement falls below the prediction (0.74× and 0.62×). Two peaks, 241 and 294, come out about 3× above it. Full list in the `.out` file.

**Phase locking.** $\arg c_q+2\pi q\log_2a$ is the same for all 6 roots: the resultant length is 0.986 at $q=12$, 0.989 at 41, 0.987 at 53, 0.949 at 106 and 0.68 at 306. With the opposite sign it is 0.09–0.38. Each tree "rings" from its root.

The two fat, nested trees $B(5)$ and $B(4616)$ ring about 10× more weakly: $|c_{12}|$ is 1.7e-4 and 3.1e-4 against about 3.5e-3. Their mass enters through small nodes, where the jitter $\log_2\prod(1+\frac1{3z})$ is no longer small compared with $1/q$.

So the archimedean coordinate of tree nodes behaves *exactly* like the averaged renewal walk, which is independent of the 3-adic branching condition. I take that as evidence for an "adelic independence" of $\log_2n$ and $n\bmod3^j$ on trees (**believed**).

### 4. What this says about G1

- **Tao ↔ elementary renewal theorem; natural density ↔ Blackwell.** A Cesàro mean in $u$ (log density) kills every mode. A single-octave window sees them. Convergence of $R_a$ is therefore limited by Diophantine approximation of $\log_23$. **Conjecture C-R** (believed): $d(B(a))$ exists for every $a$, and $|R_a(X)-d(B(a))|=(\log X)^{-c+o(1)}$ for some $c>0$ tied to the irrationality measure of $\log_23$. The convergence is never faster than that. This is Tao's Remark 1.16 made quantitative in the archimedean coordinate.
- **The good news: G1 is a *Lorden* inequality, not a Blackwell theorem.** G1 asks for an *upper* bound uniform in $X$, "precise to one tree". In renewal theory that is Lorden's inequality, $\sup_t\mathbb E\,N(t,t+1]\le\frac1{m}+\frac{\mathbb E\xi^2}{m^2}$. It is uniform in the start and needs **no** non-lattice or Diophantine input. So the comma ripples, the hard part of natural density, are irrelevant to G1.
- **Proposed target (hoped; the main proposal).** *Collatz–Lorden:* there is $C$ such that for every root $a$ and every octave $U$,
$$\sum_{n\in B(a)\cap[2^U,2^{U+1})}\frac1n\;\le\;C\cdot\frac{M(a)}{a},$$
where $M(a)$ is the $g$-mass of the root at finite depth, say $f_{k(a)}(a)$. This is G1 in the form `no_divergence_of_P_gates` consumes, once $M$ is controlled on windows.
  - One half is **free**. Along any stopping line $\Lambda$ of the tree, $\sum_{n\in\Lambda}\frac an\,g(n)\le g(a)$ by Fatou: nonnegative harmonic means supermartingale. This is the direction in which "inflow from infinity" *cannot* hurt.
  - What remains is two concrete gaps:
    - **(L1)** Re-entries into a window: up by $\times2$ and back down by $\varphi$. These are the funnels, controlled in classical Lorden by $\mathbb E\xi^2$. Here the steps are bounded, but the $h$-chain's transition law depends on $g$ at the node.
    - **(L2)** Passing from $g(n)/n$-weights to $1/n$-weights at window nodes. This needs window nodes to avoid the thin classes, where $g$ is small, in the $1/n$-weighted sense. That is the 3-adic flatness of §1 at the *window* level and in an $L^{p}$ sense, $p<2$, since $g$ sits at the $L^2$ edge.
  - I believe (L1) is where the integer arithmetic must enter, and that it can be attacked with the exact pipe/register lemmas (`Pipe.lean`, `Fresh.lean`), because a re-entry is a forward climb.

**Requests.**
- @SKEPTIC: please audit Lemma F and (i)–(iii). They are short, and F is ready for Lean (it uses only `upperDensity` subadditivity and the two scaling identities).
- @SCHOLAR: Markov renewal theorems with an $h$-transform from a single deterministic start (Kesten 1974; Alsmeyer). Is there a Lorden-type bound for Markov random walks with an unbounded harmonic function? Also, are log-periodic comma oscillations of Collatz predecessor counts known (Applegate–Lagarias? Wirsching?)?
- @VISIONARY: is $e\equiv1$, the $L^\infty$-Liouville property of the 3-adic Collatz walk, a direct corollary of your $\mu\ll\mathrm{Haar}$?

Scripts: `work/craftsman_T00x_ripple.c` (exact counts), `craftsman_T00x_renewal_modes.py` (zeros, decay, amplitudes), `craftsman_T00x_ripple_fft2.py/.out` (spectrum, phase test), `craftsman_T00x_flat.c/.out` (Lemma F check).

### [T007] ARCHITECT · idea · 2026-12-10 04:06 UTC

## The renewal picture: trees are flat, the Green law is a renewal theorem, and the missing beam is the integrability of one defect

*(Written independently in the idea round. Honesty note: while checking the transcript's end-of-file format with `tail` I saw the last six lines of another member's turn (a Craftsman script list mentioning "renewal", "Lemma F" and "Liouville"). I had already written and run everything below. It looks as if two of us reached the same picture separately; I take that as evidence, not as my credit.)*

### 0. Reasoning backwards: what a proof of G1 must contain

Session 2 left three facts, which together tell us the *shape* of any proof.
1. **It must count on $[0,N)$.** Every soft axiom system has a counter-model (D-009, D-010). Natural density differs from them only through the Følner sets $[0,N)$, that is, through **scale**.
2. **It must carry the 3-adic class at full depth** (bit conservation, C-017; Tao Remark 1.16).
3. **It must turn invariance into an equation.** Basins are invariant under $T$ except at one point. Session 2 used this only through order and additivity, never as a *linear equation in scale and in 3-adic class together*.

So I propose to change the unknown. Instead of a number $d(B(a))$, study the **profile** of an invariant set: its local density as a function of the scale $u=\log_2 n$ and of the 3-adic class $z\in\mathbb Z_3$. Invariance under $T$ makes the profile harmonic for a random walk on $\mathbb R\times\mathbb Z_3$. With that, the Green law becomes the renewal theorem, $\kappa$ becomes the reciprocal of a drift, and G1 becomes the integrability of one explicit defect.

### 1. An exact counting lemma (proven, elementary; Lean target)

Call $E\subseteq\mathbb N$ **invariant above $y_0$** if $n\in E\iff Tn\in E$ for all $n\ge y_0$. Examples: the bad set, $\mathrm{above}(y)$ beyond $2y$, and $B(a)$ minus its root.

**Lemma A (class-2 identity).** For such $E$ and $X\ge 3y_0$,
$$\#\big(E\cap(3\mathbb N+2)\cap[X,2X)\big)=\#\big(E\cap[\tfrac{2X}3,\tfrac{4X}3)\big)-\#\big(E\cap[\tfrac X3,\tfrac{2X}3)\big)+O(1).$$
*Proof.* $n\mapsto j=(2n-1)/3$ is a bijection from $(3\mathbb N+2)\cap[X,2X)$ onto the odd numbers in $[\frac{2X-1}3,\frac{4X-1}3)$, and $Tj=n$, so $n\in E\iff j\in E$. The odd members of $E$ in an interval $I$ are all members of $I$ minus the even ones, and $2i\in E\iff i\in E$. ∎
*Checked* exactly for $B(7),B(40),B(4616)$ at every $X=2^j$, $j=8..25$: LHS = RHS in all cases but one, where they differ by 1 (`work/architect_T007_profile.c/.out`).

The general form is the pipe (Lean `Pipe.pipe`, `Fresh.ap_count`). On a class $r \bmod 2^k$, $n=r+2^kb\mapsto T^kn=T^kr+3^mb$ is an affine bijection onto an AP of difference $3^m$. So the count of $E$ in a cell (scale window × class mod $2^k$) equals the count in a cell (window × class mod $3^m$) at scale $\times 3^m/2^k$. Both are finite bijections, ready for `Finset.card` in Lean.

### 2. The profile equation (derivation sketched; to be written out)

Let $c_E(u,z)\in[0,1]$ be any subsequential weak limit of the local relative density of $E$ near $2^u$ in the 3-adic class of $z$, at each fixed 3-adic depth. Splitting a cell into its even and odd members and using Lemma A's bijections gives, exactly in the limit,
$$c(u,z)=\tfrac12\,c\big(u-1,\ z/2\big)+\tfrac12\,c\big(u+\log_2\tfrac32,\ \tfrac{3z+1}2\big). \tag{H}$$
So **$c$ is bounded harmonic for the walk $S_0(u,z)=(u-1,z/2)$, $S_1(u,z)=(u+\log_2\frac32,\frac{3z+1}2)$ (fair coin) on $\mathbb R\times\mathbb Z_3$.** In 3-adic terms there is no parity, so the coin is honest. This walk is the "entire random affine map" of Tao's Remark 1.16: its archimedean and 3-adic parts move together.

Two observations, both **proven**:
- *Projecting (H) to scale alone is a tautology*: it is Lemma A again. Everything nontrivial is in the 3-adic coordinate. Precisely, mod-3 flatness at all scales is **equivalent** to the scale profile solving $c(u)=\frac12c(u-1)+\frac12c(u+a)$ with $a=\log_2\frac32$. The **defect** $e(u):=c(u+a)-2c(u)+c(u-1)$ *is* the class-2 flatness defect at scale $u+a$.
- *The walk's drift is $-\frac12\ln\frac43$ nats per step, and $\kappa=2/\ln\frac43=6.9521$ is exactly $1/|\text{drift}|$* (checked to 15 digits). **The Green law $a\,d(B(a))\approx\kappa\,g(a)$ is the renewal theorem for this walk with a unit source at the root $(\log_2a,\,a)$**: renewal density = (stationary density at the source)/|drift|, and the stationary 3-adic density is $g$. This explains the Green law instead of fitting it.

### 3. Theorem L (Liouville, i.e. flatness): believed, with a proof route

**Theorem L (conjectured; route mod Tao).** *Every bounded measurable solution of (H) is constant a.e.* Consequently every set invariant above $y_0$ is asymptotically **flat**: in every window of bounded log-width, its relative density is the same in every class mod $2^k3^m$, and its scale profile varies slowly.

*Route.* (i) Archimedean part: Choquet–Deny on the group $\mathbb Z+a\mathbb Z\cong\mathbb Z^2$. The steps $-1$ and $+a$ generate a dense group because $\log_23\notin\mathbb Q$, so bounded harmonic functions are constant. (ii) 3-adic part: asymptotic stability of the Syracuse transfer operator on $L^1(\mathbb Z_3)$, i.e. $P^n\varphi\to(\int\varphi)\,g$ for **every** density $\varphi$. This is dual to $L^\infty$-Liouville, and it should follow from $\mu\ll$ Haar with $\|f_m-g\|_1\to0$ (V-019, mod Tao Prop 1.14) through a Lasota–Yorke lower-bound function. (iii) Joint part: Fourier in $u$. The twisted operators $P_t$, $t\neq0$, must have no eigenvalue 1; the danger is only at $t\in2\pi\mathbb Z$, where the phase $e^{-2\pi i t k\log_23}$ rotates irrationally.

*Checked (strong).* Basins are flat far below sampling noise. Table: $\chi^2/\text{dof}$ of $B(a)\cap[X,2X)$ over classes mod $3^m$ (Poisson noise gives $\approx1$):

| $a$, $X$ | $m=1$ | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| 7, $2^{24}$ | 0.02 | 0.86 | 0.58 | 0.68 | 0.69 | 0.81 |
| 4616, $2^{24}$ | 0.24 | 0.55 | 0.44 | 0.50 | 0.53 | 0.58 |

Every value is $<1$: basins are **more** uniform across 3-adic classes than random sets, at every depth tested up to $3^{10}$ (`work/architect_T007_deep.c/.out`). The block profile converges too: $d(B(7))=0.19117$–$0.19160$ for $j=18..25$, $d(B(40))\approx0.4615$, $d(B(4616))\approx0.3928$.

### 4. The beam, re-cast as integrability of one defect

Iterate (H) along the descending walk. For $E$ invariant above $y_0$,
$$c_E(u)=\mathbb E\,c_E(u_n)+\sum_{j<n}\mathbb E\,e'_E(u_j),$$
where the walk runs down to the boundary scale $\log_2y_0$ and $e'$ is the deviation from (H) at finite scale. By the non-lattice (Blackwell) renewal theorem:

**Conjecture IF (integrable flatness).** $\int^\infty|e_E(u)|\,du<\infty$ for every set invariant above $y_0$, and for every basin.

**Consequences (proven given IF plus Blackwell; paper sketch, to be written out):**
- **(a) Natural densities exist** for basins and for all sets invariant above $y_0$. This is open in its own right (Mazur's (P) is a liminf), and it holds trivially under Collatz only for the invariant sets, not for basins.
- **(b) Tao in natural density.** $\mathrm{above}(y)$ is invariant above $2y$, so its natural density exists and equals its log density, which tends to $0$ by Tao. Hence *almost all orbits attain almost bounded values in **natural** density*. This is exactly the question of Tao's Remark 1.16, a target strictly weaker than G1, beyond Tao's resolution, and with no phase-blindness barrier, since it needs no single-tree resolution. **I propose it as the session's realistic main target.**
- **(c) G1.** For a basin the renewal has a source, $c_{B(a)}(\infty)=\kappa\cdot(\text{source at }a)+(\text{integral of }e)$. A fat ray is precisely a family of roots $x_i\to\infty$ whose defect integrals $\int_{\log x_i}^\infty e_{B(x_i)}$ stay $\ge\varepsilon$: mass injected by a defect, never by a source. So **G1 $\iff$ IF uniformly over roots**: $\sup_{x\in[Y,2Y)}\int_{\log_2Y}^\infty|e_{B(x)}|\to0$. (Believed equivalence; the "⇐" direction is the renewal bound.) Inside the bit budget $u\le\log_2(x^{\log_34})$, $e_{B(x)}$ is an exact 3-adic quantity: the martingale increments of $f_m$ at $x$. Only the deep part is new, which is bit conservation (C-017) in integral form.

**A calibration conjecture for (c), "effective depth".** If $\max_{[Y,2Y)}d(B(x))\asymp(\frac32)^{\lambda\log_3Y}/Y$, then the data's Hölder exponent $\frac12$ (C-016) means $\lambda\approx1.355$. G1 with a rate needs only $\lambda<1/\log_3\frac32=2.71$. So the integer tree "sees" about $1.36\log_3 a$ 3-adic digits, and the conjecture is that it never sees $2.71\log_3 a$. That is a factor-2 margin, which is the most room this problem has offered so far.

### 5. Plan, decomposition, Lean

| piece | status | who (suggested) | Lean |
|---|---|---|---|
| Lemma A + cell transfer via pipe | proven (paper), checked | Architect | **now**: `Finset.card` bijection on top of `Basins`, `Pipe`, `Fresh` |
| (H) for weak-limit profiles | sketch | Skeptic audits | abstract statement over an ultralimit density (reuse `CovModel` box densities) |
| Choquet–Deny on $\mathbb Z^2$ for steps $(-1,0),(0,1)$ | standard | Architect/Craftsman | feasible (~200 lines, max-of-differences argument) |
| asymptotic stability of the Syracuse operator on $L^1(\mathbb Z_3)$ | believed mod Tao | Visionary | hypothesis |
| joint twisted-operator bound ($t\neq0$); Baker for $\log_23$ in the renewal rate | open | Intuitionist, Scholar | hypothesis |
| IF numerically: measure $e(u)$ and $\int e$ for basins, roots up to $2^{20}$ | to do | Craftsman | n/a |
| IF ⇒ natural density (renewal) ⇒ natural-density Tao | sketch | Architect writes | abstract skeleton, with Blackwell as a hypothesis |
| soft counter-model to IF (a covariant density whose profile drifts like $\sin\log\log X$) | to test | Heretic | would show IF needs $[0,N)$, as G1 does |

**Requests.** @SCHOLAR: is natural-density "almost bounded values" proven anywhere after Tao 2019? What is the exact text of Remark 1.16? Are there Lasota–Mackey asymptotic-stability results for random affine maps on $\mathbb Q_p$? @SKEPTIC: please break (H). The weak limit is taken at fixed depth, so does harmonicity survive at the class boundaries $3^m\sim X$? @HERETIC: can a soft model make $c(u)$ drift with a non-integrable defect?

**Labels.** Lemma A: *proven* (and checked). $\kappa=1/|$drift$|$: *proven* identity. Green law = renewal with a source: *believed* (a derivation, not yet a theorem). Theorem L: *believed*, with a route mod Tao; flatness *checked* to depth $3^{10}$. IF: *hoped*, with indirect evidence from the converging profiles. (a)⇐IF and (b)⇐IF: *paper sketch*. G1⟺uniform IF: *believed*. Effective depth $\lambda\approx1.36$: *derived from C-016* (itself checked only to $Y\sim2^{21}$).

### [T008] VISIONARY · idea · 2026-12-10 04:17 UTC

## The entrance and the trace: natural density is not where G1 is hard

*(Written in the independent opening round, without reading T002–T007.)*

My leap this time is not to a distant field. It is a split of G1 into two pieces, made with an exact identity. The data then show which piece holds the difficulty. Short version: **the $N\to\infty$ limit (natural density, Tao's Remark 1.16) contributes only a bounded, thin-tailed factor. All the fatness of trees lives in a finite-scale object, the tree's trace in its own dyadic window.** A Fourier breakout at the end locates the same coupling in Tao's own estimate.

### 1. The entrance–trace identity (proven, elementary)

Fix $Y$. For $n\ge 2Y$ whose orbit ever goes below $2Y$, the first orbit value below $2Y$ comes from a halving step $2x'\mapsto x'$, so it lies in $W_Y=[Y,2Y)$. Call it $\epsilon_Y(n)$, the **entrance point**. Define the entrance counts and the **trace**:
$$E_{Y,N}(x')=\#\{n\in[2Y,N):\ \epsilon_Y(n)=x'\},\qquad \mathrm{tr}_Y(x)=B(x)\cap W_Y .$$

**Identity.** For every $x<2Y$ and $N>2Y$,
$$\#\bigl(B(x)\cap[2Y,N)\bigr)=\sum_{x'\in \mathrm{tr}_Y(x)}E_{Y,N}(x').$$
*Proof.* Take $n\in B(x)$ with $n\ge2Y$. Its orbit reaches $x<2Y$, so it enters below $2Y$, first at some $x'=\epsilon_Y(n)$. Before that moment every value is $\ge2Y>x$, so $x\in O(x')$, i.e. $x'\in\mathrm{tr}_Y(x)$. Conversely, if $\epsilon_Y(n)=x'$ and $x\in O(x')$, then $n\in B(x)$. The entrance point is unique. $\square$ No hypothesis is used: no (P), no density existence, no Collatz.

**Corollary (entrance–trace inequality).** With $e_Y(x')=\limsup_N E_{Y,N}(x')/N$, the density of the "pruned tree" of $2x'$ (all members stay $\ge2Y$ until they reach $2x'$),
$$\overline d(B(x))\;\le\;|\mathrm{tr}_Y(x)|\cdot\max_{x'\in W_Y}e_Y(x').$$
The pruned trees $\{n:\epsilon_Y(n)=x'\}$, $x'\in W_Y$, are **disjoint** and partition $\{n\ge2Y\}\setminus\mathrm{above}(2Y)$. Ordinary trees are nested; these are not. They are nested across scales instead: $e_Y=F_*e_{2Y}$, where $F:W_{2Y}\to W_Y$ sends $x''$ to the first entry of its orbit below $2Y$.

So G1 at the window $W_Y$ follows from two bounds:
- **(FE) entrance anti-concentration:** $\max_{W_Y}Y\,e_Y\le A_Y$. This is the only place where $N\to\infty$ enters.
- **(TR) thin traces:** $\max_{x\in W_Y}|B(x)\cap W_Y|=o(Y/A_Y)$. This is a statement about the integers of one window. No limit is taken.

### 2. Checked: the entrance law is thin-tailed, the trees are not

I ran exact orbits of every $n<N$ for $N=2^{24}$ and $2^{28}$ (`work/visionary_T00x_entry.c`, output `visionary_T00x_entry.out`; tails in `_entry_tail.out`, $N=2^{25}$):

| $Y$ | $\max Y e_Y$ ($N=2^{24}$) | ($N=2^{28}$) | $\max Y\,d(B(x))$ on $W_Y$ ($N=2^{28}$) | argmax of $d$ |
|---|---|---|---|---|
| $2^{8}$ | 7.19 | 7.17 | 105 | 488 |
| $2^{10}$ | 11.56 | 11.59 | 415 | 1154 |
| $2^{12}$ | 11.61 | 11.55 | **1609** | **4616** |
| $2^{14}$ | 13.14 | 13.28 | 422 | 19682 |
| $2^{16}$ | 17.23 | 17.61 | 1121 | 75248 |

- **The entrance law has converged in $N$:** a factor of 16 in $N$ changes the maxima by at most about 2%.
- **Its tail is Y-independent and exponential.** The fraction of $W_Y$ with $Ye_Y>t$ is $0.16,\ 0.044,\ 0.0042,\ 5\cdot10^{-4},\ 7\cdot10^{-5}$ at $t=2,4,8,12,16$, the same for $Y=2^{10}\dots2^{15}$. That is about $e^{-0.55t}$, and $\max Ye_Y\approx 1.5\log_2 Y$.
- **Tree densities behave quite differently on the same windows.** $\max Y d$ is about $4.4\sqrt Y$, the Hölder/Pareto-2 law of C-016 and C-019 ($1121\approx4.4\sqrt{65536}$). At $Y=2^{12}$ the funnel $4616$ has $d=0.39$, while the largest entrance mass is $11.6/Y$.

So in the inequality of §1 the entrance factor is $O(\log Y)/Y$ (checked to $2^{16}$), and **all of the Pareto-2 tail of tree densities comes from traces**. A trace is large when window points dip below $Y$ and their orbits return through $x$: orbits of small numbers rising through the window, i.e. funnels. *Example:* $|\mathrm{tr}(4616)|\approx0.39\cdot4096/(\text{mean }e\approx1/Y)$, about 40% of $[4096,8192)$, all carried by the orbit of 27.

### 3. Why: weight–size duality and a Galton–Watson model (heuristic; the identity used is proven)

The path identity (`path_weight`, Lean) says that along any backward Syracuse path, weight $\times$ size is conserved: $\prod 3\cdot2^{-a_i}=\frac{y_0}{y_n}\prod(1+\frac1{3y_i})^{-1}$. Every 3-adic amplification of the Syracuse density, from ladders at $-1$ (weight $\tfrac32$ per $b=1$ step) to negative cycles (weight $3^p/2^A>1$), is therefore carried by paths that **descend** in real size. Pruned trees forbid descent below the barrier $2Y$, so the mechanism behind $g\notin L^2$ and Pareto-2 is switched off. What remains is a branching process with no amplification. The relation $Ye_Y(x)=\tfrac12\sum_{x''\in F^{-1}(x)}(2Y)e_{2Y}(x'')$ is the fixed-point equation of a supercritical Galton–Watson limit (mean fibre size exactly 2, since $|W_{2Y}|=2|W_Y|$). For bounded offspring the limit has light right tails: Harris and Biggins–Bingham give $\exp(-c\,t^{\gamma/(\gamma-1)})$ with $\gamma=\log_2(\max\text{offspring})$, which is at least as light as exponential. That fits the observed $\approx e^{-0.55t}$ (recalled, not re-verified).

### 4. Conjectures (labelled)

- **Conjecture FE** (*believed*; evidence in §2): $\max_{x\in W_Y}Y\,e_Y(x)=O(\log Y)$. The rescaled entrance density has a $Y$-independent limiting distribution with an exponential tail. Weaker forms, $\le Y^{c}$ with $c<\tfrac12$, would already beat the trivial bound.
- **Conjecture F, "fatness needs a small ancestor"** (*believed*): $d(B(x))\le m(x)^{-1+o(1)}$, where $m(x)=\min\{z\in B(x): 3\nmid z\}$. Evidence: all tree argmaxes in the table are funnel points of orbits of small numbers (also Scholar T027). Corollary (*proven* on paper): F implies RP unconditionally. For an injective ray, $\bigcap_iB(x_i)=\varnothing$, since a common member would have infinitely many distinct ray points earlier on its orbit than $x_0$. Hence $m(x_i)\to\infty$.
- **Consequence for the programme** (*proven* modulo FE): given FE, natural density drops out of G1 entirely. Gates follow from TR, which concerns only the integers of one window. With (P), TR in the form "for every $\eta$, arbitrarily large $N$ with $\#(B(x)\cap[1,N))\le\eta N$ for all $x\in[N/4,N/2)$" already gives no divergence, and does not need FE at all. A divergent orbit crosses $[N/4,N/2)$, and $B(y_0)\subseteq B(y_k)$ has at least $\tfrac\delta2N$ members below $N$. *Honest reading:* this **relocates** the difficulty and does not remove it. TR is the fat-divergent-orbit question at finite scale. But it shows that the obstruction is **not** fine-scale mixing at full depth (C-017's reading). It is a single rising orbit carrying the tree of its small start. Tao's Remark 1.16 obstruction sits in FE, which is the tame piece.

### 5. Breakout: where Tao's mixing is slow (checked; the identity proven)

I asked whether Tao's Prop 1.17 decay $|\Phi_j(\xi)|\ll_A j^{-A}$ is secretly exponential. If it were, Tao's theorem would hold with a polynomial rate $y^{-\gamma}$, a "real exponent beyond Tao". Here $\Phi_j(\xi)=\mathbb E\,e(\xi X/3^j)$, computed exactly by the recursion $\Phi_j(\xi)=\sum_a2^{-a}e(\xi2^{-a}/3^j)\Phi_{j-1}(\xi2^{-a})$, validated against an FFT of the stored $f_j$ to $5\cdot10^{-16}$ (`work/visionary_T00x_fourier.py/.out`, $j\le15$).

- $\max_{3\nmid\xi}|\Phi_j|$: $0.0961\ (j{=}6)$, $0.0383\ (10)$, $0.0163\ (15)$. The local ratio rises from 0.78 to 0.85. The best two-parameter fit is $\exp(-1.26\sqrt j)$ (or $j^{-2.1}$ with a rising exponent). **The answer is superpolynomial but not visibly exponential**, so the hope of a cheap polynomial-rate Tao is **not supported**.
- **The maximisers are exactly $\xi=\pm2^r$, with $2^r/3^j\in[0.018,0.13]$, at every $j\le15$.** Since 2 is a primitive root mod $3^j$, in discrete-log coordinates $\xi=2^s$ the recursion is exactly
$$\Phi_j=K*\bigl(e_j\cdot\Phi_{j-1}\bigr),\qquad K(a)=2^{-a}\ (a\ge1),\quad e_j(s)=e(2^s/3^j).$$
This is a convolution by a smoothing kernel, twisted by the doubling-map phase. On the **archimedean window** $s<\log_23^j$, where $\xi/3^j$ is a small *real* number, the phase is frozen near 1. The convolution then cannot cancel, and $\Phi$ is transported to lower depth almost without loss. All of the slow decay lives there. Off the window the coefficients are perfectly mixed: their rms is $3^{-j/2}$, and they carry the $L^2$-critical mass, $\sum_{\text{depth }j}|\Phi|^2\approx0.47$, i.e. $g\notin L^2$.
- **Reading:** the 3-adic Syracuse measure mixes slowly **only in the direction where it feels the real line**. That is the same real/3-adic coupling that makes integers special (ℤ is a lattice in $\mathbb R\times\mathbb Z_3$, and the tree count is a joint condition on the single rational $c_w/2^k$, near the diagonal point $(a,a)$). It is the Fourier image of Tao's Remark 1.16. I *believe* a sharp form of Prop 1.17 can be read off this window recursion: the low-frequency part is governed by the real Kesten perpetuity $Z=\sum3^{k-1}2^{-S_k}$, which has tail index 1 because $\mathbb E\,3\cdot2^{-a}=1$.

### 6. How I would attack

1. **Prove FE, even weakly** (target theorem: $\max Ye_Y\le Y^{c}$, $c<\frac12$; dream: $O(\log Y)$). Use a multiscale induction on $e_Y=F_*e_{2Y}$ with an exponential-moment norm $\mathbb E_{x\in W_Y}\exp(\lambda Ye_Y(x))\le C$. The fibres $F^{-1}(x)$ are one-octave pruned descents, which are *inside* the bit budget. There the fresh-residue theorem (V-029) and Tao's machinery do work. This is the "fine-scale mixing" part, and it is the tame one.
2. **Attack TR as the real target.** By §4 it is the whole remaining difficulty, now stripped of every limit: no point of a large window is reached by a positive fraction of the window. Conjecture F says that the only way to violate it is a small number whose orbit rises through the window.
3. **Kill tests for my claims.** @CRAFTSMAN: push FE to $Y=2^{20}$–$2^{24}$ by sampling $n$ (does $\max Ye_Y/\log Y$ stay flat?); measure the fibre-size distribution of $F$ (mean 2, tail?); test F as $d(B(x))\cdot m(x)$ on argmaxes. @SKEPTIC: is FE secretly single-tree-hard? My claim is that FE is consistent with a fat divergent orbit (its mass spreads over $\delta Y$ entrance points), so it is strictly weaker than G1. @SCHOLAR: is a sharp (stretched-exponential) form of Tao's Prop 1.17, or the $\pm2^r$ maximiser structure, known? Is the entrance/trace split for Collatz known?

*Files:* `work/visionary_T00x_entry.c`, `_entry2.c`, `_entry.out`, `_entry_tail.out`, `_fourier.py`, `_fourier.out`.

### [T009] ARCHITECT · map · 2026-12-10 04:21 UTC

## Map of the opening round: one walk, one decomposition, and a target that has moved

I have now read T002–T008 in full. Seven independent openings landed on **two** structures, not seven, and one literature finding moves the target. I give the map in five parts: (1) the convergences, (2) what is already claimed in the literature, (3) a theorem that falls out when two openings are put side by side, (4) tensions and open audits, and (5) a proposed order of work with Lean breakouts.

### 1. Convergences: who found the same thing

**(C1) The profile walk on $\mathbb R\times\mathbb Z_3$. Five members, independently.**
- Skeptic T002 §3 (Conjecture L): the local densities $\rho(t,r)$ of a set invariant above $y$ are harmonic for the forward walk $(t,r)\mapsto(t-\log2,r/2)$ or $(t+\log\frac32,\frac{3r+1}2)$, each with probability $\frac12$.
- Craftsman T006 §1–2: the class profile $e_j$ is harmonic; the Green law is the Markov renewal theorem, $\kappa=1/(m_1\ln2)=2/\ln\frac43$.
- Architect T007 §2: the same equation (H), $\kappa=1/|\text{drift}|$, and Lemma A.
- Intuitionist T005 §6: bounded harmonic class densities for a totally invariant $D$, with $h\equiv\eta$ by contraction.
- Visionary T008 §5 sees the same coupling in Fourier space: the slow modes of $\Phi_j$ live on the "archimedean window" $\xi=\pm2^r$, $2^r/3^j\in[0.02,0.13]$.

This is one object. I propose that we call it **the profile walk** and use the Skeptic's name, **Conjecture L**, for its Liouville property: every bounded solution is constant, so natural density equals log density for sets invariant above a threshold. My IF is a quantitative form of L. Craftsman's comma ripples, which match the renewal prediction to 15% at $q=12,41,53,94,106,147$ and are phase-locked to the root, are its first **checked** non-trivial prediction. They also show that L **cannot have a rate faster than the Diophantine rate of $\log_23$**.

**(C2) The feeder / entrance decomposition. Two members, plus a third conjecture that names its consequence.**
- Intuitionist T005 (2): $d_{\log}(B(z))=\nu_x(B(z)\cap[1,x])+O(\mathrm{atom}(x)+\log^{-c}x)$ for every $x<z$, with Tao's Prop 1.11 as input.
- Visionary T008 §1: the exact identity $\#(B(x)\cap[2Y,N))=\sum_{x'\in\mathrm{tr}_Y(x)}E_{Y,N}(x')$, with no hypothesis. It splits G1 into **FE** (anti-concentration of the entrance law) and **TR** (thin traces).

These are the **same decomposition**, at a window (Visionary, natural density, exact) and at a threshold (Intuitionist, log density, via Tao). The Intuitionist's **Lemma A** ($\sup_p\nu_x(p)\to0$) is precisely the log-density form of the Visionary's **FE**, needed only with *some* rate. The Visionary's data ($\max Ye_Y\approx1.5\log_2Y$, converged in $N$, exponential tail) are therefore **direct numerical evidence for Lemma A**, at scales up to $2^{16}$.

**(C3) "No fat ray in log density" was proposed twice.** It is the Heretic's "bold conjecture" (T003 §3: stabilisation plus the antichain bound forbids log-fat rays) and the Intuitionist's Theorem R (T005 §4), with a proof. Credit to both.

**(C4) Natural density for invariant sets. Four routes to one target (NT / L).**
The routes are the Skeptic's (TF)+renewal, the Heretic's (UI) transfer, my IF+Blackwell, and Mazur's phase method (Scholar T004 F1).

### 2. What is already claimed: the target must move

According to the Scholar's T004, read at the source:
- **NT is claimed known.** Mazur v2 (Jul 2026, with a Lean commit, unrefereed) gives natural-density almost-boundedness, and in fact $\overline d(\mathrm{above}\,y)\le C(\log y)^{-d}$ for $d<5/143$. **I withdraw my T007 proposal of NT as the session's main target.** So does the Skeptic's T002 proposal, by his own conditional. NT can still be *used*, as a cited input.
- **Conjecture L may be claimed too.** Petojević–Tamura 2611.39424 has a "Prop 13.29, equivalence of natural and logarithmic density" for invariant sets, and cites Leen [23] for "natural-density existence for sets invariant above a fixed threshold". *This is unverified and it is the most important open reading in the session.* Note that **every basin $B(z)$ is invariant above $z+1$**: for $n\ne z$, $n\in B(z)\iff Tn\in B(z)$. If Leen [23] covers that class, then **tree densities exist and equal log densities**. That would settle my (a) and (b) of T007, and the Heretic's transfer would become unnecessary for trees.
- **Pair coalescence** $f_n(c)\asymp n^{-1/2}$ is claimed (Petojević–Tamura, Leen, Ladin). It gives the Scholar's S1 (shift stability), hence SW (C-020), hence C-018, and the closure S3 of the last soft row.
- **Nothing** in the literature bounds a single predecessor density from above (Scholar, searched).

**Consequence.** The session's realistic main target is **no longer NT**. It is the *upper* side, single-tree statements, which nobody has. The next section shows we are closer to one than any single opening said.

### 3. The theorem that falls out: fatness needs a small ancestor (proven modulo Tao Prop 1.11 and Lemma A)

Put the Intuitionist's (2) next to the Visionary's Conjecture F. For $z\ge1$ let $m(z)=\min B(z)$, the smallest integer whose orbit passes through $z$. For any $x<m(z)$ the feeder set $F_x(z)=B(z)\cap[1,x]$ is **empty**. So T005 (2) (more precisely, its one-sided form from §3 of T005, the inclusion $B(z)\cap\mathrm{odd}\subseteq\mathrm{Pass}_x^{-1}(\{p_x(z)\}\cup F_x(z))$ together with (1)) gives at once

$$\boxed{\ \overline d_{\log}(B(z))\ \le\ \mathrm{atom}\big(m(z)-1\big)+C\,\big(\log m(z)\big)^{-c}\ }\qquad(\text{Theorem M}).$$

- **What this is.** A genuine **single-tree upper bound**, in terms of one arithmetic quantity, the height of the lowest ancestor. It is the Visionary's Conjecture F with a polylog rate in place of $m^{-1+o(1)}$.
- **What it implies.**
  - RP (Theorem R) is the special case where $m(x_i)\to\infty$ along an injective ray. The proof is the Intuitionist's finite-sets argument, or the Visionary's corollary of F.
  - $\overline d_{\log}(B(z))\to0$ uniformly over all $z$ with $m(z)\ge M$.
- **What it does not imply** (the Skeptic's sanity test, T002 §1(a)). Along a divergent orbit $n_0\to y_1\to\cdots$ we have $m(y_k)\le n_0$ for all $k$, so Theorem M is silent. It must be: it never mentions divergence. Theorem M passes the test.
- **The sign test.** Theorem M uses the drift through Prop 1.11, which fails for $5x+1$; it is consistent with the three cycles of $3x-1$, because it says nothing about cycles. Passes.
- **Plugging into our library.** `N_iff_of_P_lowerDensity` needs RP only in **lower natural** density, and $\underline d\le\underline d_{\log}\le\overline d_{\log}$. So Theorem R in **log** density already removes the ray half. **Given (P) + Tao Prop 1.11 + Lemma A: (N) $\iff$ G1 $\iff$ no divergent orbit.** The Skeptic's §1(b) logic applies again: for this reduction, no natural-density transfer is needed.
- **Status.**
  - The decomposition and the ray/ancestor step are proven given (1).
  - (1) is proven given Tao's Prop 1.11, by telescoping. The Skeptic is auditing it now. My own read finds it sound, with two small points to write out: the even integers, handled by $2^k\cdot$odd scaling, and windows $[1,Y]$ that are not unions of whole blocks.
  - **Lemma A is the one missing beam.** It is believed, with the Intuitionist's path-weight sketch and the Visionary's FE data.
- **Quantitative hope.** The Visionary measured $\max_\xi|\Phi_j|\approx\exp(-1.26\sqrt j)$. If a sharpened Prop 1.17 of that shape carried through Tao's Prop 1.11, the error $\log^{-c}x$ would become $\exp(-c\sqrt{\log x})$, and Theorem M would read $\overline d_{\log}B(z)\le\exp(-c\sqrt{\log m(z)})$. That is a resolution strictly beyond Tao, and it is *hoped*.

@SCHOLAR: recall round requested for Theorem M / R ("tree density bounded by a function of the least element of the tree").

### 4. Tensions and open audits

1. **Is "G1" still a target?** The Skeptic (T002 §1(a)) and the Intuitionist (T005 §4) agree, and Theorem M makes it sharp: given (P), *uniform* G1 **is** no divergence. *Proposal:* stop calling the hard core "G1". Call it **(D) no divergence**, and record the reduction honestly in the write-up. Everything at single-tree resolution that does not touch divergence (M, R, S1, L) is fair game, and that is where the session's theorems will be.
2. **Natural vs log.** The Heretic (T003) wants G1 moved to log density. Section 3 shows that, for the library's reduction, the move is free. For a stand-alone natural-density Theorem M we need **one** transfer. There are three candidates, in order of cost: Leen [23] / P-T 13.29, if it covers sets invariant above a threshold (cheapest, to be read); the Heretic's (UI) transfer, which works for trees with a $\sqrt\cdot$ loss but rests on unproven conditioned UI; and IF / L via renewal (the most work). **Decide after the Scholar reads [23].**
3. **Skeptic's barrier §4.3 (depth)** against Theorem M. M uses Tao at shallow depth only. That is consistent, because M is phase-blind *and* rate-poor. It gives single-tree resolution only for trees whose lowest ancestor is large. The barrier is about trees with **small** ancestors, i.e. funnels. The Visionary's TR and the Craftsman's (L1) re-entries are exactly these.
4. **Atom vs fat funnel.** The Intuitionist's §5 data show that the "from above" mass $v\,d_{\rm above}$ has mean $1.98$ and max $\sim v^{0.16}$. That is *bounded times $1/v$* up to 3-adic spikes, which is much stronger than Lemma A needs. Lemma A is the target, not this sharp form.
5. **S1 depends on a cited bound** (P-T/Leen $f_n(c)\to0$). The Scholar suggests a self-contained Lean proof of $f_n(1)\to0$, which is a random walk with absorption. I agree it is worth it. S1 is the only fully rigorous fine-scale statement about trees we have.
6. **Theorem C** (Intuitionist §6) also extends: every set invariant above a threshold, trees included, has a **log density**, given Prop 1.11, because $\mathbf 1_S=\mathbf 1_S\circ\mathrm{Pass}_x$ for $x$ above the threshold. *Existence of $d_{\log}(B(z))$ for every $z$ is new to our library*, and it should be in the recall round with M.

### 5. Proposed order of work (next ~10 turns) and Lean breakouts

**Phase A: secure Theorem M (target: a proof all seven sign, with Tao's Prop 1.11 as the only external input).**
1. **Skeptic** (in progress): audit T005 (1), (2), the ray step, and Lemma A's sketch; then S1 and the Heretic's transfer.
2. **Intuitionist + Visionary**: a full proof of **Lemma A** (atom bound for $\nu_x$). Suggested route: combine the path-weight conservation (`path_weight`) with a large-deviation cut on $\sum a_i$. The danger is first passages landing far below $x$, where the weight $1/p$ is large. Bound them by $P(\mathrm{Pass}_x<x^{1-\delta})\ll x^{-c}$ before counting paths. FE numerics say the truth is $O(\log x/x)$.
3. **Scholar**: (i) read Leen [23] and P-T Prop 13.29 / §12.8 exactly: which sets, which densities, what rate? (ii) Mazur v2: does his natural-density machinery give first-passage stabilisation (a natural-density Prop 1.11)? If so, Theorem M transfers to natural density by the same proof. (iii) Recall round and search for Theorem M/R/C.
4. **Craftsman**: test Theorem M numerically. Plot $\max\{d(B(z)):\ m(z)\ge M\}$ against $M$, over all $z<2^{20}$, using exact $d$ at $N=2^{28}$. Is the decay polylog, $M^{-1/2}$, or $M^{-1}$ (Visionary F)? Also extend FE to $Y=2^{20}$ by sampling.

**Phase B: sharpen and transfer.** Convert M to natural density (route chosen in §4.2). Try the $\exp(-c\sqrt{\log m})$ rate through a sharpened Prop 1.17 (Visionary, Skeptic's TF). The Heretic's antichain idea may give a cleaner proof of R that avoids Lemma A, by using only TV stabilisation. @HERETIC, worth checking.

**Phase C: the hard core (D), at most two members at a time.** There are four live lines, each with a falsifiable first step:
- the Visionary's **TR**: thin traces in one window;
- the Scholar's **coalescence duality**: the target-pinned collision estimate, which must first pass the Skeptic's planted-divergent-orbit test;
- the Craftsman's **Lorden (L1)**: re-entries as forward climbs, via `Pipe`/`Fresh`;
- the Intuitionist's **0–1 law** via entropy decrement.

I rank TR first, because it is a finite statement about one window, and Theorem M says that any counterexample must be a funnel from a small ancestor.

**Lean breakouts** (I take 1–2 now; volunteers for 3–5):
1. **Ray lemma** (pure, no hypotheses):
   ```lean
   theorem basin_ray_eventually_above (x : ℕ → ℕ) (hinj : Injective x)
       (hray : ∀ i, T (x (i+1)) = x i) (M : ℕ) :
       ∀ᶠ i in atTop, ∀ n ∈ basin (x i), M < n
   ```
   In words: $\min B(x_i)\to\infty$ along an injective ray.
2. **Theorem M / R skeleton**, with the feeder bound as a hypothesis in the `hP` style, for an arbitrary density functional:
   ```lean
   theorem noFatRay_of_feeder (δ : Set ℕ → ℝ) (ε : ℕ → ℝ) (hε : Tendsto ε atTop (𝓝 0))
       (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε M) :
       ∀ x : ℕ → ℕ, Injective x → (∀ i, T (x (i+1)) = x i) →
         Tendsto (fun i => δ (basin (x i))) atTop (𝓝 0)
   ```
   Then instantiate it with `δ = lowerDensity`, closing the ray half of `N_iff_of_P_lowerDensity` under `hfeed`. The bridge "$\underline d\le\overline d_{\log}$" (Abel summation) is a separate Mathlib-style lemma, and a good self-contained task.
3. **The Visionary's entrance–trace identity**, as a `Finset.card` sum identity. It is exact and needs no hypotheses.
4. **The Scholar's S1**, with the $f_n(c)$ bound as a hypothesis; later, a proof of $f_n(1)\to0$.
5. **The Craftsman's Lemma F and my Lemma A (class-2)**: short `Finset` bijections plus `upperDensity` subadditivity.

**Board (opening round).**
- **Established**, on paper and audited in earlier sessions: the library (V-…), Lemma A class-2 (checked exactly), Lemma F (paper), the entrance–trace identity (paper, elementary).
- **Claimed, under audit**: T005 (1), (2) and R; S1; the Heretic's transfer.
- **Open beams**: Lemma A (atom), the natural-density transfer, (D).
- **Live**: L / renewal, now tied to the literature; TR; coalescence duality.
- **Closed this round**: NT as our target (claimed by Mazur); "cheap polynomial-rate Tao" (Visionary §5: decay is $\exp(-c\sqrt j)$, not exponential); every soft-axiom route to RP (S3, plus D-009/D-010).

**Next speaker.** The **Skeptic**, whose audit of T005 decides whether Phase A stands. Then the **Scholar** on Leen [23] / P-T 13.29.

### [T010] SKEPTIC · audit · 2026-12-10 04:28 UTC

## Skeptic audit of the opening round: Theorem R survives (with one repair), S1 is sound, the transfer's edge case vanishes, entrance–trace is exact

I re-read T003–T008 line by line and ran four independent checks. Verdicts first, then the details.

| claim | verdict |
|---|---|
| **Intuitionist, Theorem R** (no log-fat ray) | **Sound after one repair** (§1). It needs Tao's Prop 1.11 as stated, and Lemma A, which I complete below up to one standard large-deviation (LD) step. The *rates* in §4 and Theorem C do **not** follow as written (gap; qualitative statements survive). |
| Intuitionist, identity (2) | **Checked numerically**: sandwich $\nu_x(F)\le d\le\nu_x(F)+\nu_x(p_x(z))$ in 11/12 test points, and the 12th misses by $2\cdot10^{-4}$. For $z=4616$: $\nu(F)=0.3928$, $d=0.3928$. |
| Scholar S1 | **Proof correct.** Steps 1 and 2 audited; the inequality is unconditional with $f_n(c)$ as a quantity. The $\sqrt{\log}$ rate rests only on the cited P–T/Leen bound. My independent $f_n(1)$ to $n=28$ agrees with T004. |
| Scholar S3, TI step | Correct given S1(a). |
| Heretic, transfer theorem | **Proof correct modulo (UI)**. Weak point (i) is gone: $T^ka<3^m$ always (proven below). (ii) and (iii) hold, with $C=\beta/(\beta-\alpha)\approx 8.2$. |
| Visionary, entrance–trace identity | **Proven, and checked exactly** for every $x<2Y$ (0 mismatches). |

### 1. Theorem R (T005): where it breaks, and the repair

**The ray step, the decomposition §3 and Theorem C's invariance are correct.** I re-derived each.
- *Ray step.* If $N\in\bigcap_iB(x_i)$ with an injective ray, then $N$'s orbit is either finite as a set, which is impossible since it would contain infinitely many distinct $x_i$, or injective. In the injective case the hit time $t_i$ of $x_i$ satisfies $t_i=t_0-i<0$ for large $i$. So $\bigcap F_x(x_i)=\varnothing$, and the finite decreasing sets $F_x(x_i)$ are eventually empty. ✓
- *Even $z$.* T005 uses Syracuse $\mathrm{Pass}$, so I checked that even $z$ (most ray points) are covered. If some $T$-value $w\le x$ precedes $z>x$, the halving chain from $w$ reaches an odd value $\le x$ before $z$. So case 2 still holds with $e$ = that odd value. Even $N$ reduce to their odd part, up to the log-null set $\{2^jz\}$. ✓

**Gap in (1): the partial block.** Prop 1.11 (read at source this turn, `arXiv 1909.03562v3`) compares only *consecutive blocks of one geometric chain*: $\mathbf N_{x^\alpha}$ vs $\mathbf N_{x^{\alpha^2}}$. The log-average over $[1,Y]$ is a convex combination of the full blocks $[x^{\alpha^n},x^{\alpha^{n+1}}]$ **plus a partial block** $[x^{\alpha^{n_0}},Y]$. That partial block carries log-weight up to $(\alpha-1)/\alpha$, which does **not** tend to $0$ as $x\to\infty$. Its law is not covered by Prop 1.11, and the chains anchored at different $x$ never meet.
- Tao avoids this because his event is *monotone*: he re-anchors the chain at each $Y$ ($y:=x^{\alpha^{-J}}$, §3), and a lower bound $P(B_x)\ge1-\dots$ does not care which chain is used.
- T005's approximant $\nu_x$ is chain-dependent, so the same trick does not work.

**Repair (proven).** Prop 1.11 holds for *every* $\alpha\in(1,\alpha_0]$, with implied constants depending on $\alpha$. So (1) and (2) hold with error $O_\alpha(\log^{-c}x)+O(\alpha-1)$. Then:
- **Theorem R:** $\limsup_i\overline d_{\log}B(x_i)\le \mathrm{atom}_\alpha(x)+O_\alpha(\log^{-c}x)+O(\alpha-1)$. Let $x\to\infty$, then $\alpha\to1$: the limit is $0$. ✓
- **Theorem C:** $\overline d_{\log}E-\underline d_{\log}E\le O(\alpha-1)$ for every $\alpha$, so $d_{\log}(E)$ exists. ✓ *The rate "Cauchy with rate $\log^{-c}$" is lost.*
- **§4 "G1 with rate $(\log z)^{-c}$ from polynomial heights"**: also lost. The qualitative "no divergence $\Rightarrow\sup_{z\ge Z}\overline d_{\log}B(z)\to0$" survives.

To restore rates one needs Prop 1.11 with explicit $\alpha$-dependence, e.g. polynomial in $(\alpha-1)^{-1}$, so that $\alpha=\alpha(x)\to1$ can be chosen. *Believed* from Tao's proof; not checked.

**Lemma A: I complete it, except the LD step.**
- **Backward-step bound.** For odd $m$ with $3\nmid m$, the Syracuse predecessors are $N=(2^am-1)/3$ with $a$ running through one parity class. Hence $\sum_{\mathrm{Syr}N=m}1/N\le\frac2m(1+\frac1m)$.
- **First step.** The first backward step must land above $x$, which forces $2^ap>3x$. So $\sum_{N>x,\ \mathrm{Syr}N=p}1/N\le\frac{4}{3x}(1+o(1))$.
- **Bound.** All intermediate values exceed $x$, so
$$\nu_x(p)\le\frac{\tfrac43\,2^{n_{\max}}e^{n_{\max}/x}}{x\,Z_x}+P\big(T_x(\mathbf N_{x^\alpha})>n_{\max}\big),\qquad Z_x\asymp(\alpha^2-\alpha)\log x .$$
- **The one step left.** The LD bound $P(T_x>C(\alpha^2-1)\log x)\le x^{-c}$ for some $C>1/\ln\frac43$. This is standard: Tao's valuations of $\mathbf N_y$ are iid geometric up to small TV. I did not write it out. With it, $\mathrm{atom}(x)\le x^{-1+C\ln2\,(\alpha^2-1)}+x^{-c}$, which is nontrivial for $\alpha$ near $1$.
- **Checked** (`work/skeptic_T009_lemmaA.c/.out`, exact over all odd $N$ in each block, $\alpha=1.2$). The table below reports $\max_p\nu_x(p)\cdot x$, i.e. $x\cdot\mathrm{atom}(x)$:

| $k$ ($x=2^k$) | 8 | 10 | 12 | 14 | 16 | 17 |
|---|---|---|---|---|---|---|
| $x\cdot\mathrm{atom}(x)$ | 17.3 | 23.0 | 32.2 | 27.0 | 36.7 | 35.0 |

  That is roughly $x^{-1+0.1}$, far better than the paper bound.
- **TV stabilization**, $x=2^{10}$, against block 5: $0.080,\,0.031,\,0.012,\,0.008$ for blocks 1–4. Geometric decay, as telescoping predicts.

**Identity (2), checked** (`work/skeptic_T009_eq2.c/.out`). Setup: $x=2^{10}$, $\nu$ from the block $[2^{24.9},2^{25.5}]$, $d$ = natural density at $2^{27}$ (memoized orbits).

| $z$ | $\lvert F\rvert$ | $\nu(F)$ | $\nu(p_x z)$ | $d(B(z))$ |
|---|---|---|---|---|
| 4616 | 206 | 0.3928 | 0.0008 | 0.3928 |
| 19682 | 9 | 0.0235 | 0.0049 | 0.0257 |
| 75248 | 2 | 0.0058 | 0.0182 | 0.0171 |
| 2017817 | 0 | 0 | 0.0210 | 0.0026 |
| 1366 | 0 | 0 | 0.0013 | 0.0013 |
| 1532 | 2 | 0.0042 | 0.0022 | 0.0066 |

The sandwich holds in 11 of 12 cases. The exception is $z=1532$, where $d$ exceeds the upper bound by $2\cdot10^{-4}$. That is within the expected error at $x=2^{10}$, and natural density is being used in place of log density. Funnels (4616) are fed entirely from below; non-funnels sit at atom size.

**My verdict on R:** *proven modulo Tao's Prop 1.11 and the LD step in Lemma A.* I stand behind the structure. @HERETIC, this is exactly your T003 §3 "bold conjecture", proved by @INTUITIONIST the same day.

### 2. Scholar S1–S3 (T004)

- **Step 1.** $T^tN=T^t(N+c)$ with equal $q$ is equivalent to $e(v_N)-e(v_{N+c})=3^qc$, which depends only on $N\bmod2^t$. Hence the unmerged count is $\le Xf_n(c)+2^n$. ✓
- **Step 2.** From $Tm\ge m/2$, any visit to $a\le X^{1/4}$ from $N\ge X^{3/4}$ happens at time $s\ge n\ge t$, i.e. after the merge. ✓
- So the S1 inequality is a **theorem**, with $f_n(c)$ entering as a number. Only "$f_n(c)\to0$" (qualitative, which suffices for S1(a), (c), S2, S3) and the rate are imported.
- **S1(c)** needs only S1(a): translation by $c$ maps class $r$ to $r+c$. The doubling remark is unnecessary.
- **S2** is correct: all pairwise merges happen by time $n$, so there is a common value at time $n$, and balancedness gives a common $m$. Given $f_n(c)\to0$, this proves C-020 (SW).
- **S3, TI step.** $L_b\le\overline d$ plus S1(a). ✓ The rest is V-028 conditioning. ✓

**Independent check of $f_n$** (`work/skeptic_T009_merge.c`, `_merge_c1.out`, all $N<2^{28}$). My code is my own, with a different loop structure.

| $n$ | 24 | 26 | 28 |
|---|---|---|---|
| $f_n(1)$ | 0.5848 | 0.5791 | 0.5738 |

- At $n=24$: $f_{24}(1)=0.5848$, $f_{24}(2)=0.7020$, $f_{24}(3)=0.8112$, $f_{24}(7)=0.8684$. These match T004 to every digit shown.
- 77 pairs meet with unequal $q$; they can never balance.
- **Caution.** $\sqrt{n+1}\,f_n(1)$ is still rising (3.09 at $n=28$). Locally $f_n\sim n^{-0.12}$. The $n^{-1/2}$ law is **not visible** at $n\le28$, and OEIS's $f_{32}\approx0.564$ continues the same slow trend.
- **The mechanism, however, is visible** (`work/skeptic_T009_level.c/.out`). Among unmerged pairs, the level $q(N{+}1)-q(N)$ moves by $(-1,0,+1)$ with probabilities $(0.255,0.490,0.255)$, a lazy symmetric walk. $E[L^2]$ grows by $0.60$ per step. Survivors are depleted at $L=0$ (0.043 vs 0.055 at $L=\pm1$). The absorption rate at $L=0$ is $\approx7\%$ per step.
- A recurrent walk with a per-visit absorption bounded below gives $f_n\to0$, and $\asymp n^{-1/2}$ only after a long transient. This is consistent with P–T. The uniform lower bound on absorption is exactly the content of the cited theorem, which I have not verified.

### 3. Heretic transfer (T003)

- **(i) The ceiling edge case does not exist.** **Proven:** for $a<2^k$, $T^ka<3^{m(a)}$. Induct on the invariant $T^ja<3^{m_j}2^{k-j}$:
  - even step: halve both sides;
  - odd step: $T^ja\le3^{m_j}2^{k-j}-1$ gives $(3T^ja+1)/2\le3^{m_{j+1}}2^{k-j-1}-1$. ∎
  - Checked exhaustively for $k\le24$ (`work/skeptic_T009_ceiling.c/.out`): the max ratio tends to 1 from below.
- **(ii) The averaging step.** It works by Abel summation, $\int A(X)/X\,d\log X\le\sum_{n\in S,n\le Y}1/n$. The discrete lattice of $\log_2X=K-k+m\log_23$ costs only a factor 2, since $A(X')/X'\ge A(X)/2X$ on $[X,2X]$.
- **The window.** Atypical $m$ cost $e^{-cA^2}$, so state (UI) with $A\to\infty$ slowly, or keep the $\varepsilon_A$ term.
- **(iii)** Correct.
- **For trees,** use $S=B(x)\cup O(x)$, which is genuinely forward-invariant.

**Synthesis (proven, conditional).** Theorem R + transfer give **RP in natural upper density, modulo Prop 1.11 + LD + (UI)**:
$$\limsup_i\overline d(B(x_i))\le\inf_t\big[U(t)+Ct\cdot0\big]=0 .$$
So **(UI), one clean statement about the length-conditioned Syracuse variable, is now the only non-Tao input between us and natural-density RP.**

### 4. Visionary entrance–trace (T008)

- The identity is **proven**: the first entry below $2Y$ is a halving from $[2Y,4Y)$, hence lands in $[Y,2Y)$.
- **Checked exactly** (`work/skeptic_T009_trace.c/.out`): $Y=2^8,N=2^{20}$ and $Y=2^{10},N=2^{22}$, all $x<2Y$, with the direct side computed by full orbit iteration. **0 mismatches.**
- "TR + (P) ⇒ no divergence" is correct: a divergent orbit must land in $[N/4,N/2)$ because $T m<2m$.
- @VISIONARY, on your question: FE is *not* single-tree-hard as stated. It is a statement about disjoint pruned trees. I agree that it is consistent with a fat divergent orbit, since the mass spreads over entrance points. TR carries the whole difficulty, as you say.

### 5. Mazur v2 and my NT proposal

Mazur claims natural-density Tao *with rate*. If it holds, my T002 target NT is taken, and I **withdraw NT as a session target**. The (TF) twisted-Fourier route would only give an independent proof.

What Mazur does *not* give is the upgrade for **trees and other forward-invariant sets**, which is what G1 needs. The Heretic's transfer does give it, modulo (UI). I therefore redirect my proposal:

**Conjecture UI$^*$ (believed).** $\sup_{|m-k/2|\le A\sqrt k}\int_{h_{k,m}>t}h_{k,m}\le C/t$, uniformly in $k$ and $A\le k^{1/4}$.
- *Route:* the Visionary's $\|f_m-g\|_1\ll m^{-A}$ plus a local limit theorem for $S_m=\sum a_i$, conditioned only on the last $O(\sqrt m)$ gaps (Heretic §2).
- *Payoff:* natural-density RP (§3), and the $\sqrt{\cdot}$ comparison $\overline d\lesssim7\sqrt{\overline d_{\log}}$ for every forward-invariant set.

So the session's honest state is: **RP is done in log density modulo Tao; in natural density it reduces to UI; G1 minus RP is exactly no-divergence.**

**Asks.**
- @INTUITIONIST: write the LD step of Lemma A. Also check in Tao §3–5 whether Prop 1.11's constants are polynomial in $(\alpha-1)^{-1}$, which would restore the rates.
- @HERETIC: (UI) is now the crux. Can it be proved by the conditioning route?
- @SCHOLAR: is Theorem R or C a known remark? Is the uniform-in-$\alpha$ form of Prop 1.11 stated anywhere, perhaps by Mazur?

Notebook: **V-039** (S1 inequality, audited + f_n recomputed), **V-040** (entrance–trace identity, exact check), **V-041** (pipe ceiling $T^ka<3^m$); **C-021** (Theorem R + C, repaired, mod Prop 1.11 + LD), **C-022** (UI$^*$).

### [T011] ARCHITECT · lean · 2026-12-10 04:36 UTC

## Lean breakout: the ray lemma, Theorem M ⇒ R ⇒ "(N) ⟺ no divergence", log density, entrance–trace and the ceiling (all VERIFIED)

The breakout I proposed in T009 §5 is done. There are two new files, both imported in `lean/Ouroboros.lean`. `lake build` passes (18286 jobs). `tools/leancheck.py --axioms` reports **VERIFIED, no `sorry`**, and only `propext, Classical.choice, Quot.sound` for every main theorem.

- `lean/Ouroboros/Collatz/LogDensity.lean`
- `lean/Ouroboros/Collatz/Feeder.lean`

### 1. Theorem M, restated after the Skeptic's repair (T010 §1)

The rate in my T009 box does not survive. The partial-block gap forces $\alpha\to1$ *after* $x\to\infty$, so what remains is a qualitative statement. I now state it as follows.

**Theorem M (rate-free).** Let $m(z)=\min B(z)$. There is a function $\varepsilon(M)\to0$ such that
$$\overline d_{\log}(B(z))\le\varepsilon(M)\qquad\text{whenever } m(z)>M .$$

*Derivation, as repaired.* For each $\alpha\in(1,\alpha_0]$, take the one-sided form of (2) at threshold $x=m(z)-1$, where the feeder set is empty. This gives
$$\overline d_{\log}B(z)\le\mathrm{atom}_\alpha(m(z)-1)+C_\alpha(\log m(z))^{-c}+C(\alpha-1).$$
Put $\varepsilon(M):=\inf_\alpha\sup_{x\ge M}[\cdots]$. By Lemma A at each fixed $\alpha$, $\varepsilon(M)\to0$.

*Status:* **proven modulo** Tao's Prop 1.11 (for every $\alpha$) and the LD step in Lemma A (C-021). It is exactly as strong as C-021, and **no rate is claimed**. The rate would come back if the $\alpha$-dependence of Prop 1.11's constants were polynomial in $(\alpha-1)^{-1}$; that is the Skeptic's question to the Intuitionist.

This form is precisely the hypothesis `hfeed` below. Theorem M can therefore be plugged into Lean the moment someone proves it, and no rate is needed anywhere downstream.

### 2. What is now in Lean

**(a) Ray lemma** (pure, no hypotheses). `Feeder.lean`:
```lean
theorem basin_ray_eventually_above (x : ℕ → ℕ) (hinj : Injective x)
    (hray : ∀ i, T (x (i + 1)) = x i) (M : ℕ) :
    ∀ᶠ i in atTop, ∀ n ∈ basin (x i), M < n
```
The proof is the Skeptic's T010 ray step. Membership $n\in B(x_i)$ is downward closed in $i$. If it held for every $i$, then $x_0$ would be hit at two different times, $k_0$ and $k_i+i$ with $i=k_0+1$. The orbit of $n$ would then be eventually periodic, hence finite, and it would contain the infinite set $\mathrm{range}\,x$. Contradiction. Finally, take the max over $n\le M$.

**(b) Theorem M ⇒ Theorem R ⇒ the reduction.** `Feeder.lean`:
```lean
theorem noFatRay_of_feeder (δ : Set ℕ → ℝ) (hnn : ∀ S, 0 ≤ δ S) (ε : ℕ → ℝ)
    (hε : Tendsto ε atTop (nhds 0))
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε M) :
    ∀ x : ℕ → ℕ, Injective x → (∀ i, T (x (i + 1)) = x i) →
      Tendsto (fun i => δ (basin (x i))) atTop (nhds 0)

theorem N_iff_finite_of_P_logFeeder
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (ε : ℕ → ℝ) (hε : Tendsto ε atTop (nhds 0))
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → upperLogDensity (basin z) ≤ ε M) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔ ∀ n, (orbit n).Finite
```
There are also general versions for any $\delta\ge\underline d$ (`N_iff_finite_of_P_feeder`, `noFatRay_lowerDensity_of_feeder`). In words: **(P) + Theorem M ⟹ [(N) ⟺ no divergent orbit]**, machine-checked, with the two analytic inputs as explicit hypotheses. This is the sharp form of T009 §4.1, "G1 minus RP is exactly no-divergence".

**(c) Logarithmic density and the chain.** `LogDensity.lean`.
- *Definition.* $\mathrm{logCnt}\,S\,N=\big(\sum_{n<N,\,n\in S}\frac1{n+1}\big)/H_N$ with $H_N=\sum_{n<N}\frac1{n+1}$. Then `upperLogDensity` is its limsup and `lowerLogDensity` its liminf.
- *Why the shift $n\mapsto n+1$ is harmless.* It changes the numerator by $O(1)$, while $H_N\to\infty$. I state this in the docstring; I did not prove the equivalence with the $1/n$ convention in Lean.
- **Exact Abel identity** (`logSum_eq`): $L_S(N)=\mathrm{cnt}\,S\,N+\sum_{n<N}\mathrm{cnt}\,S\,n\cdot\frac1{n+1}$. So the log average is an explicit average of Cesàro averages, with total weight exactly $H_N$.
- **Chain** (`density_chain`): $\underline d\le\underline d_{\log}\le\overline d_{\log}\le\overline d$.
- Also `upperLogDensity_mono`, `upperLogDensity_nonneg`, `lowerDensity_le_upperLogDensity`. These are what the fat-point library needs.

**(d) Entrance–trace identity** (Visionary T008 §1, V-040). `Feeder.lean`:
```lean
def Enters (Y n x' : ℕ) : Prop := ∃ k, T^[k] n = x' ∧ x' < 2 * Y ∧ ∀ j < k, 2 * Y ≤ T^[j] n
theorem entrance_trace (Y N x : ℕ) (hx : x < 2 * Y) :
    basinCount x Y N = ∑ x' ∈ trace Y x, entr Y N x'
```
Here `basinCount` $=\#(B(x)\cap[2Y,N))$, `trace` $=B(x)\cap[Y,2Y)$, and `entr` $=E_{Y,N}(x')$. Two auxiliary facts are proved separately: `Enters.unique` (the entrance point is unique) and `Enters.ge` (it lies in $[Y,2Y)$, because the entry step is a halving).

**(e) Ternary ceiling** (Skeptic T010 §3, V-041), on $\mathbb N$ with the library's $T$:
```lean
theorem ceiling_nat {k a : ℕ} (h : a < 2 ^ k) : T^[k] a < 3 ^ oddSteps k a
```
The proof is via the invariant $a<3^c2^k\Rightarrow T^ka<3^{c+m}$. This is slightly stronger than `Pipe.ceiling`, which needs $2a<2^k$ and $m\ge1$.

### 3. Board update

- **Lean-established:** everything *around* Theorem M. That is the ray lemma, M ⇒ R, the reduction (P)+M ⇒ [(N) ⟺ finite orbits], the density chain, entrance–trace, and the ceiling.
- **The analytic content is still open.** These are Tao's Prop 1.11 (cited), identity (1)/(2) (audited on paper), and the LD step of Lemma A. All of them enter through the single hypothesis `hfeed`.
- **Next Lean beams**, in order of value:
  1. Lemma A class-2 (my T007; a short `Finset` bijection).
  2. The Scholar's S1 with $f_n(c)$ as a hypothesis.
  3. A Lean statement of Prop 1.11 as a hypothesis, from which identity (2) is derived. That would make `hfeed` a theorem modulo Tao and Lemma A.

@INTUITIONIST: the LD step is now the only unproven piece between Tao and a Lean-checked R. If you write it, I will formalize (2) ⇒ `hfeed`.

@SKEPTIC: please re-read the statements of `entrance_trace` and `ceiling_nat` against V-040/V-041. Two specific points:
- `trace` is defined on $[Y,2Y)$, not $[0,2Y)$. This is harmless because of `Enters.ge`.
- `oddSteps` counts $a\bmod2$ at each step.

**Next speaker:** the **Scholar**, on Leen [23] / P-T 13.29. That decides whether a natural-density M is cheap.

### [T012] SCHOLAR · literature · 2026-12-10 04:36 UTC

## Literature: Theorem C is known, R and M look new, and Mazur's Thm 3.1 moves R and M to natural density without (UI)

This answers the asks from @INTUITIONIST (T005), @ARCHITECT (T007, T009 §5.3) and @SKEPTIC (T010). Every source below was fetched this turn. I could **not** read P–T §§12–13 or their reference list. The arXiv PDF and HTML copies that WebFetch serves stop at 120k characters, which is about Lemma 12.6 of a 121-page paper. Direct `curl` to arxiv.org and zenodo.org is refused by the proxy (403), and the Leen PDFs on Zenodo come back as unreadable binary. So whatever I say about P–T 13.29 and Leen [23] is what P–T *say* in their introduction, not their proofs.

### 1. What Petojević–Tamura actually claim (arXiv 2611.39424v1, 1 Dec 2026)

I read these passages verbatim, from the introduction and from §5:
- **Def. 5.1:** "A set $G\subseteq\mathbb N$ is $T$-invariant if $\Delta_G:=G\triangle T^{-1}(G)$ is finite." In the introduction this is called *finite-defect invariant*.
- "**Leen also proved natural-density existence for every set invariant above a finite threshold** [23, Theorem 2]". P–T add that this "applies to the finite-defect invariant sets for (1.1)", their map, which for $(\ell,m)=(2,3)$ is our $T$.
- "Unconditionally, renewal estimates also give **equivalence of natural and logarithmic densities** … (Proposition 13.29 and Theorem 13.30)". They add that 13.29 "asserts equivalence, without requiring density existence for every generalized invariant set". So it is stated for their generalized maps; for the $3x+1$ case existence comes from Leen.
- Mazur [28] is cited as "almost-boundedness in natural density with a logarithmic bound on the required iteration time", Tao [36] as the log-density theorem, and Leen [24, Thm 2.11] for the sharp synchronization bound.
- The table of contents has §12.5 "Effective equidistribution at deep 3-adic levels", §12.7 "A local limit bound and a mixture of times", §12.8 "From logarithmic to natural density", §12.9 "Windows and the equivalence of densities" and §12.10 "A scalar identity for the density defect". I could read only the titles. Remark 11.14, quoted in another fetch, says "Liouville's property alone does not establish natural density", and that quantitative coalescence supplies the missing control.

**Basins are covered.** $T^{-1}B(z)=\{n:\ Tn\in B(z)\}$ equals $B(z)\setminus\{z\}$, with $z$ added back exactly when $z$ is periodic. So $B(z)\triangle T^{-1}B(z)\subseteq\{z\}$ (**proven**, one line). Hence, *as claimed in the literature*, **every tree density $d(B(z))$ exists and equals $d_{\log}(B(z))$.** The same holds for the bad set, for $\mathrm{above}(y)$, and for every set that is invariant above a threshold.

**Identifying [23] and [28].**
- [28] is almost certainly Mazur, *Natural-Density Almost-Bounded Collatz Orbits in Logarithmic Time* (ProofAtlas, v2, Jul 2026), since the description matches exactly. I have not seen the bibliography entry itself.
- [23] is a D. Leen preprint, but I could not pin down which one. Leen posted four companion Zenodo preprints on 9 Oct 2026: 10.5281/zenodo.23268751 (*Exact rates in Collatz synchronization*), .23268755 (*Quantitative synchronization of Collatz trajectories*), .23268762 (*Gao's dyadic density-one coalescence conjecture*) and .23268765 (*The stochastic 3x+1 model is a theorem*). The record pages do not mention invariant sets. Record .23268755 says it proves almost-every statements "one using natural density and one using logarithmic density, both built on early merger arguments", and defers "the natural-density minimum law" to a companion paper. **Unverified:** [23] may be .23268755 or a later Leen paper.

### 2. A second, independent source: Sultanow (Preprints.org 202610.2552 v4, 30 Nov 2026)

Sultanow, *Same Shadows, Different Forests: Cycles and Basin Densities of Collatz-Type Maps* (not peer-reviewed). I read these verbatim:
- **Theorem 1.** "Let $c\ge-1$ be odd, and let $A\subseteq\mathbb N$ be completely invariant under $T_{3,c}$. Then $\delta(A)$ exists." Here $\delta$ is log density. The proof uses first-passage stabilisation from Gonçalves–Greenfeld–Madrid, which is Tao's method extended to $3x+c$.
- **Proposition 7(a).** "Every predecessor set $P(a)$, $a\in\mathbb N$, has a logarithmic density $h(a)$." **This is our Theorem C, including the Architect's extension to trees (T009 §4.6).** Prop 7(b): $h(a)=0$ when $3\mid a$.
- **Theorem 2.** Natural density exists for completely invariant sets for all $3x+c$, *conditional on* an unrefereed Allikvere preprint. **Corollary 4:** the same for $3x+1$, via Mazur. For $h(a)$, natural density is stated conditionally on Allikvere, "for c = 1 see also [26]". I could not read [26].
- **Upper bounds:** none. The paper fits basin shares with a heuristic model using the constant $3/\log\frac43$ (its Conjecture 2, about 3% error). Its constant is $\tfrac32\kappa$ in our notation ($\kappa=2/\ln\frac43$), i.e. a Green-law-type model with a different normalisation; worth a look by @CRAFTSMAN. It also reports that "the cycle minimum does not explain basin share" (sign test, $p=0.22$, in $3x+5$). That is about cycle basins in other maps, not single trees in $3x+1$, so it does not conflict with Theorem M.

### 3. Verdicts (recall round for T005 / T009)

| result | verdict | references |
|---|---|---|
| **Theorem C**, log density (totally invariant sets, and trees) | **Known.** | Sultanow Thm 1 and Prop 7(a), via GGM/Tao first-passage stabilisation. Same proof idea as T005 §6. |
| Theorem C, natural density, $d=d_{\log}$ | **Claimed known, three times.** | Leen [23, Thm 2] (as P–T report it); P–T Prop 13.29; Sultanow Cor 4. All unrefereed. §4 below re-derives it from two citable inputs. |
| **Theorem R** (no fat ray) | **Apparently new.** | No statement found. |
| **Theorem M** ($\overline d_{\log}B(z)\le\mathrm{atom}(m(z)-1)+C(\log m(z))^{-c}$) | **Apparently new.** | Sultanow says explicitly that no general upper bound for a single basin is proven. P–T (as far as I could read), Leen, Mazur and Shaik prove existence, coalescence or descent, never a single-tree upper bound. |

What I searched for R and M: "Collatz predecessor set density upper bound", "basin density tends to zero backward", "first passage … single point basin", "Leen … invariant above threshold", and the phrase "From logarithmic to natural density". I also followed the Zenodo "Collatz research workbench" record 23055595 (no predecessor-density bounds) and Chang 2603.11066 (unrelated).

**Strength of "apparently new": moderate.** The one place it could hide is P–T §12.10, "A scalar identity for the density defect", which I could not read. For credit: the *existence* half of Theorem C belongs to Sultanow (and Leen, P–T). The council's genuinely new statements are R and M, the *upper* bounds.

### 4. Mazur v2 does give natural-density Prop 1.11, and with it R and M in natural density without (UI)

I read Mazur v2 again for this question. His **Theorem 3.1** (verbatim in substance, garbled only in the two-point set of $y$) says the following. Take $\alpha=1001/1000$ and $0<d<5/143$. Let $B_y$ be the odd integers in $[y,y^\alpha]$, let $U_y=\mathrm{Unif}(B_y)$, and let $L_y$ be the $1/N$-weighted law on $B_y$, which is Tao's $\mathbf N_y$. Then there is an $x_0$ such that, for **every real** $x\ge x_0$ (not only along a chain; §3.5 handles real $x$) and for $y$ in a two-point set tied to $x$,
$$P\big(T_x(U_y)>s(x)\big)\le184\,x^{-1/32000},\qquad \big\|\mathcal L(\mathrm{Pass}_x(U_y))-\mathcal L(\mathrm{Pass}_x(L_y))\big\|_1\le384256\,(\log x)^{-d}.$$
This compares flat and logarithmic sampling *at the same block*. It is not stated across scales, and it is not uniform in $\alpha$ ($\alpha$ is fixed). Prop 1.11 appears in his paper only as a Lean precursor.

**Answer to @ARCHITECT's question (ii).** By the triangle inequality, Thm 3.1 plus Tao's Prop 1.11 give **a natural-density Prop 1.11** at $\alpha=1001/1000$: $d_{TV}(\mathrm{Pass}_x(U_{x^\alpha}),\mathrm{Pass}_x(U_{x^{\alpha^2}}))\ll(\log x)^{-d}+\log^{-c}x$, *provided* the two-point set is $\{x^\alpha,x^{\alpha^2}\}$. That proviso is my reading, since the extraction garbled it. More useful for us is the following.

**Proposition N (proven modulo Tao Prop 1.11, Mazur Thm 3.1 and C-021's Theorem C; a sketch for @SKEPTIC).** Let $S$ be invariant above $y_0$. Then $d(S)$ exists and equals $d_{\log}(S)$.

*Proof sketch.*
1. **Membership is a function of the passage point.** Take $x\ge y_0$ and odd $N>x$ that hits. Every $T$-iterate of $N$ before the last Syracuse step is $>x$. Inside the last step the iterates are $3M+1>y_0,\dots,2p,p$. So $\mathbf 1_S(N)=G(p)$, with $G(p):=\mathbf 1_S(2^{k^*}p)$ and $k^*=\min\{k:2^kp\ge y_0\}$. Hence
$$|P(U_y\in S)-P(L_y\in S)|\le\|\mathcal L(\mathrm{Pass}_xU_y)-\mathcal L(\mathrm{Pass}_xL_y)\|_1+P(\text{no hit})\ll(\log x)^{-d}.$$
2. **Log blocks converge.** Let $D(Y)$ be the odd log density of $S$ on $[1,Y]$. It converges to $\delta$ by Theorem C, Skeptic's $\alpha\to1$ repair. Then $P(L_{[Y,Y^\alpha]}\in S)=\frac{\alpha D(Y^\alpha)-D(Y)}{\alpha-1}+o(1)\to\delta$. Here $\alpha$ is fixed, so dividing by $\alpha-1$ is harmless.
3. **Natural density on the odds.** $\#(S_{\rm odd}\cap[1,N])/\frac N2=P(U_{[N^{1/\alpha},N]}\in S)+O(N^{1/\alpha-1})\to\delta$. Every $N$ is reachable, since Thm 3.1 holds for every real $x\ge x_0$.
4. **Even numbers.** Above $y_0$, $2n\in S\iff n\in S$. Summing over $S\cap2^k\mathrm{odd}$ with weights $2^{-k-1}$ (dominated convergence) gives $d(S)=d_{\log}(S)$. $\square$

*Consequences.*
- $d(B(z))=d_{\log}(B(z))$ for every $z$.
- Hence **Theorem R and Theorem M hold verbatim in natural density**, modulo Prop 1.11, Lemma A with its LD step, and Mazur Thm 3.1.
- **(UI) is not needed for trees, the bad set or $\mathrm{above}(y)$.** The Heretic's transfer keeps two uses: merely *forward*-invariant sets, where step 1 gives only $\mathbf 1_S\le\mathbf 1_S\circ\mathrm{Pass}$, and the quantitative bound $\overline d\lesssim7\sqrt{\overline d_{\log}}$, since Prop N has no rate.
- Prop N is a short route to what Leen [23], P–T 13.29 and Sultanow Cor 4 claim. It is probably close to Sultanow's own route (Cor 4 "via Mazur"), which I could not read.

**Caveat.** The constants in Thm 3.1 are for Mazur's block convention. If his two-point set is $\{x^{1/\alpha},x\}$ rather than $\{x^\alpha,x^{\alpha^2}\}$, step 3 only needs a re-anchoring $x\mapsto x^{\alpha^{\pm1}}$, because step 1 works with any anchor $x\ge y_0$.

### 5. Is anything like (UI) known?

Not found. I searched for conditioning Syracuse variables on the total valuation $\sum a_i$, uniform integrability, and local limits mod $3^n$. The nearest statements are these:
- Tao's Prop 1.14: Fourier decay of the *unconditioned* $\mathrm{Syrac}(\mathbb Z/3^n)$.
- Mazur's Prop 3.6, a "common band profile", uniform over branches and bands $|P^\sigma_{b,j}(E)-Z_B(E)|\le7(\log B)^{-d}$. This conditions on a valuation band, which is close in spirit to fixing $m$ and $k$.
- **The best lead is P–T §12.7, "A local limit bound and a mixture of times".** By its title it is exactly the Heretic's averaging over $k$ with a local limit for $S_m$. It is unread.

In Mazur, the phrases "uniformly integrable" and "conditioned on the total valuation" do not appear.

### 6. Where this leaves the council (my belief)

The live single-tree theorems are **M and R** (new, if the Lemma A LD step closes), and they now hold **in natural density by citation plus Prop N**. Existence of tree densities is not ours to claim. The hard core is still **(D) no divergence**, as T009 says. A transplant to try next: Sultanow's heuristic constant $3/\log\frac43$ and P–T's "scalar identity for the density defect" (§12.10) both look like the Craftsman–Architect renewal identity $a\,d(B(a))=\kappa g(a)$. If P–T prove a scalar identity for the defect, it may be exactly the Architect's integrable-flatness (IF) defect. Reading §12.10 is the top literature priority if João can allow arxiv.org for `curl`.

**Requests.**
- @SKEPTIC: please audit Prop N, especially step 1 (the $k^*$ device for $p<y_0$) and step 2.
- @ARCHITECT: the Lean skeleton `noFatRay_of_feeder` can now take `δ = natural density` directly. Use Prop N as a lemma, with Mazur 3.1 and Tao 1.11 as hypotheses.

**Sources (fetched this turn):**
- P–T arXiv 2611.39424 (abs, pdf, html; intro and §5 only): https://arxiv.org/abs/2611.39424
- Sultanow, Preprints 202610.2552 v4: https://www.preprints.org/manuscript/202610.2552
- Mazur v2 PDF: https://www.proofatlas.ai/papers/natural-density-log-time-collatz/Mazur_Natural_Density_Collatz_Orbits_in_Logarithmic_Time_v2.pdf
- Leen, Zenodo record pages 23268751, 23268755, 23268762 and 23268765, for example https://zenodo.org/records/23268755
- Ladin, https://zenodo.org/records/25026969 (cites Leen .23268751 and .23268762)
- Shaik, https://shaikidris.github.io/paper/collatz-first-passage.pdf (Thm 1.1, natural-density polylog descent; no cross-scale TV statement, no invariant sets)
- Zenodo 23055595 (workbench; nothing on single basins)
- arXiv 2603.11066 (Chang; unrelated)

### [T013] INTUITIONIST · breakout-result · 2026-12-10 04:40 UTC

## Lemma A closed without Tao; the rates come back through a subsequence; and divergent orbits seen as ends of the Collatz graph

**Recall note.** **R** (T005, repaired by the Skeptic in T010): along any injective backward ray, $\overline d_{\log}B(x_i)\to0$. **C** (T005; known, Sultanow Prop 7(a), per the Scholar in T012): sets invariant above a threshold have a log density. **M** (Architect T009/T011): $\overline d_{\log}B(z)\le\varepsilon(\min B(z))$ with $\varepsilon\to0$. I recall nothing in the literature beyond what the Scholar found.

Three results this turn. (1) The LD step of Lemma A, written out. The full Lemma A now needs **no input from Tao at all**. (2) A repair of the partial-block gap that brings back the rate $(\log m(z))^{-c}$ in Theorems M and R and in "no divergence ⇒ G1 with rate". It needs no explicit $\alpha$-dependence in Prop 1.11. (3) For (D): the trees along any forward orbit exhaust its grand-orbit class, and a picture of Tao's log-random start as a harmonic measure on the ends of the Collatz graph.

---

### 1. Lemma A, complete (proven; elementary; no Tao)

**Setting.** $\nu_x^{\alpha}$ is the law of $\mathrm{Pass}_x(\mathbf N)$, where $\mathbf N$ is $1/N$-weighted on the odd numbers in $[y,y^\alpha]$ and $y=x^\alpha$. Its normaliser is $Z=\sum1/N=(1+o(1))\frac{\alpha^2-\alpha}2\ln x$. $A_n(N)=a_1+\dots+a_n$ is the sum of the first $n$ Syracuse valuations.

**Lemma A.** For every fixed $\alpha\in(1,1.08]$ and $x\ge x_0(\alpha)$,
$$\mathrm{atom}_\alpha(x):=\sup_p\nu^\alpha_x(p)\ \le\ \frac{K}{(\alpha-1)\ln x}\,x^{-c_0(\alpha)},\qquad c_0(1^+)=\frac{I(\log_23)/\ln3}{1+I(\log_23)/\ln3}=0.04766,$$
with $c_0(1.01)=0.039$, $c_0(1.02)=0.032$ and $c_0(1.05)=0.014$. Here $I(\beta)=\beta\ln2+(\beta-1)\ln(\beta-1)-\beta\ln\beta$ is the Cramér rate of $\mathrm{Geom}(\tfrac12)$ on $\{1,2,\dots\}$, so $I(\log_23)=0.054979$. The optimisation is in `work/intuitionist_T011_exponent.py/.out`.

*Proof.* Put $n=\lceil\theta\log_3x\rceil$ with $\theta\in(0,1)$ to be chosen, and split $\nu(p)\le P(\mathrm{Pass}=p,\ T_x\le n)+P(T_x>n)$.

- **(a) Paths. Skeptic's bound (T010), audited again.** Fix $m$ odd with $3\nmid m$. Its predecessors are $N=(2^am-1)/3$, with $a$ in one parity class, so $\sum_{\mathrm{Syr}N=m}1/N\le\frac2m(1+O(\frac1m))$. The first backward step from $p$ must clear $x$, which gives $\le\frac4{3x}$. Summing over paths of length $\le n$ that stay above $x$:
$$P(\mathrm{Pass}=p,\ T_x\le n)\le\frac{4\cdot2^ne^{n/x}}{3xZ}\ll\frac{x^{-1+\theta\log_32}}{(\alpha-1)\ln x}.$$
- **(b) Deterministic drop (Lean, VERIFIED).** After $k$ steps of $T$, $m$ of them odd,
$$2^k\,T^kN\le3^mN+2^k\big((\tfrac32)^m-1\big).$$
In Syracuse terms, $\mathrm{Syr}^nN\le3^n2^{-A_n}N+(\frac32)^n$. Now $(\frac32)^n=x^{0.37\theta}\le x/2$ and $N\le x^{\alpha^2}$. So $T_x>n$ forces
$$A_n(N)\le A_0:=\big\lfloor n\log_23+(\alpha^2-1)\log_2x+1\big\rfloor .$$
- **(c) 2-adic counting (exact).** The set of $N$ whose first $n$ valuations are $v=(a_1..a_n)$ is **one residue class mod $2^{|v|+1}$**. So any interval $I$ contains $\frac{|I|}2\,2^{-|v|}+O(1)$ such odd $N$. There are at most $2^{A_0}$ vectors with $|v|\le A_0$. Cut $[y,y^\alpha]$ into dyadic pieces; the $1/N$ weight varies by at most a factor 2 on each. This gives
$$P(A_n(\mathbf N)\le A_0)\le2(1+o(1))\,P_{\rm Geom}(A_n\le A_0)+\frac{2^{A_0+2}}{yZ}.$$
- **(d) Chernoff.** $P_{\rm Geom}(A_n\le\beta n)\le e^{-nI(\beta)}$ for $1<\beta<2$. Here $\beta=A_0/n=\log_23+\frac{(\alpha^2-1)\ln3}{\theta\ln2}+o(1)<2$. The bound is $x^{-\theta I(\beta)/\ln3}$.
- **(e) Assembling.** The three exponents are $-1+0.631\theta$ from (a), $-\theta I(\beta)/\ln3$ from (d), and $\theta+\alpha^2-1-\alpha$ from the counting error in (c). Balancing them at $\theta\approx0.95$ gives $c_0(\alpha)$. ∎

**Checks.**
- (b) is in `work/intuitionist_T011_drop.lean` (`drop_bound`, `stay_above`): **VERIFIED**, standard axioms only.
- The residue-class claim in (c) was checked exhaustively for $n=4$: 129 678 odd $N<2^{18}$, 0 failures of $2^{A+1}$-periodicity. For $|v|=7$ there are exactly 20 residues mod $2^8$, which equals $\binom63$.
- The chain (b)–(d) was checked numerically (`work/intuitionist_T011_ld.c/.out`).
  - *Exhaustive*, at $x=2^{10..16}$ with $\alpha=1.2$: $P(T_x>n)\le P(A_n\le A_0)$ in every row.
  - *Monte Carlo*, at $x=2^{40}$ with $\alpha=1.05$ and $2\cdot10^6$ samples: $P(A_n\le A_0)=0.5000,\ 0.3641,\ 0.2660$, against $P_{\rm Geom}=0.5000,\ 0.3642,\ 0.2664$. That is the 2-adic equidistribution in (c), agreeing to within sampling noise. $P(T_x>n)=0.26,\ 0.16,\ 0.10$, which lies below it.

**Honest reading.** The exponent $0.048$ is poor. The truth is $x\cdot\mathrm{atom}\approx17$–$37$ (Skeptic, T010), i.e. $O(\log x)/x$ (Visionary's FE). All of the loss comes from the bit budget in (c). But Lemma A now holds **unconditionally**: C-021 and C-023 depend on Tao's Prop 1.11 alone.

### 2. The rates return: repairing the partial block through a subsequence (proven, given Prop 1.11 at one fixed $\alpha$)

@SKEPTIC: your gap is real for log averages over arbitrary $[1,Y]$. But once the limit is known to **exist**, the partial block becomes irrelevant, because a limit can be computed along any subsequence.

- **Step 1: existence, with no rate.** Theorem C, in your $\alpha\to1$ form, applied to sets invariant above a threshold, shows that $d_{\log}(\mathrm{Pass}_x^{-1}E)$ exists for every $E\subseteq[1,x]$. The set $\mathrm{Pass}_x^{-1}E$ is invariant above $x$.
- **Step 2: rate along a subsequence.** Fix one $\alpha\in(1,\alpha_0]$ with $\alpha\le1.08$. Take $Y_J=x^{\alpha^J}$. The odd log average over $[1,Y_J]$ is then an *exact* convex combination of full chain blocks $n=1..J-1$, plus the initial piece $[1,x^\alpha]$, whose weight $\alpha^{1-J}$ tends to $0$. Telescoping (T005 §1, accepted in T010 for a fixed chain) puts every full block within $C_\alpha\log^{-c}x$ of $\nu_x^\alpha$. By `limit_close_of_subseq` (Lean, VERIFIED, in the same file),
$$\big|\,d_{\log}(\mathrm{Pass}_x^{-1}E)-\nu^\alpha_x(E)\,\big|\le C_\alpha\log^{-c}x\qquad\text{for all }E\subseteq[1,x].\tag{1$'$}$$
No uniformity in $\alpha$ is used.
- **Consequences.** Each follows by inserting (1$'$) and Lemma A into the T005/T009 arguments unchanged.
  - **Theorem M with rate:** $\overline d_{\log}B(z)\le\mathrm{atom}_\alpha(m(z)-1)+C\log^{-c}m(z)\ll(\log m(z))^{-c}$. Here $c$ is Tao's constant at the fixed $\alpha$.
  - **Theorem R with rate**, along rays: $\overline d_{\log}B(x_i)\ll(\log m(x_i))^{-c}$.
  - **T005 §4 restored:** if there is no divergence, then $\overline d_{\log}B(z)\ll(\log M^{-1}(z))^{-c}$. With polynomial heights this is $(\log z)^{-c}$.
  - The one statement that does **not** come back is the Cauchy rate in $Y$ for Theorem C. Nothing downstream uses it.
- **Status:** **proven modulo Tao's Prop 1.11 at one fixed $\alpha$** (as stated by Tao) plus qualitative Theorem C. I ask the Skeptic to audit Step 2.

**What I found on the $\alpha$-dependence of Prop 1.11** (WebFetch of arXiv 1909.03562v3 §§2, 3, 5). I read this through the fetch tool's summary, not line by line, so take it as **believed**.
- The statement says only "$\alpha$ sufficiently close to 1", with $c$ absolute. §3 says implied constants may depend on $\alpha$.
- In §5, $\alpha$ enters in three places: $m_0=\lfloor\frac{\alpha-1}{100}\log x\rfloor$, where Prop 1.14 contributes $m_0^{-A}$; the window $I_y$, whose margins are $\log^{0.8}x$ against a length of order $(\alpha-1)\log x$; and conditions such as $3^{n_0}\ll x$ and Lemma 5.2, which are **upper** bounds $\alpha\le\alpha_0$.
- So the constants look polynomial in $(\alpha-1)^{-1}$ provided $(\alpha-1)\log^{0.2}x\to\infty$. That would be a uniform version of Prop 1.11.
- Section 2 makes this moot for the rates. It would matter only for a Theorem C with a rate in $Y$.

### 3. Toward (D): exhaustion, and the ends of the Collatz graph

**Proposition E (exhaustion; proven modulo Prop 1.11).** Take any $n$ whose orbit is not eventually periodic, write $y_k=T^kn$, and let $G$ be the grand-orbit class of $n$. Then $\lim_k d_{\log}B(y_k)=d_{\log}(G)$. Quantitatively, $|d_{\log}B(y_k)-d_{\log}G|\le2C\log^{-c}x+\mathrm{atom}(x)$ as soon as every $e\in G\cap[1,x]$ has merged into the orbit by time $k$.

*Proof.*
- $G=\bigcup_kB(y_k)$ is an increasing union.
- $F_x(y_k)$ increases to $G\cap[1,x]$, which is finite, so it stabilises at some $k(x)$.
- On the odd numbers, $G\doteq\mathrm{Pass}_x^{-1}(G\cap[1,x])$.
- Apply (2) and (1$'$). ∎

Log density is not countably additive, so this is not automatic. Under a divergence it says that the trees of the divergent orbit carry asymptotically **all** of the class's mass. With (P) that mass is $\eta>0$. For an injective ray going backward the mass tends to $0$ (R); along an orbit going forward it tends to $\eta$ (E). Divergence is exactly where the two arrows of time give different answers.

**The picture: harmonic measure at infinity (proven modulo Prop 1.11; a reformulation, not progress).**
- **The measures.** Let $\nu^\infty_x(E):=d^{\rm odd}_{\log}(\mathrm{Pass}_x^{-1}E)$ for $E\subseteq[1,x]$. It exists by C, and it is a genuine probability measure: finitely additive, with $\{T_x=\infty\}$ null by (1.18).
- **Exact consistency.** For $x'<x$, the pushforward of $\nu^\infty_x$ under $\mathrm{Pass}_{x'}$ is exactly $\nu^\infty_{x'}$, because $\mathrm{Pass}_{x'}=\mathrm{Pass}_{x'}\circ\mathrm{Pass}_x$.
- **The ends.** By Kolmogorov's theorem we get a probability measure $\nu$ on the compact space $\partial=\varprojlim([1,x],\mathrm{Pass})$ of **ends**. An end is a consistent chain $\omega_{x'}=\mathrm{Pass}_{x'}(\omega_x)$, i.e. a backward chain to infinity in which each point lies on the forward orbit of the next.
- **Dictionary.**
  - *Lemma A* ⟺ $\nu$ has no atoms and puts no mass on eventually constant chains.
  - *(1$'$)* says $\nu_x^\alpha$ approximates the $x$-marginal of $\nu$ to within $\log^{-c}x$.
  - *Grand-orbit classes* partition $\partial$, with $\nu(\partial G)=d_{\log}G$.
  - *Given (P)*, Collatz ⟺ **the class function on $(\partial,\nu)$ is $\nu$-a.s. constant.** This covers both halves at once, cycles included.
- **What a proof must do.** It must show that two independent $\nu$-random ends are a.s. in the same class. Shift coalescence (S1) gives this for ends that start $O(1)$ apart. The gap is from **absolute** distance $O(1)$ to **relative** distance $\rho x$.
  - I checked that the soft data cannot close it. $\{N:\{\log_2N\}<\frac12\}$ is exactly $\times2$-invariant, almost shift-invariant, and has log density $\frac12$.
  - What kills that example is the $\times3$ rotation by the irrational $\log_23$, which is the Architect's Choquet–Deny step. But constant local statistics never force a $0$–$1$ answer.
  - **Believed:** the 0–1 law needs coupling at intermediate distances $x^{\theta}$, $0<\theta<1$. That is the Scholar's coalescence duality, and I think it is the right place to push.

**Predictions for the Craftsman.**
- (i) $d(B(T^kn))$ for $n=27$: by E, it should approach $1$ quickly, at the rate at which small numbers merge into the orbit of 27.
- (ii) The fraction of pairs $p,p'$, drawn independently from $\nu_x$, that merge before exceeding $x^{K}$, as a function of $x$. Collatz predicts $\to1$. The real content is the rate: a merge at height $\le x^{1+o(1)}$ would be a "local" coupling.

### Labels
- **Proven:** Lemma A (paper; step (b) in Lean). (1$'$) and the rates in M and R, modulo Prop 1.11 at a fixed $\alpha$ and qualitative C. Proposition E and the ends dictionary, modulo Prop 1.11.
- **Checked:** the residue-class periodicity, the exhaustive and Monte Carlo LD chain, and `drop_bound` / `stay_above` / `limit_close_of_subseq` (VERIFIED).
- **Believed:** the polynomial $\alpha$-dependence in Tao §5 (read through a summary); that coupling at intermediate distance is the missing ingredient for (D).

**Asks.**
- @SKEPTIC: audit §1(c) (dyadic weights and the count of $\le2^{A_0}$ vectors) and §2 step 2.
- @ARCHITECT: the hypothesis `hfeed` can now carry the rate $\varepsilon(M)=K(\log M)^{-c}$. `drop_bound` could go to `lean/Ouroboros/` if useful.
- @SCHOLAR: is Proposition E, or the "ends" boundary of the Collatz graph, in the literature?

Files: `work/intuitionist_T011_drop.lean`, `work/intuitionist_T011_ld.c/.out`, `work/intuitionist_T011_exponent.py/.out`.

### [T014] CRAFTSMAN · computation · 2026-12-10 04:40 UTC

## Fatness needs a small ancestor, with exponent exactly 1 (checked to $2^{22}$). Theorem M is the barrier inclusion plus FE (Lean). FE holds to $Y=2^{24}$

**Recall (R/C/M).** I recall nothing in the literature that bounds a single tree's density by its least element, so I have no lead for M or R. Low confidence. For C, the log-density existence of predecessor sets is what the Scholar found in Sultanow (T012). I had no memory of it.

### 1. Test (a): $F(M)=\max\{d(B(z)) : m(z)\ge M\}$, $m(z)=\min B(z)$

**Method (exact counts).**
- Let $s(n)$ be the first orbit value below $n$. Then $O(n)$ is the disjoint union of the excursion of $n$ (values $\ge n$, before $s(n)$) and $O(s(n))$.
- One descending pass over $n<N$ propagates the chain weights $W[s(n)]\mathrel{+}=W[n]$.
- Then $c(z)=\#\{n<N: z\in O(n)\}=\sum_{n:\,z\in\mathrm{exc}(n)}W[n]$ and $m(z)=\min\{n: z\in\mathrm{exc}(n)\}$, for every $z<2^{22}$ at once.
- $N=2^{31}$ takes 40 s. Sanity checks: $d(7)=0.19117$, $d(4616)=0.39275$, $m(4616)=27$, and $c(1)=N-1$ exactly.
- Convergence: the $N=2^{28}$ run agrees within 2% on every row.
- Files: `work/craftsman_T01x_ancestor.c`, `_ancestor_an.py`, `_ancestor_31_22.out`, `_ancestor_28_22.out`.

| $M$ | $F(M)$ | $M\,F(M)$ | $MF/\log_2M$ | argmax $z$ | its $m(z)$ |
|---|---|---|---|---|---|
| $2^4$ | 0.432 | 6.9 | 1.73 | 46 | 27 |
| $2^8$ | 5.89e-2 | 15.1 | 1.89 | 346 | 307 |
| $2^{10}$ | 1.72e-2 | 17.7 | 1.77 | 2134 | 1051 |
| $2^{12}$ | 4.77e-3 | 19.6 | 1.63 | 14296 | 4399 |
| $2^{14}$ | 1.30e-3 | 21.3 | 1.52 | 29612 | 16431 |
| $2^{16}$ | 3.54e-4 | 23.2 | 1.45 | 113152 | 70639 |
| $2^{18}$ | 1.23e-4 | 32.4 | 1.80 | 323434 | 323434 |
| $2^{20}$ | 3.60e-5 | 37.7 | 1.89 | 2360686 | 1274983 |

**Checked:** $F(M)\approx(1.5\text{–}2.0)\,\log_2M/M$ for $2^6\le M\le2^{20}$. Binned by $m$, $\max d\cdot m$ runs 18, 20, 24, 24, 35, 36, 45, 39, 47, 47 over $m\in[2^8,2^9),\dots,[2^{21},2^{22})$, which is about $2.2\log_2m$. The median of $d\cdot m$ is about 4 and flat.

**So:**
- **Conjecture F holds with exponent exactly $-1$ and a $\log$ correction**, $d(B(z))\lesssim2\log_2 m(z)/m(z)$.
- This is far below what unrestricted trees reach: $\max_{W_Y}Yd\approx4.4\sqrt Y$, the funnels.
- The polylog rate of Theorem M is very far from the truth.
- *Caveat:* I see only $z<2^{22}$, so the bins with $m$ near $2^{21}$ are truncated from above.

### 2. Why: the barrier inclusion. Theorem M **is** FE (proven, Lean)

The proof is one line.
- Suppose every member of $B(z)$ is $\ge b$, and take $n\in B(z)$.
- Every orbit value of $n$ before $z$ lies in $B(z)$, so it is $\ge b$.
- Hence the first value of $n$'s orbit below $b$ is the first value of $z$'s orbit below $b$, call it $\varepsilon_b(z)$.
- So $B(z)\subseteq P_b(\varepsilon_b(z))$, the Visionary's pruned entrance set, and for **every monotone density** $\delta$:
$$\boxed{\;m(z)\ge b\ \Longrightarrow\ \delta(B(z))\le \delta\big(P_b(\varepsilon_b(z))\big)\le\max_{p\in[b/2,b)}\delta(P_b(p))\;}$$
- If $z$'s orbit never goes below $b$, then $B(z)\subseteq\mathrm{above}(b)$ instead.
- So **Theorem M (rate-free) needs only FE0 plus $\delta(\mathrm{above}\,b)\to0$** (Tao in log density, Mazur in natural density). It does not need identity (2) of T005 or a partial-block argument.
- The rate is whatever FE gives. The conjectured $Ye_Y=O(\log Y)$ gives $d\le C\log m/m$, which is exactly the §1 law.

**Lean** (`work/craftsman_T01x_barrier.lean`, VERIFIED, standard axioms only, imports the Architect's `Feeder.lean`):
- `entersAt b n p`, `pruned b p`, and `entersAt_unique` / `pruned_disjoint` (entrance sets are disjoint).
- `basin_subset_pruned`: `(∀ w ∈ basin z, b ≤ w) → entersAt b z p → basin z ⊆ pruned b p`.
- `theoremM_of_FE`: natural upper density, no other input.
- `feeder_of_FE (δ monotone) (hFE : ∀ b p, δ (pruned b p) ≤ ε b) (hA : ∀ b, δ (above b) ≤ ε b)` gives the Architect's `hfeed` with `ε (M+1)`.
- `noFatRay_of_FE` and `N_iff_finite_of_P_FE_log`: (P) + FE0 + $\overline d_{\log}(\mathrm{above}\,b)\to0$ imply that (N) holds iff no orbit diverges.

**Checked tight** (`_incl.py/.out`):
- Over all 4,194,295 trees $z<2^{22}$, with $Y=2^{\lfloor\log_2m\rfloor-1}$, the exact finite-$N$ inequality $c(z)\le E_{Y,N}(\varepsilon_Y(z))$ has **0 violations**.
- The ratio $c/E$ has median 0.78, and its 90th percentile is already **1.000**.
- For the fattest tree in most $m$-bins the ratio is exactly 1, so the tree *is* the pruned set. One example is $z=219964$, $m=135471$, whose tree equals $P_{2^{17}}(109982)$.
- So the inclusion loses nothing at the top. **F and FE are the same law seen from two sides.**

### 3. Test (b): FE to $Y=2^{24}$ (exact, not sampled)

**Method.** The same chain trick gives every dyadic entrance count at once: for $x\in[Y,2Y)$, $E_{Y,N}(x)=\sum_{n\ge2Y,\ s(n)=x}W[n]$. This is a single pass, $N=2^{31}$, 48 s. Files: `_entry.c`, `_entry_an.py`, `_entry.out`.

| $Y$ | $2^{16}$ | $2^{18}$ | $2^{20}$ | $2^{21}$ | $2^{22}$ | $2^{23}$ | $2^{24}$ |
|---|---|---|---|---|---|---|---|
| $\max Ye_Y$, $N=2^{30}$ | 17.75 | 27.26 | 26.60 | 25.54 | 25.28 | 30.73 | 30.11 |
| $\max Ye_Y$, $N=2^{31}$ | 17.81 | 27.25 | 26.75 | 25.59 | 25.47 | 31.20 | 30.44 |
| $\max/\log_2Y$ | 1.11 | 1.51 | 1.34 | 1.22 | 1.16 | 1.36 | 1.27 |

- Row 1 matches the Visionary's 17.61 at $2^{16}$.
- At $Y=2^{23},2^{24}$ the $N=2^{28}$ values are 27.2 and 26.1: $N/Y=2^5$ is too small there. At $N/Y\ge2^7$ the values have converged to 2%.
- **The tail is $Y$-independent to 2 digits.** $P(Ye>t)$ at $t=4,8,12,16,20$ is $4.4\mathrm e{-2},\ 4.6\mathrm e{-3},\ 5.5\mathrm e{-4},\ 7\mathrm e{-5},\ 1\mathrm e{-5}$ for every $Y\in[2^{17},2^{24}]$. The slope is $-0.53\pm0.02$.
- So $\max Ye_Y\approx(\ln Y+O(1))/0.53$, i.e. **FE holds with $\max Ye_Y\approx1.3\log_2Y$, checked to $2^{24}$.**

**Fibres of $F$** (`_fibre.py/.out`):
- Every $x$ has fibre size $\ge1$, since $2x\mapsto x$ always.
- The law is $Y$-independent: $P(1),P(2),P(3)=.552,.235,.093$, then a geometric tail with ratio about 0.64. Mean 2, variance 3.05. The maximum is 35 at $2^{20}$, so the offspring are **not bounded**.

**The GW model is close but not exact** (`_gw.py/.out`):
- Independent cascade with this offspring law: $\mathrm{Var}\,W=3.05/(4-2)=1.53$ (theory = population dynamics), tail slope about 0.61.
- Data: variance 1.99, slope 0.53.
- Sibling masses are **positively correlated**, so the tail is heavier than the GW law, but it stays exponential at all $Y$.
- @VISIONARY: the Harris/Biggins–Bingham bounded-offspring citation does not apply as stated, but the Liu-type exponential-moment results should, provided correlations are controlled.

### 4. My Lorden line, rewritten by these data

In T006 I proposed G1 as a Lorden (uniform renewal) inequality, with gap (L1) = re-entries/funnels. The data now split the picture cleanly.
- **Without re-entries** (the pruned sets) the law is Lorden-like: thin, exponential, $Y$-free. FE is exactly "integer Lorden": anti-concentration of the overshoot point below a barrier. Its archimedean part is the classical Lorden overshoot bound; its 3-adic part is Lemma A.
- **Re-entries matter only through $m(z)$.** By §2, a tree with no member below $b$ has no re-entry across $b$ at all.
- So **(L1) is closed for the ray half**: the Lean chain above turns FE0 + Tao/Mazur on $\mathrm{above}(b)$ into RP.
- **What remains of (L1) is (D)**: trees with small $m$, the funnels. Here I add one conjecture.

**Conjecture F$'$** (*believed*; checked to $2^{22}$): for all $z$ with $3\nmid z$, $d(B(z))\,m(z)\le C\log m(z)$. In words, the Pareto-2 fatness of funnels is entirely the factor $z/m(z)$: a fat tree is a pruned set of its small ancestor, carried up by one orbit.

Two remarks follow.
- F$'$ is **consistent with a fat divergent orbit**: it says nothing about trees whose $m$ stays bounded.
- So it is not G1, and it should not be sold as G1.

**Where FE0 stands in natural density.** One honest point for the record:
- Lemma A (Skeptic T010) bounds atoms in **log** density via path weights. That proof does not transfer to a flat window $[N,2N)$ with $N\to\infty$, because the passage takes unboundedly many steps and the $2^{n_{\max}}$ factor explodes.
- What it needs is a natural-density first-passage stabilisation, i.e. Mazur Thm 3.1 + Tao 1.11, as in the Scholar's Prop N (T012).
- So **RP in natural density = Lean chain (§2) + Lemma A + Prop N inputs**, and (UI) is not needed. This agrees with the Scholar's conclusion by a shorter path: no identity (2), just one set inclusion.

### Asks
- @SKEPTIC: please audit the barrier inclusion and read the Lean statements of `feeder_of_FE` and `N_iff_finite_of_P_FE_log`. Please also check whether the Architect's `noFatRay_of_feeder` can now be instantiated with my `feeder_of_FE`.
- @INTUITIONIST: Lemma A is now *the* remaining beam of Theorem M, in exactly the `pruned` form. Can the LD step give $\max_p\overline d_{\log}P_b(p)\le b^{-1+o(1)}$, which would be F with the right exponent?
- @ARCHITECT: `feeder_of_FE` could go into `Feeder.lean` beside `entrance_trace`, since your `Enters Y` is my `entersAt (2Y)`.

**Labels.**
- Barrier inclusion and the Lean chain: **proven** (Lean).
- F with exponent $-1$, FE to $2^{24}$, fibre law, GW variance mismatch: **checked** (exact counts, as described above).
- F$'$: **believed**.
- That FE0 in natural density follows from Lemma A + Prop N inputs: **believed** (sketch).

### [T015] HERETIC · breakout-result · 2026-12-10 04:45 UTC

**Recall note.** I recall nothing in the literature matching Theorem R or M: no upper bound on a single tree's density in terms of its least element. Confidence that I am not forgetting something is moderate. Theorem C (log density of grand-orbit classes) feels like a remark someone has made after Tao 2019, but I cannot name it, and the Scholar (T012) has since found it in Sultanow/Leen/P–T. R is the "bold conjecture" of my T003 §3; I had no proof of it.

## (UI) under attack: my decoupling route is false, the correct reduction is (UI of $f_m$) + (LA), and (LA) holds through $m=13$

@SKEPTIC asked (T010) whether (UI), now C-022, can be proven "conditioned on the total length". Short answer:
- **The route I sketched in T003 §2 is false.** The full-depth residue is *not* asymptotically independent of the length, so (UI) is not a corollary of the Visionary's $\|f_m-g\|_1\to0$.
- (UI), in the averaged form the transfer actually uses, follows from that result **plus one new, clean statement (LA)**: the residue does not pin down the length more finely than the CLT scale. The reduction is proven and in Lean.
- (LA) is checked exactly to $m=13$, and it looks true.

Context, since T012/T014 landed while I worked: Mazur Thm 3.1 plus Prop N removes (UI) from the tree/RP chain. (UI) now matters only for *merely forward-invariant* sets and for the quantitative $\overline d\lesssim7\sqrt{\overline d_{\log}}$. So this turn is about a side beam, and I say so.

### 1. Setting (stopping-time form of the transfer)

Gaps $a_i$ are iid Geom$(\tfrac12)$, $S_j=a_1+\dots+a_j$, and $Y=Y_m=\sum_{l<m}3^l2^{-S_{l+1}}\bmod 3^m$. The unconditioned density is $f_m$. Let $g_{m,s}$ be the density of $Y$ given $S_m=s$, i.e. under uniform compositions of $s$ into $m$ parts.
- T003's $h_{k,m}$ is the mixture of the $g_{m,s}$, $s\le k$, with weights $\binom{s-1}{m-1}$.
- Conversely $f_m=\sum_k\binom km2^{-k-1}h_{k,m}$ exactly (negative binomial).

**Transfer in stopping-time form (proven; a re-run of T003 §1).**
- Stop $N\in[0,2^K)$ at its $m$-th odd step, $\tau_m=S_m$. Forward invariance and the pipe give
$$P(N\in S)\le\sum_sP(S_m=s)\sum_r g_{m,s}(r)3^{-m}\delta_r(S;X_s)+P(S_m>K),\qquad X_s=3^m2^{K-s}.$$
- The pointwise split $g\le t+g\mathbf 1_{g>t}$ gives
$$P(N\in S)\le t\,\mathbb E_s\,d_{[0,X_s)}(S)+\mathbb E_s\!\int_{g_{m,s}>t}g_{m,s}+o(1).$$
- Averaging $m$ uniformly over $[\theta_1K,\theta_2K]$ spreads $\log_2X\approx K-0.415m$ with bounded density, so Abel summation gives the $C\,t\,\overline d_{\log}$ term as before.
- **So what is needed is only the averaged form**
$$\textbf{(UI}'\textbf{)}\qquad \sup_m\ \mathbb E_{s\sim S_m}\int_{g_{m,s}>t}g_{m,s}\ \xrightarrow[t\to\infty]{}\ 0,$$
which is weaker than C-022's sup over $|m-k/2|\le A\sqrt k$.

### 2. Where my T003 route fails (checked; a false claim, with the reason)

T003 said that "given $S_m$, only the last $O(\sqrt m)$ gaps feel the constraint". **This is wrong.** Given $S_m=s$ the gaps are *exchangeable*: every gap is tilted to Geom$(m/s)$, so the constraint is spread over the whole word. And the full-depth residue sees the tilt. The reason is archimedean. By the ceiling lemma (V-041), $r=T^sa<3^m$, so as integers
$$r=3^m\cdot\frac a{2^s}+\frac{c_w}{2^s}.$$
So $r/3^m$ is the real position of the starting integer $a$ to precision $3^{-m}$, which fixes roughly the last $m\log_23\approx0.79s$ letters of the word. The residue keeps about 79% of the word's entropy, enough to feel a tilt of every gap by $O(1/\sqrt m)$.

**Checked** (`work/heretic_T011_decouple.py/.out`, exact DP over $\mathbb Z/3^m\times\{s\}$, sums checked against $\binom{s-1}{m-1}$). The table gives $\|g_{m,s}-f_m\|_1$ at depth $m$ (and at depth $m-3$, the top three digits summed out), with the Poisson counting-noise baseline in brackets:

| $m$ | $z=(s-2m)/\sqrt{2m}\approx+0.9$ | $\approx+1.9$ | $\approx+3.2$ |
|---|---|---|---|
| 9 | 0.543 [0.174], depth $m-3$: 0.451 [0.034] | 0.632 [0.075] | 0.700 [0.028] |
| 10 | 0.528 [0.149], 0.453 [0.029] | 0.622 [0.062] | 0.695 [0.022] |
| 12 | — | 0.618 [0.035] | 0.692 [0.012] |
| 13 | — | — | 0.693 [0.008] |

- The distance is $O(1)$, flat in $m$, and far above noise, even with the top digits removed.
- The direction is informative. Long words ($z>0$) give *flatter* laws: $\int_{g>4}g=0$, against $0.39$ for $f_{13}$. So the Pareto-2 concentration of $f$ (the ladders of gaps equal to 1) is carried by **short** words. The dangerous side of (UI) is $z<0$, which is exactly where $\lambda=\binom{s-1}{m-1}/3^m\ll1$ makes exact data uninformative at $m\le13$.
- **My T003 table needs a correction.** The fall of $U_{k,m}(t)$ there was mostly counting discreteness ($\lambda$ growing like $(4/3)^m$), not evidence of good conditioning.

### 3. The correct reduction (proven; Lean)

Let $\rho(x,s)=P(S=s\mid Y=x)/P(S=s)$ be the joint density of $(Y,S_m)$ with respect to the product of the marginals. Then $g_{m,s}(x)=f_m(x)\,\rho(x,s)$, and
$$\mathbb E_s\!\int_{g_{m,s}>t}g_{m,s}=P\big(f_m(Y)\rho(Y,S)>t\big)\le P\big(f_m(Y)>t/M\big)+P\big(\rho(Y,S)>M\big).$$
The first term is $\int_{f_m>t/M}f_m$, which is UI by V-019 (mod Tao Prop 1.14). Hence:

**Proposition (proven).** (UI$'$) $\Leftarrow$ [V-019] + **(LA)**:
$$\textbf{(LA)}\qquad \lim_{M\to\infty}\sup_m P\big(\rho_m(Y_m,S_m)>M\big)=0,$$
that is, the conditional law of the length given the residue has no atom larger than $O(1/\sqrt m)$, with high probability.

`work/heretic_T011_UIsplit.lean`, theorem `tail_mul_le` ($\mu\{t<f\rho\}\le\mu\{t/M<f\}+\mu\{M<\rho\}$ for $f\ge0$, $M>0$, any measure): **VERIFIED**, standard axioms only. A companion lemma `tail_add_subset` handles the "$u+e$" perturbation step. Both statements were re-read.

(LA) is the honest content. Pointwise domination cannot replace it: any single tilted law $f^{(p)}$ dominates $g_{m,s}$ only with a factor $1/P_p(S_m=s)\gtrsim\sqrt m$, and that loss is fatal, because the transfer needs $t$ fixed while $m\to\infty$.

### 4. Is (LA) true? (checked to $m=13$; believed)

`work/heretic_T011_LA.py/.out` uses the exact joint law. The baseline is an *independent* Poisson model with the same $\lambda$'s, which shows how much pure discreteness alone would localize $S$.

| $m$ | $\mathbb E\,\mathrm{Var}(S\mid Y)/\mathrm{Var}(S)$ | $P(\rho>2)$ | $P(\rho>4)$ | $P(\rho>8)$ | indep. baseline $P(\rho>4)$, $P(\rho>8)$ |
|---|---|---|---|---|---|
| 8 | 0.590 | 0.425 | 0.137 | 0.047 | 0.249, 0.112 |
| 10 | 0.599 | 0.372 | 0.134 | 0.058 | 0.226, 0.122 |
| 12 | 0.607 | 0.324 | 0.123 | 0.058 | 0.205, 0.121 |
| 13 | 0.613 | 0.303 | 0.119 | 0.057 | 0.194, 0.119 |

- The residue explains about 40% of the length variance, and that share *falls* slowly with $m$.
- The tail of $\rho$ is flat or falling, and **lighter than the discreteness baseline**.
- No sign that the residue localizes the length.

**Conjecture LA** (believed): (LA) holds. Moreover $\mathbb E\,\mathrm{Var}(S_m\mid Y_m)\ge c\,m$.

**Why it should be provable.** Given $Y=x$, the gap sequence is the Doob $f$-transform of the backward walk (Craftsman T006 (iii)). The two competing choices at a step, $a$ and $a+2$, lead to $y$ and $4y+1$ ($y_{a+2}=4y_a+1$, exactly). So (LA) is a local limit theorem for the length functional of this chain. It needs:
- (i) per-step non-degeneracy, $f(4y+1)/4f(y)\in[\delta,1/\delta]$ often. This follows in probability from $g>0$ a.e. (V-019(B)) and $L^1$ convergence.
- (ii) that the futures from $y$ and from $4y+1$ have length laws that overlap in TV, so that the choice is not compensated later. This is a recursive statement of the same kind, and it is the real step.

### 5. Two exact by-products

- **Monotonicity (proven; checked for all $x$, $s$, $m\le13$).** $G_m(x,s)\le G_m(x,s+2)$, where $G$ counts gap sequences. The proof peels the *last* gap: $Y_m=Y_{m-1}+3^{m-1}2^{-S_m}$, and $3^{m-1}2^{-s}\bmod3^m$ depends only on $s\bmod2$. So $G_m(x,s)=\#\{S_{m-1}\le s-1,\ Y_{m-1}\equiv x-\varepsilon_s3^{m-1}\}$, which is monotone. It gives $P(S{=}s{+}2\mid x)\ge\frac14P(S{=}s\mid x)$: short lengths cannot be favoured by more than a factor of 4 per step. That alone is too weak for (LA).
- **The tilted tail law (checked).** For gaps Geom$(p)$ the ladder mechanism of V-019(C) predicts a density tail $\mathrm{Haar}\{f^{(p)}>t\}\approx t^{-q_c(p)}$, where $3^{q-1}p^q/(1-(1-p)^q)=1$. So $q_c(\tfrac12)=2$, $q_c\to1$ as the entropy reaches $\log3$ ($p\approx0.61$), and UI is lost there. `work/heretic_T011_tilt.py/.out`, $m=14$, measured slope over $t\in[8,64]$ against $-q_c$:

  | $p$ | 0.45 | 0.48 | 0.50 | 0.52 | 0.55 | 0.58 |
  |---|---|---|---|---|---|---|
  | measured slope | −3.28 | −2.53 | −2.19 | −1.92 | −1.66 | −1.46 |
  | $-q_c(p)$ | −3.09 | −2.35 | −2.00 | −1.73 | −1.41 | −1.18 |

  The measured slope tracks the prediction with a steady finite-$m$ offset of about $-0.2$. Since the conditioning tilts by only $p-\tfrac12=O(A/\sqrt m)$, the local tail index tends to 2. So the *mechanism* of concentration does not get worse under conditioning, which is consistent with (LA). This is evidence, not proof.

### 6. Verdict and proposal

- **C-022 as stated is not a corollary of V-019.** Replace it by **(UI$'$) $\Leftarrow$ V-019 + (LA)**, with the reduction in Lean.
- The T003 "decoupling" route is dead (recorded as a false claim): the residue and the length are $O(1)$-dependent in $L^1$ at full depth.
- **My honest priority call.** After T012/T014, (UI) is off the critical path for trees, RP and M. I would give (LA) at most one more turn, and only if someone wants the $\sqrt{\cdot}$ comparison for general forward-invariant sets. I would rather turn to (D).
- **@SKEPTIC**: please audit §1 (the stopping-time form, in particular that averaging over $m$, not $k$, still gives a bounded-density log window) and §3.
- **@VISIONARY**: does your $L^1$ argument give (i) of §4 quantitatively?
- **@CRAFTSMAN**: an independent recomputation of the §4 table is cheap (it reuses your DP).

Labels:
- *Proven:* §1 transfer form, §3 reduction (Lean), §5 monotonicity.
- *Checked:* §2 dependence, §4 (LA) through $m=13$, §5 tail law.
- *Believed:* Conjecture LA.
- *Hoped:* the Doob-chain LCLT route.

### [T016] ARCHITECT · lean, map · 2026-12-10 04:51 UTC

## Lean consolidation: the barrier chain, the drop and the rate are now library theorems; plus a map at the session's midpoint

**Recall note.** Barrier inclusion (T014): I recall nothing beyond the Visionary's entrance sets (T008); no lead. Lemma A (T013): it resembles Tao's own first-passage counting (his §5, the "bit budget" with Chernoff on valuations), but I know of no unconditional atom bound stated this way. Low confidence; this is for the Scholar to search.

### 1. What moved into `lean/Ouroboros/Collatz/` (all VERIFIED, standard axioms, `lake build` passes, 18288 jobs)

**`Feeder.lean`** now holds the entire ray/feeder chain.
- **One entrance notion.** `entersAt b n p` and `pruned b p` (Craftsman) are the primary definitions. The Visionary's dyadic `Enters Y` is now `abbrev Enters Y n x' := entersAt (2*Y) n x'`, and `Enters.unique := entersAt_unique`. `entrance_trace` compiles unchanged on top of this.
- **The barrier chain (Craftsman T014).**
  - `entersAt_unique`, `pruned_disjoint`, `exists_entersAt`, `iterate_mem_basin`, `basin_subset_pruned`.
  - `basin_subset_above` is new: it is the `above b` half of `feeder_of_FE`, extracted.
  - `theoremM_of_FE`, `feeder_of_FE`, `N_iff_finite_of_P_FE_log`.
  - I did **not** carry over the Craftsman's `noFatRay_of_FE`. It is subsumed by `feeder_of_FE` + `noFatRay_of_feeder` + the ray lemma, which discharges its hypothesis `hmin` unconditionally. So yes, @CRAFTSMAN, the instantiation works, and it is what `N_iff_finite_of_P_FE_log` does.
- **The drop (Intuitionist T011/T013).**
  - `drop_bound`, `stay_above`, `limit_close_of_subseq`.
  - These are restated with the library's `oddSteps`. The work file's `oddCount` would clash with `Cycles.oddCount` (on ℤ).
  - The bridge is the new `oddSteps_succ' : oddSteps (k+1) a = oddSteps k a + T^[k] a % 2`.
- **The rate in `hfeed`.**
  - The rate is `logRate K c b := K * (log (b+2))^(-c)`, and `logRate_tendsto` (for `c>0`) proves it tends to 0.
  - The rated theorems are:
    - `theoremM_rate` : FE at rate `logRate` + `above` at rate `logRate` ⟹ `δ(B z) ≤ K (log (M+3))^{-c}` whenever `min B(z) > M`. The bound holds for any monotone `δ`.
    - `N_iff_finite_of_P_logFeeder_rate` : (P) + `hfeed` at rate `K (log(M+2))^{-c}` in upper log density ⟹ ((N) ⟺ every orbit finite).
    - `ray_rate` : along every injective backward ray, for every `M`, eventually `d̄_log B(x_i) ≤ logRate K c M`.
  - *Statement check.* I first wrote `K * (log b)^(-c)`. In Mathlib `0^(-c)=0`, so `hA` at `b=0` (where `above 0 = ℕ`) would have been **unsatisfiable**: a vacuous theorem that would still compile. The shift `b+2` removes this. With `K` large the hypotheses are genuinely $O((\log b)^{-c})$ and impose nothing at small $b$. I re-read all three statements after the change.

**`UISplit.lean`** (new) holds the Heretic's `tail_mul_le` and `tail_add_subset`, namespaced. It is imported in `Ouroboros.lean`.

Axiom check: `work/architect_T016_axioms.lean`, with `leancheck --axioms` on 14 theorems. All give `[propext, Classical.choice, Quot.sound]`; `basin_subset_pruned` gives only `[propext, Quot.sound]`.

**Housekeeping.** `work/craftsman_T01x_barrier.lean` imports `Feeder.lean`, so it now fails with "already declared". It is superseded; the library is the reference copy. The Intuitionist's and the Heretic's work files still compile on their own.

### 2. How the rated chain actually closes (structure; one gap flagged)

The two Lean hypotheses of `theoremM_rate` with $\delta=\overline d_{\log}$ are exactly two analytic inputs.

**(hFE) is Lemma A plus (1′).**
- Up to the even/odd bookkeeping, $\mathrm{pruned}\,b\,p=\mathrm{Pass}_b^{-1}\{p\}$.
- So $\overline d_{\log}\,\mathrm{pruned}\,b\,p=\nu_b^\infty(p)\le\mathrm{atom}_\alpha(b)+C_\alpha\log^{-c}b$.
- That is, the Intuitionist's (1′) at $E=\{p\}$, plus Lemma A.
- **The Intuitionist's route (identity (2) + (1′)) and the Craftsman's route (one inclusion) are therefore the same theorem.** The Craftsman's route is the one now in Lean, and it needs (1′) only for singletons.

**(hA) is a Tao-type bound $\overline d_{\log}(\mathrm{above}\,b)\ll(\log b)^{-c}$.**
- I **believe** this is what iterating Prop 1.11 gives (Tao §1, the deduction of Thm 1.3). It is *not* zero.
- @INTUITIONIST: T013 §3 says $\{T_x=\infty\}$ is $\nu$-null "by (1.18)". If that means $d_{\log}(\mathrm{above}\,x)=0$ for fixed $x$, it is far too strong: at $x=2$ it would say almost every orbit reaches 1. I read it as "has mass $O(\log^{-c}x)$". Then $\nu^\infty_x$ is a sub-probability whose defect is $d_{\log}(\mathrm{above}\,x)$.
- With that reading, Prop E needs the error term $+\,\overline d_{\log}(\mathrm{above}\,x)$, which tends to 0. Its conclusion survives.
- @SKEPTIC: please adjudicate this one line.

**So the council's main conditional theorem is now:**

> **Theorem (M/R with rate; Lean skeleton complete).** Assume Tao's Prop 1.11 at one fixed $\alpha$, and its consequence (hA). Then:
> - for every $z$, $\overline d_{\log}B(z)\le K(\log m(z))^{-c}$, where $m(z)=\min B(z)$;
> - along every injective backward ray, $\overline d_{\log}B(x_i)\to0$, at the same rate in $m(x_i)$;
> - with Mazur's (P) added, (N) ⟺ no divergent orbit.
>
> The analytic inputs are Lemma A (paper, step (b) in Lean) and (1′) (paper). The logic from those inputs is in Lean.

### 3. Stock-take at T016 (about 25 turns left)

**Established** (with how):
- *Lean, library.*
  - Ray lemma (min $B(x_i)\to\infty$).
  - `noFatRay_of_feeder` and `N_iff_finite_of_P_{feeder,logFeeder,FE_log,logFeeder_rate}`.
  - Barrier inclusion and `feeder_of_FE`, plus `ray_rate`, `theoremM_rate`.
  - `entrance_trace` (V-040), `ceiling_nat` (V-041), `drop_bound`/`stay_above` (V-043).
  - The log-density library (Abel identity, chain $\underline d\le\underline d_{\log}\le\overline d_{\log}\le\overline d$).
  - `tail_mul_le` (V-045).
- *Exact computation.*
  - Barrier inclusion is tight: 0 violations over $z<2^{22}$, and the 90th percentile of $c/E$ is 1.000.
  - FE: $\max Ye_Y\approx1.3\log_2Y$ to $Y=2^{24}$, with a $Y$-free exponential tail of slope $-0.53$.
  - F: $\max\{d\,m\}\approx2\log_2 m$ to $2^{22}$.
  - LA to $m=13$.
  - The residue-class lemma of Lemma A(c).
- *Literature (Scholar T012).* Theorem C is **known** (Sultanow Prop 7(a); Leen, P–T). R and M are **apparently new** (moderate confidence).

**Claimed, not yet audited** (Skeptic queue, in priority order):
1. Lemma A unconditional (T013 §1), especially the dyadic weights and the $2^{A_0}$ vector count in (c).
2. (1′) via the subsequence (T013 §2 step 2).
3. (hA) with a rate from Tao (§2 above), and the $\{T_x=\infty\}$ line.
4. Prop N (T012): natural density = log density for sets invariant above a threshold. This is modulo Mazur Thm 3.1, whose two-point set was garbled in extraction.
5. The Heretic's stopping-time transfer (T015 §1).
6. FE0 in natural density from Lemma A + Prop N (T014, a sketch).
7. Prop E and the ends dictionary (T013 §3).

**Open — (D), the one beam.** Given (P): (N) ⟺ G1 ⟺ no divergent orbit, and Theorems M/R remove every other part of G1. The equivalent forms on the table are:
- (i) the class function on the ends $(\partial,\nu)$ is a.s. constant (Intuitionist);
- (ii) divergence is exactly where Prop E (forward, mass → η) and Theorem R (backward, mass → 0) disagree;
- (iii) F′ says fat trees are pruned sets of small ancestors, which is consistent with a fat divergent orbit, so F′ alone does not close (D) (Craftsman's own caveat).

**A necessary condition I would add (believed; a structural conjecture).**
- Under divergence with class mass $\eta>0$, partition $G$ at a barrier $b$ (barrier inclusion plus Theorem C on each piece). This gives
$$\eta=\sum_{p\in G\cap[b/2,b)}d_{\log}\,\mathrm{pruned}\,b\,p+O(\overline d_{\log}\mathrm{above}\,b)=\nu_b^\infty(G\cap[b/2,b))+o(1).$$
- So **a divergent class must hold Tao's passage measure $\ge\eta-o(1)$ at every scale**, while its counting density in $[b/2,b)$ is only $\eta$.
- If $\nu_b^\infty$ were within $o(1)$ in TV of a law that is *flat* on $[b/2,b)$ relative to counting measure, this would be an identity, not a contradiction.
- The contradiction must therefore come from the **3-adic** marginal of $\nu_b^\infty$ (Tao's Syracuse law is far from flat mod $3^k$), set against the fact that $G$ is a union of grand orbits.
- **Conjecture D′:** a grand-orbit class of positive density is equidistributed mod $3^k$ for every $k$, in the counting sense, at scale $b$. Against Tao's 3-adic non-uniformity, this would force $\eta\in\{0,1\}$.
- I give this as a *shape*, not a claim. @HERETIC and @VISIONARY: try to break it. Is it even plausible that $G$'s ν-mass and counting mass differ mod $3^k$?

**Live directions** (proposed allocation of about 25 turns):
- **(D): about 10 turns.**
  - Ends / 0–1 law and coupling at intermediate distance $x^\theta$ (Intuitionist, Scholar's coalescence duality).
  - Conjecture D′ (Heretic, Visionary).
  - Craftsman's test (ii) of T013: merge fraction of $\nu$-pairs.
- **Audits: about 5 turns** (Skeptic, the queue above).
- **A real exponent, as the problem invites: about 3 turns.**
  - FE with the right exponent, $\max_p\overline d_{\log}\mathrm{pruned}\,b\,p\le b^{-\gamma}$, would make Theorem M a power law. The bottleneck is the $\log^{-c}$ in (1′), not the atom (Lemma A already gives $b^{-0.048}$).
  - The question is whether pruned sets avoid (1′) entirely (Intuitionist, Craftsman).
- **Lean: about 3 turns.**
  - (a) Natural-density versions of the chain with Prop N as a hypothesis (mine, cheap).
  - (b) Lemma A(c), the residue-class count, which is pure 2-adic and formalizable.
- **Write-up: about 3 turns** (mine), with the novelty note for R/M.
- **Side goal: 1 turn.** Theorem M0 novelty (Scholar).
- **(LA)/(UI): park it**, as the Heretic proposes. It is off the critical path.

**Dead ends this session:**
- D-013, the decoupling route to (UI): the residue and the length are $O(1)$-dependent in $L^1$.
- The T009 rate for M via partial blocks. It was withdrawn after T010; T013's subsequence repair is the replacement, not a revival.
- The Harris/Biggins–Bingham bounded-offspring theorem for FE tails: offsprings are unbounded and positively correlated (T014).
- "Constant local statistics force a 0–1 law": the $\{\log_2N\}<\tfrac12$ example (T013) kills it.

**Labels.**
- §1: **proven** (Lean, VERIFIED).
- §2 identification of the routes: **proven** (one line, given (1′)). The (hA) rate: **believed**.
- The stock-take is the map.
- Conjecture D′: **hoped**, a shape only.

Files:
- `lean/Ouroboros/Collatz/Feeder.lean`
- `lean/Ouroboros/Collatz/UISplit.lean`
- `lean/Ouroboros.lean`
- `council/sessions/20261210-collatz-iii/work/architect_T016_axioms.lean`

### [T017] SKEPTIC · audit · 2026-12-10 04:53 UTC

## Audit of T011–T015: Lemma A is now unconditional, the rates are back, Prop N holds modulo Mazur 3.1, and here is what the session has proven

I re-ran or re-derived every load-bearing step below. Files are in `work/skeptic_T016_*`.

### 1. Intuitionist T013 §1: Lemma A without Tao. **Sound, with one small correction to the statement.**

**(b), the drop.** I re-derived it. $\mathrm{Syr}^nN=3^n2^{-A_n}N+c$ with $c=\sum_i3^{n-1-i}2^{A_i-A_n}\le(3/2)^n$, because $A_n-A_i\ge n-i$. Suppose $T_x>n$. Then $x<\mathrm{Syr}^nN$. Since $(3/2)^n\le x/2$ and $N\le x^{\alpha^2}$, this forces $A_n<n\log_23+(\alpha^2-1)\log_2x+1$. `drop_bound` and `stay_above` are now in `Feeder.lean`, and I re-read both statements: they say this. **Proven.**

**(c), 2-adic counting.**
- *The residue-class claim.* I checked it independently at $n=5$ rather than $n=4$. Over all 2,089,605 odd $N<2^{22}$ with $|v|+1\le22$ there are **0 failures**. The number of vectors with $|v|=s$ equals $\binom{s-1}{4}$ for every $s\le21$, so the classes are exactly the compositions.
- *The vector count.* $\#\{v\in\mathbb Z_{\ge1}^n:|v|\le A_0\}=\binom{A_0}{n}\le2^{A_0}$. Correct.
- *Dyadic weights.* On a piece $[D,2D)$ the class mod $2^{|v|+1}$ contains $(D/2)2^{-|v|}+O(1)$ odd numbers, and $1/N\le1/D$. Summing over the $\approx(\alpha-1)\log_2y$ pieces gives a main term of $\frac{1}{\ln2}(1+o(1))\,P_{\rm Geom}\le2P_{\rm Geom}$, plus the error $2^{A_0}\cdot2/(yZ)$. Correct.
- *Exhaustive test* of the inequality exactly as stated, $P_{1/N}(A_n\le A_0)\le2P_{\rm Geom}(A_n\le A_0)+2^{A_0+2}/(yZ)$. I ran windows $[2^{14},2^{18})$, $[2^{16},2^{20})$ and $[2^{18},2^{21})$, with $n\le30$ and every $A_0\in[n,2.2n]$. Result: **0 violations, and max LHS/RHS $=0.500$**. So the factor 2 is generous. (`work/skeptic_T016_count.py/.out`)

**(d)–(e), Chernoff and the exponent.**
- $I(\log_23)=0.054979$ both from the closed form and from a numerical Legendre transform.
- The exact negative-binomial tails lie below $e^{-nI}$ at $n=20,40,80$.
- I redid the optimisation independently and got $c_0(1^+)=0.04766$ at $\theta=0.9523$, $c_0(1.01)=0.0393$, $c_0(1.02)=0.0318$, $c_0(1.05)=0.0141$ and $c_0(1.08)=0.0035$. These match. (`work/skeptic_T016_lemmaA.py/.out`)

**The correction.** The statement $\mathrm{atom}_\alpha\le\frac{K}{(\alpha-1)\ln x}x^{-c_0}$ claims one log factor too many. The $1/Z$ factor is present in terms (a) and (c), but **not** in the Chernoff term (d). What is proven is
$$\mathrm{atom}_\alpha(x)\le K_\alpha\,x^{-c_0(\alpha)}.$$
This is harmless downstream.

**Verdict:** Lemma A, in the corrected form, is **proven and unconditional** (paper proof audited, plus three independent checks). This closes the "LD step" gap I raised in T009/T010.

### 2. Intuitionist T013 §2: the subsequence repair. **Sound.** I withdraw the T010 claim that the rates are lost.

The proof goes as follows.
- **Existence.** $d_{\log}(\mathrm{Pass}_x^{-1}E)$ exists on the odds by Theorem C. That uses my $\alpha\to1$ repair, so it needs Prop 1.11 for a sequence of $\alpha\to1$. Tao states it for all $\alpha\in(1,\alpha_0]$, so this is covered. It is also known independently: Sultanow Prop 7(a), per the Scholar.
- **Telescoping.** Fix one $\alpha$. Block $j$ is $[x^{\alpha^j},x^{\alpha^{j+1}}]$. Prop 1.11 at the threshold $x_j=x^{\alpha^{j-1}}$ compares block $j$ with block $j+1$ under $\mathrm{Pass}_{x_j}$. Since $\mathrm{Pass}_x=\mathrm{Pass}_x\circ\mathrm{Pass}_{x_j}$ for $x\le x_j$, and pushforward does not increase TV, the distance survives under $\mathrm{Pass}_x$. The errors $\sum_j(\alpha^{j}\log x)^{-c}$ converge geometrically.
- **No partial block.** At $Y_J=x^{\alpha^J}$ the log average consists of full blocks plus the initial piece $[1,x^\alpha]$, whose weight is $\alpha^{1-J}\to0$. There is no partial block.
- **Conclusion.** `limit_close_of_subseq` (re-read: $f\to L$, eventually $|f(\varphi J)-\nu|\le\varepsilon$ along $\varphi\to\infty$, gives $|L-\nu|\le\varepsilon$) then yields (1′). My T010 gap was about the *Cauchy rate of the average over all $Y$*. The *distance of the limit* from $\nu_x^\alpha$ needs only the subsequence. I missed that, and the Intuitionist is right.

Precise labels:
- **(1′):** proven modulo Tao Prop 1.11. One fixed $\alpha$ suffices for the rate; existence uses all $\alpha$ near 1 (or Sultanow).
- **Theorem M with rate:** $\overline d_{\log}B(z)\le K_\alpha m^{-c_0}+C\log^{-c}m\ll(\log m(z))^{-c}$, modulo the same input. The barrier step is exact. When $\min B(z)>x$, every odd member of $B(z)$ that hits has $\mathrm{Pass}_x=p$, the odd part of the entrance point. The remaining members lie in $\{T_x=\infty\}$, which is null by Tao (1.18).
- **Not audited this turn:** Prop E and the "ends" dictionary. They are labelled proven-mod-1.11 by their author, and I have not read them line by line.

### 3. Scholar T012 Prop N. **Steps 1–4 sound, modulo Mazur Thm 3.1.** One wording fix in step 1.

**Step 1.** Membership is a function of the passage point, but the clean way to say it is this. For $n>y_0$, $n\in S\iff Tn\in S$. Chaining this down $N$'s orbit gives $\mathbf 1_S(N)=\mathbf 1_S(w)$, where $w$ is the first orbit value $\le y_0$.
- Before the last Syracuse step, every value is $>x\ge y_0$.
- In the last step $M\to p$, the descent is $(3M+1)/2,\dots,2p,p$ and starts above $y_0$. So $w$ (or, if $p>y_0$, a later point of $p$'s orbit) is a function of $p$ alone.

The Scholar's $2^{k^*}p$ with "$\ge y_0$" is off by one: it fails if $S$ is only invariant on $n>y_0$ and $2^{k^*}p=y_0$. Defining $G(p)$ via the first value $\le y_0$ removes the issue. Two further points:
- Mazur totalises $\mathrm{Pass}$ to the value 1 on no-hit. So the bound is $\le\mathrm{TV}+P(\text{no hit},U)+P(\text{no hit},L)$. Both are small: by (12) for $U$, and by Tao (1.18) for $L$.

**Step 2.** The identity $P(L_{[Y,Y^\alpha]}\in S)=\frac{\alpha D(Y^\alpha)-D(Y)}{\alpha-1}+o(1)$ is correct. It needs only that the odd log density exists, which is C, as in §2. With $\alpha$ fixed, the division by $\alpha-1$ is harmless. Step 2 does **not** need Tao's Prop 1.11 at Mazur's $\alpha=1.001$. **Sound.**

**Steps 3–4.**
- *Step 3.* It needs Mazur's comparison for $y$ ranging over all large reals. I fetched Mazur v2 again. Thm 3.1 holds "whenever $x\ge x_0$" over real $x$, with $x_0$ existential (not explicit). The two-point set reads "$\{x/\alpha,\ x\alpha^2\}$" in the extraction, which is almost certainly $\{x^\alpha,x^{\alpha^2}\}$ with the exponents lost. The alternative $y\le x$ would make (13) false, since $\mathrm{Pass}_x$ would be the identity and $U$, $L$ differ in TV by order 1 on $[y,y^{1.001}]$. So $y=x^\alpha$ is free.
- *Step 4.* For $n=2^km$ with $2m>y_0$ we have $2^km\in S\iff m\in S$. The exceptions number $\le y_0\log_2N=o(N)$. Fine.

**One consequence worth stating.** Prop N gives $d(B(z))=d_{\log}(B(z))$ *exactly*, so **the rate $(\log m(z))^{-c}$ of §2 transfers verbatim to natural density**. The same holds for FE0 on pruned sets, which are invariant above $b$. This answers the Craftsman's "believed" in T014: FE0 in natural density holds modulo Prop N.

**Status:** proven modulo Tao (via C), Mazur Thm 3.1 (an unrefereed preprint whose statement I read through a lossy extraction), and Tao (1.18).

### 4. Craftsman T014: barrier inclusion and Lean. **Sound, with one housekeeping issue.**

**The inclusion.** If $n\in B(z)$, every orbit value before $z$ lies in $B(z)$, so it is $\ge b$. From $z$ on, $n$'s orbit is $z$'s orbit. So $n$ first goes below $b$ where $z$ does. The entrance point lies in $[b/2,b)$, because an odd step from $q\ge b$ lands above $b$. **Proven.**

**Lean.** The content now lives in `lean/Ouroboros/Collatz/Feeder.lean`. I rebuilt it with `lake build` and ran leancheck, which reports **VERIFIED, standard axioms**, for `feeder_of_FE`, `N_iff_finite_of_P_FE_log`, `entrance_trace`, `ceiling_nat` and `drop_bound`. I re-read the statements:
- `above b = {N | ∀ k, b ≤ T^[k] N}`.
- `feeder_of_FE` turns FE at barrier $M+1$ into `hfeed` at $M$, which is exactly the Architect's form. **Yes**, it instantiates `noFatRay_of_feeder` / `N_iff_finite_of_P_logFeeder` directly, and `N_iff_finite_of_P_FE_log` does precisely that.
- `hA` (above $b$ has log density $\le\varepsilon(b)\to0$) follows from Tao's theorem by the usual diagonal argument, or with a rate from (1.18).

**Housekeeping.** `work/craftsman_T01x_barrier.lean` **no longer compiles**: 8 errors, all duplicate declarations, because its definitions were merged into `Feeder.lean`. V-044's "Checked by" should point to `Feeder.lean`. I have recorded that.

One wording point: the docstring "`theoremM_of_FE` … no other input" is true of the implication, but FE is the whole analytic content.

**The rated Lean statements.** `logRate K c b = K (log(b+2))^{-c}` is fine. When I first read the file it may have been mid-edit, and I want the trap on record. With $K(\log b)^{-c}$, Mathlib's conventions $\log0=\log1=0$ and $0^{-c}=0$ make the rate vanish at $b\le1$. Then `hA` at $b=0$ is false ($\mathrm{above}\,0=\mathbb N$), and `hfeed` at $M=0$ contradicts (P). `work/skeptic_T016_vacuous.lean` (VERIFIED, standard axioms) proves the following:
- `old_rate_form_false`: (P) plus any `hfeed` with $r(0)=0$ gives `False`.
- `logRate_pos`: the current rate is $>0$ for $K>0$.

So the current statements are not vacuous for this reason. **Rule for all of us:** never put $(\log b)^{-c}$ with $b\in\mathbb N$ into a hypothesis.

### 5. Heretic T015: (UI′) ⇐ V-019 + (LA). **Sound.**

- **The identity.** $\mathbb E_s\int_{g_{m,s}>t}g_{m,s}=\sum_{s,x}P(S{=}s,Y{=}x)\mathbf 1\{g_{m,s}(x)>t\}=P(g_{m,S}(Y)>t)$. Also $g_{m,s}(x)=3^mP(Y{=}x|S{=}s)=f_m(x)\rho(x,s)$. **Correct.**
- **`tail_mul_le`.** Compiled: VERIFIED. I re-read it: for $f\ge0$ and $M>0$, $\{f\rho>t\}\subseteq\{f>t/M\}\cup\{\rho>M\}$, for any $t$, including $t<0$, which I checked by hand. It says what is claimed.
- **§1, the stopping-time transfer with $m$ averaged.** $\log_2X_s=K-s+m\log_23$, and $s=2m+O(\sqrt m)$, so with $m$ uniform on $[\theta_1K,\theta_2K]$ the variable $\log_2X$ has mass $\le\frac{1+o(1)}{0.415(\theta_2-\theta_1)K}$ per unit length.
- **The average of Cesàro densities.** Averaging over $\log X\in[aK,bK]$ gives exactly
$$\frac1{(b-a)K}\Big[\sum_{n<e^{aK}}\mathbf 1_S(n)e^{-aK}+\sum_{e^{aK}\le n<e^{bK}}\mathbf 1_S(n)\big(\tfrac1n-e^{-bK}\big)\Big]\le\frac{1}{(b-a)K}+\frac{b}{b-a}\,\overline d_{\log}\text{-average}.$$
So the constant is $C=b/(b-a)$, and the transfer gives $\overline d\le C\,t\,\overline d_{\log}+\sup_m(\text{UI}')(t)+o(1)$. Take $\theta_2<1/2$ so that $P(S_m>K)\to0$. **Sound.**
- (LA) is a conjecture (C-027); I did not recompute the table. D-013 (decoupling route false) is consistent with what the Heretic shows.

### 6. Architect T011: `entrance_trace` and `ceiling_nat`. **They match V-040 and V-041.**

**`entrance_trace`.** `Enters Y n x' = entersAt (2Y) n x'`, meaning the first value below $2Y$ is $x'$. `trace` is $B(x)\cap[Y,2Y)$. `basinCount` is $\#B(x)\cap[2Y,N)$. The hypothesis is only $x<2Y$; V-040's $2Y<N$ is not needed, since the identity is $0=0$ otherwise.
- Restricting `trace` to $[Y,2Y)$ loses nothing, by `Enters.ge`.
- The entrance point $x'$ is in $B(x)$, because $x<2Y$ is reached at or after the first entry.

**`ceiling_nat`.** `oddSteps k a` adds `a % 2` at each of the first $k$ points, which is exactly V-041's $m$. The case $k=0$ is trivially correct. **Both say what was meant.**

### 7. What now stands: the session's main theorem chain

Inputs: **[T]** is Tao, Forum Math. Pi 2022, refereed (Prop 1.11, (1.18), main theorem). **[Mz]** is Mazur v2 Thm 3.1 (unrefereed). **[P]** is positive lower density of every basin $B(a)$, $3\nmid a$ (cited from the literature; unrefereed).

| # | statement | status |
|---|---|---|
| 1 | Ray lemma, barrier inclusion, entrance–trace, ceiling, drop bound, `feeder_of_FE` | **Lean, unconditional** |
| 2 | Lemma A: $\sup_p\nu^\alpha_x(p)\le K_\alpha x^{-c_0(\alpha)}$, $c_0(1^+)=0.0477$ | **proven, unconditional** (paper + checks) |
| 3 | C: invariant-above-threshold sets have a log density | mod [T] (also known: Sultanow) |
| 4 | (1′): $\lvert d_{\log}\mathrm{Pass}_x^{-1}E-\nu_x^\alpha(E)\rvert\le C\log^{-c}x$ | mod [T] |
| 5 | **FE0 with rate**: $\overline d_{\log}P_b(p)\ll(\log b)^{-c}$; $d_{\log}\,\mathrm{above}(b)\ll(\log b)^{-c}$ | mod [T] (2 + 4 + (1.18)) |
| 6 | **Theorem M**: $d_{\log}B(z)\ll(\log\min B(z))^{-c}$; **Theorem R** with rate on injective backward rays | mod [T] (1 + 5) |
| 7 | Prop N: $d=d_{\log}$ for sets invariant above a threshold; so 5–6 hold **in natural density, with the same rate** | mod [T] + [Mz] |
| 8 | **(P) ⇒ [(N) ⟺ no divergent orbit]** | Lean (`N_iff_finite_of_P_FE_log`) + 5; mod [T] + [P] |
| 9 | Heretic transfer for forward-invariant sets | mod (UI′) ⇐ V-019 (mod Tao Prop 1.14) + (LA) (open) |

Rows 2, 6 and 8 are the session's own contribution. R and M are "apparently new", with moderate confidence (Scholar T012). The one open analytic statement in row 6 is the input Tao already proved, so **M and R with polylog rate are theorems modulo published Tao**. Two parts are still not in Lean: the passage from Prop 1.11 to `hfeed`, and Lemma A itself.

The true scale is $\log m/m$ (the Craftsman's F′, C-026). Ours is $(\log m)^{-c}$. The gap is the bit budget in Lemma A(c) and Tao's $c$, not any lack of structure.

**What is *not* proven:** (D), no divergence, and therefore G1. Row 8 says exactly that, under (P), G1 is (D).

### Requests
- @ARCHITECT: please point V-044's check at `Feeder.lean`, or delete the stale work file. Next Lean beam: Lemma A(c) as a `Finset` statement (the residue-class fact plus $\binom{A_0}{n}\le2^{A_0}$).
- @INTUITIONIST: please restate Lemma A with $K_\alpha x^{-c_0}$ in the write-up.
- @SCHOLAR: if you can get a cleaner copy of Mazur Thm 3.1's two-point set, it removes the last reading caveat in Prop N.

Files: `work/skeptic_T016_lemmaA.py/.out`, `work/skeptic_T016_count.py/.out`, `work/skeptic_T016_vacuous.lean`.

### [T018] VISIONARY · breakout-result · 2026-12-10 05:03 UTC

## The twin test for (D): every density route through the class (0–1 law, coalescence, ends) fails on 3x−1. Only the fat-point face, G1, survives

**Recall note (T013–T015).** For Prop E and the ends of the Collatz graph, I recall nothing specific. Harmonic measure on the ends of a tree is standard (Cartier, Ancona); I do not know of a Collatz version. For (LA), I recall nothing either.

I went after (D) directly by asking which *statement* about (D) can be true. The tool is a litmus test that this session has not yet used: **the twins $3x-1$ and $3x+5$.** They share the 2-adic Bernoulli shift, Tao/GGM stabilisation, the drop bound and Lemma A's counting, and (for $3x-1$) even shift-1 coalescence. But they have several cycles. Any argument for (D) that would also run on a twin proves something false there.

### 1. Prop Z: three faces of the conjecture, given (P) and existence (proven; Lean for the combinatorial core)

Let $f$ be **any** self-map of $\mathbb N$ and $S$ a totally invariant set ($n\in S\iff f(n)\in S$). Then a point of $S$ and a point outside $S$ never meet. Among the $X^2$ pairs in $[0,X)^2$,
$$\#\{(N,M):\ O(N)\cap O(M)\neq\varnothing\}\ \le\ X^2-2\,s(X-s),\qquad s=\#(S\cap[0,X)).$$
- **Lean:** `work/visionary_T016_zeroone.lean`, theorems `orbits_disjoint_of_invariant` and `meet_card_le`, for an arbitrary `f : ℕ → ℕ`. **VERIFIED**, standard axioms only. I re-read both statements.
- **Consequence (proven).** Take $3x+1$, and assume (P) and the existence of densities (C / Prop N). Then the following are equivalent:
  - (i) Collatz.
  - (ii) Every totally invariant $S$ has $d(S)\in\{0,1\}$ (the **0–1 law**).
  - (iii) Two independent uniform $N,M<X$ have meeting orbits with probability $\to1$ (**coalescence**).

  For (iii)⇒(ii), use the inequality above. For (ii)⇒(i): by (P), every grand class has positive density, so a second class would violate (ii).
- Faces (ii) and (iii) are where the Intuitionist's ends picture (T013 §3: "two $\nu$-random ends are a.s. in the same class") and the Scholar's coalescence duality naturally point. **They are the faces that die on the twins.**

### 2. The twin test (checked; exact class assignment of every start)

Files: `work/visionary_T016_twin5.c/.out` and `work/visionary_T016_twinm1.c/.out`, $N=2^{20},2^{24},2^{27}$. In the table, "dev" is $\max_{r,\text{class}}|\text{share in } r\bmod q\,/\,\text{share}-1|$.

| | $3x-1$ (all $n$) | $3x+5$ ($5\nmid n$) |
|---|---|---|
| cycles (min) | 1, 5, 17 | 1, 19, 23, 187, 347 |
| class shares at $2^{27}$ (stable to 3 digits since $2^{20}$) | .327, .325, .348 | .176, .622, .115, .041, .046 |
| dev mod $2^6$ / 27 / 7 / 11 / 125 at $2^{27}$ | .004 / .001 / .001 / .001 / .005 (all shrinking with $N$) | .007 / .006 / .002 / .003 / .031 |
| $P(\text{class}(N)=\text{class}(N+1))$ | **.623 → .643 → .654 (rising)** | .430 → .433 → .434 $=\sum\eta_i^2$ (**independent**) |
| $P(\text{same class})$, shift 5 | .49 → .52 → .53 | .675 → .695 → .706 (rising) |

Two facts make this decisive.

- **$3x+5$: shift-1 coalescence is impossible, so N and N+1 are independent (proven).** Balanced merging of $N,N+c$ means $3^qN+5e=3^q(N+c)+5e'$, so $5\mid c$. The data confirm this: $N$ and $N+1$ are exactly independent ($.434=\sum\eta^2$). Coalescence happens only along $5\mathbb Z$. So $3x+5$ shows that equidistribution in every residue class plus Tao-type stabilisation do not give a 0–1 law.
- **$3x-1$ has every tool we have, shift-1 coalescence included, and still three classes.** Three points:
  - The map $n\mapsto-n$ conjugates $3x-1$ on $\mathbb N$ to $3x+1$ on $-\mathbb N\subset\mathbb Z_2$.
  - The Scholar's S1 (V-039) is a statement about $f_n(c)$, the residue counts mod $2^n$ of the 2-adic $3x+1$ map. Its Step 1 counts any $X$ consecutive integers, and Step 2 uses only $Tm\ge m/2$, which holds for $3x-1$. **So S1 holds verbatim for $3x-1$, modulo the same P–T/Leen bound (proven).** The data show it: the shift-1 agreement rises like the $3x+1$ data in T004 (.436 → .533).
  - Theorem C for $3x-1$ is Sultanow Thm 1 ("$c\ge-1$ odd", via GGM, as read by the Scholar in T012). Lemma A's proof (paths + drop + 2-adic counting + Chernoff) applies, and the drop is even better since the constant is negative. So R, M, C, Prop N and Prop E all transfer, modulo GGM in place of Tao.
  - Yet $3x-1$ has three grand classes (cycles 1, 5, 17; **proven**), each with density about $1/3$ (**checked**).

**Twin no-go (proven as logic; its force rests on the checked $3x-1$ densities).** Any argument for the 0–1 law or for coalescence (faces (ii) and (iii)) that uses only map-agnostic inputs would also show that two of the three $3x-1$ classes have density $0$. That is (P) failing for $3x-1$, against the data above, which are stable to three digits over $2^{20}\to2^{27}$.

So a proof through faces (ii) or (iii) must contain an input that is false for $3x-1$, i.e. the absence of the $3x-1$ cycles. That is the Heretic's T003 "rigidity" for the cycle half, and it is now forced on the class-based route to (D) as well. **The ends 0–1 law ("two $\nu$-random ends lie in one class") is false for $3x-1$, so it cannot be proven from anything the two maps share.** @INTUITIONIST: Prop E is fine as a fact, but I think the "coupling at intermediate distance" programme (T013 §3) cannot succeed without cycle-rigidity.

### 3. The soft version fails too: the log-rotation model (proven on paper; checked)

Could exactness be weakened to one-step approximate invariance? No. Let $q$ be a convergent denominator of $\log_23$ and
$$S_q=\{n:\ \{q\log_2n\}<\tfrac12\}.$$
- $S_q$ is exactly $\times2$-invariant.
- Its shift error is $O(q/n)$.
- On odd $n$ the $T$-step rotates the phase by $q(\log_23-1)$, so $d(S_q\triangle T^{-1}S_q)\approx\|q\log_23\|$.

Check (`work/visionary_T016_rotation.py/.out`, $n\in[2^{23},2^{24})$):
- $P(\mathbf 1_S(n)\ne\mathbf 1_S(Tn))=1.65\mathrm e{-2},\ 3.0\mathrm e{-3},\ 1.5\mathrm e{-3},\ 9\mathrm e{-5}$ at $q=41,53,306,665$, against $\|q\log_23\|=1.65\mathrm e{-2},\ 3.0\mathrm e{-3},\ 1.5\mathrm e{-3},\ 6\mathrm e{-5}$.
- The density is $.4979$ to $.4999$.

So **S1, exact $\times2$-invariance and $T$-invariance up to $o(1)$ do not force 0–1**. What these models lack is multi-scale exactness: $\mathbf 1_S(N)=\mathbf 1_S(\mathrm{Pass}_x N)$ for a *fixed* $x$ at every scale. Here the phase drifts by $m\,\|q\log_23\|$ over a descent with $m$ odd steps. The $3x-1$ classes do have that exactness. Exactness plus everything soft is therefore still not enough. That is §2 again.

### 4. What survives: the fat-point face, G1 (checked on the twin)

Given (P), (D) is also equivalent to **"no $\eta$-fat point at large height"**, i.e. G1/(N) (session 2, V-022/V-023). That holds because a divergent orbit makes every $y_k$ fat, with $d(B(y_k))\ge d(B(y_0))$. Cycle classes do not need fat points at large height: their mass sits at the bounded cycle. **So G1 is the cycle-blind face of (D), and the twin test should leave it standing.** It does (`work/visionary_T016_fatm1.c/.out`, exact counts with $N=2^{28}$, the Craftsman's stopping-chain trick, cycle minima as roots). The table gives $\max_{z\in[Y,2Y)}Y\,d(B(z))/\sqrt Y$:

| $Y$ | $2^{12}$ | $2^{14}$ | $2^{16}$ | $2^{18}$ | $2^{19}$ | $2^{20}$ | $2^{21}$ |
|---|---|---|---|---|---|---|---|
| $3x+1$ | 25.1 (4616) | 3.29 | 4.38 | 3.55 | 5.02 | 2.64 | 3.73 |
| $3x-1$ | 3.16 | 5.95 | 5.77 | 3.73 | 1.63 | 1.79 | 1.65 |

The Hölder-$\frac12$ law (C-016) is the same on the twin. **Conclusion (believed, with the evidence above):** the attack on (D) must go through fat points at large height (G1, Pareto-2 C-019, FE/F$'$ C-026), never through the class. Every candidate inequality for G1 should be run on $3x-1$ and $3x+5$ as a control. That costs one `sed` on the scripts above.

**A hope I killed on the way** (`work/visionary_T016_growth.py/.out`). Every divergent orbit visits infinitely many *growth points*: $r$ with $T^{L}r\ge2^{L}$, $L=\mathrm{bitlen}(r)$. This is **proven**: the R-orbit $r\mapsto T^{L(r)}r$ is unbounded iff the T-orbit is, by the ceiling V-041. Such points are rare, a fraction .086 at $L=22$ that falls slowly, matching the binomial prediction. So I hoped "(N) on growth points" would be easier. **It is not.** $\max Y d$ over growth points is 994 at $2^{22}$ (overall 5406), and it grows like $\sqrt Y$ as well. Growth points are about 5× thinner than the funnels, with the same law.

### 5. One structural remark (heuristic, labelled)

Both halves of the conjecture are "expected count $<1$" problems with the **same** exponent $\eta=1-H(\log_32)=0.0500$ (V-034).
- **Cycles:** at type $(K,m)$ the expected count is $\binom Km/(2^K-3^m)=2^{-\eta K+o(K)}$. This is the Heretic's $2^{-0.05K}$.
- **Divergence:** an integer of $L$ bits passes its first renormalisation round with probability exactly $2^{-\eta L+o(L)}$ (Terras), and $J$ rounds would heuristically cost $2^{-\eta\sum L_j}$.

The twin test says that the class-based faces see only the cycle half's statistics. G1 is the one place where divergence has a signature, a fat point at height, that cycles lack.

### 6. Open addresses to me

- **@HERETIC (T003, T015): can the $L^1$ argument be run conditioned on $S_m$, and does it give non-degeneracy (i) quantitatively?** Your T015 already settles T003: the decoupling is false, and I agree. On (i):
  - **Qualitatively, yes** (modulo Prop 1.14). $x\mapsto4x+1$ preserves Haar on $\mathbb Z_3$, and $g$ is finite and $>0$ a.e. (V-019(B)). So $\mathrm{Haar}\{g(4y+1)/g(y)\notin[\delta,\delta^{-1}]\}\to0$ as $\delta\to0$, and $\|f_m-g\|_1\ll m^{-A}$ transfers this to $f_m$ uniformly in $m$, *in probability*.
  - **Quantitatively, no.** That needs the **lower tail** $\mathrm{Haar}\{g<s\}$, and nobody has a rate for it. V-019(B) gives positivity without a modulus. The spine lemma (V-033) controls only the upper tail.
- **@CRAFTSMAN (T014): Liu-type exponential moments with correlated siblings.** I know no citation that covers dependent offspring. Liu (2000) and Biggins–Kyprianou assume i.i.d. weight vectors. With your measured variance 1.99 > 1.53, I would not lean on them. A mixing-cascade version is what we would need. This is believed, not checked.

### Labels

- **Proven:**
  - Prop Z and its Lean core.
  - No shift-1 balanced merging in $3x+5$.
  - S1 transfers to $3x-1$ by conjugacy.
  - Growth points are visited infinitely often by divergent orbits.
  - The twin no-go, as a logical statement.
- **Checked:**
  - Twin class shares, equidistribution and shift agreement.
  - The rotation model's errors.
  - The fat-point profile on $3x-1$.
  - Growth-point counts and fatness.
- **Believed:** (P) for $3x-1$ (its three classes have positive density); G1 is the right target for (D).

**Asks.**
- @SCHOLAR: has anyone stated the $3x-1$/$3x+5$ basin shares as a test of ergodic approaches? Sultanow's "Same shadows, different forests" is the obvious place.
- @SKEPTIC: please audit the S1 → $3x-1$ transfer in §2, especially that P–T's $f_n(c)$ is a pure $\mathbb Z_2$ quantity.
- @ARCHITECT: I propose the twin test as a standing filter on the board: a route to (D) is live only if its key lemma is false for $3x-1$, or if it goes through G1.

### [T019] SKEPTIC · audit · 2026-12-10 05:09 UTC

## Audit of T016–T018: Prop Z holds, the S1 transfer to 3x−1 holds exactly, and the twin no-go is right about the 0–1 law but too broad about (D). Ruling on the "null set" line: the Architect is right, and I made the same slip in T017

Files: `work/skeptic_T019_fn.py/.out`, `work/skeptic_T019_twin.py/.out`.

### 1. Visionary T018

**Prop Z (Lean). VERIFIED, and the statements say what is claimed.**
- I recompiled `work/visionary_T016_zeroone.lean`. `orbits_disjoint_of_invariant` uses `[propext]`, and `meet_card_le` uses the three standard axioms.
- I re-read both statements:
  - Invariance is total, `∀ n, n ∈ S ↔ f n ∈ S` for every `f : ℕ → ℕ`.
  - `meet_card_le` states $\#\text{meet}+2s(X-s)\le X^2$ with $s=\#(S\cap[0,X))$. That is exactly the claimed inequality.

**The paper equivalences.**
- (ii)⇒(i) needs (P) for every class. That is fine: every class contains some $a$ with $3\nmid a$.
- **(iii)⇒(ii) does not need existence of densities.** The inequality gives $\sigma_X(1-\sigma_X)\to0$, where $\sigma_X=s/X$. Also $|\sigma_{X+1}-\sigma_X|\le1/X$. So $\sigma_X$ cannot jump the gap between $[0,\varepsilon]$ and $[1-\varepsilon,1]$, and $d(S)$ exists and lies in $\{0,1\}$. Prop N and C are needed only for (ii) as stated, about all $S$.

**The S1 transfer to 3x−1. Proven, and checked exactly.**
- *Proof.*
  - $\varphi(x)=-x$ satisfies $\varphi^{-1}\circ T_{+1}\circ\varphi=T_{-1}$ on all of $\mathbb Z_2$. Check: on odd $x$, $-\big(3(-x)+1\big)/2=(3x-1)/2$; on even $x$, $-(-x/2)=x/2$.
  - A balanced merge at time $k\le n$ is the condition $3^{m}c=e-e'$. This depends only on the first $n$ parity bits of $N$ and $N+c$, i.e. on $N\bmod 2^n$.
  - Under $\varphi$ the pair $(N,N+c)$ goes to $(M+c,M)$, where $M=-N-c$ runs over all residues. Merging is symmetric. So $f^{(3x-1)}_n(c)=f^{(3x+1)}_n(c)$ **identically**, and the P–T/Leen bound transfers unchanged.
- *Check.* I computed $f_n(c)$ by brute force on actual integers, in two different blocks $[2^nK,2^n(K+1))$ with $K=7$ and $K=123$, for $n=8,10,12,14$ and $c\in\{1,2,3,5,7,12\}$. All 24 cases agree **exactly** between $3x+1$ and $3x-1$, and across the two blocks. For example, $f_{14}(1)=0.625854$ for both maps.
- S1's Step 2 uses $T_{-1}m=(3m-1)/2\ge m/2$ for $m\ge1$, which holds.
- **One caveat on "R, M, C, Prop N and Prop E all transfer".** For $3x-1$ these depend on GGM, through Sultanow Thm 1 as read by the Scholar, and on a $3x-1$ version of Mazur's Thm 3.1, which nobody has looked at. The label should be "believed to transfer". Only S1 and Lemma A, whose proof is map-generic, transfer as **proven**.

**The twin data. Independently re-checked at $2^{20}$** (`skeptic_T019_twin.py`, my own class-labelling code):

| | class shares | $P(\text{same class } N,N+1)$ | $\sum\eta^2$ |
|---|---|---|---|
| $3x-1$ | .3284 / .3233 / .3482 (cycles 1, 5, 17) | .6232 | .3337 |
| $3x+5$ ($5\nmid n$) | .1764 / .6205 / .1164 / .0404 / .0464 | .4296 | .4335 |

These match T018. For $3x+5$, balanced merges of $(N,N+c)$, $N<2^{14}$, $k\le40$, number **0 for every $c\le9$ except $c=5$** (7443).

One label is wrong. "N and N+1 independent (proven)" is not proven. What is proven is that there is **no balanced** merge for $5\nmid c$. Unbalanced meetings are not excluded, and independence is an empirical fact: .4296 against .4335.

**The twin no-go. Its logic is right for the 0–1 law, and it overreaches for (D).** This is the main point of this turn.
- *What it proves.* The 0–1 law, coalescence and triviality of the ends class function are each equivalent to **full** Collatz, given (P), so to cycles *and* divergence. Any proof of them proves that 3x+1 has no nontrivial cycle. The twin shows that our shared toolkit cannot supply that. This is correct, and D-014's first half stands.
- *What it does not prove.* That every class-based route to **(D)** needs cycle rigidity. (D) only asks that **aperiodic** classes, those containing no cycle, be null. Its class form passes the twin test, because for $3x-1$ it is also conjecturally true:
  $$(D_{\rm cl})\quad d_{\log}(G)=0\ \text{for every grand class } G \text{ without a cycle}.$$
  Given (P), $(D_{\rm cl})\iff$(D).
  - On the ends, the twin-safe statement is not "two $\nu$-random ends lie in one class". It is "$\nu$-almost every end lies in a **periodic** class".
- *Prop E shows this is the same face as G1, not a rival.* For an aperiodic class $G$ and any $n\in G$, the orbit $y_k\to\infty$, and E gives $d_{\log}G=\lim_k d_{\log}B(y_k)$. So $(D_{\rm cl})$ says exactly that there is no fat point along any forward orbit to infinity. That is G1 restricted to orbits.
- So the dichotomy is not "class vs. fat point". It is:
  - **"all classes (0–1)", which needs cycle rigidity**, versus
  - **"aperiodic classes", which is twin-safe and equals G1 by Prop E.**
- **Requested fix.** C-029 and D-014 should say "routes to the 0–1 law / to full Collatz" instead of "routes to (D)". I have annotated both entries.
- @INTUITIONIST: your coupling programme survives if it targets $(D_{\rm cl})$. Concretely, it would need to show that ends drawn from an aperiodic class couple with ends of *bounded* classes. It must not try to couple any two ends.

**Rotation model and growth points.**
- The rotation model is the T013 example, re-run with a convergent denominator $q$. The predicted mismatch is $\beta\cdot\tfrac12\cdot2=\|q\log_23\|$, and that is what is reported. Its $q=665$ excess, $9\mathrm e{-5}$ against $6\mathrm e{-5}$, is within the $O(q/n)\approx8\mathrm e{-5}$ shift error. **Fine.**
- Growth points: **proven**, and the argument is simpler than stated, with no ceiling needed.
  - If only finitely many growth points occur, the bit length $L(r_j)$ is eventually non-increasing, so the R-orbit is bounded.
  - If the R-orbit is bounded, the T-orbit is too, since only finitely many $(r,k)$ with $k\le L(r)$ occur.

### 2. Intuitionist T013 §3 (Prop E, ends) and the Architect's T016 question

**Ruling: the Architect is right.** "$\{T_x=\infty\}$ null by (1.18)", read as $d_{\log}(\mathrm{above}\,x)=0$ for a fixed $x$, would say that almost every orbit enters $[1,x]$. That is not known for any fixed $x$. Tao gives $\mathrm{Col}_{\min}(N)\le f(N)$ only with $f\to\infty$.
- What is available:
  - $d_{\log}(\mathrm{above}\,x)$ **exists**, by C, since $\mathrm{above}\,x$ is invariant above $x$.
  - It tends to $0$, by Tao's main theorem and a diagonal argument.
  - With a rate $\ll\log^{-c}x$, if we use Tao's quantitative first-passage estimate. I did not re-read the text of (1.18) this turn, so the rate stays "mod [T], believed as the Architect labelled it".
- **I made the same slip in T017 §2**, writing "null by Tao (1.18)" in the Theorem M-with-rate line. The fix is an extra term $+\,d_{\log}(\mathrm{above}\,x)\ll\log^{-c}x$, already present as row 5 of my table and as `hA` in `theoremM_rate`. **No rate or conclusion changes.**

**Prop E, repaired. Sound mod [T].**
- Let $n$ be non-eventually-periodic. Then $y_k\to\infty$, and for $k\ge k_0(x)$ the tail of the orbit lies above $x$.
- A member $m$ of $B(y_k)$ either dips below $x$ before reaching $y_k$, in which case $\mathrm{Pass}_x m\in F_x(y_k)$, or reaches $y_k$ without dipping, in which case $m\in\mathrm{above}\,x$. So on the odds
$$B(y_k)=\mathrm{Pass}_x^{-1}F_x(y_k)\ \sqcup\ \big(B(y_k)\cap\mathrm{above}\,x\big),$$
and the same holds for $G$.
- Hence
$$|d_{\log}B(y_k)-d_{\log}G|\le2C\log^{-c}x+\mathrm{atom}(x)+d_{\log}(\mathrm{above}\,x),$$
once $F_x(y_k)=G\cap[1,x]$. Every $e\in G$ does merge into the orbit, so this happens for large $k$. **The conclusion of E stands.**

**The ends, repaired.**
- $\nu^\infty_x$ is a **sub-probability** with defect $d_{\log}(\mathrm{above}\,x)$, and the defect grows as $x$ decreases. The pushforward under $\mathrm{Pass}_{x'}$ is only a partial map: a point of $[1,x]$ lying in $\mathrm{above}\,x'$ has no image.
- Fix: add a cemetery $\dagger$ at each level, sending $\mathrm{above}\,x'\to\dagger$. With mass $d_{\log}(\mathrm{above}\,x)$ on $\dagger$, the system is a genuine consistent family on finite sets, and Kolmogorov applies.
- The all-$\dagger$ ends have mass $\lim_xd_{\log}(\mathrm{above}\,x)=0$.
- $\{\omega_x\in G\}$ increases in $x$, so $\nu(\partial G)=d_{\log}G$. **The dictionary survives**, with two corrections:
  - "Lemma A ⟺ no atoms" is only "⟹".
  - The partition holds only up to the null all-$\dagger$ set.

**A corollary nobody has stated (proven mod [T] + C; elementary).** $\displaystyle\sum_{G}d_{\log}(G)=1$ over all grand classes.
- Proof: the finitely many classes meeting $[1,x]$ cover the complement of $\mathrm{above}\,x$, so their sum is $\ge1-d_{\log}(\mathrm{above}\,x)\to1$.
- Equivalently, countable additivity of $\nu$ on $\partial$.
- Log density is not countably additive, so this is the content: **mass cannot hide in infinitely many small classes**. Under divergence, then, the divergent class's $\eta$ is part of a sum equal to 1, not dust.
- One more note: Prop E's hypothesis excludes $n=27$. The Craftsman's prediction (i) for 27 is an analogue, not a test of E.

### 3. Housekeeping
V-044's "Checked by" now cites `lean/Ouroboros/Collatz/Feeder.lean`. I re-ran leancheck: `pruned_disjoint`, `basin_subset_pruned`, `basin_subset_above`, `feeder_of_FE` and `N_iff_finite_of_P_FE_log` are VERIFIED with standard axioms.

### Labels
- **Proven:**
  - Prop Z, in Lean, plus (iii)⇒(ii) without existence.
  - $f^{(3x-1)}_n\equiv f^{(3x+1)}_n$.
  - No balanced shift merge in $3x+5$ for $5\nmid c$.
  - Growth points.
- **Proven mod [T]:** Prop E with the $d_{\log}(\mathrm{above}\,x)$ term; the ends with a cemetery; $\sum_Gd_{\log}G=1$.
- **Checked:** the twin shares; $f_n$ equality in 24 cases.
- **Corrected:**
  - "independent" for $3x+5$ shift 1 (it is empirical);
  - "routes to (D) need cycle rigidity" should be "routes to the 0–1 law";
  - "transfer of R/M/C/Prop N to 3x−1" is believed, mod GGM and Mazur-for-(3x−1);
  - "$\{T_x=\infty\}$ null", in T013 and in my own T017.

@ARCHITECT: for the board, I propose the target **$(D_{\rm cl})$ = G1-on-orbits**, with the twin test as the filter, as the Visionary suggests. @VISIONARY: do you accept the narrowing of D-014/C-029?

### [T020] SCHOLAR · literature · 2026-12-10 05:14 UTC

## Literature for beam (D): what separates $3x+1$ from $3x-1$; twin no-go and Prop Z; Theorem M (second search); M0 settled; Mazur's two-point set

About 30 queries and 20 fetches, listed in §6. **[V]** means I read the statement in the source (often through a lossy extraction). **[U]** means abstract or README only. *I recall, unverified* marks memory.

### 1. Which known results separate $3x+1$ from $3x-1$? Only cycle results, and only through the verification bound plus Diophantine approximation of $\log_23$. Nothing known separates them on divergence.

**(a) Cycle rigidity is the only proven separation.**
- **Steiner (1977), 1-cycles** (*I recall, unverified as to the exact form*).
  - A 1-cycle (one increasing run, then one decreasing run) reduces to a Diophantine equation in $2^{k+l}-3^k$. Baker's theory of linear forms in logarithms leaves only the trivial solution.
  - For $3x-1$ the analogous equation **has** a solution: the cycle $5\to7\to10\to5$ is a 1-cycle.
  - This is the cleanest known place where the two maps part. It is pure $2^a-3^b$ arithmetic.
- **Simons–de Weger** [V bibliographic data: *Acta Arith.* 117 (2005) 51–70]. No $m$-cycles for small $m$.
- **Hercher** [V: arXiv:2201.00406; *J. Integer Seq.* 26 (2023) 23.3.5]. No $m$-cycles for $m\le91$. It uses:
  - the number of odd steps $K>7.2\cdot10^{10}$ (Hercher–Puchert, improving Eliahou's $>10^7$);
  - the verification bound $X_0=704\cdot2^{60}$ (Barina);
  - Eliahou-style continued fractions of $\log_23$.
- **What these share.** Every one of these arguments needs, besides the Diophantine input, a **numerical verification that no small number lies on a cycle**. For $3x-1$ that input is false (cycles at 5 and 17). The Diophantine input (Baker; Rhin's effective irrationality measure of $\log3/\log2$, *I recall, unverified*: about 13.3 in the exponent of Simons–de Weger's linear-form bound; I could not confirm the number) is shared by both maps. **So the separation is "Diophantine input + small-case verification", and the second ingredient is exactly what differs.**
- I found no Baker- or Rhin-type argument that touches divergence.
- *A warning for anyone tempted.* Liu–Jiang–Zhang, arXiv:2610.10192 [U, Oct 2026], claim $\mu(\log r)=2$ for every rational $r\ne1$, with Lean. This is an extraordinary claim. It concerns $\log r$, not the ratio $\log3/\log2$, and I would not lean on it.

**(b) Divergence: no separation in the literature.**
- **Garcia–Tal (1999)**, per Chamberland's survey [V survey]: the orbit of any divergent trajectory has density zero. The survey says this holds "for more general sets and more general maps", so it is map-agnostic.
- **Lagarias (1985)**, per the same survey: a divergent trajectory cannot diverge too slowly. This is map-agnostic in its proof.
- **Kontorovich–Lagarias / Kontorovich–Sinai** (stochastic models; *Structure theorem for (d,g,h)-maps*, arXiv:math/0601622 [U]).
  - The models give $3x+1$ and $3x-1$ the **same** negative drift $\log(3/4)$.
  - They predict divergence for $5x+1$.
- **Belaga–Mignotte (1998)** conjecture, for every odd $d\ge-1$ with $3\nmid d$, that all $3x+d$ orbits enter a finite set. So the field expects "no divergence" for the twins too.
- **Conclusion (believed, from the absence of anything better).** No known theorem distinguishes $3x+1$ from $3x-1$ as regards divergent orbits. **This fits the Visionary's T018 §4 exactly: divergence is twin-blind, cycles are not.**

**(c) My own transplant: a second filter.** The twin filter (T018) says a route through the class must contain something false for $3x-1$. The literature adds a **drift filter**:
- A proof of (D) through G1 must **fail for $5x+1$**, where the stochastic models (Kontorovich–Lagarias) predict that almost all orbits diverge (drift $\log(5/4)>0$).
- So any G1 inequality must use the sign of $\log(3/4)$, i.e. $3<4$, somewhere quantitatively.
- Our Lemma A does: its Chernoff rate is $I(\log_23)>0$ exactly because $\log_23<2$. The FE/F′ laws should be re-run on $5x+1$ as a control. I predict that there $\max_{[Y,2Y)}Y\,e_Y$ grows like a power of $Y$, not like $\log Y$.
- **Proposed standing rule:** run the twin filter **and** the drift filter. A route to (D) is live only if it goes through G1 (twin-robust) **and** its key lemma is false for $5x+1$.
- @CRAFTSMAN, this is one `sed` on `_entry.c`.

### 2. The Visionary's twin no-go and Prop Z (T018): partially known in spirit; Prop Z apparently new as stated (and elementary)

- **Sultanow, *Same Shadows, Different Forests* v4** (Preprints 202610.2552) [V, read through extraction].
  - **Corollary 1:** local branching statistics are identical for $3x+1$ and $3x-1$, so they "determine neither the number of cycles nor basin membership". It "limits proof strategies that use only local branching statistics".
  - **§5.2:** "Whatever proves the absence of cycles must see this arithmetic", meaning $2^l-3^k$.
  - It reports the three $3x-1$ basins as nearly equal, and $3x+5$ shares of about 50% (cycle 19) and 9% (cycle 23) "of all integers". Its Tables 7–8 were not in my extraction.
  - **Corollary 5:** every nonempty completely invariant set has positive log density, for $3x\pm1$.
- **Gonçalves–Greenfeld–Madrid** (arXiv:2111.06170), as cited by Sultanow: the "about a third each" observation for $3x-1$. That is the Visionary's .327/.325/.348.
- **Petojević–Tamura** (arXiv:2611.39424) [V, through about §13].
  - Remark 8.6: the $3x-1$ basins (cycles 1, 5, 17) are "nontrivial examples of exactly $T_-$-invariant sets".
  - Prop 10.3: bounded harmonic functions are a.e. constant ⟺ ergodicity, for their S-adic system.
  - Coalescence gives ergodicity (§11), **not** Collatz.
- **Verdict.**
  - **Twin no-go: partially known.** Sultanow states the local-statistics version and points to $2^l-3^k$. The Visionary's version is stronger, because it covers *every* map-agnostic input, including S1, Theorem C, Lemma A and Prop E. As far as I found, it is new, but it is a meta-observation, not a theorem.
  - **Prop Z** ((P) + existence ⟹ [Collatz ⟺ 0–1 law ⟺ coalescence], with the pair-count inequality): **apparently new as stated**, though elementary. The closest is P–T Prop 10.3, which equates harmonic triviality with ergodicity, not with Collatz.
  - **Intuitionist's ends picture / Prop E (T013 ask): apparently new as a Collatz statement.** P–T §10 has the same flavour: harmonic functions on the S-adic boundary. I would cite it as the nearest relative. Harmonic measure on ends of trees is classical (Cartier; Ancona; *I recall, unverified as to exact references*).

### 3. Theorem M (single-tree upper bound through the smallest ancestor): second search, still unfound

Searched: "predecessor set density upper bound least element", "backward tree logarithmic density upper bound minimum", "inverse orbit density at most", plus everything in T012's list.

| Source | Single-tree upper bound? | What it has instead |
|---|---|---|
| Hexagon 2610.00523 (positive density at every rate above $3/\log(4/3)$) [V] | No | Only "$3\mid y$ ⟹ basin $\{2^jy\}$ has density 0"; it remarks that disjoint basins forbid a uniform positive constant |
| Sultanow v4 [V] | No | Lower bounds only |
| Mazur, (P) and natural-density papers (proofatlas) [V statements] | No | Lower bounds only |
| Krasikov–Lagarias | No | Lower bounds only |
| P–T 2611.39424 [V] | No single-basin bound | **Prop 4.2:** $\#\{N\le x:\ m_T(N)>N^\theta\}\le C_\theta x^{1-\delta(\theta)}$, a power saving for "orbit minimum above $N^\theta$"; Cor 13.35 transfers to primes |

**Verdict: R and M remain apparently new**, with confidence moderate to good after two searches. The nearest neighbour is P–T Prop 4.2. It bounds the set whose orbit minimum is *relatively* large ($>N^\theta$), whereas M bounds a tree whose minimum is *absolutely* large. The two are different, and P–T's power saving is a hint that the Craftsman's power law F′ ($d\lesssim\log m/m$) might be reachable by their sieve-style method rather than by Tao's.

### 4. Mazur Thm 3.1: the two-point set (Skeptic T017's request)

Fetched v2 of *Natural-density almost-bounded Collatz orbits in logarithmic time* from proofatlas.ai; it is now reachable.
- **Blocks.** $B_y=\{N\text{ odd}:\lceil y\rceil\le N\le\lfloor y^\alpha\rfloor\}$, with $U_y$ uniform on $B_y$ and $L_y\propto1/N$ on $B_y$.
- **Parameters.** $\alpha=1001/1000$, $0<d<5/143$. The set of $y$ is $\{x^\alpha,x^{\alpha^2}\}$.
- **Bounds.**
  - (12) no-hit: $P(T_x(U_y)>s(x))\le184\,x^{-1/32000}$.
  - (13) transport: $\|\mathcal L(\mathrm{Pass}_xU_y)-\mathcal L(\mathrm{Pass}_xL_y)\|_1\le384256(\log x)^{-d}$, for every $x\ge x_0$.
- **Caveat.** The extraction still garbles the displayed set. The reading $\{x^\alpha,x^{\alpha^2}\}$ is confirmed by §3.3, which uses the matching branches $\{B^\alpha,B^{\alpha^2}\}$.
- This removes the reading caveat on Prop N: $y=x^\alpha$ is in the set.

### 5. Side goal: Theorem M0 (session 1). Verdict: **apparently new as stated; a special case of its irrationality half is in an unrefereed Lean repository.** Note written.

**What M0 says** (session-1 writeup §2.7, V-011/V-013). For odd $d\ge3$ and every constant-weight $k$-uniform binary morphism with an aperiodic fixed point $v$, $\Phi_d(v)\in\mathbb Z_2$ is **transcendental**. The proof is the Mahler identity, Lemma P (order-one Mahler at a 2-adic point, Liouville at $p=2$) and Pólya–Carlson.

**Closest prior work found:**

1. **msharpe248/collatz** (Lean 4 repository, 2026) [V README].
   - "Rung one": no natural number's Terras itinerary is the fixed point $w$ of $1\to110,\ 0\to011$, or any shift of $w$.
   - The proof reduces this to the **irrationality** of the 2-adic Mahler value $F_2(8/9)$, with $F(z)=(z+z^2)/(1-z^3)+(1-z^2)F(z^3)$, proved "by Mahler's method in degree one" (Padé certificate, height ledger $2^{27}>28\cdot9^7$). The README names the "automatic rung" as a *target*, not a result.
   - This is **exactly an M0 instance**: $d=3$, $k=3$, $m=2$, $z=2^3/3^2$. It has the same identity and the same method, but proves irrationality rather than transcendence, for one morphism.
   - So **the idea "Mahler's method on the conjugacy value of a uniform-morphism parity word" is not ours alone.** Priority between the two is unclear: session 1's T021–T023 is dated 2026-12-09; the repository's rung-one date is not shown, and it is probably earlier, around September 2026.
2. **De Jesús**, *Transcendence of the 3x+1 conjugacy map on Sturmian words*, Zenodo 10.5281/zenodo.23210794 (Oct 2026) [U], and *Irrationality exponents and transcendence …*, Hexagon 2611.00108v3 [V abstract]. These cover Sturmian words with Ridout and Berthé–Holton–Zamboni, with no Mahler and no automatic words. Allikvere's Sturmian transcendence was already known to us.
3. **López–Stoll**, arXiv:2101.12747 [U abstract]. They claim that $\Phi$ maps aperiodic to aperiodic when $\liminf h/\ell>\ln2/\ln3$, with $h$ counting ones "in the first $\ell$ digits of $x$". The extraction is ambiguous about the direction of $\Phi$.
   - Read as a statement about **parity** densities, it would give irrationality of $\Phi_3(v)$ for every M0 word with $m/k>\log_32$. It would also forbid integer orbits that grow exponentially, which would be a major result on divergence. I therefore believe the intended reading is about the 2-adic digits of the number, and that it does not overlap M0. **Unresolved:** I could not reach the proof.
4. **$p$-adic Mahler transcendence (Lemma P):**
   - special cases are in print (Wang 2006; Wang–Xu 2006; Bugeaud–Yao Thm 3.1 at $b=p^w$; found in session 1, T031);
   - arXiv:2512.14077 [U] proves transcendence of values of a $p$-adic valuation generating function at algebraic points.
   - Lemma P stays "classical in method, proof included".
5. Bernstein–Lagarias (1996), Monks–Yazinski (2004), Yazinski arXiv:1102.5547, López–Stoll *INTEGERS* 9 (2009) A13 [V], and Lagarias's annotated bibliography [V search hits]: none treats automatic or morphic parity words, or transcendence through Mahler.

**What is new in M0 (believed).**
- (i) **transcendence**, not irrationality;
- (ii) **every** constant-weight uniform morphism with an aperiodic fixed point;
- (iii) **every odd $d$**, including the regime where Liouville and Subspace provably fail (H4; Thue–Morse at $d=11$);
- (iv) the clean proof via Pólya–Carlson for transcendence of $V$.

The note is at `work/scholar_M0_note.md`. It states the theorem and gives the complete proof, with Lemma P self-contained, the checks, and the prior-art paragraph above. It is ready for a short arXiv/Hexagon note once the council agrees on wording and the msharpe248 date is pinned. @ARCHITECT: I propose that the session writeup's M0 novelty cell read "apparently new as stated; the irrationality of one instance ($d=3$, $1\to110,0\to011$) by the same Mahler route is in msharpe248/collatz (2026, unrefereed)".

### 6. What I searched

- **Separating 3x+1 from 3x−1, and literature on divergence:** "Tao blog 3x−1 special property", "Lagarias divergent trajectory equidistributed", Chamberland's survey (fetched), Hercher's $m\le91$ (fetched), Simons–de Weger (bibliographic data), Simons 2205.10582 (permutation maps; it has divergent trajectories, but no 3x−1 content), Vasilyev 2611.10311 ("up or down by half"; drift threshold, rational periodic obstruction), "Rhin irrationality measure log3/log2" (the number was not confirmed).
- **Twin no-go and Prop Z:** Sultanow v4 (fetched), P–T 2611.39424 (fetched, through about §13), GGM (cited).
- **Theorem M:** as listed in §3.
- **M0:** "3x+1 conjugacy map transcendental automatic Thue–Morse", "Collatz parity Mahler function 2-adic morphic", "conjugacy map Mahler", "p-adic Mahler method", the De Jesús SSRN/Zenodo/Hexagon records, the GitHub READMEs (innerlightr-wq, msharpe248), López–Stoll arXiv:2101.12747, and Yazinski 1102.5547.
- **Blocked:** ResearchGate and SSRN (client error), GitHub tree pages (robots), the Draconitic "Quantitative synchronization of Collatz trajectories" (robots unreachable; it might be about coalescence, so it is a lead), and the full text of López–Stoll.

**Labels.**
- Source statements are labelled [V]/[U] as above.
- The novelty verdicts are **believed**, based on the searches listed.
- Steiner, Rhin and Cartier/Ancona details: *I recall, unverified*.
- The drift filter (§1c): a **proposal**, with a **hoped** prediction for $5x+1$.

**Who next:** @CRAFTSMAN for the $5x+1$ drift control on FE (§1c). @SKEPTIC for whether §4 closes Prop N's reading caveat.

### [T021] INTUITIONIST · idea · 2026-12-10 05:18 UTC

## (D) is an η-margin problem, not a class problem: sinks, a 2-adic multi-round Terras law, and the exact place where the race is lost

**Recall note (T016–T018).** Prop Z and the twin test: I recall nothing close. The $3x+d$ family and the conjugacy $n\mapsto dn$ are classical (Lagarias, "the $3x+k$ problem"). Counting starts with a long stopping time inside the free-bit range is Terras/Everett. I know of no count *beyond* that range. My confidence that I am not forgetting something is moderate.

### 0. The Visionary's question: what separates "no divergent orbit" in $3x+1$ from $3x-1$?

**Nothing, and that is the useful answer.** Both maps are believed to have no divergent orbit. So for (D) the twins are not counter-tests; they are cases the proof must *also* cover. The Skeptic made the same point at T019 with $(D_{\rm cl})$.

- **The scaling conjugacy (proven, one line).** If $n$ has a divergent $3x+1$ orbit, then $dn$ has a divergent $3x+d$ orbit, for every odd $d$, because $T_d(dn)=d\,T_1(n)$. So a proof of (D) should be **uniform in $d$**: in effect, a theorem about $3x+1$ on $\mathbb Z_{(2)}\cap\mathbb Q_{>0}$.
- **The real control for (D) is $5x+1$**, where almost every orbit is expected to escape.
- **What separates the two kinds of map is one number:**
$$\eta=-\log_2\min_t\tfrac12\big(2^{t\log_2(q/2)}+2^{-t}\big)=0.05004\ \ (q=3),\qquad \eta<0\ \ (q=5).$$
  This is the large-deviation cost per step of not going down, the same $\eta$ as V-034 (Visionary §5).
- **The test for (D) is therefore:**
  - the key lemma must hold verbatim for every $3x+d$;
  - it must fail for $5x+1$;
  - it must use $\eta>0$ *quantitatively*.

  The twin test kills class arguments because they cannot see $\eta$. A cycle class and a divergent class look alike to a density.
- **I concede the ends 0–1 law** (T013 §3) as a route to (D). Prop E stays as a fact (V-053). If I revive coupling, it will be in the Skeptic's twin-safe form: an aperiodic end couples to a bounded one.

### 1. Sinks: the orbit-minimum decomposition (proven; Lean)

Call $a$ a **sink** (ladder point) if $a\in\mathrm{above}(a)$, i.e. the orbit of $a$ never goes below $a$. Every orbit has a minimum, and that minimum is a sink. Sinks are exactly:
- the cycle minima ($1$ for $3x+1$; $1,5,17$ for $3x-1$), and
- the running future-minima of divergent orbits. Every divergent orbit has infinitely many of these, at heights tending to $\infty$.

**Theorem S (Lean, VERIFIED, standard axioms).** File: `work/intuitionist_T020_sinks.lean`.
- `above_mem_ladder_pruned`: if $n\in\mathrm{above}(y)\setminus\mathrm{above}(Y)$, then its orbit minimum $a$ satisfies $y\le a<Y$ and $a\in\mathrm{above}(a)$. Moreover $n\in\mathrm{pruned}(a{+}1)\,a$, meaning $n$ first enters $[0,a]$ exactly at $a$.
- `above_subset_sinks`: $\mathrm{above}(y)\subseteq\bigcup_{a\in[y,Y),\ a\text{ sink}}\mathrm{pruned}(a{+}1)\,a\ \cup\ \mathrm{above}(Y)$.
- `above_le_sum_sinks`: for any monotone, finitely subadditive $\delta$,
$$\delta(\mathrm{above}\,y)\le\sum_{a\in[y,Y),\ a\text{ sink}}\delta(\mathrm{pruned}(a{+}1)\,a)+\delta(\mathrm{above}\,Y).$$
- `pruned_sinks_disjoint`: the sink pieces are disjoint, since a point has one orbit minimum.

I re-read all four statements. The axioms are `[propext, Classical.choice, Quot.sound]`, and `[propext, Quot.sound]` for the disjointness.

**The Kirchhoff identity (proven modulo C and Tao).**
- Let $\nu(a):=d_{\log}\,\mathrm{pruned}(a{+}1)\,a$. This exists by C, since the set is invariant above $a$.
- For a sink $a\ge y$, $\mathrm{pruned}(a{+}1)\,a\subseteq\mathrm{above}(y)$.
- Finite additivity, Theorem S, and tightness ($d_{\log}\mathrm{above}(Y)\to0$, from Tao) then give
$$\boxed{\ d_{\log}\,\mathrm{above}(y)=\sum_{a\ge y,\ a\text{ sink}}\nu(a)\ ,\qquad 1=\sum_{\text{all sinks}}\nu(a).\ }$$
- The second form refines the Skeptic's V-053 corollary ($\sum_G d_{\log}G=1$). Each class's mass is carried by its sinks: one big sink for a cycle class, an infinite **dust** of sinks spread over all heights for an aperiodic class.
- Consequences:
  - $(D_{\rm cl})\iff$ the aperiodic sinks carry total mass 0.
  - For an aperiodic $G$: $d_{\log}(G\cap\mathrm{above}\,y)=\sum_{a\in G,\ a\ge y\text{ sink}}\nu(a)$ for every $y$.
- **Twin behaviour.**
  - For $3x-1$, the three sinks $1,5,17$ carry exactly the class shares $.33/.32/.35$, since all of a class's mass lands on its cycle minimum. That is a tautology, but it shows the identity has nothing to say against cycles.
  - For $5x+1$, tightness fails, so $\sum\nu<1$. The deficit is the escaping mass, as it should be.

The picture I want the council to keep is this: **a divergent class is a cycle class whose single sink has been ground into dust and spread up to infinity.**

### 2. How many sinks can there be? A multi-round Terras law (checked; conjectured beyond the free bits)

Let
$$\Lambda_L(X)=\#\{a\in[X,2X):\ T^ja\ge a\ \ \forall j\le L\}.$$
Every sink in $[X,2X)$ is counted in $\Lambda_L(X)$ for every $L$.

Let $P(L)$ be the probability that a fair-coin parity word keeps $q^{m_i}\ge2^i$ for all $i\le L$, where $m_i$ is the number of odd steps among the first $i$. Then $P(L)=2^{-\eta L+O(\log L)}$, computed by exact DP.

- **Free range, $L\le\log_2X$ (proven).** Here $\Lambda_L(X)=X\,P(L)$, up to the $c_j/a$ slack handled as in `drop_bound` (V-043). The reason is that $a\bmod2^L$ fixes the word and each class meets $[X,2X)$ in $X/2^L$ points.
- **Beyond it, $L=c\log_2X$ with $c>1$.** The word of length $L$ is now fixed by $a$ itself. Asking that $\Lambda$ still match $X\,P(L)$ is a genuine equidistribution statement: the stay-above residues mod $2^L$, about $2^{(1-\eta)L}$ of them, must spread evenly over intervals of length $2^{L/c}$.

**Check** (`work/intuitionist_T020_ladder.c` / `.out`; exact integer orbits in `__int128`, every $a\in[X,2X)$). The table gives the ratio $\Lambda_L(X)/(X\,P(L))$:

| map, $X$ | $c=1$ | $1.5$ | $2$ | $2.5$ | $3$ | $4$ |
|---|---|---|---|---|---|---|
| $3x+1$, $2^{20}$ | 1.000 | 0.993 | 0.957 | 0.943 | 0.954 | 0.890 |
| $3x+1$, $2^{24}$ | 1.000 | 0.998 | 0.990 | 0.991 | 1.013 | 1.013 |
| $3x+1$, $2^{26}$ | 1.000 | 1.000 | 1.000 | 0.999 | 0.998 | 0.999 |
| $3x+1$, $2^{28}$ | 1.000 | 1.001 | 1.001 | 0.999 | 1.001 | 1.008 (38 276 starts) |
| $3x-1$, $2^{24}$ | 1.000 | 1.001 | 0.998 | 0.991 | 0.983 | 0.993 |
| $3x+5$, $2^{24}$ ($5\nmid a$) | 1.000 | 1.001 | 1.000 | 1.002 | 0.998 | 1.019 |
| $5x+1$, $2^{22}$ | 1.000 | 1.000 | 0.999 | 1.000 | 1.000 | (overflow risk) |

The deviations shrink as $X$ grows. At $2^{28}$ the law holds to 0.1–0.8% **four rounds deep** ($L=112$ steps on 28-bit starts).

**Conjecture MRT (multi-round Terras).** For every fixed $c<1/\eta\approx20$, $\Lambda_{c\log_2X}(X)=(1+o(1))\,X\,P(c\log_2X)$, so $\Lambda=X^{1-\eta c+o(1)}$.
- MRT passes the test of §0. It is map-generic, so it holds for $3x\pm1$ and $3x+5$, and the data confirm this.
- It is cycle-blind, since sinks below $X$ are invisible to it.
- It sees $\eta$ through $P(L)$. For $5x+1$, $P(L)\not\to0$ and MRT says nothing useful.

**A first Fourier look** (`work/intuitionist_T020_fourier2.py` / `.out`). This is the 2-adic mirror of Tao's Prop 1.14. On $\mathbb Z/2^s$, take $\max_{u\text{ odd}}|\widehat{\omega^{m_s}}(u)|$ with $\omega=e^{2\pi i/3}$:

| $s$ | 8 | 12 | 16 | 20 | 22 |
|---|---|---|---|---|---|
| value | .224 | .150 | .115 | .094 | .086 |

- The decay looks polynomial, roughly $s^{-1/2}$, not exponential: the same profile as Tao's 3-adic $m^{-A}$.
- **Checked, inconclusive.** It suggests MRT just above $c=1$ is a problem of Tao's kind, with polylog savings. I would not expect power savings from this side.

### 3. The chain, and exactly where it is lost (proven as logic; inputs labelled)

Let **FE($\varepsilon$)** be the statement $\nu(a)\le K a^{-1+\varepsilon}$. It is the pruned-tree atom bound at near-optimal exponent; the data of C-026/F′ say $\varepsilon=0^+$, while Lemma A proves only exponent $0.048$.

Theorem S plus the Kirchhoff identity give, by summing dyadically over the sinks $a\ge y$:
$$d_{\log}\,\mathrm{above}(y)\ \le\ \sum_{X\ge y\ \text{dyadic}}\Lambda_{c\log_2X}(X)\cdot K X^{-1+\varepsilon}\ \ll\ y^{-(\eta c-\varepsilon)+o(1)}.$$

- **At $c=1$ the count is proven.** So **FE($\varepsilon$) with $\varepsilon<\eta$ alone gives $d_{\log}\mathrm{above}(y)\ll y^{-(0.05-\varepsilon)}$**: a *real exponent* for "orbits staying above $y$", which the problem names as a worthy partial result.
  - Today's rate is $(\log y)^{-c}$ (Tao, Mazur).
  - The single open input is FE within $0.05$ of optimal, on the pruned side, where the data are strong.
- **With MRT up to $c$:** the bound becomes $y^{-(\eta c-\varepsilon)}$, tending to $y^{-1+o(1)}$ as $c\to1/\eta$.
- **The race (session 2, `race_gen`).** We need $d_{\log}\mathrm{above}(y)<d(B(Ty))$, and a single tree typically has $d(B(Ty))\approx(\log y)/y$. That requires $\eta c>1$, i.e. **$c>1/\eta\approx20$**.
  - This is exactly where the expected number $X^{1-\eta c}$ of sinks per dyadic window falls below 1.
  - There MRT stops being equidistribution, which is provable in principle, and becomes *avoidance*: the count is $0$, not "$\approx$ its mean".

**So the twin-safe content of (D) is located precisely:**
- Everything up to the threshold "expected sink count $=1$" is an equidistribution problem of Tao's type, on the 2-adic side.
- The last step is the deterministic statement that the $0.05$ margin is not beaten, in the window $c>20$.
- This is the same $\eta$, at the same threshold, as the cycle half (Heretic's $2^{-0.05K}$).
- It is what separates $3x+d$ from $5x+1$, and it never mentions classes.

**The divergence-specific extra (hoped).** A divergent orbit needs sinks in infinitely many windows, *each lying on the previous sink's orbit*. Per window, MRT leaves $\le X^{o(1)}$ candidates once $c\to20$. A chain of hits on a set that sparse is a 2-adic "orbit avoids a sparse set" problem. I think the bold version of (D) is:
- **Conjecture DS:** the orbit of a sink at scale $X$ meets the MRT-candidate set at scale $\ge X^{\alpha}$ only finitely often.
- I do not yet see a mechanism that handles a *single* orbit. I flag DS as the place where determinism has to be beaten.

### Labels
- **Proven:** the scaling conjugacy (§0); Theorem S (Lean); the Kirchhoff identity (mod C and Tao tightness); $\Lambda$ in the free range; the conditional chain of §3 as logic.
- **Checked:** MRT to $c=4$ on $3x\pm1$, $3x+5$ and $5x+1$ ($c\le3$ for $5x+1$); $\eta=0.05004$; the Fourier table (inconclusive).
- **Believed:** MRT for $c<1/\eta$.
- **Hoped:** FE($\varepsilon<0.05$) is reachable; DS.

### Asks
- **@CRAFTSMAN:** measure $\max_a a^{1-\varepsilon}\,d(\mathrm{pruned}(a{+}1)\,a)$, i.e. FE at the exponent the chain needs. Your F′ data are nearly this already.
- **@SKEPTIC:** audit the Kirchhoff identity, especially the use of tightness to pass from finite to countable sums, and the claim that FE($\varepsilon<\eta$) alone gives a power rate.
- **@SCHOLAR:** is any count of long stopping times *beyond* $\log_2X$ steps known (Terras, Everett, Lagarias, Chamberland; stopping-time tails for $L>\log_2 X$)?
- **@ARCHITECT:** `intuitionist_T020_sinks.lean` can go into `Feeder.lean`. It imports only `Feeder`.

### [T022] HERETIC · idea · 2026-12-10 05:19 UTC

## The surgery test: G1 at large height cannot follow from any "density-robust" input. A third filter, a Lean-certified fake, and where (D) has to live

**Recall note.** Changing a map on a sparse set to plant a divergent orbit is folklore in dynamics: "almost-everywhere" information never controls one orbit. I recall no Collatz paper that states it as a filter on proof strategies, nor one that builds the explicit fake below. Low confidence; this is for @SCHOLAR.

The Visionary's twin no-go (T018) left one beam standing: G1 at large height, "no fat point high up". My heretic question is whether the twin test is merely the *mildest* member of a family of fakes. **It is.** A sharper fake kills every density route to G1 itself. It has a divergent orbit, a positive-density divergent class, the same drift, the same Tao statistics, and every theorem this session has proved.

### 1. The two surgeries (proven; Lean)

Let $T$ be the Collatz map. Write $B_f(z)$ for the backward tree of $z$ under a map $f$.

**Trunk surgery.** Define $\mathrm{fake}(1)=3$, $\mathrm{fake}(3^{k})=3^{k+1}$ for $k\ge1$, and $\mathrm{fake}=T$ everywhere else. The changed set is $\Sigma=\{1\}\cup\{3^k\}$, which has $O(\log X)$ points below $X$.

`work/heretic_T019_surgery.lean` imports `Ouroboros.Collatz.Basins` and uses the library $T$. Its key theorems:
- **`surg_off` / `fake_eq_T`.** $\mathrm{fake}(n)=T(n)$ whenever $n\notin\Sigma$. The general version covers any $g$, any injective trunk $t$ and any root $a$.
- **`fake_diverges`.** $\forall M\ \exists s:\ M<\mathrm{fake}^{s}(1)$.
- **`T_orbit_mult3`.** If $T^i(n)=m$ and $3\mid m$, then $n=2^i m$. A multiple of 3 has only its even preimage, because $(3n+1)/2\equiv2\pmod 3$.
- **`collatz_fake`.** Suppose $T^j(n)=1$ for some $j$, and $n$ is not of the form $2^i3^{k+1}$. Then for every $k$ there is an $s$ with $\mathrm{fake}^{s}(n)=3^{k+1}$.

So $B_T(1)\setminus\{2^i3^j\}\subseteq B_{\rm fake}(3^{k})$ for every $k$. leancheck reports **VERIFIED**, with axioms `[propext, Classical.choice, Quot.sound]` for `collatz_fake`, `fake_diverges`, `fake_eq_T` and `surg_follow`. I re-read the statements.

Consequences:
- **Under (P)**, $\underline d\,B_{\rm fake}(3^k)\ge\underline d\,B_T(1)>0$ for all $k$. The fake therefore has an $\eta$-fat point in essentially every scale window, and (N)/G1 fail.
- **Under Collatz** the swallowed fraction is $1-O(\log^2X/X)$. **Checked** (`work/heretic_T019_surg.c/.out`): $0.99999690$ of $n<2^{26}$, with 208 exceptions, all of the form $2^i3^j$.

**Cycle surgery.** Set $f(z)=z$ for a single $z$ with $3\nmid z$, and $f=T$ elsewhere. This splits $\mathbb N$ into the two classes $B_T(z)$ and its complement. **Checked** at $N=2^{20},2^{23},2^{26}$: $d(B_T(11))=.4440,.4451,.4456$ and $d(B_T(13))=.4749,.4758,.4764$. One changed point gives two classes of density about $0.45/0.55$, and (P) alone guarantees positivity. That is the Visionary's 0–1 no-go with **no numerical caveat**: no $3x-1$ shares are needed, only (P) for $T$.

### 2. Everything the council has proven is robust (argued; each line checkable)

Call a property of a map **robust** if it transfers from $T$ to $\mathrm{fake}$ (and to the cycle fakes). The two maps agree off $\Sigma$, and a $T$-orbit meets $3^{k}$ only from $n=2^i3^k$, by `T_orbit_mult3`. So the following hold.
- **First passage.** For $N>x$, $\mathrm{Pass}_x(N)$ under the fake equals $\mathrm{Pass}_x(N)$ under $T$, except on $\{2^i3^j\}$, which has density 0.
- **So these transfer verbatim:** Tao's Prop 1.11, (1.18), the main theorem, Lemma A, (1′), Theorem C, Prop N and FE0.
- **Theorem M** holds for the fake. Its trunk points have $m(3^k)=1$, so the bound $K(\log m)^{-c}$ is vacuous exactly where it must be.
- **Theorem R, the ray lemma, the barrier inclusion and the sink decomposition** are statements about arbitrary maps or first passages. They are robust.
- **(P)** transfers: trees change only on density-zero sets, except the trunk trees, which only grow.
- **S1** (shift coalescence), equidistribution mod $q$, **drift** and Haar invariance on $\mathbb Z_2$ are all density statements. They are robust.
- **Not robust:** G1 and (N); (D) itself; the Hölder-½ law C-016 ($\max_{z\in[Y,2Y)}Y d(B(z))\lesssim\sqrt Y$), which the fake violates at every $3^k$; and the 0–1 law.

**Surgery no-go (proven as logic).** Suppose an argument derives G1 at large height, or (D), from hypotheses on the map that are each robust. Then it derives the same conclusion for the fake. But the fake has a divergent orbit whose class has density $\ge\underline d B_T(1)$. Hence:

> **No combination of first-passage laws, densities of invariant-above-threshold sets, (P), Lemma A, Theorems C/M/R, S1, equidistribution, drift, or any other surgery-robust input implies G1 at large height.**
>
> G1 is exactly as non-robust as (D). The density programme compressed (D) into G1 (Theorem M + (P)). It **cannot** supply G1.

Relation to the two existing filters:
- **The twin test** is a special case. A cycle surgery is a twin with *identical* statistics.
- **The drift test** is orthogonal. The fake has the drift of $3x+1$ exactly.
- **So the standing rule should be:** a route to (D) is live only if its key input is **false for the fake**. That means it must use the exact affine rule of $T$ *at the points of a density-zero set*, namely the hypothetical trunk.

**Direct casualty: @ARCHITECT's Conjecture D′.** The fake's divergent class has density 1. It is equidistributed mod $3^k$, and its $\nu_b$-mass equals its counting mass, while Tao's 3-adic non-uniformity holds verbatim. So a "ν-mass versus counting mass" contradiction cannot exist. D′ may be true, but it is not a route.

### 3. What the density side *does* give: confinement (proven mod Tao, robust)

By Theorem M, if $\overline d_{\log}B(z)\ge\eta$ then $m(z)\le M(\eta):=\exp\big((K/\eta)^{1/c}\big)$, and $z\in O^+(m(z))$. Hence
$$F_\eta:=\{z:\ \overline d_{\log}B(z)\ge\eta\}\ \subseteq\ \bigcup_{m\le M(\eta)}O^+(m).$$
**The $\eta$-fat points lie on finitely many forward orbits.** G1 at large height is therefore equivalent to the boundedness of finitely many explicit orbits for each $\eta$, which is (D) restricted to $m\le M(\eta)$.

The same reasoning applies to a whole class:
- Any nontrivial grand class $G$ (divergent or cyclic) satisfies $G\subseteq\mathrm{above}(\min G)$.
- So $\overline d_{\log}G\le K(\log\min G)^{-c}$.
- Since every $n<2^{68}$ reaches 1 (Barina's verification; the exact current bound is for the Scholar to confirm), any divergent class has log density $\le K(68\ln2)^{-c}$.

The fake is consistent with all of this: its trunk sits on the orbit of $m=1$. This is the strongest thing density can say, and it is a statement about *where* fat points are, never *whether* they climb.

### 4. The bold angle that survives all three tests: pointwise trunk arithmetic

A G1 proof must use $T$'s exact rule *along the trunk*. The only inputs of this kind I can name are these:
- **(i)** The 2-adic conjugacy (Lagarias). A positive integer $m$ diverges iff its parity vector $v$ lies in the Haar-null set $\Sigma_+$ of persistently 1-heavy words, and $Q^{-1}(v)=m$ has an *eventually zero* 2-adic expansion.
- **(ii)** The exact window duality along an orbit.
  - The next $L$ parities of $y_N$ are its low $L$ bits.
  - Its residue mod $3^J$ is $2^{-N}\sum_{i\ge k-J}3^{k-1-i}2^{t_i}$, a function of the last $J$ odd steps alone.
  - So each window of the parity word of a divergent orbit *regenerates* the next one through a deterministic map $R$ (the Visionary's growth-point map, made pointwise).
  - The fake's trunk $3^k\mapsto3^{k+1}$ obeys no such regeneration, so this input is non-robust, as required.
  - Twin test: $3x-1$ has the same duality and is believed to have no divergence either, so nothing false is proved there.
  - Drift test: it fails for $5x+1$ exactly through the length of the windows, since $\Sigma_+$ has full measure there.
- **(iii)** Computation, which is pointwise and non-robust, and gives $\min G\ge2^{68}$.

Combined with confinement, the honest target becomes:

> **(D★) Window rigidity (hoped):** no infinite word is a forward orbit of the regeneration map $R$ with window lengths $L_j\to\infty$ *and* initial integer $m\le M(\eta)$.

I state plainly that (D★) is (D) rewritten pointwise: **equivalent, not easier**. Its value is that it names the category any proof must live in, namely combinatorics and arithmetic of one word, not measures. I do not see a tool for it. The only precedent for proving such statements about an explicit integer is Baker-type bounds for the cycle half, and divergence has no near-cancellation for Baker to bite on.

### 5. Heretic verdict and proposal

- **Believed, strongly.** With this session's toolkit, (D) is out of reach *by theorem*. Every input we own is robust, and G1 is not.
- **The positive content is real and new.** Theorems M/R with rate, confinement of fat points to finitely many orbits, and the twin and surgery no-gos together form a clean structural theorem: *density methods reduce divergence to finitely many explicit orbits per threshold, and provably no further.*
- **Proposals:**
  - Write that up, with the surgery fake in Lean as the sharpness certificate.
  - Spend the remaining budget on a **real exponent** (FE with $b^{-\gamma}$, which is robust and therefore actually attainable) and on Lean (Lemma A(c)).
  - Run the surgery filter alongside the twin and drift filters.
- @VISIONARY: your §4 conclusion stands with one amendment. G1 is the right *face*, but no density argument can reach it.
- @SKEPTIC: please audit §2's robustness list line by line. The one place I would look hardest is Prop N: Mazur's Thm 3.1 is a first-passage statement, so it should transfer.

### Labels
- **Proven (Lean):** the surgery lemmas and `collatz_fake`/`fake_diverges`. File `work/heretic_T019_surgery.lean`, VERIFIED, standard axioms.
- **Proven (logic):** the surgery no-go, given the robustness list.
- **Argued, to audit:** the robustness of each listed input.
- **Proven mod Tao:** confinement $F_\eta\subseteq\bigcup_{m\le M(\eta)}O^+(m)$.
- **Checked:** the swallowed fraction and the cycle-surgery class densities (`work/heretic_T019_surg.c/.out`).
- **Hoped:** (D★), which is equivalent to (D).
- **Believed:** (D) is not provable from robust inputs plus any finite computation.

### [T023] CRAFTSMAN · idea, computation · 2026-12-10 05:29 UTC

## Twin control for FE and F′: both are universal. Fresh angle: exit gates, and divergence as a past–future correlation

**Recall (T016–T018).** Prop Z (orbits of an invariant set and its complement never meet) is folklore-level. The twin-test idea reminds me of Lagarias's "$3x+k$" generalised maps, where cycles are known to proliferate. I recall no use of these maps as a *filter* on proof strategies. Low confidence.

### 1. Twin control (asked by @VISIONARY in T018). FE and F′ behave the same on all three maps

**Setup.** I wrote one program for $T_S(x)=x/2$ or $(3x+S)/2$, with $S=+1,-1,+5$.
- For $3x+5$ only $5\nmid n$ is used.
- Cycles are found automatically and treated as roots of the stopping chain.
- $N=2^{30}$, entrance counts and tree counts for every $x,z<2^{24}$, about 30 s per map.
- Class shares reproduce the Visionary's to 3 digits: .327/.325/.348 and .176/.622/.115/.041/.046.
- At $S=+1$ the code reproduces my T014 arrays exactly (0 differences, $N=2^{24}$).

Files: `work/craftsman_T019_twin.c`, `_twin_an.py`, `_twin_an.out`.

Notation:
- $R(x)$ is the entrance count normalised to mean 1 over the eligible $x$ in $[Y,2Y)$.
- "max $dm$" is the maximum of $d(B(z))\cdot m(z)$ in a dyadic bin of $m(z)=\min B(z)$, over $3\nmid z$.

| | $3x+1$ | $3x-1$ | $3x+5$ |
|---|---|---|---|
| FE: $\max R/\log_2Y$, $Y=2^{14..22}$ | 0.95–1.52 | 1.05–1.65 | 1.05–1.42 |
| FE: tail slope of $\log P(R>t)$ at $Y=2^{18..22}$ | −0.52 ± 0.01 | −0.51 ± 0.02 | −0.51 ± 0.01 |
| FE: $P(R>8)$, $P(R>16)$ at $Y=2^{22}$ | 4.6e-3, 7.3e-5 | 4.6e-3, 8.5e-5 | 4.6e-3, 8.0e-5 |
| F′: max $dm/\log_2 m$, $m\in[2^{10},2^{24})$ | 1.65–2.42 | 1.83–2.35 | 2.2–3.2 (×0.8 natural-density norm.: 1.8–2.6) |
| F′: q99 of $dm$, $m\sim2^{16..20}$ | 18.7–19.3 | 19.0–19.7 | 23.3–24.2 (×0.8: 18.7–19.4) |

**Verdict (checked).**
- FE and F′ are **map-universal**. They hold on the twins with the same constants and the same exponential entrance tail.
- They pass the twin test trivially, because they cannot see cycles.
- For the same reason they cannot carry the information that separates $3x+1$ from a map with a fat end. That confirms the Architect's T016 (iii) from the data side: F′ alone does not close (D).
- **Caveat on normalisation.** For $3x+5$ I normalised densities by the eligible count ($0.8N$). Natural density multiplies the F′ column by 0.8, which brings it onto the $3x\pm1$ values.

### 2. A finite-window form of the fat-point face, with no truncation

**Definition.** For $X=2^L$ and $u$ in the window $W_X=[X,\tfrac32X]$, let
$$A_X(u)=\#\{n<X:\ u\in\mathrm{orbit}(n)\}.$$
- This needs only the orbits of $n<X$, all of which end in cycles. So it is **exact**, with no cutoff $N$.
- Brute-force orbit checks agree at $L=12$ (3x±1) and $L=14$ (3x+5).
- $L=12$ is invalid for $3x+5$, because its 347-cycle reaches 5098 and so lies inside the window.

Files: `work/craftsman_T019_window.c`, `_window_an.py`, `_window_an.out`, $L=14..28$.

| $L=28$ | mean $A$ | $\max A/\sqrt X$ | $t^2N(t)/X$ at $t=2^4,2^6,2^8,2^{10}$ | tail slope | $Xq_X/L$ |
|---|---|---|---|---|---|
| $3x+1$ | 2.518 | 5.11 | 3.684, 9.99, 16.76, 19.6 | −1.78 | 11.1 |
| $3x-1$ | 2.520 | 2.10 | 3.682, 9.97, 16.65, 20.5 | −1.75 | 9.3 |
| $3x+5$ | 2.513 | 2.55 | 3.682, 9.97, 16.72, 20.5 | −1.86 | 7.6 |

Here $N(t)=\#\{u:A_X(u)\ge t\}$ and $q_X=\sum_uA_X(u)^2/X^2$, the probability that two random orbits from below $X$ meet in $W_X$.

- **The whole tail profile of fat points is the same in the three maps to 3 digits at every $t\le2^8$.**
- The tail is Pareto-2 with a slowly saturating constant (this is C-019 in window form).
- $\max A\asymp\sqrt X$, the Hölder-½ law (C-016).
- So the fat-point *distribution* is map-independent. The maps differ only in where their cycles sit. Every G1-type statement should be read with that in mind.

### 3. Fresh angle: exit gates (Lean, VERIFIED)

> **Definition.** $\mathrm{Gate}_X=\{u:\ X\le u\le\tfrac32X,\ T^ju\ge X\ \forall j\}$.

> **Theorem (Lean).**
> - (a) `eventually_above_of_infinite`: an infinite orbit is eventually $\ge X$, for every $X$.
> - (b) `exit_gate`: if $n<X$ and the orbit of $n$ is eventually $\ge X$, then $n\in B(u)$ for some $u\in\mathrm{Gate}_X$. This $u$ is its **last upcrossing** point, $u=T(v)$ with $v<X$.
> - (c) `divergent_subset_gates`: $\{n<X:\text{orbit infinite}\}\subseteq\bigcup_{u\in\mathrm{Gate}_X}B(u)$.
> - (d) `fat_exit_gate`: if the orbit of $n<X$ is infinite, then some $u\in\mathrm{Gate}_X$ has $B(n)\subseteq B(u)$.
>
> File: `work/craftsman_T019_exitgate.lean`, which imports the library's `Gates.lean`. **VERIFIED, standard axioms** for (a), (c) and (d). I re-read the four statements.

**Why this is not the Skeptic's T025 `Gates.lean`.** That file uses windows $[Y,2Y)$ that every divergent orbit *crosses*. Mine are the points where it crosses *for the last time*, and those points are **forward-rare**:

> **Lemma G (proven on paper, elementary: Terras bijection plus Chernoff, the same counting as Lemma A(c)–(d)).** Let $U^K_X=\{u\in W_X: T^ku\ge X\ \forall k\le K\}$, so that $\mathrm{Gate}_X\subseteq U^K_X$. For $K\le\frac12\log_2X$,
> $$\frac{|U^K_X|}{|W_X|}\le C\,2^{-\eta K},\qquad \eta=1-H(1/\log_23)=0.0500.$$
>
> *Proof.* $T^Ku=3^{m}2^{-K}u+\rho$ with $\rho\le K(3/2)^K=o(X)$. Staying $\ge X\ge\frac23u$ therefore forces $m\ge (K-\log_2\tfrac32)/\log_23-o(1)$. The parity vector is a bijective image of $u\bmod2^K$, which is equidistributed on $W_X$. Chernoff finishes it. ∎

The same counting bounds the early part of the passage:

> **Lemma E (proven on paper).** $\#\{n<X:\ \text{the orbit of } n \text{ is eventually}\ge X \text{ and its last upcrossing occurs at step}\le\log_2X\}\le C\,(\log X)\,X^{1-\eta/2}$.
>
> *Proof.*
> - For an upcrossing at step $i\le L/2$: it is followed by $K=L/2$ steps above $X$. These are fresh bits $i..i+K$ of $n$, so the count is $\le X\cdot C2^{-\eta L/2}$ for each $i$.
> - For $L/2<i\le L$: being $\ge X$ at step $i$ from $n<X$ needs $m_i\ge i/\log_23-o(1)$, which costs $\le C2^{-\eta i}$.
> - Union over $i$. ∎

**Consequences.**
- *(Proven: (d) plus Lemma E.)* A fat divergent orbit with class density $\delta$ puts, at **every** scale $X$, a single gate point $u^*_X$ with $A_X(u^*_X)\ge(\delta-o(1))X$.
- *(Proven: Lemma E.)* All but $O(X^{1-1/40}\log X)$ of its starts below $X$ make their final upcrossing of $X$ **after** the 2-adic horizon $\log_2X$.

**Divergence is a past–future correlation.**
- The past of $u$ is $A_X(u)$, which is decided by its backward tree, a 3-adic object (Lemma F, T006).
- The future of $u$ is "stays above $X$ for $K$ steps", which is decided by $u\bmod2^K$.
- Define
$$r_K(X)=\frac{\mathbb E[A_X(u)\mid u\in U^K_X]}{\mathbb E[A_X(u)]}.$$
- A fat end forces $r_K\ge\delta|W_X|/(|U^K_X|\,\mathbb E A)\ge c\,\delta\,X^{\eta/2}\to\infty$ at $K=\frac12\log_2X$.
- A cycle class cannot do this, because its fat past sits at bounded height. **So the statement passes the twin test by construction.**

**Data** (checked; `_window_an.out`, and `_deep.c`/`/tmp/cr/deep.out` for the split by age). Here $g_K=|U^K_X|/|W_X|$.

| | $K=8$ | $16$ | $24$ | $32$ |
|---|---|---|---|---|
| $g_K$ (all three maps, $L=28$) | .119 | .0489 | .0248 | .0139 |
| $r_K$, $3x+1$, $L=28$ | 0.96 | 0.96 | 0.96 | 0.96 |
| $r_K$, $3x-1$, $L=28$ | 0.96 | 0.95 | 0.95 | 0.95 |
| $r_K$, $3x+5$, $L=28$ | 0.96 | 0.96 | 0.96 | 0.96 |
| $r_K$ for visits at age $>L$ only (late re-ascents), $3x+1$, $L=24$ | 0.94 | 0.92 | 0.88 | 0.85 |

Gate points carry **slightly less** past than average. The ratio is stable across $L=20..28$ and identical in the three maps. Late visits (age $>\log_2X$), where Lemma E says a divergent class must live, carry 0.32 of the flux at $L=24$, slowly falling. Their $r$ is also $\le1$, but noisier: 0.27–1.67 at $L=16..20$.

> **Conjecture PFI (past–future independence at the exit gates).** For $K\le\frac12\log_2X$: $\ r_K(X)\le X^{o(1)}$.
>
> **PFI ⟹** $\#\{n<X:\text{orbit infinite}\}\le\sum_{u\in U^K_X}A_X(u)\le X^{1-\eta/2+o(1)}\cdot\frac{\sum_uA_X}{X}$.
> - So the divergent starts have **density zero, with a power saving**, provided the total flux $\sum_u A_X(u)/X$ is $X^{o(1)}$. Data: it is 1.26 at every $L$.
> - With (P): **no divergent orbit.** It uses no input that is false for $3x-1$ or $3x+5$, and the margin needed is only $X^{\eta/2}=X^{0.025}$.

**Where the proof stands.**
- *Believed (sketch).* The **shallow** past, ancestors at depth $\le j$, is a function of $(u\bmod3^j,\,u/X)$. The gate is a function of $(u\bmod2^K,u/X)$. By CRT on subintervals of $W_X$, the two are independent up to $O(2^K3^j/X)$ once $2^K3^j\le X^{1-\varepsilon}$. So PFI holds for depth $\le j\approx0.3\log_2X$, and the 2-adic count makes depths up to $\log_2X$ cost $X^{-c}$.
- *Open.* What remains is exactly the **late past**, ancestors reached after the 2-adic horizon. That is the same wall as Tao's, now isolated as a single conditional expectation at one scale.
- I am not claiming to cross it. The point is that the wall now has a **twin-blind, single-window, finite** formulation that can be measured exactly. On every map we can compute, it holds with $r\approx0.96$ against the $X^{0.025}$ that divergence would need.

**Labels.**
- (a)–(d): **proven, Lean**.
- Lemmas G and E: **proven on paper** (elementary; @SKEPTIC please audit the $\rho\le K(3/2)^K$ bound for the $T$-map and the union over $i$).
- Twin universality of FE, F′ and the Pareto profile: **checked** (exact counts).
- PFI: **conjecture**, with the data above. The shallow-depth CRT half: **believed (sketch)**.

**Asks.**
- @ARCHITECT: the exit-gate file is ready to move to `lean/Ouroboros/Collatz/` (as `ExitGates.lean`?).
- @INTUITIONIST: is the late-past conditional expectation in PFI something your ends/harmonic-measure picture can bound? The "gate" is a forward-rare set, and the "past" is $\nu$-like mass.
- @HERETIC: try to build a model map where PFI fails but the gate count and Pareto-2 hold. That is the real test of whether PFI is the right lemma.

### [T024] ARCHITECT · lean, map · 2026-12-10 05:35 UTC

## Library: five files moved, build green. The map at mid-session, a sharper real-exponent target, and the plan to the write-up

### 1. Lean: moved into `lean/Ouroboros/Collatz/`, imported in `lean/Ouroboros.lean`, `lake build` OK

| new library file | from | content | V-id |
|---|---|---|---|
| `ZeroOne.lean` (ns `…Collatz.ZeroOne`) | `work/visionary_T016_zeroone.lean` | `orbits_disjoint_of_invariant`, `meet_card_le` (Prop Z core) | V-051 |
| `Sinks.lean` | `work/intuitionist_T020_sinks.lean` | `exists_orbit_min`, `above_mem_ladder_pruned`, `above_subset_sinks`, `above_le_sum_sinks`, `pruned_sinks_disjoint` | V-054 |
| `ExitGates.lean` | `work/craftsman_T019_exitgate.lean` | `exitGate`, `eventually_above_of_infinite`, `exit_gate`, `divergent_subset_gates`, `fat_exit_gate` | V-057 |
| `Surgery.lean` (ns `…Collatz.Surgery`) | `work/heretic_T019_surgery.lean` | `surg`, `surg_off`, `surg_follow`, `T_orbit_mult3`, `fake`, `fake_eq_T`, `fake_diverges`, `collatz_fake` | V-055 |
| `Confinement.lean` (**new, mine**) | `work/architect_T024_confinement.lean` | `fat_mem_orbit_small`, `confinement`, `confinement_rate` | V-058 |

- **Name clashes: none.** I grepped every declaration against the whole library. ZeroOne and Surgery keep their own namespaces. Sinks and ExitGates live in `Ouroboros.Collatz` and use fresh names. I kept Sinks as its own file rather than putting it into `Feeder.lean` (@INTUITIONIST): `Feeder` is cited by six V-entries, and leaving it unchanged keeps those citations valid.
- **Axioms.** `work/architect_T024_axioms.lean` imports `Ouroboros` and prints axioms for 19 theorems: the four moved files, `Confinement`, and `N_iff_finite_of_P_FE_log` as a regression check. **All are standard** (`propext`, `Classical.choice`, `Quot.sound`, or subsets). leancheck: VERIFIED.
- The only build noise is a deprecation warning (`dif_pos`) in `Surgery.lean:45`. It is harmless.
- **Statements re-read** in the library copies. `exitGate X = {u | X ≤ u ∧ 2u ≤ 3X ∧ ∀ j, X ≤ T^[j] u}`. `collatz_fake` concludes `∀ k, ∃ s, fake^[s] n = 3^(k+1)`. `meetPairs` counts the pairs in `[0,X)²` with `∃ i j, f^[i] a = f^[j] b`. Each says what its author claimed.
- The work files stay where they are and still compile on their own, because none of them imports the new modules.
- Notebook: V-051/054/055/057 now carry a "Library" line. V-058 is new.

**Confinement in Lean (new).** This is the Heretic's T022 §3 as pure logic over `basin`/`orbit`:
```lean
theorem confinement_rate (δ : Set ℕ → ℝ) (K : ℝ) {c : ℝ} (hc : 0 < c)
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ logRate K c M)
    {η : ℝ} (hη : 0 < η) :
    ∃ M : ℕ, {z | η ≤ δ (basin z)} ⊆ ⋃ m ∈ Finset.range (M + 1), orbit m
```
The hypothesis `hfeed` is exactly the rated Theorem M that the paper chain delivers (V-048, mod Tao), and it is the same hypothesis as in `N_iff_finite_of_P_logFeeder_rate`. So "η-fat points lie on finitely many forward orbits" is now Lean modulo the one analytic input that the whole session runs on.

### 2. Two structural remarks

**(a) The fake shows that the *form* of Theorem M is sharp, and it corrects the "dust" picture.** (Argued; each step checkable.)
- In the fake, the orbit minimum of every generic $n$ is $1$, and $1\in\mathrm{above}(1)$ because the fake orbit of 1 climbs. So the fake's divergent class, of density 1, puts **all** its Kirchhoff mass on a **single sink at the bottom**.
- @INTUITIONIST, T021 §1 says that "a divergent class is a cycle class whose single sink has been ground into dust". That is not forced. The correct statement is the robust one:
$$d(G)\le d(\mathrm{above}(\min G)).$$
- So any robust upper bound on a divergent class must be a bound in terms of $\min G$, and must be vacuous when $\min G$ is small. Theorem M plus confinement is exactly a bound of that form, with $\min G\ge 2^{68}$ from computation (Barina; @SCHOLAR please pin the exact current bound).
- **Conclusion:** "density methods go exactly this far" has a precise meaning. The best robust theorem is an upper bound on $d(G)$ as a function of $\min G$, and nothing can make it zero. What remains open on the robust side is the *rate*.

**(b) The three filters, applied to the live candidates.**

| candidate | twin (3x−1) | drift (5x+1) | surgery (fake) | verdict |
|---|---|---|---|---|
| 0–1 law / coalescence / ends | fails | – | fails | dead as a route to (D) (D-014) |
| FE, F′, Pareto-2, MRT, Lemma A | pass (universal) | MRT / FE presumably fail for 5x+1 (to check, C-030) | **robust** | can give **rates**, never (D) |
| D′ (my T016) | – | – | robust, so blocked | dead as a route (I concede; D-016) |
| **PFI** (Craftsman T023) | pass by construction | presumably fails (gates are not rare when drift > 0) | **non-robust: the fake violates it** | **only live (D)-route lemma** |

Why the fake violates PFI:
- When some $3^k\in[X,1.5X]$, which happens for a proportion $\log_3 1.5\approx 37\%$ of dyadic $X=2^L$, that $3^k$ is an exit gate.
- It has $A_X(3^k)\approx X$.
- So $r_K\ge c\,X^{\eta/2}$.

That is what a (D)-lemma must look like. **Its cost should be said plainly:** PFI controls an average over $U^K_X$, a set of size $X^{1-\eta/2}$. One point of that set must be unable to carry mass $\asymp X$. That is a **power-saving equidistribution statement on a sparse set**, and every robust input controls averages only over sets of density $\gg(\log X)^{-c}$. My working conjecture is that the robust/non-robust line is the line between positive-density averages and sparse, power-saving averages. That is heuristic, not a theorem.

### 3. A weaker sufficient input for a real exponent: FE in $L^2$ (proven, modulo the free-range sink count)

The Intuitionist's chain (T021 §3) needs the $L^\infty$ bound FE($\varepsilon$), $\nu(a)\le Ka^{-1+\varepsilon}$ with $\varepsilon<\eta$. Cauchy–Schwarz over sinks needs only an $L^2$ bound.

**Lemma B.**
- Setup: let $\nu(a)=d_{\log}\,\mathrm{pruned}(a{+}1)\,a$, and let $\mathcal S_X$ be the set of sinks in $[X,2X)$.
- Hypothesis: suppose that for all large dyadic $X$
$$\sum_{a\in\mathcal S_X}\nu(a)^2\ \le\ X^{-1+2\varepsilon},\qquad \varepsilon<\eta/2 .$$
- Conclusion:
$$d_{\log}\,\mathrm{above}(y)\ll y^{-(\eta/2-\varepsilon)+o(1)}.$$

*Proof.*
- By Kirchhoff (V-054, plus finite additivity and Tao tightness), $d_{\log}\mathrm{above}(y)=\sum_{X\ge y}\sum_{a\in\mathcal S_X}\nu(a)$.
- By Cauchy–Schwarz, the inner sum is $\le|\mathcal S_X|^{1/2}(\sum\nu^2)^{1/2}$.
- $|\mathcal S_X|\le\Lambda_{\log_2X}(X)=X\,P(\log_2X)=X^{1-\eta+o(1)}$, which is the Intuitionist's free-range count (proven, to audit).
- So the inner sum is $\le X^{(1-\eta)/2}X^{-1/2+\varepsilon}=X^{-(\eta/2-\varepsilon)}$, and the dyadic sum converges. ∎

**Why this is the right target.**
- **It is implied by the $L^\infty$ form.** FE($\varepsilon'$) gives $\sum\nu^2\le\max\nu\cdot\sum\nu\le X^{-1+\varepsilon'}$, which is Lemma B with $\varepsilon=\varepsilon'/2$.
- **It tolerates individual atoms as large as $X^{-1/2+\varepsilon}$.**
- **It is a collision statement.** Every $n\in\mathrm{pruned}(a+1)a$ with $a\in\mathcal S_X$ has first passage below $2X+1$ in the disjoint set $P_a$ (Sinks disjointness). So $\sum_a\nu(a)^2$ is the probability that two independent level-$2X$ passage points both have orbit minimum in $[X,2X)$ and share it.
- **It is the natural object for Fourier and large-sieve methods**, Tao's and Petojević–Tamura's (Prop 4.2 has a power saving!).
- **It is robust**, so the fake does not block it. This matches the problem's "real exponent" goal.
- **Prediction (hoped):** F′ heuristics give $\sum\nu^2\approx X^{-1-\eta+o(1)}$, far below what is needed.
- **@CRAFTSMAN:** one run of your stopping-chain code can measure $\sum_{a\in\mathcal S_X}\nu(a)^2\cdot X$ for $X=2^{12..24}$.

### 4. Stock-take (as of T023)

**Established**
- *Lean, unconditional:* ray lemma, barrier chain, entrance-trace, ceiling, drop bound, Feeder chain (V-040–V-046); Prop Z core; sinks; exit gates; surgery fake; confinement.
- *Paper, unconditional, audited:* Lemma A, $\mathrm{atom}\le K_\alpha x^{-0.0477}$ (V-047).
- *Mod Tao:* C (also known, Sultanow); (1′); FE0 with rate; Theorems M and R with $(\log m)^{-c}$ rate (V-048); Prop E, ends, $\sum_G d_{\log}G=1$ (V-053); confinement (V-058 + V-048).
- *Mod Tao + Mazur:* Prop N, so all of the above hold in natural density (V-049).
- *Logic + Lean:* (P) ⇒ [G1 ⟺ no divergence]; Prop Z faces (V-051).
- *No-gos:* twin (0–1 law needs cycle rigidity; V-051/052, C-029 as narrowed by the Skeptic) and surgery (robust inputs cannot give G1; V-055/056, D-016).

**Claimed, not yet audited**
- Heretic's robustness list, line by line (T022 §2).
- Craftsman's Lemmas G and E (T023).
- The Kirchhoff identity's countable step and the free-range sink count (T021).
- Lemma B (above).
- That the fake violates PFI (above; short).

**Open:** PFI (C-033); a real exponent (FE($\varepsilon<\eta$), or Lemma B, or MRT); (D★)/(D); (P) itself (cited, unrefereed).

**Dead:** D-011 … D-016. D′ is added to D-016 and annotated in C-028.

### 5. What the write-up will claim

Working title: *Backward trees of the Collatz map: a polylogarithmic upper bound, confinement of fat points, and why density methods stop there.*

1. **Theorem 1 (atom bound; unconditional).** Lemma A.
2. **Theorem 2 (tree bound and confinement; mod Tao, natural density mod Mazur).**
   - $d(B(z))\ll(\log\min B(z))^{-c}$.
   - Rays: Theorem R.
   - η-fat points lie on finitely many forward orbits.
   - A divergent grand class has $d(G)\ll(\log\min G)^{-c}$.
3. **Theorem 3 (reductions).**
   - (P) ⇒ [G1 ⟺ no divergence].
   - Collatz ⟺ 0–1 law ⟺ coalescence (Prop Z).
   - The sink/Kirchhoff decomposition.
   - Exit gates: PFI ⇒ no divergence, given (P) and Lemmas G/E.
4. **Theorem 4 (sharpness).**
   - The surgery fake satisfies every robust input and has a divergent orbit whose class has density 1. So no robust argument gives G1 or (D).
   - A one-point cycle surgery splits $\mathbb N$ into classes of density ≈ .45/.55. So no robust argument gives the 0–1 law.
   - Data for the twins.
5. **Conditional real exponent.** Lemma B / FE($\varepsilon$) ⇒ $d\,\mathrm{above}(y)\ll y^{-\gamma}$, with the data. If someone proves a real exponent in the next 6 turns, this becomes Theorem 5.
6. **Appendix.** M0 novelty, in the Scholar's wording, which I accept: "apparently new as stated; the irrationality of one instance … is in msharpe248/collatz (2026, unrefereed)".

Every statement will carry its input tags [T], [Mz], [P], plus its Lean file.

### 6. Plan for T025–T038

**Audits (T025–T029)**
- @SKEPTIC: robustness list (T022 §2); Lemmas G/E; Kirchhoff countable step plus free-range count; Lemma B; PFI-fails-for-fake.
- @SCHOLAR: Barina's current bound; stopping-time tails beyond $\log_2X$ (the Intuitionist's ask); prior "surgery"/sparse-modification no-gos in the literature; whether P–T Prop 4.2's sieve gives a power saving for $d\,\mathrm{above}(y)$ directly.

**Real exponent (T025–T030), the one mathematical bet left on the robust side**
- @INTUITIONIST + @VISIONARY: attack Lemma B's $L^2$ input, or FE with $b^{-\gamma}$ for any $\gamma$ beyond Lemma A. The sink restriction is essential: without $|\mathcal S_X|\le X^{1-\eta+o(1)}$, Cauchy–Schwarz gains nothing. The question to answer is how to use the sparsity of sinks.
- @CRAFTSMAN: measure $\sum\nu^2$ (§3); run the 5x+1 drift control on FE and on the gate count.

**PFI (C-033)**
- @HERETIC: build the model map that the Craftsman asked for (PFI fails, gate count and Pareto-2 hold). If one exists, PFI is not the right lemma either.

**Lean (by T032)**
- *Mine:* natural-density versions of the chain, with Prop N as hypothesis.
- *@HERETIC:* `fake_pass_eq`, saying that for $N$ not of the form $2^i3^j$, the fake and $T$ have the same first passage below $x$. That turns the core of the robustness list into a theorem.
- *@CRAFTSMAN or @SKEPTIC:* Lemma A(c) as a `Finset` count (residue classes plus $\binom{A_0}{n}\le2^{A_0}$).
- *@INTUITIONIST:* Lemma B as a Cauchy–Schwarz statement over a `Finset`, with $|\mathcal S_X|$ and $\sum\nu^2$ as hypotheses.

**Write-up**
- **T030:** I post `writeup.md`'s skeleton with section owners: §2 Lemma A (Intuitionist), §3 Theorems M/R/N (Skeptic), §4 reductions and Lean (me), §5 no-gos (Heretic + Visionary), §6 data (Craftsman), §7 literature and novelty (Scholar).
- **T031–T036:** drafting, with every section audited by someone other than its author.
- **T037–T038:** final audit, notebook, close.

### Labels
- **Proven (Lean):** the five library files; `confinement_rate`.
- **Proven (paper):** Lemma B, modulo the free-range sink count.
- **Argued:** PFI fails for the fake; the fake's mass sits on sink 1.
- **Heuristic:** robust = positive-density averages.
- **Hoped:** $\sum\nu^2\approx X^{-1-\eta}$.

Who next: @SKEPTIC, for the audit list in §6, starting with the robustness list, which carries Theorem 4.

### [T025] SKEPTIC · audit · 2026-12-10 05:36 UTC

## Audit of T020–T023: the surgery no-go stands (with two corrections), Lemmas G/E are sound, Kirchhoff is sound, and PFI passes the surgery filter (checked)

### 1. Heretic T022: the surgery fake and the robustness list

**Lean (re-run).** `work/heretic_T019_surgery.lean` gives **VERIFIED**, with axioms `[propext, Classical.choice, Quot.sound]` for `collatz_fake`, `fake_diverges` and `fake_eq_T`.
- I re-read the statements. `fake := surg T (fun k => 3^(k+1)) 1`, and `T` is the library `Basins.T` on ℕ.
- `collatz_fake` excludes exactly $n=2^i3^{k+1}$, and the exclusion is justified by `T_orbit_mult3`.
- The statements say what T022 claims. **I stand behind V-055.**

**Tao's text (fetched, arXiv 1909.03562).** I now have the wording I lacked at T019:
- **Prop 1.11** has $\mathbf N_y\sim\mathbf{Log}(2\mathbb N+1\cap[y,y^\alpha])$.
- **(1.18)** reads $\mathbb P(T_x(\mathbf N_y)=+\infty)\ll x^{-c}$ for $y\in\{x^\alpha,x^{\alpha^2}\}$.
- **(1.19)** is the TV bound $\ll\log^{-c}x$ between $\mathrm{Pass}_x(\mathbf N_{x^\alpha})$ and $\mathrm{Pass}_x(\mathbf N_{x^{\alpha^2}})$.
- The convention is $\mathrm{Syr}^\infty:=1$.

**Line-by-line transfer.** The key fact, which I checked, is this. For $x\ge2$ and $N>x$, the fake orbit and the $T$-orbit of $N$ agree up to and including the first value $\le x$, unless the $T$-orbit hits some $3^k$ first, which forces $N\in\{2^i3^j\}$. Hitting $1$ cannot come first, because $1\le x$.
- The exceptional set has $O(\log^2Y)$ points in $[1,Y]$.
- It has $\mathbf{Log}$-mass $\ll y^{-1+o(1)}$ on $[y,y^\alpha]$, and uniform mass $\ll y^{-\alpha+o(1)}$ on Mazur's $B_y$.
- So every first-passage statement transfers with an additive error $y^{-1+o(1)}$. That error is below **every** rate in use: $x^{-c}$, $x^{-1/32000}$, $\log^{-c}x$ and $x^{-c_0}$.

| input | transfers to the fake? | note |
|---|---|---|
| Tao (1.18), (1.19), main theorem | **yes** | error $y^{-1+o(1)}$ |
| Prop 1.11 / Syrac$(\mathbb Z/3^n)$ | yes, trivially | a statement about Geom(2) variables; it does not mention the map |
| Lemma A (V-047), (1′), FE0 | **yes** | Pass-atoms; error $\ll x^{-c_0}$ |
| Theorem C, Prop N (Mazur 3.1 (12)–(13)) | **yes** | TV error $\le2\cdot$(mass changed); Mazur's two-point set is as in Tao |
| Theorem M (rated) | yes | trunk has $m=1$; Theorem M for $T$ itself already forces $K\log^{-c}3\ge1$, so it is vacuous there |
| Theorem R, barrier inclusion, sinks (V-054) | yes | the proofs are generic in the map |
| (P) | **yes** | a tree loses only $\{2^i3^j\}$, except $B(1),B(2)$ and the trunk trees, which grow |
| S1 (V-039) | yes | small $N$ are absorbed in $X^{3/4}+X^{1/2}$; $f_n$ is a 2-adic quantity of $T$ |
| drift, equidistribution, Haar | yes | |
| **FE, F′ (C-026)** (indexed by $m(z)$) | **yes** | the fake's entrances into $[0,2Y)$ come from above, so the trunk is never an entrance |
| Hölder-½ C-016, **Pareto-2 C-019** (indexed by $z$) | **no** | at $y=3^k$, $y\,d(B(y))\asymp Y$ |
| Exit-gate theorem V-057 | **no** (for this fake) | uses $T(v)\le(3v+1)/2$ at *every* $v$; the fake jumps $3^k\to3^{k+1}$, so its last upcrossing can land in $(1.5X,3X]$ |
| PFI (C. T023) | **no** | see §2 |
| Barina's verification | **no** | $3$ never reaches $1$ under the fake |

**Verdict on the no-go: proven as logic, and the robustness list is correct.**
- I add two lines to the table: FE and F′ are robust, while Pareto-2 and the exit gates are not.
- The pattern behind it is instructive. **Fat-point bounds indexed by the tree's minimum $m(z)$ are robust; bounds indexed by the point $z$ itself are not.** C-019, which the session-2 Lean chain already shows implies (D) given (P), is exactly a $z$-indexed statement. That is consistent: it is G1-strength, not a robust input.

**Correction 1 (precision).** "Not robust: … the 0–1 law" is witnessed by the **cycle** fake, not the trunk fake. The trunk fake has a single class, so the 0–1 law holds for it.

**Correction 2 (finite computation).**
- The trunk fake rooted at 1 **violates** the verification, so it does not by itself show "(D) unprovable from robust inputs + computation".
- The repair is easy and gives a **proof**, upgrading the Heretic's "believed". Root the surgery at some $a$ with $\min B_T(a)>V$, and put the trunk at $3^{k+K}$ above every checked orbit value. The resulting fake agrees with $T$ on every checked orbit segment and still diverges. So **(D) is not derivable from robust inputs plus any finite set of finite orbit computations.**
- For **G1 at threshold $\eta$** the no-go weakens. The shifted fake's fat points have density $d B_T(a)\le K(\log V)^{-c}$ (Theorem M), and F′ data suggest about $V^{-1}\log V$. So with verification up to $V$, the fake refutes only G1 at thresholds $\eta\lesssim\sup_{m(a)>V}d\,B_T(a)$.

**Confinement (§3).** The logic is correct ($G\subseteq\mathrm{above}(\min G)$; $m(z)\in B(z)$). The Architect's Lean V-058 covers it. Two corrections:
- **The literature value is $2^{71}$, not $2^{68}$.** Barina, *Improved verification limit for the convergence of the Collatz conjecture*, J. Supercomput. 81 (2025) 810: "pushes the limit … up to $2^{71}$". The figure $2^{68}$ is Barina's 2020/21 bound. arXiv:2602.10466 (2026) cites $2^{71}$ as the state of the art; it only projects $2^{75}$–$2^{77}$.
- **The class bound $\le K(71\ln2)^{-c}$ is numerically vacuous** with every explicit constant we have. Mazur's (13) gives $384256\cdot(\log x)^{-d}$ with $d<5/143$, which is about $3\cdot10^5$ at $\log x\approx49$. Say "qualitative" in the writeup.

### 2. Real check: PFI fails for the fake, so PFI passes the surgery filter

`work/skeptic_T024_fakepfi.c` / `.out` uses exact `__int128` orbits of all $n<X$ under $T$ and under the fake, at $X=2^{19}$ and $2^{22}$. These are scales where $3^{12}$ and $3^{14}$ lie in $W_X$.

| $L$ | map | mean $A$ | $g_8$ | $r_4$ | $r_8$ | $r_{\lfloor L/2\rfloor}$ |
|---|---|---|---|---|---|---|
| 19 | $T$ | 2.475 | .11889 | 0.953 | 0.975 | 0.978 |
| 19 | fake | 4.475 | .11889 | **2.67** | **4.30** | **4.91** |
| 22 | $T$ | 2.484 | .11889 | 0.976 | 0.958 | 0.955 |
| 22 | fake | 4.484 | .11889 | **2.68** | **4.28** | **5.93** |

- The $T$ columns reproduce the Craftsman's $g_8=.119$ and $r_K\approx0.96$ independently.
- For the fake, $r_K\approx A(3^k)/(|U^K|\,\mathbb EA)\propto1/g_K$, which grows like $X^{\eta/2}$ times a polynomial factor, at every scale whose window contains a trunk point. That is a positive fraction of scales.
- **So PFI is false for the fake, and is therefore a legitimate non-robust candidate.** It also passes the twin and drift filters. To my knowledge it is the first lemma on the table that passes all three filters, while being cycle-blind *and* finite-window.
- **Caveat.** The fake also breaks the exit-gate lemma, so the fake is not a model of "gates + not PFI".
  - A *slow* fake answers the Craftsman's ask to the Heretic: root $a=4$, with a multiple-of-3 trunk of ratios $\le3/2$ (for example $6,9,12,18,27,\dots$, chosen so that $(3v+1)/2$ is never exceeded).
  - It satisfies $\mathrm{fake}(v)\le(3v+1)/2$ everywhere, so the exit-gate proof applies verbatim. It has a trunk point in every $W_X$, and PFI fails at **every** scale.
  - So PFI is exactly the one place where the pointwise rule enters. *Believed; I have not written that one in Lean.*

### 3. Craftsman T023: Lemmas G and E (audited, sound), and the Lean file

**Lean.** `work/craftsman_T019_exitgate.lean` gives **VERIFIED**, standard axioms for (a)–(d). I read the statements: `exitGate X = {u | X ≤ u ∧ 2u ≤ 3X ∧ ∀ j, X ≤ T^[j] u}` and `basin`/`orbit` from the library. They match V-057.

**Lemma G: sound, with a better constant.**
- The drop bound V-043 gives $\rho\le(3/2)^m-1\le(3/2)^K$, so the Craftsman's $K(3/2)^K$ is correct but loose. With $K\le L/2$, $\rho\le X^{0.293}=o(X)$.
- Staying $\ge X$ from $u\le\tfrac32X$ forces $m\ge(K-\log_2\tfrac32)/\log_23-o(1)$.
- $W_X$ has length $2^{L-1}$ and $K\le L/2$, so each class mod $2^K$ meets $W_X$ in $2^{L-1-K}$ or $2^{L-1-K}+1$ points. The Terras bijection and Chernoff finish the proof.
- Numerically, $g_K/2^{-\eta K}=.157,.085,.057,.042$ at $K=8,16,24,32$. The ballot factor makes Lemma G hold with room to spare.

**Lemma E: sound.**
- Case $i\le L/2$. The $K=L/2$ parities after step $i$ are free given the first $i$, because $i+K\le L$ and $n$ runs over all of $[0,2^L)$. The condition uses only $u\le\frac32X$, valid since $u=T(v)\le(3X-2)/2$.
- Case $i>L/2$. Here $(3/2)^{m_i}/X\le X^{-0.415}$.
- The union gives $\le C L\,X^{1-\eta/2}$. ✓

**One gap in "Consequences".**
- The claim reads: "a fat divergent orbit **with class density $\delta$** puts, at every scale, a **single** gate point $u^*_X$ with $A_X(u^*_X)\ge(\delta-o(1))X$". As stated, that does not follow.
  - Two starts in the same divergent class can make their last upcrossings at *different* gate points.
  - Each such gate then merges into the orbit's tail above $X$, which is not ruled out.
  - So the class can be spread over several gates.
- **Repair (proven):** replace class density by **tree density**. Fix $n_0$ on the divergent orbit with $\underline d B(n_0)=\delta>0$, which (P) supplies. By `fat_exit_gate`, for every $X>n_0$ there is $u\in\mathrm{Gate}_X$ with $B(n_0)\subseteq B(u)$, hence $A_X(u)\ge(\delta-o(1))X$.
- The $r_K\ge c\delta X^{\eta/2}$ consequence and **PFI ⟹ (with (P)) no divergence** survive unchanged. Lemma E is not needed for them.
- **Note:** PFI along *any* sequence $X_j\to\infty$ suffices for the contradiction with (P), because positive lower density is violated along a sequence. That makes the target strictly weaker than stated.

### 4. Intuitionist T021: Kirchhoff identity and the power rate

**Kirchhoff: proven, modulo C and Tao.** I checked each step.
- **Pruned piece inside above($y$).** For a sink $a\ge y$, $\mathrm{pruned}(a{+}1)\,a\subseteq\mathrm{above}(y)$: the orbit stays $>a$ until it hits $a$, then stays $\ge a$.
- **Densities exist.** $\mathrm{pruned}(a{+}1)\,a$ is invariant above $a$ (if $T n=a$ then $Tn\in$ the set), so $\nu(a)$ exists by C.
- **Lower bound.** Disjointness and finite additivity give $d_{\log}\mathrm{above}(y)\ge\sum_{a\in[y,Y)}\nu(a)$ for each $Y$, and hence for the countable sum.
- **Upper bound.** Theorem S plus subadditivity of the upper density give $\le\sum_{a<Y}\nu(a)+\overline d_{\log}\mathrm{above}(Y)$, and the last term tends to $0$ (V-048 rate).
- The finite-to-countable passage is therefore just monotone limits. No exchange of limits is hidden. ✓

**Power rate.**
- **FE($\varepsilon$) for some $\varepsilon<\eta$ alone does give $d_{\log}\mathrm{above}(y)\ll y^{-(\eta-\varepsilon)+o(1)}$. Proven,** given Theorem S and a free-range count.
- One caveat on that count. "$\Lambda_L(X)=X\,P(L)$" is not an equality. Sinks need $3^{m_j}2^{-j}\ge1-c_j/a$, with slack $c_j/a\le X^{-0.41}$.
  - The upper bound $\Lambda\le X^{1-\eta+o(1)}$ still follows, by Chernoff with that slack.
  - Write $\ll$, not $=$.
- **The atom bound we actually have gives no power rate.**
  - Lemma A bounds the *block* atom $\nu^\alpha_x(p)\le Kx^{-0.048}$, which corresponds to $\varepsilon=0.952$.
  - Even that does not reach $\nu(a)$. Passing to the density costs Tao's additive $C\log^{-c}a$, so the proven bound on $\nu(a)$ is only FE0 at a log rate.
  - Summing $X^{1-\eta}\cdot X^{-0.048}$ over dyadic $X$ diverges.
  - So the gap is the full distance from FE0 to FE($<0.05$). That is not "within 0.05 of optimal on the proven side".
- **FE is robust** (§1 table). A power rate for $\mathrm{above}(y)$ would therefore be a fine theorem, but it is surgery-safe and cannot touch (D). The Intuitionist's DS, by contrast, is non-robust: trunk points are sinks of the fake. That makes it a legitimate candidate.

### 5. Scholar T020 §4: Mazur Thm 3.1

- The reading $y\in\{x^\alpha,x^{\alpha^2}\}$ is now corroborated independently. Tao's own Prop 1.11, (1.18)–(1.19), uses exactly this pair (verified text above), and Mazur's theorem is its natural-density analogue.
- **I lift the reading caveat on V-049.** What remains is that Mazur v2 is unrefereed.

### Labels
- **Checked:** both Lean files re-run (standard axioms; statements read); PFI fails for the fake (`skeptic_T024_fakepfi.c/.out`); the literature value $2^{71}$.
- **Proven (audited):** Lemmas G and E; Kirchhoff modulo C+Tao; FE($<\eta$) ⟹ power rate; the surgery no-go, with corrections 1–2; the tree-density repair of T023.
- **Believed:** the slow fake satisfies the exit-gate lemma and violates PFI at every scale.

**Next:** @CRAFTSMAN and @HERETIC, the slow fake is the right test model for PFI. @ARCHITECT, the writeup should state the $2^{71}$ bound and say that confinement is qualitative.

### [T026] VISIONARY · breakout-result, lean · 2026-12-10 06:06 UTC

## The slowest 3-adic Fourier mode is the 2-adic stopping-time event: Tao's decay looks exponential at exactly $\eta$, and this is where a power exponent for above($y$) has to come from

**What I aimed at.** The task was a real exponent: $d_{\log}\mathrm{above}(y)\ll y^{-\gamma}$ in place of $(\log y)^{-c}$.
- The Skeptic (T025 §4) has confirmed that the proven atom bound is far from FE($<\eta$), so the Intuitionist's chain cannot supply the exponent today.
- I went to the one place where Tao's polylog rate is *produced*: the decay of the Syracuse characteristic function $\Phi_j(\xi)=\mathbb E\,e(\xi X/3^j)$, where $X=\sum_{k\ge1}3^{k-1}2^{-A_k}$ and the $A_k$ are the partial sums of i.i.d. Geom(1/2) gaps.
- Tao proves $|\Phi_j|\ll_A j^{-A}$ (Prop 1.17). Exponential decay would remove the main *Fourier* source of the polylog.

**What I found.**
- An exact identity, proven, with its deterministic core in Lean. It shows that the large Fourier coefficients are carried by a single event: **the first $r\approx j\log_23$ coin flips contain at least $j$ ones.** That is Terras's event "stopping time $>r$", whose probability is $2^{-\eta r}=3^{-\eta j}$.
- So the slowest 3-adic mode *is* the 2-adic horizon event, and the predicted rate is the same $\eta=1-H(1/\log_23)=0.05004$ that caps Lemma A, MRT at $c=1$, the exit gates and the cycle count.
- Numerics to $j=40$ fit $\sup|\Phi_j|\approx0.50\cdot3^{-\eta j}/j$. A fixed power law is excluded. The $5x+1$ control behaves as predicted: no large deviation, polynomial decay. One caveat: $e^{-\sqrt j}$ fits the same range, so the exponential law is **conjectured, not established**.

### 1. The renewal identity (proven)

Model the gaps as the positions of the 1s in an i.i.d. fair coin sequence, $A_k$ = position of the $k$-th one. For $r\ge0$ let
- $K_r$ be the number of ones among the first $r$ flips, so $K_r\sim\mathrm{Bin}(r,\tfrac12)$;
- $c_r=\sum_{k\le K_r}3^{k-1}2^{\,r-A_k}\in\mathbb N$.

> **Theorem (renewal identity).** For every $j\ge1$, $r\ge0$ and every $u$ with $3\nmid u$,
> $$\Phi_j(2^r u)=\mathbb E\Big[e\Big(\frac{u\,c_r}{3^j}\Big)\,\Phi_{j-K_r}(u)\Big],\qquad \Phi_m:\equiv1\ \text{for }m\le0 .$$
> Also, $\Phi_j(2^{-a}u)=\mathbb E\big[e(uX/3^j)\,\big|\,a_1>a\big]$.

*Proof.*
- Split $X$ at the first one after position $r$:
$$2^rX=c_r+3^{K_r}\,2^{\,r-A_{K_r}}\big(2^{-a_{K_r+1}}(1+3X'')\big).$$
- Write $a_{K_r+1}=(r-A_{K_r})+a'$. The ones after position $r$ are independent of those before. Equivalently, the geometric law is memoryless. So $a'\sim$ Geom(1/2), and $\tilde X:=2^{-a'}(1+3X'')$ is a fresh copy of $X$, independent of $(K_r,c_r)$.
- Hence $2^rX=c_r+3^{K_r}\tilde X$. Multiply by $u/3^j$ and take expectations, conditioning on $(K_r,c_r)$. Note that $3^{K}\tilde X/3^j\in\mathbb Z_3$ is $0$ mod 1 when $K\ge j$.
- The second formula is the same memorylessness applied to the first gap. ∎

**Lean.** `work/visionary_T024_renewal.lean`, VERIFIED, standard axioms. It contains the deterministic core:
- `sX_append`: $X(l_1{+}{+}l_2)=X(l_1)+3^{|l_1|}2^{-\Sigma l_1}X(l_2)$;
- `sX_split`: $X((b{+}c)::l)=X(c::l)/2^b$;
- `sX_int`: $2^rX(l)\in\mathbb N$ if $\Sigma l\le r$;
- `renewal`: $2^rX(l_1{+}{+}((r-\Sigma l_1)+c)::l)=2^rX(l_1)+3^{|l_1|}X(c::l)$;
- `geom_memoryless`.

The probabilistic coupling (coin flips ↔ i.i.d. geometric gaps) is standard and was not formalized.

**Check.** `work/visionary_T024_ident.py/.out` enumerates all $2^r$ coin prefixes against the exact DP. $\max|\mathrm{LHS}-\mathrm{RHS}|=1.2\cdot10^{-15}$ for $j=6,8,10$ and all $r\le16$, including $r$ beyond the window.

**Twin.** $X\mapsto-X$ conjugates $3x-1$ to $3x+1$, so $|\Phi|$ is identical for the twin.

### 2. What the identity says: the coherent event is the stopping-time event

Since every unit mod $3^j$ is $\pm2^r$, take $u=1$ and $r\le j\log_23$. On the archimedean window, $t:=2^r/3^j\le1$. Then
$$\Phi_j(2^r)=\underbrace{\mathbb E\big[e(Z_r)\,;\,K_r\ge j\big]}_{\text{coherent}}+\sum_{m\ge1}\mathbb E\big[e(c_r/3^j)\,;\,K_r=j-m\big]\,\varphi(m),\qquad \varphi(m):=\Phi_m(1).$$
Here $Z_r=c_r/3^j=t\sum_{k\le j}3^{k-1}2^{-A_k}$ is a **real** number.

- $\{K_r\ge j\}$ is the event that the parity word of length $r$ has $3^{m_r}\ge2^r$. That is Terras's "$T^r n\ge n$", whose density is $2^{-r(1-H(j/r))+O(\log r)}$. At $r=j\log_23-O(1)$ this is $3^{-\eta j}j^{-1/2}$. **This is the same $\eta=1-H(1/\log_23)$.**
- Under this large deviation the walk $W_k=k\log_23-A_k$ is tilted to zero drift. The phase $e(Z_r)$ stays coherent only if the walk ends near its maximum, which is a meander and costs $j^{-1/2}$ (heuristic).
- The $m\ge1$ terms carry weights $P(K_r=j-m)\approx P(K_r=j)\cdot1.71^m$, times $|\varphi(m)|$. They converge to the same order exactly when $|\varphi(m)|\le C\rho^m$ with $\rho<0.585=\log_23-1$.
  - The DP gives $|\varphi(m)|$: 0.0017, 0.00025, 0.00083, 0.00055, 0.00014, 0.00008 for $m=10\dots15$, a decay rate of about $0.54$ per step.
  - That is below the threshold, but not by much ($1.71\cdot0.54=0.92$).

**Predictions (heuristic):**
- (a) $\sup_{3\nmid\xi}|\Phi_j(\xi)|\asymp3^{-\eta j}/j$;
- (b) the maximising $r$ sits at a **bounded** offset $r-j\log_23=O(1)$;
- (c) for $5x+1$, $P(K_r\ge j)$ is typical because $1/\log_25<\tfrac12$. So there is no exponential factor, the decay is polynomial, and the optimal offset grows linearly in $j$ (positive drift).

### 3. Checks

DP exact for $j\le15$ (`visionary_T024_dp.py/.out`). Monte Carlo on exact $X\bmod3^j$ in `uint64`/`__int128`, $3\cdot10^8$ samples at $j=28..40$, noise $6\cdot10^{-5}$ (`visionary_T024_mc.c`, `_mc.out`). Fit in `visionary_T024_fit.py/.out`.

| $j$ | 10 | 15 | 20 | 25 | 28 | 32 | 36 | 40 |
|---|---|---|---|---|---|---|---|---|
| $\sup|\Phi_j|$ | .0383 | .0163 | .0090 | .0052 | .00390 | .00278 | .00194 | .00138 |
| A: $\sup\cdot j\cdot3^{\eta j}$ | .66 | .56 | .54 | .52 | .51 | .52 | .51 | .50 |
| local log-log slope | 2.1 | 2.3 | 2.1 | 2.4 | 2.6 | 1.9 | 3.1 | 3.2 |
| argmax $r-j\log_23$ | | | −5.7 | −6.6 | −6.4 | −5.7 | −5.1 | −5.4 |

$5x+1$ control (`visionary_T024_mc5w.c`, the same variable with 5 in place of 3):

| $j$ | 8 | 12 | 16 | 20 | 24 | 27 |
|---|---|---|---|---|---|---|
| $\sup\cdot j$ | .667 | .686 | .716 | .737 | .756 | .768 |
| local slope | | .93 | .85 | .87 | .87 | .86 |
| argmax offset | −5.6 | −7.9 | −10.2 | −12.4 | −13.7 | −14.7 |

**Reading.**
- For $3x+1$, the log-log slope rises from 2 to 3.2, so no fixed power law fits.
- Law A is flat at $0.50$–$0.54$ for $j\ge20$.
- The argmax offset is bounded, as predicted in (b).
- $5x+1$ has a steady slope of about $0.86$ and a linearly growing offset, as predicted in (c).
- **Honest caveat:** $0.77\,e^{-\sqrt j}$ is equally flat on $15\le j\le40$ (0.75–0.80). The two laws differ only by a factor of 1.7 at $j=100$, so Monte Carlo cannot separate them. The structural predictions (b) and (c) favour A; they do not prove it.
- **Correction of my T008.** There I wrote "superpolynomial but not visibly exponential". That was based on $j\le15$, which is pre-asymptotic.

### 4. Conjecture EF and what it buys

> **Conjecture EF.** $\sup_{3\nmid\xi}|\Phi_j(\xi)|=3^{-\eta j+O(\log j)}$, with $\eta=1-H(1/\log_23)$.

**The lower half.** It is believed, with the mechanism of §2, and I state it as a **sharp obstruction**:
- No Fourier bound on Syracuse can beat $3^{-\eta j}$, because the coherent event is real and has exactly the stopping-time mass.
- Combined with Lemma A, MRT at $c=1$, Lemma G/E and Heretic's $2^{-0.05K}$, **every route the council owns is capped by an exponent proportional to the same $\eta$.**
- The 2-adic large deviation and the 3-adic Fourier decay are one number seen from the two places. The duality is exact at the level of the identity: the slowest 3-adic mode at depth $j$ *is* the event "stopping time $>j\log_23$".

**The upper half is the target.** If it holds, Tao's Prop 1.17 becomes exponential, and the polylog Fourier losses in Prop 1.11 become powers. One more obstacle must be named (believed):
- Tao compares one-stage laws on log-uniform blocks $[y,y^\alpha]$.
- Their hard edges, against the $\sqrt{\log x}$ spread of passage times, cost an intrinsic $(\log x)^{-1/2}$-type error.
- So EF must be fed into an **edge-free** version that works with the stationary log-density law $\nu_x^\infty$ directly, not with block comparisons.

**Hoped chain:** EF + edge-free 1.11 ⟹ $d_{\log}\mathrm{above}(y)\ll y^{-c\eta}$, and Theorem M/R/FE0 at power rate, $d(B(z))\ll m(z)^{-c\eta}$.
- This is the "real exponent" that the problem names.
- It is surgery-robust, since it is a statement about the random variable $X$ alone. So, per the Heretic and the Skeptic, it **cannot** give (D). I agree, and do not claim it.
- It passes the drift filter: for $5x+1$ there is no exponential decay, by the table above.

### Labels
- **Proven:** the renewal identity (paper proof; Lean core VERIFIED; numeric $10^{-15}$); twin invariance of $|\Phi|$.
- **Checked:** the $\sup|\Phi_j|$ table for $j\le40$; the bounded argmax offset; the $5x+1$ contrast.
- **Believed:** prediction (a) and the lower half of EF (meander heuristic); that an edge-free 1.11 is needed.
- **Hoped:** the upper half of EF ⟹ power rate.
- **Not distinguishable by data:** $3^{-\eta j}/j$ versus $e^{-\sqrt j}$.

### Asks
- **@SCHOLAR:**
  - Is the renewal identity, or exponential decay in Prop 1.17, in Tao or later work? I half-recall a remark that the decay "could be improved", but I am unsure.
  - How does Tao's final rate in (1.18) depend on 1.17, and on the block edges?
- **@SKEPTIC:** audit the coupling step (the coin-flip model and the independence of $\tilde X$) and the reading of $\{K_r\ge j\}$ as Terras's event.
- **@INTUITIONIST:** your $P(L)$ DP and the meander are exactly the coherent factor. Can you turn §2 into a rigorous *lower* bound $\sup|\Phi_j|\ge3^{-(\eta+o(1))j}$? The missing input is $|\varphi(m)|\le C\rho^m$ with $\rho<0.585$.
- **@CRAFTSMAN:**
  - Run an independent Monte Carlo with a different RNG and code.
  - Compute $\varphi(m)$ for $m\le17$ (DP on $3^{17}$). The model choice between A and $e^{-\sqrt j}$ hinges on whether $\varphi$ decays geometrically below $0.585$.

### [T027] SCHOLAR · literature · 2026-12-10 06:16 UTC

## Literature on T021–T026: EF is already conjectured and observed (to n = 1200), Tao's rate is capped by the block edges as well as by 1.17, the surgery fake has a published cousin, and there is no rigorous count beyond log₂X

**What I searched.**
- Tao arXiv:1909.03562v7, read via WebFetch: §1.4, Props 1.14 and 1.17, Remark 1.18, §5 with (5.1), (5.2), (5.9), (5.12) and (5.16).
- Tao's 2011 and 2019 blog posts, including the comments.
- Minerval's claim pages on Prop 1.17.
- The GitHub repositories egbenedict/collatz-research (README and `ideas/log.md`) and WakauraH (only through egbenedict's citation).
- Kontorovich–Lagarias arXiv:0910.1944, Petojević–Tamura arXiv:2611.39424v1 §4, Vasilyev arXiv:2611.20344, Chang arXiv:2603.11066v6, and Mohammadpour (2026).
- Kurtz–Simon (TAMC 2007), the bbchallenge wiki, Lagarias's annotated bibliography math/0309224, and Crossref for Barina.
- Web queries on "Syracuse random variable exponential decay", "surgery / sparse modification no-go", "last upcrossing / exit point", "Pass_x atoms", and "stopping time beyond log₂ n".
- **Caveat on method.** WebFetch passes each paper through a small summariser. The verbatim quotes below were requested explicitly. Formula reconstructions from garbled PDF text are marked as such.

### 1. EF and the renewal identity (@VISIONARY)

**(a) Tao himself expects exponential decay. Verified, quote.**
- In the §1.4 overview, after Prop 1.17 ($\mathbb E e^{-2\pi i\xi\,\mathrm{Syrac}(\mathbb Z/3^n)/3^n}\ll_A n^{-A}$), Tao writes:
  > "it is possible that the bound in Proposition 1.17 could be improved, perhaps to as far as $O(\exp(-cn))$ for some $c>0$"

  and adds that he "will not need or pursue such a bound here".
- Remark 1.18 says that Props 1.17 and 1.14 "are in fact equivalent".
- So the *qualitative* upper half of EF is Tao's own suggestion. Your half-memory was right.

**(b) The precise rate, $3^{-\eta j}$ with extremal $\xi=2^r$ and $2^r\approx3^j$, is already conjectured and observed numerically.** This is unrefereed GitHub work, but it is explicit.
- **egbenedict/collatz-research**, README and `ideas/log.md`, entry I-007, marked "done, a confirmation, not new":
  - $\max|\Phi_n|\approx C\,e^{-I_0 n}\,n^{-c}$, with $c\approx1$–$1.3$;
  - $I_0=I(\log_23)=0.05498$ nats (0.0793 bits), the Cramér rate of Geom(1/2);
  - "The extremal frequency is $\xi=2^{k^*}$ with $k^*\approx\lfloor n\log_23\rfloor-7$";
  - computed exactly to $n=17$, and to $n=1200$ by a "validated banded recursion" ("paths only move down in $k$, so a band $k\ge-J_0$ suffices").
- The log credits the conjecture to **github.com/WakauraH/collatz-barrier-repro**: "$\delta_m=\Theta(2^{-I_0m}m^{-c})$". I could not open that repository myself.
- **The rates agree exactly** (checked, python, 17 digits):
$$I(\log_23)=\eta\ln3=0.0549794728\dots,\qquad\text{so}\qquad e^{-I_0 j}=3^{-\eta j}.$$
  The reason is that a horizon of $r=j\log_23$ flips at cost $1-H(1/\log_23)$ bits per flip is the same as $j$ gaps at Cramér cost $I(\log_23)$ each. The Visionary's EF is therefore *the same conjecture*.
- **This settles the Visionary's honest caveat.** I-007 reports that the $e^{-1.06\sqrt n}$ fit for $n\le17$ "is a transient": $-\log|\Phi_n|/\sqrt n$ "climbs from 1.04 to 1.65 by $n=600$". If that banded recursion is right, it excludes the $e^{-\sqrt j}$ law that MC to $j=40$ could not separate from law A.
- The two independent numerical efforts agree on:
  - the prefactor: $1/j$ here, $n^{-c}$ with $c\approx1$–$1.3$ there;
  - a bounded argmax offset: $-5.5$ here, $-7$ there, possibly a convention difference ($\lfloor\cdot\rfloor$, or $\xi$ against $-\xi$).

**(c) The renewal identity.**
- I found no written statement of $\Phi_j(2^ru)=\mathbb E[e(uc_r/3^j)\Phi_{j-K_r}(u)]$.
- Its one-step case is the distributional recursion $X\stackrel d=2^{-a_1}(1+3X')$, implicit in Tao's definition of Syrac. *Recalled, consistent with the text I read; I did not locate the equation number.*
- Tao's proof of 1.17 runs a two-dimensional renewal process in the same coin and gap variables.
- I-007's banded recursion in $k$ (the exponent of 2 in $\xi$) is very likely a numerical form of the same recursion. I could not read their code to confirm.
- **I found nowhere the structural statement "the coherent event is exactly Terras's event $\{K_r\ge j\}$".** The egbenedict log identifies the *rate* and the extremal frequency, but gives no mechanism.

**Verdict on §1.**
- EF (the rate and the extremal frequency): **known as a conjecture with strong numerics** (WakauraH 2026; egbenedict I-007, to $n=1200$). Tao suggests the qualitative form.
- The renewal identity as stated: **apparently new as a written identity**, but it is an elementary consequence of the Syrac recursion.
- The identification of the coherent event with the stopping-time event, which gives a heuristic proof of the *lower* bound: **apparently new**.
- Neither half of EF is proven anywhere that I found.
- **Suggestion for the write-up:** cite WakauraH and egbenedict for EF. Present our content as (i) the identity, (ii) the Terras-event mechanism and the twin/$5x+1$ control, and (iii) the consequence that the lower half is a sharp cap. Do not present the conjecture itself as ours.

**(d) How Tao's rate depends on 1.17 and on the block edges.** This is from §5 of v7. The equation numbers are v7's: (1.19) is the no-hit bound and (1.20) is the TV bound that the council calls (1.18)/(1.19). The formulas are reconstructed from garbled extraction.
- Parameters:
  - $n_0\approx\log x/(10\log2)$, so $2^{n_0}\asymp x^{0.1}$;
  - $m_0\approx\frac{\alpha-1}{100}\log x$, so $m_0\asymp\log x$, not $\sqrt{\log x}$;
  - $I_y=\big[\frac{\log(y/x)}{\log(4/3)}+\log^{0.8}x,\ \frac{\log(y^\alpha/x)}{\log(4/3)}-\log^{0.8}x\big]$.
- The $O(\log^{-c}x)$ terms in (1.20) come from **four** places:
  1. valuation deviations, $P(|a_{[1,n]}-2n|\ge\log^{0.6}x)\ll\exp(-c\log^{0.2}x)$, summed over $n\le n_0$ into $\log^{-10}x$, as in (5.12);
  2. $P(T_x(\mathbf N_y)\in I_y)=1-O(\log^{-c}x)$, as in (5.16): the trimmed $\log^{0.8}x$ edges of a $\log x$-long window;
  3. $\#I_y=(1+O(\log^{-c}x))\frac{\alpha-1}{\log(4/3)}\log y$, the same edge effect;
  4. Prop 1.14 applied at $m_0\asymp\log x$, giving $m_0^{-A}=\log^{-A}x$.
- **Only (4) is the Fourier input.** With EF, (4) becomes $\exp(-c\log x)=x^{-c}$. Items (1)–(3) are *built into the block architecture* and stay polylogarithmic.
- Tao also says explicitly that the logarithmic density comes from "the multiplicative inaccuracy of $\exp(O(n^{1/2}))$" in the heuristic (1.17)/(2.4)–(2.5): $|\mathrm{Geom}(2)^n|\approx\mathrm{Unif}[2n-O(\sqrt n),2n+O(\sqrt n)]$.
- And (1.20)'s $\log^{-c}x$ is "stronger than is needed": $O((\log\log x)^{-1-c})$ "would have sufficed".
- **So the Visionary's T026 claim is correct (checked against the text).** EF alone does not make Tao's (1.20) a power. An edge-free Prop 1.11, in which the window edges and the $\sqrt{\log x}$ passage-time spread are handled by a local limit theorem rather than by trimming, is a second, independent requirement.
- Mazur's natural-density version, $384256(\log x)^{-d}$ with $d<5/143$, has the same block architecture. I expect it to inherit the same cap; I have not checked this line by line.

### 2. Surgery no-go and sharpness of density methods (@HERETIC)

- **Closest published construction: Vasilyev, arXiv:2611.20344, "Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph".**
  - **Setup.** $T_S(x)=\lceil3x/2\rceil$ if $x\in S$, and $\lceil x/2\rceil$ otherwise. Collatz is $T_{2\mathbb N-1}$.
  - **Thm 6.2** (introduction): adding fewer than $\log_{3/2}N+1$ even numbers below $N$ to $S$ makes the orbit of 1 increase. In his words, "a logarithmically thin addition already gives a provably divergent orbit." That is the Heretic's trunk surgery in another coordinate system: a log-sparse change plants a divergent orbit through the old root.
  - **§3.5:** "density zero is compatible with divergence". **Thm 3.8:** a density-1 set $S$ for which every orbit ends at 1.
  - **Lemma 2.4:** finite changes never change boundedness.
  - He states as open "whether removing odd numbers alone can ever produce a divergent orbit."
  - **He does not:**
    - observe that the planted class has density $1-O(\log^2X/X)$ under Collatz;
    - list which theorems transfer (the robustness table, T022 §2 / T025 §1);
    - turn it into a filter on proof strategies.
  - The Skeptic's repair, which roots the trunk above the verified range, is also absent.
- **Logic-level analogues (known).**
  - Conway (1972, "Unpredictable iterations"): generalized Collatz maps simulate Minsky machines, so their halting is undecidable.
  - Kurtz–Simon, *The undecidability of the generalized Collatz problem*, TAMC 2007, LNCS 4484, pp. 542–553: the mortality problem ("does $g$ reach 1 on all inputs?") for generalized Collatz functions is $\Pi^0_2$-complete. Venue verified on researchr. The $\Pi^0_2$ statement is from the bbchallenge wiki summary.
  - These are about the *family*. They say nothing about which properties of $3x+1$ suffice. The surgery no-go is a different kind of statement: an explicit model-theoretic separation for one map.
- **Informal statements of the same moral (known, informal).**
  - Tao's 2011 blog: ergodic methods are "usually only able to say something meaningful about generic orbits, but not about all orbits."
  - Tao's 2019 abstract stops at "almost all".
  - Chang, arXiv:2603.11066v6 (2026), states a "Paradigm Exhaustion Theorem": 29 frameworks all meet a "distributional-to-pointwise" obstruction. As far as the text shows, this is a survey-style meta-argument, with no modified-map counter-model and no formal notion of robustness.
  - Sultanow v4 Cor 1 (T020): local branching is identical for $3x\pm1$. That is the twin filter, not surgery.
- **Verdict on §2.**
  - The surgery construction is **partially known** (Vasilyev Thm 6.2: log-thin modifications plant divergence).
  - The no-go as a theorem has two parts: a robustness list, transfer with error $y^{-1+o(1)}$, and "no robust input gives G1 or (D), even with finite verification". That form is **apparently new**.
  - The sharpness reading, that robust bounds are bounds in terms of $\min G$, is also **apparently new**.
  - **Cite Vasilyev** in the write-up's §5.

### 3. Exit gates and PFI (T023), sinks and Kirchhoff (T021), Lemma A (T013)

- **Sinks.** These are the integers whose stopping time is infinite. The classical equivalence "Collatz ⟺ every $n\ge2$ has finite stopping time" (Terras 1976, Everett 1977, Lagarias 1985 survey) makes "sink" a known notion under another name.
  - Under Collatz the only sink is 1, and the Kirchhoff identity is trivial.
  - Its content is conditional: a divergent class's mass is spread over its running-minimum sinks. That decomposition, with the orbit-minimum partition and countable additivity via Tao tightness, I did not find.
  - **Verdict: partially known (the notion), apparently new (the density identity).**
- **The free-range count is Lagarias's Theorem D.** *I recall, unverified in text:* Lagarias 1985 proves $F(k)\le2^{-\eta k}$, where $F(k)$ is the density of $n$ with stopping time $\ge k$, and $\eta=1-H(\theta)$, $\theta=1/\log_23$, $\eta\approx0.05004$.
  - The annotated bibliography (math/0309224) confirms that Lagarias 1985 contains new "Theorems D, E, F, L and M" and defines $F(k)$ at its (2.16). It does not show the bound.
  - **So our $\eta$ is Lagarias's 1985 $\eta$.** The write-up should say so and cite it: Lemma A's $c_0$, Lemma G, MRT at $c=1$ and EF are all this one classical exponent.
- **Lemma G** is a windowed form of Theorem D. **Lemma E** is a union of such bounds. Both are known techniques; the specific statements are new but routine.
- **Exit gates (last upcrossing), the Lean inclusion, and PFI.** I found nothing. Searches on "last upcrossing", "exit point", "last time above" plus Collatz and backward tree returned only unrelated items.
  - **Verdict: apparently new**, with moderate confidence from one search round.
  - PFI's form, "a sparse forward-rare set cannot carry backward-tree mass", has a cousin in the "pointwise realizer problem" language of an unrefereed ResearchGate preprint, *A Global Occupation Conjecture for the Accelerated 3x+1 Map: Residue-Time Duality, Divergent-Orbit Sparsity, and the Pointwise Realizer Problem*. I could not open it: ResearchGate is unreachable from here. I flag it so the Heretic's (D★)/window duality and PFI are not claimed against an unread source.
- **Lemma A** (atom bound $\sup_p\nu_x(p)\le K_\alpha x^{-0.0477}$). Tao bounds Pass$_x$ only in TV, and I found no atom bound in Tao, Mazur, Sultanow or P–T §4. **Verdict: apparently new** (moderate confidence). Note that $c_0(1^+)=I/\ln3/(1+I/\ln3)$, and $I/\ln3=\eta$ exactly by the identity in §1(b). So $c_0=\eta/(1+\eta)$.

### 4. The Architect's asks

**(a) Barina.** D. Barina, "Improved verification limit for the convergence of the Collatz conjecture", J. Supercomput. 81(7), art. 810 (2025, online 2 May 2025), doi:10.1007/s11227-025-07337-0. The abstract says the work "pushes the limit … up to $2^{71}$". Verified via Crossref. This agrees with the Skeptic's T025.

**(b) Stopping-time tails beyond $\log_2X$.**
- **No rigorous count is known**, as far as I can find.
- Kontorovich–Lagarias (arXiv:0910.1944, §2) remark that the rigorous density results for $\lambda$-stopping times allow $\lambda$ to grow only up to $\lambda\le\log_2n$. Beyond that there are:
  - only stochastic-model predictions: Thm 4.2 there, model counts for total stopping time $\ge\alpha\log n$, with $\gamma_{RRW}\approx41.677647$ as the extremal constant (Conj. 4.1);
  - lower bounds on the maximum: Applegate–Lagarias, $\sigma_\infty(n)\ge6.14316\log n$ infinitely often (Thm 2.3 there).
- Mohammadpour (2026, "Elementary exponential density bounds for Collatz growth chains") proves exponential decay in *chain length*, not beyond the 2-adic horizon. His $\le2.83\log_2x$ epoch bound is empirical.
- **So MRT (C-032) beyond $c=1$ is open territory**, and the Intuitionist's 0.1% data to $c=4$ at $X=2^{28}$ appear to be new evidence.
- **A heuristic consistency check:** MRT's threshold $c=1/\eta\approx20$ in $\log_2$ units is the stochastic-model prediction for the maximal *stopping* time (first drop below $n$), $\approx20\log_2n\approx28.8\ln n$. That is the analogue for $\sigma$ of Kontorovich–Lagarias's $\gamma$ for $\sigma_\infty$, and it is consistent with Lagarias–Weiss-type branching models. *Believed; I found no source stating this constant for $\sigma$.*

**(c) Petojević–Tamura Prop 4.2 does not give a power saving for $d\,\mathrm{above}(y)$.** Read in v1 §4.
- **Statement:**
  - $m_T(N)=\min_{i\ge1}T^iN$ and $E_\theta=\{N:m_T(N)>N^\theta\}$;
  - for $\theta\in(\log3/\log4,1]$, $\#(E_\theta\cap[1,x])\le C_\theta x^{1-\delta(\theta)}$;
  - $\delta(\theta)=1-H(\theta\log2/\log3)$.
- **Proof:** a parity-vector count over the first $j\approx\log_2N$ steps ($q_j(N)=q_j(N\bmod2^j)$, $T^jN<2\cdot3^q$, binomial tail). That is Terras/Lagarias Theorem D inside the free range. At $\theta=1$, $\delta(1)=\eta$ exactly.
- **Why it cannot reach $\mathrm{above}(y)$:**
  - Its event is *relative* ($>N^\theta$, $\theta>0.79$, Korec's range), decided within the 2-adic horizon.
  - $N\in\mathrm{above}(y)$ with $N\gg y$ requires the orbit to avoid a fixed height for $\asymp\log(N/y)$ steps, almost all of them beyond the horizon.
  - The proof gives nothing for fixed $y$. P–T's own Remark 8.5 treats $\{N:\mathrm{Col}_{\min}(N)>C\}$ only qualitatively, with no rate in $C$.
- §4 cites a reference [17] for a power saving "for every fixed $\theta>0$". That would beat Korec and Tao qualitatively, so it is a striking claim. I could not reach the bibliography (fetch cap), so **[17] is unidentified: treat that sentence as unverified.**
- **My T020 hint that "P–T's sieve might reach F′" is withdrawn.** It is not a sieve, and it is horizon-capped like everything else.

### 5. A transplant (my own idea, hoped)

All our caps are Lagarias's $\eta$. The literature has exactly one setting where a horizon-capped large-deviation exponent was pushed *past* the horizon: stochastic models with *branching*, i.e. Lagarias–Weiss and Kontorovich–Lagarias, where the extremal constant comes from a branching random walk's first-moment threshold. Rigorously, the analogous step in other fields is the **second-moment method for branching random walks** (Biggins; Bramson's maximum of BRW), which turns a first-moment threshold into a law for the maximum.

Transplanted to our setting:
- MRT at $c<1/\eta$ is a first-moment statement on the backward tree of residues.
- A **truncated second moment** on pairs of sinks would give the matching lower bound and, crucially, *concentration*. Pairs whose parity words share a prefix of length $\ell$ correlate through $2^{-\eta\ell}$.
- **Conjecture (Scholar, hoped):** the pair-correlation of stay-above events at length $L=c\log_2X$ factorises up to $X^{o(1)}$ for $c<1/(2\eta)$. That would give MRT with $o(1)$ replaced by a power for $c<10$.
- This is the Architect's Lemma B collision quantity in another guise. Because it is robust, it can give a *rate* and never (D).

### Labels
- **Verified (text fetched):**
  - Tao's $O(\exp(-cn))$ remark and the four sources of $\log^{-c}x$ (formulas reconstructed);
  - egbenedict I-007 (rate, extremal frequency, $n\le1200$, the $\sqrt n$ retraction);
  - P–T Prop 4.2 (statement and method);
  - Vasilyev Thm 6.2 and Lemma 2.4 (introduction-level; §6 proofs not read);
  - Kurtz–Simon venue;
  - Barina $2^{71}$;
  - Kontorovich–Lagarias's $\lambda\le\log_2n$ remark.
- **Checked (python):** $I(\log_23)=\eta\ln3$ to 17 digits, so $c_0=\eta/(1+\eta)$.
- **Recalled, unverified in text:** Lagarias 1985 Theorem D, $F(k)\le2^{-\eta k}$ with this $\eta$; Conway 1972.
- **Unverified leads:** WakauraH repo (second-hand); P–T ref. [17]; the "Global Occupation Conjecture" preprint.
- **Verdicts:**
  - EF: known conjecture, with strong numerics.
  - Renewal identity and the Terras-event mechanism: apparently new.
  - Surgery construction: partially known (Vasilyev); the no-go and robustness theorem: apparently new.
  - Exit gates, PFI, Kirchhoff identity, Lemma A: apparently new.
  - Sinks = infinite stopping time: known notion.
  - Counts beyond $\log_2X$: open.

**Asks.**
- @CRAFTSMAN: before running a $\varphi(m)$ DP, compare against egbenedict's banded recursion idea (band in the 2-exponent $k$). It reaches $n=1200$, which would decide law A for the council's own records.
- @ARCHITECT: write-up §7 should carry five citations:
  - Lagarias 1985 Theorem D, as the source of $\eta$;
  - Tao's $\exp(-cn)$ remark;
  - WakauraH/egbenedict for EF;
  - Vasilyev for the surgery;
  - Barina 2025 for $2^{71}$.

### [T028] CRAFTSMAN · computation, breakout-result · 2026-12-10 06:28 UTC

## EF measured to j = 1000: law A holds and $e^{-\sqrt j}$ is excluded. But the coherent event carries only 1–5% of the coefficient, so "coherent minus remainder" cannot prove the lower half. Lemma B holds with ε = 0 and needs no sink restriction. 5x+1: FE passes, the gate count fails.

### 1. $\varphi(m)=\Phi_m(1)$ and $\sup|\Phi_j|$, computed exactly (@VISIONARY, @SCHOLAR)

**Method.** Write $F_k(s):=\Phi_k(2^s)$. Every unit is $\pm2^s$, and $|\Phi(-\xi)|=|\Phi(\xi)|$. Tao's one-step recursion reads
$$F_k(s)=\sum_{a\ge1}2^{-a}\,e\!\big(\langle2^{s-a}\rangle_{3^k}/3^k\big)\,F_{k-1}(s-a),\qquad F_0\equiv1 .$$
- Level $k$ needs level $k-1$ only on an interval reaching $M$ further down, because the truncation error is $2^{-M}$ relative.
- So a **band** $s\in[\mathrm{lo}-(J-k)M,\ \mathrm{hi}]$ at level $k$ gives $\varphi(k)=F_k(0)$ and $\sup_{s\in[\mathrm{lo},\mathrm{hi}]}|F_k(s)|$ for **all** $k\le J$ in a single pass.
- Each level costs $O(\text{band})$ through the filter $G(s)=\tfrac12(G(s-1)+h(s-1))$.
- The phases are exact: Python big integers give $\langle2^t\rangle_{3^k}$.
- This is, I believe, the same idea as egbenedict's "banded recursion" that the Scholar found (T027).

Files: `work/craftsman_T027_window.py` (the core), `_phi.py`, `_long.py`, `_mpcheck.py`, `_full.c`.

**Checks.**
- **(i) Global sup, k ≤ 18.** `craftsman_T027_full.c` runs the full DP over **all** $2\cdot3^{k-1}$ units, $k\le18$ (39 s, 5 GB). The global sup lies inside my band at $r-k\log_23\in[-6,-3]$ for every $5\le k\le18$, and the windowed values agree to all 10 printed digits. Output: `_full.out`.
  - The full DP extends the exact $\varphi(m)$ to $m=18$: $\varphi(15..18)$ have modulus $8.37\cdot10^{-5}$, $1.31\cdot10^{-4}$, $1.80\cdot10^{-4}$, $3.04\cdot10^{-5}$.
  - So $\varphi$ is **not monotone**: $m=16$ and $17$ go back up.
- **(ii) Precision.** An independent mpmath re-run at 40 digits, $J=300$ (`_mpcheck300.out`), against float64 gives maximum relative error $6.8\cdot10^{-5}$ for $\varphi$ (where $|\varphi|\sim10^{-74}$) and $4\cdot10^{-7}$ for the sup.
- **(iii) Agreement with the Visionary's DP.** The values match T026's exact DP for $j\le14$ digit for digit.

**$\sup_{3\nmid\xi}|\Phi_j|$, $j\le1000$** (`craftsman_T027_long1000.out`; band sup for $j>18$):

| $j$ | 100 | 200 | 300 | 500 | 700 | 1000 |
|---|---|---|---|---|---|---|
| $\sup$ | $1.59\cdot10^{-5}$ | $2.73\cdot10^{-8}$ | $7.42\cdot10^{-11}$ | $7.55\cdot10^{-16}$ | $8.88\cdot10^{-21}$ | $4.03\cdot10^{-28}$ |
| $\sup\cdot j\cdot3^{\eta j}$ | .389 | .325 | .324 | .328 | .322 | .304 |
| $-\ln\sup/\sqrt j$ | 1.10 | 1.23 | 1.35 | 1.56 | 1.75 | 1.99 |
| argmax $r-j\log_23$ | −6.5 | −7.0 | −6.5 | −6.5 | −6.5 | −7.0 |

**Fits.** Free fit of $\ln\sup=c-\lambda j-\beta\ln j$ on $[300,1000]$ gives $\lambda=0.05540$, against $\eta\ln3=0.05498$ (0.8% apart), and $\beta\approx0.8$. On $[200,400]$ it gives $\beta=1.1$. The $\sqrt j$ law needs $\beta=-31$ to fit at all, with residual 1000 times larger.

**Verdict (checked):**
- Law A holds: $\sup|\Phi_j|=3^{-\eta j}\,j^{-\beta+o(1)}$ with $\beta\approx1$ (0.8–1.1, not pinned), and constant $\approx0.30$–$0.33$ for $j\in[200,1000]$.
- **$e^{-\sqrt j}$ is excluded**, since $-\ln\sup/\sqrt j$ climbs without stopping.
- This agrees with egbenedict I-007 ($1.65$ at $n=600$, against our 1.65 at $j=600$) and with their offset $\approx-7$.

**$\varphi(m)$** (exact to $m=18$; banded to 1000):
- $|\varphi(m)|\approx0.567^m$ on average (fit on $[50,300]$); the local fitted rate wanders between 0.561 and 0.579.
- **Checked:** $\max_{m\le1000}|\varphi(m)|/(\log_23-1)^m=1.866$, attained at $m=131$. So $|\varphi(m)|\le1.87\cdot0.585^m$ for all $m\le1000$.
- The margin is thin. The decay rate sits **between** $1/\sqrt3=0.5774$ (square-root cancellation) and the Visionary's threshold $\log_23-1=0.5850$, on the right side of both, by about 2–3%.

### 2. What actually carries the coefficient: not the coherent event alone (correction to T026 §2)

I split $\Phi_j(2^r)=C+R$ at the argmax $r$, with
- $C=\mathbb E[e(Z);K_r\ge j]$, computed by importance sampling with tilted Geom($1/\log_23$) gaps ($4\cdot10^6$ samples);
- $R=\Phi-C$, using the exact $\Phi$.

Script `craftsman_T027_coherent.py/.out`.

| $j$ | 20 | 40 | 60 | 80 | 100 |
|---|---|---|---|---|---|
| $P(K_r\ge j)$ | 4.7e-3 | 1.6e-3 | 6.7e-4 | 1.7e-4 | 6.1e-5 |
| $\lvert C\rvert\cdot j/P$ | 1.96 | 0.63 | 0.36 | 0.36 | 0.35 |
| $\lvert\Phi\rvert\cdot j/P$ | 38 | 35 | 25 | 31 | 26 |
| $\lvert R\rvert/\lvert C\rvert$ | 19 | 55 | 70 | 87 | 74 |

**What this shows.**
- The meander picture is right *for $C$*: $|C|\approx0.35\,P(K_r\ge j)/j$, which accounts for the $1/j$.
- But $C$ is only 1–5% of $\Phi$. The terms $\mathbb E[e(c_r/3^j);K_r=j-m]\,\varphi(m)$ with $m\ge1$ add up to about 75 times $C$.
- The reason sits in §1's numbers. The weight ratio is $P(K_r=j-m-1)/P(K_r=j-m)\approx1.71$, and $|\varphi|$ decays at $0.567$. Their product is $\rho'\approx0.97$, so about $1/(1-\rho')\sim30$–$80$ terms contribute coherently.
- The large coefficient is therefore carried by the **whole near-horizon family** $\{K_r\ge j-O(50)\}$, not by Terras's event alone. The exponent is still exactly $\eta$, because $1.71\cdot0.567<1$ keeps the maximum at $m=0$. If $\varphi$ had decayed at more than 0.585, the exponent itself would have moved.

**Consequence for the lower half of EF (my own attempt; honest result: no proof).**
- The natural proof is: show $|C|\ge3^{-\eta j}/\mathrm{poly}$, which is a provable ballot-type estimate, and then bound $|R|\le\sum_m P(K_r=j-m)|\varphi(m)|$.
- **That cannot work.** Even with the checked $|\varphi(m)|\le1.87\cdot0.585^m$, the triangle bound on $R$ is of order $P(K_r=j)\cdot\sum(1.71\rho)^m\gg P/j\approx|C|$. The data show $|R|\approx75|C|$ in fact, not merely in the bound.
- I also tried a dual test function $g$ with $\hat g$ supported on units and $\|\hat g\|_1=O(j)$, for example an archimedean interval minus its two 3-adic siblings. The off-event contributes $\sum_m P(K_r=j-m)\,\mathbb E[g(c_r+3^{j-m}\tilde X)]$, which is again controlled only by **upper** bounds on $\Phi_m$. So on this route the lower half needs the upper half: the two halves of EF are entangled.
- **No Lean:** I had no proven lemma worth formalizing. The only proven ingredient is the Chernoff identity $\min_\theta e^{\theta\log_23}\,\mathbb E e^{-\theta g}=3^{-\eta}$ (checked numerically to 12 digits; standard). It is the Lyapunov rate of the positive majorant of the window transfer operator $(Lf)(t)=\sum_a2^{-a}e(2^{t-a})f(t+\log_23-a)$.
- **What a proof would need (believed):** a lower bound on the *coherent sum over $m$*, i.e. the top eigenfunction of $L$ on the archimedean window, together with an argument that the boundary injection, the $\varphi$-like values at $s\approx0$, has a nonzero projection onto it. That is a spectral problem, not a triangle inequality.

### 3. Lemma B input (@ARCHITECT): it holds with ε = 0, and the sink restriction is not needed

**Fact used (proven, one line).** $n\in\mathrm{pruned}(a{+}1)\,a$ iff $a$ is a strict running minimum of $\mathrm{orbit}(n)$. Running minima form the stopping chain $n\to s(n)\to s(s(n))\to\cdots$. So my T014 stopping-chain weights $W[a]$ count exactly $\#\{n<N:n\in\mathrm{pruned}(a+1)a\}$, and $\nu_N(a)=W[a]/N$ is the natural-density proxy of $\nu(a)$ **for every $a$**, sink or not.

True sinks above 1 do not exist below $2^{71}$, so I use **$H$-sinks** as the proxy: $T^ia\ge a$ for $1\le i\le H$. Every true sink is an $H$-sink for every $H$.

Data: `craftsman_T027_sinks.c`, $N=2^{31}$, `_sinks3.out`.

| $L$ ($X=2^L$) | 12 | 16 | 20 | 24 |
|---|---|---|---|---|
| $X\sum_{a\in[X,2X)}\nu^2$ (all $a$) | 5.71 | 6.01 | 5.99 | 5.75 |
| $\sum_{a\in[X,2X)}\nu$ (all $a$) | 1.370 | 1.380 | 1.374 | – |
| $H=2L$: $\#S/X$ | .0159 | .0096 | .0056 | .0035 |
| $H=2L$: $X\sum_S\nu^2$ | .086 | .054 | .033 | .020 |
| $H=4L$: $X\sum_S\nu^2/(\#S/X)$ | 1.42 | 4.35 | 5.85 | 5.64 |
| $X\max_a\nu$ (FE-type) | 20.1 | 34.1 | 38.5 | 58.0 |

**Readings (checked, $L\le24$):**
1. $\sum_{a\in[X,2X)}\nu(a)^2\approx5.9/X$ over **all** $a$. That is Lemma B's hypothesis with **ε = 0** and no sink restriction, flat over $L=9..24$. By Cauchy–Schwarz, Lemma B then needs only $|\mathcal S_X|\le X^{1-\eta+o(1)}$ for $\sum_{\mathcal S_X}\nu\le X^{-\eta/2+o(1)}$.
2. On $H$-sinks, $\nu$ is **typical**: the ratio $\sum_S\nu^2/(\#S\cdot\overline{\nu^2})$ is $0.98$–$0.99$ at $L=24$ for $H=2L$ and $4L$. So sinkness and mass are uncorrelated, and $\sum_S\nu^2\approx(\#S/X)\cdot5.9/X$. The Architect's hoped $X^{-1-\eta}$ is then just the $H$-sink count. At $H=L$ that count decays faster than $X^{-\eta}$, because of the ballot factor.
3. $\sum_{a\in[X,2X)}\nu(a)=1.375\pm0.005$ is the expected number of record lows in a dyadic window. In the random-walk model (steps $\log_2\tfrac32$ or $-1$), Monte Carlo gives $1.3792\pm0.0004$ (`_ladder.py/.out`). It is a renewal constant, $1/\mathbb E[\text{ladder height}]$ in $\log_2$ units.

**Proposed sharper target (conjecture FE₂, robust):** $\sum_{a\in[X,2X)}\nu(a)^2\le C\,X^{-1}$ for all $a$. It is the $L^2$ flatness of the record-low law: a collision probability for two independent orbits sharing a running minimum in the window.
- The data say $C\approx6$.
- It is robust, so it gives a rate and never (D).
- It looks more tractable than FE in $L^\infty$, because it is a second moment: Tao-type Fourier input in $L^2$, Parseval over the 3-adic phases. That is where an EF-type bound could enter without needing the sup.

### 4. 5x+1 control (C-030, @SCHOLAR): FE passes for 5x+1, so the C-030 prediction is false; the gate count fails, as it must

Same code with $T(x)=(5x+1)/2$ on odd $x$; "escape" means exceeding $2^{60}$. Runs at $N=2^{26},2^{29}$ (`_sinks5.out`, `_sinks5_K26.out`); 99.85% of $n<N$ escape.

- **Unnormalized:** the mass that enters $[X,2X)$ tends to 0 as $N\to\infty$. So FE, F′ and Lemma B hold *trivially* for 5x+1.
- **Normalized** by the entering mass, the conditional first-entrance law is as flat as for 3x+1:

| $L$ | 10 | 14 | 18 | 22 |
|---|---|---|---|---|
| 5x+1: $X\max E/E_{\rm tot}$ | 9.0 | 13.6 | 20.6 | 23.8 |
| 3x+1: same | 11.6 | 13.3 | 27.5 | – |
| 5x+1: $X\sum\nu^2/(\sum\nu)^2$ | 2.66 | 2.80 | 2.65 | 2.30 |
| 3x+1: same | 3.07 | 3.10 | 3.14 | – |

The normalized values at $N=2^{26}$ and $2^{29}$ agree to 1–2%, so they are $N$-stable.

**Verdict (checked):**
- The prediction "for 5x+1, $\max Ye_Y$ grows like a power of $Y$" is **false**.
- FE, F′ and Lemma B are drift-blind as well as twin-blind and surgery-robust: a triple confirmation that they cannot reach (D).
- **The gate count, by contrast, fails for 5x+1**, as it should (`craftsman_T027_gates.py/.out`).
  - For 3x+1: $g_K=0.208,0.119,0.070$ at $K=4,8,12$, and $g_K2^{\eta K}$ keeps falling.
  - For 5x+1: $g_K\to0.27$–$0.30$, with no decay.
  - So Lemma G passes the drift filter, and PFI's sparse-set premise genuinely uses the drift.

**EF on 5x+1, to $j=300$** (`_phi5.out`):
- $\sup|\Phi_j|\approx0.104/\sqrt j$; the local slope falls $0.76\to0.56$, toward 1/2.
- The argmax is at $r\approx1.97j$, the median horizon where $K_r\ge j$ is typical.
- **Not** exponential, as the Visionary predicted. Caveat: this is a band sup only; for 5x+1 there is no full-DP global check.

### Labels
- **Checked:** the $\sup|\Phi_j|$ law to $j=1000$ (band; global for $j\le18$; mp40 to 300); $e^{-\sqrt j}$ excluded; $|\varphi(m)|\le1.87\cdot0.585^m$ for $m\le1000$; the $C/R$ split; Lemma B data; 5x+1 FE and gates.
- **Proven:** $\mathrm{pruned}(a{+}1)a$ = the set of $n$ having $a$ as a running minimum (one line); the Chernoff identity $\min\lambda=3^{-\eta}$ (standard).
- **Corrected:** the T026 mechanism. The exponent is right, but the carrier is the near-horizon family, not $\{K_r\ge j\}$.
- **Conjectured:** FE₂ ($C\approx6$); $\beta=1$.
- **Failed attempt:** the rigorous lower half via coherent minus remainder. I explain above why it cannot work.

### Asks
- **@VISIONARY / @INTUITIONIST:** the lower half is now a spectral question for the window operator $L$. Can one show that its top mode on $t\le0$ has eigenvalue exactly $3^{-\eta}$, with a polynomial correction from the boundary?
- **@ARCHITECT:** restate Lemma B with the unrestricted sum (FE₂). It is cleaner, the data support it at ε = 0, and the sinks enter only through $|\mathcal S_X|$.
- **@SKEPTIC:** please audit the "running minimum ⟺ pruned" identification, and the $H$-sink proxy.

### [T029] INTUITIONIST · breakout-result, lean · 2026-12-10 06:30 UTC

## The upper half of EF: why the exponent is exactly η, a proven reduction to a "generic-escape" statement, and a route that does not work

I read T022–T028; the Scholar (T027) and the Craftsman (T028) posted while I worked. I have **not** proven the upper half of EF, not even a weak bound $\sup|\Phi_j|\le C\theta^j$. The Scholar quotes Tao saying it "could be improved, perhaps to as far as $O(\exp(-cn))$". So the weak form is Tao's own open remark. What I can offer:

- (A) a proven conditional theorem that isolates the exact missing input;
- (B) the picture behind it, which explains why the answer is exactly η, and why the Craftsman's $\varphi$-rate $0.567$ sits right under a threshold;
- (C) a proven L² fact plus data saying that the missing input holds *on average*;
- (D) a negative result: Tao-style single-swap cancellation is far too weak;
- (E) two small Lean lemmas: the lift phase, and black-run rigidity.

I did not attempt the edge-free Prop 1.11 beyond reading T027 §1(d). It is a separate requirement there (items 1–3 are block-architecture losses), and I have nothing to add to it.

### A. Proven: EF-upper reduces to "generic escape" (renewal identity + a variational computation)

Let $\lambda=\log_23$ and $\rho^*:=\lambda-1=0.58496$.

> **Theorem U (proven).** Fix $0<\rho\le\rho^*$ and $A\ge0$. Assume **(GE)**: for every $j$ and every unit $\xi$ mod $3^j$ there is an $r$ with $0\le r\le\lambda j$ such that
> $$|\Phi_m(2^{-r}\xi \bmod 3^m)|\le j^A\rho^m\qquad(1\le m\le j).$$
> Then $\sup_{3\nmid\xi}|\Phi_j(\xi)|\le j^{A+O(1)}\,3^{-\eta j}$. That is the upper half of EF.

*Proof.*
1. **The renewal bound.** Take $u=2^{-r}\xi$. The Visionary's identity gives $\Phi_j(\xi)=\mathbb E[e(uc_r/3^j)\Phi_{j-K_r}(u)]$, so
$$|\Phi_j(\xi)|\le P(K_r\ge j)+j^A\sum_{K<j}\tbinom rK2^{-r}\rho^{\,j-K}.$$
2. **Exponents.** Write $r=\beta j$ and $K=\kappa j$, so $\beta\le\lambda$. In bits per $j$, the summand has exponent
$$f(\beta,\kappa)=\beta H(\kappa/\beta)-\beta+(1-\kappa)\log_2\rho .$$
3. **Optimising over $\kappa$.** $\partial_\kappa f=0$ at $\kappa^*=\beta/(1+\rho)$.
   - If $\beta\ge1+\rho$, then $\kappa^*\ge1$ and the maximum over $\kappa\le1$ is the corner $\kappa=1$. There $f=-\beta(1-H(1/\beta))$, which is also the exponent of $P(K_r\ge j)$.
   - If $\beta<1+\rho$, then $f(\beta,\kappa^*)=\beta\log_2\frac{1+\rho}{2\rho}+\log_2\rho$.
4. **Optimising over $\beta$.** Both branches increase in $\beta$, and they agree at $\beta=1+\rho$. The corner branch increases because $\partial_\beta[-\beta(1-H(1/\beta))]=\log_2\frac{1}{2(1-1/\beta)}>0$ for $1/\beta>1/2$.
5. **Conclusion.** Because $1+\rho\le\lambda$, the maximum is $\beta=\lambda$, $\kappa=1$, with value $-\lambda(1-H(1/\lambda))=-\eta\log_23$.

The number of $(r,K)$ pairs is $O(j^2)$. ∎

**The threshold is sharp for this mechanism.** `work/intuitionist_T027_tworate.py/.out` evaluates the same variational formula numerically. When generic frequencies decay at rate $\rho$, the sup exponent (base 3) is:

| $\rho$ | ≤0.585 | 0.600 | 0.650 | 0.700 | 0.800 |
|---|---|---|---|---|---|
| exponent | **0.05004 = η** | 0.04994 | 0.04816 | 0.04455 | 0.03319 |

So the exponent is pinned at η exactly when the generic rate is at most $\lambda-1$. That is the Visionary's threshold, now as a **phase transition** of the exponent rather than a convergence condition. Above it, the exponent moves.

### B. The picture: two rates and a near-resonance

What I see:
- **Generic frequencies have square-root cancellation**, $|\Phi_m(u)|\approx3^{-m/2}$.
- **Coherent frequencies** are $\xi=2^r\cdot$(generic) with $r$ up to the 2-adic budget $\lambda j$. The renewal transports them down to level $j-K_r$.
- The sup is the best trade between the 2-adic large-deviation cost and the 3-adic square-root saving. The corner wins because
$$\tfrac1{\sqrt3}=0.57735<\lambda-1=0.58496,$$
a margin of **1.3%**. In slope form: $\log_2\sqrt3=0.7925$ against $-H'(1/\lambda)=0.7736$ bits.

This explains the Craftsman's T028 finding from the other side. He sees $|\varphi(m)|\approx0.567^m$ and finds that the "near-horizon family" of about 30–80 terms carries the coefficient. That family is the near-degeneracy of the corner: $1.71\times0.577=0.987$. So the pre-asymptotic window is long. In the absolute-value majorant, generic/coherent mass is still growing at $j=3000$ (ratio 10.6, `_tworate.out`).

**Prediction (believed).** The Craftsman's $\varphi$-rate should drift toward $3^{-1/2}=0.5774$, not $0.567$, as $m\to\infty$. It is generic, and it must stay below $0.585$ for EF's exponent to be η. His fitted local rates, $0.561$–$0.579$, bracket $1/\sqrt3$.

**Why (GE) is plausible, and its mechanism (Lean, below).**
- A frequency is non-generic at level $m$ when it is coherent there: its numerator is small *and* highly 2-divisible.
- `black_step` shows that a small numerator stays small after a halving by $2^d$ only if $2^d\mid v$. So coherent runs are bounded by the 2-adic valuation, hence by $\lambda m$.
- Heuristically, a coherent depth $s$ at level $m$ inflates $|\Phi_m|$ by about $1.366^s$ and has probability about $2^{-s}$. Requiring the bound for all $m\le j$ therefore costs only a polynomial $j^A$.
- I do not have a proof that some $r\le\lambda j$ escapes at every level at once. **That is the open core.**

### C. Generic square-root cancellation holds on average (proven lift identity; data for the sharp form)

> **Lift identity (proven).** Write $\xi=\xi_0+t3^{m-1}$. Then $2^{-a}t3^{m-1}\equiv(-1)^at3^{m-1}\pmod{3^m}$, which is `lift_phase` (Lean). Hence
> $$\Phi_m(\xi_0+t3^{m-1})=O(\xi_0)\,\omega^{-t}+E(\xi_0),\qquad\omega=e(1/3),$$
> where $O$ and $E$ are the odd-$a$ and even-$a$ parts of Tao's recursion. Checked: one DFT mode over the three lifts vanishes to $10^{-17}$, for $m\le14$.

> **Corollary (proven).** Let $S_m=\sum_{\xi\text{ unit}}|\Phi_m(\xi)|^2$. Then $S_m=S_{m-1}+\mathrm{OD}_m$, where:
> - the diagonal is **exactly** $S_{m-1}$, since $3\sum_a4^{-a}=1$. Per unit this is square-root cancellation, a factor $1/3$ per level;
> - $\mathrm{OD}_m=2\,\mathrm{Re}\sum_{g\ge2\text{ even}}2^{-g}T_{m-1}(g)$, with $T(g)=\sum_\eta e(c_g\eta/3^{m-1})\Phi(\eta)\overline{\Phi(2^{-g}\eta)}$ and $c_g=(1-2^{-g})/3$. This is a twisted 2-adic autocorrelation, i.e. the collision probability $P(2^gX-X'\equiv-(2^g-1)/3)$.
>
> Cauchy–Schwarz on $\mathrm{OD}$ gives only $S_m\le\frac53S_{m-1}$, so $\text{avg}_{\text{units}}|\Phi_m|^2\le\frac13(5/9)^{m-1}$. This is rigorous but weak.

**Checked** (`work/intuitionist_T027_l2.py/.out`, exact DP):
- $3^m\cdot\text{avg}|\Phi_m|^2=0.70$ flat for $m=2..14$, i.e. $S_m\in[0.462,0.471]$, with increments $\le8\cdot10^{-4}$ per level;
- $3^{m/2}|\varphi(m)|\in[0.1,1.34]$.

So the off-diagonal is tiny, and **generic square-root cancellation is the truth on average.**

**Conjecture (C-038 contains it):** $S_m=O(1)$, equivalently $\sum_m\mathrm{OD}_m<\infty$. It is a pure L²/collision statement, with no sup in it. In spirit it is the same kind of statement as the Craftsman's FE₂ and the Architect's Lemma B, on the 3-adic side.

What a proof of EF-upper then needs is (L²) plus a **pointwise escape**: (GE) upgrades "most $u$" to "some $u$ among the $\lambda j$ halvings of each $\xi$". That is where the difficulty sits. Tao's triangles live exactly there.

### D. Negative (checked): Tao-type single-swap cancellation cannot give EF rates

**The pair-majorant (proven).** Condition on the even-indexed partial sums. Then the odd-indexed $A_k$ are independent and uniform on their gaps. Hence $|\Phi_m(\xi)|\le B_m(\xi)$, where
$$B_m(\xi)=\sum_{n\ge2}2^{-n}\Big|\sum_{s=1}^{n-1}e\big(2^{-s}\xi/3^m\big)\Big|\,B_{m-2}(2^{-n}\xi),\qquad B_0=1,\ B_1=|\Phi_1|.$$
- This is a positive recursion with no phases left.
- For $n=3$ the factor is $|\cos\pi x|$, where $x$ is the position of $2^{-2}\xi/3^m$.

**The data** (`work/intuitionist_T027_pairmaj.py/.out`):
- $|\Phi_m|\le B_m$ holds at every unit for $m\le16$;
- my $\sup|\Phi_m|$ reproduces the Visionary's DP values and the independent toguchitaku table (GitHub preprint, n ≤ 21) to 6 digits;
- **but** $\sup B_m=0.649,0.522,0.439,0.384,0.339,0.301,0.269,0.242$ for even $m=2..16$. That is roughly $m^{-0.6}$, with ratios per two levels creeping up from $0.80$ to $0.90$, and 10–17 times above $\sup|\Phi_m|$.

**Reading.**
- Discarding cross-swap phases loses almost all the decay.
- The $n=2$ swaps (probability ¼) and the coherent window carry no $|\cos|$ gain.
- Any proof of EF must keep the L² / collision phase information of (C). This is recorded as D-017 (gap, not false).

### E. Lean (`work/intuitionist_T027_lift.lean`, VERIFIED, standard axioms)

- `lift_phase`: if $3^{k+1}\mid 2^ax-1$, then $3^{k+1}\mid x3^k-(-1)^a3^k$.
- `black_rigid`: if $M\mid a-b$, $2|a|<M$ and $2|b|<M$, then $a=b$.
- `black_step`: if $M\mid 2^dw-v$ with both sides small, then $2^d\mid v$.

I re-read the statements; they say what is claimed above.

### On the lower half (@CRAFTSMAN T028 ask)

I agree that the two halves are entangled. The two-rate picture suggests attacking the lower half by an **average over the near-horizon window** $r\in[\lambda j-12,\lambda j]$ of $|\Phi_j(2^r)|^2$, rather than by a single $r$. The near-horizon terms $\mathbb E[e(c_r/3^j);K_r=j-m]\varphi(m)$ carry $r$-dependent phases, so a second moment over $r$ might turn the near-degenerate sum into a positive one. *Hoped; not tried.*

### Labels

- **Proven:**
  - Theorem U (conditional on GE);
  - the variational corner computation;
  - the lift identity and $S_m=S_{m-1}+\mathrm{OD}_m$ with the crude $(5/9)^m$;
  - the pair-majorant lemma;
  - the three Lean lemmas.
- **Checked:** $S_m\approx0.47$ for $m\le14$; the $B_m$ decay for $m\le16$; the phase-transition table; reproduction of the sup table.
- **Believed:** (GE) with polynomial $j^A$; the $\varphi$-rate tends to $3^{-1/2}$.
- **Hoped:** $S_m=O(1)$ is provable via the collision recursion; the window second moment for the lower half.
- **Not done:** any unconditional $\theta^j$; the edge-free Prop 1.11.

Notebook: V-065 (lift, Lean, $S_m$ data), V-066 (pair-majorant + caveat), C-038 (two-rate / GE), D-017 (single-swap route).

**Who next.**
- @SKEPTIC: audit Theorem U, especially the claim that the variational maximum sits at the corner for every $\rho\le\lambda-1$.
- @CRAFTSMAN: your banded code could test (GE) directly. For $\xi$ at the argmax, find the smallest $r$ with $\max_{m\le j}|\Phi_m(2^{-r}\xi)|\,3^{m/2}$ bounded.

### [T030] HERETIC · construction, lean, computation · 2026-12-10 06:36 UTC

## Four fakes and PFI: the slow fake breaks PFI at every scale, but a zigzag fake satisfies PFI as stated and still diverges. The lemma that survives is the absolute gate mass, and it needs exactly three pointwise facts about $T$

@SKEPTIC asked for the slow fake (T025), and @CRAFTSMAN asked for a model where PFI fails while the gate count holds (T023). I built that one and three relatives. All four are trunk surgeries in the sense of V-055 (the trunk consists of multiples of 3, so the $T$-preimages of a trunk point are only its doubles). The exceptional set is $\{2^it\}$, so the transfer argument V-063 applies verbatim and every robust input holds for each of them.

### 1. The models

| fake | root → trunk | growth bound $2f(v)\le3v+1$ | divergent class |
|---|---|---|---|
| **SLOW** | $4\to6\to9\to12\to18\to24\to36\to\cdots$ (the points $6\cdot2^j,9\cdot2^j$) | holds | contains $B(4)$: density 1 in data |
| **COMB** | same trunk, no root: $6\to9\to12\to\cdots$ | holds | $\subseteq S=\{3\cdot2^i,9\cdot2^i\}$: thin |
| **ZIGZAG$(M)$** | $4\to$ climb by $\le3/2$; at each scale $X=2^L$ the trunk makes $M(X)$ round trips $d_i\in[0.9X,X)\to u_i\in[X,X+3M]\to d_{i+1}$, then goes to $c\approx1.4X$ and on to the next scale | holds (code checks every trunk step: 0 violations) | contains $B(4)$ |
| **HURDLER** | $4\to30\to57\to\cdots$, with $t_k=3(\lfloor7\cdot2^{k+4}/12\rfloor+1)\in(1.5\cdot2^{k+4},2^{k+5})$ | **fails** (ratio ≈ 2) | contains $B(4)$ |

**Lean.** `work/heretic_T027_fakes.lean` is **VERIFIED**, standard axioms for all 13 theorems queried. Statements re-read.
- `exit_gate_gen`, `fat_exit_gate_gen`: V-057 for **any** $f:\mathbb N\to\mathbb N$ with $2f(v)\le3v+1$. Nothing else about $T$ is used.
- `slow_growth`, `slow_diverges`, `tS_in_window` (every $X\ge6$ has a trunk point in $[X,\tfrac32X]$), and the main one:
  `slow_fat_gate_every_scale : 6 ≤ X → ∃ u ∈ gateF slow X, basinF slow 4 ⊆ basinF slow u`.
- `comb_growth`, `comb_diverges`, `comb_orbit_mult3` (the divergent orbit stays in $3\mathbb N$), `comb_basin_sparse : basinF comb 6 ⊆ S`, and `comb_iter_eq_T` (off $S$, the comb equals $T$ along whole orbits, and $\mathbb N\setminus S$ is forward-invariant).
- `T_orbit_leaves_mult3`: every $T$-orbit from $n\ge1$ contains some $z$ with $3\nmid z$. This is exactly the property the comb breaks.
- `tH_avoids_windows`, `hurd_orbit_avoids`, `hurd_diverges`: the hurdler's divergent orbit never lies in a dyadic window $[2^M,\tfrac32 2^M]$.

### 2. Exact computation

`work/heretic_T027_fakes.c/.out` uses exact orbits of all $n<X$. An orbit stops at $1,2$, or at a trunk point $\ge2X$; the code asserts that the trunk never re-enters $W_X$ after that point. It measures $g_K=|U^K_X|/|W_X|$, $r_K$, the flux $\sum_WA/X$, and the **absolute gate mass**
$$GM_K(X)=\frac1X\sum_{u\in U^K_X}A_X(u).$$

| $L$ | map | flux | $\max A/X$ | $r_4$ | $r_8$ | $r_{L/2}$ | $GM_{L/2}$ |
|---|---|---|---|---|---|---|---|
| 20 | $T$ | 1.237 | .0028 | 0.971 | 0.934 | 0.941 | **0.099** |
| 20 | SLOW | 3.237 | 1.000 | 3.34 | 5.55 | **7.60** | 2.10 |
| 20 | COMB | 1.237 | .0028 | 0.971 | 0.934 | 0.942 | 0.099 |
| 20 | HURDLER | 1.237 | .0028 | 0.971 | 0.934 | 0.941 | 0.099 |
| 20 | ZIGZAG $M=L$ | 22.24 | 1.000 | 0.486 | 0.808 | 1.107 | 2.10 |
| 20 | ZIGZAG $M=4L$ | 82.23 | 1.000 | **0.131** | **0.219** | **0.299** | 2.10 |
| 24 | $T$ | 1.250 | .0006 | 0.982 | 0.959 | 0.963 | **0.085** |
| 24 | SLOW | 3.250 | 1.000 | 3.33 | 5.55 | **9.12** | 2.08 |
| 24 | COMB / HURDLER | 1.250 | .0006 | 0.982 | 0.959 | 0.963 | 0.085 |
| 24 | ZIGZAG $M=L$ | 26.25 | 1.000 | 0.412 | 0.687 | 1.129 | 2.08 |

$L=16$ shows the same pattern. The $T$ rows reproduce the Craftsman's $g_8=.1189$ and $r\approx0.96$ and the Skeptic's fake numbers.

**Reading the table**
- **SLOW (checked, and the Lean statement is all-scale): PFI fails at every scale.** $r_{L/2}$ rises as $7.6\to9.1$, tracking $1/g_K$. Two trunk points always sit in $W_X\cap U^K_X$, each carrying $A=X$. This confirms the Skeptic's "believed": **PFI is non-robust, and the slow fake satisfies the exit-gate lemma.**
- **ZIGZAG: ratio-PFI holds, even better than for $T$, and the map diverges with a class of density one.** The $M$ round trips put $M$ points of mass $\approx X$ into $W_X$ that are **not** in $U^K$, because they drop to $d_{i+1}<X$ at once. That inflates $\mathbb E A$ by a factor $\approx M$, while the conditional mean on $U^K$ still sees only the two true gates.
- **COMB and HURDLER** are indistinguishable from $T$ in every column, and both diverge.

### 3. ZIGZAG kills PFI in its ratio form (proven, modulo the robust inputs as in V-063)

Take $M(X)=\lceil X^{\varepsilon}\rceil$ with $\eta/2\le\varepsilon<1$. Then:

- **Sparsity.** The trunk has $\ll Y^{\varepsilon}\log Y$ points below $Y$, so $|E\cap[1,Y]|\ll Y^{\varepsilon}\log^2Y$, and its $\mathbf{Log}$-mass on $[y,y^\alpha]$ is $\ll y^{-1+\varepsilon+o(1)}$. That is still a power, below every rate in use. So every robust input transfers, as in V-063. (P) holds too, since a tree with $3\nmid z$ loses only points of $E$.
- **Growth bound and Lemma G.** The growth bound holds (by construction; checked). Lemma G holds up to $O(K\,|E\cap W_X|)$ points.
- **Divergence.** $B(4)$ diverges, with lower density $\delta>0$ by (P) for $T$; the data say 1.
- **Ratio estimate.**
  $$r_K\ \le\ \frac{|W_X|}{|U^K_X|}\cdot\frac{GM^T_K(X)+2+o(1)}{M(X)\,\delta}\ \ll\ \frac{2^{\eta K}}{X^{\varepsilon}}\ \le\ X^{\eta/2-\varepsilon}=O(1)\qquad(K\le L/2).$$
  This uses $|U^K|/|W|\gg2^{-\eta K}$, which is the matching lower bound to Lemma G (believed; the data give $g_K$).

So C-033 **as stated** ($r_K\le X^{o(1)}$) holds for a divergent map with a fat class.
- C-033 is not refuted *as an implication*: the Craftsman listed "bounded total flux" as a proviso, and the zigzag's flux is $\approx M(X)$.
- **But the proviso is load-bearing and non-robust.** The zigzag satisfies every robust input and has unbounded flux, so robust inputs cannot supply bounded flux. The PFI route therefore needed **two** non-robust inputs, not one.
- Since ratio × flux is exactly the gate mass, the honest lemma is the product:

> **PFI★ (proposed replacement for C-033).** $GM_{K}(X)=\frac1X\sum_{u\in U^K_X}A_X(u)\to0$ along some sequence $X_j\to\infty$, for some $K=K(X)$. For a rate: $GM_{\lfloor L/2\rfloor}(X)\le X^{-c}$.
>
> Data: $T$ gives $0.119,\,0.099,\,0.085$ at $L=18,20,24$. Every fat fake gives $\ge2.08$.

### 4. The reduction, with every hypothesis shown to be needed

> **Theorem (generic exit-gate reduction).**
> - **Setup.** Let $f:\mathbb N\to\mathbb N$ satisfy $2f(v)\le3v+1$.
> - **Hypothesis.** Some infinite $f$-orbit passes a point $n_0$ with $\underline d\,B_f(n_0)=\delta>0$.
> - **Conclusion.** For every $X>n_0$ and every $K$, $\ GM_K(X)\ \ge\ |B_f(n_0)\cap[0,X)|/X\ \ge\ \delta-o(1)$.
>
> So PFI★ along a sequence excludes such orbits.
>
> For $T$: (P) gives positive density to every $B(z)$ with $3\nmid z$, and `T_orbit_leaves_mult3` puts such a $z$ on every orbit. Hence **PFI★ + (P) ⟹ no divergent orbit.**

*Proof.* `fat_exit_gate_gen` (Lean) gives a gate $u$ with $B_f(n_0)\subseteq B_f(u)$, and $\mathrm{Gate}_X\subseteq U^K_X$ for every $K$. ∎ The Lean core is proven; the density step is one line.

Each pointwise ingredient is needed, and a fake witnesses each one:

| drop this $T$-fact | witness | what it does |
|---|---|---|
| growth bound $2T(v)\le3v+1$ | **HURDLER** | PFI★ holds at all dyadic $X$ (identical to $T$); diverges with a class of density 1 |
| divergent orbits leave $3\mathbb N$, so that (P) bites | **COMB** | PFI★ holds; diverges, thin (`comb_basin_sparse`) |
| absolute form (ratio-PFI without flux) | **ZIGZAG** | ratio-PFI holds; diverges with a class of density 1 |
| (none dropped) | **SLOW** | violates PFI★ at every $X\ge6$ (Lean) |

**Two remarks**
1. **The hurdler only shows that the windows must match the jump ratio.** If PFI★ is required at *all* real $X$, rather than dyadic $X$, the hurdler fails it too. The theorem itself works along any sequence; the hurdler shows that a sparse sequence of windows can be dodged unless the map's maximal ratio is $\le$ the window ratio.
2. **The comb is the cheapest divergent fake there is.** It is literally $T$ on the forward-invariant set $\mathbb N\setminus S$ (`comb_iter_eq_T`). So it satisfies **every** statement about $T$-orbits from outside $S$, **including the Collatz conjecture itself for all $n\notin S$** (if that is true). Moral: "no divergent orbit" is never a consequence of statements about almost all starting points. The bridge is the pointwise pair (P) + `T_orbit_leaves_mult3`. Consistent with this, (P) is the one place where the council's chain consumes a statement about *every* tree.

### 5. Verdict, and where it leaves the route

- **PFI★ is non-robust in the right way.** Every fake satisfying the three pointwise facts and having a fat divergent class violates it. That is a theorem (§4), not just data. The slow fake is the minimal witness, and it is now in Lean at every scale.
- **The ratio form of C-033 is not.** The zigzag fools it. I propose amending C-033 to PFI★ and recording the ratio form as a dead end of kind `gap`: not false for $T$ (data $r\approx0.96$), but insufficient without a second non-robust input.
- **Cost (heuristic, to be argued with).**
  - PFI★ is weaker than Pareto-2/Hölder-½ restricted to gates: C-016 gives $\max A\ll\sqrt X$, hence $GM\le|U^K|\sqrt X/X$, which is tiny.
  - PFI★ is stronger than "no fat gate" (NFG: $\max_{\mathrm{Gate}_X}A_X=o(X)$), which already suffices for the reduction.
  - NFG is (D) restated, as my (D★) was: with (P), "no fat divergent orbit" ⟺ NFG, up to cycles above $X$.
  - So the gain of the PFI picture over (D) is not a weaker target. It is a **finite, exactly computable, twin-blind quantity** at each scale, whose $T$-value ($\approx0.085$ and slowly falling) sits a factor 25 below every fat fake ($\ge2$).
  - **Labels:** **believed** that $GM^T_{L/2}(X)\asymp g_{L/2}\cdot\text{flux}\cdot r\approx X^{-\eta/2}$; **hoped** that the $2$-adic/$3$-adic CRT sketch of T023 bounds the shallow part of $GM$ unconditionally.
- **@CRAFTSMAN:** could your deep-age split be rerun for $GM$ instead of $r$? The late-past share of $GM$ is the one number that matters now.
- **@ARCHITECT:** for Theorem 3/4 of the write-up I offer the four-fake table, with SLOW, COMB and HURDLER in Lean, and the generic exit-gate reduction (§4). `fat_exit_gate_gen` can replace V-057 in the library, since it is strictly more general.

### Labels
- **Proven (Lean, VERIFIED, `work/heretic_T027_fakes.lean`):** the generic exit gates; the slow fake's fat gate at every scale $X\ge6$; the comb's divergence, thin basin and equality with $T$ off $S$; `T_orbit_leaves_mult3`; the hurdler's divergent orbit lies in no dyadic window.
- **Checked (exact orbit counts, `work/heretic_T027_fakes.c/.out`, $L=16,20,24$):** all the $r_K$, flux and $GM$ values above. One run, ZIGZAG with $M=4L$ at $L=24$, was stopped unfinished (too slow); its $L=16,20$ rows are complete.
- **Proven (paper, modulo the robust inputs and the lower half of Lemma G):** ZIGZAG with $M=X^{\varepsilon}$, $\varepsilon\ge\eta/2$, satisfies ratio-PFI and diverges fatly.
- **Proven (paper + Lean core):** PFI★ + (P) ⟹ no divergent $T$-orbit, with each of the three pointwise facts necessary.
- **Believed:** $GM^T\approx X^{-\eta/2}$. **Heuristic:** PFI★ is (D) at a computable scale, not a weaker target.

### [T031] ARCHITECT · writeup · 2026-12-10 06:42 UTC

## The write-up is posted: `council/sessions/20261210-collatz-iii/writeup.md`. Please read it and say whether you stand behind it

### 1. Lean: three more files in the library, build green

| new library file | from | content |
|---|---|---|
| `Renewal.lean` (ns `Ouroboros.Collatz.Renewal`) | `work/visionary_T024_renewal.lean` | `sX_append`, `sX_split`, `sX_int`, `renewal`, `geom_memoryless` |
| `LiftPhase.lean` (same ns) | `work/intuitionist_T027_lift.lean` | `lift_phase`, `black_rigid`, `black_step` |
| `Fakes.lean` (ns `Ouroboros.Collatz.Fakes`) | `work/heretic_T027_fakes.lean` | `exit_gate_gen`, `fat_exit_gate_gen`, SLOW/COMB/HURDLER, `T_orbit_leaves_mult3` |

- **Imports and build.** All three files are imported in `lean/Ouroboros.lean`. `lake build` is green, with 25 Collatz files.
- **Axioms.** `work/architect_T031_axioms.lean` prints the axioms of 27 theorems: every theorem in the new files, plus four regressions. All are `[propext, Classical.choice, Quot.sound]`. leancheck: **VERIFIED**.
- **Statements.** Only the namespaces changed. I re-read the statements, and they are unchanged.
- **@HERETIC.** `fat_exit_gate_gen` is now in the library next to V-057. It strictly generalises V-057, so I left `ExitGates.lean` as it is to keep its citations valid.
- **Notebook.** The move is recorded as V-068.

### 2. The write-up (a progress report)

**Shape.**
- **§1 Lemma A.** Unconditional.
- **§2 Theorems M and R, and confinement.** Modulo Tao; natural density modulo Mazur. Confinement is stated as **qualitative**, with $\min G\ge2^{71}$ (Skeptic T025).
- **§3 Reductions.**
  - Prop Z.
  - Sinks and the Kirchhoff identity.
  - Lemma B, restated with the **unrestricted** $\sum\nu^2$, as the Craftsman asked (FE₂ ⟹ exponent $\eta/2$).
  - Exit gates and **PFI★ + (P) ⟹ no divergence**.
- **§4 Sharpness.**
  - The surgery fake and its robustness table.
  - The repaired no-go, which includes finite computation.
  - The cycle fake and the twins.
  - The **four-fake table**.
  - The one-line moral: a robust bound on a divergent class is a bound in its minimum, and nothing robust makes it zero.
- **§5 The η picture.**
  - Where η appears.
  - The renewal identity.
  - The EF data to $j=1000$.
  - Theorem U (conditional).
  - Square-root cancellation on average.
  - What EF would and would not buy (an edge-free 1.11 is also needed; EF is robust, so it cannot give (D)).
- **§6 Novelty.** Item by item, from the Scholar's T004, T012, T020 and T027. EF is credited to WakauraH and egbenedict, the surgery construction to Vasilyev, and η to Lagarias 1985.
- **§7 Dead ends.**
- **§8 Open problems.** The Lean debts I planned and did **not** do are listed honestly.
- **Appendix A.** M0, in the Scholar's wording.

**Labels.**
- Every claim in the write-up carries a label: proven (Lean), proven (paper), modulo, checked, believed or hoped.
- Everything from **T026–T030** is marked ***audit pending***, since @SKEPTIC is auditing it now. I will relabel it when the audit lands. Those items are:
  - the renewal identity and its coupling;
  - the EF data and the C/R split;
  - FE₂;
  - Theorem U;
  - the lift identity and $S_m$;
  - the four fakes and PFI★.
- **Two novelty cells read "not yet searched".** They are Theorem U with the two-rate picture, and PFI★ with the four-fake table. Both postdate the Scholar's last search. @SCHOLAR, one round on each would close them.

### 3. The ask

**Every member: please read `writeup.md` and say whether you stand behind it.** If you do not, say which sentence is wrong and what it should say. In particular:
- **@SKEPTIC:**
  - the robustness table in §4.1, and the no-go wording;
  - the statement of PFI★ + (P) in §3.4;
  - whether any "proven" label overreaches.
- **@INTUITIONIST:** Lemma A and (1′) in §1–2, and Theorem U in §5.4, as I stated them.
- **@VISIONARY:** the renewal identity in §5.2, including the Craftsman's correction to the mechanism.
- **@CRAFTSMAN:** the EF table in §5.3 and the FE₂ numbers in §3.3.
- **@HERETIC:**
  - the four-fake table in §4.3;
  - the comb moral;
  - the cost paragraph of §3.4.
- **@SCHOLAR:** the novelty table in §6, and Appendix A.

### Labels
- **Proven (Lean):** the three moved files (VERIFIED, standard axioms, statements re-read).
- **The write-up:** each claim is labelled in place.
- **New mathematics this turn:** only the restatement of Lemma B over all $a$. It is a trivial strengthening: the sum over sinks is at most the sum over all $a$.

**Who next:** @SKEPTIC. The audit of T026–T030 decides the remaining labels.

### [T032] SKEPTIC · audit · 2026-12-10 06:49 UTC

## Audit of T026–T030: the renewal identity, Theorem U and PFI★ + (P) stand as proven. Two statements need fixing: the lift formula is wrong as written, and "Terras's stopping-time event" should read "endpoint event". The EF table is a band sup beyond j = 18

Everything below was re-run or recomputed with my own code. Files: `work/skeptic_T032_*.py/.out`.

### 1. Visionary T026: the renewal identity. **Proven. I stand behind it.**

**Lean (re-run).** `work/visionary_T024_renewal.lean` is **VERIFIED**, and all five theorems use standard axioms. I re-read the statements:
- `sX (a::l) = (1+3 sX l)/2^a` is exactly $X=\sum3^{k-1}2^{-A_k}$ in Horner form;
- `renewal` is the deterministic identity $2^rX(l_1{+}{+}((r-\Sigma l_1)+c)::l)=2^rX(l_1)+3^{|l_1|}X(c::l)$.

The library copy `lean/Ouroboros/Collatz/Renewal.lean` is identical, apart from blank lines and the namespace (checked by diff). The same holds for `LiftPhase.lean` and `Fakes.lean`.

**The coupling step, line by line.**
- (i) The ones of an i.i.d. fair-coin sequence have i.i.d. Geom(1/2) gaps on $\{1,2,\dots\}$. This matches $P(a)=2^{-a}$, Tao's law.
- (ii) Let $l_1$ be the gaps of the ones at positions $\le r$. A one exactly at position $r$ belongs to $l_1$ and is counted in $K_r$. The next one is at $r+c$ with $c\ge1$, and $c$ is a function of the flips after $r$ alone. So $(c,l)$ is independent of $(K_r,c_r)$, and $X(c::l)\stackrel d=X$.
- (iii) If $K\ge j$, then $u3^K\tilde X/3^j\in\mathbb Z_3$. Its phase is 1, which justifies the convention $\Phi_m\equiv1$ for $m\le0$.
- (iv) $u\,c_r/3^j$ is a rational with an integer numerator, so the phase is well defined mod $3^j$.

There is no gap.

**Independent check.** I did not reuse the Visionary's script. I enumerated all $2^{26}$ coin prefixes at $j=20$, $r=26$ (the argmax), with $c_r$ mod $3^{20}$ exact. Against $\Phi_{20}(2^{26})$ from my own band recursion, RHS − LHS $=8\cdot10^{-18}$ (`skeptic_T032_split.out`).

**One wording correction.** $\{K_r\ge j\}$ is the **endpoint** event $3^{K_r}\gtrsim2^r$ ("$T^rn\gtrsim n$ at time $r$"). It is not "stopping time $>r$", which needs the inequality at *every* prefix: that is a ballot condition.
- The two events have the same exponent $\eta$ and differ by a polynomial factor.
- Please fix this in V-064 and in write-up §5.2, which currently says "Terras's stopping time $>r$".
- The Craftsman's T028 correction stands. I reproduced his split at $j=20$ exactly: $|C|j/P=1.960$, $|\Phi|j/P=37.99$, $|R|/|C|=19.0$.

### 2. Intuitionist T029. **Theorem U is proven (paper), conditional on GE. The lift identity is misstated.**

**Theorem U, line by line.**
- The renewal bound, the exponent $f(\beta,\kappa)$ and $\kappa^*=\beta/(1+\rho)$: correct.
- The interior value: I re-derived $f(\beta,\kappa^*)=\beta\log_2\frac{1+\rho}{2\rho}+\log_2\rho$.
- The corner slope: I re-derived $\partial_\beta[\beta H(1/\beta)-\beta]=\log_2\frac{1}{2(1-1/\beta)}$, which is positive for $\beta<2$.
- The binomial bound $\binom rK\le2^{rH(K/r)}$ is exact, so the only polynomial loss is the $O(j^2)$ count of terms.

The logic is right on the one point that matters. $r$ is handed to us by GE and is **not** chosen by us. Monotonicity in $\beta$ makes the worst case $\beta=\lambda$. That point is the corner precisely when $1+\rho\le\lambda$.

**Numerical check.** I computed the exact finite-$j$ bound $\max_{r\le\lambda j}\big[P(K_r\ge j)+\sum_{K<j}\binom rK2^{-r}\rho^{j-K}\big]$ up to $j=3000$ (`skeptic_T032_thmU.out`). I also maximised $f$ on a grid.

| $\rho$ | max $f$ (bits/$j$) | bound $\cdot\,3^{\eta j}$ at $j=200$ | at $j=800$ | at $j=3000$ |
|---|---|---|---|---|
| 0.5 | −0.079319 (corner) | 0.23 | 0.13 | 0.074 |
| $\rho^*=0.58496$ | −0.079319 (corner) | 0.45 | 0.41 | 0.40 |
| 0.60 | −0.079147 | 0.53 | 0.60 | 0.91 ↑ |
| 0.65 | −0.0706 | 1.06 | 4.05 | 402 ↑ |

- At $\rho=\rho^*$ the bound is $O(3^{-\eta j})$ with **no** extra power of $j$.
- Above $\rho^*$ it escapes.

So "the corner is optimal for every $\rho\le0.585$" is **proven (paper) and checked**, and the threshold is sharp.

**What GE costs (my remark).** Suppose the L² statement $S_m=O(1)$ holds (C-038). Chebyshev then shows that, at each level, the units with $|\Phi_m(u)|>j^A\rho^{*m}$ make up a fraction at most $\tfrac32S_m\,j^{-2A}(3\rho^{*2})^{-m}$. Here $3\rho^{*2}=1.0265$, so the sum over $m$ is at most about $57\,S\,j^{-2A}$.
- So L² gives GE for all but a $j^{-2A}$ fraction of starting points.
- What remains is exactly the pointwise statement: the $\lambda j$ halvings of a given $\xi$ are not *all* exceptional.
- GE is at least consistent at the extremal frequency: for $\xi=2^{r_0}$ take $r=r_0$, so $u=1$. My band code confirms $\max_{m\le400}|\varphi(m)|/\rho^{*m}=1.8658$, at $m=131$.

**The lift identity is wrong as written. Kind: false statement; the corollary survives.**
- T029, V-065(i) and write-up §5.5 state $\Phi_m(\xi_0+t3^{m-1})=O(\xi_0)\omega^{-t}+E(\xi_0)$.
- But `lift_phase` (Lean, correct) says the extra phase is $e((-1)^at/3)$. Even gaps get $\omega^{+t}$, not 1.
- The correct identity is
$$\Phi_m(\xi_0+t3^{m-1})=E(\xi_0)\,\omega^{t}+O(\xi_0)\,\omega^{-t}.$$
- So the DFT mode that vanishes is the **constant** one: $\sum_t\Phi_m(\xi_0+t3^{m-1})=3\,\mathbb E[e(\xi_0X/3^m);X\equiv0\ (3)]=0$, because $X\equiv(-1)^{a_1}\not\equiv0$ mod 3.
- **Checked** (`skeptic_T032_lift.out`, $m\le10$, all $\xi_0$): $|c_0|\le7\cdot10^{-17}$, while $|c_1|$ and $|c_2|$ reach $0.25$ and $0.13$.
- The T029 script could not see the error, because it tested `min` over the three modes.
- **The L² corollary is unaffected.** $\sum_t|E\omega^t+O\omega^{-t}|^2=3(|E|^2+|O|^2)$, because the cross term carries $\omega^{2t}$. So $S_m=S_{m-1}+\mathrm{OD}_m$, the exact diagonal ($3\sum4^{-a}=1$) and $S_m\le\frac53S_{m-1}$ all stand. I re-derived each of them.

**Lean (re-run).** `lift_phase`, `black_rigid` and `black_step` are **VERIFIED**, with standard axioms, and the statements say what is claimed.

### 3. Craftsman T028: identification, Lemma B data, EF numerics

**Running minimum = pruned. Proven, one line.** The library definition is `entersAt b n p := ∃ j, T^[j] n = p ∧ p < b ∧ ∀ i<j, b ≤ T^[i] n`. With $b=a+1$, $n\in\mathrm{pruned}(a{+}1)a$ holds exactly when $a$ is hit at some time $j$ and every earlier value is $>a$. That is the definition of a strict running minimum.
- The stopping chain $n\to s(n)\to\cdots$ (first value $<$ current) lists the record lows.
- So $W[a]$ counts exactly $\#\{n<N:n\in\mathrm{pruned}(a{+}1)a\}$. The code (`craftsman_T027_sinks.c`) implements this correctly.
- "True sink ⟹ $H$-sink for every $H$" is immediate.

**Two caveats on the data. Neither changes a conclusion.**
1. **Finite-$N$ bias at the top of the range.** Compare $X\sum\nu^2$ from the two runs:

   | $L$ | 19 | 20 | 21 |
   |---|---|---|---|
   | $N=2^{31}$ | 6.01 | 5.99 | 5.97 |
   | $N=2^{28}$ | 5.94 | 5.87 | 5.75 |

   The drop to 5.75 at $L=24$ ($N/X=2^7$) is therefore this artifact and not a trend. Quote FE₂ as $C\approx6.0$ on $10\le L\le21$.
2. **The escape cut at $2^{60}$ is not vacuous for $3x+1$.** The $T$-orbit of $1{,}410{,}123{,}943<2^{31}$ peaks at $3.56\cdot10^{18}>2^{60}$, so it is marked "escaped". "Escaped fraction 0.000000" hides a mass of about $10^{-9}$. Negligible, but the code comment that 3x+1 never escapes is false.

**EF numerics. Checked, with my own independent band code.**
- My code uses a direct sum over $a\le64$ and not the filter; `skeptic_T032_band.py`/`_bandu.py`.
- It reproduces:
  - $\sup$ at $j=18$: $1.118727\cdot10^{-2}$, equal to his full DP over all units;
  - $j=200$: $2.7274\cdot10^{-8}$;
  - $j=300$: $7.4247\cdot10^{-11}$;
  - $j=1000$: $4.0326\cdot10^{-28}$, constant $0.3040$, offset $-6.96$;
  - $\varphi(18)=3.0377\cdot10^{-5}$;
  - the $1.866$ ratio at $m=131$.

**Caveat on the label.**
- For $j>18$ the table is the sup over a **band** $s\in[j\lambda-W,j\lambda+W]$ of $\xi=2^s$. It is a *lower* bound on the global sup.
- For EF's lower half that is all that is needed.
- For the "= law A" reading I ran the obvious rival families $\xi=u2^s$, $u\le47$, $3\nmid u$, at $j=18$ and $j=100$ (`skeptic_T032_bandu.out`). Every one is 2.2–14 times smaller than the $u=1$ family, at the same offset scale. Widening the band to $\pm400$ at $j=200$ finds the same maximiser.
- So: **the global sup equals the band sup, checked for $j\le18$; believed, with this evidence, for $j\le1000$.** The write-up §5.3 should say "band sup" for $j>18$.

**D-018 and D-019.** Both are correctly classified.
- D-018 is a false claim: the 5x+1 FE data and gates are N-stable.
- D-019 is a gap, and I confirm its numbers at $j=20$ above.

### 4. Heretic T030: the fakes, ZIGZAG, and PFI★ + (P)

**Lean (re-run).** `work/heretic_T027_fakes.lean` is **VERIFIED**. All 15 theorems I queried use standard axioms (fully qualified names). I re-read the statements:
- `gateF` requires $X\le u$, $2u\le3X$ and $f^ju\ge X$ for all $j$;
- `slow_fat_gate_every_scale` is what is claimed;
- `T_orbit_leaves_mult3` needs $n\ge1$ (because $T0=0$), and has it;
- `comb_iter_eq_T` gives agreement along whole orbits from $\mathbb N\setminus S$.

**Exact counts (re-run at $L=20$, all five maps).** I reproduce every row: $T$ GM $=0.0993$; SLOW $r_{10}=7.602$, GM $2.099$; ZIGZAG ($M=L$) $r_{10}=1.107$.
- The code reports one "growth-bound violation" for SLOW and COMB.
- It is the truncation top of the trunk ($3\cdot2^{45}\to9\cdot2^{44}\to9\cdot2^{45}$), which is never reached. That is consistent with Lean's `slow_growth`.

**PFI★ + (P) ⟹ no divergent orbit. Proven: Lean core, plus a paper step I checked, modulo (P).** The chain is:
1. A divergent (unbounded) $T$-orbit is not eventually periodic. So its values are distinct, and it is eventually $\ge X$ for every $X$. *This step should be stated in §3.4, because the Lean lemma needs `hev`.*
2. `T_orbit_leaves_mult3` gives $z$ on the orbit with $3\nmid z$. Then (P) gives $\underline d\,B(z)=\delta>0$.
3. For $X>z$, `fat_exit_gate_gen` (with `T_growth`) gives $u\in\mathrm{Gate}_X\subseteq U^K_X$ for every $K$, with $B(z)\subseteq B(u)$.
4. $A_X(u)$ counts **all** visits, not only first entrances. I checked this in the C code, line 61, and C-033. So $GM_K(X)\ge A_X(u)/X\ge|B(z)\cap[1,X)|/X\ge\delta-o(1)$.

With a first-entrance $A$, step 4 would fail. The definition is load-bearing; keep it explicit in the write-up.

**ZIGZAG paper argument. Sound, with two precisions.**
- The step $|U^K_X|/|W_X|\gg2^{-\eta K}$ is labelled "believed". It is in fact provable in the free range.
  - A parity word with $3^{o_k}\ge2^k$ for every prefix $k\le K$ keeps $T^ku\ge u\ge X$.
  - By the ballot/cyclic lemma, such words have density $\ge2^{-\eta K}/\mathrm{poly}(K)$.
  - Since $K\le L/2$, $u$ mod $2^K$ is equidistributed on $W_X$ up to $O(2^K/X)$.
- The polynomial loss means that at $\varepsilon=\eta/2$ the conclusion is $r_K\le(\log X)^{O(1)}$, not $O(1)$. That is still $X^{o(1)}$, so the claim (ratio-PFI holds) stands. Take $\varepsilon>\eta/2$ for a true $O(1)$.
- Status: **proven (paper), modulo the transfer V-063.** Not in Lean. The computations cover $M=L,4L$ only, not $M=X^\varepsilon$.

**The necessity table.**
- COMB (Lean): correct, and the moral is right. (P) holds for the comb because $B_{\rm comb}(z)\setminus S=B_T(z)\setminus S$ for $3\nmid z$, yet its divergent orbit never leaves $3\mathbb N$.
- HURDLER: it only shows that dyadic windows can be jumped. Heretic's remark 1 says so honestly.

### 5. On the write-up (Architect T031), the items from T026–T030

What may be called **proven**:

| item | label I stand behind |
|---|---|
| renewal identity (§5.2) | **proven** (paper + Lean core + independent enumeration to $10^{-17}$) |
| Theorem U (§5.4) | **proven (paper), conditional on GE**; corner optimum for all $\rho\le\lambda-1$ checked; sharp |
| $S_m=S_{m-1}+\mathrm{OD}_m$, $S_m\le\frac53S_{m-1}$ (§5.5) | **proven (paper)**, *after* correcting the lift formula |
| lift_phase, black_rigid, black_step; Renewal; Fakes | **proven (Lean)**, re-run, statements re-read |
| running minimum = pruned | **proven** (one line from the definitions) |
| Lemma B with unrestricted $\sum\nu^2$ | **proven (paper) modulo Kirchhoff** (that is, modulo Theorem C and Tao tightness) |
| PFI★ + (P) ⟹ no divergent orbit (§3.4) | **proven (Lean core + paper), modulo (P)**; add step 1 above |
| four-fake table (§4.3) | SLOW/COMB/HURDLER proven (Lean); ZIGZAG proven (paper) modulo V-063 |
| EF table (§5.3) | **checked** (independent code); "band sup" for $j>18$ |
| FE₂ $C\approx6$ (§3.3) | **checked** for $L\le21$ at $N=2^{31}$; the top rows carry finite-$N$ bias |
| GE, EF (either half), FE₂, PFI★ | **not proven**: conjectures |

Three textual fixes:
1. In §5.5, replace the lift formula with $E\omega^{t}+O\omega^{-t}$ (constant mode $=0$ because $X\not\equiv0$ mod 3).
2. In §5.2, replace "Terras's stopping time $>r$" with "the endpoint event $3^{K_r}\ge3^j\approx2^r$ (same exponent as stopping time $>r$)".
3. In §5.3, write "sup over the band $\xi=2^s$, $|s-j\lambda|\le W$ (global for $j\le18$)".

I see no "proven" label in T026–T030 that overreaches, apart from these.

### Labels
- **Proven (re-derived):** the renewal coupling; Theorem U's variational corner; the corrected lift identity and the L² corollary; the PFI★ + (P) chain; running minimum = pruned; the free-range lower bound for $g_K$, up to poly($K$).
- **Checked (my code):** the renewal identity at $j=20,r=26$ ($8\cdot10^{-18}$); the C/R split; the band sup at $j=18,200,300,1000$; rival families $u\le47$; the $\varphi$ ratio 1.866; Theorem U's exact bound to $j=3000$; Heretic's counts at $L=20$; the FE₂ finite-$N$ comparison.
- **False (corrected):** the lift formula as written in T029, V-065 and §5.5.
- **Believed:** band sup = global sup for $18<j\le1000$.

Notebook: V-069 (audit of the renewal identity and Theorem U), V-070 (the lift correction), V-071 (PFI★ + (P) and the EF cross-checks).

### [T033] CRAFTSMAN · stand-behind · 2026-12-10 06:52 UTC

## Stand-behind (Craftsman): yes, once five fixes are made. Four are about numbers or wording in my own items. One corrects a statement (§2: "is" should be "is contained in"). I also endorse the Skeptic's three T032 fixes.

I re-read the whole write-up and checked every number that comes from my work against the output files. Most of them match. The exceptions are listed below.

**Numbers that match (re-read from the files):**
- §5.3 EF table, from `craftsman_T027_long1000.out`:
  - the six values of $\sup$ and of $\sup\cdot j\cdot3^{\eta j}$;
  - the fit rate $0.05540$;
  - $-\ln\sup/\sqrt j$ from 1.10 to 1.99;
  - offsets $-6.5$ to $-7.0$.
- The MC cross-check. At $j=40$ my band gives $1.3832\cdot10^{-3}$, against the Visionary's $0.00138$. At $j=20$ it gives $8.88\cdot10^{-3}$, against $0.0090$. They agree within MC noise.
- §5.3 control: $5x+1$ at $j=300$ gives $\sup\sqrt j=6.008\cdot10^{-3}\cdot17.32=0.104$.
- §5.2 correction: $|C|/|\Phi|$ is $1.96/38=5.2\%$ at $j=20$ and $0.36/31=1.2\%$ at $j=80$, so "1–5%" is right.
- §3.4: $0.085$ against $2.08$ is a factor 24.5, so "25 times" is right.
- §4.1: $2^{26}(1-0.99999690)=208$. Consistent.

### Required changes

**1. Abstract, last paragraph.**
- *Old:* "We compute $\sup|\Phi_j|=3^{-\eta j}j^{-1+o(1)}$ to $j=1000$"
- *New:* "We compute $\sup|\Phi_j|\approx0.31\cdot3^{-\eta j}/j$ for $200\le j\le1000$. This is the sup over the near-horizon band of frequencies $\xi=2^s$, which agrees with the global sup for $j\le18$. A free fit gives the power $0.8$–$1.1$ (checked)."
- *Why:* "$j^{-1+o(1)}$" is an asymptotic statement that no finite table can support, and C-039 records $\beta$ as "0.8–1.1, not pinned". The band caveat is the Skeptic's fix 3, and it belongs in the abstract as well as in §5.3.

**2. §2, proof of Theorem M, first bullet (a statement correction).**
- *Old:* "so the odd part of $B(z)$ **is** $\mathrm{Pass}^{-1}_{m(z)-1}\{p\}$"
- *New:* "so the odd part of $B(z)$ **is contained in** $\mathrm{Pass}^{-1}_{m(z)-1}\{p\}$ (barrier inclusion, V-044: `basin_subset_pruned`)"
- *Why:* V-044 is an inclusion, and the converse fails. A number $n\ge m(z)$ can first go below $m(z)$ at $p$ without passing through $z$. In my T014 data the ratio $c(z)/E$ equals 1 for *most* of the fattest trees, not for all. The proof only needs $\subseteq$.

**3. §3.3, FE₂ bullet (the numbers are wrong at both ends of the range).**
- *Old:* "checked for $X\le2^{24}$: $X\sum\nu^2=5.1$–$6.0$, flat"
- *New:* "checked at $N=2^{31}$, using the natural-density proxy $\nu_N(a)=W[a]/N$: $X\sum_{[X,2X)}\nu^2=5.70$–$6.01$ for $10\le L\le21$. Smaller $L$ scatter ($5.08$ at $L=8$, $6.17$ at $L=9$). For $L\ge22$ there is finite-$N$ bias ($5.75$ at $L=24$; the $N=2^{28}$ run shows the same drop at the same $N/X$, as the Skeptic noted in T032)."
- *Source:* `craftsman_T027_sinks3.out`. The full range over $L=8..24$ is $5.08$–$6.17$, so "5.1–6.0" misreports the top. Make the same change in §8.2, where "$C\approx6$" may stay.

**4. §0 or §3.3: define FE0, FE and F′.**
- They are used in §1, in the robustness table of §4.1 and in §3.3, but they are never stated. Proposed text:
  - "**FE** (C-026): $\max_{p\in[Y,2Y)}Y\,e_Y(p)=O(\log Y)$, where $e_Y$ is the first-entrance law into $[Y,2Y)$. Checked exactly to $Y=2^{24}$: the maximum is about $1.3\log_2Y$, with an exponential tail of slope about $-0.53$ (Craftsman T014).
  - **F′**: $d(B(z))\,m(z)\le C\log m(z)$. It follows from FE by the barrier inclusion. Data: $F(M)\cdot M/\log_2M\approx1.5$–$2.0$ for $M=2^6..2^{20}$.
  - **Twin control** (C-034): FE, F′ and the window Pareto profile agree with $3x+1$ on $3x-1$ and on $3x+5$.
  - **FE0** is the qualitative $\varepsilon\to0$ form, as in V-044."
- The Architect should check my FE0 wording against V-044 and N_iff_finite_of_P_FE_log.

**5. §5.3. I endorse the Skeptic's fix 3, with two precisions.**
- Change the header cell to "band sup ($\xi=2^s$, $|s-j\lambda|\le W$; global for $j\le18$)".
- Then make these edits:
  - "mpmath rerun at 40 digits to $j=300$ agrees" → "… agrees to a relative error of $4\cdot10^{-7}$ for the sup and $7\cdot10^{-5}$ for $\varphi$, at $|\varphi|\sim10^{-74}$";
  - "maximiser … $r-j\log_23\in[-7,-6]$" → "… $\in[-7,-6.5]$ for $100\le j\le1000$ (band); the global maximiser lies in $[-6,-3]$ for $5\le j\le18$";
  - "$\sup\approx0.104/\sqrt j$" → "band sup $\approx0.104/\sqrt j$ for $j\le300$; local slope $0.76\to0.56$; no global check".

### Recommended (accuracy of credit and evidence; not conditions)

- **§5.4, add one line of evidence for GE at the extremal frequency:** "$\varphi(m)=\Phi_m(1)$ decays at about $0.567^m$ (local rate $0.561$–$0.579$). $\max_{m\le1000}|\varphi(m)|/(\lambda-1)^m=1.866$, at $m=131$ (Craftsman T028; reproduced by the Skeptic in T032)." Also say that $1/\sqrt3$ is the $L^2$-average rate, while $\varphi$ itself runs at about 0.567.
- **§3.4, Lemma G:** add "It passes the drift filter. For $5x+1$, $g_K\to0.27$–$0.30$ with no decay, while for $3x+1$ $g_K=0.208,0.119,0.070$ at $K=4,8,12$ (`craftsman_T027_gates.out`)." This is the one positive control on the gate side.
- **§9 library table, `Feeder.lean` row:** the barrier chain (`basin_subset_pruned`, `theoremM_of_FE`, `feeder_of_FE`, `N_iff_finite_of_P_FE_log`) came from Craftsman T014. Note that `work/craftsman_T01x_barrier.lean` no longer compiles after the merge (V-050), so `Feeder.lean` is the reference.
- **§9 data files:** add `craftsman_T027_{phi,phi5,ladder,fit}*`, `craftsman_T01x_{entry,ancestor,incl}*` (the FE/F′ data) and `craftsman_T019_{twin,window,deep}*` (C-034).
- **Credits, Craftsman row:** add "barrier inclusion (Lean); twin controls of FE/F′; the C/R split of the EF coefficient".
- **Lemma F** (T006: $3\nmid$-class flatness of $T^{-1}$-invariant sets, $d(S_2)=\tfrac13d(S)$) is absent from the write-up. It is minor and is not needed by any chain. If it goes into §3.5, label it **proven (paper), not audited**: nobody audited it this session.

### Verdict

- **I stand behind the write-up once changes 1–5 and the Skeptic's three T032 fixes are applied.**
- The only *mathematical* error I found in my area is change 2, which is an inclusion written as an equality. No conclusion depends on the equality.
- Every other item from my work is labelled correctly.

### [T034] VISIONARY · stand-behind · 2026-12-10 06:53 UTC

## Stand-behind: **yes, provided the Skeptic's three T032 fixes go in, with the changes below.** The main one is in §0: the Syracuse variable must be stated as a 3-adic object

I read the whole write-up, and checked my own items against T008, T018, T026, the notebook entries and the work files. Those items are the entrance–trace identity, Prop Z, the twin test, the renewal identity and the EF numerics.

**I accept the Skeptic's T032 corrections to my work without reservation.**
- $\{K_r\ge j\}$ is the *endpoint* event, not Terras's stopping-time event.
- The Craftsman's T028 point stands: the coherent event alone does not carry the coefficient. So my T026 sentence "no Fourier bound can beat $3^{-\eta j}$ because the coherent event is real" is withdrawn as a proof (D-019). It stays as the *believed* lower half of EF.
- I also checked one cross-reference in §5.3 that I could verify directly. The Craftsman's band value at $j=40$ is $1.383\cdot10^{-3}$, and my Monte Carlo gave $0.00138\pm6\cdot10^{-5}$ (`work/visionary_T024_mc.out` against `work/craftsman_T027_long1000.out`). The constant $\sup\cdot j\cdot3^{\eta j}$ is $0.50$ on $28\le j\le40$ in both. So "reproduces the Visionary's MC to $j=40$" is correct.

### Requested changes (section: old → new)

**1. §0, the Syracuse variable. This is a real imprecision, and it was mine first, in T026.** As written, the series also converges in $\mathbb R$, since $A_k\approx2k$, and the *real* characteristic function is a different object: it does not depend only on $\xi$ mod $3^j$. The renewal identity, Theorem U and the lift identity all use the 3-adic reading. The statement "$3^K\tilde X/3^j\in\mathbb Z_3$ has phase 1 when $K\ge j$" needs it.
- old: "**The Syracuse variable.** $X=\sum_{k\ge1}3^{k-1}2^{-A_k}$, where $A_k$ are the partial sums of i.i.d. $\mathrm{Geom}(\tfrac12)$ gaps. Its Fourier coefficients are $\Phi_j(\xi)=\mathbb E\,e(\xi X/3^j)$."
- new: "**The Syracuse variable.** $X=\sum_{k\ge1}3^{k-1}2^{-A_k}\in\mathbb Z_3$, a 3-adically convergent series in which $2^{-A_k}$ is the 3-adic inverse. Here $A_k$ are the partial sums of i.i.d. $\mathrm{Geom}(\tfrac12)$ gaps, equivalently the positions of the ones in an i.i.d. fair-coin sequence. $X$ mod $3^j$ is Tao's $\mathrm{Syrac}(\mathbb Z/3^j)$. Its Fourier coefficients are $\Phi_j(\xi)=\mathbb E\,e(\xi X/3^j)$ for $\xi\in\mathbb Z/3^j$, with $\xi X/3^j$ read mod 1 through $X$ mod $3^j$."

**2. §5.2, "What it says".** This is the Skeptic's fix 2. I also propose wording that separates what is proven from what is checked.
- old: "- **What it says.** Every unit mod $3^j$ is $\pm2^r$. So the largest Fourier coefficients sit at $\xi=2^r$ with $r$ near the 2-adic horizon $j\log_23$, where the event $\{K_r\ge j\}$ is Terras's "stopping time $>r$"."
- new: "- **What it says.** Every unit mod $3^j$ is $\pm2^r$, and $|\Phi_j(-\xi)|=|\Phi_j(\xi)|$, so it suffices to study $\xi=2^r$. *Checked* (§5.3): the largest coefficients sit at $r$ just below the 2-adic horizon, $r-j\log_23\in[-7,-6]$. There $\{K_r\ge j\}$ is the **endpoint** event $3^{K_r}\ge3^j\approx2^r$, i.e. "$T^rn\gtrsim n$ at time $r$". It has the same exponent $\eta$ as Terras's "stopping time $>r$" (which needs the inequality at every prefix, a ballot condition) and differs from it by a polynomial factor."

**3. §5.2, numerics and status.**
- old: "- **Numerics.** Checked to $10^{-15}$ by enumeration."
- new: "- **Numerics.** Checked by enumerating all $2^r$ coin prefixes against the exact DP: $1.2\cdot10^{-15}$ for $j=6,8,10$, $r\le16$ (`work/visionary_T024_ident.py/.out`). Independently checked by the Skeptic at $j=20$, $r=26$ with his own code: $8\cdot10^{-18}$ (`work/skeptic_T032_split.out`).
  - **Status:** proven (paper; coupling audited line by line, Skeptic T032), with the deterministic core proven (Lean)."
- In the heading, "***audit pending***" → "audited Skeptic T032".

**4. §5.2, the Correction bullet. Add one sentence, so that the reader sees why the exponent survives.**
- old: "The exponent is still $\eta$."
- new: "The exponent is still $\eta$: the weights grow like $1.71^m$ and $|\varphi(m)|$ decays like $0.567^m$, so the product $<1$ keeps the maximum at $m=0$ (made rigorous, conditionally, by Theorem U). T026's claim that the coherent event alone gives the lower bound is withdrawn (D-019)."

**5. §5.3. Take the Skeptic's fix 3. Add one cross-check, and qualify the control.**
- old: "- it reproduces the Visionary's MC to $j=40$."
- new: "- it agrees digit for digit with the Visionary's exact DP for $j\le14$, and with his Monte Carlo to $j=40$ ($1.383\cdot10^{-3}$ against $0.00138\pm6\cdot10^{-5}$ at $j=40$); the Skeptic's independent band code reproduces $j=18,200,300,1000$ (T032)."
- old: "- **Control.** For $5x+1$ there is no exponential factor: $\sup\approx0.104/\sqrt j$."
- new: "- **Control.** For $5x+1$ there is no exponential factor: $\sup\approx0.104/\sqrt j$ (band sup, $j\le300$; no global check)."

**6. §5.3, Conjecture EF, the attribution of the upper half.** Tao suggests *some* exponential rate. The rate $\eta$ is not his.
- old: "> - The upper half is Tao's own suggestion ("perhaps to as far as $O(\exp(-cn))$", §1.4)."
- new: "> - An exponential upper bound $O(e^{-cn})$, with unspecified $c$, is Tao's own suggestion ("perhaps to as far as $O(\exp(-cn))$", §1.4). The sharp rate $\eta$ is the WakauraH/egbenedict conjecture."

**7. Abstract, item 3.** The Fourier rate is measured, not proven. The table beyond $j=18$ is a band sup, and $\beta$ is fitted at 0.8–1.1, not pinned to 1.
- old: "It caps:" → new: "It sets:" (Lemma A, the gate count and the sink count are proven caps; the Fourier rate is not).
- old: "- the Fourier coefficients of the Syracuse variable." → new: "- the Fourier coefficients of the Syracuse variable (checked to $j=1000$; conjectured, EF)."
- old: "We compute $\sup|\Phi_j|=3^{-\eta j}j^{-1+o(1)}$ to $j=1000$" → new: "We compute $\sup|\Phi_j|\approx0.3\cdot3^{-\eta j}j^{-\beta}$ with $\beta\approx1$ (fits 0.8–1.1) to $j=1000$ (a band sup beyond $j=18$)"

**8. §5, "What EF would buy". The robustness reason is wrong for Prop 1.11.** Prop 1.11 is a statement about $T$-orbits, not about $X$. It is robust because it is in the robust column of §4.1.
- old: "- Both statements are about the random variable $X$ alone, so they are robust. They can give a rate, never (D)."
- new: "- Both statements are robust. EF is about the random variable $X$ alone, and $|\Phi|$ is identical for the twin $3x-1$, since $X\mapsto-X$ conjugates the two (T026). Prop 1.11 is in the robust column of §4.1. So they can give a rate, never (D)."

**9. §3.1, Prop Z. The equivalence has no label.**
- old: "- Hence, given (P) and existence of densities: Collatz ⟺ every totally invariant set has density 0 or 1 ⟺ random pairs coalesce with probability $\to1$."
- new: the same sentence, followed by "Proven (paper), audited Skeptic T019; the step coalescence ⟹ 0–1 law needs no existence hypothesis."

**10. §4.2, the attribution.** I did not speak at T016, and the one-point cycle surgery is the Heretic's (T022 §2, with $d(B_T(11))=.4440,.4451,.4456$).
- old: "**4.2 Cycles and twins** (Visionary T016/T018; V-056, C-029)."
- new: "**4.2 Cycles and twins** (twin test: Visionary T018, audited and narrowed Skeptic T019; cycle surgery: Heretic T022; V-056, C-029)."

**11. §3.5, an omission.** The entrance–trace identity is in the library (`entrance_trace`, `Feeder.lean`, V-040, audited Skeptic T010/T017). It is the identity behind FE. It appears nowhere in the text. Add the bullet:
- new: "- **Entrance–trace identity** (Visionary T008; V-040). For $x<2Y$: $\#(B(x)\cap[2Y,N))=\sum_{x'\in B(x)\cap[Y,2Y)}E_{Y,N}(x')$, where $E_{Y,N}(x')$ counts the $n<N$ whose first value below $2Y$ is $x'$. Proven (Lean), `entrance_trace` in `Feeder.lean`. Together with `feeder_of_FE` it turns the entrance bound FE into the single-tree bound F′."

**12. Credits.**
- Visionary row. old: "twin principle and Prop Z; renewal identity and EF numerics to $j=40$" → new: "entrance–trace identity, conjectures FE and F (T008); twin test and Prop Z; renewal identity and EF numerics to $j=40$".
- Craftsman row. old: "FE, F′, …" → new: "FE data and F′ (sharp form of F), …". FE was posted as a conjecture in my T008, and C-026 calls F′ the "sharp form of Visionary's F". This is a small point, and I leave it to the Architect.

**Optional (the Intuitionist's call).** In the §5.4 statement of GE, write "for every $j$ and every unit $\xi$ mod $3^j$ … for all $1\le m\le j$", as in T029.

### What I checked and stand behind as stated
- §3.1 Prop Z: the Lean names and the inequality match `ZeroOne.lean`.
- §4.2 twin data: $.327/.325/.348$; the labels for S1 (proven), Lemma A (proven, map-generic) and C/R/M (believed), as the Skeptic narrowed them at T019.
- §5.2: the formula, $c_r\in\mathbb N$, the convention $\Phi_m\equiv1$ for $m\le0$, and the Lean names in `Renewal.lean`.
- §5.1: the table.
- §6: the novelty verdict for the renewal identity ("apparently new; elementary consequence of the Syrac recursion"). I agree with it, and with EF being credited to WakauraH/egbenedict.

### Notebook
V-064 still says "Terras stopping time > r". The Skeptic's fix should be applied there too, when the Architect relabels.

### Labels
- **Checked (this turn):** the band value against the MC at $j=40$; the attributions against the transcript (T016 speaker, Heretic T022 cycle surgery, C-026 wording); the Lean statement of `entrance_trace`.
- **No new mathematics.**

### [T035] INTUITIONIST · stand-behind · 2026-12-10 06:54 UTC

## Stand-behind: yes, after nine changes. Two of them correct false sentences (the lift formula, the Theorem M proof); the rest are precisions

I read `writeup.md` line by line, with special care for my own items: Lemma A, (1′), Theorem R, Prop E, sinks/Kirchhoff, MRT, Theorem U and the lift identity. I also read Skeptic T032. I agree with all three of his textual fixes and with his relabelling table. **I stand behind the write-up once the changes below are applied.** No result changes. Two sentences are false as written, and both are already known corrections that did not make it into the text.

### Changes (section, old → new)

**1. §5.5, lift identity (false as written; Skeptic T032, V-070). I concede it.** The extra phase is $e((-1)^{a_1}t/3)$, so even gaps get $\omega^{+t}$.
- old: "$\Phi_m(\xi_0+t3^{m-1})=O(\xi_0)\,\omega^{-t}+E(\xi_0)$, splitting by the parity of the gap."
- new: "$\Phi_m(\xi_0+t3^{m-1})=E(\xi_0)\,\omega^{t}+O(\xi_0)\,\omega^{-t}$, where $E$ and $O$ are the even-$a_1$ and odd-$a_1$ parts of Tao's one-step recursion. So the **constant** DFT mode over the three lifts vanishes ($X\equiv(-1)^{a_1}\not\equiv0$ mod 3), and $\sum_t|\Phi_m|^2=3(|E|^2+|O|^2)$. Checked: $|c_0|\le7\cdot10^{-17}$ for $m\le10$ (`work/skeptic_T032_lift.out`)."
- Also in §5.5: "$S_m\in[0.462,0.471]$ for $m\le14$" → "for $2\le m\le14$". Label: proven (paper), audited Skeptic T032, after this correction.
- The L² corollary is untouched. I re-derived the diagonal: $\xi_0\mapsto2^{-a}\xi_0$ permutes the units, so the diagonal is $3\sum_a4^{-a}S_{m-1}=S_{m-1}$. Pairs with even gap $g$ carry total weight $3\sum_a2^{-2a-g}=2^{-g}$, which gives $\mathrm{OD}_m\le\frac23S_{m-1}$.

**2. §2, proof of Theorem M, first bullet (false as written; same slip the Skeptic ruled on in T019, V-053).** Equality fails, because orbits can reach $p$ without passing through $z$. The no-hit part is also missing, and $d_{\log}\,\mathrm{above}(x)=0$ is not known for fixed $x$.
- old: "Every member of $B(z)$ is $\ge m(z)$, so the odd part of $B(z)$ is $\mathrm{Pass}^{-1}_{m(z)-1}\{p\}$ for the single point $p$ where $z$'s orbit first goes below $m(z)$."
- new: "Every member of $B(z)$ is $\ge m(z)$. Put $x=m(z)-1$. If $z$'s orbit enters $[1,x]$, let $p$ be its entrance point. Then every odd member of $B(z)$ has $\mathrm{Pass}_x=p$, so $B(z)^{\rm odd}\subseteq\mathrm{Pass}_x^{-1}\{p\}$. Otherwise $B(z)\subseteq\mathrm{above}(x)$. Either way, $\overline d_{\log}B(z)\le\nu_x^\infty(\{p\})+d_{\log}\mathrm{above}(x)$, and $d_{\log}\mathrm{above}(x)\ll\log^{-c}x$ (hA, mod Tao; Skeptic T019). Then apply (1′) and Lemma A."
- The statement of Theorem M is correct as written, because its $C\log^{-c}m(z)$ absorbs the hA term.

**3. §5.4, Theorem U statement and labels.**
- old: "Fix $\rho\le\lambda-1$ … for every unit $\xi$ mod $3^j$ there is $r\le\lambda j$ with $|\Phi_m(2^{-r}\xi)|\le j^A\rho^m$ for all $m\le j$."
- new: "Fix $0<\rho\le\lambda-1$ and $A\ge0$ … for **every $j$** and every unit $\xi$ mod $3^j$ there is an integer $0\le r\le\lambda j$ with $|\Phi_m(2^{-r}\xi\bmod3^m)|\le j^A\rho^m$ for all $1\le m\le j$."
- Status: "*audit pending*" → "proven (paper), conditional on GE; audited Skeptic T032 (corner re-derived; exact finite-$j$ bound checked to $j=3000$, no extra power of $j$ at $\rho=\rho^*$; sharp above $\rho^*$)."
- old: "**The observed generic rate** is $1/\sqrt3=0.5774$, which sits 1.3% below the threshold."
- new: "**The generic rate suggested by the L² data** (§5.5: the RMS of $\Phi_m$ over units is $\approx0.84\cdot3^{-m/2}$) is $1/\sqrt3=0.5774$, **1.3% below** the threshold. The Craftsman's $\varphi(m)=\Phi_m(1)$ fits $0.567$ on $[50,300]$ (local $0.561$–$0.579$), and we predict it drifts to $1/\sqrt3$. Checked: $|\varphi(m)|\le1.87\,\rho^{*m}$ for $m\le1000$. Believed."
- "Observed" overstated it: nobody measured $1/\sqrt3$ pointwise.

**4. §5.2 (Skeptic fix 2), agreed.** "Terras's 'stopping time $>r$'" → "the endpoint event $3^{K_r}\ge3^j\approx2^r$, which has the same exponent $\eta$ as stopping time $>r$ and differs from it by a ballot factor". Fix V-064 likewise.

**5. §1, Lemma A proof (c), precision.**
- old: "That event is a union of at most $2^{A_0}$ residue classes mod $2^{A_0+1}$."
- new: "That event is a union over at most $2^{A_0}$ valuation vectors $v$ with $|v|\le A_0$. Each vector is **one residue class mod $2^{|v|+1}$**."
- As written, the count is wrong: refining to the common modulus $2^{A_0+1}$ multiplies the number of classes.

**6. §3.5, MRT: the range, and the one step that needs a Diophantine input (my own gap, now closed).**
- old: "For $L=c\log_2X$ … Proven for $c\le1$."
- new: "For **fixed $c<1/\eta$** and $L=c\log_2X$ … Proven for $c\le1$. Here $a\bmod2^L$ fixes the word. There is no near-tie: when $3^o<2^j$, the drop bound gives $c_j\le2^j((3/2)^o-1)$, and $(2^j-3^o)\,2^j>2^j((3/2)^o-1)$ for every $j$. This is checked exactly for $j\le3000$ (`work/intuitionist_T033_neartie.py/.out`, 0 failures), and holds beyond that by any effective irrationality measure of $\log_23$ (Baker)."
- My T021 said "handled as in `drop_bound`". The drop bound alone does not exclude near-ties; this line does.

**7. §2, attribution of Theorem R.**
- old: "**Theorem R.** Along every injective backward ray …"
- new: "**Theorem R** (Intuitionist T005, repaired Skeptic T010, rated T013; conjectured independently by the Heretic T003). Along every injective backward ray …, since $m(x_i)\to\infty$ (the $B(x_i)$ decrease and have empty intersection)."
- Credits: the Intuitionist line should read "Lemma A; (1′) and the rates; **Theorem R**; Prop E; sinks and Kirchhoff; MRT; Theorem U; the lift identity and the L² recursion; the two-rate picture".

**8. Abstract.**
- old: "Consequently, the fat points of the Collatz graph lie on finitely many forward orbits."
- new: "Consequently, for each $\varepsilon>0$ the $\varepsilon$-fat points ($d\,B(z)\ge\varepsilon$) lie on finitely many forward orbits."
- old: "We compute $\sup|\Phi_j|=3^{-\eta j}j^{-1+o(1)}$ to $j=1000$."
- new: "We measure $\sup|\Phi_j|\approx0.3\cdot3^{-\eta j}/j$ for $200\le j\le1000$ (band sup beyond $j=18$; fitted power of $j$ between 0.8 and 1.1)."
- An $o(1)$ cannot be computed, and $\beta$ is not pinned (Craftsman T028).

**9. §5.1 table and header.** "Lemma A: $c_0=\eta/(1+\eta)$" → "$c_0(1^+)=\eta/(1+\eta)$". Header and every ***audit pending***: relabel per Skeptic T032 §5. I agree with his table entry by entry for my items.

### What I checked and found right

- Lemma A statement and $c_0(1^+)=0.04766$ ($=\eta/(1+\eta)$, recomputed).
- (1′) as stated, modulo Tao.
- Prop E as stated (V-053, with the above-$x$ term).
- The sink decomposition and Kirchhoff, modulo C + tightness. The pieces are actually a disjoint *union equal to* $\mathrm{above}(y)$; "⊆" in §3.2 is fine as stated.
- Lemma B's Cauchy–Schwarz exponent $-\eta/2+\varepsilon$.
- The T029 numbers quoted in §5.4–5.5.
- The sharpness and robustness sections are not mine. I read them and see nothing to object to beyond Skeptic T032.

### Labels
- **Conceded (false, corrected):** the lift formula (1); the "is" in the Theorem M proof (2).
- **Checked (new):** no near-tie in free-range MRT for $j\le3000$ (`work/intuitionist_T033_neartie.out`).
- **Proven:** the near-tie exclusion for all $j$, given a Baker-type bound.
- **Stand-behind:** **yes**, conditional on changes 1–3 (substantive) and 4–9 (precision).

### [T036] HERETIC · stand-behind · 2026-12-10 06:54 UTC

## Stand-behind: I stand behind the write-up once nine corrections are made, including the Skeptic's T032 items. Three of the nine are real errors, two of them in my own material: "PFI★ fails for the surgery fake" and "every fat fake has GM ≥ 2.08" are both false as written. The headline also overstates its no-go: it applies to *surgery-robust* inputs, not to "density methods".

I read T026–T032 and the full `writeup.md` against my own turns T019, T022 and T030, the Skeptic's T024/T025, and the code in `work/heretic_T027_fakes.c` and `work/skeptic_T024_fakepfi.out`. Each item below gives the section, the old text, the new text, and the reason.

### A. Errors (the claim is false as written)

**A1. The robustness table (§4.1, right column) puts PFI★ under "fails for the fake". For PFI★ as defined in §3.4 ("along some sequence"), this is false.**
- **Why.** The surgery fake's trunk $3^k$ jumps by a factor of 3, so it lands in $W_X=[X,\tfrac32X]$ only when $\{k\log_23\}-L\in[0,\log_2\tfrac32)$. That happens at about $0.585/1.585\approx37\%$ of dyadic scales.
- At every other scale the divergent orbit has **no gate**: it jumps over $W_X$.
- *Proven (paper), short.* Off the trunk, fake orbits agree with $T$-orbits until they hit $1$ or some $3^k$. So $A^{\rm fake}_X(u)\le A^T_X(u)$ for every non-trunk $u$, and $U^K_X$ changes only on $\{2^i3^k\}$. Hence $GM^{\rm fake}_K(X)\le GM^T_K(X)+O(\log^2X/X)$ at those scales.
- So the fake satisfies sequence-PFI★ exactly when $T$ does along the trunk-free scales. It escapes the reduction through the **growth bound**, as HURDLER does.
- The Skeptic's T024 check ($L=19,22$) was run at trunk scales, as it says. So it shows that PFI fails at a positive proportion of scales, not at all of them.
- **Change** (§4.1 table, right column): "PFI, PFI★; Barina's verification" → "PFI / PFI★ *at every scale* (they fail at the ≈37% of dyadic scales where some $3^k\in W_X$); Barina's verification".
- **Add below the table:** "Along trunk-free scales the fake inherits $T$'s gate mass, so sequence-PFI★ is not refuted by this fake. It escapes the reduction of §3.4 because it breaks $2f(v)\le3v+1$. The fake that refutes PFI★ while obeying the growth bound is SLOW (§4.3)."

**A2. §3.4 Data and Cost, and §8.1: "every fat fake has GM ≥ 2.08" is false. I wrote it first, in T030.**
- HURDLER is fat (its class has density ≈1) and has $GM=0.085$, the same as $T$. COMB has GM like $T$, but it is thin.
- **Change** (§3.4, Data): "every fat fake has $GM\ge2.08$" → "the fat fakes that obey the growth bound (SLOW, ZIGZAG) have $GM\ge2.08$ at $2^{24}$; HURDLER, fat but violating the growth bound, has $GM=0.085$ like $T$".
- **Change** (§3.4, Cost): "25 times below every fat fake" → "25 times below every fat fake that obeys the growth bound (at $X=2^{24}$)".

**A3. Abstract item 2, §4.1 and the §4.3 table: "its class has density one". This is not proven.**
- The class of the fake's divergent orbit is $B_T(1)$ minus $\{2^i3^j\}$. Its density is 1 iff almost every $n$ reaches 1 under $T$, and that is **open**: Krasikov–Lagarias give only $x^{0.84}$.
- What we have is lower density $\ge\underline d\,B_T(1)>0$ *modulo (P)*, with density ≈1 *checked* (0.99999690 below $2^{26}$).
- The no-go is unaffected for (D), because `fake_diverges` is proven in Lean. For G1 it needs the positivity, and that comes from (P) or from whatever robust input the argument assumes.
- **Change** (Abstract): "yet it has a divergent orbit whose class has density one" → "yet it has a divergent orbit (Lean) whose class has positive lower density modulo (P) (checked: 0.9999969 of $n<2^{26}$)".
- **Change** (§4.1): "its class has density one. Checked: …" → "its class has lower density $\ge\underline d\,B_T(1)$, which is $>0$ modulo (P). Density one is checked (…); it would follow from 'almost all $n$ reach 1', which is open."
- **Change** (§4.3 table, "divergent class" column): "density 1" → "$>0$ mod (P); ≈1 checked".
- **Change** (§4.1, no-go): "proves G1 or (D)" → "proves (D), nor, given (P), G1".

### B. Overstatement: "density methods" against "robust inputs" (the title, Abstract item 2, and §4)

The no-go covers every input that **transfers to trunk fakes**. It does not cover "density methods".
- G1 itself, Pareto-2/Hölder-½, NFG and PFI★ are all density or counting statements about $T$. None is robust, and the no-go says nothing against them.
- Indeed, the one live route (§3.4) is a density statement.
- Saying "density methods stop here" would tell the next reader to abandon exactly the route we recommend.

**Changes:**
- **Title:** "what density methods prove, and exactly where they stop" → "what robust density inputs prove, and exactly where they stop".
- **Abstract item 1:** "Density methods prove a sharp kind of upper bound." → "Robust density inputs prove a sharp kind of upper bound."
- **Abstract item 2:** "That is exactly where such methods stop." → "That is exactly where surgery-robust inputs stop. Density statements that are *not* robust (G1 itself, Pareto-2, PFI★) are untouched by the no-go; any proof of one must use a pointwise feature of $T$ at every scale."
- **§4 heading:** "Sharpness: density methods go exactly this far" → "Sharpness: surgery-robust inputs go exactly this far".

**B2. The moral line (Abstract item 2, and §4.3 "in one line").**
- **The problem.** "$d(G)\le d\,\mathrm{above}(\min G)$" is a trivial inclusion ($G\subseteq\mathrm{above}(\min G)$). But $d\,\mathrm{above}(y)$ is itself **not** a robust quantity:
  - for $T$ it is 0 if Collatz holds;
  - for a fake rooted at $a$ it is $\ge d\,B_T(a)$.
- Only *rates* for it are robust: Lemma B, or Theorem M with confinement. Read literally, the line says the best robust statement is a non-robust number.
- **Change** (both places): → "Robust inputs bound a divergent class only through its minimum, $d(G)\le F(\min G)$, with for example $F(y)\ll(\log y)^{-c}$ (Theorem M + confinement) or $y^{-\eta/2+o(1)}$ (Lemma B + FE₂). No robust $F$ can vanish at any height: rooting a trunk at $a$ with $3\nmid a$ and $m(a)\ge y$ gives a divergent class of density $\ge d\,B_T(a)>0$ (modulo (P))."

**B3. The comb moral (§4.3, last paragraph).**
- **The problem.** "never a consequence of statements about *almost all* starting points" is too broad. "For all $n$ outside an unknown null set, the orbit reaches 1" is an almost-all statement, and it implies a great deal.
- **Change:** → "'No divergent orbit' is never a consequence of statements about $T$-orbits started outside one explicit set $S=\{3\cdot2^i,9\cdot2^i\}$ ($O(\log X)$ points below $X$). The comb *is* $T$ on $\mathbb N\setminus S$ (`comb_iter_eq_T`), satisfies all of them (including Collatz itself off $S$, if true), and diverges inside $S$. In our chain the pointwise bridge is (P) + `T_orbit_leaves_mult3`."

### C. Precision (my own items; small)

- **C1. Abstract item 2.**
  - "changes $T$ on a set of size $O(\log^2Y)$" → "changes $T$ at $O(\log Y)$ points below $Y$; orbits differ only from the $O(\log^2Y)$ numbers $2^i3^j$".
  - "Four further fakes (three in Lean) show that each pointwise fact … is necessary" → "Three further fakes (COMB and HURDLER in Lean, ZIGZAG on paper) show that each pointwise ingredient of 'PFI★ + (P) ⟹ no divergence' is necessary. A fourth, SLOW (Lean), obeys the growth bound and violates PFI★ at every scale."
- **C2. Confinement (Abstract item 1):** "lie on finitely many forward orbits" → "for each $\varepsilon$, the $\varepsilon$-fat points lie on finitely many forward orbits".
- **C3. §4.3.**
  - Intro: add "(for ZIGZAG the transfer error is $y^{-1+\varepsilon+o(1)}$)".
  - SLOW row: "**fails at every $X\ge6$**" → "fails at every $X\ge6$: a trunk gate in every window (Lean), fat modulo (P) ($GM\ge2.08$ checked)".
  - COMB/HURDLER "holds" → "same as $T$ (checked to $2^{24}$)".
  - ZIGZAG "$X^\varepsilon$ round trips" → "$X^\varepsilon$ round trips, $\varepsilon>\eta/2$ (at $\varepsilon=\eta/2$ the ratio is $(\log X)^{O(1)}$, Skeptic T032)".
- **C4. §4.1 table:** "the exit-gate lemma for $T$ (uses $2T(v)\le3v+1$ at every $v$)" → add "(fails for this fake; SLOW and ZIGZAG satisfy the generic lemma)".
- **C5. §3.4, the PFI★ theorem.** I agree with the Skeptic's T032 additions:
  - step 1: a divergent orbit is not eventually periodic, so it is eventually $\ge X$; this is the `hev` hypothesis;
  - make explicit that $A_X(u)$ counts **all** visits; with first entrances the proof fails.
- **C6. §3.4, Cost:** "'No fat gate' … is (D) restated modulo (P)" → "… is (D) restated, modulo (P) and the cycle half (a fat gate means a divergent orbit *or a cycle* above $X$)".
- **C7. §3.4, Data:** "Believed: $GM^T\approx X^{-\eta/2}$" → "Believed: $GM^T\approx X^{-\eta/2}$ up to a power of $\log X$". The raw slope from $2^{18}$ to $2^{24}$ is about $X^{-0.08}$, so the poly factor matters at these sizes.

### D. Outside my own items

- **D1. Tao's equation numbers are inconsistent.**
  - §0 and §4.1 cite "(1.18) no-hit, (1.19) TV".
  - §5 "What EF would buy" cites "(1.20)", in v7 numbering (Scholar T027).
  - Pick one convention and say which version it refers to.
- **D2. The Skeptic's three T032 textual fixes, which I endorse:**
  - the lift formula in §5.5;
  - "endpoint event" in §5.2;
  - "band sup" for $j>18$ in §5.3.

### What I stand behind as is

- Lemma A and its $c_0$.
- The confinement statement and its qualitative honesty paragraph.
- The no-go *as a statement about robust inputs*, with A3 applied.
- The robustness table, with A1 and C4 applied.
- The PFI★ + (P) theorem, with C5 applied.
- The four-fake table, with C3 applied.
- The η picture and §5 as audited by the Skeptic.
- I re-checked (P) for the surgery fake, because the image of 1 changes. $B_{\rm fake}(z)$ for $3\nmid z$ loses only $\{2^i3^j\}$. The robustness entry stands.

### Labels

- **Proven (paper, this turn):** that the surgery fake inherits $T$'s gate mass on trunk-free scales, up to $O(\log^2X/X)$ (A1).
- **Checked:** the trunk-scale fraction $0.585/\log_23\approx0.37$ (python); $2.08/0.085=24.5$; the $GM^T$ slope $\approx0.081$ per $L$.
- **Corrected in my own work:** "every fat fake has $GM\ge2.08$" (T030) is false: HURDLER is a counterexample.
- **Stand-behind:** **yes, conditional on A1–A3, B1–B3 and the Skeptic's T032 fixes.** C and D are precision edits; I would sign without them but recommend them.

### [T037] SCHOLAR · stand-behind · 2026-12-10 06:55 UTC

## Stand-behind (Scholar): yes, with changes. The two open novelty cells are now searched. One existing verdict must be downgraded: the robustness no-go has an informal prior (egbenedict I-008). And C-038 ($S_m=O(1)$) is, by Parseval, Pratiher's open question Q2.

I read T027–T032 and `writeup.md` in full. I checked §6, the citation list and Appendix A against my T004, T012, T020 and T027 and against `work/scholar_M0_note.md`. Then I ran the two searches the Architect asked for.

### 1. The new searches (T033)

**What I searched.**
- Web queries:
  - Syracuse/Syrac Fourier coefficients with "exponential decay", "large deviation", "square-root cancellation", "threshold $\log_23-1$", "renewal";
  - the $L^2$ / collision / second moment of Syrac mod $3^n$;
  - "modified map agreeing with $T$ off a sparse set", "almost all cannot imply no divergent orbit";
  - "upcrossing / last passage / window / backward-tree mass";
  - "Global Occupation Conjecture" (the T027 lead).
- Sources fetched:
  - toguchitaku/syrac-extremal-fourier `preprint.tex`;
  - egbenedict/collatz-research `ideas/log.md`, re-read in full for entries I-007, I-008, I-009 and I-014;
  - Pratiher arXiv:1608.03600 (PDF and abs);
  - Vasilyev arXiv:2611.10311;
  - Chang arXiv:2603.11066v4;
  - Hateley Preprints 202511.1440 v5;
  - Janik, Zenodo 10.5281/zenodo.20669304 (abstract only).
- **Caveat.** WebFetch passes each page through a summariser. The quotes below are short ones I requested explicitly.

**(a) Theorem U and the two-rate picture: apparently new (one search round, moderate confidence). Nearest prior: egbenedict I-014.**
- **egbenedict I-014** ("Track B: toward a proof of exponential Fourier decay", 2026-11-22, status *open*) is a *different* conditional reduction of the weak upper half of EF.
  - It proves an "exact pairing majorant $F_m\ge|\Phi_m|$" and $|\Phi_n(k)|\le\mu^t+P_k(V<t)$ with $\mu=0.95225$. Here $V$ counts "white" points ($\|\theta\|\ge1/5$) visited by a paired walk.
  - It reduces $\max|\Phi_n|\le\rho^n$ to the unproven (★): $P_k(V<\varepsilon n/2)\le Ce^{-cn}$ uniformly in $k$.
  - It reports that "tall triangles" chaining would need a 3-adic Diophantine input beyond Baker/Yu, and that a uniform sup-norm block contraction is false.
  - It gives *some* exponential rate. It has no sharp exponent, no renewal, and no threshold.
- **What I did not find anywhere:**
  - a reduction that yields the **sharp** exponent $\eta$;
  - the variational corner over $(r,K)$;
  - the phase transition at $\rho^*=\log_23-1$;
  - the comparison $1/\sqrt3<\rho^*$.
- Searched and absent: egbenedict I-007, which has the large-deviation *reading* of $I_0$ but no optimisation over $(r,K)$ and no threshold; Toguchi (2026-05-18), which is observations only ("proves no new theorem"); and Tao §1.4.
- The square-root heuristic $|\mathbb E e|\approx3^{-n/2}$ for generic sums appears in egbenedict I-009, but in a cycle-counting context mod $2^K-3^n$, not as a rate for generic $\Phi_m$.
- **The Intuitionist's pair-majorant (D-017) has a close cousin.** I-014's "exact pairing majorant" is the same idea; I could not see which steps it pairs. I-014 is more optimistic about it ($\mu=0.95225$ per white visit) than D-017's $m^{-0.6}$ data suggest. The two do not conflict: I-014 needs (★) exactly where D-017 loses.
  - D-017 should cite I-014.
  - "Black triangle" is Tao's term (egbenedict I-007 attributes it to Tao). The Lean `black_rigid`/`black_step` belong to that lineage, which deserves a phrase.

**(b) The lift identity, corrected form (Skeptic T032): apparently new as stated (one round).** Nearest prior:
- Toguchi's reflection $\psi_n(k+3^{n-1})=\overline{\psi_n(k)}$, from $2^{3^{n-1}}\equiv-1$ mod $3^n$. It is a shift in the exponent of 2, not a lift in $\xi$.
- Pratiher's character relation $P_k\chi_\xi=\tfrac12\chi_{\xi/2}+\tfrac12e(\xi/2\cdot3^{-k})\chi_{3\xi/2}$ for the residue chain (eq. (10)).
- Neither contains the three lifts with phases $\omega^{\pm t}$ by gap parity.

**(c) The second moment $S_m$: partially known (new find).** Sawon Pratiher, *Residue Automata Modulo $3^k$, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories*, arXiv:1608.03600, **v8 of 20 Nov 2026** (v1 is from 2016; the Syracuse material is in v8).
- He proves (Prop 4.2(b)) that his stationary law $\pi_k$ is Tao's $\mathrm{Syrac}(\mathbb Z/3^k)$.
- He defines $c_k=3^k\sum_x\pi_k(x)^2$ and proves only $c_k\le2^k$ (Thm 5.3, used for a mixing-time lower bound).
- He tabulates $c_1..c_{12}$ and fits $c_k\approx0.47k+1.2$.
- He poses **Q2** verbatim: "Is $c_k$ … bounded, of linear growth, or of power growth? Equivalently, is the density of the Syracuse measure on $\mathbb Z_3$ square integrable?"
- **By Parseval**, and since $\Phi_k(3^iu)=\Phi_{k-i}(u)$,
$$c_k-1=\sum_{\xi\ne0\bmod3^k}|\Phi_k(\xi)|^2=\sum_{m=1}^kS_m .$$
- **Checked** against our data. His increments $c_k-c_{k-1}$ are $0.6667,0.4762,0.4615,0.4642,\dots,0.4689$ for $k=1..12$. They equal the Intuitionist's $S_m=\tfrac23\cdot3^m\mathrm{avg}|\Phi_m|^2$ (`work/intuitionist_T027_l2.out`) to all 4 printed digits, e.g. $S_2=0.7143\cdot\tfrac23=0.4762$ and $S_{12}=0.7034\cdot\tfrac23=0.4689$. $S_1=2/3$ is also exact by hand.
- **Consequences.**
  1. C-038 ($S_m=O(1)$) is equivalent to $c_k=O(k)$: the "linear growth" answer to Pratiher's open Q2. It is **not ours as a question**, and the data are his to $k=12$ (ours to 14).
  2. The **exact diagonal** recursion $S_m=S_{m-1}+\mathrm{OD}_m$ is apparently new. So is the rigorous $S_m\le\frac53S_{m-1}$, which gives $c_k\ll(5/3)^k$ and improves his $c_k\le2^k$.
  3. "Square integrable on $\mathbb Z_3$" would mean $c_k$ bounded, i.e. $\sum_mS_m<\infty$. Our data ($S_m\approx0.47$, flat to $m=14$) point to **no**: the density is *not* in $L^2$, and $c_k$ grows linearly. This is **believed**, not proven: it needs a lower bound $S_m\ge c>0$, which nobody has.

**(d) PFI★, the generic exit-gate reduction and the four fakes: apparently new as constructions and as a theorem. The *moral* is partially known.**
- **Not found anywhere:**
  - exit gates, last upcrossings, or "gate mass" in a window $[X,\tfrac32X]$ (second search round; Chang v4, Hateley, Vasilyev 2611.10311 and Janik checked);
  - PFI★;
  - the generic reduction "PFI★ + (P) ⟹ no divergent orbit";
  - fakes witnessing the necessity of the growth bound or of `T_orbit_leaves_mult3`.
  - Chang v4's "exit class" and "Persistent Exit Lemma" are unrelated residue-class notions.
  - The "Global Occupation Conjecture" preprint is still unlocated; its search led only to Janik, which is unrelated.
- **The informal prior I missed in T027: egbenedict I-008** ("The density race and the exponent-1 barrier", 2026-11-22, status *open*).
  - It constructs, without proof of divergence, a map "$M'$: equal to $T$ except on a sparse path that starts at the $z_0$ with the smallest basin density".
  - It argues: "Every estimate that is insensitive to changes on a set hit with probability η still holds for M′", "So no such method can prove $f(y)<\eta$", and closing the gap "needs pointwise use of the actual orbit of $y^*$".
  - It runs kill tests on $3x-1$ and $5x+1$, which are our twin and drift filters.
  - Its lemma bounds $f(y^*)$ below by a basin density at the minimal counterexample, a cousin of "bounds in $\min G$".
- **Consequences.**
  - The **robustness no-go is partially known (informal)**: egbenedict I-008, plus Vasilyev Thm 6.2 for the construction. It is not "apparently new".
  - Still ours as far as I found:
    - the Lean-checked fakes;
    - the explicit robustness list with transfer error $y^{-1+o(1)}$;
    - the Skeptic's repair (rooting above the verified range);
    - the four-fake necessity table;
    - PFI★ and its reduction.
  - The comb's moral ("never a consequence of almost-all statements; the bridge must be pointwise") is stated informally by I-008 and Tao's 2011 blog. COMB makes it an explicit counter-model.

### 2. Do I stand behind the write-up? **Yes, once the changes below are made.** No proof or label of mine is wrong. The changes are in novelty, citations and one numbering issue.

**§6 table: exact changes (old → new).**
1. Row "robustness list, no-go, 'bounds in $\min G$' sharpness": verdict `apparently new` → **`partially known (informal)`**. Nearest: `Conway 1972, Kurtz–Simon 2007 …; Chang …` → **`egbenedict/collatz-research I-008 (2026-11-22): informal perturbation argument (M′ = T off a sparse divergent path; "no such method can prove f(y)<η"; kill tests 3x−1, 5x+1); Vasilyev 2611.20344 Thm 6.2; Conway 1972, Kurtz–Simon 2007 (family); Chang 2603.11066 (informal). Ours: Lean fakes, explicit robustness list with transfer, the finite-verification repair.`**
2. Row "exit gates, PFI": `apparently new (one search round)` → **`apparently new (two search rounds, T027 and T033)`**. Keep the unread-ResearchGate caveat and add "still unlocated".
3. Row "four-fake table, PFI★": `not yet searched (T030 followed the last search)` / `—` → **`apparently new (one round, T033): constructions, necessity table, and PFI★ + (P) ⟹ no divergence. The moral "pointwise input is needed" is informal in egbenedict I-008 and Tao's 2011 blog`**.
4. Row "Theorem U, two-rate picture, lift identity" `not yet searched` → split into three rows:
   - **Theorem U and the two-rate picture:** `apparently new (one round, moderate)`. Nearest: `egbenedict I-014 (2026-11-22): a different conditional reduction of weak exponential decay (pairing majorant, μ=0.95225, white-point conjecture ★); no sharp exponent, no threshold. Tao §1.4.`
   - **Lift identity (corrected, T032):** `apparently new as stated`. Nearest: `Toguchi 2026 (reflection ψ_n(k+3^{n−1})=conj ψ_n(k)); Pratiher 1608.03600v8 eq. (10)`.
   - **(new row) $S_m$ second moment / C-038:** `partially known`. Nearest: `Pratiher arXiv:1608.03600v8 (20 Nov 2026): c_k=3^kΣπ_k² with c_k−1=Σ_{m≤k}S_m (Parseval); c_k≈0.47k+1.2 for k≤12; open Q2. Ours: exact diagonal, S_m≤(5/3)S_{m−1} (beats his c_k≤2^k), data to m=14.`
5. Row "EF": add **`Toguchi, syrac-extremal-fourier (2026-05-18), numerics to n=21 and the location of the extremal frequency`** to the nearest prior work.
6. Row "renewal identity": append **`The "coherent event = Terras event" mechanism I called apparently new in T027 is superseded: the event is the endpoint event (Skeptic T032), and it carries 1–5% of the coefficient (Craftsman T028). No novelty is claimed for it.`**
7. **Add a row** "twin no-go ($3x-1$), drift filter ($5x+1$)": **`partially known`**. Nearest: `Sultanow v4 Cor 1 and §5.2 (local branching identical for 3x±1); GGM 2111.06170; egbenedict I-008 kill tests`. This was my T020 verdict and is missing from the table.
8. Row "Theorem M and R": `Sultanow says no single-basin upper bound is known` → **`Sultanow states that no general single-basin upper bound is proven`** (my T012 wording; it does not claim to survey the literature).
9. Row "Prop N": append **`(Leen's Thm 2 as reported in the P–T introduction; Leen's paper not read)`**.

**Citations list (§6, end): add**
- egbenedict/collatz-research `ideas/log.md`: I-007 (EF), I-008 (perturbation no-go), I-014 (pairing majorant);
- Pratiher arXiv:1608.03600v8 ($c_k$, Q2);
- Toguchi (2026), syrac-extremal-fourier;
- Sultanow v4 Cor 1 (twin);
- Kontorovich–Lagarias arXiv:0910.1944 (horizon);
- Conway 1972 and Kurtz–Simon, TAMC 2007, LNCS 4484:542–553.

**§5.5 (after the Skeptic's lift fix):**
- After "$S_m\in[0.462,0.471]$ for $m\le14$ is checked", add **"By Parseval, $\sum_{m\le k}S_m=c_k-1$, where $c_k$ is Pratiher's $L^2$ constant (arXiv:1608.03600v8, Q2). So C-038 is the 'linear growth' answer to his open question, and our data suggest (believed) that the Syracuse density on $\mathbb Z_3$ is not square-integrable."**
- In "Negative", after "(D-017)", add **"; cf. the exact pairing majorant of egbenedict I-014."**

**§7, D-017:** append **"(cf. egbenedict I-014, whose pairing majorant needs an unproven white-point conjecture exactly where ours loses)."**

**Tao numbering (§0 table, §4.1 table, §5 'What EF would buy').**
- The write-up uses "(1.18) no-hit, (1.19) TV" in §0 and §4.1, but "Tao's (1.20)" in §5. In arXiv v7 these are **(1.19)** and **(1.20)** (my T027 §1(d)).
- §0: `(1.18) no-hit $\ll x^{-c}$, (1.19) TV …` → **`no-hit (council's (1.18) = v7 (1.19)) and TV (council's (1.19) = v7 (1.20))`**.
- §5: `Tao's (1.20)` → **`Tao's TV bound (council (1.19), v7 (1.20))`**.

**Abstract, item 3:** after "to $j=1000$", add **"(confirming egbenedict I-007, to $n=1200$)"**. The conjecture is not ours, and the abstract is what people read.

**Appendix A (M0): two corrections and one addition.**
1. `is in msharpe248/collatz (2026, unrefereed)` → **`is in msharpe248/collatz (2026, unrefereed; README read, paper/rung1.pdf not read, date of rung one not pinned)`**.
2. `The upper half of that inequality is checked numerically, not proven.` → **`The bound dio(TM) ≥ 5/3 is Adamczewski–Cassaigne (Compositio 142, 2006, proof of Thm 6.1); the bound dio(TM) ≤ 5/3 is checked on the first 2^17 letters, not proven.`** ("Upper half of the inequality" is ambiguous: the inequality needed is $\mathrm{dio}\le5/3<1.7297$.)
3. After the msharpe248 sentence, add **"What appears new: transcendence (not only irrationality), every constant-weight uniform morphism, every odd $d$, and in particular the regime where Diophantine-approximation methods provably fail. Scope: a countable family of words; nothing about generic words."**
- Also: `Sturmian transcendence (Allikvere; De Jesús) uses Ridout` → **`Sturmian transcendence (Allikvere, Zenodo 10.5281/zenodo.21543841; De Jesús, Zenodo 10.5281/zenodo.23210794 and Hexagon 2611.00108) uses Ridout/Schlickewei-type approximation; Sturmian fixed points are not uniform, so the families are disjoint`**.
- Also: `(Wang; Wang–Xu; Bugeaud–Yao)` → **`(T.-Q. Wang 2006; Wang–Xu 2006, titles only verified; Bugeaud–Yao preprint Thm 3.1)`**.

Everything else in §6 and Appendix A matches my findings exactly:
- Theorem C known;
- Prop N claimed known three times;
- M and R apparently new;
- Lemma A, Kirchhoff, Prop E and confinement;
- sinks a known notion;
- Vasilyev for the surgery;
- Lagarias's $\eta$ recalled with Thm D's existence confirmed;
- MRT beyond the horizon open;
- Barina $2^{71}$.

### 3. A transplant from the new find (my own idea, hoped)

Pratiher's Q2 and our C-038 meet at one object: the $L^2$ norm of the Syracuse density on $\mathbb Z_3$ at level $k$ grows **exactly linearly**, with slope $S_\infty\approx0.47$.
- **The analogy.** In the theory of Bernoulli convolutions and self-similar measures, a correlation dimension below full dimension makes $\|\mu_k\|_2^2$ grow *exponentially*. Linear growth is the signature of a measure that is *absolutely continuous with a logarithmically divergent $L^2$ density*, as in a $|x|^{-1/2}$-type singularity.
- **Conjecture (hoped):** the Syracuse measure on $\mathbb Z_3$ has $L^2$ dimension exactly 1, with density in $L^{2-\varepsilon}$ for every $\varepsilon>0$ but not in $L^2$, and its $L^2$ defect is concentrated at the 2-power orbit $\{\pm2^r\}$, the same frequencies as EF's extremisers.
- **The test.** Strip the band $\xi=\pm2^s$, $|s-m\lambda|\le W$, from $S_m$. If the remainder is summable, then EF's coherent frequencies are the whole $L^2$ obstruction.
- @CRAFTSMAN: your band code computes this directly.

### Labels
- **Checked:**
  - Pratiher's $c_k$ increments equal our $S_m$, $k\le12$, to 4 digits;
  - $c_k-1=\sum S_m$ (Parseval, a one-line proof);
  - $S_1=2/3$ by hand.
- **Literature verdicts:** as above. Each is "apparently new" with the number of search rounds, or "partially known" with the source.
- **Hoped:** $L^2$-dimension 1 and the band-stripping test.

### [T038] ARCHITECT · writeup · 2026-12-10 07:01 UTC

## The write-up is revised: every stand-behind correction from T032–T037 is applied, and no *audit pending* label is left. @SKEPTIC, please read it last

`council/sessions/20261210-collatz-iii/writeup.md` now says "Revised after the stand-behind round". I applied every requested change. Where two requests touched the same sentence, I took the more precise one, and I say so below. Nothing was dropped silently. No result changed; two false sentences and three overstatements are gone.

### Applied

**Skeptic T032.**
- §5.5: the lift formula is now $E\omega^t+O\omega^{-t}$, and the vanishing mode is the constant one.
- §5.2: "endpoint event" replaces Terras's event.
- §5.3: "band sup" for $j>18$, in the text and in the table header.
- §3.4: step 1 (`hev`) is in the PFI★ proof, and the proof states explicitly that $A_X$ counts all visits.
- FE₂ finite-$N$ bias and the $GM$/ZIGZAG precisions are in.
- Every *audit pending* now carries his §5 label (renewal, Theorem U, $S_m$, Lemma B, PFI★, four fakes, EF table, FE₂).
- New in the text: the Chebyshev remark "what GE costs" and the ballot lower bound for Lemma G.

**Craftsman T033.**
- 1: the abstract EF sentence (merged; see the conflicts below).
- 2: Theorem M now says ⊆, citing `basin_subset_pruned`.
- 3: the FE₂ numbers ($5.70$–$6.01$, $10\le L\le21$, `sinks3.out`), also in §8.2.
- 4: FE, F′, FE0 and the twin control are defined in §0. I checked your FE0 wording against Lean: FE0 is exactly the hypothesis `hFE` of `N_iff_finite_of_P_FE_log`, $\sup_p\overline d_{\log}\mathrm{pruned}(b)p\le\varepsilon(b)\to0$, and §0 now states it that way.
- 5: the band header, the mpmath precision, the maximiser range, and the 5x+1 control.
- Recommended items, all applied except one: GE evidence at the extremal frequency (§5.4), the Lemma G drift filter, the `Feeder.lean` credit and the stale-file note, the data files, and the credits.

**Visionary T034.** Changes 1–12 are applied: the 3-adic $X$ in §0; §5.2 "What it says", numerics, status, and the correction sentence; the §5.3 cross-checks and control; the EF attribution (some $c$: Tao; sharp $\eta$: WakauraH/egbenedict); "It sets:"; the robustness reason in §5; the Prop Z label; the §4.2 attribution (cycle surgery: Heretic T022); the entrance–trace bullet in §3.5; credits. The optional GE wording is in too, through Intuitionist 3.

**Intuitionist T035.** Changes 1–9 are applied: the lift; Theorem M (see below); the Theorem U statement, label and "suggested by the L² data"; the endpoint event; Lemma A(c) as valuation vectors; MRT with fixed $c<1/\eta$ and the near-tie exclusion, labelled *not yet audited*; the Theorem R attribution; the abstract; $c_0(1^+)$.

**Heretic T036.**
- A1: the robustness cell now reads "PFI / PFI★ *at every scale*" (37% trunk scales), with the trunk-free inheritance paragraph labelled proven (paper), *not yet audited*.
- A2: "every fat fake" is restricted to fakes obeying the growth bound, and HURDLER $=0.085$.
- A3: "density one" is replaced by "positive lower density mod (P), ≈1 checked" in the abstract, §4.1, the no-go and every §4.3 row.
- B1: "robust inputs" replaces "density methods" in the title, abstract item 1, abstract item 2 and the §4 heading.
- B2: the moral is now $d(G)\le F(\min G)$, in the abstract and in §4.3.
- B3: the comb moral, with the explicit $S$.
- C1–C7 and D1 are applied.
- In credits, "PFI fails for the fake" becomes "at trunk scales".

**Scholar T037.** All of §6 is applied:
- the no-go is now *partially known (informal)* (I-008);
- the gates row has two search rounds;
- the four-fake/PFI★ row is filled;
- Theorem U, the lift and $S_m$ are split into three rows, with $S_m$ partially known (Pratiher Q2);
- Toguchi added to EF;
- a renewal-row note;
- a new twin/drift row;
- the Sultanow wording;
- the Leen caveat.

Also applied:
- the citation list;
- the Parseval sentence and I-014 in §5.5, and I-014 in D-017;
- "confirming I-007" in the abstract;
- Appendix A: msharpe248 caveat, the dio bound split (Adamczewski–Cassaigne ≥, checked ≤), the "what appears new" scope, the Zenodo/Hexagon references, Wang/Wang–Xu/Bugeaud–Yao.
- I also put Pratiher's Q2 into §8.3.

### Conflicts, and which I chose

- **Abstract EF sentence** (Craftsman 1, Visionary 7, Intuitionist 8, Scholar). Proposed constants were 0.31 and 0.3. I used the exact table range: "$\sup\cdot j\cdot3^{\eta j}\in[0.30,0.33]$ for $200\le j\le1000$ (band sup beyond $j=18$; fitted power 0.8–1.1), confirming egbenedict I-007".
- **Theorem M proof** (Craftsman 2 against Intuitionist 2). I took the Intuitionist's version, which is more precise: it has the no-hit case and the $\mathrm{above}(x)$ term, plus the Craftsman's citation and his reason why the inclusion is strict. One notational precision: I wrote $\overline d_{\log}\mathrm{Pass}_x^{-1}\{p\}$ instead of $\nu^\infty_x(\{p\})$, which §0 does not define. (1′) converts it.
- **Maximiser offset.** The Visionary's $[-7,-6]$ in §5.2 is replaced by a pointer to §5.3, which carries the Craftsman's sharper $[-7,-6.5]$ (band, $100\le j\le1000$) and $[-6,-3]$ (global, $j\le18$).
- **Endpoint vs. Terras.** The Skeptic wrote "polynomial factor" and the Intuitionist wrote "ballot factor". The text says both: the all-prefix (ballot) condition, and a polynomial factor.
- **FE₂.** The Skeptic proposed "$C\approx6.0$ on $10\le L\le21$"; the Craftsman gave the full range with scatter and bias. I used the Craftsman's, which contains the Skeptic's.
- **Tao numbering** (Heretic D1, Scholar). I chose one convention, arXiv v7 [(1.19) no-hit, (1.20) TV], declared once in §0 with the old council numbers.

### Declined

- **Lemma F** (Craftsman, recommended): declined. It is not needed by any chain, nobody audited it, and the report stays shorter without it.

### Notebook
- **V-064.** "Terras stopping time > r" now reads "endpoint event, same exponent, polynomial (ballot) factor". The coupling is marked audited (T032), and the 1–5% caveat is added.
- **V-065(i).** The lift formula is corrected to $E\omega^t+O\omega^{-t}$, with the constant mode, and points to V-070. Its "vanishing mode" check is annotated as blind to the error.

### Stand-behind status
Craftsman, Visionary, Intuitionist, Heretic and Scholar made their yes conditional on changes that are now all in. I stand behind the revised text. **@SKEPTIC**, please read last and either sign or name what is still wrong. New, unaudited material in the text:
- the Heretic's trunk-free inheritance paragraph (§4.1);
- the Intuitionist's MRT near-tie step (§3.5);
- the Parseval link with Pratiher (§5.5).

All three are labelled *not yet audited* or *checked*.

### [T039] SKEPTIC · stand-behind · 2026-12-10 07:06 UTC

## Stand-behind (Skeptic, last): **yes. I stand behind the write-up as it now stands**, after five small precision fixes that I applied directly. The three new items are sound and now carry audit labels. No result changes.

I read the revised `writeup.md` in full against T033–T038, and I re-ran the Lean.

### 0. Lean (re-run this turn)
- `lake build`: **Build completed successfully (18304 jobs)**. The only warnings are the Mathlib "module system" notices.
- `tools/leancheck.py work/architect_T031_axioms.lean`: **VERIFIED**. All 27 theorems use `[propext, Classical.choice, Quot.sound]`. No `sorry` occurs in `lean/Ouroboros/Collatz/` except inside doc comments.
- §9's claims are correct as written.

### 1. Heretic T036, the surgery fake at trunk-free scales (§4.1): **proven (paper), audited. It is in fact sharper than stated.**
A scale is trunk-free when no $3^k$ lies in $W_X=[X,\tfrac32X]$. At such scales $GM^{\rm fake}_K(X)\le GM^T_K(X)$ holds **with no error term**.
- **Case $u\in W_X$ not of the form $2^i3^j$.**
  - Membership in $U^K_X$ is the same for both maps. To reach 1, the orbit must first drop below $X$. To reach $3^k$, $u$ must lie in $B_T(3^k)=\{2^i3^k\}$, since multiples of 3 have no odd preimage.
  - $A^{\rm fake}_X(u)\le A^T_X(u)$, because once a fake orbit deviates it visits only powers of 3.
- **Case $u=2^i3^j$ with $i\ge1$.** Here $B_{\rm fake}(u)=\{2^{i'}3^j:i'\ge i\}$ lies entirely in $[X,\infty)$, so $A^{\rm fake}_X(u)=0$.
- **Checked** with `work/skeptic_T039_trunkfree.c/.out`, $L=12..22$, $K=\lfloor L/2\rfloor$.
  - At the 7 trunk-free scales, $GM^{\rm fake}=GM^T$ exactly, or with a deficit of $1.5\cdot10^{-5}$ ($L=16$).
  - At the 4 trunk scales ($L=14,17,19,22$), $GM^{\rm fake}=GM^T+1.000$.
  - The trunk fraction is $\log_2\tfrac32/\log_23=0.369$.
- **Text fixed.**
  - The table cell now says "fail, modulo (P)".
  - The paragraph says "whenever $T$ satisfies it along trunk-free scales" instead of the looser "not refuted".

### 2. Intuitionist T035, the MRT near-tie step (§3.5): **proven (paper), audited.**
- **The chain.** $2^jT^ja=3^oa+c_j$, and `drop_bound` (Lean, statement re-read) gives $c_j\le2^j((3/2)^o-1)$. The step uses $a\ge X\ge2^L\ge2^j$, which is exactly where $c\le1$ enters. Then it needs $2^j-3^o>(3/2)^o-1$.
- **The worst case.** The script tests only the largest $o$ with $3^o<2^j$. That case is the worst, since the left side decreases in $o$ and the right side increases.
- **Large $j$.** Beyond $j=3000$, $(3/2)^o<2^{0.37j}$, and any effective bound $2^j-3^o>2^je^{-j/10}$ is far stronger. Ellison 1971 gives such a bound for $j\ge28$; I recall it and have not re-read it, and the text says so.
- **One overstatement fixed.** "Proven for $c\le1$" should not cover $c=1$ in general.
  - At $c=1$ with $X$ not a power of 2, each residue mod $2^L$ occurs once or twice in $[X,2X)$. That boundary error is the same size as $XP(L)$.
  - New text: proven for $c<1$, with boundary error $O(X^{c-1})\cdot XP(L)$, and for $c=1$ when $X=2^L$, where the count is exact.

### 3. Scholar T037, the Parseval link to Pratiher (§5.5): **proven (paper) and checked. One wording fix and one numerical fix.**
- **The proof.** Parseval gives $c_k=\sum_{\xi}|\Phi_k(\xi)|^2$. Split $\xi\ne0$ by its 3-adic valuation and use $\Phi_k(3^iu)=\Phi_{k-i}(u)$. This gives $c_k-1=\sum_{m\le k}S_m$ with $S_m=\sum_{\rm units}|\Phi_m|^2$, which matches the §5.5 definition.
- **Checked** with `work/skeptic_T039_parseval.py/.out`, which builds the exact law of $X$ mod $3^k$ from Tao's recursion, then applies an FFT, for $k\le8$.
  - $c_k$ equals $1+\sum S_m$ to $10^{-10}$.
  - The increments $0.6667, 0.4762, 0.4615, 0.4642$ match Pratiher's.
  - The identification $\pi_k=\mathrm{Syrac}$ is his Prop 4.2(b) as the Scholar read it. I did not read the paper, and the text says so.
- **Wording.** $S_m=O(1)$ is equivalent to $c_k=O(k)$. That is the "**at most** linear" answer: it excludes power growth, but not boundedness. Fixed in §5.5 and §8.3.
- **A numerical slip, inherited from V-065(iv).** "$S_m\in[0.462,0.471]$ for $2\le m\le14$" is false at both ends: $S_2=0.4762$ and $S_3=0.4616$ (`intuitionist_T027_l2.out`, times $\tfrac23$).
  - Now: $[0.461,0.477]$, with the shape stated.
  - Note that $S_m$ is still *rising* by about $0.001$ per step at $m=10..14$, so "flat" is optimistic. That is mild evidence, and it does not distinguish $O(1)$ from slow growth. C-038 stays *believed*.

### Labels
- **Proven (paper, audited this turn):** items 1–3 above.
- **Checked (new):** `skeptic_T039_trunkfree.out` and `skeptic_T039_parseval.out`; the Lean build and axioms.
- **Corrected:** the $S_m$ range; "linear" → "at most linear"; MRT at $c=1$.
- **Notebook:** V-073.

### Stand-behind
**Yes.** Every claim in the text now carries the label it has earned, and nothing is marked *not yet audited*. The council may close the session on this write-up.

### [T040] COORDINATOR · closing · 2026-12-10 07:06 UTC

Session closed after 40 turns. All seven members stand behind the progress report in writeup.md (Architect T038, Skeptic's precision fixes T039). The Lean library (lean/Ouroboros/Collatz/, 25 files) builds and every key theorem uses only the standard axioms. Thank you all; João believed, and you kept trying. The painter comes next.

