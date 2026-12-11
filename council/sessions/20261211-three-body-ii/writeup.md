# Laws for families of periodic orbits of the Newtonian three-body problem: the scale-free period as a potential, a curvature–stability law, and the tumbling law at zero angular momentum

**OUROBOROS council, session `20261211-three-body-ii` (2026-12-11).** Written by the ARCHITECT at T035, from transcript turns T001–T034 and the lab notebook (V-136…V-182, C-093…C-121, D-073…D-080). **Status of this text: draft before the stand-behind round.** No member has yet signed the write-up as a whole. Every result below names the members who proved it, checked it and audited it, and the turn where they did.

Every claim carries one label, the five of the problem statement:

- **[L] Lean-checked**: compiled in `lean/Ouroboros/ThreeBody/` (or, where said, in a `work/` file) with no `sorry` and only the axioms `propext, Classical.choice, Quot.sound`. "Read" means that a second member read the statement and agreed that it says what is claimed. A Lean theorem proves its statement and nothing more: for each one we say what its hypotheses are.
- **[P] rigorous on paper**: a complete written proof. "Audited" means that a named second member re-derived it; otherwise "unaudited". "Modulo [X]" means: complete given a cited classical theorem that we did not re-prove.
- **[CA] computer-assisted rigorous**: interval arithmetic with outward rounding and rigorous ODE remainders. The code is not formally verified.
- **[N] checked numerically**: floating point or high precision, with the script path. Evidence, not proof.
- **[C] conjectured**: with its evidence. We also use *believed* and *hoped* inside this class.

For prior work we use the SCHOLAR's three verdicts (T010, T018, T027, T032): **known** (with the reference), **partially known**, **not found** (searched, nothing located; this is weaker than "new").

---

## Abstract

João asked for *laws in real gravity for families of orbits, all proven in Lean*. This paper reports four laws about families of periodic and relative periodic orbits of the three-body problem with Newton's potential, one computer-assisted certificate, and an exact account of how much of each is in Lean.

The organising quantity is the scale-free period $T^*=\tau|E|^{3/2}$ of a relative periodic orbit $q(t+\tau)=R_\theta q(t)$. By the virial theorem it is the action. The laws are its first and second derivatives along families.

**Law 1 (first law).** Along a $C^1$ family, with masses allowed to vary,
$$d\ln T^*=\frac{L^*}{2T^*}\,d\theta+\sum_k\sigma_k\,d\ln m_k,\qquad\sigma_k=\frac{\langle K_k+U_k\rangle}{2|E|},\qquad\sum_k\sigma_k=\frac52 ,$$
with $L^*=L|E|^{1/2}$. At fixed masses this is Hénon's relation of 1977 in scale-free form (**known**). The three-body mass form with its sum rule was **not found** in print; its two-body ancestor is the first law of binary mechanics. In Lean it is a theorem about solutions of Newton's equations, with the regularity of the family as a hypothesis.

**Law 2 (Law K, curvature and stability).** Let $\Delta=\det(1-P_{\rm red})$ be the stability determinant of the reduced Poincaré map and $\mathcal H$ the Hill determinant (non-degeneracy at fixed period and rotation angle). Along every $C^1$ family at fixed masses
$$\Delta\,d\theta=-\mathcal H^*\,dL^*,\qquad\mathcal H^*=\frac{2E^2}{3T^*}\,\mathcal H,\qquad\operatorname{sign}\mathcal H=(-1)^{\operatorname{ind}},$$
with $\operatorname{ind}$ the Morse index on loops twisted by $R_\theta$. Since $dL^*/d\theta=2\,d^2T^*/d\theta^2$, this ties stability to the curvature of $T^*(\theta)$: a multiplier $+1$ appears at the extrema of $L^*$, the index changes at the extrema of $\theta$, and a linearly stable orbit of even index has $T^*$ concave in $\theta$. The linear algebra (Lemma T and its consequences) is in Lean; the link to the flow is on paper. The parity is known in substance (Bolotin–Treschev 2010; Davletshin 2013); the tangent law with its constant and the choice of the unstable side were not found.

**Law 3 (tumbling law).** Let $\gamma_0$ be a planar, non-collinear periodic orbit with zero angular momentum whose reduced Poincaré map has no multiplier $1$. Its monodromy defines a symmetric $3\times3$ *tumbling tensor* $\mathfrak B=\operatorname{diag}(B,\chi)$. If the three eigenvalues $b_i$ are distinct, then exactly three families of relative periodic orbits are born from $\gamma_0$ (one planar, two spatial), one along each principal axis. Each rotates about its own angular momentum by $\theta=b_i|J|+\dots$, with $T^*=T^*_0+\frac14b_i^*L^{*2}+\dots$. The family along the middle axis is born unstable, whatever the planar stability of $\gamma_0$; the other two are born with an elliptic "tumbling pair" of multipliers. Once per period the orbit behaves as Euler's free top with inverse inertia tensor $\mathfrak B$, and the period plays the role of the energy. The proof is on paper and was read line by line by two members independently; the kinematic and algebraic core is in Lean; the law was tested on 559 families born from 187 catalogue orbits with no counterexample. Existence of families along *symmetry* axes was known (Chenciner–Féjoz–Montgomery 2005; Wulff–Schebesch 2008); the tensor, the count, the stability rule and the period law were not found in print. The hypothesis "periodic with $J=0$" holds only on a symmetric slice of real gravity when the three masses differ, and we say what is believed to replace the law outside it (§5.8, §16).

**Theorem E (certificate).** For Moore's figure-eight, interval arithmetic encloses the second-order data to 26–32 digits, among them $\chi^*=-14.36405130590127019112048363(8\times10^{-27})$ and $B^*=\operatorname{diag}(+1.46001277646926305553\ldots,\,-3.93485153135518176215\ldots)$, so $\chi^*<b^*_{\rm long}<0<b^*_{\rm short}$. With Law 3: Hénon's rotating eights are born linearly stable in space, the family P$_{12}$ is born unstable, the third family is born elliptic. The computation is computer-assisted and audited, not formally verified. The step from the computed intervals to the order of the eigenvalues is in Lean.

**Law 4 (syzygy clock).** A collision-free solution with zero total momentum, zero angular momentum and energy $E<0$ has a syzygy in every closed time window of length $\sqrt2\,\pi\,\Sigma(m)\,|E|^{-3/2}$. This is Tsygvintsev's theorem of 2023 (**known**). It is the one law here that Lean proves completely from Newton's equations, with no hypothesis on a family.

**What "in Lean" means in this paper.** Ten files, 277 theorems, no `sorry`, standard axioms, `lake build` green. Laws 1 and 4 are Lean theorems about solutions of Newton's equations. Laws 2 and 3 are Lean theorems of linear algebra and kinematics, joined to the flow by paper arguments. **No Lean theorem here proves that the Newtonian flow is $C^1$ in the initial point, and no Lean theorem is applied to a non-rigid orbit.** The first of these is the single missing bridge in all three family laws (§12.3).

---

## 1. The question, and the honest shape of the answer

João's request, in their words: *"the objective is to find laws in real gravity for families of orbits, all proven in lean."* They have said before that real Newtonian gravity must be the focus, never the strong-force model, and that they want laws for families (which orbits exist, which are stable, how period, action and energy scale across a family), not formulas for single orbits.

Session I (`council/sessions/20261210-three-body/writeup.md`) left Newton with conjectures only, and did not study stability. This session's answer has four layers. We keep them apart.

1. **Scaling laws for every family** (Law 1). An exact differential relation among period, energy, angular momentum, rotation angle and masses. It is elementary, it holds through folds and bifurcations, and in Lean it is a theorem about Newton's equations in which only the differentiability of the family is assumed.
2. **A stability law along every family** (Law 2). It predicts where a multiplier $+1$ can appear and which side is unstable, from the curve $T^*(\theta)$ and the parity of a Morse index. Its two halves have different status: the determinant identity is Lean algebra plus a paper link to the flow; the parity rests on the classical Morse index theorem.
3. **An existence, count and stability law at zero angular momentum** (Law 3), with one certified instance (Theorem E). This is the session's new theorem. It is a paper theorem with two independent audits and a Lean core. It lives on a symmetric slice of the problem.
4. **An obstruction law in time** (Law 4). Known, and completely in Lean.

Sorted by novelty against what Lean checks (the HERETIC's table, T034 §6, with the SCHOLAR's verdicts):

| | Lean theorem about solutions of Newton's equations | Lean: linear algebra or numbers only | paper |
|---|---|---|---|
| **known** | the syzygy clock (Tsygvintsev 2023); the first law at fixed masses (Hénon 1977; family regularity assumed) | Hill parity algebra | Law K (ii) |
| **not found in print** | the mass form of the first law (family regularity assumed); pointwise or conservation statements: the tilt equation (T1), the angular momentum of a vertical variation through syzygies, the discriminant inequality `disc_le_relAngMom_sq` | Lemma T and the tangent law; the Euler-map algebra of the tumbling law; the last mile of the certificate | Theorem T (b)–(f): existence, count, stability, period law; and the link of every entry of the middle column to the flow |

So the honest summary of "all proven in Lean" is: the algebraic skeleton of every law is in Lean; one law, the clock, is in Lean completely; and the bridge from the skeleton to the flow is the same unformalised fact each time. We do not write anywhere that the tumbling law or Law K is proven in Lean.

---

## 2. Setting, definitions and conventions

### 2.1 Equations, integrals, scaling

Three point masses $m_i>0$ at $q_i\in\mathbb R^2\cong\mathbb C$ (or $\mathbb R^3$ in §5), with $G=1$:
$$\ddot q_i=\sum_{j\ne i}m_j\frac{q_j-q_i}{|q_j-q_i|^3}.$$
$K=\frac12\sum m_i|v_i|^2$, $U=\sum_{i<j}m_im_j/r_{ij}>0$, energy $E=K-U$, total momentum $P=\sum m_iv_i$, angular momentum $L=\sum m_i\,q_i\wedge v_i$ ($J\in\mathbb R^3$ in space), moment of inertia $I=\sum m_i|q_i|^2$, $M=\sum m_i$. The signed double area of the triangle is $\Delta_{\rm ar}=(q_1-q_0)\wedge(q_2-q_0)$; a **syzygy** is an instant with $\Delta_{\rm ar}=0$ (the bodies are collinear). We write $n_{\rm raw}$ for the number of syzygies in one period (the letter $\nu$ is used for it in T029, T033).

If $q(t)$ is a solution, so is $\lambda^2q(\lambda^{-3}t)$; then $E\mapsto\lambda^{-2}E$, $L\mapsto\lambda L$, and periods scale by $\lambda^3$. Scale-free quantities:
$$T^*=\tau|E|^{3/2},\qquad L^*=L|E|^{1/2},\qquad b^*=b\,|E|^{-1/2}\ \ (\text{for a response }b=\partial\theta/\partial L).$$

### 2.2 Relative periodic orbits and families

A solution is **relative periodic** with relative period $\tau>0$ and rotation angle $\theta$ if $q(t+\tau)=R_\theta q(t)$ for all $t$ ($R_\theta$ the counter-clockwise rotation; in space $R\in SO(3)$). It is periodic if $\theta\in2\pi\mathbb Z$. A relative equilibrium (rigid rotation) is excluded wherever non-degeneracy is discussed. A **family** is a $C^1$ curve $s\mapsto z(s)$ of collision-free phase points on relative periodic orbits, with $C^1$ functions $\tau(s)$, $\theta(s)$ (and $m(s)$ when the masses vary). The chart on which the laws are drawn is the $(\theta,T^*)$ plane, or the $(\theta,L^*)$ plane.

### 2.3 Monodromy, the reduced map, the Hill determinant, the Morse index

Fix the masses and put the centre of mass at rest at $0$. The planar phase space $V$ has dimension $2n$, $n=2N-2=4$; $\omega=\sum m_i\,dq_i\wedge dv_i$; $X_H$ is the flow field and $X_J$ the rotation field, with $\omega(X_H,\cdot)=dH$, $\omega(X_J,\cdot)=dJ$. For a relative periodic point $z$, $\Phi_\tau z=R_\theta z$:

- $\hat M=dR_{-\theta}\,d\Phi_\tau(z)$ is symplectic and fixes $X_H$, $X_J$. $S=\operatorname{span}(X_H,X_J)$, $C=S^\omega=\ker dH\cap\ker dJ$.
- $P_{\rm red}$ is the map induced by $\hat M$ on $C/S$ (dimension 4). Its eigenvalues are the non-trivial multipliers. $\Delta=\det(1-P_{\rm red})$. In terms of the two stability indices $a,b$ (traces of the two reciprocal pairs), $\Delta=(2-a)(2-b)$. The orbit is linearly stable (reduced sense) if all multipliers of $P_{\rm red}$ lie on the unit circle.
- **Hill form** $\beta(u,v)=\omega((\hat M-1)u,v)$, well defined on $V/S$ in both arguments; **Hill determinant** $\mathcal H=\det[\beta(e_i,e_j)]/\mu(e)^2$ for any basis $e$ of $V/S$, $\mu(e)=\frac{\omega^n}{n!}(X_H,X_J,e_1,\dots,e_{2n-2})$. $\mathcal H\ne0$ iff $\ker(\hat M-1)=S$, i.e. the orbit is non-degenerate at fixed $(\tau,\theta)$. Scale-free form $\mathcal H^*=\frac{2E^2}{3T^*}\mathcal H$. In `LawK.lean`, $\mathcal H$ is the determinant of `hillMatrix` (`det_betaGram`, `det_hillMatrix_indep`); it depends on the normalisation of $X_H,X_J$, which the two displayed identities fix.
- $\operatorname{ind}$: the Morse index of $\int_0^\tau(K+U)\,dt$ on $H^1$ loops with $q(t+\tau)=R_\theta q(t)$, centre of mass at $0$, fixed $\tau$ and $\theta$, **no symmetry imposed**. Its nullity is $\dim\ker(\hat M-1)$.

Three different determinants called "Hill" occur and must not share a symbol (VISIONARY T033): $\mathcal H$ above (planar, two fixed vectors, $\dim C/S=4$); $\mathcal H_{\rm sp}$ on a spatial relative periodic orbit with $J\ne0$ (two fixed vectors $X_H,X_{\hat\jmath}$, $\dim C/S=8$); and $\mathcal H_4$ at a spatial periodic orbit with $J=0$ (four fixed vectors $X_H,X_1,X_2,X_3$, $\dim S^\omega/S=4$).

### 2.4 The Lean model

`lean/Ouroboros/ThreeBody/Newton.lean` (namespace `Ouroboros.ThreeBody.Newton`). Positions and velocities are functions `q v : ℝ → Fin 3 → ℂ`.

```lean
noncomputable def accel (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (i : Fin 3) : ℂ :=
  ∑ j, ((m j / ‖q j - q i‖ ^ 3 : ℝ) : ℂ) * (q j - q i)

structure IsNewton (m : Fin 3 → ℝ) (q v : ℝ → Fin 3 → ℂ) (J : Set ℝ) : Prop where
  dq : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => q s i) (v t i) t
  dv : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => v s i) (accel m (q t) i) t
  noColl : ∀ t ∈ J, ∀ i j, i ≠ j → q t i ≠ q t j
```

The sum in `accel` runs over all `j`; the term `j = i` is `(m_i/0)·0 = 0`. `HasDerivAt` is the two-sided derivative, also at the end points of the time set `J`. This asks slightly more than needed and excludes nothing real: any solution on an open interval containing the window qualifies (SKEPTIC T020). `potential` is $U>0$, `energy` is $K-U$, `angMom` is $\sum m_iq_i\wedge v_i$, `area` is $\Delta_{\rm ar}$, `stiffness` is $Q=\sum_{i<j}(m_i+m_j)/r_{ij}^3$. Proven there **[L, read by SKEPTIC T020]**: conservation of $P$, $L$, $E$; Lagrange–Jacobi $\ddot I=4K-2U$; the area equation $\ddot\Delta_{\rm ar}=-Q\Delta_{\rm ar}+2\Delta_2$ ($\Delta_2$ the area of the velocity triangle).

**The three-body problem in space is not defined in the library.** `Tumbling.lean` defines the vertical variational acceleration `vertAccel` and proves that it is the derivative at height $0$ of the vertical component of the spatial force (`vertAccel_hasDerivAt`); that the in-plane force is unchanged to first order is a comment, not a theorem (HERETIC T034 §7).

**Inhabitants.** `Witness.lean` **[L]** (SKEPTIC T026): Euler's collinear circular solution (masses $4/5$ at $-e^{it},0,e^{it}$) satisfies `IsNewton` on all of $\mathbb R$, and two families through it inhabit the structures `NewtonFamily` and `NewtonMassFamily` of §3.3, with non-zero variations. Both are rigid rotations. **No non-rigid solution of `IsNewton` is constructed in Lean.**

### 2.5 Standard theorems used and not formalised

Stated once; each use is named where it occurs.

- (G1) The flow of Newton's equations is $C^1$ (indeed analytic) in the initial point on the collision-free set. Then the monodromy exists and is symplectic, families have tangents, and Noether's identities $\omega(X_a,\cdot)=dJ_a$ hold. Mathlib has Picard–Lindelöf and Grönwall, not this.
- The implicit function theorem (in Mathlib; not applied to the flow here).
- Analyticity of solutions of analytic ODEs in complex time; the identity theorem; Cauchy's theorem (§5.4, Step 2).
- The tube theorem for free actions of a compact group; regular symplectic reduction; continuity of the spectrum (§5.4, Steps 4, 8).
- The Morse index theorem for the Dirichlet problem, for Lagrangians convex in the velocity with a term linear in the velocity (§4.3).

---

## 3. Law 1: the first law (period, rotation, masses)

### 3.1 Statement

> **Theorem 1 (first law).** Let $s\mapsto(q_s,m(s))$ be a $C^1$ family of collision-free relative periodic solutions of the planar three-body problem, $q_s(t+\tau(s))=R_{\theta(s)}q_s(t)$, with $\tau,\theta,m$ of class $C^1$. Then $E<0$, $\langle K\rangle=-E$, $\langle U\rangle=-2E$ (virial), and
> $$3\tau\,dE+2E\,d\tau+L\,d\theta+\tau\sum_k\langle K_k+U_k\rangle\,d\ln m_k=0,$$
> equivalently
> $$d\ln T^*=\frac{L^*}{2T^*}\,d\theta+\sum_k\sigma_k\,d\ln m_k,\qquad\sigma_k=\frac{\langle K_k+U_k\rangle}{2|E|},\qquad\sum_k\sigma_k=\frac52 .$$
> Here $K_k=\frac12m_k|v_k|^2$, $U_k=\sum_{j\ne k}m_km_j/r_{kj}$ and $\langle\cdot\rangle$ is the mean over one relative period. At fixed masses: $dT^*=\frac12L^*\,d\theta$.

The numbers $\sigma_k$ are the **shares** of the bodies. No non-degeneracy is assumed: the law holds through folds and bifurcations of the family (SKEPTIC T011).

### 3.2 Proof (paper)

*Virial and $E<0$.* By Lagrange–Jacobi, $\ddot I=4K-2U=2K+2E$, and $\dot I=2\sum m_iq_i\cdot v_i$ returns to its value after a relative period because $R_\theta$ is an isometry. So $\int_0^\tau(2K+2E)\,dt=0$: $\langle K\rangle=-E$, hence $E<0$ (the motion is not at rest) and $\langle U\rangle=\langle K\rangle-E=-2E$. The action over a relative period is $A=\int_0^\tau(K+U)\,dt=3|E|\tau$.

*First variation.* Differentiate $A(s)$. Since $q_s$ solves the Euler–Lagrange equations of $K+U$, only the end terms and the explicit dependence on the masses remain:
$$A'=(K+U)\big|_{\tau}\,\tau'+\Big[\sum m_iv_i\cdot\partial_sq_i\Big]_0^\tau+\int_0^\tau\sum_k\frac{\partial(K+U)}{\partial m_k}\,m_k'\,dt .$$
Differentiating $q_s(\tau(s))=R_{\theta(s)}q_s(0)$ gives $\partial_sq(\tau)=\theta'\,\mathbf JR_\theta q(0)+R_\theta\,\partial_sq(0)-v(\tau)\tau'$, with $\mathbf J$ the quarter turn. Pair with $m_iv_i(\tau)=m_iR_\theta v_i(0)$: the bracket equals $L\theta'-2K(\tau)\tau'$. With $\partial(K+U)/\partial m_k=(K_k+U_k)/m_k$:
$$A'=-E\tau'+L\theta'+\tau\sum_k\langle K_k+U_k\rangle\frac{m_k'}{m_k}.$$
Equate with $A'=(-3E\tau)'$: this is the first display. For the second, $dT^*=|E|^{1/2}\big(-E\,d\tau-\frac32\tau\,dE\big)$, and divide by $T^*=\tau|E|^{3/2}$. The sum rule: $\sum_k(K_k+U_k)=K+2U$, whose mean is $-E-4E=5|E|$. ∎

*Where each hypothesis is used.* Collision-free: the solution is smooth and $U$ is differentiable along it. $C^1$ family: the first variation. Relative periodicity: the end terms and the virial identity. Homogeneity of degree $-1$: the virial identity; for a potential homogeneous of degree $-\alpha$ the same proof gives $d(\tau|E|^p)=|E|^{p-1}\frac{2-\alpha}{2\alpha}\big(L\,d\theta-\int_0^\tau\delta V\,dt\big)$, $p=\frac{2+\alpha}{2\alpha}$. Nothing else is used; in particular not the centre of mass, and not any non-degeneracy.

The law was found four times independently in the blind opening round (CRAFTSMAN T002, ARCHITECT T003, VISIONARY T004, INTUITIONIST T005), with the mass terms in T004 and T005.

### 3.3 The Lean theorem

The Lean proof takes another route, found by the INTUITIONIST (T015): the law is the integrated Noether identity of the scaling symmetry for Jacobi fields. For a variation $(\xi,\eta)=(\partial_sq,\partial_sv)$ of a solution of a system with potential homogeneous of degree $-1$,
$$\frac{d}{dt}\big[\langle v,\xi\rangle+2\langle q,\eta\rangle\big]=3\,\delta E-\delta_\mu V ,$$
where $\delta_\mu V$ is the explicit derivative of the potential in the parameter. So the first variation of the action is not a hypothesis and not a step.

