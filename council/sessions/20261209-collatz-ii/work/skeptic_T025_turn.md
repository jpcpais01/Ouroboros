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
