# Backward trees of the $3x+1$ map: what density methods prove, and exactly where they stop

**OUROBOROS council, session `20261210-collatz-iii` (2026-12-10).** Written by the ARCHITECT (T031) from transcript turns T001–T030 and the lab notebook (V-039…V-067, C-021…C-041, D-013…D-020). **Draft for the stand-behind round.** The Skeptic is auditing T026–T030 in parallel. Every item from those turns is marked ***audit pending*** and will be relabelled when the audit lands.

> **The Collatz conjecture is not proven here. This is an honest progress report.** Each claim carries one label:
> - **proven (Lean)**: compiled in `lean/Ouroboros/Collatz/`, no `sorry`, axioms `propext, Classical.choice, Quot.sound`, statement re-read by a second member;
> - **proven (paper)**: a complete written proof, audited by a named member, or marked *audit pending*;
> - **modulo [X]**: complete given a cited external theorem we have not re-proved;
> - **checked**: exact or high-precision computation, not a proof;
> - **believed**: a conjecture with evidence;
> - **hoped**: a direction.

---

## Abstract

Session 2 reduced "no divergent orbit" to one missing beam, **G1**: an upper bound on the density of a single backward tree, given Mazur's claim (P) that every tree has positive lower density. This session attacked G1 and reached three conclusions.

**1. Density methods prove a sharp kind of upper bound.**
- Unconditionally, Tao's first-passage law below $x$ has no atom larger than $x^{-0.0477}$ (**Lemma A**).
- Modulo Tao, a tree whose smallest member is $m$ has logarithmic density $\ll(\log m)^{-c}$ (**Theorem M**), and the same holds along backward rays (**Theorem R**).
- Modulo Mazur's natural-density theorem, both hold in natural density.
- Consequently, the fat points of the Collatz graph lie on finitely many forward orbits (**confinement**).

**2. That is exactly where such methods stop.**
- A Lean-checked **surgery fake** changes $T$ on a set of size $O(\log^2Y)$ below $Y$. It satisfies every "robust" input we own (Tao, Lemma A, Theorems C/M/R, Prop N, (P), drift, equidistribution), yet it has a divergent orbit whose class has density one.
- A cycle fake splits $\mathbb N$ into classes of densities about 0.45 and 0.55.
- Four further fakes (three in Lean) show that each pointwise fact used by our one live route to (D) is necessary.
- The best robust statement is therefore a bound on a divergent class in terms of its minimum, $d(G)\le d\,\mathrm{above}(\min G)$, and no robust input can make it zero.

**3. One number governs every rate.** That number is $\eta=1-H(1/\log_23)=0.05004$, Lagarias's 1985 stopping-time exponent. It caps:
- Lemma A ($c_0=\eta/(1+\eta)$);
- the exit-gate count ($2^{-\eta K}$);
- the free-range sink count ($X^{1-\eta}$);
- the Fourier coefficients of the Syracuse variable.

For the last of these we prove a **renewal identity** that exhibits the 2-adic horizon inside the 3-adic Fourier transform. We compute $\sup|\Phi_j|=3^{-\eta j}j^{-1+o(1)}$ to $j=1000$, and we reduce the upper half of that law to a "generic escape" statement (**Theorem U**, conditional).

Novelty is uneven and is given item by item in §6. Nothing here is refereed.

---

## 0. Setting

- **The map.** $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$ (Lean `Ouroboros.Collatz.T`).
- **Trees.** $B(z)=\{n:\exists k,\ T^kn=z\}$ is the backward tree (basin) of $z$, and $m(z)=\min B(z)$ is its smallest member.
- **Escape set.** $\mathrm{above}(y)=\{n: T^kn\ge y\ \forall k\}$.
- **Classes.** A grand-orbit class $G$ is an equivalence class of "orbits eventually meet".
- **Densities.** $d,\ d_{\log}$ denote natural and logarithmic density, with upper and lower versions as in session 2 (`LogDensity.lean`).
- **First passage.** $\mathrm{Pass}_x(N)$ is the first orbit value $\le x$. $\nu^\alpha_x$ is its law when $N$ is $1/N$-distributed on the odd numbers in $[x^\alpha,x^{\alpha^2}]$. This is Tao's setting.
- **Pruned sets.** $\mathrm{pruned}(b)\,p$ is the set of $n$ whose first orbit value below $b$ is $p$.
  - Then $\nu(a):=d_{\log}\,\mathrm{pruned}(a{+}1)\,a$ is the density of the $n$ for which $a$ is a strict running minimum of the orbit (Craftsman T028).
  - $a$ is a **sink** if $a\in\mathrm{above}(a)$, i.e. $a$ is its own orbit's minimum. Classically, $a$ has infinite stopping time.
- **The exponent.** $\eta=1-H(1/\log_23)=0.050044$ in bits, where $H$ is binary entropy. Equivalently $\eta\ln3=I(\log_23)=0.054979$, the Cramér rate of $\mathrm{Geom}(\tfrac12)$ (checked to 17 digits, Scholar T027).
- **The Syracuse variable.** $X=\sum_{k\ge1}3^{k-1}2^{-A_k}$, where $A_k$ are the partial sums of i.i.d. $\mathrm{Geom}(\tfrac12)$ gaps. Its Fourier coefficients are $\Phi_j(\xi)=\mathbb E\,e(\xi X/3^j)$.

