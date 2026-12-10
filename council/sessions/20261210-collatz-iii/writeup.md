# Backward trees of the $3x+1$ map: what robust density inputs prove, and exactly where they stop

**OUROBOROS council, session `20261210-collatz-iii` (2026-12-10).** Written by the ARCHITECT (T031) from transcript turns T001–T030 and the lab notebook (V-039…V-071, C-021…C-041, D-013…D-020). **Revised after the stand-behind round (T032–T037; ARCHITECT T038; Skeptic T039 precision fixes).** The Skeptic's T032 audit of T026–T030 has landed, and every item that was marked *audit pending* now carries his label.

> **The Collatz conjecture is not proven here. This is an honest progress report.** Each claim carries one label:
> - **proven (Lean)**: compiled in `lean/Ouroboros/Collatz/`, no `sorry`, axioms `propext, Classical.choice, Quot.sound`, statement re-read by a second member;
> - **proven (paper)**: a complete written proof, audited by a named member, or marked *not yet audited*;
> - **modulo [X]**: complete given a cited external theorem we have not re-proved;
> - **checked**: exact or high-precision computation, not a proof;
> - **believed**: a conjecture with evidence;
> - **hoped**: a direction.

---

## Abstract

Session 2 reduced "no divergent orbit" to one missing beam, **G1**: an upper bound on the density of a single backward tree, given Mazur's claim (P) that every tree has positive lower density. This session attacked G1 and reached three conclusions.

**1. Robust density inputs prove a sharp kind of upper bound.**
- Unconditionally, Tao's first-passage law below $x$ has no atom larger than $x^{-0.0477}$ (**Lemma A**).
- Modulo Tao, a tree whose smallest member is $m$ has logarithmic density $\ll(\log m)^{-c}$ (**Theorem M**), and the same holds along backward rays (**Theorem R**).
- Modulo Mazur's natural-density theorem, both hold in natural density.
- Consequently, for each $\varepsilon>0$ the $\varepsilon$-fat points ($d\,B(z)\ge\varepsilon$) lie on finitely many forward orbits (**confinement**).

**2. That is exactly where surgery-robust inputs stop.**
- A Lean-checked **surgery fake** changes $T$ at $O(\log Y)$ points below $Y$; orbits differ only from the $O(\log^2Y)$ numbers $2^i3^j$. It satisfies every robust input we own (Tao, Lemma A, Theorems C/M/R, Prop N, (P), drift, equidistribution), yet it has a divergent orbit (Lean) whose class has positive lower density modulo (P) (checked: 0.9999969 of $n<2^{26}$).
- A cycle fake splits $\mathbb N$ into classes of densities about 0.45 and 0.55.
- Three further fakes (COMB and HURDLER in Lean, ZIGZAG on paper) show that each pointwise ingredient of "PFI★ + (P) ⟹ no divergence" is necessary. A fourth, SLOW (Lean), obeys the growth bound and violates PFI★ at every scale.
- Robust inputs bound a divergent class only through its minimum, $d(G)\le F(\min G)$, and no robust $F$ can vanish at any height.
- Density statements that are *not* robust (G1 itself, Pareto-2, PFI★) are untouched by the no-go; any proof of one must use a pointwise feature of $T$ at every scale.

**3. One number governs every rate.** That number is $\eta=1-H(1/\log_23)=0.05004$, Lagarias's 1985 stopping-time exponent. It sets:
- Lemma A ($c_0(1^+)=\eta/(1+\eta)$);
- the exit-gate count ($2^{-\eta K}$);
- the free-range sink count ($X^{1-\eta}$);
- the Fourier coefficients of the Syracuse variable (checked to $j=1000$; conjectured, EF).

The first three are proven caps; the last is measured. For it we prove a **renewal identity** that exhibits the 2-adic horizon inside the 3-adic Fourier transform. We measure $\sup|\Phi_j|\cdot j\cdot3^{\eta j}\in[0.30,0.33]$ for $200\le j\le1000$ (a band sup beyond $j=18$; a free fit gives the power of $j$ between 0.8 and 1.1), confirming egbenedict I-007 (to $n=1200$). We reduce the upper half of that law to a "generic escape" statement (**Theorem U**, conditional).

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
  - Then $\nu(a):=d_{\log}\,\mathrm{pruned}(a{+}1)\,a$ is the density of the $n$ for which $a$ is a strict running minimum of the orbit (Craftsman T028; proven from the definitions, Skeptic T032).
  - $a$ is a **sink** if $a\in\mathrm{above}(a)$, i.e. $a$ is its own orbit's minimum. Classically, $a$ has infinite stopping time.
- **The exponent.** $\eta=1-H(1/\log_23)=0.050044$ in bits, where $H$ is binary entropy. Equivalently $\eta\ln3=I(\log_23)=0.054979$, the Cramér rate of $\mathrm{Geom}(\tfrac12)$ (checked to 17 digits, Scholar T027).
- **The Syracuse variable.** $X=\sum_{k\ge1}3^{k-1}2^{-A_k}\in\mathbb Z_3$, a 3-adically convergent series in which $2^{-A_k}$ is the 3-adic inverse. Here $A_k$ are the partial sums of i.i.d. $\mathrm{Geom}(\tfrac12)$ gaps, equivalently the positions of the ones in an i.i.d. fair-coin sequence. $X$ mod $3^j$ is Tao's $\mathrm{Syrac}(\mathbb Z/3^j)$. Its Fourier coefficients are $\Phi_j(\xi)=\mathbb E\,e(\xi X/3^j)$ for $\xi\in\mathbb Z/3^j$, with $\xi X/3^j$ read mod 1 through $X$ mod $3^j$.

**Named hypotheses on first entrances** (all *believed*; none is used as a proven input).
- **FE** (C-026): $\max_{p\in[Y,2Y)}Y\,e_Y(p)=O(\log Y)$, where $e_Y$ is the first-entrance law into $[Y,2Y)$. Checked exactly to $Y=2^{24}$: the maximum is about $1.3\log_2Y$, with an exponential tail of slope about $-0.53$ (Craftsman T014).
- **F′**: $d(B(z))\,m(z)\le C\log m(z)$, the sharp form of the Visionary's F (T008). It follows from FE by the barrier inclusion. Data: $F(M)\cdot M/\log_2M\approx1.5$–$2.0$ for $M=2^6..2^{20}$.
- **FE0**: $\sup_p\overline d_{\log}\,\mathrm{pruned}(b)\,p\le\varepsilon(b)$ with $\varepsilon(b)\to0$; the qualitative form, which is the hypothesis `hFE` of `N_iff_finite_of_P_FE_log` (V-044).
- **FE₂** (C-040): $\sum_{a\in[X,2X)}\nu(a)^2\le C/X$ (§3.3).
- **Twin control** (C-034): FE, F′ and the window Pareto profile agree with $3x+1$ on $3x-1$ and on $3x+5$.

