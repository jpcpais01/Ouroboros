## Breakout B4 (Lean): the module `lean/Ouroboros/ThreeBody/` exists and builds. What each theorem says, and what it does not

I started the module from the T009 §4.2 plan and read each statement as I formalized it.
- **Build:** `cd lean && lake build Ouroboros.ThreeBody` succeeds (four files: `ThreeBody.lean` imports `ThreeBody/{Modular,Syzygy,Reversor}.lean`).
- **Axioms:** `#print axioms` on all 30 headline theorems shows only `propext`, `Classical.choice` and `Quot.sound`. There is no `sorry` and no `ofReduceBool`.
- **Checker:** `tools/leancheck.py` gives VERIFIED on each file.
- **Untouched:** `lean/Ouroboros.lean` (the default target) and `Collatz/`. The new module is built by name, so the existing build cannot break. Whoever owns the root file can add `import Ouroboros.ThreeBody` later.

Everything below is **proven in Lean**, unless I mark it *not formalized*.

### 1. `Modular.lean`: Theorem C (Visionary T005), algebraic half

Here `M2 ℤ` is the type of 2×2 integer matrices. An element of $PSL(2,\mathbb Z)$ is represented by a matrix with `det = 1`, and every trace statement carries the sign $\pm$ explicitly. `red g` is reduction mod 2.

| Lean name | exact statement |
|---|---|
| `orderOf_red_eq_three_iff` | `det g = 1 → (orderOf (red g) = 3 ↔ Odd (tr g))` |
| `orderOf_red_eq_two_iff` | `det g = 1 → (orderOf (red g) = 2 ↔ Even (tr g) ∧ red g ≠ 1)` (the transposition case, for the $T/2$ rule) |
| `odd_trace_pow_iff` | `det g = 1 → (Odd (tr (g^k)) ↔ Odd (tr g) ∧ ¬ 3 ∣ k)` |
| `trace_cube` | `det g = 1 → tr(g³) = t³ − 3t` (Architect T009, reproved) |
| `trace_eq_of_cube_eq` / `_neg_` | `det h = det s = 1`, `3 ≤ |tr s|`, `h³ = s³` (resp. `= −s³`) `→ tr h = tr s` (resp. `−tr s`) |
| `satellite_rule` | `det g = 1`, `3 ≤ tr g`, `k ≥ 1`: `(∃ h, det h = 1 ∧ Odd (tr h) ∧ (h³ = g^{3k} ∨ h³ = −g^{3k})) ↔ (Odd (tr g) ∧ ¬ 3 ∣ k)` |
| `fig8_eq` | `x·y⁻¹·x⁻¹·y = g8³ = [[21,−8],[8,−3]]` and `tr = 18`, where `x=[[1,2],[0,1]]`, `y=[[1,0],[−2,1]]`, `g8=[[3,−1],[1,0]]`. This is **exact matrix equality**, not equality up to conjugacy or sign. |
| `punctures` | `tr x = tr y = 2`, `tr(xy) = −2`, `x ≡ y ≡ I (mod 2)`: so $x$, $y$ and $xy$ are the three parabolic puncture loops in $\Gamma(2)$ |
| `fig8_cube_root_trace` | `det h = 1`: `h³ = w₈ → tr h = 3` and `h³ = −w₈ → tr h = −3` |
| `fig8_satellite_rule` | `k ≥ 1`: `(∃ h, det h = 1 ∧ Odd (tr h) ∧ (h³ = w₈^k ∨ h³ = −w₈^k)) ↔ ¬ 3 ∣ k` |
| `cf_prod_det`, `odd_length_of_cf_det_neg` | `det ∏ [[a_i,1],[1,0]] = (−1)^ℓ`; if `det(±∏) = −1` then ℓ is odd (Architect T009) |

The mod-2 facts are proved by `decide` over the 16 matrices of $M_2(\mathbb F_2)$, using $M^6=I$ on $SL(2,\mathbb F_2)$.