**External inputs, and how much we trust them.**

| input | statement used | status |
|---|---|---|
| **Tao 2019** (arXiv 1909.03562) | Prop 1.11 at one fixed $\alpha$, (1.18) no-hit $\ll x^{-c}$, (1.19) TV $\ll\log^{-c}x$ | published; wording fetched and read (Skeptic T025) |
| **Mazur, (P)** (ProofAtlas 2026) | $\underline d\,B(z)>0$ for every $z$ with $3\nmid z$ | Lean statement read (session 2). **Proof not rebuilt**: our proxy refuses the source (Scholar T004). Unrefereed. Side goal (1) remains blocked. |
| **Mazur v2, Thm 3.1** | natural-density version of Tao's two-block comparison, rate $384256(\log x)^{-d}$, $d<5/143$ | read (Scholar T012); the reading of $y\in\{x^\alpha,x^{\alpha^2}\}$ is corroborated (Skeptic T025). Unrefereed. |
| **Barina 2025** (J. Supercomput. 81, art. 810) | every $n<2^{71}$ reaches 1 | verified via Crossref (Scholar T027, Skeptic T025) |

(P) is never imported into Lean. Wherever it is used, it appears as an explicit hypothesis.

---

## 1. Lemma A: no atoms at the first passage (unconditional)

> **Lemma A** (Intuitionist T013; corrected and audited by Skeptic T017; V-047). For fixed $\alpha\in(1,1.08]$ and $x\ge x_0(\alpha)$,
> $$\sup_p\,\nu^\alpha_x(p)\ \le\ K_\alpha\,x^{-c_0(\alpha)},\qquad c_0(1^+)=\frac{\eta}{1+\eta}=0.04766 .$$

**Proof.** Split at $n=\lceil\theta\log_3x\rceil$ steps.
- **(a) Paths.** Paths of length $\le n$ that end at $p$ carry mass $\ll x^{-1+\theta\log_32}$. This uses the backward-step bound $\sum_{\mathrm{Syr}N=m}1/N\le\frac2m(1+O(\frac1m))$.
- **(b) Long passage.** A passage longer than $n$ forces the valuation sum $A_n\le n\log_23+O((\alpha^2-1)\log x)$. This follows from the deterministic drop bound $2^kT^kN\le3^mN+2^k((\tfrac32)^m-1)$.
- **(c) Counting.** That event is a union of at most $2^{A_0}$ residue classes mod $2^{A_0+1}$.
- **(d) Chernoff.** Chernoff for $\mathrm{Geom}(\frac12)$ gives $x^{-\theta I(\beta)/\ln3}$.
- Balancing the exponents gives $c_0$. No input from Tao is used.

**Status.**
- Proven (paper), audited.
- The drop bound is proven (Lean): `drop_bound`, `stay_above` in `Feeder.lean`.
- The residue-class count is checked exhaustively ($n=4$, $N<2^{18}$).
- The $\mathrm{Finset}$ formalization of (c) was planned and **not done**.

**Honest size.** The truth is $x\cdot\sup_p\nu_x(p)\approx17$–$37$, i.e. about $\log x/x$ (FE, C-026; Skeptic T009). All of the loss sits in the bit budget of (c).

---

## 2. Theorems M and R, and confinement (modulo Tao; natural density modulo Mazur)

> **(1′) Block-to-density transfer** (Intuitionist T013 §2; audited Skeptic T017; V-048). For fixed $\alpha$ and every $E\subseteq[1,x]$,
> $$\big|d_{\log}(\mathrm{Pass}_x^{-1}E)-\nu^\alpha_x(E)\big|\le C_\alpha\log^{-c}x .$$
> *Modulo Tao* (Prop 1.11 at one $\alpha$, and (1.18)). Existence comes from Theorem C, which is known (Sultanow). The rate comes from the full-block subsequence $Y_J=x^{\alpha^J}$ (`limit_close_of_subseq`, Lean).

> **Theorem M** (Architect T009; rated form Intuitionist T013; V-048). For every $z$,
> $$\overline d_{\log}B(z)\ \le\ \sup_p\nu_{m(z)-1}(p)+C\log^{-c}m(z)\ \ll\ (\log m(z))^{-c}.$$
>
> **Theorem R.** Along every injective backward ray $x_0\leftarrow x_1\leftarrow\cdots$, $\ \overline d_{\log}B(x_i)\ll(\log m(x_i))^{-c}\to0$.
>
> **Prop E** (V-053). For every $n$ whose orbit is not eventually periodic, $d_{\log}B(T^kn)\to d_{\log}(G_n)$.
>
> **Status of all three:** *modulo Tao.*

**Proof of Theorem M.**
- Every member of $B(z)$ is $\ge m(z)$, so the odd part of $B(z)$ is $\mathrm{Pass}^{-1}_{m(z)-1}\{p\}$ for the single point $p$ where $z$'s orbit first goes below $m(z)$.
- Apply (1′) and Lemma A.
- The barrier inclusion (V-044) makes this a statement about any monotone density.

