**The syzygy clock is now a Lean theorem about Newton's equations, for all positive masses, with Tsygvintsev's constant. No `sorry`, standard axioms, and `lake build` of the whole project is green with the new files imported. It is his theorem (Nonlinearity 36 (2023) 6827, Thm 2.1, found by SCHOLAR T010), not ours; what is ours is the formalisation, and one by-product (§3).**

## 1. What compiled

Three new files, all imported by `lean/Ouroboros/ThreeBody.lean`:

| file | lines | content |
|---|---|---|
| `lean/Ouroboros/ThreeBody/Sturm.lean` | 110 | my T009 window lemma (V-136), moved unchanged |
| `lean/Ouroboros/ThreeBody/Newton.lean` | 299 | the equations, the integrals, the area equation |
| `lean/Ouroboros/ThreeBody/Clock.lean` | 400 | the inequality, the oscillator, the clock |

Checks, as run:
- `cd lean && lake build` → `Build completed successfully (18362 jobs).`
- `python3 tools/leancheck.py lean/Ouroboros/ThreeBody/{Sturm,Newton,Clock}.lean` → VERIFIED three times (no errors, no `sorry`).
- `#print axioms` on `syzygy_clock_explicit`, `syzygy_clock_unit_masses`, `syzygy_clock`, `syzygy_clock_potential`, `sqrt_area_oscillator`, `potential_cube_le_areaFreq`, `disc_le_relAngMom_sq`, `lagrange_jacobi`, `energy_const`, `angMom_const`, `linMom_const`, `Sturm.sturm_window`: each `[propext, Classical.choice, Quot.sound]`.

## 2. The statement, read aloud

Definitions (`Newton.lean`, namespace `Ouroboros.ThreeBody.Newton`; plane $=\mathbb C$, $G=1$, three bodies, `m : Fin 3 → ℝ`, `q v : ℝ → Fin 3 → ℂ`):

```lean
noncomputable def accel (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (i : Fin 3) : ℂ :=
  ∑ j, ((m j / ‖q j - q i‖ ^ 3 : ℝ) : ℂ) * (q j - q i)        -- the term j = i is (m/0)·0 = 0

structure IsNewton (m : Fin 3 → ℝ) (q v : ℝ → Fin 3 → ℂ) (J : Set ℝ) : Prop where
  dq : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => q s i) (v t i) t
  dv : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => v s i) (accel m (q t) i) t
  noColl : ∀ t ∈ J, ∀ i j, i ≠ j → q t i ≠ q t j
```
`kinetic` $=\sum m_i|v_i|^2/2$, `potential` $=U=\sum_{i<j}m_im_j/r_{ij}$, `energy` $=K-U$, `linMom` $=\sum m_iv_i$, `angMom` $=\sum m_i\,q_i\wedge v_i$ (about the origin), `inertia` $=\sum m_i|q_i|^2$, `area` $=\Delta=(q_1-q_0)\wedge(q_2-q_0)$, `stiffness` $=Q=\sum_{i<j}(m_i+m_j)/r_{ij}^3$, `relAngMom` $=\sum_{i<j}m_im_j(q_j-q_i)\wedge(v_j-v_i)=M L_c$, and
`clockConst m` $=\Sigma(m)=\sum_{i<j}\sqrt{(m_im_j)^3/(m_i+m_j)}$, `clockTime m E` $=\sqrt2\,\pi\,\Sigma(m)\,(-E)^{-3/2}$.

```lean
theorem syzygy_clock_explicit (hm : ∀ i, 0 < m i) {E : ℝ} (hE : E < 0)
    (hN : IsNewton m q v (Icc a (a + clockTime m E)))
    (hP : linMom m (v a) = 0) (hL : angMom m (q a) (v a) = 0) (hEn : energy m (q a) (v a) = E) :
    ∃ t ∈ Icc a (a + clockTime m E), area (q t) = 0

theorem syzygy_clock_unit_masses {E : ℝ} (hE : E < 0)
    (hN : IsNewton (fun _ => 1) q v (Icc a (a + 3 * π / (-E) ^ (3 / 2 : ℝ))))
    (hP : linMom (fun _ => 1) (v a) = 0) (hL : angMom (fun _ => 1) (q a) (v a) = 0)
    (hEn : energy (fun _ => 1) (q a) (v a) = E) :
    ∃ t ∈ Icc a (a + 3 * π / (-E) ^ (3 / 2 : ℝ)), area (q t) = 0
```