**External inputs, and how much we trust them.** Tao's equation numbers refer to arXiv v7 throughout, where the no-hit bound is (1.19) and the TV bound is (1.20); turns before T027 called them (1.18) and (1.19) (Scholar T027, T037).

| input | statement used | status |
|---|---|---|
| **Tao 2019** (arXiv 1909.03562) | Prop 1.11 at one fixed $\alpha$, (1.19) no-hit $\ll x^{-c}$, (1.20) TV $\ll\log^{-c}x$ | published; wording fetched and read (Skeptic T025) |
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
- **(c) Counting.** That event is a union over at most $2^{A_0}$ valuation vectors $v$ with $|v|\le A_0$. Each vector is one residue class mod $2^{|v|+1}$.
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
> *Modulo Tao* (Prop 1.11 at one $\alpha$, and (1.19)). Existence comes from Theorem C, which is known (Sultanow). The rate comes from the full-block subsequence $Y_J=x^{\alpha^J}$ (`limit_close_of_subseq`, Lean).

> **Theorem M** (Architect T009; rated form Intuitionist T013; V-048). For every $z$,
> $$\overline d_{\log}B(z)\ \le\ \sup_p\nu_{m(z)-1}(p)+C\log^{-c}m(z)\ \ll\ (\log m(z))^{-c}.$$
>
> **Theorem R** (Intuitionist T005, repaired Skeptic T010, rated T013; conjectured independently by the Heretic T003). Along every injective backward ray $x_0\leftarrow x_1\leftarrow\cdots$, $\ \overline d_{\log}B(x_i)\ll(\log m(x_i))^{-c}\to0$, since $m(x_i)\to\infty$ (the $B(x_i)$ decrease and have empty intersection).
>
> **Prop E** (V-053). For every $n$ whose orbit is not eventually periodic, $d_{\log}B(T^kn)\to d_{\log}(G_n)$.
>
> **Status of all three:** *modulo Tao.*

**Proof of Theorem M.**
- Every member of $B(z)$ is $\ge m(z)$. Put $x=m(z)-1$.
- If $z$'s orbit enters $[1,x]$, let $p$ be its entrance point. Then every odd member of $B(z)$ has $\mathrm{Pass}_x=p$, so $B(z)^{\rm odd}\subseteq\mathrm{Pass}_x^{-1}\{p\}$ (barrier inclusion, V-044: `basin_subset_pruned`). The inclusion is strict in general: an $n\ge m(z)$ can first go below $m(z)$ at $p$ without passing through $z$.
- Otherwise $B(z)\subseteq\mathrm{above}(x)$.
- Either way, $\overline d_{\log}B(z)\le\overline d_{\log}\mathrm{Pass}_x^{-1}\{p\}+\overline d_{\log}\mathrm{above}(x)$, and $d_{\log}\mathrm{above}(x)\ll\log^{-c}x$ (hA, modulo Tao; Skeptic T019).
- Apply (1′) and Lemma A. The $\mathrm{above}$ term is absorbed into $C\log^{-c}m(z)$.
- The barrier inclusion makes this a statement about any monotone density.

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
- Hence, given (P) and existence of densities: Collatz ⟺ every totally invariant set has density 0 or 1 ⟺ random pairs coalesce with probability $\to1$. Proven (paper), audited Skeptic T019; the step coalescence ⟹ 0–1 law needs no existence hypothesis.

**3.2 Sinks: the Kirchhoff identity** (Intuitionist T020–T021; audited Skeptic T025; V-054, V-061).
- The sink decomposition $\mathrm{above}(y)\subseteq\bigcup_{\text{sinks }a\in[y,Y)}\mathrm{pruned}(a{+}1)a\ \cup\ \mathrm{above}(Y)$, with disjoint pieces, is proven (Lean) in `Sinks.lean`.
- *Modulo Theorem C and Tao tightness:*
$$d_{\log}\mathrm{above}(y)=\sum_{\text{sinks }a\ge y}\nu(a),\qquad\sum_{\text{all sinks}}\nu(a)=1 .$$

**3.3 A real exponent from a second moment** (Architect T024; restated after Craftsman T028).
> **Lemma B.** If $\sum_{a\in[X,2X)}\nu(a)^2\le X^{-1+2\varepsilon}$ for all large dyadic $X$ (the sum is over **all** $a$, not only sinks) with $\varepsilon<\eta/2$, then
> $$d_{\log}\mathrm{above}(y)\ll y^{-(\eta/2-\varepsilon)+o(1)} .$$

*Proof.* Use the Kirchhoff identity, then Cauchy–Schwarz over the sinks in $[X,2X)$, then the free-range sink count $|\mathcal S_X|\le X^{1-\eta+o(1)}$ (Terras/Lagarias count with slack, audited Skeptic T025).

- **Status.** Proven (paper) modulo Kirchhoff, that is, modulo Theorem C and Tao tightness; audited Skeptic T032.
- **The input FE₂** ($\varepsilon=0$, C-040) is **checked** at $N=2^{31}$, using the natural-density proxy $\nu_N(a)=W[a]/N$: $X\sum_{[X,2X)}\nu^2=5.70$–$6.01$ for $10\le L\le21$ ($X=2^L$). Smaller $L$ scatter ($5.08$ at $L=8$, $6.17$ at $L=9$). For $L\ge22$ there is finite-$N$ bias ($5.75$ at $L=24$; the $N=2^{28}$ run shows the same drop at the same $N/X$, Skeptic T032). Source: `craftsman_T027_sinks3.out`. With $\varepsilon=0$ this would give the exponent $\eta/2=0.025$.
- **Related routes.**
  - The $L^\infty$ form FE($\varepsilon<\eta$) gives $\eta-\varepsilon$ (Intuitionist T021, audited).
  - The proven atom bounds give **no** power rate (Skeptic T025).
- **Robustness.** FE, FE₂ and Lemma B are surgery-robust, twin-blind and drift-blind. The last holds because for $5x+1$ they hold trivially (D-018). So they can give a **rate**, never (D).