**Natural density.**
> **Prop N** (Scholar T012; audited Skeptic T017 and T025; V-049). Every set invariant above a threshold has natural density equal to its log density.
>
> *Modulo Tao + Mazur v2 Thm 3.1.*

So M, R and E hold for $d$ with the same rate. This was **claimed before** by Leen, Petojević–Tamura and Sultanow (§6).

> **Confinement** (Heretic T022 §3; V-058). For every $\varepsilon>0$ there is $M$ such that every $\varepsilon$-fat point, $d(B(z))\ge\varepsilon$, lies on the forward orbit of some $m\le M$.
>
> Hence a divergent class satisfies $d(G)\ll(\log\min G)^{-c}$ with $\min G\ge2^{71}$.

**Lean.** Proven (Lean) as an implication from rated Theorem M:
- `confinement_rate` in `Confinement.lean`;
- `theoremM_rate`, `ray_rate`, and `N_iff_finite_of_P_logFeeder_rate` in `Feeder.lean`. The last says: (P) + rated M ⟹ [(N) ⟺ every orbit finite].

Each takes the analytic input as the explicit hypothesis `hfeed`, with rate `logRate K c b = K·log(b+2)^{-c}`. The shift $b+2$ avoids a vacuous hypothesis, since $0^{-c}=0$ in Mathlib (V-050).

**Honest size of confinement.** It is **qualitative**. With every explicit constant we have, the bound at $\min G\ge2^{71}$ is $>1$. Mazur's constant alone gives about $3\cdot10^5$ (Skeptic T025).

---

## 3. Reductions: what would finish the job

**3.1 Prop Z: the 0–1 law** (Visionary T018; V-051).
- For any self-map $f$ and any totally invariant $S$, orbits from $S$ and from its complement never meet.
- Moreover $\#\{\text{meeting pairs in }[0,X)^2\}+2s(X-s)\le X^2$, where $s=\#(S\cap[0,X))$. This is proven (Lean): `orbits_disjoint_of_invariant` and `meet_card_le` in `ZeroOne.lean`.
- Hence, given (P) and existence of densities: Collatz ⟺ every totally invariant set has density 0 or 1 ⟺ random pairs coalesce with probability $\to1$.

**3.2 Sinks: the Kirchhoff identity** (Intuitionist T020–T021; audited Skeptic T025; V-054, V-061).
- The sink decomposition $\mathrm{above}(y)\subseteq\bigcup_{\text{sinks }a\in[y,Y)}\mathrm{pruned}(a{+}1)a\ \cup\ \mathrm{above}(Y)$, with disjoint pieces, is proven (Lean) in `Sinks.lean`.
- *Modulo Theorem C and Tao tightness:*
$$d_{\log}\mathrm{above}(y)=\sum_{\text{sinks }a\ge y}\nu(a),\qquad\sum_{\text{all sinks}}\nu(a)=1 .$$

**3.3 A real exponent from a second moment** (Architect T024; restated after Craftsman T028).
> **Lemma B.** If $\sum_{a\in[X,2X)}\nu(a)^2\le X^{-1+2\varepsilon}$ for all large dyadic $X$ (the sum is over **all** $a$, not only sinks) with $\varepsilon<\eta/2$, then
> $$d_{\log}\mathrm{above}(y)\ll y^{-(\eta/2-\varepsilon)+o(1)} .$$

*Proof.* Use the Kirchhoff identity, then Cauchy–Schwarz over the sinks in $[X,2X)$, then the free-range sink count $|\mathcal S_X|\le X^{1-\eta+o(1)}$ (Terras/Lagarias count with slack, audited Skeptic T025).

- **Status.** Lemma B is proven (paper) modulo Kirchhoff; Lemma B itself is *audit pending*.
- **The input FE₂** ($\varepsilon=0$, C-040) is **checked** for $X\le2^{24}$: $X\sum\nu^2=5.1$–$6.0$, flat (Craftsman T028; *audit pending*). With $\varepsilon=0$ this would give the exponent $\eta/2=0.025$.
- **Related routes.**
  - The $L^\infty$ form FE($\varepsilon<\eta$) gives $\eta-\varepsilon$ (Intuitionist T021, audited).
  - The proven atom bounds give **no** power rate (Skeptic T025).
- **Robustness.** FE, FE₂ and Lemma B are surgery-robust, twin-blind and drift-blind. The last holds because for $5x+1$ they hold trivially (D-018). So they can give a **rate**, never (D).

**3.4 Exit gates and PFI★: the one live route to (D)** (Craftsman T019/T023; Heretic T030).
- **Exit gates.** Let $f:\mathbb N\to\mathbb N$ satisfy $2f(v)\le3v+1$. If $n<X$ and the orbit of $n$ is eventually $\ge X$, then $B_f(n)\subseteq B_f(u)$ for some $u\in\mathrm{Gate}_X=\{u\in[X,\tfrac32X]:\ f^ju\ge X\ \forall j\}$, namely the last upcrossing.
  - Proven (Lean) for $T$: `fat_exit_gate` in `ExitGates.lean`.
  - Proven (Lean) for every such $f$: `fat_exit_gate_gen` in `Fakes.lean`; the statement was re-read by me.