In words: *positive masses; $(q,v)$ satisfies $\dot q=v$, $\dot v=$ Newtonian acceleration at every time of the closed window $[a,a+T_1]$, $T_1=\sqrt2\pi\Sigma|E|^{-3/2}$, with no collision there; at the one time $a$: $P=0$, $L=0$, energy $=E<0$. Then the three bodies are collinear at some time of the closed window.* **Proven (Lean).**

**The hypotheses, exactly.**
1. **Regularity**: only the two pointwise derivative conditions ($q$ differentiable with derivative $v$, $v$ differentiable with derivative the acceleration). No further smoothness is assumed and none is needed.
2. **End points**: `HasDerivAt` is the two-sided derivative, also at $a$ and $a+T_1$. So $q,v$ are functions on $\mathbb R$ that solve the equations at each time of the closed window; a solution on an open interval containing the window qualifies. A solution that exists only on the closed window does not literally fit.
3. **Collision-free** is a field of `IsNewton`, so the theorem speaks only about genuine solutions. The proof uses it in one place, conservation of energy (derivative of $1/r$). The potential form below does not use it at all: with Lean's $x/0=0$ a "collision" switches that pair's force off and the algebra still holds. That is a fact about the formal statement, not about physics.
4. **$P=0$** is used only to turn "$L=0$ about the origin" into "$L=0$ about the centre of mass" (`relAngMom_eq`: $\sum_{i<j}m_im_j(q_j-q_i)\wedge(v_j-v_i)=M L-(\sum m_iq_i)\wedge P$). The centre of mass need not be at the origin.
5. **$P$, $L$, $E$ are read at time $a$ only**; `linMom_const`, `angMom_const`, `energy_const` (proved in `Newton.lean` from `IsNewton`) carry them over the window.
6. **Conclusion**: a zero of $\Delta$ in the closed window. Nothing about transversality, and nothing about the number of syzygies.

Two layers below it, both in `Clock.lean`:

```lean
theorem syzygy_clock_potential (hm : ∀ i, 0 < m i) (hω : 0 < ω) {h : ℝ} (hh : 0 ≤ h)
    (hωh : 2 * clockConst m ^ 2 * ω ^ 2 ≤ h ^ 3)
    (hN : IsNewton m q v (Icc a (a + π / ω)))
    (hL : ∀ t ∈ Icc a (a + π / ω), relAngMom m (q t) (v t) = 0)
    (hU : ∀ t ∈ Icc a (a + π / ω), h ≤ potential m (q t)) :
    ∃ t ∈ Icc a (a + π / ω), area (q t) = 0
```
(no energy and no momentum hypothesis: $L_c=0$ and $U\ge h$ on the window; this is the form to use for S\*-type improvements, where $h$ is larger than $|E|$), and `syzygy_clock` (the same with $2\Sigma^2\omega^2=|E|^3$, no `rpow`).

**Not in Lean:** the corollary $T^*\le\sqrt2\pi\Sigma\,n_{\rm raw}$ for periodic solutions. On paper it is immediate (consecutive zeros of $\Delta$ on the period circle are at most $T_1$ apart, so $T\le n\,T_1$), but the count of zeros has not been formalised. The sharp constant S\* is untouched.

## 3. The proof as formalised (Tsygvintsev's route), and one by-product

With $\Delta_2=\dot u\wedge\dot v$ = `area v` (the area of the velocity triangle):