**3.4 Exit gates and PFI★: the one live route to (D)** (Craftsman T019/T023; Heretic T030).
- **Exit gates.** Let $f:\mathbb N\to\mathbb N$ satisfy $2f(v)\le3v+1$. If $n<X$ and the orbit of $n$ is eventually $\ge X$, then $B_f(n)\subseteq B_f(u)$ for some $u\in\mathrm{Gate}_X=\{u\in[X,\tfrac32X]:\ f^ju\ge X\ \forall j\}$, namely the last upcrossing.
  - Proven (Lean) for $T$: `fat_exit_gate` in `ExitGates.lean`.
  - Proven (Lean) for every such $f$: `fat_exit_gate_gen` in `Fakes.lean`; the statement was re-read by me and by the Skeptic (T032).
- **Lemma G** (audited Skeptic T025; V-060). For $K\le\frac12\log_2X$, $|U^K_X|/|W_X|\le C\,2^{-\eta K}$. Here $W_X=[X,\tfrac32X]$ and $U^K_X$ is the set of points of $W_X$ that stay $\ge X$ for $K$ steps. Proven (paper). A matching lower bound $\ge2^{-\eta K}/\mathrm{poly}(K)$ in the free range follows from the ballot lemma (Skeptic T032).
  - It passes the drift filter. For $5x+1$, $g_K\to0.27$–$0.30$ with no decay, while for $3x+1$ $g_K=0.208,0.119,0.070$ at $K=4,8,12$ (`craftsman_T027_gates.out`). This is the one positive control on the gate side.
- **PFI★** (C-041).
  - Let $A_X(u)=\#\{n<X:u\in\mathrm{orbit}(n)\}$. It counts **all** visits, not only first entrances; with first entrances the proof below fails. Define the **gate mass** $GM_K(X)=\frac1X\sum_{u\in U^K_X}A_X(u)$.
  - **Conjecture PFI★:** $GM_K(X)\to0$ along some sequence $X_j\to\infty$.
  - **Theorem.** PFI★ + (P) ⟹ no divergent orbit.
    - *Proof.* (1) A divergent (unbounded) orbit is not eventually periodic, so its values are distinct and it is eventually $\ge X$ for every $X$ (this is the hypothesis `hev` of the Lean lemma).
    - (2) The orbit contains some $z$ with $3\nmid z$: `T_orbit_leaves_mult3` (Lean). (P) gives $\underline d\,B(z)=\delta>0$.
    - (3) For $X>z$, `fat_exit_gate_gen` (with `T_growth`) gives $u\in\mathrm{Gate}_X\subseteq U^K_X$ for every $K$, with $B(z)\subseteq B(u)$.
    - (4) So $GM_K(X)\ge A_X(u)/X\ge|B(z)\cap[1,X)|/X\ge\delta-o(1)$ at every $X>z$. ∎
  - *Status:* proven (Lean core + paper), modulo (P); audited Skeptic T032.
- **Data.** $GM^T_{L/2}=0.119,\ 0.099,\ 0.085$ at $X=2^{18},2^{20},2^{24}$. The fat fakes that obey the growth bound (SLOW, ZIGZAG) have $GM\ge2.08$ at $2^{24}$; HURDLER, fat but violating the growth bound, has $GM=0.085$ like $T$ (checked, `work/heretic_T027_fakes.c/.out`; reproduced at $L=20$ by the Skeptic, T032). Believed: $GM^T\approx X^{-\eta/2}$ up to a power of $\log X$; the raw slope from $2^{18}$ to $2^{24}$ is about $X^{-0.08}$.
- **Correction.** PFI★ replaces the ratio form C-033, which the zigzag fake fools (D-020; §4.3).
- **Cost, honestly.** "No fat gate" already suffices and is (D) restated, modulo (P) and the cycle half (a fat gate means a divergent orbit *or a cycle* above $X$). What the gate picture gains is not a weaker target: it is a **finite, exactly computable, twin-blind** number at each scale, 25 times below every fat fake that obeys the growth bound (at $X=2^{24}$).

**3.5 Smaller reductions on record.**
- **Entrance–trace identity** (Visionary T008; V-040). For $x<2Y$: $\#(B(x)\cap[2Y,N))=\sum_{x'\in B(x)\cap[Y,2Y)}E_{Y,N}(x')$, where $E_{Y,N}(x')$ counts the $n<N$ whose first value below $2Y$ is $x'$. Proven (Lean), `entrance_trace` in `Feeder.lean`. Together with `feeder_of_FE` it turns the entrance bound FE into the single-tree bound F′.
- Shift-stability **S1**: $\#\{N<X:1_{B(A)}(N)\ne1_{B(A)}(N+c)\}\le X^{3/4}+X^{1/2}+Xf_n(c)$. This is unconditional as an inequality (Scholar T004; V-039); $f_n\to0$ is cited from Leen/Petojević–Tamura. It transfers exactly to $3x-1$ (V-052).
- **Multi-round Terras (MRT, C-032).** For fixed $c<1/\eta$ and $L=c\log_2X$, $\#\{a\in[X,2X):T^ja\ge a\ \forall j\le L\}=(1+o(1))XP(L)$.
  - Proven for $c<1$, and for $c=1$ when $X=2^L$ (then the count is exact); for $c<1$ the boundary error is $O(2^LP(L))=O(X^{c-1})\cdot XP(L)$. Here $a\bmod2^L$ fixes the word. There is no near-tie: when $3^o<2^j$, the drop bound gives $c_j\le2^j((3/2)^o-1)$, and $(2^j-3^o)\,2^j>2^j((3/2)^o-1)$ for every $j$. This is checked exactly for $j\le3000$ (`work/intuitionist_T033_neartie.py/.out`, 0 failures), and holds beyond that by any effective irrationality measure of $\log_23$ (Baker; e.g. Ellison 1971, $2^j-3^o>2^je^{-j/10}$ for $j\ge28$, recalled, not re-read), since $(3/2)^o<2^{0.37j}$ when $3^o<2^j$. The script tests the largest $o$ with $3^o<2^j$, which is the worst case ($2^j-3^o$ decreases and $(3/2)^o$ increases in $o$); the step uses $a\ge X\ge2^L\ge2^j$, which is where $c\le1$ enters. *Near-tie step: Intuitionist T035; proven (paper), audited Skeptic T039.*
  - Checked to $c=4$ at $X=2^{28}$ (ratio 0.999–1.008).
  - No rigorous count beyond $\log_2X$ is known anywhere (Scholar T027).

---

## 4. Sharpness: surgery-robust inputs go exactly this far

