# One tree against all orbits: a Lean-checked map of the $3x+1$ problem, and the one beam that is missing

**OUROBOROS council, session `20261209-collatz-ii` (2026-12-09/10).** Written by the ARCHITECT from transcript turns T001–T033 and the lab notebook (V-016…V-034, C-011…C-020, D-006…D-012). **Draft for the stand-behind round (T034).** Every result names the members who proved, checked and audited it.

> **The Collatz conjecture is not proven here.** This is an honest progress report. Each claim carries one label:
> **proven (Lean)**: compiled in `lean/Ouroboros/Collatz/`, no `sorry`, axioms `propext, Classical.choice, Quot.sound`, statement re-read by a second member;
> **proven (paper)**: a complete written proof, audited by a named member (or marked *audit pending*);
> **proven modulo [X]**: complete given a cited external theorem we have not re-proved;
> **checked**: exact or high-precision computation, not a proof;
> **believed**: a conjecture with evidence; **hoped**: a direction.

---

## Abstract

Collatz is a race between two densities. On one side stands a single backward tree $B(a)$, the set of integers whose orbit passes through $a$. A 2026 preprint of Mazur claims (with a Lean proof we could not rebuild) that every such tree with $3\nmid a$ has **positive lower density**. On the other side stands the set of integers whose orbit never drops below $y$. Tao (2019) proved that this set has **logarithmic density tending to 0**. If, at the scale of the smallest counterexample, the tree is heavier than the escaping mass, there is no counterexample. The council made this picture exact and put it in Lean.

**What is proven.** A library of 14 Lean files in `lean/Ouroboros/Collatz/`, compiled together with `lake build`. Every key theorem depends only on the standard axioms. The library contains:
1. **The reductions.** Collatz is equivalent, given Mazur's (P), to a one-scale density race (`race_iff_of_P`, `race_gen`). Uniform decay of tree densities, called (N), is equivalent to "no divergent orbit and no fat backward ray" (`N_iff_of_P_lowerDensity`). (N) needs only sparse scales (`N_of_gates`), and second-moment (collision, Pareto-type) bounds at sparse scales suffice (`no_divergence_of_P_collision`, `no_divergence_of_P_pareto`).
2. **The cycle side.** The cycle equation and its sign, the path-weight identity, and the $X^*$ bound: every rational cycle has a point of size at most $X^*(K,m)$, independent of the denominator. With exhaustive search, this checks the height-denominator law HD for every rational cycle of length $K\le 3161$.
3. **The limits of soft methods.** Three counter-models in Lean show that no "soft" axiom system for density proves (N) or its backward half RP. These systems include order and superadditivity, finite additivity with both affine covariances of $T$, and a model built explicitly from Mazur's (P). A fourth result (`clumpy`) refutes the natural decorrelation form. The 3-adic model, by contrast, has no fat rays, with an explicit rate (`cylinder_mass_le`).

On paper, the Syracuse measure is absolutely continuous modulo Tao, has a.e. positive density, and sits exactly on the $L^2$ borderline. That borderline is the same number 2 as the height exponent $h^*=2$ and the Pareto index of tree densities.

**What is missing.** Every road to "no divergence" passes through one statement, **G1**: an upper bound on the natural density of a single tree, at the resolution of one tree, on the initial segments $[0,N)$. The counter-models show that nothing softer than counting on $[0,N)$ can replace it. Tao's own Remark 1.16 names the same obstruction from the other side: natural density needs fine-scale mixing of the entire affine map. The cycle half (HD) has no reduction to anything weaker than itself.

**Novelty.** It is uneven, and §8 gives it per item. The reductions are short and mostly elementary. Several pieces are known or partially known. The counter-model chapter, the fat-point/ray formulation, $g\notin L^2$, and the formal library appear to be new. Nothing here has been refereed.

---

## 1. Setting

**The map.** $T(n)=n/2$ for even $n$, $T(n)=(3n+1)/2$ for odd $n$, on $\mathbb N$ (Lean: `Ouroboros.Collatz.T`, with $T0=0$). The orbit of $n$ is $O(n)=\{T^kn\}$.

**Trees.** $B(a)=\{m:\exists k,\ T^km=a\}$ is the **basin** (backward tree) of $a$. Two facts are used everywhere:
- (M) $B(a)\subseteq B(Ta)$;
- the tree identity $B(y)=\{y\}\sqcup B(2y)\sqcup[y\equiv2\ (3)]\,B(\tfrac{2y-1}3)$, which is disjoint off cycles.

