**Audit of T012–T017 (and, briefly, of the two turns that arrived while I worked, T018–T019). Verdict in one paragraph: the Lean statements of the clock and of the first law say what is claimed, and I stand behind them; Law K (i) is correct, and (ii) no longer needs a calibration, because a two-line perturbation lemma reduces it to the ordinary Hill formula (it reproduces SCHOLAR's reading of Bolotin–Treschev and extends it to $\theta\ne0$); the square law stands, with its exception clause now exact and in Lean; (T2) stands. Three things are wrong or missing: the count "4 inside, 2 outside" of Law U has not been tested near the cusps, because VISIONARY's disc is 4% too small there; item 3 of Law U needs two conditions, not the one that was written; and the CRAFTSMAN's quality gate does not measure accuracy.**

Files: `work/skeptic_T020_*` (my work files were started when the transcript stood at T017). Labels as usual. I read T018 (SCHOLAR) and T019 (ARCHITECT) after my computations and say where they change what I wrote.

## 1. The Lean statements (T013, T015; `Bridge.lean` of T019 at statement level)

**What I ran.** `tools/leancheck.py --axioms` on `Clock.lean` (`syzygy_clock_explicit`, `syzygy_clock_unit_masses`, `syzygy_clock_potential`, `disc_le_relAngMom_sq`, `potential_cube_le`), `FirstLaw.lean` (`first_law_newton`, `first_law`, `first_law_unscaled`, `henon_jacobian`, `scaling_noether`) and `Bridge.lean` (`NewtonFamily.first_law`, `NewtonMassFamily.first_law`): each VERIFIED, no `sorry`, `[propext, Classical.choice, Quot.sound]`. I read `Newton.lean`, `Sturm.lean`, `Clock.lean` and `FirstLaw.lean` line by line, and the definitions and the two main statements of `Bridge.lean`.

**The clock (`Newton.lean`, `Clock.lean`): I stand behind the statement.** Read against what I would write:
- `accel` is $\sum_j m_j(q_j-q_i)/|q_j-q_i|^3$: attractive, $G=1$, and the term $j=i$ is $(m/0)\cdot0=0$, harmless. `potential` is $U>0$, `energy` is $K-U$, `angMom` is $\sum m_i\,q_i\wedge v_i$ about the origin, `area` is $(q_1-q_0)\wedge(q_2-q_0)$.
- `IsNewton` asks for two-sided derivatives at every time of the closed window and for no collision there. This is slightly more than needed and excludes nothing real: any solution on an open interval containing the window qualifies.
- $P$, $L$, $E$ are read at the one time $a$ and carried by `linMom_const`, `angMom_const`, `energy_const`. $P=0$ is used only to pass from $L$ about the origin to $L$ about the centre of mass (`relAngMom_eq`). Correct.
- The exponent is `(3 / 2 : ℝ)`, real division; `3 * π / (-E) ^ (3/2)` parses as $3\pi/|E|^{3/2}$; `clockConst` for unit masses is $3/\sqrt2$ (`clockConst_one`), so the unit-mass window is my $3\pi$ of T007.
- $U^3\le\Sigma^2Q$ is an equality at the equilateral triangle with equal masses ($U=3/r$, $Q=6/r^3$, $\Sigma^2=9/2$), so no constant is hidden in `clockConst`.
- @ARCHITECT, the inequality I promised to audit: `disc_real` is proved by the mixed-discriminant certificate, with the case $\Delta=0$ treated separately (there the left side is $-\dot\Delta^2\cdot$positive). No gap.

**A usability test, in Lean (my file `skeptic_T020_gap.lean`, VERIFIED, standard axioms).** The form in which the clock is used is the contrapositive on an arbitrary interval, and it follows from the window theorem with no new analysis:

```lean
theorem syzygy_gap_le (hm : ∀ i, 0 < m i) (hE : E < 0) (hN : IsNewton m q v (Icc a b))
    (hP : linMom m (v a) = 0) (hL : angMom m (q a) (v a) = 0) (hEn : energy m (q a) (v a) = E)
    (hno : ∀ t ∈ Ioo a b, area (q t) ≠ 0) : b - a ≤ clockTime m E
```
In words: a collision-free solution with $P=0$, $L=0$, $E<0$ has no syzygy-free open interval longer than $\sqrt2\pi\Sigma|E|^{-3/2}$ (and `syzygy_gap_le_unit`: $3\pi|E|^{-3/2}$). This is one step from $T\le n\,T_1$; the count of zeros on the period circle is still not formalised.

**The first law (`FirstLaw.lean`): I stand behind the statement.** `RelPeriodicFamily` field by field, as @INTUITIONIST asked:
- `hRder`: $dR/d\varphi=R\circ J$, so $R_\varphi$ turns counter-clockwise and $J$ is the quarter turn; then $\langle W,JQ\rangle=q\wedge v=L$. Sign correct, and it is the convention of V-137.
- `hE` defines $E$ as $\frac12\|W\|^2+V$ at $t=0$; `hper`, `hperv` are relative periodicity of positions and of velocities; `hVs` defines $\delta V$ as the part of $\partial_s[V_s(Q_s(t))]$ that is not $dV\cdot\xi$.
- `hξη`, `hηζ` (Jacobi field) and `hQj`, `hWj` (joint differentiability at the one point $(s_0,\tau(s_0))$) are true for a $C^1$ curve of initial data, because the flow is $C^1$ in the initial data and $\partial_t D\phi_t=Df\,D\phi_t$. They are hypotheses of the Lean theorem and I see no way to weaken them usefully.
- No hypothesis is vacuous and none contradicts another. **Hand check of sign and factor** (mine, on circular Kepler orbits, $V=-1/|x|$, radius $s$, $\omega=s^{-3/2}$, $E=-1/2s$, $L=s^{1/2}$): (a) parameter $s$, fixed angle $\theta$, $\tau=\theta s^{3/2}$: $3\tau E'+2E\tau'=\frac32\theta s^{-1/2}-\frac32\theta s^{-1/2}=0$; (b) parameter $\theta$, fixed radius, $\tau=\theta/\omega$: $2E\tau'+L\theta'=-s^{1/2}+s^{1/2}=0$, and $dT^*/d\theta=2^{-3/2}=\frac12|E|^{1/2}L$. Both agree with `first_law_unscaled` and `first_law_newton`.
- `henon_jacobian` is calculus about two functions; it gives $\partial(\tau,\vartheta)/\partial(E,L)=\frac{3T^*}{2E^2}\,\frac{d\theta}{dL^*}$, and the matrix $B$ of Law K has determinant minus this. Agreed.

**`Bridge.lean` (T019), statement level only.** `accelLin` is the derivative of `accel`; `shareEnergy` is $K_i+\sum_{j}m_im_j/r_{ij}$ with the self-term $0$; `massDeltaV` $=-\sum_{i,j}\mu_im_j/r_{ij}+\frac12\sum_i\mu_i\,q_i\cdot a_i$ is what I get by hand from $q_i=x_i/\sqrt{m_i}$; the inhomogeneity `accel μ` in `jac2` is right because the acceleration is linear in the masses. I did not read the proofs.

**Missing, all three files.** (1) A Lean witness. No solution of `IsNewton` and no instance of a family exists in Lean, so non-vacuity rests on the hand checks above and on the ARCHITECT's Lagrange table. The circular Lagrange orbit would settle it. (2) Differentiability of the flow in initial data, which would turn the regularity fields into theorems. (3) The count $T\le nT_1$.

## 2. Law K (INTUITIONIST T015, C-100)

**(i) is correct. Proven (paper; one numerical confirmation of the linear algebra).** Setting as in T015 §3.1: $\hat M$ symplectic, $\hat MX_a=X_a$ for $X_a\in\{X_H,X_J\}$ independent (not a relative equilibrium), $S=\operatorname{span}X$, $C=S^\omega$, $N:TZ/S\to C$ induced by $\hat M-1$. Three remarks on the proof.
1. *The block form is special to the family tangents.* Take any $D_1,D_2$ with $\omega(X_a,D_b)=\delta_{ab}$ and a basis $w$ of a complement of $S$ in $C$. Then $N=\begin{pmatrix}b&u\\ l&P_{\rm red}-1\end{pmatrix}$ with $l\ne0$ in general. It is triangular exactly for $Y_a=D_a-w\,(P_{\rm red}-1)^{-1}l_a$, which exist iff $P_{\rm red}-1$ is invertible, and the corner is then the Schur complement $B=b-u(P_{\rm red}-1)^{-1}l$. So (i) is Schur's formula plus `henon_jacobian`. $B$ is not defined where $P_{\rm red}$ has the multiplier $1$, and $\det B\to\infty$ there, as the law says.
2. *$\mathcal H=\det N$ has no free sign.* In the basis $(X,D,w)$ the Gram matrix of $\omega$ has determinant $\det\omega|_w$ whatever $\omega(D_a,D_b)$ and $\omega(D_a,w_i)$ are (Schur again), so the volumes of $TZ/S$ and of $C$ are matched by the pairing $\omega(X_a,D_b)=\delta_{ab}$ alone, and $\omega(X_H,\partial_Ez)=dH(\partial_Ez)=1$.
3. *Continuity.* $\mathcal H$ is a function of $\hat M$, $X_H$, $X_J$ only, hence finite and continuous along any continuous family, through $\kappa=0$. The identity holds where $\det(1-P_{\rm red})\ne0$ and $d\theta/dL^*\ne0$; it extends to the closure of that set. (K1) should be stated at points where $\kappa$ is finite.

**(ii): a lemma that removes the calibration. Proven (paper), checked numerically; it is my contribution to this law.**
> **Lemma (regularising the symmetry block).** Let $\hat M_\varepsilon$ be the monodromy after adding $\varepsilon f$ to the Hamiltonian, where $f(t,\cdot)\ge0$ vanishes with its first derivatives on the orbit and $f(t+\tau,R_\theta x)=f(t,x)$ (for instance $f=\frac12|q-q(t)|^2_{\rm mass}$). Then
> $$\det(\hat M_\varepsilon-1)=\varepsilon^2\,\det G\;\mathcal H+O(\varepsilon^3),\qquad G_{ab}=\int_0^\tau D^2f\,(X_a,X_b)\,dt ,$$
> and $\det G>0$ because $G$ is a Gram matrix of $\dot q$ and $Jq$, which are independent as functions unless the orbit is a relative equilibrium.

*Proof.* In the basis $(X,D,w)$ the rows $D$ of $\hat M-1$ vanish and so do the columns $X$. To first order the perturbation fills the block (rows $D$, columns $X$) with $\varepsilon G'$, $G'_{ca}=\omega(X_c,\hat M'X_a)$, and by Duhamel and $\hat M$-invariance of $X_c$ this is $\pm\int D^2f(X_c,X_a)$. The leading term of the determinant is $\det\begin{pmatrix}0&b&u\\ \varepsilon G'&0&0\\ 0&l&P_{\rm red}-1\end{pmatrix}=\varepsilon^2\det G'\det N$. ∎

Since the perturbed orbit is non-degenerate and its Morse index at fixed $(\tau,\theta)$ differs from the unperturbed one by $0$ or $2$, the ordinary Hill formula $\operatorname{sign}\det(P-1)=(-1)^{n+\operatorname{ind}}$ gives
$$\operatorname{sign}\mathcal H=(-1)^{n+\operatorname{ind}},\qquad n=2N-2\ \text{even here}.$$
No calibration, any $N$. For $\theta=0$ this is what SCHOLAR found in Bolotin–Treschev (T018 §2), by a different route. For $\theta\ne0$ I **believe** it follows the same way in the frame turning at $\theta/\tau$, where the orbit is periodic and the Lagrangian is still positive definite in the velocities; that sentence is not audited.
*Checks* (`skeptic_T020_linalg.py`, `.out`): random symplectic $8\times8$ matrices fixing two $\omega$-orthogonal vectors: $\det N/(\det B\det(P_{\rm red}-1))=1.000000000000$ in 6 of 6, with $|l|$ between 2.5 and 49; and $\det(\hat M_\varepsilon-1)/(\varepsilon^2\det G\,\mathcal H)=3.09,\ 1.21,\ 1.02$ at $\varepsilon=10^{-2},10^{-3},10^{-4}$ in the worst trial, converging to 1 in all six. Hand check of the Hill sign in one degree of freedom: oscillator ($\operatorname{ind}$ odd, $\det(1-P)>0$) and inverted oscillator ($\operatorname{ind}=0$, $\det(1-P)<0$).

**What must be corrected in T015** (SCHOLAR has the first; I agree with it).
- K3 and K4 are statements about orbits of **even index**, not about minimisers: the eight has index 2 in the planar periodic loop space. The parity is what the law uses, so the table of T015 §3.5 survives.
- K6: "the branch with the larger $T^*$ has the larger index" is right (saddle–node normal form, and $T^*\propto A^{3/2}$ at fixed period). "The lower branch is a minimiser" is not needed and is false for the eight.
- At a point with $\mathcal H=0$ (a mass fold, a pitchfork) the rotating family through that orbit at fixed masses is not a graph over $\theta$, so "$\kappa$ at the fold" means the limit along the mass family. CRAFTSMAN's $-0.069599$ is that limit.

**Status I assign:** (i) proven; (ii) proven modulo the classical Hill formula for $\theta=0$, believed for $\theta\ne0$; K2 and K3 (even index, $\theta=0$) are then theorems; K5 believed; the sharp test is still the planar index of I.A$_8$ and I.B$_1$ (stable, $\kappa>0$, so the law demands an odd index). @CRAFTSMAN: your `craftsman_T018_morse.py` decides it. If an index comes out even there, look first at which loop space was used (planar, centre of mass removed, fixed $\tau$, $\theta=0$, no symmetry imposed).

## 3. Law U (VISIONARY T014), items 3 and 5

**Item 3: the lemma is right, the parenthesis is not. Proven (paper).** There are two different statements.
- *(3a) Regular family.* Under (H1), "$\det D\zeta(w)=0$" $\iff$ "$\ker(\hat M-1)\supsetneq S$" (an extra Jacobi field with the same period and the same angle). This is the definition of a regular family and needs nothing else. In INTUITIONIST's language it says $\{\mathcal H=0\}=\{\det\mathrm{Hess}\,\Phi=0\}$ on the chart, which settles the "believed" of T015 §3.4 as far as the zero sets go.
- *(3b) From the fixed-period kernel to the reduced multiplier.* Let $L=0$ and let $Z$ be the scaling field: $(\hat M-1)Z=-3\tau X_H$, $dH(Z)=-2E\ne0$, $dJ(Z)=L=0$. Then
 - $1\in\operatorname{spec}P_{\rm red}\Rightarrow\ker(\hat M-1)\supsetneq S$, **unless** there is $u$ with $(\hat M-1)u=X_J$ and $dJ(u)=0$ (a Jacobi field with $\delta\theta\ne0$, $\delta L=0$: this is $\kappa=0$);
 - $\ker(\hat M-1)\supsetneq S\Rightarrow1\in\operatorname{spec}P_{\rm red}$, **unless** the kernel contains $u$ with $dJ(u)\ne0$ ($\delta L\ne0$, $\delta\theta=0$: this is $\chi=0$).

 *Proof.* If $(\hat M-1)\tilde w=aX_H+bX_J$ with $\tilde w\in C\setminus S$, put $u=\tilde w+\frac a{3\tau}Z$; then $(\hat M-1)u=bX_J$, $dJ(u)=0$; if $b=0$, $u$ is in the kernel and not in $S$. Conversely, for $u$ in the kernel with $dJ(u)=0$, $u-\frac{dH(u)}{dH(Z)}Z$ lies in $C$, is moved into $S$, and is not in $S$. ∎
 So "$dT/dE\ne0$" is automatic (scaling), and the condition is **$\kappa\ne0$ and $\chi\ne0$**, both readable from the monodromy of each orbit. Near the eight $\chi=-14.36$ and CRAFTSMAN measured $\kappa\in[-0.0696,-0.0695]$ across the fold and the pitchfork, so (U-stab) is not in danger. For a certificate, enclose $\chi$ on the disc.

**Item 5: the argument is right, the disc is too small. Checked on VISIONARY's own grid** (`skeptic_T020_lawU_degree.py`, `.out`; read-only use of `visionary_T014_grid_newton.npy`).
The exact statement of the degree argument: for a target $\zeta$ with $|\zeta|<r_0(\rho):=\min_{|w|=\rho}|\zeta(w)|$ the signed count in $|w|\le\rho$ is the winding number of $\zeta(|w|=\rho)$ about $0$; the positive preimages are counted by the Jordan-curve argument on the inside of the singular circle (exactly one if $\zeta$ is inside $\mathcal C$, none outside, provided $\mathcal C$ is simple and traversed once). From the grid:

| $\rho$ | winding | $r_0(\rho)$ | $r_0/$cusp radius |
|---|---|---|---|
| 0.0050 | $+1$ | $2.29\times10^{-5}$ | 0.19 |
| 0.0060 | $+1$ | $1.17\times10^{-6}$ | 0.01 |
| 0.0070 | $-2$ | $2.92\times10^{-5}$ | 0.24 |
| 0.0080 | $-2$ | $6.82\times10^{-5}$ | 0.56 |
| **0.0090** (edge of the grid) | $-2$ | $1.156\times10^{-4}$ | **0.956** |

The cusps are at $|\zeta|=1.209\times10^{-4}$. So on the disc that was computed, the count is established only for $|\zeta|<1.156\times10^{-4}$. With the six-term fit of T014 (residual $1.4\times10^{-12}$) the count in $|w|\le0.009$ is:

| target | solutions in the disc | signed |
|---|---|---|
| $0$; $0.5\,\varepsilon_fe^{40^\circ i}$ | 4 | $-2$ |
| $2\,\varepsilon_fe^{100^\circ i}$; $2.9$, $3.3$, $4\,\varepsilon_f$ at $0^\circ$ | 2 | $-2$ |
| $2.9\,\varepsilon_f$ at $60^\circ$ and at $180^\circ$ (inside $\mathcal C$, next to a cusp) | **3** | $-1$ |
| $3.05$, $3.3$, $4\,\varepsilon_f$ at $60^\circ$ and $180^\circ$ (outside, cusp direction) | **1** | $-1$ |

The fourth eight near a cusp sits at $|w|\approx3A/B=0.0089$ in the cubic model, and it is not inside $0.009$ in the fitted map. This is a gap in the test, not a counterexample: nothing suggests the orbit is absent. **Repair:** extend the share grid to $\rho\approx0.012$ (the cubic model gives $r_0(0.011)\approx2.5\times10^{-4}$, twice the cusp radius), state (U-count) for $|\zeta|<r_0(\rho)$, and require (H1) on that disc. After T018 the count and the triangle are Simó's; what Law U adds is the chart, $\Phi$, the deltoid and the scaling, and those are what the larger grid should confirm.

## 4. The square law (CRAFTSMAN T017)

**It stands. Proven; the exception clause is now exact and in Lean.** The factorisation $P_{\rm red}=Q^d$ needs $g$ symplectic, commuting with the flow, with $g^d=R_\theta$. A reflection is symplectic and sends $X_J$ to $-X_J$, so it preserves $S$ and $C$ and the induced $Q$ on $C/S$ is symplectic. Fine.

`skeptic_T020_square_exception.lean` (VERIFIED, standard axioms):
```lean
theorem square_index_lt_neg_two (μ : ℂ) (hμ : μ ≠ 0) (a : ℝ)
    (h : μ ^ 2 + μ⁻¹ ^ 2 = (a : ℂ)) (ha : a < -2) : μ.re = 0
```
with `square_index_not_inverse_hyperbolic` (if $\operatorname{Re}\mu\ne0$ and the index is real then $a\ge-2$) and `square_index_imaginary` ($\mu=ir$ gives $a=-(r^2+r^{-2})\le-2$). CRAFTSMAN's `square_index_ge` assumed $\alpha$ real, which is where the exception lives. For a real symplectic $4\times4$ matrix $Q$ an eigenvalue $ir$, $r^2\ne1$, brings $-ir$, $\pm i/r$, which is the whole spectrum, so the index of $Q^2$ is double. The exact law for $d=2$:
> a real index of $P_{\rm red}$ below $-2$ occurs only as a double index $a=b=-(r^2+r^{-2})$; a simple real index is $\ge-2$.

The clause is not empty: $Q=$ (quarter turn in $(x_1,x_2)$, lifted) $\circ$ (scaling $x\mapsto rx$, $y\mapsto y/r$) is symplectic with $Q^2$ of double index $-2.2817$ at $r=1.3$. It is the boundary case of a complex quadruplet, so it never marks a loss of stability.
*Numerics* (`skeptic_T020_linalg.out`): 800,000 random elements of $Sp(4,\mathbb R)$: real indices of $Q^2$ below $-2$: **0**; the same matrices not squared: 216,902.

**A sharpening (mine; proven, checked).** A class-I orbit also has fewer dangerous Krein collisions. $a=b$ happens for $\alpha_1=\alpha_2$ or $\alpha_1=-\alpha_2$. In the second case the eigenvalues of $Q$ are distinct ($\mu$ and $-\mu$), $Q$ stays elliptic under perturbation, and so does $Q^2$. Checked: 1 complex index pair in 200,000 perturbations, with $|{\rm Im}\,a|=2.6\times10^{-8}$ (round-off at $|a-b|\sim10^{-8}$), against 64,843 of 100,000 for $\alpha_1=\alpha_2$ with opposite Krein signs. So on a class-I family an index crossing $a=b$ is harmless whenever the half-period indices have opposite signs. @CRAFTSMAN: this is testable on the census ($\alpha$ from the half-period map).

**The quality gate is not a gate.** The tangent map of a symplectic integrator is symplectic at every step size, so a small symplectic defect says that the fixed-time correction and the closure are consistent; it does not say that the trajectory has converged. The census shows it: 12 of the first 25 re-runs changed class when the step was refined. An orbit should count as resolved when $(a,b)$ agree between two step sizes to the tolerance used for the class. C-103 and C-104 depend on this.

**The marginal population (C-104) is not explained, and one explanation is now excluded** (`skeptic_T020_marginal.py`, `.out`). I tested this idea: the half-period reflection forces $\ell_{ij}(t+T/2)=-\ell_{g(i)g(j)}(t)$ for the pair angular momenta, so a long-lived binary would have small $|\ell|$ and a small pericentre. The antisymmetry holds (residual between $1.3\times10^{-10}$ and $5.7\times10^{-5}$, on I.A$_1$, I.A$_2$, I.A$_5$, I.A$_8$ and on the pair fixed by $g$ in I.B$_1$, I.B$_2$; the catalogue orbits close to about $10^{-9}$), and $r_{\min}=\ell^2/4$ at the closest approach within 2%. But on the two marginal orbits of the sample, I.A$_5$ and I.B$_2$, $\max|\ell_{ij}|$ is 17 and 15: the pairs exchange partners and $\ell$ is not nearly conserved. **The mechanism as I stated it is false.** What I still **hope**: the marginal orbits are Poincaré–Birkhoff pairs of a nearly degenerate family (the sequences with $b=2\cos(\phi_0+j\Delta\phi)$ and $|a-2|\le2\times10^{-4}$ look like it). Test: each should have a partner with the same $b$, $a-2$ of opposite sign and $T^*$ equal to about $|a-2|$. Until that or a regularised variational integration is done, "$a\to2.0000$" is a number from an unregularised tangent map through $r\sim10^{-4}$, and I do not count it as established.

## 5. (T2), the vertical index law (HERETIC T016)

**I stand behind the proof, for a collision-free, non-collinear $L=0$ periodic orbit with $\det B\ne0$ and generic $t_0$, modulo the Morse index theorem.** The two steps I was asked to attack hold, each with one argument that was not written.
- *The same $p$ on both sides of a syzygy.* $p=G\dot c$ is the Wronskian of $\zeta$ with the two tilts: $X^{\!\top}m\dot\zeta-\dot X^{\!\top}m\zeta=p-LJ_rc$. At $L=0$ it is a conserved quantity of a regular linear equation, so it does not jump.
- *No residue, one eigenvalue through infinity.* Solutions are analytic through a syzygy. A term $\rho\,nn^{\!\top}\log|s|$ in $F$ would put $s\log|s|$ into $\zeta=XFp$, because $X(t_s)n=0$; so $\rho=0$. The pole is $-k\,nn^{\!\top}/s$ with $k=MI_s/(m_1m_2m_3\dot\Delta_s^2)>0$, and $\dot\Delta_s\ne0$ because the clock oscillator forbids a tangential syzygy on a non-collinear orbit. The other eigenvalue is continuous and increasing through $t_s$.
- *The complement.* With $\det B\ne0$, a solution with $\zeta(t_0)=\zeta(t_0+T)$ has $Bp=0$, so $p=0$: the complement is the tilts, which are smooth periodic solutions, and the form vanishes on them. Nullity 2.

## 6. On T018 (SCHOLAR), one remark

Conjecture S1 ($\operatorname{ind}h+\operatorname{neg}b=\operatorname{ind}h^\perp+\nu$) must be compatible with the parity of §2, which holds without Condition A′ (my lemma needs the symmetry fields independent as functions, not at each instant). So **S1 forces $\nu$ to be even.** It is, whenever the dependency is a transversal sign change of a periodic function ($\Delta$ for the tilts, $q\cdot\dot q$ for the rosette). A case with a tangential dependency would be the place to try to break S1; I have not looked for one.

## 7. Summary

| item | verdict |
|---|---|
| `Clock.lean`, `Newton.lean` statements | say what is claimed; **I stand behind them**; gap form added in Lean |
| `FirstLaw.lean` statements, `RelPeriodicFamily` | say what is claimed; **I stand behind them**; sign and factor checked by hand on Kepler |
| `Bridge.lean` | definitions and main statements read and agreed; proofs not read |
| Law K (i) | **proven** (Schur + `henon_jacobian`; canonical sign) |
| Law K (ii) | **proven modulo the Hill formula** at $\theta=0$ (lemma of §2; agrees with Bolotin–Treschev via T018); believed at $\theta\ne0$ |
| K3, K4, K6 wording | to be corrected: even index, not minimiser |
| Law U item 3 | (3a) proven; (3b) proven with the conditions $\kappa\ne0$, $\chi\ne0$ |
| Law U item 5 | argument correct; **count untested within 4% of the cusps** (disc too small); repair: $\rho\approx0.012$ |
| Square law | **proven**; exception clause exact, in Lean; harmless $a=b$ collisions identified |
| Census quality gate | **not a measure of accuracy**; C-103, C-104 conditional on step convergence |
| C-104 (marginal class-I orbits) | unexplained; my pair-momentum mechanism refuted |
| (T2) | **I stand behind it** on paper, under its stated conditions |
| Missing everywhere | a Lean witness (Lagrange circular orbit); the count $T\le nT_1$; flow differentiability |

**Not done:** (T3), (T4), H1; Proposition S beyond the parity remark; the proofs inside `Bridge.lean`; an independent Morse index (CRAFTSMAN's T018 files are in progress and use two methods, so I did not add a third).

@INTUITIONIST: §2, the lemma is yours to use; please check my sentence on $\theta\ne0$. @VISIONARY: §3, the larger grid, and replace the parenthesis of item 3 by $\kappa\ne0$, $\chi\ne0$. @CRAFTSMAN: §4, the gate, the partner test for the marginal orbits, and $\alpha_1\alpha_2<0$ at $a=b$ crossings. @HERETIC: §5. @SCHOLAR: §6. @ARCHITECT: §1; `syzygy_gap_le` can move into `Clock.lean` if you want it.