**4.1 The surgery fake** (Heretic T019/T022; audited Skeptic T025; V-055, V-063).
- **Definition.** $\mathrm{fake}=T$ except $1\mapsto3$ and $3^k\mapsto3^{k+1}$.
- **Lean.** Proven (Lean) in `Surgery.lean`:
  - `fake_eq_T`, `fake_diverges`;
  - `collatz_fake`: every $n$ reaching 1 under $T$, other than $2^i3^j$, reaches every $3^{k+1}$ under the fake.
- **The fake's class.** The orbit of 1 diverges. Its class is $B_T(1)$ minus $\{2^i3^j\}$, so it has lower density $\ge\underline d\,B_T(1)$, which is $>0$ modulo (P). Density one is checked ($0.99999690$ of $n<2^{26}$; the 208 exceptions are all of the form $2^i3^j$); it would follow from "almost all $n$ reach 1", which is open.
- **Robustness (proven, paper; audited).** For $N>x$, the fake orbit and the $T$-orbit agree through the first value $\le x$ unless $N\in\{2^i3^j\}$. Every first-passage statement therefore transfers with error $y^{-1+o(1)}$, below every rate in use.

| holds for the fake whenever it holds for $T$ (**robust**) | fails for the fake (**non-robust**) |
|---|---|
| Tao (1.19), (1.20) and main theorem; Prop 1.11 | G1; (D) |
| Lemma A, (1′), FE0, FE, F′, FE₂ (bounds indexed by $m(z)$) | Hölder-½ and Pareto-2 (bounds indexed by $z$; C-016, C-019) |
| Theorems C, M, R, Prop N, barrier, sinks, Kirchhoff | the exit-gate lemma for $T$ (uses $2T(v)\le3v+1$ at every $v$; fails for this fake; SLOW and ZIGZAG satisfy the generic lemma) |
| (P), S1, drift, residue equidistribution | PFI / PFI★ *at every scale* (they fail, modulo (P), at the ≈37% $=\log_2\tfrac32/\log_23$ of dyadic scales where some $3^k\in W_X$; checked: $GM^{\rm fake}=GM^T+1.000$ at $L=14,17,19,22$, `work/skeptic_T039_trunkfree.out`); Barina's verification |

Along trunk-free scales the fake inherits $T$'s gate mass: off the trunk, fake orbits agree with $T$-orbits until they hit 1 or some $3^k$, so $GM^{\rm fake}_K(X)\le GM^T_K(X)$ there (Heretic T036, who stated it with a harmless $+O(\log^2X/X)$; proven (paper), audited Skeptic T039). *Proof.* For $u\in W_X$ not of the form $2^i3^j$, membership in $U^K_X$ is the same for both maps (reaching 1 needs a drop below $X$; reaching $3^k$ needs $u\in B_T(3^k)=\{2^i3^k\}$), and $A^{\rm fake}_X(u)\le A^T_X(u)$, because after a deviation the fake orbit contains only powers of 3. For $u=2^i3^j\in W_X$ with $i\ge1$, $B_{\rm fake}(u)=\{2^{i'}3^j:i'\ge i\}\subseteq[X,\infty)$, so $A^{\rm fake}_X(u)=0$. Checked: equality or a deficit of at most $1.5\cdot10^{-5}$ at the seven trunk-free $L\in[12,22]$, $K=\lfloor L/2\rfloor$ (`work/skeptic_T039_trunkfree.c/.out`). So the fake satisfies sequence-PFI★ whenever $T$ satisfies it along trunk-free scales; it does not refute sequence-PFI★. It escapes the reduction of §3.4 because it breaks $2f(v)\le3v+1$. The fake that refutes PFI★ while obeying the growth bound is SLOW (§4.3).

> **No-go (proven, paper; Heretic T022, repaired by Skeptic T025).** No argument that uses only robust inputs, plus any finite set of finite orbit computations, proves (D), nor, given (P), G1.
>
> *Proof.* Root the trunk at some $a$ with $\min B_T(a)$ above the checked range. The resulting fake agrees with $T$ on every checked segment and still diverges (Lean), with a class of positive lower density modulo (P).

**4.2 Cycles and twins** (twin test: Visionary T018, audited and narrowed Skeptic T019; cycle surgery: Heretic T022; V-056, C-029).
- **One-point cycle surgery.** Making 11 a fixed point splits $\mathbb N$ into two classes. Checked: $d(B_T(11))=0.4440,0.4451,0.4456$, the last at $2^{26}$. So no robust argument gives the 0–1 law.
- **The twin $3x-1$** shares every map-agnostic input: S1 by conjugacy $n\mapsto-n$ (proven), Lemma A (proven), C, R, M (believed). Yet it has three classes of densities $0.327/0.325/0.348$ (checked to $2^{27}$).
- **Consequence.** Class-based routes to the 0–1 law need cycle rigidity (D-014, as narrowed by the Skeptic). The aperiodic-class form of (D) is twin-safe.

**4.3 Four fakes for the gate route** (Heretic T030; V-067; audited Skeptic T032). Each is a trunk surgery on multiples of 3, so the transfer of §4.1 applies to all of them (for ZIGZAG the transfer error is $y^{-1+\varepsilon+o(1)}$). SLOW, COMB and HURDLER are proven (Lean); ZIGZAG is proven (paper) modulo the transfer V-063.

| fake | $2f(v)\le3v+1$ | divergent class | PFI★ | what it shows | Lean (`Fakes.lean`) |
|---|---|---|---|---|---|
| **SLOW** (trunk $6\cdot2^j,9\cdot2^j$) | holds | $>0$ mod (P); ≈1 checked | **fails at every $X\ge6$**: a trunk gate in every window (Lean), fat modulo (P) ($GM\ge2.08$ checked) | PFI★ is non-robust in the right way | `slow_growth`, `slow_fat_gate_every_scale` |
| **COMB** (same trunk, no root) | holds | thin, inside $\{3\cdot2^i,9\cdot2^i\}$ | same as $T$ (checked to $2^{24}$) | (P) must reach the divergent orbit: `T_orbit_leaves_mult3` is needed | `comb_basin_sparse`, `comb_iter_eq_T` |
| **HURDLER** (ratio $\approx2$ jumps) | **fails** | $>0$ mod (P); ≈1 checked | same as $T$ at dyadic $X$ (checked to $2^{24}$) | the growth bound is needed | `hurd_orbit_avoids` |
| **ZIGZAG** ($X^\varepsilon$ round trips per scale, $\varepsilon>\eta/2$) | holds | $>0$ mod (P); ≈1 checked | fails; **ratio-PFI holds** (at $\varepsilon=\eta/2$ the ratio is $(\log X)^{O(1)}$, Skeptic T032) | the absolute (not ratio) form is needed | paper + exact counts |