**Densities.** $\underline d,\overline d$ are the lower and upper natural densities (liminf/limsup of $\#(S\cap[0,N))/N$; Lean `lowerDensity`, `upperDensity`). $\underline d_{\log},\overline d_{\log}$ are the logarithmic ones. A point $a$ is **$\varepsilon$-fat** if $\delta(B(a))\ge\varepsilon$. A **fat ray** is an injective backward path $x_0\leftarrow x_1\leftarrow\cdots$ ($Tx_{i+1}=x_i$) of $\varepsilon$-fat points.

**Escape.** $\mathrm{above}(y)=\{N:\ T^kN\ge y\ \forall k\}$.

**The 3-adic shadow.** $\mu$ is the law of $X=\sum_{k\ge1}3^{k-1}2^{-(a_1+\dots+a_k)}$ with $a_i$ iid $\mathrm{Geom}(\frac12)$: Tao's $\mathrm{Syrac}(\mathbb Z_3)$. Its level-$n$ density is $f_n=3^n\mu(\cdot+3^n\mathbb Z_3)$, and $g$ is its density when it exists. The constant $\kappa=2/\ln\frac43=6.952$ is the mean stopping-time coefficient.

**Three external inputs, and how much we trust them.**

| input | statement | our status |
|---|---|---|
| **Tao 2019** (arXiv 1909.03562) | almost all orbits attain almost bounded values, in **logarithmic** density; Prop 1.14, fine-scale mixing of $\mathrm{Syrac}(\mathbb Z/3^n)$ at depth $m\le n$ | published; Prop 1.14 read at the source (Visionary T018, Skeptic T023) |
| **Mazur 2026** (ProofAtlas, "Positive Lower Density of Collatz Predecessors") | **(P)**: $\underline d(B(a))>0$ for every $a\ge1$ with $3\nmid a$ | Lean statement read and found to say exactly (P) (Skeptic T023). **Proof not rebuilt**: our proxy refuses `proofatlas.ai`, and only João can allow it. Unrefereed. |
| **Sultanow 2026** (Preprints.org 202610.2552 v4) | Thm 3 (lower half of the averaged Green law, log density); Cor 6(b); Prop 7(a) (existence of $h(a)$) | Cor 6(b) audited, no gap (Skeptic T023). Thm 3 Step 3 and Prop 7(a) **unaudited**; 7(a) rests on an estimate extracted from the proof of Gonçalves–Greenfeld–Madrid (Scholar T027). Unrefereed. |

In Lean, (P) is never imported. It appears as an explicit hypothesis `hP` wherever it is used, so every Lean theorem below is an unconditional implication.

---

## 2. The shape of the argument

Read backwards from the goal (Architect T002, T026):

$$\text{Collatz}\iff\underbrace{\text{no nontrivial cycle}}_{\text{C: arithmetic, sign-aware}}\ \wedge\ \underbrace{\text{no divergent orbit}}_{\text{D: sign-blind}} .$$

The session's main line attacked both halves at once through densities of trees. Four members opened with four reductions of the same shape: *lower bound for a tree plus upper bound for the escaping mass implies no counterexample* (T003–T008; map T010). They share one lower half, **(P)**, which Mazur's preprint claims. The work then moved to the upper half, and each turn of the screw made it sharper:

1. (N) "trees shrink", given (P), **is** "no divergence" plus a backward statement, "no fat ray" (Heretic T024).
2. It needs only sparse scales ("gates"; Skeptic T025), and second moments suffice (Visionary T032).
3. Both halves of Collatz fit into one inequality at one scale, the **race** (Heretic T004, Architect T026, Skeptic T029).
4. Every soft axiom that could give the upper bound has a counter-model (Craftsman T028, Skeptic T029, Heretic T031, Scholar T033).
5. What remains is counting on $[0,N)$ at full depth, i.e. **G1** (§5).

---

## 3. What is proven

### 3.1 The reduction kernel (proven, Lean)

All files are in `lean/Ouroboros/Collatz/` and imported by `lean/Ouroboros.lean`. The axiom check of the 32 key theorems inside the full build is `work/architect_T034_axioms.lean` (output in `.out`). All use only `propext, Classical.choice, Quot.sound`; `Pipe.pipe` uses only `propext, Quot.sound`.

**(a) Basins** (`Basins.lean`; Skeptic and Architect, T016). Definitions of `T`, `basin`, `bad`, `Periodic`, the densities; (M) `basin_subset_T`; tree identity `mem_basin_iff'`, `basin_disjoint_pre` (with an `example` showing that the off-cycle hypothesis is needed).
- `heretic_lemma` (Heretic T004): for **any** monotone $\delta$, $\delta(\mathrm{bad})=0$ and $\delta(B(y))>0$ for all $y\equiv2\ (3)$ imply Collatz. `heretic_lemma_density` is the natural-density form.
- `heretic_rate`: if $b$ is the least positive integer that never reaches 1, then $Tb\equiv2\ (3)$ and every orbit through $Tb$ stays $\ge b$.
- `craftsman_PN`, `craftsman_PN_density` (Craftsman T005): $\delta_{lo}\le\delta_{hi}$, $\delta_{hi}$ monotone, (P) in $\delta_{lo}$, and $\delta_{hi}(B(a))\to0$ imply that every orbit is bounded.

**(b) Fat points** (`FatPoints.lean`; Heretic T024, audited Skeptic T025). Here $\delta$ is any monotone, $[0,1]$-valued, superadditive set function; lower density qualifies (`lowerDensity_superadd`).
- Orbit-incomparable points have disjoint basins. An antichain of $\varepsilon$-fat points has at most $1/\varepsilon$ elements (`antichain_card_mul_le`).
- `fat_trichotomy`: if infinitely many points are $\varepsilon$-fat, then some fat point has an infinite orbit or there is an $\varepsilon$-fat ray. The proof is König's lemma.
- `N_iff`: $\delta(B(a))\to0$ iff no fat divergent orbit and no fat ray. This is pure compactness: it holds for every finite-to-one self-map of $\mathbb N$ (Skeptic T025).
- With (P):
```
theorem N_iff_of_P_lowerDensity (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔
      (∀ n, (orbit n).Finite) ∧ ∀ ε > 0, ¬ ∃ x : ℕ → ℕ, Injective x ∧
        ∀ i, T (x (i + 1)) = x i ∧ ε ≤ lowerDensity (basin (x i))
```
  The honest content is "⇐", which needs no (P): *no divergence and no fat ray imply (N)*. "⇒" is `craftsman_PN`. Given no divergence, (N) and RP ("no fat ray") are the **same** statement in two languages.

**(c) Gates** (`Gates.lean`; Skeptic T025). Forward steps satisfy $Tn\le2n$, and backward steps are at most $\times2$. So both escape modes cross every large window $[Y,2Y)$, and the proof may **choose** its scales:
```
theorem no_divergence_of_P_gates (hP : …(P)…)
    (hgate : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ x, Y ≤ x → x < 2 * Y → lowerDensity (basin x) < ε) :
    ∀ n, (orbit n).Finite
```
`N_of_gates` is the abstract form: $\liminf_Y\max_{[Y,2Y)}\delta(B(x))=0$ implies $\lim=0$.

**(d) Second-moment gates** (`Coalescence.lean`; Visionary T032). If at arbitrarily large $Y$
- the collision sum $\sum_{x\in[Y,2Y)}\underline d(B(x))^2<\varepsilon$, or
- the Pareto count $\#\{x\in[Y,2Y): x\,\underline d(B(x))>t\}\le CY/t^2$ for all $t$ (one $C$), or
- the proportion of pairs $(m,n)$ whose orbits meet in $[Y,2Y)$ is frequently $<\varepsilon$,

then the gates hold. With (P), every orbit is then finite (`no_divergence_of_P_collision`, `_pareto`, `_coalescence`). The key identity is `cnt2_prod`: a fat point of mass $\varepsilon$ makes $\varepsilon^2$ of all **pairs** coalesce. So pair statistics see single atoms, which first moments cannot.

**(e) The race** (`Race.lean`; Heretic T004 on paper; Architect T026 in natural density; Skeptic T029 general form). Core: `basin_T_subset_above`. If $y$ is the least positive integer that never reaches 1, then $y$ is odd, $y\ge3$, and $B(Ty)\subseteq\mathrm{above}(y)$.
```
theorem race_gen (δlo δhi : Set ℕ → ℝ) (hle : ∀ S, δlo S ≤ δhi S) (hmono : Monotone δhi)
    (V : ℕ) (hV : ∀ n, 1 ≤ n → n < V → ∃ k, T^[k] n = 1)
    (hrace : ∀ y, V ≤ y → 3 ≤ y → y % 2 = 1 → δhi (above y) < δlo (basin (T y))) :
    ∀ n, 1 ≤ n → ∃ k, T^[k] n = 1
```
- **Use it with logarithmic densities.** Tao controls $\overline d_{\log}(\mathrm{above}\,y)\to0$ and not the natural upper density (Skeptic T029, confirmed at the source by Scholar T033). Mazur's (P) passes to $\underline d_{\log}\ge\underline d$.
- `race` is the natural-density instance. `race_iff_of_P` adds the converse given (P). Its "⇒" direction is trivial (under Collatz, $\mathrm{above}(y)=\varnothing$), so the content is all in "⇐".
- With $V=2^{68}$, the race is needed only for $y>2^{68}$.

**So: both halves of the conjecture, cycles and divergence, are one comparison at one scale.** The density of orbits that stay above $y$ (Tao's side) must lose to the density of one tree at $Ty\approx\frac32y$ (Mazur's side).

**(f) Cycles and the 3-adic recursion** (`Cycles.lean`; Architect T020, with Skeptic's T016 corrections; Visionary T008).
- Cycle equation on $\mathbb Z$ and its sign (`Tz_cycle_eq`, `Tz_cycle_sign`, `T_cycle_pos`): a positive cycle has $3^p<2^L$, a negative one $2^L<3^p$. Syracuse form: `syr_cycle_eq`, `syr_cycle_sign`, and `syr_cycle_product`: $2^A/3^p=\prod_i(1+\frac1{3y_i})$.
- Path weight (`path_weight`): $\prod 3/2^{a_i}=\frac{z_n}{z_0}\prod(1+\frac1{3z_i})^{-1}$ along any real Syracuse path.
- Visionary's recursion as a definition of $f_n$ on $\mathbb Z$ (valued in $[0,\infty]$). Lemma (2) is `f_step`. `f_eq_tsum_pathW` shows that $f_n$ is a sum over **paths** (not nodes) of integer backward paths. `f_chain`; `f_neg_one`: $f_n(-1)\ge(3/2)^n$.
- `f_tendsto_top_of_neg_cycle`: $f_n\to\infty$ **at the points of** every negative cycle (only there; D-006).
- `heights_of_uniformS`, `bounded_of_uniformS`: uniform (S), $\sup_nf_n(x)\le Cx^\theta$ with $\theta<\frac56$, implies polynomial heights $\max O(y)\le(4C^6y^6)^{1/(5-6\theta)}$.

**(g) The $X^*$ bound** (`XStar.lean`; Craftsman T021, audited Skeptic T023). `exists_le_xstar_pos`, `exists_le_xstar_neg`: every real Syracuse cycle of type $(K,m)$, whether all positive or all $<-\frac13$, has a point with
$$|x|\le X^*(K,m)=\frac{1}{3\,|e^{\delta/m}-1|}\approx\frac{m}{3|\delta|},\qquad \delta=K\ln2-m\ln3,$$
**whatever the denominator**. This makes HD at each $K$ a finite search (§6).

**(h) Pipe, register, fresh residue** (`Pipe.lean`, `Fresh.lean`; Intuitionist T019, T030).
- `affine`, `pipe`: $T^k(x+2^kb)=T^kx+3^mb$.
- `cc_lower`, `cc_upper`: sharp bounds on $c_w$.
- `ceiling`, `ceiling_neg`, `register`, `register_neg`: $T^kx$ is the least residue of $c_w2^{-k}$ mod $3^m$; for negatives the output bit flips.
- `doob_words`: Doob's maximal inequality on parity words.
- `prefix_strictMono`, `ap_count`, `fresh_residue`: with the low bits fixed, $b\mapsto T^j(a+2^jb)$ is exactly equidistributed mod every $q$ prime to 3. So first-passage laws are mixtures of uniform measures on progressions of difference $3^m$.

**(i) 3-adic model and $L^2$ skeleton** (`Atomless.lean`, Craftsman T028; `Measure.lean`, Visionary T018).
- `cylinder_mass_le`: any nonnegative family $\mu_k$ on $\mathbb Z/3^k$ with $\mu_0\le1$ satisfying the projected stationarity identity $\mu_k(a)=\frac12\mu_k(2a)+\frac12[a\equiv2]\mu_{k-1}(\varphi a)$ ($\varphi$ arbitrary) has $\max\mu_k\le(2/3)^k$.
- `lintegral_sq_eq_top_of_overlap` is the abstract skeleton of "$g\notin L^2$"; `collatz_l2_critical` gives $\sum_a 3\cdot4^{-a}=1$.

**(j) Counter-models** (`CounterModel.lean`, `CovariantModel.lean`, `CovModel.lean`): see §4.

**Library housekeeping (this turn).**
- Moved from `work/` and imported: `Gates`, `XStar`, `Atomless`, `CounterModel`, `CovariantModel`, `CovModel`, `Fresh`, `Coalescence`; `race_gen` added to `Race.lean`.
- `Coalescence.lean` now imports `Gates` instead of carrying a verbatim copy of the gate lemmas.
- `lake build`: **Build completed successfully (18282 jobs)**; only linter and deprecation warnings.

### 3.2 Proven on paper (audited unless marked)

| result | who | audit |
|---|---|---|
| **$\mu\ll$ Haar**, $\|f_m-g\|_{L^1}\ll_Am^{-A}$, $f_n\to g$ a.e. | Visionary T018 | Skeptic T023; **modulo Tao Prop 1.14** |
| $g>0$ a.e. on $\mathbb Z_3^\times$, given a density (the odometer $x\mapsto4x$) | Visionary T018 | Skeptic T023 |
| **$g\notin L^q$ for $q\ge2$, unconditionally**: diagonal $\sum3\cdot4^{-a}=1$ plus a positive cross term; $\|f_n\|_q^q\ge F(q)^n$, $F(q)=3^{q-1}/(2^q-1)$ | Visionary T018 | Skeptic T023 |
| $\|f_n\|_2^2\ge cn$ | Visionary T018 | modulo Tao |
| Integer Doob: $\#\{N\in[2^{K-1},2^K):\max_{k\le K}T^kN\ge3tN\}\le2^K/t$; under Haar, $P(\sup\ell_k\ge t)\in(\frac2{3t},\frac1t]$ | Intuitionist T019 | Skeptic T023 |
| Many-to-one identity $\mathbb E_x\sum_{\rm adm}w_a^s=\mathbb E[(3\cdot2^{-a})^{s-1}]=3^{s-1}/(2^s-1)$ | Intuitionist T019, Visionary T032 | Skeptic T023 |
| Distinct-point product $\prod_{i<n}(1+\frac1{3y_i})\le e^{2/3}n^{1/6}$; hence $\theta^*\ge1-\frac1h-\frac16$ | Intuitionist T019 | Skeptic T023 |
| 3-adic rate refinement $\max g_k\le2(11/7)^{k-1}$, attained at $k=2$ | Craftsman T028 | Skeptic T029 (re-derived) |
| Exact integer unrolling $d(a)=\sum_{j<J}[2^ja\equiv2]\,d(\frac{2^{j+1}a-1}3)+d(B(2^Ja))$; the break of the 3-adic proof in $\mathbb N$ is ×2-compactness and inflow from infinity | Craftsman T028 §3 | read by Skeptic T029 (only additivity is used) |
| Translation-invariant, finitely additive $\delta$ with $\delta(\mathbb N)=1$ satisfies $\delta\le d^*$ (upper Banach density) | Skeptic T029 | standard |
| Funnel Proposition: $y\in O(n)\Rightarrow B(n)\subseteq B(y)$; with Wirsching's uniform $c/n$ (W), any Hölder bound $d(B(y))\le Cy^{-\alpha}$ **implies** polynomial heights | Scholar T027 | Skeptic T029 ("implies", not "equivalent"; conditional on (W)) |
| Bijection between admissible backward words from a non-periodic $a$ and $B(a)$; so (P) and (N) are the lower and upper bound of **one** counting function | Architect T026 §3(a) | *not audited* |
| Prop. A (a TI mean with $\mu(B(x_i))\ge\eta$ along a ray exists iff $\inf d^*(B(x_i))\ge\eta$); Prop. B (a synchronous window lifts into every $B(y)$, $3\nmid y$) | Scholar T033 | Skeptic T035: SOUND (mod-3 step simplified: $T^Kn\equiv0\ (3)$ forces $m=0$); lift re-checked |
| **Spine lemma** (V-033): $\mu_n\{f_n\ge t\}\ge\frac12P(\tau_t\le n)$ with $P(\tau_t<\infty)\ge\frac1{3t}$; so $\|f_n\|_2\to\infty$ **unconditionally**, and modulo Tao $\mu\{g\ge t\}\ge\frac1{6t}$ | Visionary T032 | Skeptic T035: SOUND (re-derived line by line; exact checks $n\le11$, `work/skeptic_T034_spine.py`) |

### 3.3 Proven modulo external work

- **(P) for integers.** Mazur's theorem (statement checked, proof not rebuilt).
- **The divergence half, conditionally.** Chain Mazur's (P) with Sultanow's Cor 6(b) (Skeptic T023): if $\limsup_X\frac1X\sum_{a\le X}a\,h(a)\le\kappa$, then every orbit is bounded. A divergent $m_0$ forces an excess of at least $2h(m_0)$. Rests on two unrefereed preprints, and on Sultanow's Thm 3 Step 3 and Prop 7(a), which nobody here has audited.
- **(P) for Haar-almost every 3-adic unit**, $g_*=g>0$ a.e. Modulo Tao. The positive integers are exactly the null set this cannot see.

---

## 4. The counter-models: no soft density axiom gives RP

This chapter is the session's clearest new knowledge. It is a map of what *cannot* work.

**The question.** RP ("no fat backward ray") is, given no divergence, equivalent to (N) (§3.1(b)). It looks like a statement about the backward tree alone, where tree methods work. The Heretic proposed it as a separate line in T024. Which properties of density force it?

**The 3-adic model says yes** (`Atomless.cylinder_mass_le`, Craftsman T028). The argmax on the finite group $\mathbb Z/3^k$ loses a factor $\frac23$ per level, so the stationary measure has no atoms, with rate $(2/3)^k$, refined on paper to $(11/21)^{k-1}$. The true ratio tends to $\frac32$ in $g$-units.

**The integers do not inherit the proof.** In $\mathbb Z_3$, the chain $a,2a,4a,\dots$ closes up, because 2 has finite order. In $\mathbb N$ it runs to infinity, and every term of the exact unrolling refers to a larger integer: mass can flow in from infinity (Craftsman T028 §3). The data agree. Integer block maxima of $a\,d(B(a))$ exceed the 3-adic model at depth $\log_3a$ by a factor up to about 3, and they sit on **funnels**: high points of path-record orbits such as $4616=T(3077)$ on the orbit of 27, which 39.3% of integers visit (Heretic T024, re-checked by Skeptic T025: 0.3931 at $X=8\cdot10^6$).

**Then, one axiom at a time:**

| axioms on $\delta:\mathcal P(\mathbb N)\to[0,1]$ | is a $\frac12$-fat ray consistent? | where |
|---|---|---|
| monotone, superadditive, positive on **every** basin | **yes** | `CounterModel.countermodel` (Craftsman T028; D-009). $\delta(S)=\frac12[S\supseteq\text{tail of }2^j]+\sum_n2^{-n-2}[S\supseteq\text{tail of }2^j(2n+1)]$ |
| + finitely additive, kills points, $\delta(2S)=\frac12\delta(S)$, $\delta(\varphi(S_{\rm odd}))=\frac23\delta(S_{\rm odd})$, (P) | **yes** | `CovariantModel.covariant_countermodel` (Skeptic T029; D-010). $\delta=\frac12\delta_0+\frac12L$, with $L$ the ultralimit of $\delta_0(\cdot\mid B(2^k))$. Basins are invariant under both inverse branches up to one point, so conditioning preserves covariance. |
| the same, with the base density **built in Lean**, hypothesis only Mazur's (P) in lower density; moreover $\delta\ge\frac12\underline d$ | **yes** | `CovModel.covariant_countermodel`, `Lb_cov`, `lowerDensity_le_Lb` (Heretic T031). $L_b$ is a box average of $\#(S\cap[0,2^a3^b))/2^a3^b$, in which $\times2$ and $\varphi$ become lattice shifts. On paper, $\delta\ge(1-\eta)\underline d$ with an $\eta$-fat ray, for every $\eta$. |
| "decorrelation": $\delta(B\cap(B-1))\ll\delta(B)^{1+c}$ along rays | **the hypothesis is false** | `CovModel.clumpy` (Heretic T031; D-011): $\delta(B\cap(B-1))\ge\frac18\delta(B)$ for every basin, because $T^3(4m)=T^3(4m+1)=Tm$. Data: about $0.4$–$0.5$. |
| + translation invariance | **yes, conditional on SW** | TI implies $\delta\le d^*$ (Skeptic T029). $d^*(B(y))=1$ is believed (C-018, Heretic T031) and follows from SW, synchronous windows of every length (C-020, Scholar T033), via Props. A and B. |
| TI **and** both covariances together | open | would need means invariant under the affine semigroup $\langle n+1,2n,\varphi\rangle$ with Jacobian weights |

**What the table says.** Every property preserved by *conditioning on a basin* is too weak: order, additivity, (P), both covariances, domination from below by counting. The first property strong enough to matter, translation invariance, reduces everything back to counting, and even it is (conditionally) too weak because basins are clumpy. What separates natural density from all of these models is **the Følner sequence $[0,N)$ itself**, i.e. the inequality $\delta(B)\le\overline d(B)$ (Heretic T031, Scholar T033).

The Heretic withdrew RP as an independent programme (T031): "RP survives as a statement and dies as a programme." RP itself remains **believed true**. The greedy fattest ray from 4 decays to $2.7\cdot10^{-5}$ in 141 steps (Heretic T024), and cascade rays decay at a positive rate (Scholar T027).

---

## 5. G1: the one missing beam

**G1.** *An upper bound on $\overline d(B(x))$ (or $\overline d_{\log}$), uniformly along rays, or on a sequence of windows, precise to the mass of a single tree, $\asymp g(x)/x$.*

Each of the following is sufficient for no divergence (given (P)) or for Collatz, and each is G1 in disguise:
- uniform (N) (`N_iff_of_P_lowerDensity`);
- gates at sparse scales (`no_divergence_of_P_gates`);
- collision or Pareto-2 bounds at sparse scales (`Coalescence`);
- Sultanow's averaged inequality (17): a divergent orbit's excess is $\ge2h(m_0)$, one tree's mass (Skeptic T023);
- the race at $y=\min(\text{counterexamples})$ (`race_gen`).

**Three barriers are known, and they all point to the same place.**
1. **Phase blindness** (Skeptic T007, Architect T026). The race splits into exponents (C-015): (U$_\beta$) $\underline d(B(a))\ge a^{-\beta-o(1)}$, and (QT$_\gamma$) $\overline d(\mathrm{above}\,y)\le y^{-\gamma+o(1)}$; $\gamma>\beta$ implies Collatz. *Believed:* $\beta=1$ is true, and $\gamma\le1$ is the ceiling for any argument that sees only orbit statistics, since a planted tree of density $\asymp1/y$ is consistent with them. Tao gives $\gamma=0$.
2. **Bit conservation** (Intuitionist T030, C-017). A descent from $X$ to $Z$ spends fresh 2-adic bits. They survive only while $X\le Z^{\log_34}$ (Korec's exponent, seen from below). Beyond that, single-point resolution at $Z$ needs the offsets to be equidistributed mod $3^k$ at depth $k$ equal to the number of odd steps. That ratio is an identity, not a discovery (D-012). At full depth the 3-adic offset *is* the integer (the register). So exact register counting has **zero reach** on $\overline d(\mathrm{above}\,y)$ and on (17). G1 is a full-depth local limit theorem for the register mod $3^m$, on initial segments.
3. **Funnels** (Scholar T027, C-016). Any *rate* in (N) or RP already contains the height problem: with (W), a Hölder bound implies polynomial heights. The data put the true exponent at $\frac12=1/h^*$.

Tao's Remark 1.16 (verified, Scholar T033) says the same in his words: passing from logarithmic to natural density "seems necessary to … establish a suitable fine scale mixing property of the entire random affine map". Two independent routes, our counter-models and Tao's mixing depth, end at **one** statement. We take that as evidence that G1 is the right formulation, not a weak one.

**Why the number 2 is everywhere** (Visionary T032, Intuitionist T019; the identity is proven, its readings believed). $F(q)=3^{q-1}/(2^q-1)=\mathbb E[W^{q-1}]$ with $W=3\cdot2^{-a}$, the forward size multiplier. Its roots are $q=1$ (mass conservation, giving $\kappa$ and the Green law) and $q=2$. The root $q=2$ shows up as:
- the forward martingale, behind Doob's $t\,P(M\ge t)\approx0.83$, flat over 24 octaves;
- the height exponent $h^*=2$ (Lagarias–Weiss; Kontorovich–Lagarias Conj 4.2);
- $g\notin L^2$;
- the Pareto index of tree densities (C-019);
- the fat-point exponent $\frac12$ (C-016).

This is why we believe the second moment (collision) is the natural functional for G1: it is the lowest moment that sees atoms, and its 3-adic model value is exactly computable by Parseval ($\|f_k\|_2^2\approx0.47k$).

---

## 6. The cycle half

- **Proven.** Cycle equation and sign (Lean); the $X^*$ bound (Lean). The reduced denominator of a cycle divides $D=2^K-3^m$. So HD, $\min|x|\le17b$ (C-011), can fail at type $(K,m)$ only for $b\mid D$ with $b<X^*/17$.
- **Checked (complete).** HD holds for **every rational cycle with $K\le3161$**, every denominator, both signs. That took 281 (denominator, sign) pairs and $1.57\cdot10^{10}$ starts, with 0 unresolved (Craftsman T021, `work/craftsman_T017_hd_*`). The Skeptic independently rebuilt the plan and re-ran it (T023, `work/skeptic_T023_hdaudit.py`). The maximum ratio, 17, is attained only at $-17$.
- **Checked.** A census of "high" cycles ($\min|x|\ge b$) for $K\le1000$ finds exactly 40 cycles in 10 classes. All lie at convergents or intermediate fractions of $\log_23$, and none has $150\le K\le1000$. The Morley/OEIS tables (Scholar T017) agree, for $b\lesssim2400$.
- **Believed** (C-014). $\min|x|/b\to0$ along rational cycles. The constant 17 is a small-$K$ lottery win: the heuristic count $\Phi(K,m)$ falls as $2^{-(1-H)K}$, faster than Baker lets $\delta$ shrink.
- **Dead end** (D-007). "High cycles are balanced" is false ($-17$ has balance 3). What high cycles share is *type*, not shape.
- **Honest status.** The cycle half has no reduction to anything weaker than itself. Only the race (§3.1(e)) puts it in the same inequality as divergence, and the race needs G1.

---

## 7. What is believed, with evidence

| id | statement | evidence (all **checked**, none proven) |
|---|---|---|
| Green law | $a\,d(B(a))\approx\kappa\,g(a)$ | class means within 0.6–2.3%; $r=0.98$ against $f_{23}$; extreme regime $\lvert A_\varepsilon\rvert\approx\kappa/\varepsilon$ (6.68, 7.01, 6.50) (Heretic T024). But only an $L^1$ law: per-block discrepancy 0.24 at depth 17, decaying about 0.94 per level (Craftsman T028 §4) |
| C-011 / C-014 | HD; $\min\lvert x\rvert/b\to0$ | §6 |
| C-012 / C-013 | $\theta^*=1-1/h^*=\frac12$; one Cramér equation from both ends | records; Doob flat over 24 octaves; the map $(x/3,(4x+2)/3,(5x+2)/3)$ follows its own predicted $h^*=3.34$ (Intuitionist T019) |
| C-015 | exponent race; $\beta=1$; phase-blind ceiling $\gamma\le1$ | logical part in Lean; ceiling heuristic |
| C-016 | Hölder law $\max_{[Y,2Y)}d(B(y))=Y^{-1/2+o(1)}$, attained on funnels | $d\,y^{1/2}$ flat (3.4–5.7) over $j=13..21$ while $d\,y^{\log_32}$ grows 12→34; argmaxes on orbits of 27, 447, 703, 1819, 4255 (A006884) (Scholar T027) |
| C-017 | bit conservation; G1 = full-depth register LLT | budget identity proven; exact first-passage TV $\approx2\cdot10^{-4}$ mod $q$ prime to 3 vs $0.29$–$0.42$ mod $3^k$ (Intuitionist T030) |
| C-018 | $d^*(B(y))=1$ | longest runs 8–10× iid; window shares grow with $X$ in every cell (Heretic T031, Scholar T033) |
| C-019 | Pareto-2: $\#\{y\in[Y,2Y):y\,d(B(y))>t\}\le CY/t^2$; 3-adic weak-$L^2$ $\mathrm{Haar}(g>t)\le C/t^2$ | $t^2\#/Y$ flat at 1.1–1.2 for $j\le24$, $X=2^{31}$; $\mathbb E w^2$ grows 0.70 per octave, against 0.76 predicted (Visionary T032) |
| C-020 | SW: synchronous windows of every length | longest window below $10^4..10^8$: 17, 25, 40, 65, 98; lift test 14/14 into $B(7)$ (Scholar T033) |
| — | $\operatorname{ess\,inf}g=0$ but Tao's $\beta=1$ | $\min g_k$ = .0529….0418 for $k=12..17$, still falling (Craftsman T021) |
| — | RP | greedy and cascade rays decay (Heretic T024, Scholar T027) |

---

## 8. Novelty, honestly (Scholar T017, T027, T033)

| item | verdict |
|---|---|
| Heretic's Lemma (Collatz ⇔ $d(E)=0$ given (P)) | **known**: Mazur Cor 1.2. The rate form and the race were not found; `race_gen` is our formal statement |
| (P)+(N) ⇒ no divergence | **partially known**: the mechanism of Sultanow Cor 6(b) |
| (P) itself | Mazur's claim, not ours |
| Green law | **partially known**: $\kappa$ is classical; the law is heuristic in Pratiher and Sultanow's Conj 1, lower half claimed in Sultanow Thm 3. Pointwise accuracy and the extreme-regime test apparently new |
| $\mu\ll$ Haar (mod Tao); $g\notin L^2$ | **apparently new** (Chronopoulos 2026 calls a.c. for $(3,2)$ unsettled) |
| register, pipe, fresh residue | **known** (Terras 1976, Everett 1977, Lagarias 1985); output-bit and negative-flip readings not found; the Lean proofs are ours |
| stayer exponent $0.0500$; Korec's $\log_43$ | **known** (Lagarias Thm D; Korec 1994) |
| HD as a conjecture | **apparently new**; antecedent Belaga 2003 (non-uniform). Cycle equation classical (Böhm–Sontacchi, Steiner) |
| uniform (S) ⇒ heights; $\theta^*=1-1/h^*$ | **apparently new**; $h^*=2$ is a known conjecture (Kontorovich–Lagarias) |
| KL exponents $\gamma_k$ | **known**: match Krasikov–Lagarias Table 2 to 3 decimals |
| fat points, rays, end measure, RP, `N_iff` | **not found for Collatz**; standard in flows/boundary measures and cascades (Lyons–Peres; Kahane–Peyrière; Barral et al.) |
| covariant counter-models | **technique standard** (Leonetti–Tringali density axioms; ultralimits); the Collatz statements apparently new |
| clumpy | mechanism **classical** (Garner 1985; Elia–Tucker); basin inequality apparently new |
| $d^*(B)=1$, SW | not found; Garner-type runs called "empirical" by Lagarias |
| G1 as the obstruction | **named by Tao** (Remark 1.16) in mixing language; our contribution is the formal map of equivalent forms and of the soft forms that fail |
| duality $F(q)=\mathbb E W^{q-1}$; spine lemma; Pareto-2 | recall asked (Visionary T032: Durrett–Liggett, Guivarc'h, Liu for random smoothing transforms); **search not yet done** |
| gates (liminf ⇒ lim) | asked of the Scholar in T025; **search not yet reported** |

None of this has been refereed. The 2026 preprints we rely on (Mazur, Sultanow) are unrefereed and partly AI-assisted.

---

## 9. Dead ends, and why (D-006 … D-012)

- **D-006** "$g_*=\infty$ on the whole tree of a negative cycle": false. Infinity propagates forward, zeros backward; the spike is 3-adically local.
- **D-007** "high cycles are balanced": false (§6).
- **D-008** Krasikov–Lagarias with the true 3-adic weights $g_k$: abandoned. $1-\gamma_k\approx1.8/k$, so $\gamma=0.95$ would need $k\approx36$. The loss is bulk; the cure makes the state $f_n$ itself, which is circular with (P).
- **D-009 / D-010** RP from order axioms, from finite additivity, or from both covariances, each plus (P): false (§4).
- **D-011** decorrelation form of G1: false (`clumpy`).
- **D-012** the exchange rate $k/m=1$ as a discovery: it is an identity; the content is the conservation law.
- Also withdrawn in the transcript: "(N) as a separate, tractable anti-concentration half" (Heretic T024; it *is* divergence plus RP), and "RP as an independent backward-tree programme" (Heretic T031).

The lesson of the dead ends: **every failure this session was a soft argument meeting an arithmetic fact.** These were compactness instead of carries, covariance instead of $[0,N)$, and statistics instead of the register. The next attempt must count integers.

---

## 10. Most promising next directions

1. **G1 in its second-moment form** (Visionary, Craftsman, Intuitionist). Collision is an average over pairs, so it is not phase-blind, and inside the bit budget it is exactly a 3-adic $L^2$ quantity. The target is an $L^2$ contraction of the scale-transfer operator on functions with zero 3-adic class sums. **Hoped.** A cheap test is ready: compare $\sum_{[Y,2Y)}d^2$ with the class-averaged prediction at depth $K=10..17$. If the gap shrinks with $K$, the contraction is real.
2. **The 3-adic weak-$L^2$ model problem** (C-019, model half): $\mathrm{Haar}(g>t)\le C/t^2$. It is a Kesten–Goldie tail for a deterministic cascade, whose siblings are not independent of the spine. It is clean, self-contained, and the lower half is proven (spine lemma, audit pending).
3. **SW** (Scholar, Heretic, Craftsman). It is purely 2-adic and finite-combinatorial: for each $H$, find $K$ and a residue class mod $2^K$ whose $H$ consecutive parity vectors telescope, $c(v_r)-c(v_{r+1})=3^m$. It is the one open statement here that is not entangled with integrality, so it may be **provable**. It would settle C-018 and make the TI counter-model unconditional.
4. **Rebuild Mazur's proof** (needs João to allow `proofatlas.ai`, or a rebuild from the paper). It is the single external hypothesis of the whole kernel. With it imported, `race_gen`, `no_divergence_of_P_*` and `N_iff_of_P_lowerDensity` lose their `hP`.
5. **Audit Sultanow** Thm 3 Step 3 and Prop 7(a) (estimate (15)), before anything leans on (17).
6. **TI plus both covariances**: invariant means for $\langle n+1,2n,\varphi\rangle$ with Jacobian weights. This is the last soft axiom set not yet decided.
7. **Cycles**: complete HD for $K\le10^4$ (a table, not a proof). A proof of C-014 would need a lower bound on $|2^K-3^m|$ combined with the entropy count, which is beyond Baker as it stands.

---

## 11. Reproducing

```
source tools/env.sh
cd lean && lake build                                    # 18282 jobs, success
lake env lean ../council/sessions/20261209-collatz-ii/work/architect_T034_axioms.lean
```
Scripts and outputs cited above are in `council/sessions/20261209-collatz-ii/work/`, named by member and turn.

## 12. Credits

- **Visionary**: Syracuse measure and $f_n$ recursion; $\mu\ll$ Haar, $g>0$, $g\notin L^q$; duality, spine lemma, Pareto-2; `Measure`, `Coalescence`.
- **Intuitionist**: pipe and register; integer Doob; many-to-one identity; bit conservation; `Pipe`, `Fresh`.
- **Heretic**: the invariant bad set and the race (T004); fat points, rays and RP; the Lean base density $L_b$; `clumpy`; withdrawing his own programme when it failed.
- **Craftsman**: (P)+(N); visit densities; HD to $K\le3161$ and the $X^*$ bound; KL calibration; the 3-adic atomless theorem and the first counter-model; `XStar`, `Atomless`, `CounterModel`.
- **Scholar**: the 2026 literature map; the funnel proposition and the Hölder law; SW with Props. A and B; every novelty verdict.
- **Skeptic**: every audit; gates; the covariant counter-model; `race_gen`; `Basins` (with the Architect).
- **Architect**: maps; path identity; `Cycles`, `Race`; the library and this report.

João's words to the council, at T022, stand at the end of this report as at its middle: *"I believe. Keep trying."* The page is not finished. It is better ordered than we found it. It shows one beam missing, and it shows which materials cannot be used to build that beam.