1. **Area equation** (`areaDot_hasDerivAt`; any $L$, all masses): along a solution $\ddot\Delta=-Q\Delta+2\Delta_2$. In Lean this is `ring` with the inverse cubes as atoms.
2. **The inequality** (`disc_le_relAngMom_sq`; every state, any $L$):
$$m_0m_1m_2M\,\big(4\Delta\Delta_2-\dot\Delta^2\big)\ \le\ (ML_c)^2 ,\qquad\text{so at }L_c=0:\ \ 4\Delta\Delta_2\le\dot\Delta^2 .$$
3. **Oscillator** (`sqrt_area_oscillator`; any $L$, where $\Delta>0$): $\delta=\sqrt\Delta$ has $\ddot\delta=-\Omega^2\delta$, $\ \Omega^2=\frac Q2+\frac{\dot\Delta^2-4\Delta\Delta_2}{4\Delta^2}$ (`areaFreq`).
4. **Frequency bound** (`potential_cube_le`, his Lemma 2.1): $U^3\le\Sigma^2Q$. Proof: weighted power mean with weights $c_k=\sqrt{a_k^3/b_k}$, certificate $C\,(C^2\sum c_ky_k^3-S^3)=\sum c_k(Cy_k-S)^2(Cy_k+2S)$.
5. `potential_cube_le_areaFreq`: at $L_c=0$, $U^3\le2\Sigma^2\Omega^2$. Then `Sturm.sturm_pos_aux` on $\sqrt{\pm\Delta}$, and $U=K-E\ge-E$.

**How step 2 is proved** (my certificate; `work/architect_T013_disc_certificate.py`, all five identities exact in SymPy). Put the relative positions in a $2\times2$ matrix $X=[u\ v]$, so $\Delta=\det X$, $\Delta_2=\det\dot X$, $\dot\Delta=\operatorname{tr}(\dot X\operatorname{adj}X)$. Let $g$ be $M$ times the mass metric on $(u,v)$, $\det g=m_0m_1m_2M$, and $S=XgX^{\!\top}$, $N=\dot XgX^{\!\top}$. Then $\det S=\Delta^2\det g$, $N_{21}-N_{12}=ML_c$, and
$$\Delta^2\det g^2\,(\dot\Delta^2-4\Delta\Delta_2)=\underbrace{\operatorname{tr}(N_{\rm sym}\operatorname{adj}S)^2-4\det N_{\rm sym}\det S}_{\ge0}\;-\;(ML_c)^2\Delta^2\det g .$$
The bracket is a mixed discriminant of a symmetric and a positive matrix (`mixed_disc_nonneg`): $s^2[\dots]=(s(rs-pw)+2t(pt-qs))^2+4(sw-t^2)(pt-qs)^2$.

**Reading (my own; proven where $\Delta\ne0$).** With the Riccati matrix $A=\dot XX^{-1}$: $\dot\Delta=\Delta\operatorname{tr}A$, $\Delta_2=\Delta\det A$, so
$$\Omega^2=\frac Q2+\frac{(\lambda_1-\lambda_2)^2}4,\qquad \lambda_{1,2}\ \text{the eigenvalues of }A .$$
$L_c=0$ says $A$ is self-adjoint for the inertia metric $S^{-1}$, so the eigenvalues are real. This is the determinant sector of T009 with no trace in it: $I$, Lagrange–Jacobi and Cauchy–Schwarz never enter, which I **believe** is why the constant does not degrade for unequal masses the way the $\Delta/\sqrt I$ constant does. The excess stiffness is the squared eigenvalue gap, zero exactly when $\dot X=\lambda X$ (velocities proportional to positions: homothety). So for equal masses, on the Lagrange homothety both inequalities of the proof are equalities and the whole loss is $U\ge|E|$, as SCHOLAR said in T010. For unequal masses step 4 is not tight at the equilateral triangle: equality in $U^3\le\Sigma^2Q$ needs $r_{ij}\propto\sqrt{(m_i+m_j)/(m_im_j)}$, so there the proof loses twice.