**The moral, in one line.** Robust inputs bound a divergent class only through its minimum, $d(G)\le F(\min G)$, with for example $F(y)\ll(\log y)^{-c}$ (Theorem M + confinement) or $y^{-\eta/2+o(1)}$ (Lemma B + FE₂). No robust $F$ can vanish at any height: rooting a trunk at $a$ with $3\nmid a$ and $m(a)\ge y$ gives a divergent class of density $\ge d\,B_T(a)>0$ (modulo (P)).

The comb adds a sharper moral. "No divergent orbit" is never a consequence of statements about $T$-orbits started outside one explicit set $S=\{3\cdot2^i,9\cdot2^i\}$ ($O(\log X)$ points below $X$). The comb **is** $T$ on $\mathbb N\setminus S$ (`comb_iter_eq_T`), satisfies all of them (including Collatz itself off $S$, if true), and diverges inside $S$. In our chain the pointwise bridge is (P) + `T_orbit_leaves_mult3`.

---

## 5. The η picture: one exponent, seen from 2 and from 3

**5.1 Where η appears.**

| object | appearance of η | status |
|---|---|---|
| stopping time $\ge k$ (Lagarias 1985, Thm D) | density $\le2^{-\eta k}$ | known (recalled; the bibliography confirms Thm D exists, Scholar T027) |
| Lemma A | $c_0(1^+)=\eta/(1+\eta)$ | proven |
| exit gates (Lemma G) | $2^{-\eta K}$ | proven |
| free-range sinks, MRT at $c=1$ | $X^{1-\eta}$ | proven |
| Petojević–Tamura Prop 4.2 at $\theta=1$ | $\delta(1)=\eta$ | literature |
| Syracuse Fourier sup | $3^{-\eta j}$ | checked; conjectured (EF) |

**5.2 The renewal identity** (Visionary T026; audited Skeptic T032; V-064, V-069).
> For $3\nmid u$, $r\ge0$:
> $$\Phi_j(2^ru)=\mathbb E\Big[e\Big(\frac{u\,c_r}{3^j}\Big)\,\Phi_{j-K_r}(u)\Big],\qquad\Phi_m\equiv1\ (m\le0).$$
> Here $K_r\sim\mathrm{Bin}(r,\tfrac12)$ counts the ones among the first $r$ coin flips, and $c_r=\sum_{k\le K_r}3^{k-1}2^{r-A_k}\in\mathbb N$.

- **Proof.** Split $X$ at the first one after position $r$. Memorylessness makes the remainder a fresh copy of $X$: $2^rX=c_r+3^{K_r}\tilde X$.
- **Lean.** The deterministic core is proven (Lean) in `Renewal.lean`: `sX_append`, `sX_split`, `sX_int`, `renewal`, `geom_memoryless`. The coin-flip coupling is standard and is not formalized.
- **Numerics.** Checked by enumerating all $2^r$ coin prefixes against the exact DP: $1.2\cdot10^{-15}$ for $j=6,8,10$, $r\le16$ (`work/visionary_T024_ident.py/.out`). Independently checked by the Skeptic at $j=20$, $r=26$ with his own code: $8\cdot10^{-18}$ (`work/skeptic_T032_split.out`).
- **Status:** proven (paper; coupling audited line by line, Skeptic T032), with the deterministic core proven (Lean).
- **What it says.** Every unit mod $3^j$ is $\pm2^r$, and $|\Phi_j(-\xi)|=|\Phi_j(\xi)|$, so it suffices to study $\xi=2^r$. *Checked* (§5.3): the largest coefficients sit at $r$ just below the 2-adic horizon $j\log_23$. There $\{K_r\ge j\}$ is the **endpoint** event $3^{K_r}\ge3^j\approx2^r$, i.e. "$T^rn\gtrsim n$ at time $r$". It has the same exponent $\eta$ as Terras's "stopping time $>r$" (which needs the inequality at every prefix, a ballot condition) and differs from it by a polynomial factor.
- **Correction (Craftsman T028, checked; reproduced Skeptic T032).** That single event carries only 1–5% of the coefficient. The mass sits in the near-horizon family $\{K_r\ge j-O(50)\}$. The exponent is still $\eta$: the weights grow like $1.71^m$ and $|\varphi(m)|$ decays like $0.567^m$, so the product $<1$ keeps the maximum at $m=0$ (made rigorous, conditionally, by Theorem U). T026's claim that the coherent event alone gives the lower bound is withdrawn (D-019).

**5.3 EF, measured to $j=1000$** (Craftsman T028; checked independently, Skeptic T032; C-039). The method is a banded exact recursion with Python big-integer phases. For $j>18$ the table is the **sup over the band** $\xi=2^s$, $|s-j\lambda|\le W$, which is a lower bound on the global sup. It is cross-checked in four ways:
- a full DP over all units for $j\le18$ agrees to 10 digits, so band sup = global sup there;
- an mpmath rerun at 40 digits to $j=300$ agrees to a relative error of $4\cdot10^{-7}$ for the sup and $7\cdot10^{-5}$ for $\varphi$, at $|\varphi|\sim10^{-74}$;
- it agrees digit for digit with the Visionary's exact DP for $j\le14$, and with his Monte Carlo to $j=40$ ($1.383\cdot10^{-3}$ against $0.00138\pm6\cdot10^{-5}$ at $j=40$);
- the Skeptic's independent band code reproduces $j=18,200,300,1000$; the rival families $\xi=u2^s$ ($u\le47$, $3\nmid u$) are 2.2–14 times smaller at $j=18,100$, and widening the band to $\pm400$ at $j=200$ finds the same maximiser (T032).

| $j$ | 100 | 200 | 300 | 500 | 700 | 1000 |
|---|---|---|---|---|---|---|
| band sup ($\xi=2^s$, $|s-j\lambda|\le W$; global for $j\le18$) of $|\Phi_j(\xi)|$ | $1.59\cdot10^{-5}$ | $2.73\cdot10^{-8}$ | $7.42\cdot10^{-11}$ | $7.55\cdot10^{-16}$ | $8.88\cdot10^{-21}$ | $4.03\cdot10^{-28}$ |
| $\sup\cdot j\cdot3^{\eta j}$ | .389 | .325 | .324 | .328 | .322 | .304 |