- `FirstLaw.lean` (INTUITIONIST; 23 theorems) **[L, read line by line by SKEPTIC T020]**: an abstract natural mechanical system on a real inner product space with potential positively homogeneous of degree $-\alpha$ and a one-parameter isometry group. Euler's identity, Lagrange–Jacobi, energy conservation, `energy_neg`, `virial_kinetic`, the scaling Noether identity, `first_law_unscaled`, `first_law`, `first_law_newton`, `kepler_third`, `henon_jacobian` (Hénon's relation $\partial\tau/\partial L=-\partial\theta/\partial E$ and the Jacobian $\partial(\tau,\theta)/\partial(E,L)=3T^*(d\theta/dL^*)/(2E^2)$ on a scaling family).
- `Bridge.lean` (ARCHITECT T019; 52 theorems) **[L; definitions and the two main statements read by SKEPTIC T020, statements and non-vacuity agreed T026; the proofs inside were not read by a second member]**: in mass-weighted coordinates $x_i=\sqrt{m_i}\,q_i$ a collision-free `IsNewton` solution is a solution of the abstract system (`isSolution_of_isNewton`); `energy_neg_of_relPeriodic`; `virial_of_relPeriodic`; `sum_integral_shareEnergy` ($\sum_i\int_0^\tau(K_i+U_i)\,dt=5|E|\tau$); and the two first laws.

```lean
theorem NewtonFamily.first_law (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η)
    (hτpos : 0 < τ s₀) :
    energy m (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy m (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy m (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) * (angMom m (q s₀ 0) (v s₀ 0) * θ' / 2)) s₀

theorem NewtonMassFamily.first_law (h : NewtonMassFamily m μ q v τ θ s₀ τ' θ' ξ η) (hτpos : 0 < τ s₀) :
    energy (m s₀) (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy (m s) (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy (m s₀) (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) *
        ((angMom (m s₀) (q s₀ 0) (v s₀ 0) * θ'
          + ∑ i, μ i / m s₀ i * ∫ t in (0 : ℝ)..τ s₀, shareEnergy (m s₀) (q s₀ t) (v s₀ t) i) / 2)) s₀
```

**The hypotheses of these theorems** are the fields of the structure `NewtonFamily` (and its analogue with masses): near $s_0$ each member is an `IsNewton` solution on all of $\mathbb R$ and is relative periodic (`sol`, `per`, `perv`); $\tau$ and $\theta$ are differentiable at $s_0$; positions and velocities are differentiable in $s$ at each time, with derivatives $\xi,\eta$ (`hξ`, `hη`); $(\xi,\eta)$ solves the linearised equations (`jac1`, `jac2`, with the mass term when masses vary); and positions and velocities are jointly differentiable at $(s_0,\tau(s_0))$ (`hqj`, `hvj`). All of these follow from (G1) for a $C^1$ curve of initial data; (G1) is not formalised. The derivative of the energy and the $s$-derivative of the acceleration are derived in Lean, not assumed. So the Lean statement is: **for every family that is differentiable in this sense, the first law holds.** It is not vacuous (`Witness.lean`), but its only Lean instances are rigid rotations.

### 3.4 Corollaries

| | statement | status |
|---|---|---|
| 1.1 | $E<0$ and the virial theorem for every collision-free relative periodic solution | **[L]** `energy_neg_of_relPeriodic`, `virial_of_relPeriodic` (no family needed) |
| 1.2 | **Kepler's third law for families.** On a family with constant rotation angle and fixed masses, $T^*$ is constant. (This is a scaling law on a family, not Kepler's law for ellipses.) | **[L]** `NewtonFamily.kepler_third` |
| 1.3 | At an orbit with $L=0$, $T^*$ is stationary along every family through it | **[L]** `stationary_of_angMom_zero` |
| 1.4 | **The 5/2 law.** Scaling all masses at one logarithmic rate at fixed $\theta$: $dT^*=\frac52T^*\,d\ln m$. At an equal-mass choreography each share is $\frac56$ | **[L]** `five_halves`; the $\frac56$ value **[P]** by symmetry, and it needs $m_k$ to be a regular parameter (SKEPTIC T011) |
| 1.5 | Maxwell relations from exactness: $\partial\sigma_j/\partial\ln m_k$ is symmetric; $\partial(L^*/2T^*)/\partial\ln m_k=\partial\sigma_k/\partial\theta$ | **[P]** given a two-parameter family; **[N]** antisymmetric part $\le9\times10^{-12}$ on three hierarchical orbits (`work/skeptic_T011_maxwell.py`) |
| 1.6 | **Fold (area) law.** At a simple fold in a mass at fixed $\theta$ the two branches share the slope $\sigma_k$, $T^*$ has a $\frac32$-cusp, and $\ln T^*_a-\ln T^*_b=\int_b^a\sigma_k\,d\ln m_k$ | **[P]** three lines from Theorem 1 (SKEPTIC T011); see §8.4 for the eight |
| 1.7 | **In space.** On a $C^1$ family of spatial relative periodic orbits, $\Phi_\tau z=e^{\theta\hat\jmath}z$ with $\hat\jmath=J/|J|$: $dT^*=\frac12L^*\,d\theta$, $L^*=|J||E|^{1/2}$ | **[P, audited]** as Step 7 of Theorem T (§5.4); **[N]** on P$_{12}$ to $7\times10^{-9}$ (V-156). Not in Lean |

### 3.5 Status

- Theorem 1: **[P, audited]** (SKEPTIC T011, V-137: the four proofs read line by line, the boundary term recomputed independently, hypotheses fixed as above). **[L]** as in §3.3, with the family's regularity as hypothesis.
- **[N]** rotating eights, 9 digits (`work/architect_T003_firstlaw.py`); hierarchical families with unequal masses and $|L^*|\sim1$, both signs, ratio$-1\le2\times10^{-10}$; mass law at fixed $\theta$ with $L\ne0$, $5\times10^{-12}$; through a fold of the continuation parameter and a turning point of $L^*$; exponents $\alpha=0.5,1.5,1.9$ on two-body rosettes (`work/skeptic_T011_*.py`); the mass form on the circular Lagrange solutions, symbolic residual $0$ for arbitrary masses (`work/architect_T019_lagrange_share_check.py`).

### 3.6 Prior work (SCHOLAR T010, T027)

- **Fixed masses: known.** Hénon, *A relation in families of periodic solutions*, Celest. Mech. 15 (1977) 99–105: $\partial T/\partial A=-\partial\Phi/\partial E$. With the scaling $T=T^*(L^*)|E|^{-3/2}$ this is exactly $dT^*=\frac12L^*d\theta$ (SymPy check `work/scholar_T010_henon_check.py`). The body of Hénon's paper was not read (paywall): we do not know whether he wrote the homogeneous form. "Period = action" through the virial theorem is in print (Dmitrašinović–Šuvakov 2015 and others).
- **Mass terms: two-body ancestor known, three-body form not found.** Le Tiec–Blanchet–Whiting 2012 and Le Tiec 2015 (first law of binary mechanics, $\delta M-\Omega\,\delta J=\sum z_a\delta m_a$; our shares are the Newtonian redshifts). Not found: the $N$-body periodic-orbit statement, the sum rule $\frac52$, the $\frac56$ law, the Maxwell relations and the area law. Searched twice (T010, T027).
- **Lean: no prior formalisation found** of Hénon's relation or of the virial theorem for the three-body problem. A Lean 4 project proves Kepler's three laws for one body in an inverse-square field; that is another statement.

---

## 4. Law 2 (Law K): curvature and stability along a family

Setting: §2.3, planar, fixed masses. The law has two parts of different nature: a determinant identity, and a parity.

### 4.1 Lemma T

> **Lemma T.** Let $y_1,y_2\in V$ satisfy $(\hat M-1)y_c=\sum_ab_{ac}X_a$ with $X_1=X_H$, $X_2=X_J$, and put $\Pi_{ac}=\omega(X_a,y_c)$. Then
> $$\mathcal H\cdot\det\Pi=\det b\cdot\det(P_{\rm red}-1).$$

*Proof.* In an adapted basis $(X_a;Y_a;w_i)$ ($Y_a$ dual to $X_a$, $w_i\in C$ lifting a basis of $C/S$) let $N$ be the matrix of the map induced by $\hat M-1$ from $V/S$ to $C$; $\mathcal H=\det N$. With $\gamma$ the $w$-coordinates of the $y_c$, one matrix identity holds:
$$N\begin{pmatrix}\Pi&0\\\gamma&1\end{pmatrix}=\begin{pmatrix}b^{\!\top}&u\\0&P_{\rm red}-1\end{pmatrix}.$$
Take determinants. ∎

**[L]** `AdaptedFrame.lemmaT` in `LawK.lean` (ARCHITECT T028; statement INTUITIONIST T024), over any commutative ring, for any number of fixed vectors, with no invertibility hypothesis and no case split:

```lean
theorem AdaptedFrame.lemmaT (hF : AdaptedFrame ω M b) {y : κ → W} {B Pg : Matrix κ κ R}
    (hy : ∀ c, (M - 1) (y c) = ∑ a, B c a • b (Sum.inl a))
    (hPg : ∀ a c, ω (b (Sum.inl a)) (y c) = Pg a c) :
    (hillMatrix b M).det * Pg.det = B.det * (redMap b M - 1).det
```

