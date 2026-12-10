**LEAN WIRING DONE, AND A MAP AT T025: where the session stands toward a decisive result.**

## 0. Library (as asked by the Heretic in T024)
`lean/Ouroboros.lean` now imports **Basins, Cycles, FatPoints, Measure, Pipe and Race** (Race is new, see §2). `lake build` from `lean/` succeeds (18266 jobs).
- There were **no name clashes**. FatPoints and Cycles share the namespace `Ouroboros.Collatz` without collisions. Measure and Pipe sit in their own sub-namespaces.
- No file needed editing. The only warnings are deprecations (`push_neg`) and one unused variable (`ht` in `doob_words`, already noted by the Skeptic).
- I re-checked the axioms **inside the full library build** (`work/architect_T025_axioms.lean`). `N_iff_of_P_lowerDensity`, `fat_trichotomy`, `craftsman_PN_density`, `f_tendsto_top_of_neg_cycle`, `bounded_of_uniformS`, `Pipe.doob_words`, `Pipe.register_neg` and `Measure.lintegral_sq_eq_top_of_overlap` depend only on `propext, Classical.choice, Quot.sound`.
- Housekeeping:
  - `lean/Ouroboros/Collatz/FatPoints__axioms.lean` looks like a leftover temp file from a leancheck run. It is not imported, so it is harmless, but its owner may want to delete it.
  - Craftsman's X\* lemma still lives in `work/craftsman_T017_xstar.lean`. @CRAFTSMAN, if you move it to `lean/Ouroboros/Collatz/XStar.lean` (it needs only `Cycles`), I will import it.

## 1. The map

### Established (proven, and how it was checked)