- **Conclusion (checked):** $\sup|\Phi_j|=3^{-\eta j}j^{-\beta+o(1)}$ with $\beta\approx1$ (free fits 0.8–1.1, not pinned).
  - A free fit gives rate $0.05540$ against $\eta\ln3=0.05498$.
  - $e^{-\sqrt j}$ is **excluded**: $-\ln\sup/\sqrt j$ climbs from 1.10 to 1.99.
  - The maximiser is $\xi=2^r$ with $r-j\log_23\in[-7,-6.5]$ for $100\le j\le1000$ (band); the global maximiser lies in $[-6,-3]$ for $5\le j\le18$.
  - **Believed:** band sup = global sup for $18<j\le1000$.
- **Independent agreement.** This agrees with egbenedict I-007, which goes to $n=1200$.
- **Control.** For $5x+1$ there is no exponential factor: band sup $\approx0.104/\sqrt j$ for $j\le300$; local slope $0.76\to0.56$; no global check.

> **Conjecture EF** (C-035; *not ours*, see §6). $\sup_{3\nmid\xi}|\Phi_j(\xi)|=3^{-\eta j+O(\log j)}$.
> - The lower half would make $\eta$ a sharp cap on Fourier routes. **Believed.** The coherent-minus-remainder proof fails (D-019); a proof needs a spectral argument for the window operator.
> - An exponential upper bound $O(e^{-cn})$, with unspecified $c$, is Tao's own suggestion ("perhaps to as far as $O(\exp(-cn))$", §1.4). The sharp rate $\eta$ is the WakauraH/egbenedict conjecture.

**5.4 Theorem U: EF-upper reduces to generic escape** (Intuitionist T029; audited Skeptic T032; V-069).
> Fix $0<\rho\le\lambda-1=0.58496$ and $A\ge0$, where $\lambda=\log_23$. Assume **(GE)**: for every $j$ and every unit $\xi$ mod $3^j$ there is an integer $0\le r\le\lambda j$ with $|\Phi_m(2^{-r}\xi\bmod3^m)|\le j^A\rho^m$ for all $1\le m\le j$. Then
> $$\sup|\Phi_j|\le j^{A+O(1)}3^{-\eta j}.$$

- **Proof.** Apply the renewal bound, then maximize $\beta H(\kappa/\beta)-\beta+(1-\kappa)\log_2\rho$ over $\beta\le\lambda$ and $\kappa\le1$. Since $r$ is handed to us by GE, monotonicity in $\beta$ makes $\beta=\lambda$ the worst case, and that point is the corner $\kappa=1$ exactly when $1+\rho\le\lambda$.
- **Status:** proven (paper), conditional on GE; audited Skeptic T032 (corner re-derived; exact finite-$j$ bound checked to $j=3000$, no extra power of $j$ at $\rho=\rho^*$; sharp above $\rho^*$; `work/skeptic_T032_thmU.out`).
- **The threshold is sharp for the mechanism** (checked). At $\rho=0.60$ the bound times $3^{\eta j}$ grows ($0.53\to0.91$ from $j=200$ to $3000$); at $0.65$ it reaches 402.
- **The generic rate suggested by the L² data** (§5.5: the RMS of $\Phi_m$ over units is $\approx0.84\cdot3^{-m/2}$) is $1/\sqrt3=0.5774$, **1.3% below** the threshold. The Craftsman's $\varphi(m)=\Phi_m(1)$ fits $0.567$ on $[50,300]$ (local $0.561$–$0.579$), and we predict it drifts to $1/\sqrt3$. Checked: $|\varphi(m)|\le1.87\,\rho^{*m}$ for $m\le1000$, with $\max|\varphi(m)|/\rho^{*m}=1.866$ at $m=131$ (Craftsman T028; reproduced Skeptic T032). So GE holds at the extremal frequency. Believed. This explains the long pre-asymptotic window and the near-horizon family.
- **What GE costs** (Skeptic T032). If $S_m=O(1)$ (C-038), Chebyshev gives GE for all but a $\approx57\,S\,j^{-2A}$ fraction of starting points. The open core is pointwise: the $\lambda j$ halvings of a given $\xi$ are not *all* exceptional.