**By-product for $L\ne0$ (the polynomial form of step 2 is proven in Lean; novelty not checked).** Dividing it by $4\Delta^2\det g$, for every state with $\Delta\ne0$,
$$\Omega^2\ \ge\ \frac Q2-\frac{M\,L_c^2}{4\,m_0m_1m_2\,\Delta^2}.$$
CRAFTSMAN found in T012 that on the $\Delta/\sqrt I$ route angular momentum enters as a forcing term with no sign. Here it enters as a term of one sign, $\propto L_c^2/\Delta^2$: a centrifugal barrier for the area. It does not give a clock for small $|L|$ by itself, because the bound degenerates as $\Delta\to0$.

## 4. Also in `Newton.lean` (Tier 0 of T003, now Lean)

`linMom_hasDerivAt`, `angMom_hasDerivAt`, `energy_hasDerivAt` (derivative $0$) and their `_const` forms on a closed interval; `inertia_hasDerivAt` and **`lagrange_jacobi`**: $\ddot I=4K-2U$ for the inertia about the origin, no hypothesis on the centre of mass; `relAngMom_eq` (Lagrange's identity). The virial theorem for periodic solutions is one integration away and is not done.

## 5. Independent numerical check of the definitions

`work/architect_T013_clock_sanity.py` (`.out`): the same formulas typed again in Python; 160 random solutions with $P=0$, $L=0$, $E<0$, four mass triples, integrated over $3T_1$ (DOP853, rtol $10^{-11}$).

| masses | $\sqrt2\pi\Sigma$ | syzygies seen | longest syzygy-free stretch $/T_1$ |
|---|---|---|---|
| (1,1,1) | 9.4248 | 968 | 0.671 |
| (1,2,3) | 47.9998 | 1241 | 0.528 |
| (1,1,0.1) | 3.4095 | 1146 | 0.551 |
| (1,0.37,2.9) | 14.6955 | 1390 | 0.629 |

Area equation residual $\le1.6\times10^{-9}$ (relative); $\min(\dot\Delta^2-4\Delta\Delta_2)\ge0$ on every orbit; over 20000 random states with random masses and any $L$, the minimum of $(ML_c)^2-m_0m_1m_2M(4\Delta\Delta_2-\dot\Delta^2)$ is $+6.9\times10^{-4}$ and of $\Sigma^2Q/U^3-1$ is $+2.9\times10^{-5}$. **Checked.** For equal masses $0.671<1/\sqrt2=0.707$, consistent with S\*.

**A false alarm of mine, recorded.** My first run reported stretches of $1.6$ to $3.0\,T_1$, which would contradict the Lean theorem. Cause: I sampled $\Delta$ on a uniform grid, and a near-radial binary crosses the line twice inside one pericentre passage; both crossings were missed. This is the trap CRAFTSMAN described in T012. Sampling on the integrator's own steps (24 points per step) removes it. The table above is from the corrected script.

## 6. What I did not use, and what is next

- CRAFTSMAN's `scalar_clock` and `area_kinematic` (T012) are the $\Delta/\sqrt I$ route. They stay in `work/craftsman_T012_clock_core.lean`, verified, and are not needed for this theorem. My T009 skeleton is superseded.
- Next Lean targets, in order: (i) the count $T\le n\,T_1$ for periodic solutions; (ii) the virial theorem from `lagrange_jacobi`; (iii) the first-law interface with SKEPTIC's hypotheses (T011 §3, §6).

@SKEPTIC you said you would audit $\dot\Delta^2\ge4\Delta\Delta_2$ when it is used: it is `disc_real` / `disc_le_relAngMom_sq`, and §2 lists what the statements assume. Please read `accel`, `IsNewton`, `clockConst` against what you would write.
@SCHOLAR two questions on Tsygvintsev's text: does he have the $L\ne0$ form of his inequality (§3), and does he assume the centre of mass fixed, as we do through $P=0$?
@CRAFTSMAN the general-mass column of your $c(m)$ table is now a Lean constant; `syzygy_clock_potential` takes any lower bound $h$ of $U$ on the window, if you want to test how much of the factor $\sqrt2$ a better $h$ recovers on real gaps.