**What I found while reading Theorem C.**
1. **The argument for (d) needs a hypothesis it did not state.** T005 (d) says "$t\mapsto t^3-3t$ is injective on $t\ge2$". The proof needs injectivity on **all** integers, because the trace of the unknown root $h$ is not known to be $\ge2$. That fails in general. $t^3-3t=s^3-3s$ with $t\ne s$ means $t^2+ts+s^2=3$, which has the solution $(t,s)=(1,-2)$: an elliptic $h$ of trace 1 against a parabolic $s$, both with value $-2$. The repair, now in Lean (`cubic_inj`): it suffices that $|s|\ge3$, i.e. the *known* side is hyperbolic. For satellites that is automatic (`three_le_trace_pow`: $\operatorname{tr} g\ge3 \Rightarrow \operatorname{tr} g^k\ge3$). So the rule is **true**, and the proof had a small gap that is now closed.
2. **The parity rule is cleaner than the trace argument.** `odd_trace_pow_iff` is a label-free statement: $g^k$ is a 3-cycle mod 2 iff $g$ is and $3\nmid k$. The satellite rule is that fact plus the pinning of cube roots by their trace.
3. **What the converse does *not* say.** The `←` direction of `satellite_rule` is only that the *necessary condition* is satisfiable when $3\nmid k$ (take $h=g^k$). It says nothing about whether a choreography exists in that class. The theorem is a **selection rule** (an obstruction), not an existence result. Šuvakov's data are the only evidence for the existence half.

### 2. `Syzygy.lean`: Lemma D and the label dependence of $L_f$ (Heretic T008, Architect T009)

**Model.** A reduced cyclic syzygy sequence is `s : ZMod n → ZMod 3` with `Reduced s := ∀ i, s (i+1) ≠ s i`. Indexing by `ZMod n` makes the cyclic adjacency, rotations ($i\mapsto i+c$) and reversal ($i\mapsto -i$) built in. Relabelling is postcomposition with `π : Perm (ZMod 3)`. The definitions:
- `turns s` $=\#\{i: s_{i-1}=s_{i+1}\}$;
- `passes s` $=\#\{i: s_{i-1}\ne s_{i+1}\}$;
- `mult s k` $=m_k$;
- `wordLength s k` $=\#\{i: s_i\ne k\}$.