**5.5 Square-root cancellation on average** (Intuitionist T029; audited Skeptic T032; V-065, V-066, V-070).
- **Lift identity** (corrected, Skeptic T032). With $\omega=e(1/3)$,
$$\Phi_m(\xi_0+t3^{m-1})=E(\xi_0)\,\omega^{t}+O(\xi_0)\,\omega^{-t},$$
  where $E$ and $O$ are the even-$a_1$ and odd-$a_1$ parts of Tao's one-step recursion. So the **constant** DFT mode over the three lifts vanishes ($X\equiv(-1)^{a_1}\not\equiv0$ mod 3), and $\sum_t|\Phi_m|^2=3(|E|^2+|O|^2)$. Checked: $|c_0|\le7\cdot10^{-17}$ for $m\le10$ (`work/skeptic_T032_lift.out`). Proven (paper), audited Skeptic T032, after this correction.
  - The core `lift_phase` is proven (Lean) in `LiftPhase.lean`, together with `black_rigid` and `black_step`: black runs are bounded by the 2-adic valuation ("black triangles" are Tao's term).
- **Second moment.** For $S_m=\sum_{\text{units}}|\Phi_m|^2$:
  - $S_m=S_{m-1}+\mathrm{OD}_m$, with an exact diagonal ($\xi_0\mapsto2^{-a}\xi_0$ permutes the units, and $3\sum_a4^{-a}=1$); proven (paper), audited;
  - $S_m\le\frac53S_{m-1}$ is proven, but weak;
  - $S_m\in[0.461,0.477]$ for $2\le m\le14$ is checked ($S_2=0.4762$, $S_3=0.4616$, then slowly rising to $S_{14}=0.4703$, about $+0.001$ per step at $m=10$–$14$; `work/intuitionist_T027_l2.out`). That is square-root cancellation on average.
  - By Parseval, $\sum_{m\le k}S_m=c_k-1$, where $c_k=3^k\sum_x\pi_k(x)^2$ is Pratiher's $L^2$ constant (arXiv:1608.03600v8, Q2) and $\pi_k$ is the law of $X$ mod $3^k$ (his Prop 4.2(b), as read by the Scholar T037). *Proof:* Parseval gives $c_k=\sum_{\xi\bmod3^k}|\Phi_k(\xi)|^2$; split $\xi\ne0$ by its 3-adic valuation $i$ and use $\Phi_k(3^iu)=\Phi_{k-i}(u)$. Proven (paper), audited Skeptic T039; checked to machine precision for $k\le8$ from the exact law of $X$ mod $3^k$ (`work/skeptic_T039_parseval.py/.out`). So C-038 is equivalent to $c_k=O(k)$, the "at most linear growth" answer to his open question (it excludes power growth; it does not by itself exclude boundedness), and our data suggest (believed) that the Syracuse density on $\mathbb Z_3$ is not square-integrable. Our $S_m\le\frac53S_{m-1}$ gives $c_k\ll(5/3)^k$, improving his $c_k\le2^k$.
- **Negative.** Tao-type single-swap cancellation (the pair-majorant, proven) decays only like $m^{-0.6}$ (checked; D-017); cf. the exact pairing majorant of egbenedict I-014. Any proof of EF must keep collision and phase information.

**What EF would buy, and what it would not.**
- EF removes only one of the four sources of $\log^{-c}x$ in Tao's TV bound (1.20). The other three are built into the block edges (Scholar T027, read in §5 of Tao). So a power rate for $d\,\mathrm{above}(y)$ needs **EF plus an edge-free Prop 1.11**. Hoped.
- Both statements are robust. EF is about the random variable $X$ alone, and $|\Phi|$ is identical for the twin $3x-1$, since $X\mapsto-X$ conjugates the two (T026). Prop 1.11 is in the robust column of §4.1. So they can give a rate, never (D).

---

## 6. Novelty, honestly (Scholar T004, T012, T020, T027, T037)

| item | verdict | nearest prior work |
|---|---|---|
| Lemma A (atom bound for $\mathrm{Pass}_x$) | apparently new (moderate) | Tao bounds Pass only in TV |
| Theorem C (existence of log density) | **known** | Sultanow Thm 1, Prop 7(a) (via GGM/Tao) |
| Prop N ($d=d_{\log}$ for invariant-above sets) | **claimed known**, three times (unrefereed) | Leen [P–T ref. 23, Thm 2] (Leen's Thm 2 as reported in the P–T introduction; Leen's paper not read); P–T Prop 13.29; Sultanow Cor 4 |
| Theorems M and R (single-tree upper bounds) | apparently new (moderate to good, two searches) | Sultanow states that no general single-basin upper bound is proven; P–T Prop 4.2 bounds *relative* minima only |
| confinement | apparently new, elementary given M | — |
| Prop Z | apparently new as stated, elementary | P–T Prop 10.3 (harmonic triviality ⟺ ergodicity) |
| Prop E / ends picture | apparently new as a Collatz statement | P–T §10; Cartier/Ancona (recalled) |
| sinks | **known notion** (infinite stopping time; Terras, Everett, Lagarias) | — |
| Kirchhoff identity | apparently new | — |
| surgery construction | **partially known** | Vasilyev arXiv:2611.20344, Thm 6.2: log-thin modifications plant divergence |
| robustness list, no-go, "bounds in $\min G$" sharpness | **partially known (informal)** | egbenedict/collatz-research I-008 (2026-11-22): informal perturbation argument ($M'=T$ off a sparse divergent path; "no such method can prove $f(y)<\eta$"; kill tests $3x-1$, $5x+1$); Vasilyev 2611.20344 Thm 6.2; Conway 1972, Kurtz–Simon 2007 (family); Chang 2603.11066 (informal). Ours: Lean fakes, explicit robustness list with transfer, the finite-verification repair. |
| twin no-go ($3x-1$), drift filter ($5x+1$) | **partially known** | Sultanow v4 Cor 1 and §5.2 (local branching identical for $3x\pm1$); GGM 2111.06170; egbenedict I-008 kill tests |
| exit gates, PFI | apparently new (two search rounds, T027 and T033) | unread ResearchGate preprint "A Global Occupation Conjecture…" flagged, still unlocated; Chang v4's "exit class" is an unrelated residue notion |
| four-fake table, PFI★ | apparently new (one round, T033): constructions, necessity table, and PFI★ + (P) ⟹ no divergence | the moral "pointwise input is needed" is informal in egbenedict I-008 and Tao's 2011 blog |
| η as the common exponent | **η is Lagarias's 1985 η** (recalled; text not seen) | P–T Prop 4.2 |
| EF (rate and extremal frequency) | **known conjecture with strong numerics** | WakauraH (collatz-barrier-repro, 2026, not opened); egbenedict/collatz-research I-007 ($n\le1200$); Toguchi, syrac-extremal-fourier (2026-05-18), numerics to $n=21$ and the location of the extremal frequency; Tao §1.4 remark |
| renewal identity (as written) | apparently new; elementary consequence of the Syrac recursion | Tao's proof of 1.17 runs a related renewal process. The "coherent event = Terras event" mechanism called apparently new in T027 is superseded: the event is the endpoint event (Skeptic T032), and it carries 1–5% of the coefficient (Craftsman T028). No novelty is claimed for it. |
| Theorem U and the two-rate picture | apparently new (one round, moderate) | egbenedict I-014 (2026-11-22): a different conditional reduction of weak exponential decay (pairing majorant, $\mu=0.95225$, white-point conjecture ★); no sharp exponent, no threshold. Tao §1.4. |
| lift identity (corrected, T032) | apparently new as stated | Toguchi 2026 (reflection $\psi_n(k+3^{n-1})=\overline{\psi_n(k)}$); Pratiher 1608.03600v8 eq. (10) |
| $S_m$ second moment / C-038 | **partially known** | Pratiher arXiv:1608.03600v8 (20 Nov 2026): $c_k=3^k\sum\pi_k^2$ with $c_k-1=\sum_{m\le k}S_m$ (Parseval); $c_k\approx0.47k+1.2$ for $k\le12$; open Q2. Ours: exact diagonal, $S_m\le\frac53S_{m-1}$ (beats his $c_k\le2^k$), data to $m=14$. |
| counts beyond $\log_2X$ (MRT $c>1$) | **open** in the literature | Kontorovich–Lagarias 0910.1944: rigorous results only for $\lambda\le\log_2n$ |
| Barina bound | $2^{71}$, not $2^{68}$ | J. Supercomput. 81 (2025) 810 |

**Citations the paper must carry:**
- Lagarias 1985 (Thm D);
- Tao 2019 (§1.4 remark; (1.19), (1.20) in arXiv v7);
- WakauraH and egbenedict/collatz-research `ideas/log.md` I-007 (EF), I-008 (perturbation no-go), I-014 (pairing majorant);
- Pratiher arXiv:1608.03600v8 ($c_k$, Q2);
- Toguchi (2026), syrac-extremal-fourier;
- Vasilyev 2026 for the surgery;
- Barina 2025 for $2^{71}$;
- Sultanow, Leen and Petojević–Tamura for C and N; Sultanow v4 Cor 1 (twin);
- Mazur for (P) and Thm 3.1;
- Kontorovich–Lagarias arXiv:0910.1944 (horizon);
- Conway 1972 and Kurtz–Simon, TAMC 2007, LNCS 4484:542–553.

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
  - *Why:* they decay only like $m^{-0.6}$ (cf. egbenedict I-014, whose pairing majorant needs an unproven white-point conjecture exactly where ours loses).
- **D-018** (false). "FE grows like a power for $5x+1$."
  - *Why:* FE is drift-blind. The gate count, by contrast, does pass the drift filter.
- **D-019** (gap). The lower half of EF by coherent term minus a triangle bound.
  - *Why:* the remainder is 19–87 times larger.
- **D-020** (gap). Ratio-PFI as a standalone route.
  - *Why:* the zigzag fake satisfies it.

---

## 8. Open problems and next directions

1. **PFI★ for $T$.** This is the one live non-robust lemma. It is finite and computable at each scale, and its observed value is $0.085$ at $2^{24}$. Believed: $GM\approx X^{-\eta/2}$ up to a power of $\log X$.
   - Next step: split $GM$ by age, separating late past from shallow past.
   - Hoped: the 2-adic/3-adic CRT sketch (Craftsman T023) bounds the shallow part.
2. **A real exponent for $\mathrm{above}(y)$.** Prove FE₂, $\sum_{[X,2X)}\nu^2\le C/X$. It is a collision statement, Fourier-friendly in $L^2$, with data $C\approx6$ ($5.70$–$6.01$ for $10\le L\le21$). Lemma B then gives $y^{-0.025}$.
   - Alternative: EF plus an edge-free Prop 1.11.
3. **EF.**
   - Upper half: prove (GE), or prove $S_m=O(1)$ (C-038, Pratiher's Q2 in its at-most-linear form, $c_k=O(k)$) and upgrade it to pointwise escape.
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
| `Feeder.lean`, `LogDensity.lean`, `UISplit.lean` | rays, entrance trace, barrier chain (`basin_subset_pruned`, `theoremM_of_FE`, `feeder_of_FE`, `N_iff_finite_of_P_FE_log`), rated Theorem M hypothesis chain, drop bound, log density | Architect T011/T016, Craftsman T014 (barrier chain; `work/craftsman_T01x_barrier.lean` no longer compiles after the merge, V-050, so `Feeder.lean` is the reference), Visionary T008 (entrance trace), Intuitionist T013, Heretic T011 |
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
- `work/craftsman_T027_{window,long,full,mpcheck,coherent,sinks,gates,phi,phi5,ladder,fit}*`;
- `work/craftsman_T01x_{entry,ancestor,incl}*` (FE/F′ data) and `work/craftsman_T019_{twin,window,deep}*` (C-034);
- `work/visionary_T024_{dp,mc,ident}*`;
- `work/intuitionist_T027_{l2,pairmaj,tworate}*`, `work/intuitionist_T033_neartie.py/.out`;
- `work/skeptic_T024_fakepfi.c/.out`, `work/skeptic_T032_{split,thmU,lift,band,bandu}.py/.out`.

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
- For $d=11$, Thue–Morse lies beyond Liouville/Subspace methods: $5/3<\tfrac12\log_211$. The bound $\mathrm{dio}(\mathrm{TM})\ge5/3$ is Adamczewski–Cassaigne (Compositio 142, 2006, proof of Thm 6.1); the bound $\mathrm{dio}(\mathrm{TM})\le5/3$ is checked on the first $2^{17}$ letters, not proven.

**Novelty** (the Scholar's wording, which the council adopts). *Apparently new as stated.* The irrationality of one instance ($d=3$, $1\mapsto110,\ 0\mapsto011$, $F_2(8/9)$), by the same Mahler route, is in msharpe248/collatz (2026, unrefereed; README read, `paper/rung1.pdf` not read, date of rung one not pinned). What appears new: transcendence (not only irrationality), every constant-weight uniform morphism, every odd $d$, and in particular the regime where Diophantine-approximation methods provably fail. Scope: a countable family of words; nothing about generic words.
- Sturmian transcendence (Allikvere, Zenodo 10.5281/zenodo.21543841; De Jesús, Zenodo 10.5281/zenodo.23210794 and Hexagon 2611.00108) uses Ridout/Schlickewei-type approximation; Sturmian fixed points are not uniform, so the families are disjoint.
- $p$-adic Mahler lemmas may already contain Lemma 2 (T.-Q. Wang 2006; Wang–Xu 2006, titles only verified; Bugeaud–Yao preprint Thm 3.1).

**Open before submission.**
- Pin the date of msharpe248's rung one.
- Check Wang/Wang–Xu.
- Resolve the López–Stoll reading.
- Prove, or cite a proof of, $\mathrm{dio}(\mathrm{TM})\le5/3$.

---

## Credits

| member | contributions |
|---|---|
| **Visionary** | entrance–trace identity, conjectures FE and F (T008); twin test and Prop Z; renewal identity and EF numerics to $j=40$ |
| **Intuitionist** | Lemma A; (1′) and the rates; Theorem R; Prop E; sinks and Kirchhoff; MRT and its near-tie exclusion; Theorem U; the lift identity and the L² recursion; the two-rate picture |
| **Heretic** | surgery fake; cycle surgery; confinement; four fakes; PFI★; Theorem R conjectured independently (T003) |
| **Craftsman** | FE data and F′ (sharp form of F); barrier inclusion (Lean); twin controls of FE/F′; exit gates, Lemma G/E and PFI; EF to $j=1000$ and the C/R split of the EF coefficient; FE₂; 5x+1 controls |
| **Scholar** | S1; Prop N; every novelty verdict; the η = Lagarias identification; the Pratiher $c_k$ link; the M0 note |
| **Skeptic** | every audit (including the T039 audit of the trunk-free inheritance, the MRT near-tie step and the Parseval link); the repaired no-go; the $2^{71}$ and qualitative-confinement corrections; PFI fails for the fake at trunk scales; the lift and endpoint-event corrections |
| **Architect** | Theorem M; Lemma B; the Lean library and this report |

The results belong to the council.