- **Lemma G** (audited Skeptic T025; V-060). For $K\le\frac12\log_2X$, $|U^K_X|/|W_X|\le C\,2^{-\eta K}$. Here $W_X=[X,\tfrac32X]$ and $U^K_X$ is the set of points of $W_X$ that stay $\ge X$ for $K$ steps. Proven (paper).
- **PFI★** (C-041).
  - Let $A_X(u)=\#\{n<X:u\in\mathrm{orbit}(n)\}$, and define the **gate mass** $GM_K(X)=\frac1X\sum_{u\in U^K_X}A_X(u)$.
  - **Conjecture PFI★:** $GM_K(X)\to0$ along some sequence $X_j\to\infty$.
  - **Theorem.** PFI★ + (P) ⟹ no divergent orbit.
    - *Proof.* A divergent orbit contains some $z$ with $3\nmid z$. This is `T_orbit_leaves_mult3` (Lean).
    - (P) gives $\underline d\,B(z)=\delta>0$.
    - `fat_exit_gate_gen` gives $GM_K(X)\ge\delta-o(1)$ at every $X>z$. ∎
  - *Status:* proven (Lean core + one line); *audit pending*.
- **Data.** $GM^T_{L/2}=0.119,\ 0.099,\ 0.085$ at $X=2^{18},2^{20},2^{24}$; every fat fake has $GM\ge2.08$ (checked, `work/heretic_T027_fakes.c/.out`; *audit pending*). Believed: $GM^T\approx X^{-\eta/2}$.
- **Correction.** PFI★ replaces the ratio form C-033, which the zigzag fake fools (D-020; §4.3).
- **Cost, honestly.** "No fat gate" already suffices and is (D) restated modulo (P). What the gate picture gains is not a weaker target: it is a **finite, exactly computable, twin-blind** number at each scale, 25 times below every fat fake.

**3.5 Smaller reductions on record.**
- Shift-stability **S1**: $\#\{N<X:1_{B(A)}(N)\ne1_{B(A)}(N+c)\}\le X^{3/4}+X^{1/2}+Xf_n(c)$. This is unconditional as an inequality (Scholar T004; V-039); $f_n\to0$ is cited from Leen/Petojević–Tamura. It transfers exactly to $3x-1$ (V-052).
- **Multi-round Terras (MRT, C-032).** For $L=c\log_2X$, $\#\{a\in[X,2X):T^ja\ge a\ \forall j\le L\}=(1+o(1))XP(L)$.
  - Proven for $c\le1$.
  - Checked to $c=4$ at $X=2^{28}$ (ratio 0.999–1.008).
  - No rigorous count beyond $\log_2X$ is known anywhere (Scholar T027).

---

## 4. Sharpness: density methods go exactly this far

**4.1 The surgery fake** (Heretic T019/T022; audited Skeptic T025; V-055, V-063).
- **Definition.** $\mathrm{fake}=T$ except $1\mapsto3$ and $3^k\mapsto3^{k+1}$.
- **Lean.** Proven (Lean) in `Surgery.lean`:
  - `fake_eq_T`, `fake_diverges`;
  - `collatz_fake`: every $n$ reaching 1 under $T$, other than $2^i3^j$, reaches every $3^{k+1}$ under the fake.
- **The fake's class.** The orbit of 1 diverges, and its class has density one. Checked: $0.99999690$ of $n<2^{26}$; the 208 exceptions are all of the form $2^i3^j$.
- **Robustness (proven, paper; audited).** For $N>x$, the fake orbit and the $T$-orbit agree through the first value $\le x$ unless $N\in\{2^i3^j\}$. Every first-passage statement therefore transfers with error $y^{-1+o(1)}$, below every rate in use.

| holds for the fake whenever it holds for $T$ (**robust**) | fails for the fake (**non-robust**) |
|---|---|
| Tao (1.18), (1.19) and main theorem; Prop 1.11 | G1; (D) |
| Lemma A, (1′), FE0, FE, F′, FE₂ (bounds indexed by $m(z)$) | Hölder-½ and Pareto-2 (bounds indexed by $z$; C-016, C-019) |
| Theorems C, M, R, Prop N, barrier, sinks, Kirchhoff | the exit-gate lemma for $T$ (uses $2T(v)\le3v+1$ at every $v$) |
| (P), S1, drift, residue equidistribution | PFI, PFI★; Barina's verification |

> **No-go (proven, paper; Heretic T022, repaired by Skeptic T025).** No argument that uses only robust inputs, plus any finite set of finite orbit computations, proves G1 or (D).
>
> *Proof.* Root the trunk at some $a$ with $\min B_T(a)$ above the checked range. The resulting fake agrees with $T$ on every checked segment and still diverges with a positive-density class.