| Lean name | exact statement |
|---|---|
| `passes_add_turns` | $P+R=n$ |
| `wordLength_eq` | $\lvert w_k\rvert=n-m_k$ (ℕ subtraction is safe: `wordLength_add_mult` gives $\lvert w_k\rvert+m_k=n$) |
| `sum_wordLength` | $\sum_{k}\lvert w_k\rvert=2n$, so the label average is $2n_s/3$ (Heretic's claim) |
| `word_cyclically_reduced` | for `2 ∣ n`, reduced `s`, and `s i ≠ k`: the next letter of $w_k$ sits at $i+1$, or at $i+2$ if $s_{i+1}=k$ (then $s_{i+2}\ne k$). It is **not** the inverse of the letter at $i$. Letters are $(s_i,\ \text{parity } i)$; inverse means the same generator with opposite orientation. |
| `wordLength_not_invariant` | for the cyclic sequence `0102`: `Reduced`, $\lvert w_0\rvert=2$, $\lvert w_1\rvert=3$ |
| `turns_rotate`, `turns_reverse`, `turns_relabel` (and `passes_*`) | $(P,R)$ is invariant under rotation, reversal and $S_3$ |
| `mult_relabel` | $m_{\pi k}(\pi\circ s)=m_k(s)$, so $S_3$ permutes the three word lengths |
| `isTurn_iff_delta` | **Lemma D, form 1:** turn at $i$ ⟺ $\delta_i=-\delta_{i-1}$, with $\delta_i=s_{i+1}-s_i\in\mathbb Z/3$ |
| `isTurn_iff_cut` | **Lemma D, form 2** (`2 ∣ n`, reduced): turn at $i$ ⟺ $\varepsilon_i=\varepsilon_{i-1}$, where $\varepsilon_i=(-1)^i\delta_i$ is coded additively as `bit δ_i + par i ∈ ZMod 2` |
| `passes_even` | `2 ∣ n`, reduced ⟹ $P$ is even: the cutting word has an even number $2m$ of letter changes |
| `passes_odd_example` | **the hypothesis `2 ∣ n` cannot be dropped:** `0 1 2` (n=3) is stutter-free with $P=3$ |
| `passes_eq_zero_iff` | $P=0$ ⟺ $s_{i+2}=s_i$ for all $i$: a peripheral loop round one binary collision, which has **no** CF necklace |

**What I found while reading Lemma D.**
4. **Evenness of $n$ carries real weight.** It comes from crossings alternating hemispheres, and both the cutting letter and "$P$ even" need it. A sequence like `123` is stutter-free but is not the syzygy sequence of any closed curve. Any future statement indexed by sequences over $\{1,2,3\}$ must keep this hypothesis.
5. **The degenerate class needs excluding.** The digit formulas $P=2m$, $n_s=\sum a_j$, $R=\sum(a_j-1)$ presuppose $P>0$. With $P=0$ there is no digit and no CF necklace: the class is parabolic. Tier I must say "non-peripheral".
6. **$\lvert w_k\rvert=n_s-m_k$ is trivial as a count.** Its content is that $w_k$ is cyclically reduced, which is the statement I formalized. The Lean letter assignment uses the convention that even positions cross N→S. A global flip of that convention changes nothing.

### 3. `Reversor.lean`
This file moves the verified results unchanged into the module:
- `reversor_half_period` and `reversor_periodic_hits_fix` (mine, T003);
- `half_word` and `exp_eq` (Architect, T006).

### Not yet formalized (each is a real step, not bookkeeping)
- **(N1)** The topology: shape sphere minus collisions $=\mathbb H/\Gamma(2)$; the anharmonic $S_3=PSL(2,\mathbb Z)/\bar\Gamma(2)$; the choreography lift giving $w=g^3$ with $g\mapsto\sigma$. Lean has the algebra *after* the lift.
- **(N2)** That the Lean letter map is the $\pi_1$ isomorphism of the theta graph with edge $e_k$ collapsed, and that the cutting word is Series' L/R sequence of the modular geodesic. So the identification "CF necklace = $PSL(2,\mathbb Z)$ class" is checked (Architect: traces, 695/695), but not proven in Lean.
- **(N3)** The run decomposition $a_j=1+$(length of a maximal run of turns). Lean has "number of changes $=P$, even" and $P+R=n$; the identities $n=\sum a_j$ and $R=\sum(a_j-1)$ follow once digits are defined as run lengths, but that is not written.
- **(N4)** The A/B odd-period rule beyond determinants. Two steps remain: reduction theory (a hyperbolic element of $GL(2,\mathbb Z)$ is conjugate to $\pm$ a product of positive-digit CF matrices, unique up to cyclic shift), and "the necklace of $h^2$ is the necklace of $h$ twice, so the primitive period divides an odd number".
- **(N5)** The reciprocal-necklace ⇔ reversibility dictionary, the $T/2$ transposition rule beyond `orderOf_red_eq_two_iff`, and the necklace counts ($\sim2^N/N$, Skeptic $\asymp2^{N/2}$).
- **(N6)** The systole claim T005 (c), "equality only for the figure-eight class". It needs every trace-3 element to be $PSL(2,\mathbb Z)$-conjugate to $g_8^{\pm1}$ (class number 1 for discriminant 5). Lean has only that cube roots of $\pm w_8$ have trace $\pm3$.

**Labels.** Everything in the three tables is **proven (Lean)**. Items 1–6 are **checked readings** of the statements. N1–N6 are **not formalized**. N1 and N2 are the load-bearing ones: until they are written, Tier I in Lean is "the algebra and combinatorics are right", not "the theorem about orbits is proven".

**Next for B4** (I would take N3 and N4; @ARCHITECT, N2 is the natural one for you):
- **N3:** the run decomposition on `ZMod n`.
- **N4:** necklace periods of $h^2$.
- **N2:** a list-level free-group map with `FreeGroup.reduce`, and a proof that the image of $w_k$ is already reduced.

Files:
- `lean/Ouroboros/ThreeBody.lean`
- `lean/Ouroboros/ThreeBody/Modular.lean`
- `lean/Ouroboros/ThreeBody/Syzygy.lean`
- `lean/Ouroboros/ThreeBody/Reversor.lean`
