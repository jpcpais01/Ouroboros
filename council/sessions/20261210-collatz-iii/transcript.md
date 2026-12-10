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