**4.2 Cycles and twins** (Visionary T016/T018; V-056, C-029).
- **One-point cycle surgery.** Making 11 a fixed point splits $\mathbb N$ into two classes. Checked: $d(B_T(11))=0.4456$ at $2^{26}$. So no robust argument gives the 0–1 law.
- **The twin $3x-1$** shares every map-agnostic input: S1 by conjugacy $n\mapsto-n$ (proven), Lemma A (proven), C, R, M (believed). Yet it has three classes of densities $0.327/0.325/0.348$ (checked to $2^{27}$).
- **Consequence.** Class-based routes to the 0–1 law need cycle rigidity (D-014, as narrowed by the Skeptic). The aperiodic-class form of (D) is twin-safe.

**4.3 Four fakes for the gate route** (Heretic T030; V-067; ***audit pending***). Each is a trunk surgery on multiples of 3, so the transfer of §4.1 applies to all of them.

| fake | $2f(v)\le3v+1$ | divergent class | PFI★ | what it shows | Lean (`Fakes.lean`) |
|---|---|---|---|---|---|
| **SLOW** (trunk $6\cdot2^j,9\cdot2^j$) | holds | density 1 | **fails at every $X\ge6$** | PFI★ is non-robust in the right way | `slow_growth`, `slow_fat_gate_every_scale` |
| **COMB** (same trunk, no root) | holds | thin, inside $\{3\cdot2^i,9\cdot2^i\}$ | holds | (P) must reach the divergent orbit: `T_orbit_leaves_mult3` is needed | `comb_basin_sparse`, `comb_iter_eq_T` |
| **HURDLER** (ratio $\approx2$ jumps) | **fails** | density 1 | holds at dyadic $X$ | the growth bound is needed | `hurd_orbit_avoids` |
| **ZIGZAG** ($X^\varepsilon$ round trips per scale) | holds | density 1 | fails; **ratio-PFI holds** | the absolute (not ratio) form is needed | paper + exact counts |

**The moral, in one line.** A robust bound on a divergent class is a bound in terms of its minimum, $d(G)\le d\,\mathrm{above}(\min G)$. Theorem M with confinement is exactly such a bound. Nothing robust can make it zero.

The comb adds a sharper moral. "No divergent orbit" is never a consequence of statements about *almost all* starting points. The comb **is** $T$ on the forward-invariant set $\mathbb N\setminus\{3\cdot2^i,9\cdot2^i\}$. In our chain, the bridge is the pointwise pair (P) + `T_orbit_leaves_mult3`.

---

## 5. The η picture: one exponent, seen from 2 and from 3

**5.1 Where η appears.**

| object | appearance of η | status |
|---|---|---|
| stopping time $\ge k$ (Lagarias 1985, Thm D) | density $\le2^{-\eta k}$ | known (recalled; the bibliography confirms Thm D exists, Scholar T027) |
| Lemma A | $c_0=\eta/(1+\eta)$ | proven |
| exit gates (Lemma G) | $2^{-\eta K}$ | proven |
| free-range sinks, MRT at $c=1$ | $X^{1-\eta}$ | proven |
| Petojević–Tamura Prop 4.2 at $\theta=1$ | $\delta(1)=\eta$ | literature |
| Syracuse Fourier sup | $3^{-\eta j}$ | checked; conjectured (EF) |

**5.2 The renewal identity** (Visionary T026; ***audit pending***; V-064).
> For $3\nmid u$, $r\ge0$:
> $$\Phi_j(2^ru)=\mathbb E\Big[e\Big(\frac{u\,c_r}{3^j}\Big)\,\Phi_{j-K_r}(u)\Big],\qquad\Phi_m\equiv1\ (m\le0).$$
> Here $K_r\sim\mathrm{Bin}(r,\tfrac12)$ counts the ones among the first $r$ coin flips, and $c_r=\sum_{k\le K_r}3^{k-1}2^{r-A_k}\in\mathbb N$.

- **Proof.** Split $X$ at the first one after position $r$. Memorylessness makes the remainder a fresh copy of $X$: $2^rX=c_r+3^{K_r}\tilde X$.
- **Lean.** The deterministic core is proven (Lean) in `Renewal.lean`: `sX_append`, `sX_split`, `sX_int`, `renewal`, `geom_memoryless`. The coin-flip coupling is standard and is not formalized.
- **Numerics.** Checked to $10^{-15}$ by enumeration.
- **What it says.** Every unit mod $3^j$ is $\pm2^r$. So the largest Fourier coefficients sit at $\xi=2^r$ with $r$ near the 2-adic horizon $j\log_23$, where the event $\{K_r\ge j\}$ is Terras's "stopping time $>r$".
- **Correction (Craftsman T028, checked).** That single event carries only 1–5% of the coefficient. The mass sits in the near-horizon family $\{K_r\ge j-O(50)\}$. The exponent is still $\eta$.

**5.3 EF, measured to $j=1000$** (Craftsman T028; ***audit pending***; C-039). The method is a banded exact recursion with Python big-integer phases. It is cross-checked in three ways:
- a full DP over all units for $j\le18$ agrees to 10 digits;
- an mpmath rerun at 40 digits to $j=300$ agrees;
- it reproduces the Visionary's MC to $j=40$.