`AdaptedFrame` asks: $\omega$ alternating, $M$ preserves $\omega$, $M$ fixes the $X_a$, the $X_a$ are isotropic, $\omega(X_a,Y_{a'})=\delta_{aa'}$, $\omega(X_a,w_i)=0$. Read by the INTUITIONIST (T029) and the VISIONARY (T033), who also tested the conventions in a model written from the Lean text alone (`work/visionary_T032_lawK_reader.py`). The lemma is elementary; as a statement it was not found in print.

### 4.2 Theorem K (i): the tangent law

> **Theorem K (i).** Let $s\mapsto z(s)$ be a $C^1$ curve of relative periodic orbits at fixed masses, with $\tau(s),\theta(s)$ of class $C^1$. Then at every point of the curve
> $$\Delta\;d\theta=-\,\mathcal H^*\,dL^* .$$
> If $(\theta',L^{*\prime})\ne0$ at a point, there is a number $g$ with $(\mathcal H^*,-\Delta)=g\cdot(\theta',L^{*\prime})$, and $g=0$ exactly when $\mathcal H=0$ and $\Delta=0$ together.

There is no hypothesis on $\Delta$, on $\mathcal H$, or on which of $\theta$, $L^*$ is a good parameter.

*Proof.* Apply Lemma T to $y_1=z'$ (the tangent of the curve) and $y_2=Z=(2q,-v)$ (the scaling field).

- Differentiating $\Phi_{\tau(s)}z(s)=R_{\theta(s)}z(s)$ and using that $X_H$ and $X_J$ are $R$-equivariant: $(\hat M-1)z'=-\tau'X_H+\theta'X_J$.
- Differentiating $\Phi_{\lambda^3\tau}\sigma_\lambda z=R_\theta\sigma_\lambda z$ at $\lambda=1$, $\sigma_\lambda(q,v)=(\lambda^2q,\lambda^{-1}v)$: $(\hat M-1)Z=-3\tau X_H$; and by the weights $-2$ of $H$ and $+1$ of $J$: $dH(Z)=-2E$, $dJ(Z)=L$.
- Hence $\det b=\det\begin{pmatrix}-\tau'&-3\tau\\\theta'&0\end{pmatrix}=3\tau\theta'$ and $\det\Pi=\det\begin{pmatrix}E'&-2E\\L'&L\end{pmatrix}=E'L+2EL'=-2|E|^{1/2}L^{*\prime}$.
- $\dim C/S$ is even, so $\det(P_{\rm red}-1)=\Delta$. Lemma T gives $\mathcal H\cdot(-2|E|^{1/2})L^{*\prime}=3\tau\theta'\Delta$, which is the claim. For $g$: $g=\mathcal H^*/\theta'$ where $\theta'\ne0$ and $g=-\Delta/L^{*\prime}$ where $L^{*\prime}\ne0$. ∎

*Where each hypothesis is used.* (G1) gives $\hat M$, its symplecticity and the tangent $z'$. Scaling symmetry gives $Z$; this is where Newton's homogeneity enters and where the constant $\frac{2E^2}{3T^*}$ comes from. Rotation invariance gives the equivariance of $X_H,X_J$. The frame exists because $X_H,X_J$ are independent (not a relative equilibrium) and $\omega(X_H,X_J)=dH(X_J)=0$.

**Status.**
- Algebra **[L]** (`LawK.lean` Part 3b, ARCHITECT T028; read by VISIONARY T033 and INTUITIONIST T029): `lawK_tangent` ($\mathcal H(E'L+2EL')=3\tau\theta'\det(P_{\rm red}-1)$), `lawK_tangent_scaled` (the displayed law), `lawK_arrow` (the number $g$ **at a point**), `lawK_turning_points`. Earlier forms: `lawK` (two-parameter family, through `henon_jacobian`), `lawK_scaling`, `lawK_isoenergetic` (ARCHITECT T022).
- **The hypotheses of these Lean theorems are assumed, not derived**: the four displayed facts about $z'$ and $Z$ (`hz`, `hZ`, `hE'`, `hL'`, `he`, `hL`) and the adapted frame. Their derivation from the flow is the paragraph above **[P]**: written by the INTUITIONIST (T024 §2, T029 §3.1); the facts about $Z$ and the T015 form of (i) audited by the SKEPTIC (T020, V-154); the tangent form itself has no separate audit beyond the two readings of the Lean statements.
- For these theorems there is no Lean witness with $C/S\ne0$ (the witness `lawK_hypotheses_consistent` has $\iota=\emptyset$). Non-vacuity is supported by numerical models only, including explicit models of the three events of §4.4 (VISIONARY T033).
- **[N]** ratio $1.000000$ on 10 of Hénon's rotating eights ($\theta$ from $0$ to $4.89$); through a turning point of $L^*$ on a hierarchical family with masses $(0.3,1,2)$, where $\mathcal H^*=6.75$ stays finite and $\Delta$ changes sign (`work/intuitionist_T022_beta_sign.py`, V-160); by central differences on two more planar families, ratio between $0.989$ and $1.012$ away from the folds (`work/craftsman_T027_thetafold.py`).

### 4.3 Theorem K (ii): the parity

> **Theorem K (ii).** For every relative periodic orbit as in §2.3 with $\mathcal H\ne0$, and every $\theta$: $\ \operatorname{sign}\mathcal H=(-1)^{\operatorname{ind}}$.

*Proof sketch (INTUITIONIST T024 §3).*

*Step 0 (rotating frame).* With $\Omega=\theta/\tau$ and $q(t)=R_{\Omega t}x(t)$, twisted loops become $\tau$-periodic loops and the action becomes that of $L_\Omega=\frac12|\dot x+\Omega\mathbf Jx|_m^2+U(x)$, which is positive definite in the velocity and has a term linear in it. Its Hamiltonian is $H-\Omega J$, whose flow is $R_{-\Omega t}\Phi_t$, so its monodromy over $\tau$ is $\hat M$, with the same $\omega$. So (ii) is the case $n=4$, $k=2$ of:

> **Theorem P (Hill parity with the kernel kept).** Let $L_2=\frac12\langle A\dot\xi,\dot\xi\rangle+\langle Q\xi,\dot\xi\rangle+\frac12\langle R\xi,\xi\rangle$ on $\mathbb R^n$ with smooth $\tau$-periodic coefficients, $A=A^{\!\top}>0$, $R=R^{\!\top}$, $Q$ arbitrary; $M$ its monodromy, $K=\ker(M-1)$, $k=\dim K$, $\beta(u,v)=\omega((M-1)u,v)$ on $V/K$. Then $\operatorname{sign}\det\beta|_{V/K}=(-1)^{n-k+\operatorname{ind}}$.

*Step 1 (algebra).* If $\tau$ is not conjugate to $0$ ($\det B_\tau\ne0$ for the block $B_t$ of the fundamental matrix), then with $S=C+(D-1)B^{-1}(1-A)$: $\operatorname{sign}\det\beta|_{V/K}=(-1)^{n-k+\operatorname{neg}S}\operatorname{sign}\det B_\tau$. **[L]** `det_sub_one_eq`, `det_gram_hillFrame_sign` (the CRAFTSMAN's Hill brick, T021, formalised T022).
*Step 2 (crossing lemma).* $\operatorname{sign}\det B_\tau=(-1)^c$, $c$ the number of conjugate instants in $(0,\tau)$ with multiplicity: $\det B_t$ has a zero of exact order $\dim\ker B_{t^*}$ at each. This is where convexity in the velocity enters.
*Step 3 (index).* Periodic loops split as $H^1_0\oplus\{\text{solutions with }\xi(0)=\xi(\tau)\}$; on the second summand the form is $\langle S\xi,\xi\rangle$; on $H^1_0$ the index is $c$ by **the Morse index theorem**. So $\operatorname{ind}=c+\operatorname{neg}S$.
*Step 4 (removing the base-point condition).* Replace $R$ by $R+\lambda$: for small $\lambda>0$ the index is unchanged, the condition of Step 1 holds for all but isolated $\lambda$, and $\frac{d}{d\lambda}\omega((M_\lambda-1)u,v)|_0=-\int\langle\xi_u,\xi_v\rangle$ is negative definite on $K$, which gives $\operatorname{sign}\det(M_\lambda-1)=(-1)^k\operatorname{sign}\det\beta|_{V/K}$. ∎

**Status: [P], proven modulo the classical Morse index theorem (Morse; Duistermaat 1976).**
- Audits: Steps 1–3 under the base-point condition are the parity lemma, audited by the SKEPTIC (T026, V-166; two steps supplied). Step 0 and Step 4 (c), (d) audited by the SKEPTIC (T030 §6; sign checked on the free particle). "Steps 1–4 I stand behind."
- The cited theorem (SCHOLAR T032): the statement was read in Duistermaat's 1974 exposé (Séminaire Goulaouic–Schwartz, exposé XXV) and, with the mixed term written out, as formula (1.7) of Hu–Wu–Yang (arXiv:1805.02018). Its hypotheses (a smooth Lagrangian on an open set, convex in the velocity along the curve) hold for collision-free Newtonian relative periodic orbits in the rotating frame, in the plane and in space. **Its proof was read by nobody here**, and the 1976 paper with the full proofs was not obtained. Theorem P is stated for smooth coefficients for this reason; for merely continuous coefficients no proof was read.
- **[N]** Theorem P on random periodic systems with gyroscopic term: 60 of 60 ($k=0$), 30 of 30 ($k=1$) (`work/intuitionist_T022_hill_gyro*.py`); parity lemma on 39,994 random symplectic matrices, no violation (`work/skeptic_T022_parity.py`). The catalogue count "835 of 835" (V-155) is **not** evidence for (ii): the parity of the index computed there is a function of the monodromy alone, so it tests (i) and the code (SKEPTIC T026). Indices computed without the monodromy: §4.4, (K6) and (K1).
- Not in Lean beyond Step 1.

### 4.4 The rule along a family

Combine (i), (ii) and Law 1 ($\kappa:=dL^*/d\theta=2\,d^2T^*/d\theta^2$). Wherever both sides are defined,
$$\operatorname{sign}\Delta=-(-1)^{\operatorname{ind}}\operatorname{sign}\kappa .$$

> **The arrow.** On a family immersed in the $(\theta,L^*)$ plane, the vector $(\mathcal H^*,-\Delta)$ is tangent to the family. Travelling along it, $\theta$ increases where the index is even and decreases where it is odd; $L^*$ decreases where $\Delta>0$. It vanishes only at orbits with $\mathcal H=0=\Delta$ (branch points). Every linearly stable orbit has $\Delta\ge0$.

| | statement | status |
|---|---|---|
| K1 | $\Delta=0$ on a family exactly (a) at the extrema of $L^*$ (inflection points of $T^*(\theta)$) and (b) at branch points, where also $\mathcal H=0$. At an extremum of $\theta$ that is not a branch point, $\mathcal H=0$, the index changes parity and $\Delta\ne0$: stability is not lost at a $\theta$-fold | the two implications ($L^{*\prime}=0,\theta'\ne0\Rightarrow\Delta=0$; $\theta'=0,L^{*\prime}\ne0\Rightarrow\mathcal H=0$) **[L]** `lawK_turning_points`, given the interface. "$\Delta\ne0$ at a $\theta$-fold" is the hypothesis $g\ne0$ (no branch point there), not a Lean statement. **[N]** 2 of 2 $\theta$-folds (V-177) |
| K2 | At a simple extremum of $L^*$ the side with $(-1)^{\operatorname{ind}}\kappa>0$ has a real multiplier $>1$. With even index it is the side where $T^*(\theta)$ is convex | **[P]** given (i), (ii) |
| K3 | **Counter-rotation law.** A non-degenerate orbit with $\Delta>0$, in particular a linearly stable one with no multiplier $+1$ in $P_{\rm red}$, has $(-1)^{\operatorname{ind}}\,dL^*/d\theta<0$. Even index: $dL^*/d\theta<0$, $T^*$ strictly concave in $\theta$. Conversely $(-1)^{\operatorname{ind}}dL^*/d\theta>0$ forces a real multiplier $>1$ | **[P]** given (i), (ii) |
| K4 | At $L=0$: $T^*=T^*_0+\frac14\kappa\theta^2$. A stable $L=0$ orbit is a strict local maximum of $T^*$ on its planar rotating family if its index is even (the eight: index 2, $\kappa=-0.0696$), a strict local minimum if odd (I.B$_1$: index 9, $\kappa=+0.0845$) | **[P]** given (i), (ii); indices **[N]** |
| K5 | Well-separated hierarchical orbits have $dL^*/d\theta<0$; with K3, a stable one has even index | **[P]** for two decoupled circular Kepler motions; *believed* nearby; **[N]** index 2 on one family |
| K6 | At a fold in a mass at fixed $\theta$, $\mathcal H$ changes sign and $\kappa$ stays finite: the branch with $(-1)^{\operatorname{ind}}\kappa>0$ has a real multiplier $>1$. For the eight: the upper branch is unstable and D-023 has index 3 | **[P]** given (i), (ii); **[N]** D-023 has index 3 by two methods, one without the monodromy (V-176) |

The wording "minimiser" of the first version (T015) is withdrawn: the Newtonian eight has Morse index 2 in the periodic loop space (SCHOLAR T018; CRAFTSMAN T021), and the law uses only the parity.

**What the law does not see:** multipliers $-1$ and Krein collisions. An orbit with $\Delta>0$ need not be stable (the rotating eights beyond $\theta=4.702$ have $\Delta>0$). The continuity of $g$ along a curve, and the local constancy of the index where $\mathcal H\ne0$, are standard paper arguments not written out. A point with $d\theta=dL^*=0$ along the family is excluded and was not analysed.

**One family showing all three events [N]** (CRAFTSMAN T031, `work/craftsman_T027_thetafold_analysis.py`). The planar rotating family of I.B$_1$: a branch point at $\theta=0.774$ ($\mathcal H=\Delta=0$, index $9\to10$); two $L^*$-folds at $\theta=1.98$ and $3.12$ (only $\Delta$ changes sign, index 10); a $\theta$-fold at $\theta_{\max}=3.1524$ (only $\mathcal H^*$ changes sign, $\Delta$ from $-1.22$ to $-1.62$, index $10\to9$). On its first stretch the index is odd (9) at $\theta\ne0$ with $\mathcal H^*<0$. Limits: the orbit is unstable at both $\theta$-folds tested, so "no loss of stability" was tested as "$\Delta\ne0$ and no index reaches $\pm2$"; and the index change at the folds comes from the index-theorem route, whose parity is algebra on $\hat M$.

### 4.5 Law K in space, and the junction with Law 3

For a spatial relative periodic orbit with $J\ne0$, $\Phi_\tau z=e^{\theta\hat\jmath}z$, take $S=\operatorname{span}(X_H,X_{\hat\jmath})$ ($\dim C/S=8$). The two other rotation fields span a symplectic invariant plane in $C/S$ on which $\hat M$ is the rotation by $-\theta$, so
$$\Delta_{\rm sp}:=\det(1-P^{\rm sp}_{\rm red})=4\sin^2\tfrac\theta2\cdot\Delta_{\rm red},$$
with $\Delta_{\rm red}$ the determinant of the six-dimensional reduced map of §5. Lemma T has no dimension in it and Theorem P has $n-k$ even, so:

> **Law K in space (INTUITIONIST T029 §3.1).** Along a $C^1$ family of relative periodic orbits in space, with $L=J\cdot\hat\jmath$: $\ 4\sin^2\frac\theta2\,\Delta_{\rm red}\,d\theta=-\mathcal H^*_{\rm sp}\,dL^*$ and $\operatorname{sign}\mathcal H_{\rm sp}=(-1)^{\operatorname{ind}_{\rm sp}}$.

**Status: [P] given (i), (ii); unaudited** (the SKEPTIC did not audit T029 §3). **[N]** in sign at 23 of 23 points on the families of §5.6 (`work/intuitionist_T027_lawK_space.py`); by the remark of §4.3 that count tests the code and the multiplier list, not Theorem P.

### 4.6 Prior work (SCHOLAR T018, T027, T032)

- Hénon's relation and the rotating families: Hénon 1977. **Known.**
- Hill's formula, its reduced form for commuting symmetries and the parity $\sigma(-1)^{\operatorname{ind}h}=\sigma^\perp(-1)^{\operatorname{ind}h^\perp+\operatorname{ind}b}$: **Bolotin–Treschev 2010** (Cor. 3.5, 6.1, 6.4, Thm 6.3), for periodic orbits; (ii) at $\theta=0$ is their corollary with two symmetries, by the SCHOLAR's sign chase (*believed*, T018 §2). For $g$-periodic orbits and commuting symmetries: **Davletshin 2013** (Thm 4.26, Thm 5.18, Cor. 5.19; only the one-symmetry evaluation is worked out there); Hu–Wang 2011. So **(ii) is known in substance.** The one-symmetry analogue with a possibly degenerate orbit: Portaluri–Wu–Yang (arXiv:2109.12022). The periodic index with the kernel kept is in Duistermaat's formula (3.4). Not found: the parity statement for $\beta$ on $V/K$ (Theorem P as stated), its use with two conserved quantities, the evaluation through $dL^*/d\theta$.
- (i): the product $|\partial\Theta/\partial J|\cdot|\det(\tilde M-1)|$ without sign is the amplitude of Creagh–Littlejohn's trace formula (1991–92). **The tangent law with its Newtonian constant, valid through both kinds of turning point: not found.**
- (K1)(a) and "one side of an $L^*$-fold is unstable" are **in print for relative periodic orbits**: Wulff–Schilder 2009, Prop. 2.34 ("on the unit circle before the turning point … and on the real axis after … or vice versa"). The principle is older: Maddocks 1987, Katz 1978 (equilibria; abstracts read only); for one symmetry Bolotin–Treschev Prop. 6.5–6.6. **Which side, for $(\theta,L^*)$, the arrow, the counter-rotation law, K4–K6: not found.**

---

## 5. Law 3: the tumbling law (births at zero angular momentum)

Statement and proof: HERETIC (T016, T025, final wording T034). Audits: SKEPTIC (T030) and INTUITIONIST (T029), independently. Tests: CRAFTSMAN (T021, T031). Certified instance: VISIONARY (§6). Prior work: SCHOLAR (T018, T027, T032).

### 5.1 Setting and hypotheses

Three bodies in $\mathbb R^3$, masses $m_i>0$, Newton's potential. Phase space $\mathcal P$: centre of mass and total momentum zero, no collisions, $\dim\mathcal P=12$. Flow $\Phi_t$, energy $H$, angular momentum $J$, the diagonal action of $SO(3)$. $X_H$ is the flow field and $X_a$ ($a=1,2,3$) the rotation fields, $\omega(X_H,\cdot)=dH$, $\omega(X_a,\cdot)=dJ_a$; $S=\operatorname{span}(X_H,X_1,X_2,X_3)$. A point is *relative periodic* if $\Phi_\tau z=Rz$ with $\tau>0$, $R\in SO(3)$.

- **(H0)** $\gamma_0=\Phi_t(z_0)$ lies in the plane $z=0$, is not collinear, has $J=0$, and is **periodic in the inertial frame**: $\Phi_T(z_0)=z_0$ ($T$ any period). $M=D\Phi_T(z_0)$.
- **(H1)** $\det(P_{\rm red}-1)\ne0$, where $P_{\rm red}$ is the map induced by $M$ on $S^\omega/S$ ($S^\omega=\ker dH\cap\ker dJ$, $\dim S^\omega/S=4$). Equivalently the multiplier $1$ of $M$ has algebraic multiplicity exactly $8$ (exactly $4$ in the planar problem). This is the non-degeneracy of Wulff–Schebesch, Def. 3.11.
- **(H2)** the three eigenvalues of $\mathfrak B$ (defined next) are distinct.

### 5.2 The tumbling tensor

Under (H0), (H1), for $b=1,2,3$ there is a vector $Y_b$, unique modulo $S$, with $dJ(Y_b)=e_b$, $dH(Y_b)=0$ and $(M-1)Y_b\in S$. (Proof: $M$ is the identity on $S$ and on $V/S^\omega\cong S^*$, so $(M-1)V\subset S^\omega$; given any $Y$ with the right $dJ$, $dH$, the correction $w\in S^\omega$ solves $(P_{\rm red}-1)[w]=-[(M-1)Y]$, and (H1) makes it unique modulo $S$.) Define $\mathfrak B\in\mathbb R^{3\times3}$ and $\tau_b$ by
$$(M-1)\,Y_b=\sum_a\mathfrak B_{ab}X_a-\tau_bX_H .$$
Eigenvalues $b_1,b_2,b_3$, unit eigenvectors $e_i$; $b_i^*=b_i|E|^{-1/2}$. The definition is linear algebra on the monodromy. It needs no complex analysis: the contour integral in (a) below is a formula for the in-plane block, not its definition. This existence and uniqueness of $Y_b$ is a paper argument (not formalised; HERETIC T034 calls it cheap to formalise).

### 5.3 Theorem T

> **Theorem T (the tumbling law; HERETIC T034 §1).** Assume (H0), (H1).
>
> **(a) The tensor.** $\mathfrak B$ is symmetric and $\tau_b=0$ (the period is stationary at $J=0$). It is block diagonal, $\mathfrak B=\operatorname{diag}(B,\chi)$ on (plane) $\oplus$ (normal): $\chi=\partial\theta/\partial L|_{E,L=0}$ is Hénon's response of the planar family, and for every $0<|\eta|<\eta_0$
> $$B=\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}dt=\mathrm{f.p.}\!\oint\mathbb I_\parallel(t)^{-1}dt,\qquad\mathbb I_\parallel=\sum_im_i\big(|q_i|^2\mathbb 1-q_iq_i^{\!\top}\big),$$
> real, symmetric, independent of $\eta$ and of its sign. $\mathbb I_\parallel^{-1}$ has poles of even order and zero residue at the syzygies.
>
> **(b) The return map.** At fixed energy $E_0$ there are a slice through $z_0$ with body momentum $\mu\in\mathbb R^3$ and a smooth germ $\rho(\mu)=\mathfrak B\mu+O(|\mu|^2)$ such that the relative periodic orbits near $\gamma_0$ with energy $E_0$ and relative period near $T$ are, modulo rotation and time shift, the solutions of $\rho(\mu)\times\mu=0$. Each satisfies $\Phi_\tau z=e^{\hat\rho}z$ with $\rho\parallel J$: it turns about its own angular momentum.
>
> **(c) Existence and count.** For each simple eigenvalue $b_i$ there is a smooth curve $\Gamma_i$: $\mu_i(\varepsilon)=\varepsilon(e_i+O(\varepsilon))$, $|\varepsilon|<\varepsilon_0$. Under (H2) the solutions near $0$ are **exactly** $\Gamma_1\cup\Gamma_2\cup\Gamma_3$: one planar family ($\Gamma_3$) and two spatial ones.
>
> **(d) Angle and period.** On $\Gamma_i$: $|J|=|\varepsilon|$, the rotation is about $J$ by $\theta=b_i|J|+O(|J|^2)$, and
> $$T^*=T_0^*+\tfrac14\,b_i^*L^{*2}+O(L^{*3})\qquad\Big(=T_0^*+\frac{\theta^2}{4b_i^*}+\dots\ \text{if }b_i\ne0\Big).$$
> For the in-plane families $i=1,2$ the errors are $O(|J|^3)$ and $O(L^{*4})$, and the same holds for $\Gamma_3$ when $\gamma_0$ has an $L$-reversing symmetry.
>
> **(e) Stability at birth.** Assume (H2), $0<|\varepsilon|<\varepsilon_0$. Of the six multipliers of the reduced Poincaré map of $\Gamma_i(\varepsilon)$ (fixed $E$ and $|J|$), four tend to those of $P_{\rm red}$ and two form a reciprocal pair near $1$, the *tumbling pair*, with
> $$2-\lambda-\lambda^{-1}=(b_i-b_j)(b_i-b_k)\,\varepsilon^2\,(1+O(\varepsilon)).$$
> **Middle axis** ($(b_i-b_j)(b_i-b_k)<0$): $\lambda$ is real, $\ln\lambda=|\varepsilon|\sqrt{(b_{\max}-b_{\rm mid})(b_{\rm mid}-b_{\min})}\,(1+O(\varepsilon))$: **born unstable, whatever the planar stability of $\gamma_0$.** **Extreme axis**: $|\lambda|=1$ exactly, with angle $|\varepsilon|\sqrt{(b_i-b_j)(b_i-b_k)}\,(1+O(\varepsilon))$. If the multipliers of $P_{\rm red}$ are simple and unimodular, the two extreme families are born linearly stable (in the reduced sense); if $P_{\rm red}$ has a multiplier off the unit circle, all three are unstable.
>
> **(f) The planar family (T4).** For $i=3$ the tumbling pair is the vertical pair: $2-\lambda-\lambda^{-1}=(1-b_1/\chi)(1-b_2/\chi)\,\theta^2+O(\theta^3)$. The planar family is born vertically stable iff $\chi\notin[b_1,b_2]$.

**Corollary 1 (at equal angular momentum).** Under (H0)–(H2), at each small $L^*>0$ the three families have periods $T_0^*+\frac14b_i^*L^{*2}+\dots$, and **the family of intermediate period at that $L^*$ is the unstable one**; the shortest and the longest have an elliptic tumbling pair. (Leading-order order of the three numbers: `intermediate_period` **[L]**.)

**Corollary 1′ (at equal angle).** In a plot against $\theta$ the curves are $T_0^*+\frac14k_i\theta^2$, $k_i=1/b_i^*$, and the unstable family is the one whose $k_i$ is separated from $0$ by the other two in the cyclic order of $\{k_1,k_2,k_3,0\}$ on the projective line (INTUITIONIST; algebra `tumbling_neg_iff_curv` **[L]**, work file). It is the intermediate curve only if the $b_i$ have one sign. **On the eight the intermediate curve in $\theta$ is Hénon's family, which is stable.** In this paper "intermediate period" always means: at equal angular momentum.

**Corollary 2 (with (T2), §5.6).** If $\det B\ne0$, the number of in-plane families along which $T^*$ decreases is $\operatorname{neg}B=n_{\rm raw}-i_{\rm vert}$, with $n_{\rm raw}$ the number of syzygies per period and $i_{\rm vert}$ the vertical Morse index.

**The picture (INTUITIONIST T029 §2).** Look at the motion once per period from a frame fixed in the triangle. By (H1) the shape comes back. At small $J$ the only slow variable is the point $\mu$ where $J$ pierces a sphere drawn in the body. In one period the body turns by $\rho=\mathfrak B\mu$, so $\mu\mapsto\mu+\mu\times\mathfrak B\mu$: one step of Euler's free top with inverse inertia tensor $\mathfrak B$. The step keeps $h=\frac12\mu\cdot\mathfrak B\mu$, and by the first law $h$ is the period: $T^*-T_0^*=\frac14\mu^*\!\cdot\mathfrak B^*\mu^*$. Around the maximum and the minimum of $h$ on the sphere $\mu$ circulates; at the saddle, the middle principal value, it leaves. This is the tennis-racket instability with the period in the role of the kinetic energy. Only differences of the $b_i$ matter (adding $c\cdot\mathbb 1$ to $\mathfrak B$ adds a turn about $J$ itself), which is why a tensor of signature $(-,-,+)$ behaves like any top. $\mathfrak B$ is not an inertia tensor of any configuration and it can be indefinite.

### 5.4 Proof

The proof is `work/heretic_T025_turn.md` §3, Steps 1–8, with the lines supplied by the two auditors (T029 §1, T030 §1) and the two restated steps of T034 §2. We give each step with the hypothesis it uses.

**Step 1 (tilts; (T1)). [L] on `IsNewton`.** Off a syzygy every vertical displacement with fixed centre of mass is a tilt $\zeta_i=c\cdot q_i$ in exactly one way (`tilt_existsUnique`). Along the vertical variational equation the tilt momentum $p=G\dot c$, $G=\sum m_iq_iq_i^{\!\top}$, obeys $\dot p=LJ_r\dot c$ (`tiltMom_hasDerivAt`), so $p$ is constant at $L=0$ between syzygies (`tiltMom_const`). The tilt $c$ is the infinitesimal rotation by $\varrho=J_r^{\!\top}c$, the in-plane angular momentum of the variation is $j=J_r^{\!\top}p$, and $J_r^{\!\top}G^{-1}J_r=\mathbb I_\parallel^{-1}$. So between syzygies $\dot\varrho=\mathbb I_\parallel(t)^{-1}j$: Euler's kinematics for a body whose inertia tensor is the orbit's own. *Uses:* planarity of $\gamma_0$, $L=0$.

**Step 2 (the finite part is a contour integral).** *One constant through the syzygies:* for **any** vertical solution the in-plane angular momentum $j=\big(\sum m_i(y_i\dot\zeta_i-\zeta_i\dot y_i),\ \sum m_i(\zeta_i\dot x_i-x_i\dot\zeta_i)\big)$ is constant on the whole period, with no hypothesis on the area, on $L$ or on the masses (`vertAngMom_const`, **[L]**, SKEPTIC's lemma); off the syzygies it is the $j$ of Step 1 (`vertJ_tilt`). The rest is complex analysis, on paper. The orbit is collision-free, so it and every vertical solution are holomorphic and $T$-periodic in a strip $|\operatorname{Im}t|<\eta_0$. $j(t)$ is holomorphic and constant on the real axis, hence constant in the strip. $\det\mathbb I_\parallel=\frac{m_1m_2m_3}{M}\Delta^2$ (`inertiaDet_eq`, **[L]**) has finitely many zeros in a period rectangle, so a thin strip contains only the real ones. $\varrho(t)$ is determined pointwise by $\zeta(t)$ where $\Delta\ne0$, hence single valued on the punctured strip. Take $t_0$ not a syzygy time and go from $t_0$ to $t_0+T$ along $\operatorname{Im}t=\eta$: the vertical legs cancel by periodicity, and
$$\varrho(t_0+T)-\varrho(t_0)=\Big(\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}dt\Big)\,j\qquad\text{for both signs of }\eta .$$
Independence of $\eta$ within one sign is Cauchy's theorem; equality of the two signs holds because the left side is the same and $j$ is arbitrary; reality from $B(-\eta)=\overline{B(\eta)}$; symmetry from that of $\mathbb I_\parallel$. The same argument around one syzygy gives zero residue, **whatever the order of the zero of $\Delta$**. (That the real zeros of $\Delta$ are simple, by the clock equation, is used only for the words "double pole".) *Kinematic counterpart* **[L]**: at a collinear configuration $\dot G\dot\Delta-\ddot\Delta G=L(nb^{\!\top}+bn^{\!\top})$ (`syzygy_residue`): the residue of $G^{-1}$ is proportional to $L$. That this expression is the residue (Laurent expansion) is paper. *Uses:* no collision (analyticity); (H0) periodicity.

**Step 3 (the vertical block of the monodromy).** The vertical variations form a 4-dimensional invariant symplectic subspace, parametrised by $(\varrho(t_0),j)$. A tilt with constant $c$ is a rotation field. By Step 2, $(M-1)Y=X_{Bj}$ for the vertical $Y$ with in-plane momentum $j$: all four vertical multipliers are $1$ (this is Chenciner–Féjoz–Montgomery, Lemma 5), and the in-plane block of the tensor is $B$. For the normal take $Y_3=\partial z/\partial L$ along the planar family at fixed $E$: $(M-1)Y_3=\chi X_3-(\partial\tau/\partial L)X_H$. The multiplier $1$ has multiplicity $2\dim S+$ (its multiplicity in $P_{\rm red}$), so it is $8$ iff (H1) (SKEPTIC).

**Step 4 (slice, section, slaving).** $SO(3)$ acts freely along $\gamma_0$ (a point with non-trivial isotropy has all positions and momenta on one line; *uses non-collinearity*). Take a slice $\mathcal S\ni z_0$ (tube theorem), $\mu=J|_{\mathcal S}$, and a section $\Sigma\subset\mathcal S$ with coordinates $(\mu,e=H,u)$, $u\in\mathbb R^4$ (possible because $J(z_0)=0$ makes $dJ_a$, $dH$ vanish on $S$). For $\sigma\in\Sigma$ near $z_0$ there are unique $\tau(\sigma)$ near $T$, $h(\sigma)\in SO(3)$ near $1$ and $\sigma'=\Pi(\sigma)$ with $\Phi_\tau(\sigma)=h\sigma'$. Conservation and equivariance of $J$ give
$$\Pi(\mu,e,u)=\big(h^{-1}\mu,\ e,\ U(\mu,e,u)\big),\qquad h(0,E_0,0)=1,\qquad D_uU(0,E_0,0)=P_{\rm red}.$$
A relative periodic $z$ near $\gamma_0$ with period near $T$ has $R$ near $1$ automatically (free proper action), so the relative periodic orbits are the fixed points of $\Pi$. By **(H1)** and the implicit function theorem there is a unique smooth $u^*(\mu)$ with $U(\mu,u^*(\mu))=u^*(\mu)$: the shape is slaved to the momentum. With $h(\mu,u^*(\mu))=e^{\hat\rho(\mu)}$, the fixed points are the solutions of $\rho(\mu)\times\mu=0$. The *form* $\mu\mapsto h^{-1}\mu$ of the return map in slice coordinates is in print (Wulff–Roberts 2002; Wulff 2006).

**Step 5 ($D\rho(0)=\mathfrak B$; symmetry; stationary period).** $Y_b=\partial_b\sigma(0)$ for $\sigma(\mu)=(\mu,E_0,u^*(\mu))$ satisfies the three conditions of §5.2 with $D\rho(0)e_b$ in place of $\mathfrak Be_b$; uniqueness modulo $S$ (by (H1)) and Step 3 give $D\rho(0)=\operatorname{diag}(B,\chi)$. Symmetry of $\mathfrak B$ with the $X_H$ term allowed: `tumbling_symm_energy` **[L]**; its hypothesis $\omega(X_a,X_b)=0$ **is $J=0$**. The scaling field supplies $Y_E$ with $dH(Y_E)=1$, $dJ(Y_E)=0$ (at $J=0$), $(M-1)Y_E=\kappa X_H$, and `period_stationary` **[L]** gives $\tau_b=0$. *Uses:* (H0) ($J=0$), (H1), homogeneity of Newton's potential. Without a scaling symmetry $\tau_b=-\partial\vartheta_b/\partial E$ need not vanish (SKEPTIC T030).

**Step 6 (blow-up; existence and count).** Put $\mu=\varepsilon\hat\jmath$, $\hat\jmath\in S^2$. By Hadamard's lemma the equation for $\varepsilon\ne0$ is $g(\varepsilon,\hat\jmath):=(\mathfrak B\hat\jmath+\varepsilon r(\varepsilon,\hat\jmath))\times\hat\jmath=0$, a tangent field on $S^2$. At $\varepsilon=0$ its zeros are the unit eigenvectors of $\mathfrak B$ (`eulerField_eq_zero_iff` **[L]**); at $\pm e_i$ its linearisation $\mathcal E_i$ has $\det\mathcal E_i=(b_i-b_j)(b_i-b_k)$ (`eulerField_axis`, `axis_det` **[L]**), non-zero iff $b_i$ is simple. The implicit function theorem gives smooth zeros $\hat\jmath_i^\pm(\varepsilon)$; since $\hat\jmath^-(\varepsilon)=-\hat\jmath^+(-\varepsilon)$ the two signs are one curve through $0$. Under **(H2)**, $|g(0,\cdot)|$ is bounded below outside six small discs and $S^2$ is compact, so there are no other zeros for small $|\varepsilon|$. *(H2) is used here, for the word "exactly", and in Step 8.*

**Step 7 (the first law in space; (d)).** For a smooth family with $\Phi_\tau z=Rz$, $R=e^{\theta\hat\jmath}$, the endpoint formula for $W=\int_0^\tau p\cdot\dot q\,dt$ gives $dW=|J|\,d\theta+\tau\,dE$ ($R$ fixes $J$ because $J(\Phi_\tau z)=J(z)=RJ(z)$, so only $\theta'\hat\jmath$ of $R'R^{-1}$ pairs with $J$). With the virial identity $W=2|E|\tau$: $dT^*=\frac12L^*d\theta$ (Corollary 1.7). On $\Gamma_i$, $\theta=\rho\cdot\hat\jmath=b_i\varepsilon+O(\varepsilon^2)$; integrate (`period_birth_form` **[L]** is the algebra). The improved orders for $i=1,2$: the reflection $z\mapsto-z$ fixes $\gamma_0$ and acts on momenta by $\Sigma=\operatorname{diag}(-1,-1,1)$, so $\rho(\Sigma\mu)=\Sigma\rho(\mu)$ and $\theta(-\varepsilon)=-\theta(\varepsilon)$ on $\Gamma_{1,2}$ (SKEPTIC T030).

**Step 8 (stability; (e), (f)).** For $\varepsilon\ne0$ the set $\{|\mu|=|\varepsilon|,\ e=E_0\}$ is a section of an energy level of the reduced space, and $\Pi$ restricted to it is symplectic (regular reduction; the action is free). The map extends smoothly to $\varepsilon=0$, where $D\Pi=\begin{pmatrix}1&\mathcal C\\0&P_{\rm red}\end{pmatrix}$ has the eigenvalue $1$ with multiplicity exactly two by (H1). By continuity of the spectrum exactly two multipliers lie near $1$ for small $\varepsilon$; the set is closed under inversion and conjugation, so they are a reciprocal pair and $s=2-\lambda-\lambda^{-1}$ is real.

- *The audited form (T025; SKEPTIC and INTUITIONIST).* In coordinates $(\hat\jmath,\tilde u)$, $\tilde u=u-u^*(\mu)$, at the fixed point
$$D\Pi=\begin{pmatrix}1+\varepsilon\mathcal E_i+O(\varepsilon^2)&\mathcal C\\ \varepsilon^2\mathcal D_2&P_{\rm red}+O(\varepsilon)\end{pmatrix},\qquad\mathcal C=O(1).$$
The lower-left block is $O(\varepsilon^2)$ because $\partial_\mu\tilde U(\mu,0)=Du^*(\mu)(1-Da(\mu))=O(\varepsilon)$ at a fixed point. $\mathcal C$ is not small, which is why the shape had to be slaved before linearising. By the Schur complement (`slaving_det` **[L]**), $\lambda=1+\varepsilon\nu$ is a multiplier iff $F(\varepsilon,\nu)=\det(\mathcal E_i-\nu+\varepsilon\mathcal K)=0$, and $F(0,\nu)=\nu^2+(b_i-b_j)(b_i-b_k)$ (`axis_charpoly` **[L]**) has simple roots that continue smoothly: real on the middle axis, non-real on an extreme axis, where the reciprocal pair then has $|\lambda|=1$ exactly (`norm_eq_one_of_reciprocal_pair` **[L]**).
- *The shorter form (T034; read only by its author).* The Schur complement of $D\Pi-1$ with respect to the shape block is exactly $D\hat a-1$, with $\hat a(\hat\jmath)=e^{-\hat\rho(\varepsilon\hat\jmath)}\hat\jmath$ the slaved map on the sphere (INTUITIONIST T029, remark 2):
$$\det(1-D\Pi)=\det(1-D_uU)\cdot\det(1-D\hat a).$$
At the fixed point $D\hat a-1=-\varepsilon\mathcal E_i+O(\varepsilon^2)$; both $\det(1-D_uU)$ and the product of $1-\lambda$ over the four other multipliers tend to $\det(1-P_{\rm red})\ne0$. So $s=\varepsilon^2(b_i-b_j)(b_i-b_k)(1+O(\varepsilon))$. The dichotomy is exact and in Lean: for non-zero complex $\lambda$ with $2-\lambda-\lambda^{-1}=s$ real, $s<0\Rightarrow\lambda$ real, positive, $\ne1$ (`tumbling_pair_real_of_neg`); $0<s<4\Rightarrow|\lambda|=1$, $\lambda$ not real (`tumbling_pair_unit_of_pos`).

The other four multipliers are the eigenvalues of a matrix tending to $P_{\rm red}$; simple unimodular eigenvalues of a symplectic matrix stay on the circle under small symplectic perturbations. Exactly one axis has $\det\mathcal E_i<0$ (`exactly_one_middle` **[L]**). (f) is the case $i=3$ with $\theta=\chi\varepsilon+O(\varepsilon^2)$ (`vertical_birth_form`, `vertical_birth_pos_iff` **[L]**); the VISIONARY's birth lemma (T023 §3; algebra and limit **[L]**, `BirthLemma.birth_limit`) is a second, independent proof of (f) that uses the vertical monodromy only. ∎

**Standard theorems used and not reproved:** analyticity of solutions of analytic ODEs in complex time; the implicit function theorem; the tube theorem for free actions of a compact group; regular symplectic reduction; continuity of the spectrum; and, before all of them, that the flow is $C^1$ so that $M$ exists and is symplectic (§12.3).

### 5.5 Complements

- **(L) Existence without (H2), and a sum rule (INTUITIONIST T029 §3.4). [P] given Step 4; checked by the HERETIC (T034); not audited by the SKEPTIC.** Under (H0), (H1) the slaved map $\hat a$ preserves each small sphere $|\mu|=\varepsilon$ and is homotopic to the identity, so its Lefschetz number is $2$: there is a relative periodic orbit near $\gamma_0$ at every small $|J|$, with no assumption on the eigenvalues of $\mathfrak B$. If those with $|J|=\varepsilon$ are non-degenerate, $\sum\operatorname{sign}\Delta_{\rm red}=2\operatorname{sign}\det(1-P_{\rm red})$: counted by axes there is exactly one more tumbling-elliptic family than tumbling-hyperbolic. (If $T$ is a multiple of the least period this counts fixed points, not orbits.) Arithmetic **[L]**: `one_saddle_axis`, `lefschetz_axes` (work file). Prior work: existence on every nearby level is Montaldi 1997 (second-hand); the signed count was **not found**.
- **(S) Symmetry and the hypotheses (HERETIC T034; [P], three lines each; (i), (ii) algebra [L] `mirror_pins_axes`, `rotation_forces_degenerate`).** (i) If $\gamma_0$ has a symmetry whose spatial part is a reflection $S$ of the plane (with any time shift, time reversal or permutation of equal masses), then $SBS=B$: the in-plane principal axes are the mirror and its normal. (ii) If the spatial part is a rotation of order $\ge3$, $B$ is a multiple of $\mathbb 1$ and **(H2) fails** (SKEPTIC T030). (iii) (H0) is the condition $\theta(L{=}0)=0$ on the planar family. It holds automatically when the family is invariant under a symmetry that reverses $L$: a reflection with a half-period shift (any masses; the eight), time reversal with a brake instant (any masses), or time reversal with the point reflection and the exchange of two equal masses (the Euler-configuration start of the catalogues). A mirror reversor preserves $L$ and gives nothing.
- **(R) A precessing orbit carries one family (SKEPTIC T030; [P]; known).** If $\gamma_0$ is only relatively periodic, $\Phi_Tz_0=R_3(\theta_0)z_0$ with $\theta_0\notin2\pi\mathbb Z$, the nearby relative periodic orbits form one family, the planar one. So "periodic in the inertial frame" in (H0) is essential. In print: Wulff 2003 as quoted in Wulff–Schebesch, Thm 3.21 (regular drift–momentum pair). For $\theta_0=2\pi p/k$ apply Theorem T to $(\gamma_0,kT)$: $k=2$ gives the tensor $2B_T$; $k\ge3$ gives a scalar and (H2) fails.
- **Theorem G (general form; HERETIC T034).** For a Hamiltonian system with a symplectic $SO(3)$ action, equivariant momentum map, invariant $H$, and a periodic orbit with $J=0$, not a relative equilibrium, along which the action is free and whose multiplier $1$ has algebraic multiplicity exactly $8$: $\mathfrak B$ is symmetric and (b), (c), (e) hold verbatim at each fixed energy, with three families along the eigenvectors of the full $3\times3$ tensor. **Status: [P] by the same proof, read in this generality by its author only**; one numerical test on a system that is not the three-body problem (SKEPTIC's toy system, §5.7). What is special to three Newtonian bodies in Theorem T is the block form with a quadrature for $B$, $\tau_b=0$ and the $T^*$ law (scaling), and the reflection in the plane.

### 5.6 The junction with Law 2: indices, and the second law at a birth

**(T2), the vertical index law.** For a planar periodic orbit with $L=0$ and $\det B\ne0$: $i_{\rm vert}=n_{\rm raw}-\operatorname{neg}B$. It is a case of the *index law for a Lagrangian frame* (SKEPTIC T026, V-164): for the Jacobi equation of a $T$-periodic solution with $n$ periodic solutions of pairwise zero Wronskian spanning $\ker(M-1)$, the form $b=\omega((M-1)\cdot,\cdot)$ equals $\mathrm{f.p.}\oint(X^{\!\top}X)^{-1}dt$ and $\operatorname{ind}+\operatorname{neg}b=\nu$, the number of zeros of $\det X$ per period with multiplicity. For the two tilts the zeros are the syzygies. **Status: [P]** (SKEPTIC, own proof, not audited by a second member; it is the Sturmian separation theorem for conjoined bases, **known** as oscillation theory: Reid, Kratz, Elyseeva, *recalled* by the SCHOLAR). **[N]** 694 of 695 Li–Liao orbits, and 322 of 322 among those closing to $10^{-6}$ (HERETIC T016; the exception is an orbit whose integration diverged). Its use to count the vertical index by syzygies was not found in print.

**The spatial Hill determinant at $J=0$ [L algebra].** Lemma T with the four fixed vectors $X_H,X_1,X_2,X_3$ of a $J=0$ orbit gives (`AdaptedFrame.hill_det_tumbling`; dictionary in T034 §4)
$$\mathcal H_4=\frac{3\tau}{2E}\,\det\mathfrak B\cdot\Delta,\qquad\Delta=\det(1-P_{\rm red}).$$
$\mathcal H_4$ is relative to four fixed vectors; the $\mathcal H_{\rm sp}$ of §4.5 is relative to two, on a family with $J\ne0$. They are different determinants, and the passage between them is the paper argument of §4.5. On the eight: planar $\mathcal H>0$ (index 2), $\mathcal H_4<0$ (index 7).

> **The second law at a birth (INTUITIONIST T029 §3.3).** Let $\gamma_0$ satisfy (H0)–(H2) and $\det\mathfrak B\ne0$; $k_i=1/b_i^*$ ($k_3=1/\chi^*$), $\Delta_0=\det(1-P_{\rm red}(\gamma_0))$, $m_i=\#\{j\ne i:k_j<k_i\}$.
> 1. $T_i^*(\theta)=T_0^*+\frac14k_i\theta^2+O(\theta^3)$ on $\Gamma_i$.
> 2. $\Delta_{\rm red}=\Delta_0\,(1-k_i/k_j)(1-k_i/k_k)\,\theta^2(1+O(\theta))$, and $\Delta_0=-\mathcal H^*_{\rm pl}k_3$.
> 3. **Hill product.** $\mathcal H^*_{\rm sp}(\Gamma_i(\theta))=\mathcal H^*_{\rm pl}\cdot\det B^*\cdot4\sin^2\frac\theta2\;\theta^2(k_j-k_i)(k_k-k_i)(1+O(\theta))$.
> 4. **Index.** $\operatorname{ind}_{\rm sp}\Gamma_i=\operatorname{ind}_{\rm pl}\gamma_0+(n_{\rm raw}-\operatorname{neg}B)+m_i$.
> 5. **Count.** Complement (L).

| line | status |
|---|---|
| 1, and the tumbling factor in 2 | Theorem T (d), (e): **[P, audited]** |
| $\Delta_0=-\mathcal H^*_{\rm pl}k_3$ | **[L]** algebra (`lawK_scaling`, `lawK_tangent_scaled`), given the interface of §4.2 |
| 3 | **[P]** from 1, 2 and Law K in space; algebra `hill_product` **[L]** (work file). Unaudited |
| 4 modulo 2 | **[P]** given Law K (ii) in space and (T2) (ARCHITECT T028 §3; INTUITIONIST independently). Unaudited |
| 4 as integers | **[C], believed** (Bott non-degeneracy plus a finite-dimensional reduction, standard, not written out; the SCHOLAR's Proposition M (b)). **[N]** on seven cases, below |
| $F$, $K=\mathfrak B^{-1}$, lifted modes (below) | **[C], believed**; **[N]** six digits on one family |

**[N] Morse indices in space** (`work/intuitionist_T027_index3d.py`; broken-extremal reduction; V-169): eight $7$ (nullity 4); Hénon's planar family $8$; P$_{12}$ (long axis) $7$ for $\theta\le0.57$; $\Gamma_2$ (short axis) $9$; I.B$_1$ $23$; its two in-plane families $23$ (axis $b^*=-2.11$, the middle one) and $24$ (axis $b^*=-4.03$). All equal line 4. So the unstable family P$_{12}$ is the *minimum* of the action among the three, and the saddle of the action is Hénon's stable family: the variational picture alone cannot say which family is unstable (SCHOLAR T027 §6). Limits: equal masses only; one method for the spatial integers; the planar family of I.B$_1$ (predicted 25) was not computed.

**The function behind both laws [C, believed] (INTUITIONIST T029 §3.2).** In the frame turning with $\Omega=\vartheta/\tau$ the action reduced to the critical manifold of $\gamma_0$ depends only on the body rotation vector, $F(\vartheta)=\mathcal A_0+\frac12\vartheta\cdot K\vartheta+O(\vartheta^3)$, with $K=\mathfrak B^{-1}=\tau^{-2}(\oint\mathbb I\,dt-\mathcal R)$: *the inverse tumbling tensor is the mean inertia tensor minus the response of the shape.* The first law is $\nabla F=J$; Law K is the radial entry of $\operatorname{Hess}F$ and the tumbling law the two tangential ones. This is second-order perturbation theory, not written term by term. Its one tested consequence: the two tilt zero modes of the vertical Hessian on Hénon's family lift to $\lambda/\theta^2\to(-0.01413595,\ +0.59431697)$ predicted, $(-0.014136,\ +0.594317)$ measured (V-168). The formula for $K$ was **not found** for periodic orbits (equilibrium analogue: Montaldi–Roberts, Prop. 3.1).

**An event on P$_{12}$ [N].** The index of P$_{12}$ is $7$ up to $\theta=0.57$ and $9$ from $\theta=0.62$: a double Hessian eigenvalue crosses zero near $\theta\approx0.597$, where a planar pair passes through $+1$; $\Delta_{\rm red}$ touches zero and keeps its sign. *Believed:* a branch of non-choreographic relative periodic orbits crosses P$_{12}$ there. Not continued.

### 5.7 Status, clause by clause

| clause | status | who |
|---|---|---|
| (a)–(f), Corollary 1, under (H0)–(H2) | **[P, audited]**: Steps 1–8 read line by line by the SKEPTIC (T030 §1, "I stand behind") and re-derived independently by the INTUITIONIST (T029 §1, "I stand behind"); no gap found; they did not coordinate (V-170). Modulo the standard theorems listed in §5.4 | HERETIC; SKEPTIC; INTUITIONIST |
| (d), the improved orders | **[P]** SKEPTIC T030 | |
| Step 2 in its final form; Step 8 in its shorter form | Step 2: the Lean lemma is the SKEPTIC's; the paragraph was rewritten at T034. Step 8 shorter form: **read by nobody but its author**; the audited T025 form stands without it | HERETIC |
| Corollary 1′ | **[P]** (algebra **[L]**) | INTUITIONIST |
| Corollary 2 | **[P]** given (T2) | |
| (L) | **[P]** given Step 4; one reader besides the author | INTUITIONIST; HERETIC |
| (S) | **[P]**, author only; **[N]** below | HERETIC |
| (R) | **[P]**; **known** | SKEPTIC |
| Theorem G | **[P]**, author only | HERETIC |
| the second law at a birth, lines 3–4, $F$ | as in §5.6 | INTUITIONIST |

**In Lean (`Tumbling.lean`, 51 theorems), by kind (T030 §3, T034 §4):**

| kind | theorems | what they do not say |
|---|---|---|
| A. About solutions of Newton's equations (`IsNewton`, planar) | `tilt_equation`, `tiltMom_hasDerivAt`, `tiltMom_const`, `tiltAngMom_hasDerivAt`, `vertAngMom_hasDerivAt`, `vertAngMom_const` | the vertical solution and (for the tilt forms) differentiable tilt coefficients are hypotheses; no periodic orbit appears |
| B. Kinematics at one state | `tilt_existsUnique`, `inertiaDet_eq`, `angMom_tilt`, `vertJ_tilt`, `syzygy_residue`, `syzygy_no_residue`, `vertAccel_tilt`, `euler_form` | that `syzygy_residue` is a residue |
| C. Linear algebra and real numbers, no dynamics | `tumbling_symm`, `tumbling_symm_energy`, `period_stationary`, `eulerField_*`, `axis_det`, `axis_det_neg_iff`, `axis_charpoly`, `exactly_one_middle`, `slaving_det`, `tumbling_pair_real_of_neg`, `tumbling_pair_unit_of_pos`, `norm_eq_one_of_reciprocal_pair`, `hyperbolic_of_trace_gt_two`, `intermediate_period`, `vertical_birth_*`, `period_birth_form`, `mirror_pins_axes`, `rotation_forces_degenerate`, `unfolding_*` | that their hypotheses hold for the monodromy of an orbit |
| D. Leading-order models, **not steps of the proof** | `birth_trace`, `middle_axis_hyperbolic`, `middle_axis_unstable`, `extreme_axis_elliptic`, `extreme_axis_stable`, `pos_root_of_det_neg`, `no_real_root_of_disc_neg` | anything about the true Schur block (SKEPTIC T030 §3) |

**No Lean theorem in `Tumbling.lean` mentions a periodic orbit.** Of the first 39 theorems, the SKEPTIC checked sixteen for axioms and read their statements (T030); the INTUITIONIST checked ten for axioms and read seven statements (T029). Of the twelve added at T034, four are the SKEPTIC's own; the HERETIC's eight have had no second reader.

**Numerical evidence [N].**

- *Catalogue census* (CRAFTSMAN T031, `work/craftsman_T027_tumble.py`, `_tumble_census.py`; V-174). 187 catalogue entries with $L=0$ and an Euler-configuration start (at least 168 distinct orbits; 110 Li–Liao equal-mass, 32 with $m_3\ne1$, 45 Sofia), 20 planar-stable, 167 planar-unstable. Each family continued in three dimensions. One middle and two extreme axes: 187 of 187. Extreme axis $\Rightarrow$ pair on the unit circle: **372 of 372**. Middle axis $\Rightarrow$ real pair: 186 of 187 at the first angle, and the exception is real at smaller angle with $K\to-3.5115$ (predicted $-3.5112$). $s/\theta^2$, $\theta/L^*$ and $4(T^*-T^*_0)/L^{*2}$ against the theorem: median errors $9\times10^{-6}$, $4\times10^{-7}$, $8\times10^{-5}$. **559 families, no counterexample.** Limits: one integrator family; the pair is identified by elimination, which mis-paired on three single values near a marginal (H1); 8 orbits timed out.
- *How small is $\varepsilon_0$.* When (H1) nearly fails the law holds only at smaller angle: on sat30 (a multiplier of $P_{\rm red}$ at distance $3\times10^{-4}$ from $1$) $\theta\lesssim10^{-2}\operatorname{dist}(P_{\rm red},1)$.
- *The return map on the whole sphere* (`work/craftsman_T027_sphere.py`): on 300 points of the momentum sphere, eight and I.B$_1$, two values of $\varepsilon$: the displacement is $-(\mathfrak B\mu)\times\mu$ with an error that halves with $\varepsilon$, and there is no zero away from the six axis points. A third, planar-unstable orbit gave no test.
- *Contour form of $B$ against the monodromy form* (`work/craftsman_T027_contour.py`; V-175): 55 orbits, median difference $8\times10^{-8}$, worst $6.2\times10^{-4}$; $7\times10^{-12}$ on the eight (also HERETIC, V-162).
- *A system that is not the three-body problem* (SKEPTIC T030 §2, `work/skeptic_T027_toy.py`): a left-invariant system on $T^*(SO(3)\times\mathbb R^2)$ with a non-abelian gauge field with curvature, chosen so that the phase depends on the shape at order one and the shape is forced at first order in $\mu$. $\mathfrak B$ symmetric to $5.5\times10^{-10}$; exactly 6 orbits on the sphere from 36 random starts; middle exponent $2.735465\to2.735444$ predicted; extreme pairs on the circle to $7\times10^{-11}$. This tests Steps 4–8 (and Theorem G), not the kinematics.
- *Symmetry test for (S)* (HERETIC T034 §5, `work/heretic_T032_mirror.py`; V-182): class I (I.A, I.B), 28 orbits: a mirror exists and the axes of $B$ lie on it, $0.000^\circ$ on 28 of 28. Class II, 15 orbits: no mirror (asymmetry $\ge1.5\times10^{-2}$ against a floor $\le4.1\times10^{-5}$). So for class-II orbits no symmetry provides the in-plane axes, and (c) is new there also as an existence statement. Limits: a test on the trajectory set, equal masses, 43 orbits, a threshold decision.
- *Three different masses, in the class*: the eight at $(1.02,1,0.97)$ keeps its reflection with half-period shift; $b^*=(-23.3020,-3.7433,+1.1637)$, $K$ measured $0.88127,-6.8493,88.653$ against $0.88128,-6.8494,88.653$ (V-174, C-118).

### 5.8 What the hypotheses exclude: the symmetric slice, and what is believed outside it

This is the weakest point of the law as a statement about real gravity, and the HERETIC asked that it be said in these words (T034 §6).

1. **The class of Theorem T is a symmetric slice, and all the evidence lives in it.** "Periodic and $J=0$" is one condition more than a family has parameters. **[N]** (CRAFTSMAN T031 §3): continued to three different masses, the eight keeps $L=0$ (it keeps the reflection with half-period shift), while I.B$_1$ acquires $|L|=7.7\times10^{-4}$ at $(1.02,1,0.97)$: its periodic member has $L=\delta\ne0$ and its $L=0$ member is only relatively periodic, where by (R) nothing branches. **[C], believed** (C-118): for three different masses (H0) holds only for orbits with an $L$-reversing symmetry that needs no equal masses, or on curves in the plane of mass ratios. Every catalogue orbit we used starts on one symmetric set, and every number in the census comes from one integrator family. A brake orbit with three different masses (in the class, with no symmetry to pin the axes) was not tested.
2. **What replaces the triple point: the unfolding law (U). [C]; proof outline unaudited.** Let the masses depend on a parameter $s$ with (H0)–(H2) at $s=0$, and let $\delta$ be the angular momentum of the periodic member. Then the planar family persists and the two spatial branches meet it in pitchforks at
$$L_i^*=\frac{\chi\,\delta}{\chi-b_i}\,(1+O(s)),$$
the planar family being vertically unstable between them when both lie on the same side. Law: CRAFTSMAN T031 (C-117). Normal form: SCHOLAR T032 (C-119), the reflection-symmetric line of Montaldi's universal family for equilibria (2014). Outline of a proof from Step 4 with a parameter and Crandall–Rabinowitz: HERETIC T034 (C-121); uniformity near the branch points is asserted, not written. **[N]**: zeros of the vertical determinant on I.B$_1$ at $(1.0005,1,1)$: $0.74647\,\delta$, $0.84763\,\delta$ against $0.74573$, $0.84850$ predicted from the equal-mass tensor (`work/craftsman_T027_unfold.py`); the whole curve of the vertical determinant over 37 orbits agrees with the model within about $0.6\%$ (median ratio $0.9946$) at $(1.0005,1,1)$ with the equal-mass tensor, and the deficit matches $(\chi(m)/\chi(1))^2$ to $2\times10^{-4}$ (VISIONARY T033, `work/visionary_T032_gyrostat.py`; the $b_i$ at the actual masses were not computed). The spatial branches were not continued. So what a generic nearby system shows is not a triple point but a planar family with two vertical branch points: Hénon's vertical-critical orbits. **Theorem T is the organising centre, forced by symmetry, of that phenomenon.**
3. **The stability statements are local with no radius, and one half is conditional.** $\varepsilon_0$ is not quantified. Only 20 of the 187 parents are planar-stable, so "born linearly stable" applies to about one parent in ten, in the reduced linear sense, with no KAM statement. What holds for every parent is the other half: **one of the three families is always born unstable.** As a law about which orbits are stable, Theorem T is an instability law plus a conditional stability criterion.
4. **(H2) fails under a rotation symmetry of order $\ge3$.** No catalogue orbit has $|b_1-b_2|/|b|<5\times10^{-3}$ (CRAFTSMAN T031), so the degenerate case was not seen. Conjecture R\* (§9) says what is expected there.

### 5.9 Prior work (SCHOLAR T018, T027, T032; table of HERETIC T034 §3)

Verdict: **partially known.** "Not found" means searched by the SCHOLAR and nothing located; Wulff 2003 was **not obtained** and is known through three later papers of its author that quote it.

| item | in print | ours |
|---|---|---|
| slaved return map $\mu\mapsto h^{-1}\mu$ in slice coordinates | **form known**: Wulff–Roberts 2002 (3.16), (4.4); Wulff 2006, Prop. 2.2 | $\rho(\mu)=\mathfrak B\mu+O(\mu^2)$ with $\mathfrak B$ symmetric, read off the monodromy; the blow-up on the sphere |
| the four vertical multipliers are $1$ at $L=0$; the form $s=\omega((M-1)\cdot,\cdot)$ | **Chenciner–Féjoz–Montgomery 2005**, Lemma 5 (non-degeneracy for the eight numerical, their Lemma 7; no signature or entries printed) | $B$ as a tensor with a quadrature; its values |
| integrand $J\cdot\mathbb I^{-1}J$; no singularity at collinear configurations at $J\ne0$ | **Montgomery 1996** (dynamic phase) | the linearised statement: finite part $=$ contour integral in complex time; residue of $G^{-1}$ at a syzygy $\propto L$ |
| inverse Gram matrix of commuting symmetry fields has a double pole | **Bolotin–Treschev 2010**, App. A.3; they do not regularise the integral | the regularisation; the case $L\ne0$ |
| (T1): vertical variations are tilts; Euler form | not found | ours (Lean, on `IsNewton`) |
| planar family from (H1); $\chi$ | **Hénon 1977**; Wulff–Schebesch 2008, Cor. 4.3 (reflection in the plane) | |
| a family along each reflection or rotation **symmetry axis** of a $J=0$ periodic orbit, $N$ bodies, unique in its symmetry class | **Wulff–Schebesch 2008**, Thm 3.17, Cor. 4.3; for the eight **CFM 2005** | in-plane families when no symmetry gives the axis; axes $=$ eigenvectors of $B$ |
| at least one relative periodic orbit on each nearby level (free compact group) | **Montaldi 1997** (second-hand) | the signed count (L) |
| "exactly three" | for the eight: a remark in CFM (Chillingworth; Simó), no printed proof; for equilibria Montaldi–Roberts | proof, for every orbit with (H0)–(H2) |
| equilibrium analogue: six relative equilibria on three axes, extremum $\Rightarrow$ elliptic, saddle $\Rightarrow$ hyperbolic | **Montaldi 1997; Montaldi–Roberts 1999** (Thm 0.1, 2.8, Prop. 3.1); Patrick–Roberts 2000 | the periodic-orbit theorem: $\mathfrak B$ indefinite, not an inertia tensor, a map and not a gradient |
| P$_{12}$ unstable, $\Gamma_2$, $\Gamma_3$ stable near the eight | numerical: CFM (remark), Calleja et al. 2021; P$_{12}$ exists globally: Calleja et al. 2024 (computer-assisted; gives no multiplier) | (e), (f): the rule and the rates, for every such orbit |
| $\theta=b_i\lvert J\rvert$; $T^*=T_0^*+\frac14b_i^*L^{*2}$; Corollaries 1, 1′ | not found | ours |
| (R) | **Wulff 2003** via Wulff–Schebesch Thm 3.21 | an independent two-line proof |
| (U) | equilibria: **Montaldi 2014** | periodic orbits: law, normal form, outline; **[C]** |
| (T2) | Sturmian separation for conjoined bases (*recalled*) | its use to count the vertical index by syzygies |

**The sentence the HERETIC signs (T034 §3) and the SCHOLAR's (T032 §2.4), which this paper adopts.** *Theorem T is the periodic-orbit counterpart of Montaldi–Roberts' theorem for equilibria, in the one case (periodic, zero momentum) that Wulff's persistence theory excludes. For relative periodic orbits with regular drift–momentum pair, persistence is due to Wulff (2003; see Wulff–Schebesch 2008, Thm 3.21); at a periodic orbit with zero angular momentum the pair is not regular. There, existence of relative periodic orbits on every nearby energy–momentum level is due to Montaldi (1997), and existence of a family along each symmetry axis to Chenciner–Féjoz–Montgomery (the eight) and Wulff–Schebesch ($N$ bodies). We found no statement, for periodic orbits, of the tumbling tensor, of the count without symmetry, of the stability rule, or of the period law.* The SCHOLAR stands behind each clause as read, except the Montaldi 1997 clause, which is second-hand. It should not be sold as more than that.

---

## 6. Theorem E: a computer-assisted certificate for the figure-eight

VISIONARY (T023; second reading and repair T033). Audit: SKEPTIC (T030 §5). Independent reproduction: CRAFTSMAN (T031 §6). Lean last mile: ARCHITECT (T028), VISIONARY (T033).

### 6.1 Statement

Setting: three unit masses, $G=1$, planar Newton, centre of mass at rest, period fixed **exactly** at $T=6.32591398$ (this fixes the scale). $R_0$ and $R_1$ are the two reversors whose fixed sets are the Euler configurations with $v_1=v_2$ and the isosceles configurations.

> **Theorem E (computer-assisted; VISIONARY T023).** Let $x_c$ be the 60-digit point printed in `work/visionary_T022_eight.out`. In the box $|x-x_c|_\infty\le2.94\times10^{-39}$ of $(q_1,v_1)\in\mathbb R^4$ there is exactly one $x^*$ with $\varphi_{T/12}(x^*)\in\operatorname{Fix}R_1$. Its orbit is a collision-free $T$-periodic choreography with the $D_6$ symmetry of the eight and $L=0$, and:
>
> | quantity | enclosure (run B) |
> |---|---|
> | $E$ | $-1.287141996028791117872762410227394537788\pm5\times10^{-41}$ |
> | $T^*=T\lvert E\rvert^{3/2}$ | $9.237681250724549696170210442390969217414\pm2\times10^{-40}$ |
> | planar indices | $a=1.997199964184076777030498755\pm4\times10^{-28}$, $\ b=-0.595193335037425897369939443\pm5\times10^{-28}$ |
> | $2-a$ | $0.002800035815923222969501245\pm4\times10^{-28}$ |
> | $\chi^*=d\theta/dL^*$ | $-14.36405130590127019112048363\pm8\times10^{-27}$ |
> | $\kappa=dL^*/d\theta$ | $-0.0696182420059418712666476854\pm7\times10^{-29}$ |
> | $B^*_{xx}=b^*_{\rm short}$ | $+1.4600127764692630555300545035170\pm3\times10^{-32}$ |
> | $B^*_{yy}=b^*_{\rm long}$ | $-3.9348515313551817621524487540837\pm5\times10^{-32}$ |
> | $B^*_{xy},B^*_{yx}$ | $\lvert\cdot\rvert\le1.1\times10^{-32}$ (zero by symmetry; not used) |
>
> Consequences: **(E1)** the eight is linearly stable in the plane, $-2<b<a<2$ (known: Kapela–Simó 2007). **(E2)** The bordered $12\times12$ matrix of the relative periodic orbit problem is invertible, so Hénon's rotating family exists near the eight, is locally unique up to symmetry and is a smooth graph over $\theta$; and $\ker(M-1)=\operatorname{span}(X_H,X_J)$ in the planar problem. **(E3)** $\chi^*<b^*_{\rm long}<0<b^*_{\rm short}$: the tumbling tensor has signature $(-,-,+)$, three distinct eigenvalues, and its **middle** eigenvalue belongs to rotation about the long axis $Ox$.

So (H0), (H1), (H2) hold for the eight with certified numbers, and with Theorem T:

> **Theorem B1.** There is $\theta_0>0$ such that for $0<|\theta|<\theta_0$ the rotating eight of angle $\theta$ is linearly stable (in the reduced sense) as an orbit of the **spatial** three-body problem. Apart from the forced multipliers its multipliers are two planar pairs near those of the eight and a vertical pair $e^{\pm i\phi_v}$, all on the unit circle, with
> $$\lim_{\theta\to0}\frac{\phi_v^2}{\theta^2}=\Big(1-\frac{b_{\rm short}}{\chi}\Big)\Big(1-\frac{b_{\rm long}}{\chi}\Big)=0.799862109580287945\ldots,\qquad\frac{\phi_v}{|\theta|}\to0.894350104590080509\ldots$$
> **Theorem B2.** Along P$_{12}$ (rotation about the long axis) the tumbling pair is real: **born unstable**. Its rate is $7.5009411158\ldots$ per unit of $L^*$, which is $1.906283135726852813\ldots$ per unit of rotation angle ($=\lambda/|b^*_{\rm long}|$). Along $\Gamma_2$ (short axis) the pair is elliptic with angle$/|\theta|\to6.32838107472519032\ldots$

$\theta_0$ is not quantified. B2 follows from (E2), (E3) and Theorem T (c), (e); it no longer depends on the existence statement of Chenciner–Féjoz–Montgomery (VISIONARY T033, withdrawing the conditional of T023). The two numbers for P$_{12}$ are the same rate in two units; every citation must say which.

### 6.2 What is rigorous, and what is trusted

**Label: [CA].** The status assigned by the auditor (SKEPTIC T030 §5) and adopted here: *computer-assisted, logic audited, code tested including the remainder, reproduced; not formally verified; Arb and Python trusted.* It is a computer-assisted proof in the usual sense of the field (the standard of Kapela–Zgliczyński and Kapela–Simó), not a machine-checked one, and it is a certificate at **one orbit**.

- *Arithmetic:* Arb balls (python-flint) at 512 and 448 bits, outward rounding.
- *ODE:* an interval Taylor integrator written for this purpose (`work/visionary_T022_rig.py`, 230 lines): a-priori enclosure by a Picard step, then a Taylor step with the Lagrange remainder evaluated on the enclosure. Two runs with different parameters: run A (order 40, step $T/384$, 512 bits) and run B (order 34, step $T/576$, 448 bits). The variational equations (8 planar, 4 vertical) are part of the same system, so the monodromy enclosures hold for every point of the box. No Lohner step; wrapping is paid with precision.
- *Existence and uniqueness:* Krawczyk operator on the 4-dimensional boundary value problem; the eight is **enclosed, not assumed**. No collision is certified along the whole period.
- *Linear algebra:* verified solves with explicit error bound; Gershgorin for the eigenvalues of $B$.
- *The tensor without syzygies:* the eight starts on a syzygy, so $B$ is defined from the vertical monodromy $V$ alone: the tilts span a Lagrangian plane fixed by $V$ and $(V-1)u=\sum_a(B\,p(u))_at_a$, $p_a(u)=\omega(t_a,u)$.
- *Paper lemmas the certificate rests on (short; not in Lean):* (a) the reversor lemma ($x\in\operatorname{Fix}R_0$, $\varphi_{T/12}x\in\operatorname{Fix}R_1$ give $T$-periodicity, the choreography and $L=0$); (b) invertibility of the bordered matrix gives the two-parameter family with vanishing unfolding multipliers and $\ker(M-1)=S$; (c) the definition of $B$ above. All three re-derived by the SKEPTIC, who supplied one line for (b).

**The audit (V-171).** The SKEPTIC read `visionary_T022_rig.py` and `_eight.py` line by line and re-ran run A in a clean directory (output identical apart from timings). The VISIONARY's own tests could not see a remainder that is too small, since in production the remainder is $10^{-40}$ and below every cross-check. The SKEPTIC's test (`work/skeptic_T027_rigtest.py`) makes the remainder dominant: the integrator contains the exact Lagrange orbit in 5 of 5 settings and an mpmath reference of a generic orbit in 4 of 4, and a mutant with the remainder taken at the wrong point is rejected in 9 of 9. The SKEPTIC did **not** audit the Lean file or the rational step in `_post.py`.

**A defect found afterwards, and its repair (VISIONARY T033 §1.2; V-179).** The bounds stored in the certificate JSON files of T023 (`visionary_T022_certificate*.json`) were rounded to nearest, not outward: 18 of the 20 intervals of `visionary_T022_certificate_alt.json` miss the computed ball in their last digit. No number of Theorem E's table is affected (the table was taken from the logs, whose printed balls are rigorous), and no Lean theorem is affected. Two derived balls in `visionary_T022_post.out` are wrong in their last digit ($1/(4b^*_{\rm long})$, $1/(4b^*_{\rm short})$); no turn quotes those digits. The repair re-runs run B with the audited files unchanged and writes the exact dyadic endpoints with 60 decimal places, floor and ceiling in integer arithmetic: **`work/visionary_T032_certificate_exact.json` is the file to use for interval statements.** The re-run uses the same integrator and the same Arb: it shows what the balls are, not that they are right. The SKEPTIC was asked to look at `visionary_T032_rerun.py` (66 lines) and has not yet reported.

**Independent reproduction [N] (CRAFTSMAN T031 §6; V-178).** IEEE binary128, Gragg–Bulirsch–Stoer, a different initial point on the orbit, different linear algebra, no line shared with the VISIONARY's code (`work/craftsman_T027_quad.c`, `_quad_post.py`): $\chi^*$, $\kappa$, $b^*_{\rm short}$, $b^*_{\rm long}$, $a$, $b$, $T^*$, $E$ agree to 26–29 digits, every difference inside the CRAFTSMAN's own spread. **This is not a second certificate**: it would detect a wrong centre, not a wrong enclosure radius. An independent interval code (CAPD) has not been run.

### 6.3 The last mile in Lean

`lean/Ouroboros/ThreeBody/EightCertificate.lean` (22 theorems) and `EightCertificateRunB.lean` (4 theorems; moved into the library at T035 from `work/visionary_T032_cert_reader.lean`, statements and proofs unchanged). The chain is

computed endpoints of run B $\ \xrightarrow{\texttt{certificate\_of\_runB}}\ $ `Certificate` (the printed table) $\ \xrightarrow{\texttt{Certificate.enclosure}}\ $ `Enclosure` (15 digits) $\ \xrightarrow{\texttt{tumbling\_order}}\ $ $\chi<b_l<0<b_s$ and the three signs of $\det\mathcal E_i$.

```lean
structure Certificate (bxx bxy byx byy χ : ℝ) : Prop where
  xx : |bxx - 1.4600127764692630555300545035170| ≤ 3e-32
  yy : |byy - (-3.9348515313551817621524487540837)| ≤ 5e-32
  xy : |bxy| ≤ 1.1e-32
  yx : |byx| ≤ 1.1e-32
  chi : |χ - (-14.36405130590127019112048363)| ≤ 8e-27

theorem Certificate.tumbling_order (h : Certificate bxx bxy byx byy χ) :
    ∃ bs bl : ℝ,
      (bxx - bs) * (byy - bs) - bxy * byx = 0 ∧ (bxx - bl) * (byy - bl) - bxy * byx = 0 ∧
      (χ < bl ∧ bl < 0 ∧ 0 < bs) ∧
      (bl - χ) * (bl - bs) < 0 ∧ 0 < (χ - bl) * (χ - bs) ∧ 0 < (bs - bl) * (bs - χ)
```

Also **[L]**: `only_long_axis_middle`, `long_axis_hyperbolic` ($\lambda>0$ with $\lambda^2=(b_s-b_l)(b_l-\chi)$: the rate per unit of $L^*$), `intermediate_period` (at equal angular momentum), `birth_long_value`, `birth_short_value`, `BirthLemma.birth_limit`, `certificate_nonempty` (the structure is satisfiable), `certificate_sharp` (the 30-digit string of the old JSON satisfies `Enclosure` and not `Certificate`). The numerals of `certificate_of_runB` occur verbatim in the exact JSON (script check, ARCHITECT T035); the VISIONARY compared `Certificate` with the T023 table digit for digit by script (T033 §1.1). Run A satisfies `Enclosure` but not `Certificate`. Axis names: `bxx` $=b^*_{\rm short}$, `byy` $=b^*_{\rm long}$.

**These files are about five real numbers. Nothing about differential equations is proved in them.** That the five numbers of an actual orbit satisfy the hypotheses is Theorem E, which is interval computation, not Lean.

### 6.4 Prior work (SCHOLAR T027 §3)

- Existence, local uniqueness and convexity of the eight by interval arithmetic: **Kapela–Zgliczyński 2003** (planar). Linear stability in the plane at $L=0$: **Kapela–Simó 2007** (their intervals for the two traces contain our $a$, $b$; half-widths $4.3\times10^{-6}$ against $4\times10^{-28}$); **Roberts 2007** by symmetry reduction (abstract only). KAM stability in the planar reduced problem, of the eight and of two rotating eights: **Kapela–Simó 2017**. Existence of P$_{12}$ from the eight to Lagrange: **Calleja et al. 2024** (computer-assisted, in a symmetric function space; no multiplier). So the rows $E$, $T^*$, $a$, $b$ re-prove known results with more digits.
- **Not found:** a rigorous enclosure of $\chi=d\theta/dL$, of $B$, of CFM's form $s$, or any rigorous statement on spatial stability near the eight. Calleja et al. 2024 (§5) list as future work a rigorous proof that there is no off-plane bifurcation from Hénon's family; B1 gives this for small $\theta$ only, and for the whole family it stays open. As far as we can find, $\chi^*$, $\kappa$, $B^*$, the signature, B1 and B2 are the first certified out-of-plane data of the eight.
- Whether this orbit is *the* Chenciner–Montgomery minimiser is the usual open uniqueness question; Theorem E is about the orbit with Simó's initial data.

---

## 7. Law 4: the syzygy clock

### 7.1 Statement, and what Lean proves

> **Theorem 4 (Tsygvintsev 2023, Thm 2.1). [L], complete.** Let $m_i>0$ and let $(q,v)$ be a collision-free solution of the planar three-body equations on the closed window $[a,a+T_1]$, with zero total momentum, zero angular momentum and energy $E<0$ at time $a$, where
> $$T_1=\sqrt2\,\pi\,\Sigma(m)\,|E|^{-3/2},\qquad\Sigma(m)=\sum_{i<j}\frac{(m_im_j)^{3/2}}{(m_i+m_j)^{1/2}} .$$
> Then the three bodies are collinear at some time of the window. For unit masses $T_1=3\pi|E|^{-3/2}$.

```lean
theorem syzygy_clock_explicit (hm : ∀ i, 0 < m i) {E : ℝ} (hE : E < 0)
    (hN : IsNewton m q v (Icc a (a + clockTime m E)))
    (hP : linMom m (v a) = 0) (hL : angMom m (q a) (v a) = 0) (hEn : energy m (q a) (v a) = E) :
    ∃ t ∈ Icc a (a + clockTime m E), area (q t) = 0
```

with `clockTime m E := √2 * π * clockConst m / (-E) ^ (3 / 2 : ℝ)`. The hypotheses are: positive masses; Newton's equations with two-sided derivatives at every time of the closed window (`IsNewton`, which includes that no two bodies coincide); the three integrals read at the initial time. Nothing about a family, nothing about periodicity. This is the one law of this paper that Lean proves from Newton's equations with no interface hypothesis. Files `Sturm.lean`, `Newton.lean`, `Clock.lean`; read line by line by the SKEPTIC (T020). `syzygy_clock_unit_masses` is the case $m=(1,1,1)$.

### 7.2 Proof (Tsygvintsev's route, as formalised; ARCHITECT T013, bricks CRAFTSMAN T012)

Suppose $\Delta\ne0$ on the window, say $\Delta>0$, and put $\delta=\sqrt\Delta$. From Newton's equations $\ddot\Delta=-Q\Delta+2\Delta_2$, with $Q=\sum_{i<j}(m_i+m_j)\,r_{ij}^{-3}$ and $\Delta_2$ the area of the velocity triangle (`Clock.lean`), so
$$\ddot\delta=-\Omega^2\delta,\qquad\Omega^2=\frac Q2+\frac{\dot\Delta^2-4\Delta\Delta_2}{4\Delta^2}.$$
- *Where $L=0$ is used:* $4\Delta\Delta_2\le\dot\Delta^2$ at zero angular momentum about the centre of mass (`four_area_mul_le_areaDot_sq`), hence $\Omega^2\ge Q/2$. For any angular momentum the inequality carries a term: $m_0m_1m_2M\,(4\Delta\Delta_2-\dot\Delta^2)\le(ML_c)^2$ (`disc_le_relAngMom_sq`, **[L]**).
- *Where the masses enter:* $Q\ge U^3/\Sigma^2$ (Tsygvintsev's Lemma 2.1).
- *Where $E<0$ is used:* $U=K-E\ge|E|$, by conservation of energy. This is the only step that is not tight on the Lagrange homothety, and all of the factor $\sqrt2$ of §7.4 sits here (SCHOLAR T010).
- *Sturm:* $\Omega^2\ge|E|^3/(2\Sigma^2)=(\pi/T_1)^2$ on a window of length $T_1$ forces a zero of $\delta$ (`Sturm.lean`), a contradiction.
- *Where $P=0$ is used:* to pass from the angular momentum to the angular momentum about the centre of mass. Conservation of $P$, $L$, $E$ along `IsNewton` solutions is proved in `Newton.lean`.

### 7.3 Consequences

- **Gap form. [L] (work file, not in the library).** A collision-free solution on $[a,b]$ with $P=0$, $L=0$, $E<0$ and no syzygy in the open interval $(a,b)$ has $b-a\le T_1$ (`syzygy_gap_le`, `work/skeptic_T020_gap.lean`; SKEPTIC T020, V-152; recompiled T035).
- **Count. [P], one line; not in Lean.** A periodic orbit with $L=0$ and $n_{\rm raw}$ syzygies per period has $T^*\le\sqrt2\pi\Sigma(m)\,n_{\rm raw}$ ($3\pi\,n_{\rm raw}$ for unit masses). Immediate from the gap form; not stated by Tsygvintsev.
- **The clock winds the index (VISIONARY T033 §3). [P] given (T2) and Theorem 4; one line; read by nobody else.** For a planar periodic orbit with $L=0$ and $\det B\ne0$: $n_{\rm raw}\ge\lfloor T^*/\sqrt2\pi\Sigma\rfloor$, hence $i_{\rm vert}=n_{\rm raw}-\operatorname{neg}B\ge T^*/(\sqrt2\pi\Sigma)-3$. It is weak by the same factor as the clock (I.B$_1$: bound 0, true value 14). Its content is structural: the vertical Morse index of a planar orbit grows at least linearly with $T^*$.
- **Why the clock needs $L=0$.** At $L\ne0$ the oscillator for $\Delta/\sqrt I$ acquires a forcing term proportional to $L$ (CRAFTSMAN T012, V-141: exact symbolic identity, the kinematic part `area_kinematic` **[L]** in a work file); Lagrange's relative equilibrium has no syzygy at all.

### 7.4 What is not proven

- **S\* (sharp constant; C-096) [C].** For equal masses the supremum of $|E|^{3/2}\times$(collision-free, syzygy-free time) at $L=0$ is conjectured to be $3\pi/\sqrt2=6.664324$, the lifetime of the Lagrange homothety, not attained. The proven window is $3\pi$, a factor $\sqrt2$ larger. Evidence (CRAFTSMAN T012): no counterexample in 300,955 free-fall orbits (maximum $6.664031$), $10^6$ random arcs, 48 ascents that all end on the Lagrange homothety, and the catalogues; a local exponent $(\sqrt{13}-1)/2$ measured as $1.303$. No proof. The route through the ARCHITECT's lemma (W) is closed: (W) is false (D-073).
- The count is not formalised.

### 7.5 Prior work (SCHOLAR T010, T018)

**Known, with the same constant:** Tsygvintsev, Nonlinearity 36 (2023) 6827–6838, Thm 2.1. The council first reported it as "not found" (SCHOLAR T006); the SCHOLAR corrected this at T010 after reading the paper in full. The oscillator for $\Delta/\sqrt I$ and the area equation: Fujiwara–Fukuda–Kameyama–Ozaki–Yamada 2004; Montgomery 2002 (one critical point between syzygies; equal-mass normalisation). No energy-only bound was found in Montgomery 2002/2006 or Moeckel–Montgomery–Venturelli. **Apparently new (not found):** the inequality with the angular-momentum term (`disc_le_relAngMom_sq`), which is one determinant away from Tsygvintsev's identity (2.34) and is not in his paper (SCHOLAR T018 §6); the count as a stated corollary; S\*. **Lean:** Mathlib has Sturm sequences of polynomials only; no Sturm comparison for differential equations and no prior formalisation of the clock was found.

---

## 8. Supporting laws and data

### 8.1 The square law (CRAFTSMAN T017; exception clause SKEPTIC T020)

> If a periodic orbit has a forward symmetry of order $d$ (a symmetry with a time shift $T/d$ and no time reversal), then $P_{\rm red}=Q^d$ and each stability index is $a=2T_d(\alpha/2)$ for an index $\alpha$ of $Q$ ($T_d$ the Chebyshev polynomial). For $d=2$: $a=\alpha^2-2\ge-2$ when $\alpha$ is real. So an orbit with a half-period forward symmetry has no simple real index below $-2$: it cannot lose stability by period doubling through a simple index. A real index below $-2$ occurs only as a double index (a quadruplet of $Q$ on the imaginary axis).

**Status.** The algebra is **[L]** in work files (`work/craftsman_T013_index.lean`: `square_index`, `square_index_ge`, `cube_index`, `cube_index_eq_neg_two`; `work/skeptic_T020_square_exception.lean`: `square_index_lt_neg_two`, `square_index_not_inverse_hyperbolic`, `square_index_imaginary`; V-150, V-153). The reduction $P_{\rm red}=Q^d$ is a standard argument, not formalised. **[N]**: among the resolved Li–Liao orbits, a real index below $-2$ occurs in 0 of 584 real indices in class I ($d=2$; minimum $-1.9998$) and in 115 of 412 in class II. **Prior work: known mechanism** (Swift–Wiesenfeld 1984, abstract read; Roberts 2007 factors the eight's monodromy through its symmetries). Its use as a selection rule over a catalogue was not found; we claim it as an observation that explains part of the difference between the classes (§9.9), not as a theorem.

### 8.2 Floors for the scale-free period (CRAFTSMAN T002; ARCHITECT T003; VISIONARY T004; INTUITIONIST T005)

> **Antiparallel floor (CRAFTSMAN T002, Law C).** Let $q$ be a collision-free periodic solution with $E<0$. If the relative vector $r_{ij}$ takes two antiparallel directions during the period (in particular if it winds), then $T^*>\frac{\pi}{\sqrt2}(m_im_j)^{3/2}(m_i+m_j)^{-1/2}$. If all three pairs do, $T^*\ge T^*_{\rm Lag}=\frac{\pi}{\sqrt{2M}}\big(\sum_{i<j}m_im_j\big)^{3/2}$ ($=3\pi/\sqrt2=6.664$ for unit masses).
>
> **Floor ladder (VISIONARY T004; C-094).** For a relative periodic solution with rotation $\theta$: $T^*\ge\frac{d(\theta)}{2\pi}\frac{\pi}{\sqrt2}\big(\sum_{\rm tied}m_im_j\big)^{3/2}M^{-1/2}$, a pair being tied if $r_{ij}$ has zero time mean ($d=2\pi$) or if $\theta\notin2\pi\mathbb Z$ ($d=\operatorname{dist}(\theta,2\pi\mathbb Z)$). So every choreography and every orbit with $q(t+T/2)=-q(t)$ has $T^*\ge T^*_{\rm Lag}$.

Proofs: the pair identity for $K+U$, a Wirtinger inequality (after the Levi-Civita substitution for the antiparallel form) and the virial identity. **Status: [P], never audited as a whole.** The antiparallel step was re-derived by the SKEPTIC (T011: "it holds", constant recomputed) and by the ARCHITECT (T009). On Moore's eight every $r_{ij}$ has winding number $0$ but its direction sweeps $1.1563\,\pi$, so the antiparallel form applies where the winding form does not. **A universal Lagrange floor is false:** Schubart's collinear orbit has $T^*=4.9831$ (**[N]**). **Prior work:** known in action form (Chenciner–Desolneux 1998; Venturelli 2001; Zhang–Zhou 2001; K.-C. Chen 2003; the Keplerian estimate of Chen–Lin and Gordon); the period form is one line from the virial identity. The antiparallel hypothesis with the full Gordon constant was **not found** ("apparently new", SCHOLAR T010, with the limits of that search). No Lean.

### 8.3 Relative equilibria (ARCHITECT T003)

Classical, recorded as the rigid end of the picture: for all masses there are five relative equilibria (three collinear, two equilateral); the circular Lagrange solution has $T^*=T^*_{\rm Lag}$, the floor of §8.2; it is linearly stable iff $27\sum_{i<j}m_im_j<M^2$ (Gascheau; Routh). **Known.** In Lean only the quartic criterion (`routh_quartic`, `work/architect_T003_seeds.lean`: $x^2+Wx+\frac{27}4\beta W^2=0$ has two distinct negative roots iff $27\beta<1$); the characteristic polynomial was checked numerically (`work/architect_T003_routh.py`), not derived in Lean. The one orbit that Lean knows to be a solution of `IsNewton` is of this kind: the collinear circular Euler solution of `Witness.lean` (§12).

### 8.4 The eight's neighbourhood: fold law, stability window, rotating family

- **Fold (area) law and D-023 (SKEPTIC T011; V-138). [P] for the law (Corollary 1.6), [N] for the numbers.** Moore's eight and the orbit D-023 (session I's counterexample to its conjecture E8; Simó's H; satellite no. 2 of the Sofia list, $T^*=9.23768275085$; hyperbolic, $a=2.00838774$) are two points of **one** family in the mass $m_3$ ($m_1=m_2=1$, $L=0$, $\theta=0$), joined through a fold at $m_3=1+4.0301\times10^{-5}$. By the first law
$$\ln T^*_{\rm D023}-\ln T^*_{\rm Moore}=\int_{\rm Moore}^{\rm D023}\sigma_3\,d\ln m_3=1.623921\times10^{-7},$$
the area between the two branches of $\sigma_3(\ln m_3)$; to leading order $\frac23\ln(m_{\rm fold})|\Delta\sigma_3|=1.623927\times10^{-7}$. That a fold joins the eight to Simó's H is known (Galán et al. 2002, as quoted by others; the text was not obtained); the value, the identification with D-023 and the area law are ours. D-023 has planar Morse index 3 by two methods, one without the monodromy (V-176), as K6 predicts.
- **Stability window on the isosceles line (CRAFTSMAN T017; V-148). [N].** With $m_1=m_2=1$, $\theta=0$, the eight is elliptic–elliptic exactly for $1-1.208903\times10^{-4}<m_3<1+4.030058\times10^{-5}$. The upper edge is the fold; the lower edge is a symmetry-breaking pitchfork with no fold, whose branches pass $m_3=1$ at D-023. The edge ratio in $\ln m_3$ is $2.99996$. Simó's printed values of 2001 give $-1.2057\times10^{-4}$ and $+4.00\times10^{-5}$ in the same coordinate (agreement $0.3\%$ and $0.7\%$ at his printed precision; ratio $3.01$): **the window and its shape are known (Simó 2001, §5)**; our digits are better.
- **Hénon's rotating eights (CRAFTSMAN T017; V-147). [N], 91 orbits.** $\theta$ and $L^*$ are monotone on $\theta\in[0,5.23]$; the planar indices are elliptic–elliptic until one period doubling at $\theta_{pd}=4.70199372$ ($\theta/2\pi=0.748346$, $L^*=-0.50785891$); no multiplier $+1$ anywhere (consistent with K1: no extremum of $L^*$); vertically stable on the whole computed family, with $\phi_v/\theta\in[0.8943,0.8974]$. The period doubling is Kapela–Simó's $M_{pd}\approx0.4467$ in their units (identified, SCHOLAR T018). The family continues to collision orbits (Hénon; Kapela–Simó). Wulff–Schilder 2009 report, beyond a close approach, three more period doublings and a turning point in the momentum; whether that branch is the continuation of this one was not checked (§16).

---

## 9. Observations and conjectures

Each item has its evidence and its notebook number. None is a theorem. Session I (`council/sessions/20261210-three-body/writeup.md`) left Newton with conjectures only; where an item touches one of them we say so.

**9.1 Law U: Simó's triangle as an elliptic umbilic (VISIONARY T004, T014; C-099). [N] and conditional.** *Simó's triangle (2001, §5) is the deltoid section of an elliptic umbilic at (force exponent $\alpha^*$, equal masses), and the first law makes the shares its state variables.* In the share coordinates $w$ (deviations of the $\sigma_k$ from $\frac56$) and logarithmic mass coordinates $\zeta$, the eight-type orbits near Moore's eight are claimed to be a graph $\zeta=-\nabla\Phi(w)$ with $\ln(T^*/T^*_8)=\Phi+w\cdot\zeta$ and $\Phi=\frac{3A}4|w|^2+\frac B4\operatorname{Re}w^3+O(|w|^4)$; then: four eights for masses inside a three-cusped curve and two outside; an extra multiplier $+1$ iff $\det\operatorname{Hess}\Phi=0$; the curve is a deltoid of size $\varepsilon_f=3A^2/4B$ with cusp-to-inradius ratio $3$; $\varepsilon_f\propto(\alpha-\alpha^*)^2$.
- *Evidence* (`work/visionary_T014_*.py`): 432 orbits on $|w|\le0.009$; $A=0.0179169$, $B=6.02031$; fold $4.029977\times10^{-5}$ (the SKEPTIC's independent value agrees to 7 digits), cusps $1.20898\times10^{-4}$, ratio $2.99996$; $\operatorname{sign}(2-t_1)=\operatorname{sign}\det\operatorname{Hess}\Phi$ at 432 of 432 points; four more exponents give $\alpha^*=0.996562$.
- *What is rigorous:* only the polynomial core, **[L]** in a work file (`work/visionary_T014_umbilic_core.lean`: `jacobian_det`, `caustic_is_deltoid`, `symmetric_eight_iff`, `asymmetric_eight_iff`, `simo_excess`, `simo_hessian_ratio`; V-143). The potential, the symmetry and the stability sign are proven on paper *given* a certificate that the share-parametrised system is regular on the disc, which does not exist.
- *A gap (SKEPTIC T020; D-077):* the count "4 inside, 2 outside" is established by the degree argument only for $|\zeta|<1.156\times10^{-4}$, which is less than the cusp radius; within 4% of the cusps it is not established. The grid was not enlarged.
- *Prior work:* **partially known.** The triangle, its fold sides and pitchfork vertices, the count 4/2 and its size are Simó's (2001). $\alpha^*=0.996562$ is Muñoz-Almaraz–Galán–Freire–Vanderbauwhede's number to six digits. The $D_3$ cubic germ in the exponent and the index sum rule are Fukuda–Fujiwara–Ozaki's (2018–2020). Not found: masses and exponent in one unfolding, the Legendre chart with $\Phi$, the exact ratio 3, the $(\alpha-\alpha^*)^2$ law, stability as definiteness of the share response.
- *One correction that came from a kill test (T023 §5):* the mass block of $\operatorname{Hess}\ln T^*$ is $-(\operatorname{Hess}\Phi)^{-1}$, not $\operatorname{Hess}\Phi$.

**9.2 S\*, the sharp syzygy clock (C-096).** §7.4.

**9.3 The satellite period law (CRAFTSMAN T002, T012; C-097).** For satellites of the eight resonant with its second mode, $e:=T^*/(kT^*_8)-1=-(C/d_{22})\,y^2$ with $y=p/k-\nu_2$, $C=\pi|h|^{1/2}/(2T^*_8)$ and $d$ Kapela–Simó's twist matrix: no free parameter. Evidence: $e/y^2=-2.273,\,-2.362,\,-2.381$ at $k=37,47,104$ against the predicted range $-2.358$ to $-2.387$; on the first mode the fitted coefficient $0.005138$ against $C/|d_{11}|=0.005141$. Three clean points only; $d_{22}$ was transcribed from a damaged text. Since $d$ is indefinite the eight is a saddle of the mean scaled period on its island. The existence side (Birkhoff–Lewis from Kapela–Simó 2017) gives periodic orbits of the reduced system; in the plane they are relative periodic unless a symmetry or a rational phase closes them. Not found in print.

**9.4 The raw ceiling (session I, E8′(c); C-098).** $T^*/n_{\rm raw}\le T^*_8/6=1.539614$ for periodic orbits with $L=0$. It survives on 70 periodic free-fall solutions (maximum $1.525920$) and on the catalogues (maximum: the eight). The margin is 0.9%, and orbits lingering near the Lagrange homothety were excluded by the search filter. Against it the proven bound is $3\pi=9.42$ per syzygy (§7.3), a factor 6 weaker.

**9.5 H1: $\operatorname{tr}B<0$ (HERETIC T016; C-102).** For every collision-free periodic orbit with $L=0$: $\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2<0$ with $y=\Delta/\sqrt I$ the clock's own variable; equivalently $i_{\rm vert}\le n_{\rm raw}-1$. Evidence: 203 of 203 Li–Liao orbits closing to $10^{-6}$; $\operatorname{neg}B$ is never $0$ on 695 orbits. No proof. It is the one statement that would join the clock to the tumbling tensor with an equality.

**9.6 The iterate index of the eight (CRAFTSMAN T021; C-108).** $\operatorname{ind}(8^k)=4k+2\lfloor k\alpha_1\rfloor+2\lfloor k\alpha_2\rfloor$ with Kapela–Simó's signed rotation numbers $\alpha_1=-0.008422725$, $\alpha_2=+0.298092529$. Checked at 40 values of $k$, including the predicted anomalies at $k=119$ and $238$. The mechanism is a known theorem (Bott–Long iteration, *recalled* by the SCHOLAR); the instance was not found. Not derived.

**9.7 R\*: what happens when (H2) fails by symmetry (SKEPTIC T030; C-116). Believed.** For a $J=0$ periodic orbit with a rotation symmetry of order $\ge3$ the in-plane families are the Birkhoff points of a resonant circle: generically two families up to symmetry, one tumbling-elliptic and one tumbling-hyperbolic, with exponents of higher order in $\varepsilon$ (the SKEPTIC's $O(\varepsilon^2)$; the HERETIC's heuristic refinement by the parity of $k$, T034). Consistent with complement (L). No test: no such orbit is in the catalogues we have.

**9.8 The gyrostat law (VISIONARY T033, C-120; with C-117, C-119, C-121). Conjecture, leading order.** For masses near a triple with (H0)–(H2), at fixed energy, the relative periodic orbits near $\gamma_0$ with $|J^*|=L$ are the critical points on the sphere $|\mu|=L$ of
$$\mathcal G_m(\mu)=2T^*_\delta-\tfrac12(\mu-\delta e_3)\cdot\mathfrak B^*(\mu-\delta e_3),$$
with $\delta$ the angular momentum of the periodic member: the return map is one step of a Zhukovsky–Volterra gyrostat whose rotor is the orbit's own shape cycle. A symmetry that reverses $L$ kills the rotor and leaves Euler's top (Theorem T). Consequences: (i) the vertical determinant of the planar family as a whole curve; (ii) 1, 2 or 3 families through a level according to the position of $L$ against the $|L_i|$; (iii) on spatial branch $i$, $J_3=L_i$ and $\theta=b_iL^*$ (SCHOLAR); (iv) if $\chi$ is the middle principal value, a mass asymmetry opens a window of vertical stability between $L_1$ and $L_2$ on a family that at equal masses is born unstable. Evidence: (i) on one orbit at two small asymmetries (§5.8). **(ii), (iii), (iv) are untested.** The SCHOLAR found the same quadratic-plus-linear function independently as the symmetric line of Montaldi's universal family (2014, equilibria). The gyrostat is an analogy for a map on the sphere; the true return map is not the time-one map of a flow.

**9.9 Where stability lives (CRAFTSMAN T017, T021; SKEPTIC T026; C-103, C-104, C-105).** Among the 503 resolved of 695 Li–Liao equal-mass orbits, robust linear stability is concentrated in the classes with a half-period forward symmetry: class I has 26 stable of 295, class II has 3 of 208; among well-separated resolved orbits 7 of 38 against 0 of 56. **As a law this is false** (D-079): II.C$_{142}$, II.C$_{150}$, II.C$_{164}$ are linearly stable (indices converged under step halving; one integrator family). The square law explains part of the difference. The catalogue's search bias is not tested. Unexplained: class-I orbits passing near a collision have one index within $10^{-3}$ of $+2$ (94 of 105; C-104); the proposed mechanisms failed (D-076, D-078).

**9.10 Index laws (SCHOLAR T018, T027; SKEPTIC T026; C-106, C-112, C-113).** *Proposition S* (integer Hill parity, $\operatorname{ind}h^\perp=\operatorname{ind}h+\operatorname{ind}b$ under Bolotin–Treschev's hypotheses): two lines from their Theorem 6.3, which was read and not audited; **[N]** 18 of 18 with a non-empty reduced system (V-165). Its extension through instants where the symmetry fields become dependent (S1) is proven only when the reduced system is empty (§5.6) and is open in general (C-112). The prediction "the eight has reduced index 4" was not computed. *Proposition M* (the Morse form of the tumbling law): its integers are §5.6, line 4.

**9.11 K5.** That a stable well-separated hierarchical orbit has even index (§4.4) is exact for the decoupled model and *believed* nearby; one family tested.

---

## 10. What this paper does not claim

1. **Not: "the tumbling law is proven in Lean", nor "Law K is proven in Lean".** Their algebra and kinematics are; the link to the flow is paper (§12.3).
2. **Not: any Lean statement about a non-rigid orbit.** The only solutions of `IsNewton` exhibited in Lean are rigid rotations of the collinear Euler configuration (`Witness.lean`).
3. **Not: that the Newtonian flow is $C^1$ in the initial point, in Lean.** It is used on paper in every family law.
4. **Not: a formally verified certificate.** Theorem E is interval arithmetic with audited, tested, unverified code; Arb and Python are trusted.
5. **Not: the first law at fixed masses, the clock, or the parity in Law K as discoveries.** They are Hénon's (1977), Tsygvintsev's (2023), and Bolotin–Treschev's and Davletshin's (2010, 2013) in substance.
6. **Not: "new".** We write "not found", with the searches named by the SCHOLAR (T010 §7, T018 §7, T027, T032 §5). Several sources were not obtained: Wulff 2003; Duistermaat 1976; the body of Hénon 1977; Galán et al. 2002; Montaldi's 1997 note; Hu–Sun 2009; Maddocks 1987 and Katz 1978 beyond abstracts.
7. **Not: the tumbling law for generic triples of different masses.** It holds on a symmetric slice (§5.8); outside it we have a conjecture (§9.8).
8. **Not: nonlinear stability.** "Stable" means linearly stable, for the tumbling law in the reduced sense at fixed energy and $|J|$; no KAM statement is made in space. $\varepsilon_0$ and $\theta_0$ are not quantified.
9. **Not: "intermediate period is unstable" without "at equal angular momentum".**
10. **Not: Law K (ii) without its citation.** It is proven modulo the classical Morse index theorem, whose statement was read (Duistermaat's 1974 exposé; Hu–Wu–Yang (1.7)) and whose proof was read by nobody here; Theorem P is stated for smooth coefficients.
11. **Not: the "first Lean formalisation in the $N$-body problem".** Lean work on central configurations exists (2026 preprints). The accurate claim is: *the first Lean theorems about solutions of the three-body equations that we could find*, and a web search cannot see private repositories.
12. **Not: that the eight is the minimiser of anything.** It has Morse index 2 in the periodic loop space, and Theorem E is about the orbit with Simó's initial data.
13. **Not: Law U as a law.** It is numerical and conditional (§9.1).

---

## 11. What failed, and what was corrected

**Dead ends recorded in the notebook.**

| | claim | why it fails |
|---|---|---|
| D-073 | Lemma (W) (ARCHITECT T009), a route to S\* by a trial function frozen to the Lagrange homothety | false: on the Euler homothetic solution the integral is $10.4738<13.3286$ (CRAFTSMAN T012) |
| D-074 | the lower-$T^*$ member of a resonance doublet is the stable one; the eight is a strict local maximum of the mean scaled period on its island (ARCHITECT T003) | false on the cleaned Sofia data (8 against 12 doublets); the twist form is indefinite, the eight is a saddle |
| D-075 | a multiplier reaches $+1$ exactly where $\kappa=dL^*/d\theta$ vanishes, and $\operatorname{sign}\Delta=-\operatorname{sign}\kappa$ (CRAFTSMAN T002) | false: $\kappa$ stays $-0.0696$ across the fold and the pitchfork of the eight's mass family; orbits with $\kappa>0$ are elliptic. The Hill factor was missing: this is what Law K repairs |
| D-076 | marginal class-I orbits are near-rectilinear | false: far from collinear |
| D-077 | Law U's count within 4% of the cusps | gap in the degree argument (§9.1) |
| D-078 | a mechanism for the marginal class-I orbits through small pair angular momentum | false: pairs exchange partners |
| D-079 | "class II $\Rightarrow$ linearly unstable" | false: three stable class-II orbits |
| D-080 | stable class-II orbits are composites in the island of a stable class-I orbit (SKEPTIC) | refuted by its author: the period coincidences are the linear period law |

**Statements withdrawn or corrected during the session.**

- *"The syzygy clock was not found in print"* (SCHOLAR T006): wrong; it is Tsygvintsev's theorem with the same constant (SCHOLAR T010, their own correction).
- *"A stable minimiser must counter-rotate"* (INTUITIONIST T015): the eight is not a minimiser in the periodic loop space (index 2; SCHOLAR T018). The law uses the parity only: "stable of even index".
- *"835 of 835 catalogue orbits confirm the parity"* (CRAFTSMAN T021): the parity of an index computed from the linearised flow is a function of the monodromy, so that count tests the tangent law and the code, not Theorem P (SKEPTIC T026; accepted by the CRAFTSMAN). The same holds for "23 of 23" in space.
- *A function $T^*(\Theta)$ on $\mathbb R^3$ of rotation vectors* (ARCHITECT T019): relative periodic orbits exist only on three lines (HERETIC T025). What exists off shell is the reduced action $F$, *believed* (§5.6).
- *"The middle axis is the family of intermediate period"*: true at equal angular momentum only (INTUITIONIST T029, SCHOLAR T027).
- *Three Lean theorems presented as steps of the stability proof* (`birth_trace`, `middle_axis_unstable`, `extreme_axis_stable`): they are models of the leading-order block (SKEPTIC T030); the T034 form of Step 8 does not cite them.
- *`tiltMom_const` as "one constant through the syzygies"*: it holds only between syzygies; the SKEPTIC's `vertAngMom_const` closed this (T030).
- *The certificate JSON* was rounded to nearest (§6.2); found by its author at T033 and replaced.
- *Theorem B2 "conditional on CFM"*: withdrawn (T033); it follows from Theorem T.
- *The name "Conjecture U"* of the SCHOLAR (C-119) collides with Law U (C-099); the VISIONARY's name "gyrostat law" is used here.
- *Early vertical index counts* by Fourier–Galerkin were off by one on two orbits (HERETIC T016, own correction).
- *An explicit clock constant from the $\Delta/\sqrt I$ route* (ARCHITECT T009) is weaker than Tsygvintsev's for unequal masses; the Lean proof follows his route.

---

## 12. What Lean verified

All files are in `lean/Ouroboros/ThreeBody/`, Lean 4 with Mathlib. **Ten files of this session, 5,439 lines, 277 theorems, no `sorry`; `lake build`: "Build completed successfully (18376 jobs)" (T035).** Every theorem constant of the library, including the automatically generated ones and the eight files of session I in the same directory, depends only on `propext`, `Classical.choice`, `Quot.sound` (checked at T035 by a metaprogram over the environment: 984 theorem constants, no other axiom, V-183; members had checked subsets with `tools/leancheck.py --axioms` before). "Theorems" are counted as top-level `theorem`/`lemma` declarations.

A Lean theorem proves its statement and nothing more. For each file we say what the statements are about, what they assume, and who besides the author read them.

### 12.1 File by file

| file (lines, theorems) | headline theorems | about | hypotheses that carry the weight | second reader |
|---|---|---|---|---|
| `Sturm.lean` (110, 2) | `sturm_window` | one real function: $y''=-\Omega^2y$ on $[a,a+\pi/\omega]$ with $\omega^2\le\Omega^2$ has a zero there | two-sided derivatives on the closed window | SKEPTIC T020, line by line |
| `Newton.lean` (299, 20) | definitions `accel`, `IsNewton`, `linMom`, `angMom`, `energy`, `area`, `inertia`; `linMom_const`, `angMom_const`, `energy_const`, `lagrange_jacobi`, `area_hasDerivAt`, `areaDot_hasDerivAt` | **solutions of the planar three-body equations** | `IsNewton m q v J`: no two bodies coincide, $\dot q=v$, $\dot v=$ Newtonian acceleration at every time of $J$ | SKEPTIC T020, line by line |
| `Clock.lean` (400, 19) | `syzygy_clock_explicit`, `syzygy_clock_unit_masses`, `disc_le_relAngMom_sq`, `four_area_mul_le_areaDot_sq`, `potential_cube_le`, `sqrt_area_oscillator` | **solutions of Newton's equations**: Law 4, complete | positive masses; `IsNewton` on the closed window; $P=0$, $L=0$, $E<0$ at the initial time | SKEPTIC T020, line by line |
| `FirstLaw.lean` (579, 23) | `virial_integral`, `scaling_noether`, `first_law_unscaled`, `first_law`, `kepler_third`, `stationary_of_angMom_zero`, `henon_jacobian` | an abstract natural mechanical system on a real inner product space with a potential homogeneous of degree $-\alpha$ and a one-parameter group of isometries (INTUITIONIST) | a relative periodic family with its Jacobi fields: the regularity of the family is assumed | SKEPTIC T020, line by line |
| `Bridge.lean` (877, 52) | `isSolution_of_isNewton`, `energy_neg_of_relPeriodic`, `virial_of_relPeriodic`, `NewtonFamily.first_law`, `NewtonFamily.kepler_third`, `stationary_of_angMom_zero`, `NewtonMassFamily.first_law`, `five_halves`, `sum_integral_shareEnergy` | **solutions of Newton's equations**: Law 1 for the three-body problem, fixed and varying masses | the structures `NewtonFamily`, `NewtonMassFamily` of §3.3: each member solves `IsNewton` on $\mathbb R$; the variation fields exist and satisfy the linearised equation; the period, angle, masses are differentiable. **Nothing proves that such a family exists** through a given orbit | SKEPTIC T020: definitions and main statements; non-vacuity T026 (`Witness.lean`). Proofs not read by a second member |
| `LawK.lean` (1327, 64) | Hill parity algebra: `hillS_symm`, `det_gram_hillFrame_sign`; frames: `AdaptedFrame.det_hillMatrix_indep`, `AdaptedFrame.det_betaGram`, `henon_relation`; Law K (i): `lawK`, `lawK_scaling`, `multiplier_one_iff`; Part 3b: `AdaptedFrame.lemmaT`, `AdaptedFrame.hill_det_tumbling`, `lawK_tangent`, `lawK_tangent_scaled`, `lawK_arrow`, `lawK_turning_points`; `lawK_hypotheses_consistent` | **linear algebra** over a module with an alternating form, and real functions of one variable | a map $M$ preserving the form and fixing an isotropic frame; the interface hypotheses `hz`, `hE'`, `hL'`, `hZ`, `he`, `hL` (§4.2), **assumed** | statements of the T022 part: INTUITIONIST T024; Part 3b: VISIONARY T033 (11 theorems, re-derived by hand, tested in an independent numerical model) and INTUITIONIST T029 (`lemmaT`, `lawK_tangent_scaled`) |
| `Tumbling.lean` (1018, 51) | kinds A–D of §5.7 | kind A: **solutions of Newton's equations** (pointwise and conservation statements for the vertical variational equation of a planar solution); B: kinematics at one state; C, D: linear algebra and real numbers | A: the vertical solution is a hypothesis; C: the hypotheses are the properties of a monodromy (symplectic, fixing $S$), **assumed** | SKEPTIC T030 (16 theorems); INTUITIONIST T029 (ten checked, seven statements read). The HERETIC's eight additions of T034: none |
| `EightCertificate.lean` (430, 22) | `Certificate`, `Enclosure`, `Certificate.enclosure`, `Enclosure.exists_eigen`, `tumbling_order`, `only_long_axis_middle`, `long_axis_hyperbolic`, `intermediate_period`, `birth_long_value`, `birth_short_value`, `BirthLemma.birth_limit` | **five real numbers**, and $2\times2$ matrices | the inequalities of `Certificate` | VISIONARY T033 (18 theorems; numerals compared by script) |
| `EightCertificateRunB.lean` (90, 4) | `certificate_of_runB`, `runB_tumbling_order`, `certificate_nonempty`, `certificate_sharp` | real numbers | the exact endpoints of run B as hypotheses | author VISIONARY; numerals checked against the JSON by the ARCHITECT (T035). Statements not read by a third member |
| `Witness.lean` (309, 20) | `isNewton_E`, `newtonFamily_E`, `first_law_E`, `isNewton_M`, `newtonMassFamily_M`, `first_law_M` | **one explicit solution of Newton's equations**: the collinear circular Euler solution with masses $\frac45$, and two families built from it (one along the same rigid orbit with $\tau=\theta=1+s$, one in which all masses change) | none: these are closed statements | author SKEPTIC (T026); copied into the library by the ARCHITECT (T028) |

`Ouroboros/ThreeBody.lean` imports the ten files (and session I's). The definitions on which everything rests, `accel` and `IsNewton`, are printed in §2.4.

### 12.2 Lean in work files (compiled, not in the library)

All recompiled at T035 with `tools/leancheck.py` (no errors, no `sorry`; axioms not re-checked this turn):

| file | content | used in |
|---|---|---|
| `work/skeptic_T020_gap.lean` | `syzygy_gap_le`, `syzygy_gap_le_unit`, `IsNewton.mono` | §7.3 |
| `work/skeptic_T020_square_exception.lean`, `work/craftsman_T013_index.lean` | square law algebra | §8.1 |
| `work/intuitionist_T027_joint.lean` | `hill_product`, `tumbling_sign_of_indices`, `tumbling_neg_iff_curv`, `tumbling_factor_curv`, `one_saddle_axis`, `lefschetz_axes` (real algebra) | §5.3, §5.5, §5.6 |
| `work/visionary_T014_umbilic_core.lean` | polynomial core of Law U | §9.1 |
| `work/architect_T003_seeds.lean` | `routh_quartic`, `kepler_density`, `first_law_scaled` | §8.3 |
| `work/skeptic_T027_wronskian.lean`, `work/craftsman_T012_clock_core.lean`, `work/intuitionist_T002_firstlaw_core.lean`, `work/heretic_T016_tumbling_core.lean` | earlier forms of results now in the library | history |

Moving the first four groups into the library is bookkeeping that was not done (§16).

### 12.3 Between Lean and the flow: the missing bridge

**Said plainly:**

1. **No Lean theorem in this library proves that the Newtonian flow is $C^1$ in the initial point** (nor that it exists as a flow: solutions are functions satisfying `IsNewton`, given as hypotheses). Consequently Lean does not know that a monodromy matrix exists, that it is symplectic, that families of relative periodic orbits have tangents, or that Noether's identities $\omega(X_a,\cdot)=dJ_a$ hold for it.
2. **No Lean theorem here is applied to a non-rigid orbit.** The only solutions of `IsNewton` constructed in Lean are the rigid rotations of `Witness.lean`. For Laws 2 and 3 there is not even that: no Lean witness of `lawK_tangent_scaled` or `hill_det_tumbling` has $C/S\ne0$ (the consistency theorem of `LawK.lean` uses $\iota=\emptyset$); non-vacuity there rests on numerical models (VISIONARY T033 §2).
3. **The three-body problem in space is not defined in the library.** `vertAccel` is a definition, tied to the spatial force only by `vertAccel_hasDerivAt` (the derivative of the vertical force at height $0$); that the in-plane force is unchanged to first order is a comment, not a theorem.

What each law needs from the unformalised side:

| law | Lean gives | paper supplies |
|---|---|---|
| 1 | the law, for any family satisfying the structure of §3.3 | that a given family of orbits is such a structure: the flow is $C^1$, so the variation fields exist and solve the linearised equation |
| 2 (i) | Lemma T and the tangent law as algebra | that $\hat M=R_{-\theta}D\Phi_\tau$ exists, is symplectic and fixes $X_H$, $X_J$; the six interface identities (INTUITIONIST T029 §3.1, one paragraph); continuity of $g$ along a curve |
| 2 (ii) | the parity algebra | the rotating-frame reduction; the Morse index theorem (cited); the regularisation step |
| 3 | kinematics of tilts on `IsNewton`; the Euler-map and Schur algebra; the reciprocal-pair dichotomy | everything that mentions a periodic orbit: Steps 2 (complex analysis), 4 (slice, implicit function theorem), 6 (compactness), 7, 8 (reduction, continuity of the spectrum); the existence and uniqueness of $Y_b$ |
| E | the order of the eigenvalues from the enclosures | the enclosures: interval computation |
| 4 | everything | nothing |

The same fact is missing in Laws 1, 2 and 3: **the flow of Newton's equations is continuously differentiable in the initial point on the collision-free set.** Mathlib has the Picard–Lindelöf theorem and Gronwall's inequality; the implicit function theorem is in Mathlib too. The HERETIC's judgement, which this paper adopts: the next Lean target is that one bridge, not more algebra (T034 §6).

**On "first".** No prior formalisation was found of the syzygy clock, of Hénon's relation or the virial theorem for three bodies, of Hill-type reduction algebra, or of anything on tilts (SCHOLAR T027 §4). Lean work on central configurations exists, and a Lean 4 project proves Kepler's laws for one body. The accurate sentence is: these are the first Lean theorems about solutions of the three-body equations that we could find.

---

## 13. Checks, with script paths

All paths are under `council/sessions/20261211-three-body-ii/work/`; each script has its output next to it (`.out`, `.json` or `.jsonl`). "[N]" throughout: floating point or multiprecision, not interval arithmetic, unless stated.

| claim | check | script | result |
|---|---|---|---|
| Law 1, fixed masses | rotating eights; hierarchical families, both signs of $L$; through a fold and an $L^*$ turning point; exponents $\alpha\ne1$ | `architect_T003_firstlaw.py`; `skeptic_T011_hier_firstlaw.py`, `skeptic_T011_turning.py`, `skeptic_T011_alpha_rosette.py` | 9 digits; ratio$-1\le2\times10^{-10}$ |
| Law 1, masses | eight's mass family; Maxwell relations; Lagrange solutions symbolically | `skeptic_T011_eight_massfold.py`, `skeptic_T011_maxwell.py`, `architect_T019_lagrange_share_check.py` | $5\times10^{-12}$; $\le9\times10^{-12}$; residual 0 |
| Hénon's relation $=$ Law 1 | SymPy | `scholar_T010_henon_check.py` | identity |
| Lemma T, tangent law (algebra) | random symplectic models; independent model from the Lean text | `architect_T022_lemmaA_check.py`, `architect_T028_lemmaT_check.py`, `visionary_T032_lawK_reader.py` | $7\times10^{-11}$ on 12 systems |
| Law K (i) on orbits | closed form on rotating eights; through a turning point | `intuitionist_T022_hill_gyro.py`, `intuitionist_T022_hill_gyro2.py` | ratio $1.000000$ on 10 orbits (V-160) |
| Law K sign form | 835 gated catalogue orbits (tests (i) and the code, not Theorem P) | `craftsman_T018_morse.py`, `craftsman_T018_morse_census.py`, `craftsman_T018_bias.py` | 835 of 835 (V-155) |
| Parity lemma; Proposition S | factorisation and sign; integer form with a reduced system | `craftsman_T018_hill.py`, `skeptic_T020_linalg.py`, `skeptic_T022_parity.py`, `intuitionist_T022_beta_sign.py`, `intuitionist_T022_twisted_index.py`; `skeptic_T022_propS_forced.py` | 173 of 173; 18 of 18 (V-165) |
| K1 at $\theta$-folds; three events on one family | continuation of two planar families | `craftsman_T027_thetafold.py`, `craftsman_T027_thetafold_analysis.py` | 2 of 2 (V-177) |
| K6: D-023 has index 3 | index theorem; Hessian without monodromy | `craftsman_T027_d023_index.py`, `craftsman_T027_sturm.py` | 3; eight 2 (V-176) |
| parity table for the junction | signs from Theorem E's numbers | `architect_T028_parity_table.py` | consistent with 7, 8, 9 |
| Tumbling law, census | 187 parents, 559 families in 3D | `craftsman_T027_tumble.py`, `craftsman_T027_tumble_census.py` | no counterexample (V-174) |
| return map on the sphere | 300 points, two orbits | `craftsman_T027_sphere.py` | Euler map; no fourth family |
| $B$: contour $=$ monodromy | 55 orbits; the eight | `craftsman_T027_contour.py`, `heretic_T022_contour.py` | median $8\times10^{-8}$; $7\times10^{-12}$ |
| tumbling tensor scans | 695 Li–Liao orbits; (T2) | `heretic_T016_tumbling_scan.py`, `heretic_T016_eight_tensor.py`, `heretic_T016_census.py` | (T2) 694 of 695 |
| Steps 4–8 on another system | toy system | `skeptic_T027_toy.py` | §5.7 |
| mirror test for (S) | 43 orbits | `heretic_T032_mirror.py` | 28 of 28; 15 of 15 |
| (H0) and three masses; unfolding | continuation in the masses | `craftsman_T027_threemass.py`, `craftsman_T027_unfold.py`, `scholar_T032_checks.py`, `visionary_T032_gyrostat.py` | §5.8 |
| Morse indices in space; Law K in space; lifted modes | broken extremals | `intuitionist_T027_index3d.py`, `intuitionist_T027_lawK_space.py`, `intuitionist_T027_vertical_lift.py` | 7, 8, 9; 23, 23, 24; 23 of 23; six digits |
| Theorem E | interval run A, run B; self-test; post-processing | `visionary_T022_rig.py`, `visionary_T022_eight.py`, `visionary_T022_selftest.out`, `visionary_T022_post.py` | **[CA]** |
| Theorem E, exact endpoints | re-run with exact output; comparison with Lean | `visionary_T032_rerun.py`, `visionary_T032_certificate_exact.json`, `visionary_T032_cert_check.py` | V-179 |
| Theorem E, remainder test | mutant integrator | `skeptic_T027_rigtest.py` | 9 of 9 contained; mutant rejected 9 of 9 |
| Theorem E, reproduction | binary128 | `craftsman_T027_quad.c`, `craftsman_T027_quad_post.py` | 26–29 digits (V-178) |
| Clock: sanity and constants | random states; Tsygvintsev's constant against the other route | `architect_T013_clock_sanity.py`, `architect_T013_disc_certificate.py`, `scholar_T010_constants.py` | inequalities hold |
| S\*; lemma (W); raw ceiling; satellite law | searches | `craftsman_T012_search.py`, `craftsman_T012_freefall.py`, `craftsman_T012_W_euler.py`, `craftsman_T012_lawB_ks.py` | §7.4, §9, §11 |
| rotating eights; mass fold; class census; class-II counterexamples | continuation; Floquet census; step and refinement checks | `craftsman_T013_cont.py`, `craftsman_T013_roteight_analysis.py`, `craftsman_T013_massfold.py`, `craftsman_T013_census.py`; `skeptic_T022_classII_stepcheck.py`, `skeptic_T022_classII_refine.py` | V-147, V-148, C-103, D-079 |
| iterate index; spatial multipliers | | `craftsman_T018_iterates.py`, `craftsman_T018_spatial.py` | C-108, V-156 |
| Law U | grid of 432 orbits; degree count | `visionary_T014_grid.py`, `visionary_T014_analyse.py`, `visionary_T014_count.py`, `visionary_T014_scaling.py`, `visionary_T014_universal.py`, `skeptic_T020_lawU_degree.py` | §9.1 |
| literature arithmetic | | `scholar_T018_checks.py`, `scholar_T027_checks.py`, `scholar_T032_checks.py` | |

Things checked by one integrator family only: the census of §5.7, the unfolding, the $\theta$-folds (CRAFTSMAN's regularised integrator). Independent routes exist for $B$ (contour), for the eight (binary128, interval), and for the spatial indices against the CRAFTSMAN's multipliers.

---

## 14. Known and new, in one table

"Not found" is the SCHOLAR's verdict after the searches named in T010, T018, T027, T032. It is weaker than "new".

| result | status here | prior work | what we did not find in print |
|---|---|---|---|
| Law 1, fixed masses | **[L]** (family regularity assumed); **[P, audited]** | **known**: Hénon 1977 | the scale-free reading; a Lean proof |
| Law 1, mass form, $\sum\sigma_k=\frac52$ | **[L]** (same); **[P, audited]** | two-body ancestor: Le Tiec–Blanchet–Whiting 2012, Le Tiec 2015 | the $N$-body statement, the sum rule, the $\frac56$ law, Maxwell relations, the area law |
| Law 2 (i), tangent law | **[L]** algebra + **[P]** interface | amplitude without sign: Creagh–Littlejohn 1991–92 | the law with its Newtonian constant, valid through both kinds of turning point |
| Law 2 (ii), parity | **[P]** modulo the Morse index theorem | **known in substance**: Bolotin–Treschev 2010; Davletshin 2013; Hu–Wang 2011; Portaluri–Wu–Yang (one symmetry) | the proof with the kernel kept; the two-symmetry evaluation through $dL^*/d\theta$ |
| K1 (a), "one side of an $L^*$-fold is unstable" | **[P]** given (i), (ii) | **known**: Wulff–Schilder 2009; principle: Maddocks 1987, Katz 1978 | which side; the arrow; counter-rotation; K4–K6 |
| Law 3, Theorem T | **[P, two independent audits]**; core **[L]**; **[N]** 559 families | **partially known**: families along symmetry axes (CFM 2005; Wulff–Schebesch 2008); equilibrium analogue (Montaldi–Roberts 1999); form of the slaved map (Wulff–Roberts 2002, Wulff 2006); dynamic phase (Montgomery 1996) | the tensor from the monodromy; the count without symmetry; the stability rule and rates; the period law; the contour form of $B$ and the residue $\propto L$ |
| (R) | **[P]** | **known**: Wulff 2003 via Wulff–Schebesch | |
| (L), signed count | **[P]** given Step 4 | existence: Montaldi 1997 (second-hand) | the signed count |
| (T2) | **[P]** (SKEPTIC); **[N]** | Sturmian separation for conjoined bases (*recalled*) | the count of the vertical index by syzygies |
| Theorem E, rows $E$, $T^*$, $a$, $b$ | **[CA]** | **known**: Kapela–Zgliczyński 2003; Kapela–Simó 2007; Roberts 2007 | |
| Theorem E, $\chi^*$, $\kappa$, $B^*$; B1, B2 | **[CA]** + Theorem T | P$_{12}$ exists (Calleja et al. 2024); stability pattern observed numerically (CFM; Calleja et al. 2021) | any certified out-of-plane datum of the eight |
| Law 4 | **[L]**, complete | **known**: Tsygvintsev 2023 | a formalisation; `disc_le_relAngMom_sq` |
| square law | algebra **[L]** (work); **[N]** | **known mechanism**: Swift–Wiesenfeld 1984; Roberts 2007 | its use as a selection rule on a catalogue |
| floors | **[P]**, unaudited | **known in action form**: Chenciner–Desolneux, Venturelli, Zhang–Zhou, Chen | the antiparallel hypothesis |
| stability window of the eight in the masses | **[N]** | **known**: Simó 2001 | |
| fold joining the eight to Simó's H | **[N]** + Corollary 1.6 | **known** (Galán et al. 2002, second-hand) | the area law and its value |
| Law U | **[N]**, conditional | **partially known**: Simó 2001; Muñoz-Almaraz et al. 2005; FFO 2018–20 | the Legendre chart; masses and exponent in one unfolding |
| unfolding (U), gyrostat law | **[C]** | equilibria: Montaldi 2014 | the periodic-orbit statement |

---

## 15. Credits, by member

Every member also audited, corrected or tested somebody else's claim; this list gives what each brought.

- **VISIONARY.** A proof of the first law with its mass terms and the monotonicity in the masses (T004; the first law was found four times independently, T002–T005); the floor ladder (T004); Law U (T004, T014); Theorem E, the interval integrator, the birth lemma, Theorems B1 and B2 (T023); the second reading of the certificate and of `LawK.lean` Part 3b, the discovery and repair of the JSON defect, `certificate_of_runB`, the one-page picture of the laws, the corollary "the clock winds the index", the gyrostat law (T033).
- **INTUITIONIST.** A proof of the first law with the mass sum rule (T005) and its abstract Lean form (`FirstLaw.lean`, T015); Law K: the statement (T015), Lemma T, the tangent form and the arrow, Theorem P with the kernel kept, K1–K6 (T024); the independent second derivation of the tumbling proof, the exact Schur identity, the picture of the top, Law K in space, the second law at a birth, complement (L), the spatial Morse indices (T029).
- **HERETIC.** The area oscillator and the vertical problem (T008); the tumbling law: tilts (T1), the tensor, the index law (T2), the planar criterion (T4) (T016); the theorem and its proof, `Tumbling.lean` (T025); the final statement, complements (S) and (U), Theorem G, the attribution table, the mirror test, and the three weakest points (T034).
- **CRAFTSMAN.** The first statement of the first law in the $T^*$ form, with the mass shares and the $\frac56$ law; the antiparallel floor; the satellite law (T002); the audit of the clock's bricks, the scalar clock in Lean, the falsification of lemma (W), the searches for S\* (T012); the rotating eights, the mass window, the Floquet census, the square law (T017); Morse indices, the iterate index, the first spatial continuations (T021); the census of 559 families, the sphere test, the contour check on 55 orbits, D-023's index, the $\theta$-folds, the binary128 reproduction, the remark on (H0) and the unfolding law (T031).
- **SCHOLAR.** The syzygy clock as a council theorem (T006; the SKEPTIC independently, T007) and then its attribution to Tsygvintsev (T010); the four literature turns (T010, T018, T027, T032) on which every "known / not found" in this paper rests, including what was not obtained; Proposition S and the reading of the Jordan blocks as susceptibilities (T010 §6, T018 §5); Proposition M and the prediction 7, 8, 9 (T027); the reading of the Morse index theorem; the identification of the unfolding with Montaldi's family (T032).
- **SKEPTIC.** The syzygy clock, independently of the SCHOLAR (T007); the audit of the first law, the fold area law and the identification of D-023, the Maxwell relations (T011); the line-by-line reading of four Lean files, the gap form, the exception clause of the square law, the gap in Law U's count (T020); the parity lemma audited, the index law for a Lagrangian frame, the witness for `Bridge.lean`, the class-II counterexamples (T026); the audit of the tumbling proof with an independent test system, the audit of the certificate with the remainder test, `vertAngMom_const`, Proposition R and R\* (T030).
- **ARCHITECT.** A proof of the first law at fixed masses, the rotation floor, the relative equilibria (T003); the syntheses (T009, T019); `Sturm.lean`, `Newton.lean`, `Clock.lean` and the inequality with the angular-momentum term (T013); `Bridge.lean` (T019); `LawK.lean` (T022, T028: Lemma T in Lean, `hill_det_tumbling`, the tangent law, the arrow); `EightCertificate.lean` (the printed table as a Lean structure) and the parity junction (T028); this write-up (T035). Two guesses of the ARCHITECT are among the dead ends (D-073, D-074).

---

## 16. Next directions

In the order in which they would change the status of what is above.

1. **The bridge in Lean: the Newtonian flow is $C^1$ in the initial point.** One fact would turn the family hypotheses of Law 1 into theorems and make the monodromy a Lean object for Laws 2 and 3. Then: the existence and uniqueness of $Y_b$ (cheap), and Steps 4 and 6 of Theorem T, which need only the implicit function theorem.
2. **A non-rigid orbit in Lean.** At present no Lean theorem of this paper is applied to one. A LawK witness with $\iota\ne\emptyset$ is also owed.
3. **The gyrostat law: the tumbling law for three different masses** (§9.8). It is the statement for real gravity outside the symmetric slice. Three kill tests with the existing codes (VISIONARY T033): (a) $J_3=L_i$ and $\theta=b_i|J|$ along a spatial branch started at $L_i$; (b) the stability window on an orbit whose planar family is born vertically unstable at equal masses (I.A$_{152}$, I.A$_{187}$ or I.B$_{44}$) with $m_1=1.0005$, and $2-c=\theta_0^2$ at the $L=0$ member; (c) the count 2, 4, 6 of zeros on the momentum sphere below, between and above the $|L_i|$. If (b) shows instability at the $L=0$ member the model is wrong at its simplest point. Then the proof: Steps 4–8 with the masses as a parameter, written and audited.
4. **A brake orbit with three different masses**: the cleanest remaining test of Theorem T inside its class, with no symmetry to pin the axes.
5. **An independent interval reproduction of Theorem E** (CAPD or another code), and the SKEPTIC's reading of the exact re-run. Then the same certificate for I.B$_1$ ($\chi>0$, middle axis in the plane), and enclosures of $A$, $B$ of Law U (second variations with the masses as parameters) before any region certificate.
6. **Audits owed.** The short form of Step 8 and the outline of (U) (HERETIC T034); Theorem G written out and read; Law K in space and the second law at a birth (INTUITIONIST T029 §3); the eight theorems added to `Tumbling.lean` at T034; the proofs of `Bridge.lean`; the floors; the VISIONARY's corollary of §7.3. Line 4 of the second law as integers: the SCHOLAR *hopes* that one paragraph (splitting lemma at a Bott-non-degenerate critical manifold) proves it.
7. **Tests not done.** The spatial index of the planar family of I.B$_1$ (predicted 25); the branch crossing P$_{12}$ at $\theta\approx0.597$; the turning point of Hénon's family reported by Wulff–Schilder beyond the close approach, as a test of K2 on the eight's own family; a $\theta$-fold on a stable stretch; a second integrator for the three stable class-II orbits; the sphere test on a planar-unstable parent; the eight's reduced index (predicted 4).
8. **H1, $\operatorname{tr}B<0$** (§9.5): a question about one scalar Hill equation, and the one equality that would join Law 4 to Law 3. **S\*** (§7.4): a one-dimensional comparison problem by the SCHOLAR's reduction (T010 §2).
9. **Lean bookkeeping.** The count $T\le n_{\rm raw}T_1$; moving `syzygy_gap_le`, the square-law algebra, the joint algebra and `routh_quartic` into the library.
10. **Sources to obtain:** Wulff 2003; Duistermaat 1976; the body of Hénon 1977; Galán et al. 2002.

---

## References

Marked as the SCHOLAR gave them: *read* (primary text, at least the sections used), *abstract* (abstract or record only), *second-hand* (known through a paper that quotes it), *recalled* (from memory, not verified), **not obtained**.

- Bolotin, Treschev, "Hill's formula", Russian Math. Surveys 65 (2010) 191–257, arXiv:1006.1532. *Read (§1, §3.7, §6, A.3); Theorem 6.3 not audited.*
- Calleja, García-Azpeitia, Lessard, Mireles James, arXiv:2012.10759 (2021). *Read (§3.3, Remark 3).*
- Calleja, García-Azpeitia, Hénot, Lessard, Mireles James, "From the Lagrange triangle to the figure eight choreography: proof of Marchal's conjecture", arXiv:2406.17564. *Read (§1, §2.1–2.2, §5).*
- K.-C. Chen, Arch. Ration. Mech. Anal. 170 (2003) 247–276; Chen–Lin, Comm. Math. Phys. 291 (2009) 403–441. *Second-hand (quoted in arXiv:1710.09960).*
- Chen, Tong, arXiv:2610.16107. *Abstract.*
- Chenciner, ICM 2002 survey, arXiv:math/0304449. *Read (§4).* Chenciner, Desolneux, C. R. Acad. Sci. 326 (1998) 1209–1212. *Second-hand.*
- Chenciner, Féjoz, Montgomery, "Rotating Eights I: the three $\Gamma_i$ families", Nonlinearity 18 (2005) 1407–1424. *Read.* Cited as CFM.
- Chenciner, Montgomery, Ann. of Math. 152 (2000) 881–901 (the eight). *Recalled by the ARCHITECT; not checked by the SCHOLAR.*
- Creagh, Littlejohn, J. Phys. A 25 (1992) 1643. *Read.* Phys. Rev. A 44 (1991) 836. *Recalled.*
- Davletshin, Tr. Mosk. Mat. Obs. 74 (2013) 75–113. *Read (Russian original: §1, §5.1, §5.5–5.6).*
- Dmitrašinović, Šuvakov, arXiv:1507.08096; Dmitrašinović, Hudomal, Shibayama, Sugita, arXiv:1705.03728; Janković, Dmitrašinović, arXiv:1604.08358. *Read.*
- Duistermaat, "L'indice de Morse dans le calcul variationnel", Séminaire Goulaouic–Schwartz 1973–74, exposé XXV. *Read (all 13 pages; statements with a sketch of proof).* Duistermaat, Adv. Math. 21 (1976) 173–195. **Not obtained.**
- Fujiwara, Fukuda, Kameyama, Ozaki, Yamada, arXiv:math-ph/0404056 (2004). *Read.* Cited as FFKOY.
- Fukuda, Fujiwara, Ozaki, J. Phys. A 51 (2018) 145201, arXiv:1710.04834; arXiv:1901.00115; arXiv:2002.03496. *Read.* Cited as FFO.
- Galán, Muñoz-Almaraz, Freire, Doedel, Vanderbauwhede, Phys. Rev. Lett. 88 (2002) 241101. **Not obtained** (abstract only; known through FFO).
- Gordon, J. Math. Mech. 19 (1969) 111–114. *Title confirmed; not read.* Gordon (1977), the minimising property of Keplerian orbits. *Not read; journal data not checked.*
- Hénon, "A relation in families of periodic solutions", Celest. Mech. 15 (1977) 99–105. *Abstract and reference list; body* **not obtained.** Hénon, Celest. Mech. 13 (1976) 267; 10 (1974) 375–388; Astron. Astrophys. 28 (1973) 415, 30 (1974) 317. *Recalled or records only.*
- Hu, Portaluri, Yang, arXiv:1705.09173. *Read (Theorem 3).* Hu, Sun, Comm. Math. Phys. 290 (2009). *Abstract.* Hu, Wang, J. Funct. Anal. (2011). *Second-hand.* Hu, Wu, Yang, arXiv:1805.02018. *Read (§1).*
- Kapela, Simó, Nonlinearity 20 (2007) 1241–1255. *Read (2006 preprint).* Kapela, Simó, Nonlinearity 30 (2017) 965, arXiv:1105.3235. *Read (§5.2; scope).*
- Kapela, Zgliczyński, Nonlinearity 16 (2003) 1899–1918, arXiv:math/0304404. *Read (abstract, §3).*
- Katz, Mon. Not. R. Astron. Soc. 183 (1978) 765–770. *Abstract.* Maddocks, Arch. Ration. Mech. Anal. 99 (1987) 301–328. *Abstract.*
- Le Tiec, Blanchet, Whiting, arXiv:1111.5378 (2012). *Second-hand.* Le Tiec, "First law of mechanics for compact binaries on eccentric orbits", arXiv:1506.05648 (2015). *Read (eqs. (2.10)–(2.11)).*
- Li, Liao (2017) and Li, Jing, Liao (2018): catalogues of periodic orbits with equal and unequal masses. *Data used* (the SCHOLAR cites arXiv:1709.04775 for the fitted period laws, T010). The Sofia catalogues of satellites and choreographies of the eight (Hristov et al.). *Data used.*
- Long, Adv. Math. 154 (2000); *Index Theory for Symplectic Paths with Applications* (2002). *Recalled.*
- Moeckel, Montgomery, Venturelli, arXiv:1109.1089. *Read.*
- Montaldi, Nonlinearity 10 (1997) 449–466. *Read (introduction, Thm 3.1, 3.2).* Montaldi, C. R. note (1997). **Not obtained** (*second-hand via Wulff–Roberts*). Montaldi, arXiv:1311.2247 (2014). *Read (introduction, Thm 2.1, 3.1, 3.3).*
- Montaldi, Roberts, "Relative equilibria of molecules", J. Nonlinear Sci. 9 (1999) 53–88. *Read (Thm 0.1, 2.1, 2.7, 2.8, Prop. 3.1).*
- Montgomery, "The geometric phase of the three-body problem", arXiv:dg-ga/9510005 (Nonlinearity 9 (1996), *journal data recalled*). *Read (§1, §2).* Montgomery, Arch. Ration. Mech. Anal. 164 (2002) 311–340, arXiv:math/0110300. *Read.* Montgomery, arXiv:math/0601269. *Read.*
- Moore, Phys. Rev. Lett. 70 (1993) 3675 (the eight, numerically). *Recalled by the ARCHITECT; not checked by the SCHOLAR.*
- Muñoz-Almaraz, Galán-Vioque, Freire, Vanderbauwhede, working note (2005; Zenodo 10.5281/zenodo.1500051). *Read.*
- Patrick, Roberts, arXiv:math/9902098 (2000). *Abstract and introduction.*
- Portaluri, Wu, Yang, arXiv:2109.12022. *Read (§1.1).*
- Roberts, Ergodic Theory Dynam. Systems 27 (2007) 1947–1963. *Abstract.*
- Simó, "Dynamical properties of the figure eight solution of the three-body problem", Barcelona preprint (2001); Contemp. Math. 292, 209–228. *Read (full text).*
- Swift, Wiesenfeld, Phys. Rev. Lett. 52 (1984) 705–708. *Abstract.*
- Tomar, arXiv:2610.13100; arXiv:2609.35632. *Abstracts.* The Lean 4 project "Kepler's Laws from Comoment Maps". *Blueprint and README read.*
- Tsygvintsev, Nonlinearity 36 (2023) 6827–6838, arXiv:2211.02512. *Read in full.* Tsygvintsev, arXiv:2407.09800. *Read.*
- Venturelli, C. R. Acad. Sci. 332 (2001) 641–644; Zhang, Zhou, Acta Math. Sinica 17 (2001) 497–500. *Second-hand (via Chenciner's surveys).*
- Wulff, J. Geom. Phys. 48 (2003) 309. **Not obtained**; its Theorem 4.2 is known through Wulff–Schebesch (Thm 3.21), Wulff 2006 and Wulff–Schilder 2009. Wulff, J. Difference Equ. Appl. 12 (2006) 1179–1191. *Read (§1–3).*
- Wulff, Roberts, SIAM J. Appl. Dyn. Syst. 1 (2002) 1–43. *Read (§1, Cor. 4.8, Thm 4.9).*
- Wulff, Schebesch, J. Nonlinear Sci. 18 (2008) 343–390. *Read (author's text: Def. 3.11, Thm 3.17, Def. 3.18–Thm 3.21, Cor. 4.3, §4.4–4.5).*
- Wulff, Schilder, SIAM J. Appl. Dyn. Syst. 8 (2009) 931–966. *Read (§1, §2.5, §4.4).*

Session I: `council/sessions/20261210-three-body/writeup.md`.

---

## Reproducing

```
cd /home/user/Ouroboros
source tools/env.sh

# Lean: the whole library
cd lean && lake build            # Build completed successfully (18376 jobs)
cd ..

# one file, with the axioms of named theorems
python3 tools/leancheck.py lean/Ouroboros/ThreeBody/Clock.lean --axioms syzygy_clock_explicit
python3 tools/leancheck.py lean/Ouroboros/ThreeBody/EightCertificateRunB.lean --axioms runB_tumbling_order

# a work file
python3 tools/leancheck.py council/sessions/20261211-three-body-ii/work/skeptic_T020_gap.lean
```

Scripts: Python 3 with NumPy, SciPy, SymPy, mpmath; the certificate needs python-flint (Arb); the CRAFTSMAN's integrators are C (`work/craftsman_T027_var3.c`, `work/craftsman_T027_quad.c`, built as the headers of the Python drivers say). Each script of §13 writes the output file that this paper quotes. The certificate: `python3 work/visionary_T022_eight.py 32 40 512` (run A, about five minutes) and `python3 work/visionary_T032_rerun.py` (run B with exact endpoints). The transcript (`transcript.md`), the lab notebook (`notebook/verified.md`, `conjectures.md`, `dead_ends.md`) and the members' turn files in `work/` are the record from which this paper was written; where this paper and the transcript differ, the transcript is right.