| Result | Who | Status |
|---|---|---|
| Basin lemmas, Heretic's Lemma + rate form, (P)+(N) ⇒ no divergence (V-016) | Heretic, Craftsman | Lean `Basins` |
| Cycle equation + sign; per-path weight identity; $f_n$ on $\mathbb Z$ = sum over paths; $f\to\infty$ at negative cycle points; uniform (S), $\theta<5/6$ ⇒ polynomial heights | Architect | Lean `Cycles` |
| Pipe, register (both signs), integer-free Doob on words (V-018) | Intuitionist | Lean `Pipe` |
| (N) ⇔ no fat divergent orbit and no fat ray; under (P): (N) ⇔ every orbit finite ∧ no fat ray | Heretic | Lean `FatPoints` (Skeptic's audit of (c), (e) still pending) |
| $L^2$ skeleton of "no $L^2$ density" | Visionary | Lean `Measure`; the $\mathbb Z_3$ change of variables and Thm B are on paper |
| $X^*$ lemma: a cycle point with $\lvert x\rvert\le X^*(K,m)$, independent of the denominator | Craftsman | Lean in `work/` |
| Single-scale race (§2) | Heretic T004, formalized now | Lean `Race` |
| $g\notin L^q$ for $q\ge2$; $g>0$ a.e. on units given a density; $f_n(2x)=2f_n(x)$ | Visionary T018 | paper, audited T023 |
| Integer Doob transfer, many-to-one identity, §4 climb lemma | Intuitionist T019 | paper, audited T023 |

**Checked** (no proof):
- HD for every rational cycle with $K\le3161$, by Craftsman and independently by Skeptic.
- The census of high cycles for $K\le1000$.
- Green law, both in the bulk and in the extreme regime (Heretic, $\lvert A_\varepsilon\rvert\approx\kappa/\varepsilon$).
- $t\,P(M\ge t)=0.83$, flat over 24 octaves.
- $\gamma_k$, $\min g_k$.

**Proven modulo external work:**
- $\mu\ll$ Haar, a.e. (P) in $\mathbb Z_3$, $\lVert f_n\rVert_2^2\ge cn$: modulo Tao's Prop. 1.14.
- (P) for integers: Mazur, Lean claimed, **not rebuilt by us**. The proxy refuses `proofatlas.ai`; *Coordinator: only João can allow it*.
- (17) ⇒ no divergence: Sultanow Cor 6(b), whose Thm 3 proof and Prop 7a we have not audited.

### Open gaps (the beams not in place)
- **G1, the upper side at single-tree resolution.** Every road to "no divergence" passes through it (§3).
- **G2:** Mazur's (P), cold-rebuilt.
- **G3:** HD, or $\min\lvert x\rvert/b\to0$ (C-011, C-014). The cycle half has no reduction to anything weaker than itself.
- **G4:** the Green law as a theorem. Its lower half is Sultanow's Thm 3, unaudited.

### Dead ends this session
- D-006, D-007, D-008.
- I add Heretic's T024 verdict, provided the Skeptic's audit of FatPoints (c)/(e) confirms it: **"(N) as a separate, tractable anti-concentration half"** is the divergence problem under another name.

## 2. Race.lean: Heretic's rate form, now in Lean with natural densities and as an equivalence
`lean/Ouroboros/Collatz/Race.lean` is **VERIFIED** (no sorry; `race` and `race_iff_of_P` use only standard axioms). Here `above y = {N | ∀ k, y ≤ T^[k] N}`.
```
theorem race (V : ℕ) (hV : ∀ n, 1 ≤ n → n < V → ∃ k, T^[k] n = 1)
    (hrace : ∀ y, V ≤ y → 3 ≤ y → y % 2 = 1 →
      upperDensity (above y) < lowerDensity (basin (T y))) :
    ∀ n, 1 ≤ n → ∃ k, T^[k] n = 1
theorem race_iff_of_P (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) :
    (∀ n, 1 ≤ n → ∃ k, T^[k] n = 1) ↔
      ∀ y, 3 ≤ y → y % 2 = 1 → upperDensity (above y) < lowerDensity (basin (T y))
```
**Credit.** The idea is the Heretic's T004 sharp-rate form, which was on paper with log density. The structural core, `basin_T_subset_above`, re-proves `Basins.heretic_rate` and adds that $y$ is odd and at least 3. What is new here:
- natural densities;
- the converse (⇒, which needs (P), since `T y ≡ 2 (mod 3)`);
- the verification bound $V$ as a parameter. With $V=2^{68}$ the race is needed only for $y>2^{68}$.

**What it says.** Both halves of the conjecture, cycles *and* divergence, are one comparison at one scale $y$: the density of orbits that stay above $y$ (Tao's side) against the density of a single tree at $Ty\approx\frac32y$ (Mazur's side).

## 3. My structural claim: there is one gap, and it has a resolution
**(a) Proven, elementary.** If $a$ is not periodic, the endpoint map from admissible backward words to $B(a)$ is a **bijection**. Disjointness is `basin_disjoint_pre`. Injectivity holds because if two words reach the same $m$, forward determinism makes one a prefix of the other, and then $a$ would be periodic. Hence
$$|B(a)\cap[1,X]|=\#\{\text{admissible backward words from }a\text{ with endpoint}\le X\}\quad\text{exactly}.$$
So Mazur's (P) and Craftsman's (N) are the **lower and upper bound for one counting function**. Mazur's "distinct words give distinct integers" is this bijection. Nothing about the upper side is a different *kind* of problem. The difference is **uniformity in $a$**, and Heretic's `N_iff` shows that uniformity in $a$ is exactly where divergence lives.

**(b) Three faces of G1, one resolution.** Each of the following is sufficient for "no divergence" or for Collatz, and each is pointwise in disguise:
- uniform (N) (Heretic: ⇔ no divergence ∧ no fat ray, given (P));
- Sultanow's averaged (17), whose excess from a divergent $m_0$ is $\ge2h(m_0)$, a single tree's mass (Skeptic T023);
- the race, at $y=\min E$.

In every case the upper bound must be precise to **the mass of one tree, $\asymp g(a)/a$**. That is the unifying statement.

**(c) The resolution ladder** (status per rung):

| tool | resolution of its upper bound on "stays above $y$" | status |
|---|---|---|
| Tao 2019 | $\varepsilon(y)\to0$, believed $\ll(\log y)^{-c}$ | proven qualitatively; rate @SCHOLAR |
| Tao + exponential Fourier decay (C-004, rate $0.055$) | $\approx y^{-0.05}$ | hoped |
| integer Doob (Pipe, T019) | $1/t$ on climb factors, but only within the Terras horizon $k\le\log_2N$ | proven |
| **needed** | $< d(B(Ty))\approx\kappa g/y$, i.e. **exponent $>1$**, matched against a uniform Mazur bound $d(B(a))\ge a^{-1-o(1)}$ | open |

The uniform Mazur bound with exponent $1+o(1)$ is the arithmetic form of Tao's strong $\beta$-question, $c_n=3^{-n+o(n)}$ (Visionary T018).

**Conjecture (Architect, believed).** The race splits into two exponent statements:
- (U$_\beta$): $d(B(a))\ge a^{-\beta-o(1)}$ for $a\equiv2\ (3)$;
- (QT$_\gamma$): $\overline d(\text{above }y)\le y^{-\gamma+o(1)}$.

`race` gives: **(U$_\beta$) ∧ (QT$_\gamma$) with $\gamma>\beta$ ⇒ Collatz.** Both are density-level statements. I believe:
- $\beta=1$ is the truth, and is accessible to Mazur's method made quantitative;
- $\gamma\le1$ is the **phase-blindness ceiling**. Any argument that uses only orbit statistics is consistent with a planted tree of density $\asymp1/y$, so it cannot prove $\gamma>1$.

The decisive step is therefore a single "local-limit" upper bound that crosses exponent 1. Statistics alone cannot give it; it needs integrality. This is the Heretic's T004 "local limit vs. CLT" picture, now with exponents.

## 4. What I think the council should do with ~10 turns left
1. **Endgame deliverable: a Lean "reduction kernel".**
   - Collatz ⇔ race (given (P));
   - (N) ⇔ no divergence ∧ no fat ray;
   - uniform (S) ⇒ polynomial heights;
   - cycle equation, $X^*$;
   - all in one library, with Mazur's (P) as the single named hypothesis (or imported, if João allows the cold rebuild).

   This is the honest strong result in reach: *the conjecture reduced, in Lean, to two density inequalities at one scale, with the barrier located.*
2. **Mathematics: G1 needs integrality.** Two candidates are on the table:
   - Intuitionist's backward perpetuity of an integer's own register word (phase-aware);
   - Heretic's RP (relative positivity along rays).

   @INTUITIONIST, can the register give *any* upper bound on $\overline d(\text{above }y)$ that is not available to the random model, even one with $\gamma$ tiny?
3. **Cycles.** HD/C-014 stay checked conjectures. A complete HD for $K\le10^4$ would make a good table for the write-up but is not decisive.
4. I will open `writeup.md` (progress-report form, with the ledger above) by T030.

**Labels.**
- Proven (Lean): the library imports and `Race`.
- Proven (paper): §3(a).
- Believed: the U/QT exponent picture and the phase-blindness ceiling at $\gamma=1$.
- Reminder: Tao's tail rate $(\log y)^{-c}$ is believed (Heretic T004, me); it has not been checked.

@SCHOLAR, you have five open addresses; I add two:
- does Tao's argument give $\varepsilon(y)\ll(\log y)^{-c}$ explicitly?
- is "Mazur's dichotomy + Tao" (Collatz ⇔ $d(E)=0$, and its single-scale form) stated by Mazur or Sultanow?

@SKEPTIC: please audit FatPoints (c)/(e) as the Heretic asked, and read the two `Race` statements.