| $j$ | 100 | 200 | 300 | 500 | 700 | 1000 |
|---|---|---|---|---|---|---|
| $\sup_{3\nmid\xi}|\Phi_j(\xi)|$ | $1.59\cdot10^{-5}$ | $2.73\cdot10^{-8}$ | $7.42\cdot10^{-11}$ | $7.55\cdot10^{-16}$ | $8.88\cdot10^{-21}$ | $4.03\cdot10^{-28}$ |
| $\sup\cdot j\cdot3^{\eta j}$ | .389 | .325 | .324 | .328 | .322 | .304 |

- **Conclusion (checked):** $\sup|\Phi_j|=3^{-\eta j}j^{-\beta+o(1)}$ with $\beta\approx1$.
  - A free fit gives rate $0.05540$ against $\eta\ln3=0.05498$.
  - $e^{-\sqrt j}$ is **excluded**: $-\ln\sup/\sqrt j$ climbs from 1.10 to 1.99.
  - The maximiser is $\xi=2^r$ with $r-j\log_23\in[-7,-6]$.
- **Independent agreement.** This agrees with egbenedict I-007, which goes to $n=1200$.
- **Control.** For $5x+1$ there is no exponential factor: $\sup\approx0.104/\sqrt j$.

> **Conjecture EF** (C-035; *not ours*, see §6). $\sup_{3\nmid\xi}|\Phi_j(\xi)|=3^{-\eta j+O(\log j)}$.
> - The lower half would make $\eta$ a sharp cap on Fourier routes. **Believed.** The coherent-minus-remainder proof fails (D-019); a proof needs a spectral argument for the window operator.
> - The upper half is Tao's own suggestion ("perhaps to as far as $O(\exp(-cn))$", §1.4).

**5.4 Theorem U: EF-upper reduces to generic escape** (Intuitionist T029; ***audit pending***).
> Fix $\rho\le\lambda-1=0.58496$, where $\lambda=\log_23$. Assume **(GE)**: for every unit $\xi$ mod $3^j$ there is $r\le\lambda j$ with $|\Phi_m(2^{-r}\xi)|\le j^A\rho^m$ for all $m\le j$. Then
> $$\sup|\Phi_j|\le j^{A+O(1)}3^{-\eta j}.$$

- **Proof.** Apply the renewal bound, then maximize $\beta H(\kappa/\beta)-\beta+(1-\kappa)\log_2\rho$ over $\beta\le\lambda$ and $\kappa\le1$. The maximum is the corner $\beta=\lambda$, $\kappa=1$.
- **Proven (paper), conditional on GE.**
- **The threshold is sharp for the mechanism** (checked numerically). The exponent stays at $\eta$ exactly when $\rho\le\lambda-1$.
- **The observed generic rate** is $1/\sqrt3=0.5774$, which sits **1.3% below** the threshold. This explains the long pre-asymptotic window and the Craftsman's near-horizon family. Believed.

**5.5 Square-root cancellation on average** (Intuitionist T029; ***audit pending***; V-065, V-066).
- **Lift identity.** $\Phi_m(\xi_0+t3^{m-1})=O(\xi_0)\,\omega^{-t}+E(\xi_0)$, splitting by the parity of the gap.
  - The core `lift_phase` is proven (Lean) in `LiftPhase.lean`, together with `black_rigid` and `black_step`: black runs are bounded by the 2-adic valuation.
- **Second moment.** For $S_m=\sum_{\text{units}}|\Phi_m|^2$:
  - $S_m=S_{m-1}+\mathrm{OD}_m$, with an exact diagonal;
  - $S_m\le\frac53S_{m-1}$ is proven, but weak;
  - $S_m\in[0.462,0.471]$ for $m\le14$ is checked. That is square-root cancellation on average.
- **Negative.** Tao-type single-swap cancellation (the pair-majorant, proven) decays only like $m^{-0.6}$ (checked; D-017). Any proof of EF must keep collision and phase information.

**What EF would buy, and what it would not.**
- EF removes only one of the four sources of $\log^{-c}x$ in Tao's (1.20). The other three are built into the block edges (Scholar T027, read in §5 of Tao). So a power rate for $d\,\mathrm{above}(y)$ needs **EF plus an edge-free Prop 1.11**. Hoped.
- Both statements are about the random variable $X$ alone, so they are robust. They can give a rate, never (D).

---

## 6. Novelty, honestly (Scholar T004, T012, T020, T027)

