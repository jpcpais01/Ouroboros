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