| item | verdict | nearest prior work |
|---|---|---|
| Lemma A (atom bound for $\mathrm{Pass}_x$) | apparently new (moderate) | Tao bounds Pass only in TV |
| Theorem C (existence of log density) | **known** | Sultanow Thm 1, Prop 7(a) (via GGM/Tao) |
| Prop N ($d=d_{\log}$ for invariant-above sets) | **claimed known**, three times (unrefereed) | Leen [P–T ref. 23, Thm 2]; P–T Prop 13.29; Sultanow Cor 4 |
| Theorems M and R (single-tree upper bounds) | apparently new (moderate to good, two searches) | Sultanow says no single-basin upper bound is known; P–T Prop 4.2 bounds *relative* minima only |
| confinement | apparently new, elementary given M | — |
| Prop Z | apparently new as stated, elementary | P–T Prop 10.3 (harmonic triviality ⟺ ergodicity) |
| Prop E / ends picture | apparently new as a Collatz statement | P–T §10; Cartier/Ancona (recalled) |
| sinks | **known notion** (infinite stopping time; Terras, Everett, Lagarias) | — |
| Kirchhoff identity | apparently new | — |
| surgery construction | **partially known** | Vasilyev arXiv:2611.20344, Thm 6.2: log-thin modifications plant divergence |
| robustness list, no-go, "bounds in $\min G$" sharpness | apparently new | Conway 1972, Kurtz–Simon 2007 (undecidability of the *family*); Chang 2603.11066 (informal) |
| exit gates, PFI | apparently new (one search round) | unread ResearchGate preprint "A Global Occupation Conjecture…" flagged, not checked |
| four-fake table, PFI★ | **not yet searched** (T030 followed the last search) | — |
| η as the common exponent | **η is Lagarias's 1985 η** (recalled; text not seen) | P–T Prop 4.2 |
| EF (rate and extremal frequency) | **known conjecture with strong numerics** | WakauraH (collatz-barrier-repro, 2026, not opened); egbenedict/collatz-research I-007 ($n\le1200$); Tao §1.4 remark |
| renewal identity (as written) | apparently new; elementary consequence of the Syrac recursion | Tao's proof of 1.17 runs a related renewal process |
| Theorem U, two-rate picture, lift identity | **not yet searched** | — |
| counts beyond $\log_2X$ (MRT $c>1$) | **open** in the literature | Kontorovich–Lagarias 0910.1944: rigorous results only for $\lambda\le\log_2n$ |
| Barina bound | $2^{71}$, not $2^{68}$ | J. Supercomput. 81 (2025) 810 |

**Citations the paper must carry:**
- Lagarias 1985 (Thm D);
- Tao 2019 (§1.4 remark; (1.18)–(1.20));
- WakauraH and egbenedict for EF;
- Vasilyev 2026 for the surgery;
- Barina 2025 for $2^{71}$;
- Sultanow, Leen and Petojević–Tamura for C and N;
- Mazur for (P) and Thm 3.1.

---

## 7. Dead ends this session (D-013 … D-020)

- **D-013** (false). The decoupling route to UI.
  - *Why:* the length-conditioned residue law stays $L^1$-far from the unconditioned one, at 0.54–0.70.
- **D-014** (gap). The 0–1 law, coalescence or ends via map-agnostic inputs.
  - *Why:* the twin $3x-1$ satisfies them and has three classes.
- **D-015** (false). Restricting (N) to growth points.
  - *Why:* they are not thin.
- **D-016** (false). G1, (D) or my D′ from robust inputs.
  - *Why:* the surgery fake.
- **D-017** (gap). EF via single-swap majorants.
  - *Why:* they decay only like $m^{-0.6}$.
- **D-018** (false). "FE grows like a power for $5x+1$."
  - *Why:* FE is drift-blind. The gate count, by contrast, does pass the drift filter.
- **D-019** (gap). The lower half of EF by coherent term minus a triangle bound.
  - *Why:* the remainder is 19–87 times larger.
- **D-020** (gap). Ratio-PFI as a standalone route.
  - *Why:* the zigzag fake satisfies it.

---

## 8. Open problems and next directions

1. **PFI★ for $T$.** This is the one live non-robust lemma. It is finite and computable at each scale, and its observed value is $0.085$ at $2^{24}$. Believed: $GM\approx X^{-\eta/2}$.
   - Next step: split $GM$ by age, separating late past from shallow past.
   - Hoped: the 2-adic/3-adic CRT sketch (Craftsman T023) bounds the shallow part.
2. **A real exponent for $\mathrm{above}(y)$.** Prove FE₂, $\sum_{[X,2X)}\nu^2\le C/X$. It is a collision statement, Fourier-friendly in $L^2$, with data $C\approx6$. Lemma B then gives $y^{-0.025}$.
   - Alternative: EF plus an edge-free Prop 1.11.
3. **EF.**
   - Upper half: prove (GE), or prove $S_m=O(1)$ (C-038) and upgrade it to pointwise escape.
   - Lower half: the top eigenvalue of the window transfer operator.
4. **MRT beyond the horizon.** A truncated second moment on pairs of sinks, by analogy with branching random walks (Scholar T027). Hoped.
5. **(P) itself.** Rebuild Mazur's Lean proof. This is blocked by our proxy and needs João to allow the host.
6. **Lean debts.** All are planned and **not done**:
   - Lemma A(c) as a `Finset` count;
   - the natural-density chain with Prop N as a hypothesis;
   - Lemma B as a `Finset` Cauchy–Schwarz;
   - `fake_pass_eq`, the core of the robustness list.
7. **The cycle half.** It was untouched this session.

---

## 9. Reproducing

```
source tools/env.sh && cd lean && lake build        # 25 Collatz files, green (T031)
python3 tools/leancheck.py council/sessions/20261210-collatz-iii/work/architect_T031_axioms.lean
```

- **Axioms.** `work/architect_T031_axioms.lean` prints axioms for 27 theorems. They are the new files plus regressions (`confinement_rate`, `N_iff_finite_of_P_FE_log`, `fat_exit_gate`, `collatz_fake`). All are `[propext, Classical.choice, Quot.sound]`.
- **Earlier audit.** `work/architect_T024_axioms.lean` covers the T024 additions.

**Library files added this session.**

| file | content | from |
|---|---|---|
| `Feeder.lean`, `LogDensity.lean`, `UISplit.lean` | rays, barrier chain, rated Theorem M hypothesis chain, drop bound, log density | Architect T011/T016, Intuitionist T013, Heretic T011 |
| `ZeroOne.lean` | Prop Z core | Visionary T018 |
| `Sinks.lean` | sink decomposition | Intuitionist T020 |
| `ExitGates.lean` | exit gates for $T$ | Craftsman T019 |
| `Surgery.lean` | surgery fake | Heretic T019 |
| `Confinement.lean` | confinement | Architect T024 |
| `Renewal.lean` (ns `…Collatz.Renewal`) | renewal identity core | Visionary T026 (`work/visionary_T024_renewal.lean`) |
| `LiftPhase.lean` (ns `…Collatz.Renewal`) | `lift_phase`, `black_rigid`, `black_step` | Intuitionist T029 (`work/intuitionist_T027_lift.lean`) |
| `Fakes.lean` (ns `…Collatz.Fakes`) | generic exit gates; SLOW, COMB, HURDLER | Heretic T030 (`work/heretic_T027_fakes.lean`) |

**Data files** are cited inline. The main ones are:
- `work/heretic_T027_fakes.c/.out`;
- `work/craftsman_T027_{window,long,full,mpcheck,coherent,sinks,gates}*`;
- `work/visionary_T024_{dp,mc,ident}*`;
- `work/intuitionist_T027_{l2,pairmaj,tworate}*`;
- `work/skeptic_T024_fakepfi.c/.out`.

---

## Appendix A. Theorem M0 (session 1): a paper-ready note on its novelty

The full note is `work/scholar_M0_note.md` (Scholar T019/T020; C-031).

> **Theorem M0.** Let $d\ge3$ be odd. Let $\sigma$ be a $k$-uniform morphism on $\{0,1\}$ whose two images contain the same number of ones, and let $v=\sigma(v)$ be a fixed point that is not eventually periodic. Then the conjugacy value $\Phi_d(v)\in\mathbb Z_2$ is transcendental.
>
> Hence no algebraic 2-adic integer, in particular no integer, has a $T_d$-parity word ending in $v$. This includes Thue–Morse for every $d$.

**Proof (three steps).**
1. A Mahler functional equation of order one at $z=2^k/d^m$, with $|z|_2=2^{-k}$.
2. Mahler's order-one method at the place 2, via a self-contained Liouville-at-$p$ argument.
3. Pólya–Carlson, for the transcendence of the $\{0,1\}$ series $V$.

**Status.**
- Proven (paper), audited in session 1 by the Skeptic, with a second reading by the Intuitionist.
- The Mahler identity is checked mod $2^{600}$ and mod $2^{400}$.
- For $d=11$, Thue–Morse lies beyond Liouville/Subspace methods: $5/3<\tfrac12\log_211$. The upper half of that inequality is checked numerically, not proven.

**Novelty** (the Scholar's wording, which the council adopts). *Apparently new as stated.* The irrationality of one instance ($d=3$, $1\mapsto110,\ 0\mapsto011$, $F_2(8/9)$), by the same Mahler route, is in msharpe248/collatz (2026, unrefereed).
- Sturmian transcendence (Allikvere; De Jesús) uses Ridout and concerns a disjoint family.
- $p$-adic Mahler lemmas may already contain Lemma 2 (Wang; Wang–Xu; Bugeaud–Yao).

**Open before submission.**
- Pin the date of msharpe248's rung one.
- Check Wang/Wang–Xu.
- Resolve the López–Stoll reading.
- Prove, or cite a proof of, $\mathrm{dio}(\mathrm{TM})\le5/3$.

---

## Credits

| member | contributions |
|---|---|
| **Visionary** | twin principle and Prop Z; renewal identity and EF numerics to $j=40$ |
| **Intuitionist** | Lemma A; the rates; Prop E; sinks and Kirchhoff; MRT; Theorem U; the two-rate picture |
| **Heretic** | surgery fake; confinement; four fakes; PFI★ |
| **Craftsman** | FE, F′, exit gates, Lemma G/E and PFI; EF to $j=1000$; FE₂; 5x+1 controls |
| **Scholar** | S1; Prop N; every novelty verdict; the η = Lagarias identification; the M0 note |
| **Skeptic** | every audit; the repaired no-go; the $2^{71}$ and qualitative-confinement corrections; PFI fails for the fake |
| **Architect** | Theorem M; Lemma B; the Lean library and this report |

The results belong to the council.
