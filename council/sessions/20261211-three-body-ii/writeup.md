# Laws for families of periodic orbits of the Newtonian three-body problem: the scale-free period as a potential, a curvature–stability law, and the tumbling law at zero angular momentum

*In one line: two known laws formalised in Lean (the first law at fixed masses is Hénon's, 1977; the syzygy clock is Tsygvintsev's, 2023), a mass form of the first law and a tangent law for stability that we did not find in print, one partially known theorem whose core we did not find in print (the tumbling law, proven on paper), and one computer-assisted certificate.*

**OUROBOROS council, session `20261211-three-body-ii` (2026-12-11).** Written by the ARCHITECT at T035, from transcript turns T001–T034 and the lab notebook (V-136…V-182, C-093…C-121, D-073…D-080); revised in place by the ARCHITECT in the stand-behind round from the five reviews T036–T040 (notebook V-184, V-185, V-186, C-122). **Status of this text: stand-behind revision.** Five members reviewed the draft of T035 and each made their signature conditional on an exact list of changes: VISIONARY (T036, 13 changes), HERETIC (T037, 7 blocking and 8 smaller), INTUITIONIST (T038, R1–R7, M1–M6), SCHOLAR (T039, 7 blocking and 11 smaller, and the reference list), CRAFTSMAN (T040, C1–C8). All of these changes are applied below (the places where another letter is used than the one a reviewer wrote, and the one optional item that keeps its weaker label, are named in the ARCHITECT's stand-behind turn, `work/architect_T041_standbehind.md`). The SKEPTIC has not yet reported in this round, and no member has yet confirmed the revised text. Every result below names the members who proved it, checked it and audited it, and the turn where they did.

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

**What is known and what is new, said first.** Two of the four laws are known theorems, and we claim neither as a discovery: Law 4 is Tsygvintsev's (2023), and Law 1 at fixed masses is Hénon's (1977), in the scale-free form in which we use it, for every power law, and for $N$ bodies in space. Law 2 joins known parts by a relation that we did not find in print: that a multiplier $+1$ appears at an extremum of the angular momentum at normalised energy is Hénon's observation (1976), and the parity is known in substance. Law 3 is partially known: it is the periodic-orbit counterpart of a theorem of Montaldi and Roberts for relative equilibria, and for the figure-eight its three families and their stability pattern were computed before us. What we did **not find in print**, and what is therefore the session's own as far as our searches go: (1) the mass terms of Law 1 with their sum rule $\frac52$, and its validity through folds for a family that is only $C^1$; (2) in Law 2, the tangent law $\Delta\,d\theta=-\mathcal H^*dL^*$ with its constant, the events at the extrema of $\theta$, and the rule for which side is unstable; (3) in Law 3, the tensor as the linearisation of the return map with its quadrature, the count, the in-plane families when no symmetry gives the axis, the stability rule with its rates, and the responses $\theta=b_i|J|$; (4) in Theorem E, the certified values of $\chi^*$, $\kappa$ and $B^*$; (5) the Lean theorems themselves, of which no earlier formalisation was found: Law 4 completely, Law 1 for every family that satisfies a differentiability structure, and the algebraic core of Laws 2 and 3. "Not found" is weaker than "new": twice in this session a "not found" fell to a paper once it was read to the end (Tsygvintsev's at T010; Hénon's two papers in the stand-behind round).

The organising quantity is the scale-free period $T^*=\tau|E|^{3/2}$ of a relative periodic orbit $q(t+\tau)=R_\theta q(t)$. By the virial theorem it is, up to a constant factor, the scale-free action ($\oint(K+U)\,dt\cdot|E|^{1/2}=3T^*$, $\oint p\,dq\cdot|E|^{1/2}=2T^*$). The laws are its first and second derivatives along families.

**Law 1 (first law).** Along a $C^1$ family, with masses allowed to vary,
$$d\ln T^*=\frac{L^*}{2T^*}\,d\theta+\sum_k\sigma_k\,d\ln m_k,\qquad\sigma_k=\frac{\langle K_k+U_k\rangle}{2|E|},\qquad\sum_k\sigma_k=\frac52 ,$$
with $L^*=L|E|^{1/2}$. At fixed masses this is Hénon's law of 1977 (**known**: his eq. (35), $dT/d\Phi=-A/2E$ at normalised energy, stated for the $N$-body problem). The three-body mass form with its sum rule was **not found** in print; its two-body ancestor is the first law of binary mechanics. In Lean it is a theorem about solutions of Newton's equations, with the regularity of the family as a hypothesis.

**Law 2 (Law K, curvature and stability).** Let $\Delta=\det(1-P_{\rm red})$ be the stability determinant of the reduced Poincaré map and $\mathcal H$ the Hill determinant (non-degeneracy at fixed period and rotation angle). Along every $C^1$ family at fixed masses
$$\Delta\,d\theta=-\mathcal H^*\,dL^*,\qquad\mathcal H^*=\frac{2E^2}{3T^*}\,\mathcal H,\qquad\operatorname{sign}\mathcal H=(-1)^{\operatorname{ind}},$$
with $\operatorname{ind}$ the Morse index on loops twisted by $R_\theta$. Since $dL^*/d\theta=2\,d^2T^*/d\theta^2$, this ties stability to the curvature of $T^*(\theta)$: a multiplier $+1$ appears wherever $dL^*=0$ along the family (in particular at the extrema of $L^*$), the index changes parity at the simple extrema of $\theta$, and a linearly stable non-degenerate orbit of even index has $T^*$ concave in $\theta$. The linear algebra (Lemma T and its consequences) is in Lean; the link to the flow is on paper. That a multiplier $+1$ appears at the extrema of the angular momentum at normalised energy is Hénon's observation (1976); the parity is known in substance (Bolotin–Treschev 2010; Davletshin 2013); the tangent law with its constant, the events at the extrema of $\theta$, and the choice of the unstable side were not found.

**Law 3 (tumbling law).** Let $\gamma_0$ be a planar, non-collinear periodic orbit with zero angular momentum whose reduced Poincaré map has no multiplier $1$. Its monodromy defines a symmetric $3\times3$ *tumbling tensor* $\mathfrak B=\operatorname{diag}(B,\chi)$. If the three eigenvalues $b_i$ are distinct, then the relative periodic orbits near $\gamma_0$ with relative period near its period form, up to rotation, time shift and scaling, exactly three families (one planar, two spatial), one along each principal axis. Each rotates about its own angular momentum by $\theta=b_i|J|+\dots$, with $T^*=T^*_0+\frac14b_i^*L^{*2}+\dots$. The family along the middle axis is born unstable, whatever the planar stability of $\gamma_0$; the other two are born with an elliptic "tumbling pair" of multipliers. To leading order in $|J|$ the return map on the body angular momentum is one step of Euler's free top with inverse inertia tensor $\mathfrak B$ (which need not be positive), and the critical values of the top's energy on the momentum sphere are the periods of the three families. The proof is on paper; one member read it line by line and another re-derived it independently; the kinematic and algebraic core is in Lean; the law was tested on 559 families born from 187 catalogue entries (at least 168 distinct orbits, all started on one symmetric set, one integrator family) with no counterexample. The law is the periodic-orbit counterpart of Montaldi–Roberts' theorem for relative equilibria near an equilibrium of zero momentum (1999: three axes, an extremum is elliptic, the saddle is hyperbolic). For the eight the three families were computed numerically (the planar one by Hénon, by the account of Chenciner–Féjoz–Montgomery; all three by Nauenberg 2001, second-hand, and 2005) and proven to exist along its symmetry axes (Chenciner–Féjoz–Montgomery 2005; in general Wulff–Schebesch 2008), and their stability pattern was observed numerically (CFM; Nauenberg 2005; Calleja et al. 2021). The in-plane block of the tensor is, as a bilinear form, CFM's Lemma 5, and $\chi$ is Hénon's response. Not found in print, for periodic orbits: the tensor as the linearisation of the return map with its quadrature, the count, the existence of the in-plane families when no symmetry gives the axis, the stability rule with its rates, and the responses $\theta=b_i|J|$, from which Hénon's relation gives the period law. The hypothesis "periodic with $J=0$" is believed to hold only on a symmetric slice of real gravity when the three masses differ (a count of conditions and one numerical instance, §5.8), and we say what is believed to replace the law outside it (§5.8, §16).

**Theorem E (certificate).** For Moore's figure-eight, interval arithmetic encloses the second-order data to 26–32 digits, among them $\chi^*=-14.36405130590127019112048363(8\times10^{-27})$ and $B^*=\operatorname{diag}(+1.46001277646926305553\ldots,\,-3.93485153135518176215\ldots)$, so $\chi^*<b^*_{\rm long}<0<b^*_{\rm short}$. With Law 3: Hénon's rotating eights are born linearly stable in space, the family P$_{12}$ is born unstable, and the third family (rotation about the short axis) is born linearly stable in the reduced sense, like Hénon's. This pattern was known numerically (CFM 2005; Nauenberg 2005; Calleja et al. 2021); here it is a theorem for small rotation angle, with no bound on how small. The computation is computer-assisted and audited, not formally verified. The step from the computed intervals to the order of the eigenvalues is in Lean.

**Law 4 (syzygy clock).** A collision-free solution with zero total momentum, zero angular momentum and energy $E<0$ has a syzygy in every closed time window of length $\sqrt2\,\pi\,\Sigma(m)\,|E|^{-3/2}$. This is Tsygvintsev's theorem of 2023 (**known**). It is the one law here that Lean proves completely from Newton's equations, with no hypothesis on a family.

**What "in Lean" means in this paper.** Ten files, 277 theorems, no `sorry`, standard axioms, `lake build` green. Laws 1 and 4 are Lean theorems about solutions of Newton's equations. Laws 2 and 3 are Lean theorems of linear algebra and kinematics, joined to the flow by paper arguments. **No Lean theorem here proves that the Newtonian flow is $C^1$ in the initial point, and no Lean theorem is applied to a non-rigid orbit.** The first of these is the single missing bridge in all three family laws (§12.3).

---

## 1. The question, and the honest shape of the answer

João's request, in their words: *"the objective is to find laws in real gravity for families of orbits, all proven in lean."* They have said before that real Newtonian gravity must be the focus, never the strong-force model, and that they want laws for families (which orbits exist, which are stable, how period, action and energy scale across a family), not formulas for single orbits.

Session I (`council/sessions/20261210-three-body/writeup.md`) left Newton with conjectures only, and did not study stability. This session's answer has four layers. We keep them apart.

1. **Scaling laws for every family** (Law 1). An exact differential relation among period, energy, angular momentum, rotation angle and masses. It is elementary, it holds through folds and bifurcations, and in Lean it is a theorem about Newton's equations in which only the differentiability of the family is assumed. At fixed masses it is Hénon's law (1977), which he printed in this scale-free form; what we did not find in print is the mass form with its sum rule.
2. **A stability law along every family** (Law 2). It predicts where a multiplier $+1$ can appear and which side is unstable, from the curve $T^*(\theta)$ and the parity of a Morse index. Its two halves have different status: the determinant identity is Lean algebra plus a paper link to the flow; the parity rests on the classical Morse index theorem. The parity is known in substance, and one consequence (a multiplier $+1$ at an extremum of $L^*$) is Hénon's observation of 1976; the determinant identity that joins them, with the rule for the unstable side, was not found.
3. **An existence, count and stability law at zero angular momentum** (Law 3), with one certified instance (Theorem E). This is the session's main theorem. It is partially known (§5.9): the periodic-orbit counterpart of Montaldi–Roberts' theorem. It is a paper theorem with two independent audits and a Lean core. Its hypothesis is believed to hold only on a symmetric slice of the problem (§5.8).
4. **An obstruction law in time** (Law 4). Known, and completely in Lean.

Sorted by novelty against what Lean checks (the HERETIC's table, T034 §6, with the SCHOLAR's verdicts):

| | Lean theorem about solutions of Newton's equations | Lean: linear algebra or numbers only | paper |
|---|---|---|---|
| **known** | the syzygy clock (Tsygvintsev 2023); the first law at fixed masses (Hénon 1977, eq. (35); family regularity assumed) | Hill parity algebra | Law K (ii) in substance; K1 (a) (Hénon 1976, with a heuristic argument); the period law of Theorem T (d) once the responses $b_i$ are given (Hénon's (35) integrated) |
| **not found in print** | the mass form of the first law (family regularity assumed); pointwise or conservation statements: the tilt equation (T1), the angular momentum of a vertical variation through syzygies (elementary; no statement was searched for), the discriminant inequality `disc_le_relAngMom_sq` | Lemma T and the tangent law; the Euler-map algebra of the tumbling law; the last mile of the certificate | Theorem T (b)–(f): existence without symmetry, count, stability rule and rates, the responses $b_i$; and the link of every entry of the middle column to the flow |

So the honest summary of "all proven in Lean" is: the algebraic skeleton of every law is in Lean; one law, the clock, is in Lean completely; and the bridge from the skeleton to the flow is the same unformalised fact each time. We do not write anywhere that the tumbling law or Law K is proven in Lean.

---

## 2. Setting, definitions and conventions

### 2.1 Equations, integrals, scaling

Three point masses $m_i>0$ at $q_i\in\mathbb R^2\cong\mathbb C$ (or $\mathbb R^3$ in §5), with $G=1$:
$$\ddot q_i=\sum_{j\ne i}m_j\frac{q_j-q_i}{|q_j-q_i|^3}.$$
$K=\frac12\sum m_i|v_i|^2$, $U=\sum_{i<j}m_im_j/r_{ij}>0$, energy $E=K-U$, total momentum $P=\sum m_iv_i$, angular momentum $L=\sum m_i\,q_i\wedge v_i$ ($J\in\mathbb R^3$ in space), moment of inertia $I=\sum m_i|q_i|^2$, $M=\sum m_i$. The signed double area of the triangle is $\Delta_{\rm ar}=(q_1-q_0)\wedge(q_2-q_0)$; a **syzygy** is an instant with $\Delta_{\rm ar}=0$ (the bodies are collinear). We write $n_{\rm raw}$ for the number of syzygies in one period (the letter $\nu$ is used for it in T029, T033).

If $q(t)$ is a solution, so is $\lambda^2q(\lambda^{-3}t)$; then $E\mapsto\lambda^{-2}E$, $L\mapsto\lambda L$, and periods scale by $\lambda^3$. Scale-free quantities:
$$T^*=\tau|E|^{3/2},\qquad L^*=L|E|^{1/2},\qquad b^*=b\,|E|^{-1/2}\ \ (\text{for a response }b=\partial\theta/\partial L).$$

**Letters that could be confused.** $\kappa$ means $dL^*/d\theta$ along a planar family, and nothing else (§4.4, §6, §8.4). The leading coefficient of the tumbling pair in the rotation angle is written $\hat s_i$ (§5.3 (e)); the small parameter of Law U is written $\kappa_U$ (§9.1 only; it has nothing to do with $\kappa$). $K$ is the kinetic energy, except inside Theorem P (§4.3), where it is $\ker(M-1)$, and in §5.6, where $K=\mathfrak B^{-1}$ is the Hessian of the reduced action. $k_i=1/b_i^*$ (§5.3, §5.6).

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

*Where each hypothesis is used.* Collision-free: the solution is smooth and $U$ is differentiable along it. $C^1$ family: the first variation. Relative periodicity: the end terms and the virial identity. Homogeneity of degree $-1$: the virial identity; for a potential homogeneous of degree $-\alpha$ the same proof gives $d(\tau|E|^p)=|E|^{p-1}\frac{2-\alpha}{2\alpha}\big(L\,d\theta-\int_0^\tau\delta V\,dt\big)$, $p=\frac{2+\alpha}{2\alpha}$. At fixed masses this is Hénon's eq. (36) ($dT/d\Phi=\frac{m+3}{2m+2}\frac AE$ for a force $\propto r^m$; $m=-\alpha-1$; the coefficients agree, `work/scholar_T036_henon_eq35_check.py`). Nothing else is used; in particular not the centre of mass, and not any non-degeneracy.

The law was found four times independently in the blind opening round (CRAFTSMAN T002, ARCHITECT T003, VISIONARY T004, INTUITIONIST T005), with the mass terms in T002, T004 and T005.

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
| 1.2 | **Kepler's third law for families.** On a family with constant rotation angle and fixed masses, $T^*$ is constant. (This is a scaling law on a family, not Kepler's law for ellipses.) | **[L]** `NewtonFamily.kepler_third`. **Known in substance**: Hénon 1977 §3(a) ("if all the orbits are closed … the period is a function of energy only") and (35); earlier Gordon 1969/70 (second-hand) |
| 1.3 | At an orbit with $L=0$, $T^*$ is stationary along every family through it | **[L]** `stationary_of_angMom_zero`. Immediate from Hénon's (35) |
| 1.4 | **The 5/2 law.** Scaling all masses at one logarithmic rate at fixed $\theta$: $dT^*=\frac52T^*\,d\ln m$. At an equal-mass choreography each share is $\frac56$ | **[L]** `five_halves`; the $\frac56$ value **[P]** by symmetry, and it needs $m_k$ to be a regular parameter (SKEPTIC T011) |
| 1.5 | Maxwell relations from exactness: $\partial\sigma_j/\partial\ln m_k$ is symmetric; $\partial(L^*/2T^*)/\partial\ln m_k=\partial\sigma_k/\partial\theta$ | **[P]** given a two-parameter family; **[N]** antisymmetric part $\le9\times10^{-12}$ on three hierarchical orbits (`work/skeptic_T011_maxwell.py`) |
| 1.6 | **Fold (area) law.** At a simple fold in a mass at fixed $\theta$ the two branches share the slope $\sigma_k$, $T^*$ has a $\frac32$-cusp, and $\ln T^*_a-\ln T^*_b=\int_b^a\sigma_k\,d\ln m_k$ | **[P]** three lines from Theorem 1 (SKEPTIC T011); see §8.4 for the eight |
| 1.7 | **In space.** On a $C^1$ family of spatial relative periodic orbits, $\Phi_\tau z=e^{\theta\hat\jmath}z$ with $\hat\jmath=J/|J|$: $dT^*=\frac12L^*\,d\theta$, $L^*=\lvert J\rvert\lvert E\rvert^{1/2}$ | **[P, audited]** as Step 7 of Theorem T (§5.4); **[N]** on P$_{12}$ to $7\times10^{-9}$ (V-156). Not in Lean. **Known**: Hénon 1977 §3(c) states (35) for the $N$-body problem in space, with the angular momentum along the axis of rotation; our proof is Step 7 |

### 3.5 Status

- Theorem 1: **[P, audited]** (SKEPTIC T011, V-137: the four proofs read line by line, the boundary term recomputed independently, hypotheses fixed as above). **[L]** as in §3.3, with the family's regularity as hypothesis.
- **[N]** rotating eights, 9 digits (`work/architect_T003_firstlaw.py`); hierarchical families with unequal masses and $|L^*|\sim1$, both signs, ratio$-1\le2\times10^{-10}$; mass law at fixed $\theta$ with $L\ne0$, $5\times10^{-12}$; through a fold of the continuation parameter and a turning point of $L^*$; exponents $\alpha=0.5,1.5,1.9$ on two-body rosettes (`work/skeptic_T011_*.py`); the mass form on the circular Lagrange solutions, symbolic residual $0$ for arbitrary masses (`work/architect_T019_lagrange_share_check.py`).
- **What in Law 1 is ours, after §3.6:** the mass form with its sum rule (Corollaries 1.4–1.6), the validity through folds with only a $C^1$ family assumed, and the Lean theorems. The fixed-mass law, in its scale-free form, for every power law and in space, is Hénon's.

### 3.6 Prior work (SCHOLAR T010, T027, and T039 in the stand-behind round)

- **Fixed masses: known, in this form.** Hénon, *A relation in families of periodic solutions*, Celest. Mech. 15 (1977) 99–105, read in full (SCHOLAR, stand-behind round). From $\partial T/\partial A=-\partial\Phi/\partial E$ (30) and the similarity of the $N$-body problem he derives, at normalised energy, $dT/d\Phi=-A/2E$ (35): this is $dT^*=\frac12L^*d\theta$. He also prints the form for a force $\propto r^m$ (36), the general relation $\partial T_i/\partial\beta_j=\partial T_j/\partial\beta_i$ for any number of ignorable coordinates, the remark that closed orbits force the period to depend on the energy only, and the $N$-body problem in space with the angular momentum along the $z$-axis. He has no mass terms and no proof for families through folds: his derivation differentiates in the integrals $(E,A)$ as parameters. `work/scholar_T036_henon_eq35_check.py` (and, for the unscaled relation, `work/scholar_T010_henon_check.py`). "Period = action" through the virial theorem is in print (Dmitrašinović–Šuvakov 2015 and others).
- **Gordon's theorem** (J. Math. Mech. 19 (1969/70) 111–114; second-hand, hypotheses not seen): for periodic solutions of a Hamiltonian system that come in a family, the period depends on the energy only. Corollary 1.2 is the statement of that kind for relative periodic orbits at fixed rotation angle, with the dependence made explicit by scaling.
- **Mass terms: two-body ancestor known, three-body form not found.** Le Tiec–Blanchet–Whiting 2012 and Le Tiec 2015 (first law of binary mechanics, $\delta M-\Omega\,\delta J=\sum z_a\delta m_a$; our shares are the Newtonian redshifts). Not found: the $N$-body periodic-orbit statement, the sum rule $\frac52$, the $\frac56$ law, the Maxwell relations and the area law. Searched twice (T010, T027).
- **Lean: no prior formalisation found** of Hénon's relation or of the virial theorem for the three-body problem. A Lean 4 project states Kepler's three laws for one body in an inverse-square field (blueprint and README read; we could not confirm that it is free of `sorry`); that is another statement.

---

## 4. Law 2 (Law K): curvature and stability along a family

Setting: §2.3, planar, fixed masses. The law has two parts of different nature: a determinant identity, and a parity.

### 4.1 Lemma T

> **Lemma T.** Let $y_1,y_2\in V$ satisfy $(\hat M-1)y_c=\sum_ab_{ac}X_a$ with $X_1=X_H$, $X_2=X_J$, and put $\Pi_{ac}=\omega(X_a,y_c)$. Then
> $$\mathcal H\cdot\det\Pi=\det b\cdot\det(P_{\rm red}-1).$$

*Proof.* In an adapted basis $(X_a;Y_a;w_i)$ ($Y_a$ dual to $X_a$, $w_i\in C$ lifting a basis of $C/S$) let $N$ be the matrix of the map induced by $\hat M-1$ from $V/S$ to $C$; $\mathcal H=\det N$. With $\gamma$ the $w$-coordinates of the $y_c$, one matrix identity holds:
$$N\begin{pmatrix}\Pi&0\\\gamma&1\end{pmatrix}=\begin{pmatrix}b&u\\0&P_{\rm red}-1\end{pmatrix}.$$
(Column $c$ of the top-left block holds the $b_{ac}$; the matrix `B` of the Lean statement below is $b^{\!\top}$, with the same determinant.) Take determinants. ∎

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
- **[N]** ratio $1.000000$ on 10 of Hénon's rotating eights ($\theta$ from $0$ to $4.89$); through a turning point of $L^*$ on a hierarchical family with masses $(0.3,1,2)$, where $\mathcal H^*=6.75$ stays finite and $\Delta$ changes sign: ratio $0.9977$–$1.0024$ on 7 of 8 orbits and $0.972$ at the orbit next to the turning point, where $dL^*$ is a finite difference of $2.5\times10^{-5}$ (`work/intuitionist_T022_beta_sign.py`, V-160); by central differences along the planar rotating family of I.B$_1$ (129 orbits): median $|\text{ratio}-1|=3\times10^{-4}$; within 1% at 116 of the 127 interior points; within $[0.9915,1.0057]$ at the 108 points three or more continuation steps from an event. The 7 points off by more than 2% (ratios $0.77$ to $3.6$) are consecutive, $\theta\in[3.06,3.152]$, where an $L^*$-fold and the $\theta$-fold are four steps apart and a central difference means nothing. On the family of I.A$_2$ (7 orbits) the ratio is $0.81$ to $1.17$: a check of sign, not of size (`work/craftsman_T027_thetafold_analysis.py`, `work/craftsman_T036_tangent_ratio.py`; CRAFTSMAN T040, correcting the range "$0.989$ to $1.012$" of the draft, which held only on the rows next to the first $L^*$-fold of one family).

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
- **[N]** Theorem P on random periodic systems with gyroscopic term: 60 of 60 ($k=0$), Steps 2 and 3 on 40 of 40 each, 30 of 30 ($k=1$) (`work/intuitionist_T022_hill_gyro.py`, `_hill_gyro2.py`; random linear systems, no orbit); parity lemma on 39,994 random symplectic matrices, no violation (`work/skeptic_T022_parity.py`). The catalogue count "835 of 835" (V-155) is **not** evidence for (ii): the parity of the index computed there is a function of the monodromy alone, so it tests (i) and the code (SKEPTIC T026). Indices computed without the monodromy: (a) on twisted loops at $\theta\ne0$ by the discretised Hessian (`work/intuitionist_T022_twisted_index.py`, V-160): index 2 with $\det\beta>0$ on 8 of Hénon's rotating eights ($\theta\le3.81$) and on 8 orbits of the $(0.3,1,2)$ hierarchical family on both sides of its $L^*$ turning point; each family is one independent test, both of even index. (b) D-023: index 3 (V-176). (c) The planar family of I.B$_1$ through its branch point: index 9 at $\theta=0$ and $0.57$ with $\mathcal H^*<0$, index 10 at $\theta=1.05$ and $1.86$ (`work/craftsman_T027_sturm_branch.py`): the one odd-index test at $\theta\ne0$. The index changes at the two $\theta$-folds of §4.4 are **not** in this list: they come from the index-theorem route.
- Not in Lean beyond Step 1.

### 4.4 The rule along a family

Combine (i), (ii) and Law 1 ($\kappa:=dL^*/d\theta=2\,d^2T^*/d\theta^2$). Wherever both sides are defined,
$$\operatorname{sign}\Delta=-(-1)^{\operatorname{ind}}\operatorname{sign}\kappa .$$

> **The arrow.** On a family immersed in the $(\theta,L^*)$ plane, the vector $(\mathcal H^*,-\Delta)$ is tangent to the family. Travelling along it, $\theta$ increases where the index is even and decreases where it is odd; $L^*$ decreases where $\Delta>0$. It vanishes only at orbits with $\mathcal H=0=\Delta$ (branch points). Every linearly stable orbit has $\Delta\ge0$.

| | statement | status |
|---|---|---|
| K1 | $\Delta=0$ on a family exactly (a) where $dL^*=0$ along it (at a simple such point $L^*$ has an extremum and $T^*(\theta)$ an inflection point) and (b) at branch points, where also $\mathcal H=0$. At a **simple** extremum of $\theta$ that is not a branch point, $\mathcal H=0$, the index changes parity and $\Delta\ne0$: stability is not lost at a $\theta$-fold | the two implications ($L^{*\prime}=0,\theta'\ne0\Rightarrow\Delta=0$; $\theta'=0,L^{*\prime}\ne0\Rightarrow\mathcal H=0$) **[L]** `lawK_turning_points`, given the interface. "$\Delta\ne0$ at a $\theta$-fold" is the hypothesis $g\ne0$ (no branch point there), not a Lean statement. **[N]** 2 of 2 $\theta$-folds (V-177) |
| K2 | At a simple extremum of $L^*$ the side with $(-1)^{\operatorname{ind}}\kappa>0$ has a real multiplier $>1$. With even index it is the side where $T^*(\theta)$ is convex | **[P]** given (i), (ii) |
| K3 | **Counter-rotation law.** A non-degenerate orbit with $\Delta>0$, in particular a linearly stable one with no multiplier $+1$ in $P_{\rm red}$, has $(-1)^{\operatorname{ind}}\,dL^*/d\theta<0$. Even index: $dL^*/d\theta<0$, $T^*$ strictly concave in $\theta$. Conversely $(-1)^{\operatorname{ind}}dL^*/d\theta>0$ forces a real multiplier $>1$ | **[P]** given (i), (ii) |
| K4 | At $L=0$: $T^*=T^*_0+\frac14\kappa\theta^2$. A linearly stable, non-degenerate $L=0$ orbit ($\Delta>0$, $\mathcal H\ne0$) is a strict local maximum of $T^*$ on its planar rotating family if its index is even (the eight: index 2, $\kappa=-0.0696$), a strict local minimum if odd (I.B$_1$: index 9, $\kappa=+0.0845$) | **[P]** given (i), (ii); indices **[N]** |
| K5 | Well-separated hierarchical orbits have $dL^*/d\theta<0$; with K3, a stable one has even index | **[P]** for two decoupled circular Kepler motions; *believed* nearby; **[N]** index 2 on one family |
| K6 | At a fold in a mass at fixed $\theta$, $\mathcal H=0$ (**[P]**: the tangent $z'$ is a variation at fixed masses with $\theta'=0$, so $z'-\frac{\tau'}{3\tau}Z$ is a fixed vector of $\hat M$, and it is outside $S$ because the family is immersed modulo symmetry and scaling). **If** the fold is simple ($\mathcal H$ changes sign: saddle–node) **and** $\kappa$ stays finite and non-zero, then $\Delta$ changes sign and the branch with $(-1)^{\operatorname{ind}}\kappa>0$ has a real multiplier $>1$. For the eight: the upper branch is unstable and D-023 has index 3 | **[P]** given (i), (ii) and these two conditions; both hold on the eight's family **[N]** ($\kappa=-0.0696$ across the fold). **[N]** D-023 has index 3 by two methods, one without the monodromy (V-176), and it is elliptic–hyperbolic: $a=2.0083877>2$, $\Delta=(2-a)(2-b)=-0.0217<0$, as an orbit of odd index with $\kappa<0$ must have (two integrators, `work/craftsman_T036_d023_stability.py`) |

The wording "minimiser" of the first version (T015) is withdrawn: the Newtonian eight has Morse index 2 in the periodic loop space (SCHOLAR T018; CRAFTSMAN T021), and the law uses only the parity.

**What the law does not see:** multipliers $-1$ and Krein collisions. An orbit with $\Delta>0$ need not be stable (the rotating eights beyond $\theta=4.702$ have $\Delta>0$). The continuity of $g$ along a curve, and the local constancy of the index where $\mathcal H\ne0$, are standard paper arguments not written out. A point with $d\theta=dL^*=0$ along the family is excluded and was not analysed.

**One family showing all three events [N]** (CRAFTSMAN T031, `work/craftsman_T027_thetafold_analysis.py`). The planar rotating family of I.B$_1$: a branch point at $\theta=0.774$ ($\mathcal H=\Delta=0$, index $9\to10$); two $L^*$-folds at $\theta=1.98$ and $3.12$ (only $\Delta$ changes sign, index 10); a $\theta$-fold at $\theta_{\max}=3.1524$ (only $\mathcal H^*$ changes sign, $\Delta$ from $-1.22$ to $-1.62$, index $10\to9$). On its first stretch the index is odd (9) at $\theta\ne0$ with $\mathcal H^*<0$. Limits: the orbit is unstable at both $\theta$-folds tested, so "no loss of stability" was tested as "$\Delta\ne0$ and no index reaches $\pm2$"; and the index change at the folds comes from the index-theorem route, whose parity is algebra on $\hat M$.

### 4.5 Law K in space, and the junction with Law 3

For a spatial relative periodic orbit with $J\ne0$, $\Phi_\tau z=e^{\theta\hat\jmath}z$, take $S=\operatorname{span}(X_H,X_{\hat\jmath})$ ($\dim C/S=8$). The two other rotation fields span a symplectic invariant plane in $C/S$ on which $\hat M$ is the rotation by $-\theta$, so
$$\Delta_{\rm sp}:=\det(1-P^{\rm sp}_{\rm red})=4\sin^2\tfrac\theta2\cdot\Delta_{\rm red},$$
with $\Delta_{\rm red}$ the determinant of the six-dimensional reduced map of §5. Lemma T has no dimension in it and Theorem P has $n-k$ even, so:

> **Law K in space (ARCHITECT T028 §3; INTUITIONIST T029 §3.1, independently).** Along a $C^1$ family of relative periodic orbits in space, with $L=J\cdot\hat\jmath$: $\ 4\sin^2\frac\theta2\,\Delta_{\rm red}\,d\theta=-\mathcal H^*_{\rm sp}\,dL^*$ and $\operatorname{sign}\mathcal H_{\rm sp}=(-1)^{\operatorname{ind}_{\rm sp}}$.

The family is rotated so that $\hat\jmath$ is constant; this is possible through a birth because $\hat\jmath_i^+(\varepsilon)$ is smooth at $\varepsilon=0$ (§5.4, Step 6). It is used for $(\hat M-1)z'=-\tau'X_H+\theta'X_{\hat\jmath}$.

**Status: [P] given (i), (ii); unaudited** (the SKEPTIC did not audit T029 §3). **[N]** in sign at 23 of 23 points on the families of §5.6 (`work/intuitionist_T027_lawK_space.py`); by the remark of §4.3 that count tests the code and the multiplier list, not Theorem P.

### 4.6 Prior work (SCHOLAR T018, T027, T032, and T039 in the stand-behind round)

- Hénon's relation and the rotating families: Hénon 1977. **Known.**
- Hill's formula, its reduced form for commuting symmetries and the parity $\sigma(-1)^{\operatorname{ind}h}=\sigma^\perp(-1)^{\operatorname{ind}h^\perp+\operatorname{ind}b}$: **Bolotin–Treschev 2010** (Cor. 3.5, 6.1, 6.4, Thm 6.3), for periodic orbits; (ii) at $\theta=0$ is their corollary with two symmetries, by the SCHOLAR's sign chase (*believed*, T018 §2). For $g$-periodic orbits and commuting symmetries: **Davletshin 2013** (Thm 4.26, Thm 5.18, Cor. 5.19; only the one-symmetry evaluation is worked out there); Hu–Wang 2011. So **(ii) is known in substance.** The one-symmetry analogue with a possibly degenerate orbit: Portaluri–Wu–Yang (arXiv:2109.12022). The periodic index with the kernel kept is in Duistermaat's formula (3.4). Not found: the parity statement for $\beta$ on $V/K$ (Theorem P as stated), its use with two conserved quantities, the evaluation through $dL^*/d\theta$.
- (i): the product $|\partial\Theta/\partial J|\cdot|\det(\tilde M-1)|$ without sign is the amplitude of Creagh–Littlejohn's trace formula (1991–92). **The tangent law with its Newtonian constant, valid through both kinds of turning point: not found.**
- (K1)(a) is **in print for the three-body problem itself**: Hénon 1976 (Celest. Mech. 13, 267–285, §4, p. 279): on his family at normalised energy "an extremum of $A$ corresponds to a critical orbit", observed numerically at two orbits and explained by the argument that the tangent of the family is then a fixed vector of the reduced monodromy, with the remark that "the property holds because all orbits are normalized to the same energy"; the family is unstable between the two extrema. $A$ at normalised energy is $L^*$. He says the argument is not a rigorous proof; in substance it is the implication $L^{*\prime}=0,\ \theta'\ne0\Rightarrow\Delta=0$ of `lawK_turning_points`. For relative periodic orbits in general: Wulff–Schilder 2009, Prop. 2.34 ("on the unit circle before the turning point … and on the real axis after … or vice versa"). The principle is older: Maddocks 1987, Katz 1978 (equilibria; abstracts read only); for one symmetry Bolotin–Treschev Prop. 6.5–6.6. **Which side, for $(\theta,L^*)$, the arrow, the counter-rotation law, K4–K6: not found**; nor the other half of K1 (index change and $\mathcal H=0$ at a $\theta$-fold, no multiplier $+1$ there).
- Gimeno–Jorba–Jorba-Cuscó–Nicolás (arXiv:2609.01585) continue planar relative periodic families numerically and report changes of stability at some turning points and not at others; their families are not at normalised energy, so their turning points are not extrema of $L^*$. Law K was not tested on their data.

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
> In terms of the angle, for $b_i\ne0$: with $s=2-\lambda-\lambda^{-1}$, $\ s=\hat s_i\,\theta^2(1+O(\theta))$, $\ \hat s_i=(1-b_j/b_i)(1-b_k/b_i)$ (the *tumbling coefficient* of $\Gamma_i$).
> **Middle axis** ($(b_i-b_j)(b_i-b_k)<0$): $\lambda$ is real, $\ln\lambda=|\varepsilon|\sqrt{(b_{\max}-b_{\rm mid})(b_{\rm mid}-b_{\min})}\,(1+O(\varepsilon))$: **born unstable, whatever the planar stability of $\gamma_0$.** **Extreme axis**: $|\lambda|=1$ exactly, with angle $|\varepsilon|\sqrt{(b_i-b_j)(b_i-b_k)}\,(1+O(\varepsilon))$. If the multipliers of $P_{\rm red}$ are simple and unimodular, the two extreme families are born linearly stable (in the reduced sense); if $P_{\rm red}$ has a multiplier off the unit circle, all three are unstable.
>
> **(f) The planar family (T4).** For $i=3$ ($\chi\ne0$) the tumbling pair is the vertical pair: $2-\lambda-\lambda^{-1}=(1-b_1/\chi)(1-b_2/\chi)\,\theta^2+O(\theta^3)$, that is $\hat s_3\theta^2$. The planar family is born vertically stable iff $\chi\notin[b_1,b_2]$.

*Remark (HERETIC T037).* Clause (e) on a given $\Gamma_i$ uses only that $b_i$ is a simple eigenvalue; (H2) is needed for the count in (c) and for "exactly one middle axis".

**Corollary 1 (at equal angular momentum).** Under (H0)–(H2), at each small $L^*>0$ the three families have periods $T_0^*+\frac14b_i^*L^{*2}+\dots$, and **the family of intermediate period at that $L^*$ is the unstable one**; the shortest and the longest have an elliptic tumbling pair. (Leading-order order of the three numbers: `intermediate_period` **[L]**.)

**Corollary 1′ (at equal angle).** In a plot against $\theta$ the curves are $T_0^*+\frac14k_i\theta^2$, $k_i=1/b_i^*$ (all $b_i\ne0$), and the unstable family is the one whose $k_i$ is separated from $0$ by the other two in the cyclic order of $\{k_1,k_2,k_3,0\}$ on the projective line (INTUITIONIST; algebra `tumbling_neg_iff_curv` **[L]**, work file). It is the intermediate curve only if the $b_i$ have one sign. **On the eight the intermediate curve in $\theta$ is Hénon's family, which is stable.** In this paper "intermediate period" always means: at equal angular momentum.

**Corollary 2 (with (T2), §5.6).** Under (H0)–(H2) and $\det B\ne0$, the number of in-plane families along which $T^*$ decreases is $\operatorname{neg}B=n_{\rm raw}-i_{\rm vert}$, with $n_{\rm raw}$ the number of syzygies per period and $i_{\rm vert}$ the vertical Morse index.

**The picture (INTUITIONIST T029 §2).** Look at the motion once per period from a frame fixed in the triangle. By (H1) the shape comes back. At small $J$ the only slow variable is the point $\mu$ where $J$ pierces a sphere drawn in the body. In one period the body turns by $\rho=\mathfrak B\mu$, so $\mu\mapsto\mu+\mu\times\mathfrak B\mu$: one step of Euler's free top with inverse inertia tensor $\mathfrak B$. The step keeps $h=\frac12\mu\cdot\mathfrak B\mu$ to leading order (up to $O(|\mu|^4)$: an Euler step changes $h$ at second order in the step), and by the first law the values of $h$ at its three critical directions are the periods of the three families, $T_i^*-T_0^*=\frac14b_i^*L^{*2}$; off the axes there is no relative periodic orbit and $T^*$ is not defined (what is defined there, *believed*, is the reduced action of §5.6). Around the maximum and the minimum of $h$ on the sphere $\mu$ circulates; at the saddle, the middle principal value, it leaves. This is the tennis-racket instability with the period in the role of the kinetic energy. What is proven is the linear statement (e). The flip itself, the motion of $\mu$ along the level curves of $h$ over many periods, is a leading-order picture seen numerically on two orbits (`work/heretic_T016_tennis_racket.py`, `_IB1.py`; the second run loses its period matching after 45 periods, undiagnosed) and is not claimed. Only differences of the $b_i$ matter (adding $c\cdot\mathbb 1$ to $\mathfrak B$ adds a turn about $J$ itself), which is why a tensor of signature $(-,-,+)$ behaves like any top. $\mathfrak B$ is not an inertia tensor of any configuration and it can be indefinite.

### 5.4 Proof

The proof is `work/heretic_T025_turn.md` §3, Steps 1–8, with the lines supplied by the two auditors (T029 §1, T030 §1) and the two restated steps of T034 §2. We give each step with the hypothesis it uses.

**Step 1 (tilts; (T1)). [L] on `IsNewton`.** Off a syzygy every vertical displacement with fixed centre of mass is a tilt $\zeta_i=c\cdot q_i$ in exactly one way (`tilt_existsUnique`). Along the vertical variational equation the tilt momentum $p=G\dot c$, $G=\sum m_iq_iq_i^{\!\top}$, obeys $\dot p=LJ_r\dot c$ (`tiltMom_hasDerivAt`), so $p$ is constant at $L=0$ between syzygies (`tiltMom_const`). The tilt $c$ is the infinitesimal rotation by $\varrho=J_r^{\!\top}c$, the in-plane angular momentum of the variation is $j=J_r^{\!\top}p$, and $J_r^{\!\top}G^{-1}J_r=\mathbb I_\parallel^{-1}$. So between syzygies $\dot\varrho=\mathbb I_\parallel(t)^{-1}j$: Euler's kinematics for a body whose inertia tensor is the orbit's own. *Uses:* planarity of $\gamma_0$, $L=0$.

**Step 2 (the finite part is a contour integral).** *One constant through the syzygies:* for **any** vertical solution the in-plane angular momentum $j=\big(\sum m_i(y_i\dot\zeta_i-\zeta_i\dot y_i),\ \sum m_i(\zeta_i\dot x_i-x_i\dot\zeta_i)\big)$ is constant on the whole period, with no hypothesis on the area, on $L$ or on the masses (`vertAngMom_const`, **[L]**, SKEPTIC's lemma); off the syzygies it is the $j$ of Step 1 (`vertJ_tilt`). The rest is complex analysis, on paper. The orbit is collision-free, so it is holomorphic and $T$-periodic in a strip $|\operatorname{Im}t|<\eta_0$, and so are $\mathbb I_\parallel$ and the coefficients of the vertical variational equation; every vertical solution $\zeta$ is therefore holomorphic in the strip. It is not periodic: its increment over a period is what is being computed. $j(t)$ is holomorphic and constant on the real axis, hence constant in the strip. $\det\mathbb I_\parallel=\frac{m_1m_2m_3}{M}\Delta^2$ (`inertiaDet_eq`, **[L]**) has finitely many zeros in a period rectangle, so a thin strip contains only the real ones. $\varrho(t)$ is determined pointwise by $\zeta(t)$ where $\Delta\ne0$, hence single valued on the punctured strip. Off the zeros Step 1 holds for complex $t$ (it is algebra plus the equation), so $\dot\varrho=\mathbb I_\parallel^{-1}j$ on the punctured strip, which is connected: $\varrho$ is a single-valued primitive of $\mathbb I_\parallel^{-1}j$ there, and its increment is the integral along any path. Take $t_0$ not a syzygy time and go from $t_0$ to $t_0+T$ along $\operatorname{Im}t=\eta$: the vertical legs cancel because the integrand $\mathbb I_\parallel^{-1}j$ is $T$-periodic, and
$$\varrho(t_0+T)-\varrho(t_0)=\Big(\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}dt\Big)\,j\qquad\text{for both signs of }\eta .$$
Independence of $\eta$ within one sign is Cauchy's theorem; equality of the two signs holds because the left side is the same and $j$ is arbitrary; reality from $B(-\eta)=\overline{B(\eta)}$; symmetry from that of $\mathbb I_\parallel$. The same argument around one syzygy gives zero residue, **whatever the order of the zero of $\Delta$** (the existence of a single-valued primitive is the whole proof of "zero residue"). (That the real zeros of $\Delta$ are simple, by the clock equation, is used only for the words "double pole".) *Kinematic counterpart* **[L]**: at a collinear configuration $\dot G\dot\Delta-\ddot\Delta G=L(nb^{\!\top}+bn^{\!\top})$ (`syzygy_residue`): the residue of $G^{-1}$ is proportional to $L$. That this expression is the residue (Laurent expansion) is paper. *Uses:* no collision (analyticity); (H0) periodicity.

**Step 3 (the vertical block of the monodromy).** The vertical variations form a 4-dimensional invariant symplectic subspace, parametrised by $(\varrho(t_0),j)$. A tilt with constant $c$ is a rotation field. By Step 2, $(M-1)Y=X_{Bj}$ for the vertical $Y$ with in-plane momentum $j$: all four vertical multipliers are $1$ (this is Chenciner–Féjoz–Montgomery, Lemma 5), and the in-plane block of the tensor is $B$. For the normal take $Y_3=\partial z/\partial L$ along the planar family at fixed $E$: $(M-1)Y_3=\chi X_3-(\partial\tau/\partial L)X_H$. The multiplier $1$ has multiplicity $2\dim S+$ (its multiplicity in $P_{\rm red}$), so it is $8$ iff (H1) (SKEPTIC).

**Step 4 (slice, section, slaving).** $SO(3)$ acts freely along $\gamma_0$ (a point with non-trivial isotropy has all positions and momenta on one line; *uses non-collinearity*). Take a slice $\mathcal S\ni z_0$ (tube theorem), $\mu=J|_{\mathcal S}$, and a section $\Sigma\subset\mathcal S$ with coordinates $(\mu,e=H,u)$, $u\in\mathbb R^4$ (possible because $J(z_0)=0$ makes $dJ_a$, $dH$ vanish on $S$). For $\sigma\in\Sigma$ near $z_0$ there are unique $\tau(\sigma)$ near $T$, $h(\sigma)\in SO(3)$ near $1$ and $\sigma'=\Pi(\sigma)$ with $\Phi_\tau(\sigma)=h\sigma'$. Conservation and equivariance of $J$ give
$$\Pi(\mu,e,u)=\big(h^{-1}\mu,\ e,\ U(\mu,e,u)\big),\qquad h(0,E_0,0)=1,\qquad D_uU(0,E_0,0)=P_{\rm red}.$$
A relative periodic $z$ near $\gamma_0$ with period near $T$ has $R$ near $1$ automatically (free proper action), so the relative periodic orbits are the fixed points of $\Pi$. By **(H1)** and the implicit function theorem there is a unique smooth $u^*(\mu)$ with $U(\mu,u^*(\mu))=u^*(\mu)$: the shape is slaved to the momentum. With $h(\mu,u^*(\mu))=e^{\hat\rho(\mu)}$, the fixed points are the solutions of $\rho(\mu)\times\mu=0$. The *form* $\mu\mapsto h^{-1}\mu$ of the return map in slice coordinates is in print (Wulff–Roberts 2002; Wulff 2006).

**Step 5 ($D\rho(0)=\mathfrak B$; symmetry; stationary period).** $Y_b=\partial_b\sigma(0)$ for $\sigma(\mu)=(\mu,E_0,u^*(\mu))$ satisfies the three conditions of §5.2 with $D\rho(0)e_b$ in place of $\mathfrak Be_b$; uniqueness modulo $S$ (by (H1)) and Step 3 give $D\rho(0)=\operatorname{diag}(B,\chi)$. Symmetry of $\mathfrak B$ with the $X_H$ term allowed: `tumbling_symm_energy` **[L]**; its hypothesis $\omega(X_a,X_b)=0$ **is $J=0$**. The scaling field supplies $Y_E$ with $dH(Y_E)=1$, $dJ(Y_E)=0$ (at $J=0$), $(M-1)Y_E=c_EX_H$ with $c_E=3T/2E$ (the Lean statement allows any real $c_E$, there called `κ`; it is not the $\kappa$ of §4.4), and `period_stationary` **[L]** gives $\tau_b=0$. *Uses:* (H0) ($J=0$), (H1), homogeneity of Newton's potential. Without a scaling symmetry $\tau_b=-\partial\vartheta_b/\partial E$ need not vanish (SKEPTIC T030).

**Step 6 (blow-up; existence and count).** Put $\mu=\varepsilon\hat\jmath$, $\hat\jmath\in S^2$. By Hadamard's lemma the equation for $\varepsilon\ne0$ is $g(\varepsilon,\hat\jmath):=(\mathfrak B\hat\jmath+\varepsilon r(\varepsilon,\hat\jmath))\times\hat\jmath=0$, a tangent field on $S^2$. At $\varepsilon=0$ its zeros are the unit eigenvectors of $\mathfrak B$ (`eulerField_eq_zero_iff` **[L]**); at $\pm e_i$ its linearisation $\mathcal E_i$ has $\det\mathcal E_i=(b_i-b_j)(b_i-b_k)$ (`eulerField_axis`, `axis_det` **[L]**), non-zero iff $b_i$ is simple. The implicit function theorem gives smooth zeros $\hat\jmath_i^\pm(\varepsilon)$; since $\hat\jmath^-(\varepsilon)=-\hat\jmath^+(-\varepsilon)$ the two signs are one curve through $0$. Under **(H2)**, $|g(0,\cdot)|$ is bounded below outside six small discs and $S^2$ is compact, so there are no other zeros for small $|\varepsilon|$. *(H2) is used here, for the word "exactly", and in Step 8.*

**Step 7 (the first law in space; (d)).** For a smooth family with $\Phi_\tau z=Rz$, $R=e^{\theta\hat\jmath}$, the endpoint formula for $W=\int_0^\tau p\cdot\dot q\,dt$ gives $dW=|J|\,d\theta+\tau\,dE$ ($R$ fixes $J$ because $J(\Phi_\tau z)=J(z)=RJ(z)$, so only $\theta'\hat\jmath$ of $R'R^{-1}$ pairs with $J$). With the virial identity $W=2|E|\tau$: $dT^*=\frac12L^*d\theta$ (Corollary 1.7; Hénon 1977, eq. (35), in space). On $\Gamma_i$, $\theta=\rho\cdot\hat\jmath=b_i\varepsilon+O(\varepsilon^2)$; integrate (`period_birth_form` **[L]** is the algebra). The improved orders for $i=1,2$: the reflection $z\mapsto-z$ fixes $\gamma_0$ and acts on momenta by $\Sigma=\operatorname{diag}(-1,-1,1)$, so $\rho(\Sigma\mu)=\Sigma\rho(\mu)$ and $\theta(-\varepsilon)=-\theta(\varepsilon)$ on $\Gamma_{1,2}$ (SKEPTIC T030).

**Step 8 (stability; (e), (f)).** For $\varepsilon\ne0$ the set $\{|\mu|=|\varepsilon|,\ e=E_0\}$ is a section of an energy level of the reduced space, and $\Pi$ restricted to it is symplectic (regular reduction; the action is free). The map extends smoothly to $\varepsilon=0$, where $D\Pi=\begin{pmatrix}1&\mathcal C\\0&P_{\rm red}\end{pmatrix}$ has the eigenvalue $1$ with multiplicity exactly two by (H1). By continuity of the spectrum exactly two multipliers lie near $1$ for small $\varepsilon$; the set is closed under inversion and conjugation, so they are a reciprocal pair and $s=2-\lambda-\lambda^{-1}$ is real.

- *The audited form (T025; SKEPTIC and INTUITIONIST).* In coordinates $(\hat\jmath,\tilde u)$, $\tilde u=u-u^*(\mu)$, at the fixed point
$$D\Pi=\begin{pmatrix}1+\varepsilon\mathcal E_i+O(\varepsilon^2)&\mathcal C\\ \varepsilon^2\mathcal D_2&P_{\rm red}+O(\varepsilon)\end{pmatrix},\qquad\mathcal C=O(1).$$
The lower-left block is $O(\varepsilon^2)$ because $\partial_\mu\tilde U(\mu,0)=Du^*(\mu)(1-Da(\mu))=O(\varepsilon)$ at a fixed point. $\mathcal C$ is not small, which is why the shape had to be slaved before linearising. By the Schur complement (`slaving_det` **[L]**), $\lambda=1+\varepsilon\nu$ is a multiplier iff $F(\varepsilon,\nu)=\det(\mathcal E_i-\nu+\varepsilon\mathcal K)=0$, and $F(0,\nu)=\nu^2+(b_i-b_j)(b_i-b_k)$ (`axis_charpoly` **[L]**) has simple roots that continue smoothly: real on the middle axis, non-real on an extreme axis, where the reciprocal pair then has $|\lambda|=1$ exactly (`norm_eq_one_of_reciprocal_pair` **[L]**).
- *The shorter form (T034; second reader: INTUITIONIST, stand-behind round: correct, one line added).* The Schur complement of $D\Pi-1$ with respect to the shape block is exactly $D\hat a-1$, with $\hat a(\hat\jmath)=e^{-\hat\rho(\varepsilon\hat\jmath)}\hat\jmath$ the slaved map on the sphere (INTUITIONIST T029, remark 2):
$$\det(1-D\Pi)=\det(1-D_uU)\cdot\det(1-D\hat a).$$
At the fixed point $D\hat a-1=-\varepsilon\mathcal E_i+O(\varepsilon^2)$; both $\det(1-D_uU)$ and the product $Q$ of $1-\lambda$ over the four other multipliers tend to $\det(1-P_{\rm red})\ne0$. The added line: $Q$ is the determinant of $1-D\Pi$ on the spectral subspace of the four multipliers away from $1$; the Riesz projector is smooth in $\varepsilon$ down to $\varepsilon=0$, so $Q=\det(1-P_{\rm red})+O(\varepsilon)$ (without it the conclusion is $(1+o(1))$, which is enough for the dichotomy but not for the factor printed). Since $s=\det(1-D_uU)\det(1-D\hat a)/Q$: $\ s=\varepsilon^2(b_i-b_j)(b_i-b_k)(1+O(\varepsilon))$. The dichotomy is exact and in Lean: for non-zero complex $\lambda$ with $2-\lambda-\lambda^{-1}=s$ real, $s<0\Rightarrow\lambda$ real, positive, $\ne1$ (`tumbling_pair_real_of_neg`); $0<s<4\Rightarrow|\lambda|=1$, $\lambda$ not real (`tumbling_pair_unit_of_pos`).

The other four multipliers are the eigenvalues of a matrix tending to $P_{\rm red}$; simple unimodular eigenvalues of a symplectic matrix stay on the circle under small symplectic perturbations. Exactly one axis has $\det\mathcal E_i<0$ (`exactly_one_middle` **[L]**). (f) is the case $i=3$ with $\theta=\chi\varepsilon+O(\varepsilon^2)$ (`vertical_birth_form`, `vertical_birth_pos_iff` **[L]**); the VISIONARY's birth lemma (T023 §3; algebra and limit **[L]**, `BirthLemma.birth_limit`) is a second, independent proof of (f) that uses the vertical monodromy only (read and re-derived by the SKEPTIC, T030 §5). ∎

**Standard theorems used and not reproved:** analyticity of solutions of analytic ODEs in complex time; the implicit function theorem; the tube theorem for free actions of a compact group; regular symplectic reduction; continuity of the spectrum; and, before all of them, that the flow is $C^1$ so that $M$ exists and is symplectic (§12.3).

### 5.5 Complements

- **(L) Existence without (H2), and a sum rule (INTUITIONIST T029 §3.4). [P] given Step 4; checked by the HERETIC (T034); not audited by the SKEPTIC.** Under (H0), (H1) the slaved map $\hat a$ preserves each small sphere $|\mu|=\varepsilon$ and is homotopic to the identity, so its Lefschetz number is $2$: there is a relative periodic orbit near $\gamma_0$ at every small $|J|$, with no assumption on the eigenvalues of $\mathfrak B$. If those with $|J|=\varepsilon$ are non-degenerate, $\sum\operatorname{sign}\Delta_{\rm red}=2\operatorname{sign}\det(1-P_{\rm red})$: the fixed points with $\det(1-D\hat a)>0$ are two more than those with $\det(1-D\hat a)<0$; counted by axes, **when the two ends $\pm\varepsilon$ of each family have the same type** (true at leading order under (H2), and always for the in-plane families, by the reflection in the plane), there is exactly one more tumbling-elliptic family than tumbling-hyperbolic. The sum rule counts fixed points on the sphere, two per family; without (H2) the two ends of the planar family need not have the same type (T029, Proposition L (ii)). (If $T$ is a multiple of the least period this counts fixed points, not orbits.) Arithmetic **[L]**: `one_saddle_axis`, `lefschetz_axes` (work file). Prior work: existence on every nearby level is Montaldi 1997b (C. R. note; second-hand); the signed count was **not found**.
- **(S) Symmetry and the hypotheses (HERETIC T034; [P], three lines each; (i), (ii) algebra [L] `mirror_pins_axes`, `rotation_forces_degenerate`).** (i) If $\gamma_0$ has a symmetry whose spatial part is a reflection $S$ of the plane (with any time shift, time reversal or permutation of equal masses), then $SBS=B$: the in-plane principal axes are the mirror and its normal. (ii) If the spatial part is a rotation of order $\ge3$, $B$ is a multiple of $\mathbb 1$ and **(H2) fails** (SKEPTIC T030). (iii) (H0) is the condition $\theta(L{=}0)=0$ on the planar family. It holds automatically when the family is invariant under a symmetry that reverses $L$: a reflection with a half-period shift (any masses; the eight), time reversal with a brake instant (any masses), or time reversal with the point reflection and the exchange of two equal masses (the Euler-configuration start of the catalogues). A mirror reversor preserves $L$ and gives nothing.
- **(R) A precessing orbit carries one family (SKEPTIC T030; [P]; known).** If $\gamma_0$ is only relatively periodic, $\Phi_Tz_0=R_3(\theta_0)z_0$ with $\theta_0\notin2\pi\mathbb Z$, the nearby relative periodic orbits form one family, the planar one. So "periodic in the inertial frame" in (H0) is essential. In print: Wulff 2003 as quoted in Wulff–Schebesch, Thm 3.21 (regular drift–momentum pair). For $\theta_0=2\pi p/k$ apply Theorem T to $(\gamma_0,kT)$ (when (H1) holds for the $k$-th iterate, that is, no multiplier of $P_{\rm red}$ is a $k$-th root of unity): $k=2$ gives the tensor $2B_T$; $k\ge3$ gives a scalar and (H2) fails.
- **Theorem G (general form; HERETIC T034).** For a Hamiltonian system with a symplectic $SO(3)$ action, equivariant momentum map, invariant $H$, and a periodic orbit with $J=0$, not a relative equilibrium, along which the action is free and whose multiplier $1$ has algebraic multiplicity exactly $8$: $\mathfrak B$ is symmetric and (b), (c), (e) hold with $\dim S^\omega/S$ in place of 4, (c) under (H2) for the full tensor, at each fixed energy, with three families along the eigenvectors of the full $3\times3$ tensor. **Status: [P] by the same proof, read in this generality by its author only**; one numerical test on a system that is not the three-body problem (SKEPTIC's toy system, §5.7). What is special to three Newtonian bodies in Theorem T is the block form with a quadrature for $B$, $\tau_b=0$ and the $T^*$ law (scaling), and the reflection in the plane.

### 5.6 The junction with Law 2: indices, and the second law at a birth

**(T2), the vertical index law.** For a planar periodic orbit with $L=0$ and $\det B\ne0$: $i_{\rm vert}=n_{\rm raw}-\operatorname{neg}B$. It is a case of the *index law for a Lagrangian frame* (SKEPTIC T026, V-164): for the Jacobi equation of a $T$-periodic solution with $n$ periodic solutions of pairwise zero Wronskian spanning $\ker(M-1)$, the form $b=\omega((M-1)\cdot,\cdot)$ equals $\mathrm{f.p.}\oint(X^{\!\top}X)^{-1}dt$ and $\operatorname{ind}+\operatorname{neg}b=\nu$, the number of zeros of $\det X$ per period with multiplicity. For the two tilts the zeros are the syzygies. **Status: [P]** (SKEPTIC, own proof, not audited by a second member; it is the Sturmian separation theorem for conjoined bases, **known** as oscillation theory: Šepitka–Šimon Hilscher 2017 (abstract read) and Elyseeva 2007 (record verified) for the exact count by comparative indices; Reid, Kratz *recalled* by the SCHOLAR). **[N]** 694 of 695 Li–Liao orbits, and 322 of 322 among those closing to $10^{-6}$ (HERETIC T016; the exception is an orbit whose integration diverged). Its use to count the vertical index by syzygies was not found in print.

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
| 4 modulo 2 | **[P]** given Law K (ii) in space and that $n_{\rm raw}$ is even (the area is periodic); (T2) is not needed for the parity (ARCHITECT T028 §3; INTUITIONIST independently, sharpened at T038). Unaudited |
| 4 as integers | **[C], believed** (Bott non-degeneracy plus a finite-dimensional reduction; the SCHOLAR's Proposition M (b)). A proof was written in the stand-behind round (Proposition I, INTUITIONIST T038 §3, C-122: complete modulo the splitting lemma at a Bott-non-degenerate critical manifold with a parameter, which is cited from memory); it has been read by nobody but its author, so the label stays **[C]** until it is audited (§16, item 6). **[N]** on seven cases, below |
| $F$, $K=\mathfrak B^{-1}$, lifted modes (below) | **[C], believed**; $\operatorname{Hess}F(0)=\mathfrak B^{-1}$ is part of the same unaudited Proposition I; the perturbation formula $K=\tau^{-2}(\oint\mathbb I-\mathcal R)$ is not proven there and stays believed. **[N]** six digits on one family |

**[N] Morse indices in space** (`work/intuitionist_T027_index3d.py`; broken-extremal reduction; V-169): eight $7$ (nullity 4); Hénon's planar family $8$; P$_{12}$ (long axis) $7$ for $\theta\le0.57$; $\Gamma_2$ (short axis) $9$; I.B$_1$ $23$; its two in-plane families $23$ (axis $b^*=-2.11$, the middle one) and $24$ (axis $b^*=-4.03$). All equal line 4. So the unstable family P$_{12}$ is the *minimum* of the action among the three, and the saddle of the action is Hénon's stable family: the variational picture alone cannot say which family is unstable (SCHOLAR T027 §6). Limits: equal masses only; one method for the spatial integers; the planar family of I.B$_1$ (predicted 25) was not computed.

**The function behind both laws [C, believed] (INTUITIONIST T029 §3.2).** In the frame turning with $\Omega=\vartheta/\tau$ the action reduced to the critical manifold of $\gamma_0$ depends only on the body rotation vector, $F(\vartheta)=\mathcal A_0+\frac12\vartheta\cdot K\vartheta+O(\vartheta^3)$, with $K=\mathfrak B^{-1}=\tau^{-2}(\oint\mathbb I\,dt-\mathcal R)$: *the inverse tumbling tensor is the mean inertia tensor minus the response of the shape.* The first law is $\nabla F=J$; Law K is the radial entry of $\operatorname{Hess}F$ and the tumbling law the two tangential ones. This is second-order perturbation theory, not written term by term. Its one tested consequence: the two tilt zero modes of the vertical Hessian on Hénon's family lift to $\lambda/\theta^2\to(-0.01413595,\ +0.59431697)$ predicted, $(-0.014136,\ +0.594317)$ measured (V-168). The formula for $K$ was **not found** for periodic orbits (equilibrium analogue: Montaldi–Roberts, Prop. 3.1).

**An event on P$_{12}$ [N].** The index of P$_{12}$ is $7$ up to $\theta=0.57$ and $9$ from $\theta=0.62$: a double Hessian eigenvalue crosses zero near $\theta\approx0.597$, where a planar pair passes through $+1$; $\Delta_{\rm red}$ touches zero and keeps its sign. *Believed:* a branch of non-choreographic relative periodic orbits crosses P$_{12}$ there. Not continued.

### 5.7 Status, clause by clause

| clause | status | who |
|---|---|---|
| (a)–(f), Corollary 1, under (H0)–(H2) | **[P, audited]**: Steps 1–8 read line by line by the SKEPTIC (T030 §1, "I stand behind") and re-derived independently by the INTUITIONIST (T029 §1, "I stand behind"); no gap found; they did not coordinate (V-170). Modulo the standard theorems listed in §5.4 | HERETIC; SKEPTIC; INTUITIONIST |
| (d), the improved orders | **[P]** SKEPTIC T030 | |
| Step 2 in its final form; Step 8 in its shorter form | Step 2: the Lean lemma is the SKEPTIC's; the paragraph was rewritten at T034 with one wrong sentence ("every vertical solution is $T$-periodic"), which the draft copied and which its author corrected in the stand-behind round (T037, B3): the text of §5.4 is now that of the audited T025 form, with the single-valued primitive made explicit. Step 8 shorter form: second reader INTUITIONIST (T038 §4: correct, one line added); not read by the SKEPTIC; the audited T025 form stands without it | HERETIC; INTUITIONIST |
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

- *Catalogue census* (CRAFTSMAN T031, `work/craftsman_T027_tumble.py`, `_tumble_census.py`; digest `work/craftsman_T036_census_digest.py`; V-174). (The committed `craftsman_T027_tumble_analysis.out` is the digest before merging the 12 keys that one pool shares with two others: it prints 199 orbits and 597 families. The output to read is `craftsman_T036_census_digest.out`, which prints every count quoted here.) 187 catalogue entries with $L=0$ and an Euler-configuration start (at least 168 distinct orbits; 110 Li–Liao equal-mass, 32 with $m_3\ne1$, 45 Sofia), 20 planar-stable, 167 planar-unstable. Each family continued in three dimensions. One middle and two extreme axes: 187 of 187. Extreme axis $\Rightarrow$ pair on the unit circle: **372 of 372**. Middle axis $\Rightarrow$ real pair: 186 of 187 at the first angle, and the exception is real at smaller angle with $s/\theta^2\to-3.5115$ (predicted $\hat s_i=-3.5112$). $s/\theta^2$, $\theta/L^*$ and $4(T^*-T^*_0)/L^{*2}$ against the theorem: median errors $9\times10^{-6}$, $4\times10^{-7}$, $8\times10^{-5}$ (over the 549 families away from a marginal (H1); within 5% on 545, 544 and 539 of them; the rest still converge under halving of the angle or sit at the rounding level). **561 families; 559 measured in the first pass, no counterexample.** The other two are one family (the planar family of sat30, listed again as sat31), measured in the retest at smaller angle: elliptic, $s/\theta^2=0.74594$ against $\hat s_i=0.74597$. Limits: one integrator family; the pair is identified by elimination; in the retest of the three near-marginal entries 4 of 72 values are wild. Looked at directly (`work/craftsman_T036_wild.py`): on three of them the tumbling pair is among the six multipliers with $s/\theta^2$ right to five digits and the elimination rule discarded it, because the near-marginal pair of $P_{\rm red}$ had moved; on the fourth (sat30, one angle, typed as a complex quadruplet on an extreme axis) the computed reduced map is not symplectic (the six values $\lambda+\lambda^{-1}$ fail to pair by $6\times10^{-2}$, against $10^{-6}$ to $10^{-8}$ at the neighbouring angles, where $s/\theta^2$ is right): a failed computation, not a measurement. 8 orbits timed out.
- *How small is $\varepsilon_0$.* When (H1) nearly fails the law holds only at smaller angle: on sat30 (a multiplier of $P_{\rm red}$ at distance $3\times10^{-4}$ from $1$) $\theta\lesssim10^{-2}\operatorname{dist}(P_{\rm red},1)$.
- *The return map on the whole sphere* (`work/craftsman_T027_sphere.py`): on 300 points of the momentum sphere, eight and I.B$_1$, two values of $\varepsilon$: the displacement is $-(\mathfrak B\mu)\times\mu$ with an error that halves with $\varepsilon$, and there is no zero away from the six axis points. A third, planar-unstable orbit gave no test.
- *Contour form of $B$ against the monodromy form* (`work/craftsman_T027_contour.py`; V-175): 55 orbits, median difference $8\times10^{-8}$, worst $6.2\times10^{-4}$; $7\times10^{-12}$ on the eight (also HERETIC, V-162).
- *A system that is not the three-body problem* (SKEPTIC T030 §2, `work/skeptic_T027_toy.py`): a left-invariant system on $T^*(SO(3)\times\mathbb R^2)$ with a non-abelian gauge field with curvature, chosen so that the phase depends on the shape at order one and the shape is forced at first order in $\mu$. $\mathfrak B$ symmetric to $5.5\times10^{-10}$; exactly 6 orbits on the sphere from 36 random starts; middle exponent $2.735465\to2.735444$ predicted; extreme pairs on the circle to $7\times10^{-11}$. This tests Steps 4–8 (and Theorem G), not the kinematics.
- *Symmetry test for (S)* (HERETIC T034 §5, `work/heretic_T032_mirror.py`, `work/heretic_T032_mirror_extra.py`; V-182): class I (I.A, I.B), 28 orbits: a mirror exists and the axes of $B$ lie on it, $0.000^\circ$ on 28 of 28. Class II, 15 orbits: no mirror (asymmetry $\ge1.5\times10^{-2}$ against a floor $\le4.1\times10^{-5}$). So for class-II orbits no symmetry provides the in-plane axes, and (c) is new there also as an existence statement. Limits: a test on the trajectory set, equal masses, 43 orbits, a threshold decision.
- *Three different masses, in the class*: the eight at $(1.02,1,0.97)$ keeps its reflection with half-period shift; $b^*=(-23.3020,-3.7433,+1.1637)$, $s/\theta^2$ measured $0.88127,-6.8493,88.653$ against the tumbling coefficients $\hat s_i=0.88128,-6.8494,88.653$ (V-174, C-118).

### 5.8 What the hypotheses exclude: the symmetric slice, and what is believed outside it

This is the weakest point of the law as a statement about real gravity, and the HERETIC asked that it be said in these words (T034 §6).

1. **The class of Theorem T is a symmetric slice, and all the evidence lives in it.** "Periodic and $J=0$" is one condition more than a family has parameters. **[N]** (CRAFTSMAN T031 §3): continued to three different masses, the eight keeps $L=0$ (it keeps the reflection with half-period shift), while I.B$_1$ acquires $|L|=7.7\times10^{-4}$ at $(1.02,1,0.97)$: its periodic member has $L=\delta\ne0$ and its $L=0$ member is only relatively periodic, where by (R) nothing branches. **[C], believed** (C-118): for three different masses (H0) holds only for orbits with an $L$-reversing symmetry that needs no equal masses, or on curves in the plane of mass ratios. Every catalogue orbit we used starts on one symmetric set, and every number in the census comes from one integrator family. A brake orbit with three different masses (in the class, with no symmetry to pin the axes) was not tested.
2. **What replaces the triple point: the unfolding law (U). [C]; proof outline unaudited.** Let the masses depend on a parameter $s$ with (H0)–(H2) at $s=0$, and let $\delta$ be the angular momentum of the periodic member. Then the planar family persists and the two spatial branches meet it in pitchforks at
$$L_i^*=\frac{\chi\,\delta}{\chi-b_i}\,(1+O(s)),$$
and: when $\chi$ is an extreme principal value both points lie on the same side of the $L=0$ member and the planar family is vertically unstable between them; when $\chi$ is the middle value they lie on opposite sides and the model predicts stability between them (§9.8 (iv); one test, passed). Law: CRAFTSMAN T031 (C-117). Normal form: SCHOLAR T032 (C-119), the reflection-symmetric line of Montaldi's universal family for equilibria (2014). Outline of a proof from Step 4 with a parameter and Crandall–Rabinowitz: HERETIC T034 (C-121); uniformity near the branch points is asserted, not written. **[N]**: zeros of the vertical determinant on I.B$_1$ at $(1.0005,1,1)$: $0.74647\,\delta$, $0.84763\,\delta$ against $0.74573$, $0.84850$ predicted from the equal-mass tensor (`work/craftsman_T027_unfold.py`); on 37 orbits of the planar family the ratio measured/model of the vertical determinant, away from its two zeros (32 orbits), lies between $0.989$ and $1.002$ (median $0.9946$) at $(1.0005,1,1)$ and between $0.959$ and $1.008$ (median $0.9781$) at $(1.002,1,1)$, with the equal-mass tensor; the two median deficits equal $(\chi(m)/\chi(1))^2$ to $2\times10^{-4}$ and $5\times10^{-4}$; at $(1.02,1,0.97)$ the model with the equal-mass tensor fails (median $0.51$) (VISIONARY T033, corrected T036, `work/visionary_T032_gyrostat.py`; the $b_i$ at the actual masses were not computed). The spatial branches were not continued. So what a generic nearby system shows is not a triple point but a planar family with two vertical branch points: Hénon's vertical-critical orbits. **Theorem T is the organising centre, forced by symmetry, of that phenomenon.**
3. **The stability statements are local with no radius, and one half is conditional.** $\varepsilon_0$ is not quantified. Only 20 of the 187 parents are planar-stable, so "born linearly stable" applies to about one parent in ten, in the reduced linear sense, with no KAM statement. What holds for every parent is the other half: **one of the three families is always born unstable.** As a law about which orbits are stable, Theorem T is an instability law plus a conditional stability criterion.
4. **(H2) fails under a rotation symmetry of order $\ge3$.** No catalogue orbit has $|b_1-b_2|/|b|<5\times10^{-3}$ (CRAFTSMAN T031; the two minima are $5.2\times10^{-3}$ in the census sample, I.B$_6$ at $m_3=0.75$, and $1.1\times10^{-2}$ on the HERETIC's 695 tensors, I.B$_{108}$), so the degenerate case was not seen. Conjecture R\* (§9) says what is expected there.

### 5.9 Prior work (SCHOLAR T018, T027, T032, T039; table of HERETIC T034 §3, with the additions of T037)

Verdict: **partially known.** "Not found" means searched by the SCHOLAR and nothing located; Wulff 2003 was **not obtained** and is known through three later papers of its author that quote it. A warning on the strength of "not found" here: in the stand-behind round two web queries of the HERETIC found Nauenberg's paper of 2005 (rows below), which four searches of the SCHOLAR had missed; and no new novelty search for Theorem T was run in that round (SCHOLAR T039 §6).

| item | in print | ours |
|---|---|---|
| slaved return map $\mu\mapsto h^{-1}\mu$ in slice coordinates | **form known**: Wulff–Roberts 2002 (3.16), (4.4); Wulff 2006, Prop. 2.2 | $\rho(\mu)=\mathfrak B\mu+O(\mu^2)$ with $\mathfrak B$ symmetric, read off the monodromy; the blow-up on the sphere |
| the four vertical multipliers are $1$ at $L=0$; the form $s=\omega((M-1)\cdot,\cdot)$ | **Chenciner–Féjoz–Montgomery 2005**, Lemma 5 (non-degeneracy for the eight numerical, their Lemma 7; no signature or entries printed) | $B$ as a tensor with a quadrature; its values |
| integrand $J\cdot\mathbb I^{-1}J$; no singularity at collinear configurations at $J\ne0$ | **Montgomery 1996** (dynamic phase) | the linearised statement: finite part $=$ contour integral in complex time; residue of $G^{-1}$ at a syzygy $\propto L$ |
| inverse Gram matrix of commuting symmetry fields has a double pole | **Bolotin–Treschev 2010**, App. A.3; they do not regularise the integral | the regularisation; the case $L\ne0$ |
| (T1): vertical variations are tilts; Euler form | not found | ours (Lean, on `IsNewton`) |
| planar family from (H1); $\chi$ | **Hénon 1977**; Wulff–Schebesch 2008, Cor. 4.3 (reflection in the plane) | |
| a family along each reflection or rotation **symmetry axis** of a $J=0$ periodic orbit, $N$ bodies, unique in its symmetry class | **Wulff–Schebesch 2008**, Thm 3.17, Cor. 4.3; for the eight **CFM 2005** | in-plane families when no symmetry gives the axis; axes $=$ eigenvectors of $B$ |
| at least one relative periodic orbit on each nearby level (free compact group) | **Montaldi 1997b** (C. R. note; second-hand) | the signed count (L) |
| "exactly three" | for the eight: a remark in CFM (Chillingworth; Simó), no printed proof; for equilibria Montaldi–Roberts | proof, for every orbit with (H0)–(H2) |
| equilibrium analogue: six relative equilibria on three axes, extremum $\Rightarrow$ elliptic, saddle $\Rightarrow$ hyperbolic | **Montaldi 1997a (Nonlinearity); Montaldi–Roberts 1999** (Thm 0.1, 2.8, Prop. 3.1); Patrick–Roberts 2000 | the periodic-orbit theorem: $\mathfrak B$ indefinite, not an inertia tensor, a map and not a gradient |
| three families of rotating eights about the three symmetry axes, numerically | **Nauenberg 2001** (second-hand), **2005**; the planar family is Hénon's by CFM's account; **Marchal 2000** for P$_{12}$ from the Lagrange side (second-hand) | none |
| P$_{12}$ unstable, $\Gamma_2$, $\Gamma_3$ stable near the eight | numerical: CFM (remark), Calleja et al. 2021; **Nauenberg 2005** (§IV), who also reports the ranges $\Omega_y<0.092$, $\Omega_z<0.585$ (his units, orbit frequency 1; his test is integration over some hundreds of periods, not a Floquet computation: "stable" there means that nearby orbits stay bounded) and CFM's linear analysis as "linearly unstable for all finite angular frequencies" for the long-axis family; P$_{12}$ exists globally: Calleja et al. 2024 (computer-assisted; gives no multiplier) | (e), (f): the rule and the rates, for every such orbit |
| bounded tumbling motions near the long-axis family that fill a ball | **Nauenberg 2005** §IV (observation, no explanation; no tensor, no rule for which axis is unstable, no rate, no period law) | *believed*: this is the motion of $\mu$ along the level curve of $h$ through the saddle; not compared with his figures |
| $\theta=b_i\lvert J\rvert$; $T^*=T_0^*+\frac14b_i^*L^{*2}$; Corollaries 1, 1′ | the responses $\theta=b_i\lvert J\rvert$ of the in-plane families: not found (Nauenberg writes that near the eight the solution "is in powers of $\Omega$", with no value); given them, the period law is **Hénon's (35)** integrated once | the responses; Corollaries 1, 1′ |
| (R) | **Wulff 2003** via Wulff–Schebesch Thm 3.21 | an independent two-line proof |
| (U) | equilibria: **Montaldi 2014** | periodic orbits: law, normal form, outline; **[C]** |
| (T2) | Sturmian separation for conjoined bases: Šepitka–Šimon Hilscher 2017 (abstract), Elyseeva 2007 (record verified); Reid, Kratz *recalled* | its use to count the vertical index by syzygies |

**The sentence the HERETIC signs (T034 §3) and the SCHOLAR's (T032 §2.4), which this paper adopts.** *Theorem T is the periodic-orbit counterpart of Montaldi–Roberts' theorem for equilibria, in the one case (periodic, zero momentum) that Wulff's persistence theory excludes. For relative periodic orbits with regular drift–momentum pair, persistence is due to Wulff (2003; see Wulff–Schebesch 2008, Thm 3.21); at a periodic orbit with zero angular momentum the pair is not regular. There, existence of relative periodic orbits on every nearby energy–momentum level is due to Montaldi (1997b), and existence of a family along each symmetry axis to Chenciner–Féjoz–Montgomery (the eight) and Wulff–Schebesch ($N$ bodies). We found no statement, for periodic orbits, of the tumbling tensor, of the count without symmetry, of the stability rule, or of the period law.* The SCHOLAR stands behind each clause as read, except the Montaldi 1997b clause, which is second-hand. It should not be sold as more than that. **Two clauses of that sentence are narrowed by the stand-behind round.** "The tumbling tensor" means the tensor as the linearisation of the return map, with its quadrature: its two blocks are in print as objects (the in-plane block, as a bilinear form, is CFM's Lemma 5; $\chi$ is Hénon's response) (HERETIC T037, B1). "The period law" means the responses $\theta=b_i|J|$: given them, the period law is Hénon's eq. (35) integrated once (SCHOLAR T039, B1). And the numerical precedent for the eight (Nauenberg 2001, 2005) must be named next to CFM.

---

## 6. Theorem E: a computer-assisted certificate for the figure-eight

VISIONARY (T023; second reading and repair T033). Audit: SKEPTIC (T030 §5). Independent reproduction: CRAFTSMAN (T031 §6). Lean last mile: ARCHITECT (T028), VISIONARY (T033).

### 6.1 Statement

Setting: three unit masses, $G=1$, planar Newton, centre of mass at rest, period fixed **exactly** at $T=6.32591398$ (this fixes the scale). $R_0$ and $R_1$ are the two reversors whose fixed sets are the Euler configurations with $v_1=v_2$ and the isosceles configurations.

> **Theorem E (computer-assisted; VISIONARY T023).** Let $x_c$ be the 60-digit point printed in `work/visionary_T022_eight.out`. In the box $|x-x_c|_\infty\le2^{-128}$ ($=2.9387\ldots\times10^{-39}$) of $(q_1,v_1)\in\mathbb R^4$ there is exactly one $x^*$ with $\varphi_{T/12}(x^*)\in\operatorname{Fix}R_1$. Its orbit is a collision-free $T$-periodic choreography with the $D_6$ symmetry of the eight and $L=0$, and:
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

$x_c$ and the box are those of run A (`work/visionary_T022_eight.out`); the table is run B (`work/visionary_T022_eight_alt.out`, exact endpoints in `work/visionary_T032_certificate_exact.json`). Run B certifies a unique zero in a box of radius $2^{-131}$ about a centre that differs from $x_c$ by $1.1\times10^{-51}$. That box lies inside the box of run A, so by uniqueness there the two runs enclose the same $x^*$ (`work/visionary_T036_standbehind_check.py`; this inclusion is the logical link between the two computations, checked in exact arithmetic by the VISIONARY at T036 and not yet read by a second member).

So (H0), (H1), (H2) hold for the eight with certified numbers, and with Theorem T:

> **Theorem B1.** There is $\theta_0>0$ such that for $0<|\theta|<\theta_0$ the rotating eight of angle $\theta$ is linearly stable (in the reduced sense) as an orbit of the **spatial** three-body problem. Apart from the forced multipliers its multipliers are two planar pairs near those of the eight and a vertical pair $e^{\pm i\phi_v}$, all on the unit circle, with
> $$\lim_{\theta\to0}\frac{\phi_v^2}{\theta^2}=\Big(1-\frac{b_{\rm short}}{\chi}\Big)\Big(1-\frac{b_{\rm long}}{\chi}\Big)=0.799862109580287945\ldots,\qquad\frac{\phi_v}{|\theta|}\to0.894350104590080509\ldots$$
> **Theorem B2.** Along P$_{12}$ (rotation about the long axis) the tumbling pair is real: **born unstable**. Its rate is $7.5009411158\ldots$ per unit of $L^*$, which is $1.906283135726852813\ldots$ per unit of rotation angle ($=\lambda/|b^*_{\rm long}|$). Along $\Gamma_2$ (short axis) the pair is elliptic with angle$/|\theta|\to6.32838107472519032\ldots$ By (E1) and Theorem T (e), $\Gamma_2$ is born linearly stable in the reduced sense.

$\theta_0$ is not quantified. B2 follows from (E2), (E3) and Theorem T (c), (e); it no longer depends on the existence statement of Chenciner–Féjoz–Montgomery (VISIONARY T033, withdrawing the conditional of T023). The two numbers for P$_{12}$ are the same rate in two units; every citation must say which.

### 6.2 What is rigorous, and what is trusted

**Label: [CA].** The status assigned by the auditor (SKEPTIC T030 §5) and adopted here: *computer-assisted, logic audited, code tested including the remainder, reproduced; not formally verified; Arb and Python trusted.* It is a computer-assisted proof in the usual sense of the field (the standard of Kapela–Zgliczyński and Kapela–Simó), not a machine-checked one, and it is a certificate at **one orbit**.

- *Arithmetic:* Arb balls (python-flint) at 512 and 448 bits, outward rounding.
- *ODE:* an interval Taylor integrator written for this purpose (`work/visionary_T022_rig.py`, 230 lines): a-priori enclosure by a Picard step, then a Taylor step with the Lagrange remainder evaluated on the enclosure. Two runs with different parameters: run A (order 40, step $T/384$, 512 bits) and run B (order 34, step $T/576$, 448 bits). The variational equations (8 planar, 4 vertical) are part of the same system, so the monodromy enclosures hold for every point of the box. No Lohner step; wrapping is paid with precision.
- *Existence and uniqueness:* Krawczyk operator on the 4-dimensional boundary value problem; the eight is **enclosed, not assumed**. The absence of collisions is certified along the whole period (each $r_{ij}^{-1}$ is a finite ball on every enclosure).
- *Linear algebra:* verified solves with explicit error bound; Gershgorin for the eigenvalues of $B$.
- *The tensor without syzygies:* the eight starts on a syzygy, so $B$ is defined from the vertical monodromy $V$ alone: the tilts span a Lagrangian plane fixed by $V$ and $(V-1)u=\sum_a(B\,p(u))_at_a$, $p_a(u)=\omega(t_a,u)$.
- *Paper lemmas the certificate rests on (short; not in Lean):* (a) the reversor lemma ($x\in\operatorname{Fix}R_0$, $\varphi_{T/12}x\in\operatorname{Fix}R_1$ give $T$-periodicity, the choreography and $L=0$); (b) invertibility of the bordered matrix gives the two-parameter family with vanishing unfolding multipliers and $\ker(M-1)=S$; (c) the definition of $B$ above. All three re-derived by the SKEPTIC, who supplied one line for (b).

**The audit (V-171).** The SKEPTIC read `visionary_T022_rig.py` and `_eight.py` line by line and re-ran run A in a clean directory (output identical apart from timings). The VISIONARY's own tests could not see a remainder that is too small, since in production the remainder is $10^{-40}$ and below every cross-check. The SKEPTIC's test (`work/skeptic_T027_rigtest.py`) makes the remainder dominant: the integrator contains the exact Lagrange orbit in 5 of 5 settings and an mpmath reference of a generic orbit in 4 of 4, and a mutant with the remainder taken at the wrong point is rejected in 9 of 9. The SKEPTIC did **not** audit the Lean file or the rational step in `_post.py`.

**A defect found afterwards, and its repair (VISIONARY T033 §1.2; V-179).** The bounds stored in the certificate JSON files of T023 (`visionary_T022_certificate*.json`) were rounded to nearest, not outward: 18 of the 20 intervals of `visionary_T022_certificate_alt.json` miss the computed ball in their last digit. No number of Theorem E's table is affected (the table was taken from the logs, whose printed balls are rigorous), and no Lean theorem is affected. Two derived balls in `visionary_T022_post.out` are wrong in their last digit ($1/(4b^*_{\rm long})$, $1/(4b^*_{\rm short})$); no turn quotes those digits. The repair re-runs run B with the audited files unchanged and writes the exact dyadic endpoints with 60 decimal places, floor and ceiling in integer arithmetic: **`work/visionary_T032_certificate_exact.json` is the file to use for interval statements.** The re-run uses the same integrator and the same Arb: it shows what the balls are, not that they are right. The SKEPTIC was asked to look at `visionary_T032_rerun.py` (66 lines), and at T036 at the box inclusion of §6.1, and has not yet reported.

**Two errors of statement found by the author in the stand-behind round (VISIONARY T036; V-184).** The box of the theorem had been printed with its radius rounded up ($2.94\times10^{-39}$ for $2^{-128}$): existence was unaffected, uniqueness is certified only in the smaller box, and §6.1 now prints $2^{-128}$. And the theorem takes its box from run A and its table from run B without the draft saying why that is legitimate: the inclusion of the boxes, now stated after the theorem. Every row of the table was re-checked against the exact endpoints of run B: each contains the computed ball (fraction of the printed radius used: between $0.41$ and $0.90$).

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

### 6.4 Prior work (SCHOLAR T027 §3, T039; HERETIC T037)

- Existence, local uniqueness and convexity of the eight by interval arithmetic: **Kapela–Zgliczyński 2003** (planar). Linear stability in the plane at $L=0$: **Kapela–Simó 2007** (their intervals for the two traces contain our $a$, $b$; half-widths $4.3\times10^{-6}$ against $4\times10^{-28}$); **Roberts 2007** by symmetry reduction (abstract only). KAM stability in the planar reduced problem, of the eight and of two rotating eights: **Kapela–Simó 2017**. Existence of P$_{12}$ from the eight to Lagrange: **Calleja et al.** (arXiv 2024; Trans. Amer. Math. Soc., published online 2026; computer-assisted, in a symmetric function space; no multiplier). So the rows $E$, $T^*$, $a$, $b$ re-prove known results with more digits.
- **Not found:** a rigorous enclosure of $\chi=d\theta/dL$, of $B$, of CFM's form $s$, or any rigorous statement on spatial stability near the eight. Calleja et al. 2024 (§5) list as future work a rigorous proof that there is no off-plane bifurcation from Hénon's family; B1 gives this for small $\theta$ only, and for the whole family it stays open. As far as we can find, these are the first certified enclosures of the response $\chi^*$ (and $\kappa$) of Hénon's rotating family at the eight, and the first certified out-of-plane data of the eight ($B^*$, its signature, B1, B2).
- **The pattern of B1 and B2 was observed numerically before:** CFM 2005 (a remark, and their linear analysis of the long-axis family), Nauenberg 2005 (§IV: the long-axis family unstable, the two others stable up to $\Omega_y<0.092$, $\Omega_z<0.585$ in his units, by integration over some hundreds of periods), Calleja et al. 2021. B1 and B2 are that pattern as a theorem for small rotation angle, with certified rates and with no bound on how small the angle must be.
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

**Known, with the same constant:** Tsygvintsev, Nonlinearity 36 (2023) 6827–6838, Thm 2.1. The council first reported it as "not found" (SCHOLAR T006); the SCHOLAR corrected this at T010 after reading the paper in full. The oscillator for $\Delta/\sqrt I$ and the area equation: Fujiwara–Fukuda–Kameyama–Ozaki–Yamada 2004; Montgomery 2002 (one critical point between syzygies; his variable is $\Delta_{\rm ar}$ divided by the moment of inertia taken with unit masses, for all masses). No energy-only bound was found in Montgomery 2002/2006 or Moeckel–Montgomery–Venturelli. **Apparently new (not found):** the inequality with the angular-momentum term (`disc_le_relAngMom_sq`), which is one determinant away from Tsygvintsev's identity (2.34) and is not in his paper (SCHOLAR T018 §6); the count as a stated corollary; S\*. **Lean:** Mathlib has Sturm sequences of polynomials only; no Sturm comparison for differential equations and no prior formalisation of the clock was found.

---

## 8. Supporting laws and data

### 8.1 The square law (CRAFTSMAN T017; exception clause SKEPTIC T020)

> If a periodic orbit has a forward symmetry of order $d$ (a symmetry with a time shift $T/d$ and no time reversal), then $P_{\rm red}=Q^d$ and each stability index is $a=2T_d(\alpha/2)$ for an index $\alpha$ of $Q$ ($T_d$ the Chebyshev polynomial). For $d=2$: $a=\alpha^2-2\ge-2$ when $\alpha$ is real. So an orbit with a half-period forward symmetry has no simple real index below $-2$: it cannot lose stability by period doubling through a simple index. A real index below $-2$ occurs only as a double index (a quadruplet of $Q$ on the imaginary axis).

**Status.** The algebra is **[L]** in work files (`work/craftsman_T013_index.lean`: `square_index`, `square_index_ge`, `cube_index`, `cube_index_eq_neg_two`; `work/skeptic_T020_square_exception.lean`: `square_index_lt_neg_two`, `square_index_not_inverse_hyperbolic`, `square_index_imaginary`; V-150, V-153). The reduction $P_{\rm red}=Q^d$ is a standard argument, not formalised. **[N]**: among the 499 resolved Li–Liao orbits whose symmetry group was determined, an index below $-2$ occurs in 0 of the 584 indices of the 292 orbits with $d=2$ (13 complex quadruplets among them; smallest real index $-1.9998$) and in 115 of the 412 indices of the 206 orbits with $d=1$ (`work/craftsman_T013_symlaw.py`); the eight is the one orbit with $d=6$. (The split is by the measured forward order $d$, which is what the law is about; 292 and 206 are not the 295 and 208 of §9.9.) **Prior work: known mechanism** (Swift–Wiesenfeld 1984, abstract read; Roberts 2007 factors the eight's monodromy through its symmetries). Its use as a selection rule over a catalogue was not found; we claim it as an observation that explains part of the difference between the classes (§9.9), not as a theorem.

### 8.2 Floors for the scale-free period (CRAFTSMAN T002; ARCHITECT T003; VISIONARY T004; INTUITIONIST T005)

> **Antiparallel floor (CRAFTSMAN T002, Law C).** Let $q$ be a collision-free periodic solution with $E<0$. If the relative vector $r_{ij}$ takes two antiparallel directions during the period (in particular if it winds), then $T^*>\frac{\pi}{\sqrt2}(m_im_j)^{3/2}(m_i+m_j)^{-1/2}$. If all three pairs do, $T^*\ge T^*_{\rm Lag}=\frac{\pi}{\sqrt{2M}}\big(\sum_{i<j}m_im_j\big)^{3/2}$ ($=3\pi/\sqrt2=6.664$ for unit masses).
>
> **Floor ladder (VISIONARY T004; C-094).** For a relative periodic solution with rotation $\theta$: $T^*\ge\frac{d(\theta)}{2\pi}\frac{\pi}{\sqrt2}\big(\sum_{\rm tied}m_im_j\big)^{3/2}M^{-1/2}$, a pair being tied if $r_{ij}$ has zero time mean ($d=2\pi$) or if $\theta\notin2\pi\mathbb Z$ ($d=\operatorname{dist}(\theta,2\pi\mathbb Z)$). So every choreography and every orbit with $q(t+T/2)=-q(t)$ has $T^*\ge T^*_{\rm Lag}$.

Proofs: the pair identity for $K+U$, a Wirtinger inequality (after the Levi-Civita substitution for the antiparallel form) and the virial identity. **Status: [P], never audited as a whole.** The antiparallel step was re-derived by the SKEPTIC (T011: "it holds", constant recomputed) and by the ARCHITECT (T009). On Moore's eight every $r_{ij}$ has winding number $0$ but its direction sweeps $1.1563\,\pi$, so the antiparallel form applies where the winding form does not. **A universal Lagrange floor is false:** Schubart's collinear orbit has $T^*=4.9831$ (**[N]**). **Prior work:** known in action form (Chenciner–Desolneux 1998; Venturelli 2001; Zhang–Zhou 2001; K.-C. Chen 2003; the Keplerian estimate of Chen–Lin and Gordon (1977: Keplerian ellipses minimise the action among loops of winding number $\pm1$)); the period form is one line from the virial identity. The antiparallel hypothesis with the full Gordon constant was **not found** ("apparently new", SCHOLAR T010, with the limits of that search). Fenucci (arXiv:2610.31872, 2026) extends Gordon's theorem to other winding numbers and exponents; the antiparallel hypothesis is not there. Lean: the scalar core only, in a work file (`work/craftsman_T002_floor_core.lean`: `amgm_cubic`, `floor_core`, `floor_pair`; recompiled in the stand-behind round, no `sorry`, standard axioms). It says: if $m_{\rm r}\,(2\pi^2T/S^2+\mu S)\le3ET$ for some $S>0$ (all five numbers positive; $E$ stands for $|E|$) then $E^3T^2\ge\pi^2m_{\rm r}^3\mu^2/2$, which with $m_{\rm r}=m_1m_2/(m_1+m_2)$ (the reduced mass; in the file it is called `κ`, which is not the $\kappa$ of §4.4), $\mu=m_1+m_2$ is the pair floor. The inequality in its hypothesis (virial identity, Jacobi split, Levi-Civita substitution, Wirtinger) is paper.

### 8.3 Relative equilibria (ARCHITECT T003)

Classical, recorded as the rigid end of the picture: for all masses there are five relative equilibria (three collinear, two equilateral); the circular Lagrange solution has $T^*=T^*_{\rm Lag}$, the floor of §8.2; it is linearly stable iff $27\sum_{i<j}m_im_j<M^2$ (Gascheau; Routh). **Known.** In Lean only the quartic criterion (`routh_quartic`, `work/architect_T003_seeds.lean`: $x^2+Wx+\frac{27}4\beta W^2=0$ has two distinct negative roots iff $27\beta<1$); the characteristic polynomial was checked numerically (`work/architect_T003_routh.py`), not derived in Lean. The one orbit that Lean knows to be a solution of `IsNewton` is of this kind: the collinear circular Euler solution of `Witness.lean` (§12).

### 8.4 The eight's neighbourhood: fold law, stability window, rotating family

- **Fold (area) law and D-023 (SKEPTIC T011; V-138). [P] for the law (Corollary 1.6), [N] for the numbers.** Moore's eight and the orbit D-023 (session I's counterexample to its conjecture E8; Simó's H; satellite no. 2 of the Sofia list, $T^*=9.23768275085$; elliptic–hyperbolic: $a=2.00838774$ (real multiplier $1.095874$), $b=-0.58895540$; re-checked with two integrators that share no code, `work/craftsman_T036_d023_stability.py`) are two points of **one** family in the mass $m_3$ ($m_1=m_2=1$, $L=0$, $\theta=0$), joined through a fold at $m_3=1+4.0301\times10^{-5}$. By the first law
$$\ln T^*_{\rm D023}-\ln T^*_{\rm Moore}=\int_{\rm Moore}^{\rm D023}\sigma_3\,d\ln m_3=1.623921\times10^{-7},$$
the area between the two branches of $\sigma_3(\ln m_3)$; to leading order $\frac23\ln(m_{\rm fold})|\Delta\sigma_3|=1.623927\times10^{-7}$. That a fold joins the eight to Simó's H is known (Galán et al. 2002, as quoted by others; the text was not obtained); the value, the identification with D-023 and the area law are ours. D-023 has planar Morse index 3 by two methods, one without the monodromy (V-176), as K6 predicts.
- **Stability window on the isosceles line (CRAFTSMAN T017; V-148). [N].** With $m_1=m_2=1$, $\theta=0$, the eight is elliptic–elliptic exactly for $1-1.208903\times10^{-4}<m_3<1+4.030058\times10^{-5}$. The upper edge is the fold; the lower edge is a symmetry-breaking pitchfork with no fold, whose branches pass $m_3=1$ at D-023. The edge ratio in $\ln m_3$ is $2.99996$. Simó's printed values of 2001 give $-1.2057\times10^{-4}$ and $+4.00\times10^{-5}$ in the same coordinate (agreement $0.3\%$ and $0.7\%$ at his printed precision; ratio $3.01$): **the window and its shape are known (Simó 2001, §5)**; our digits are better.
- **Hénon's rotating eights (CRAFTSMAN T017; V-147). [N], 91 orbits.** $\theta$ and $L^*$ are monotone on $\theta\in[0,5.23]$; the planar indices are elliptic–elliptic until one period doubling at $\theta_{pd}=4.70199372$ ($\theta/2\pi=0.748346$, $L^*=-0.50785891$); no multiplier $+1$ anywhere (consistent with K1: no extremum of $L^*$); vertically stable on the whole computed family, with $\phi_v/\theta\in[0.8943,0.8974]$. The period doubling is Kapela–Simó's $M_{pd}\approx0.4467$ in their units (identified, SCHOLAR T018). The family continues to collision orbits (Hénon; Kapela–Simó). The planar family is Hénon's by the account of Chenciner–Féjoz–Montgomery (private communication of 2000, with the method of Hénon 1974); Nauenberg 2001 computed rotating eights independently (second-hand). Wulff–Schilder 2009 report, beyond a close approach, three more period doublings and a turning point in the momentum; whether that branch is the continuation of this one was not checked (§16).

---

## 9. Observations and conjectures

Each item has its evidence and its notebook number. None is a theorem. Session I (`council/sessions/20261210-three-body/writeup.md`) left Newton with conjectures only; where an item touches one of them we say so.

**9.1 Law U: Simó's triangle as an elliptic umbilic (VISIONARY T004, T014; C-099). [N] and conditional.** *Simó's triangle (2001, §5) is the deltoid section of an elliptic umbilic at (force exponent $\alpha^*$, equal masses), and the first law makes the shares its state variables.* In the share coordinates $w$ (deviations of the $\sigma_k$ from $\frac56$) and logarithmic mass coordinates $\zeta$, the eight-type orbits near Moore's eight are claimed to be a graph $\zeta=-\nabla\Phi(w)$ with $\ln(T^*/T^*_8)=\Phi+w\cdot\zeta$ and $\Phi=\frac{3A}4|w|^2+\frac B4\operatorname{Re}w^3+O(|w|^4)$; then: four eights for masses inside a three-cusped curve and two outside; an extra multiplier $+1$ iff $\det\operatorname{Hess}\Phi=0$; to leading order in $\kappa_U=12c_4A/B^2$ ($c_4$ the coefficient of $|w|^4$ in $\Phi$; $\kappa_U=0.0172$ at Newton's exponent, and $\kappa_U\to0$ at $\alpha^*$) the curve is a deltoid of inradius $\varepsilon_f=\frac{3A^2}{4B}\big(1+\frac49\kappa_U+O(\kappa_U^2)\big)$ and cusp radius $3\varepsilon_f\big(1+O(\kappa_U^2)\big)$: the ratio 3 holds to first order, the size formula does not; $\varepsilon_f\propto(\alpha-\alpha^*)^2$.
- *Evidence* (`work/visionary_T014_*.py`): 432 orbits on $|w|\le0.009$; $A=0.0179169$, $B=6.02031$; fold $4.029977\times10^{-5}$ (the SKEPTIC's independent value agrees to 7 digits), cusps $1.20898\times10^{-4}$, ratio $2.99996$ ($3A^2/4B=3.9992\times10^{-5}$ is $0.77\%$ below the fold; the factor $1+\frac49\kappa_U=1.00763$ accounts for it; series by SymPy, `work/visionary_T036_standbehind_check.py`); $\operatorname{sign}(2-t_1)=\operatorname{sign}\det\operatorname{Hess}\Phi$ at 432 of 432 points; four more exponents give $\alpha^*=0.996562$.
- *What is rigorous:* only the polynomial core, **[L]** in a work file (`work/visionary_T014_umbilic_core.lean`: `jacobian_det`, `caustic_is_deltoid`, `symmetric_eight_iff`, `asymmetric_eight_iff`, `simo_excess`, `simo_hessian_ratio`; V-143). The potential, the symmetry and the stability sign are proven on paper *given* a certificate that the share-parametrised system is regular on the disc, which does not exist. The stability clause needs in addition $\chi\ne0$ and $dL^*/d\theta\ne0$ at every orbit of the disc (SKEPTIC T020, (3b)). Theorem E certifies both at Moore's eight ($w=0$) and nowhere else; on the rest of the disc they are floating-point values.
- *A gap (SKEPTIC T020; D-077):* the count "4 inside, 2 outside" is established by the degree argument only for $|\zeta|<1.156\times10^{-4}$, which is less than the cusp radius; within 4% of the cusps it is not established. The grid was not enlarged.
- *Prior work:* **partially known.** The triangle, its fold sides and pitchfork vertices, the count 4/2 and its size are Simó's (2001). $\alpha^*=0.996562$ is Muñoz-Almaraz–Galán–Freire–Vanderbauwhede's number to six digits. The $D_3$ cubic germ in the exponent and the index sum rule are Fukuda–Fujiwara–Ozaki's (2018–2020). Not found: masses and exponent in one unfolding, the Legendre chart with $\Phi$, the ratio 3 (exact at the umbilic and to first order in $\kappa_U$; $2.99996$ at Newton's exponent), the $(\alpha-\alpha^*)^2$ law, stability as definiteness of the share response.
- *One correction that came from a kill test (T023 §5):* the mass block of $\operatorname{Hess}\ln T^*$ is $-(\operatorname{Hess}\Phi)^{-1}$, not $\operatorname{Hess}\Phi$.

**9.2 S\*, the sharp syzygy clock (C-096).** §7.4.

**9.3 The satellite period law (CRAFTSMAN T002, T012; C-097).** For satellites of the eight resonant with its second mode, $e:=T^*/(kT^*_8)-1=-(C/d_{22})\,y^2$ with $y=p/k-\nu_2$, $C=\pi|h|^{1/2}/(2T^*_8)$ and $d$ Kapela–Simó's twist matrix: no free parameter. Evidence: $e/y^2=-2.273,\,-2.362,\,-2.381$ at $k=37,47,104$ against the predicted range $-2.358$ to $-2.387$; on the first mode the fitted coefficient $0.005138$ against $C/|d_{11}|=0.005141$. Three clean points only; $d_{22}$ was transcribed from a damaged text. Since $d$ is indefinite the eight is a saddle of the mean scaled period on its island. The existence side (Birkhoff–Lewis from Kapela–Simó 2017) gives periodic orbits of the reduced system; in the plane they are relative periodic unless a symmetry or a rational phase closes them. Not found in print.

**9.4 The raw ceiling (session I, E8′(c); C-098).** $T^*/n_{\rm raw}\le T^*_8/6=1.539614$ for periodic orbits with $L=0$. It survives on 70 periodic free-fall solutions (maximum $1.525920$) and on the catalogues (maximum: the eight). The margin is 0.9%, and orbits lingering near the Lagrange homothety were excluded by the search filter. Against it the proven bound is $3\pi=9.42$ per syzygy (§7.3), a factor 6 weaker.

**9.5 H1: $\operatorname{tr}B<0$ (HERETIC T016; C-102).** For every collision-free periodic orbit with $L=0$: $\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2<0$ with $y=\Delta/\sqrt I$ the clock's own variable. It implies $\operatorname{neg}B\ge1$, that is $i_{\rm vert}\le n_{\rm raw}-1$, and not conversely ($B=\operatorname{diag}(5,-1)$ has $\operatorname{neg}B=1$ and positive trace). The identity $\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2$ is proven (it is $\operatorname{tr}\mathbb I_\parallel^{-1}=I/\det\mathbb I_\parallel$ with `inertiaDet_eq`); the conjecture is its sign. Evidence: $\operatorname{tr}B<0$ on 203 of 203 Li–Liao orbits closing to $10^{-6}$; the weaker statement $\operatorname{neg}B\ge1$ on 695 of 695. No proof. It would join the clock's own variable to the tumbling tensor.

**9.6 The iterate index of the eight (CRAFTSMAN T021; C-108).** $\operatorname{ind}(8^k)=4k+2\lfloor k\alpha_1\rfloor+2\lfloor k\alpha_2\rfloor$ with Kapela–Simó's signed rotation numbers $\alpha_1=-0.008422725$, $\alpha_2=+0.298092529$. Checked at 40 values of $k$, including the predicted anomalies at $k=119$ and $238$. The mechanism is a known theorem (Long's precise iteration formula, Adv. Math. 154 (2000) 76–131; record verified, not read); the instance was not found. Not derived.

**9.7 R\*: what happens when (H2) fails by symmetry (SKEPTIC T030; C-116). Believed.** For a $J=0$ periodic orbit with a rotation symmetry of order $\ge3$ the in-plane families are the Birkhoff points of a resonant circle: generically two families up to symmetry, one tumbling-elliptic and one tumbling-hyperbolic, with exponents of higher order in $\varepsilon$ (the SKEPTIC's $O(\varepsilon^2)$; the HERETIC's heuristic refinement by the parity of $k$, T034). Consistent with complement (L). No test: no such orbit is in the catalogues we have.

**9.8 The gyrostat law (VISIONARY T033, C-120; with C-117, C-119, C-121). Conjecture, leading order.** For masses near a triple with (H0)–(H2), at fixed energy, the relative periodic orbits near $\gamma_0$ with $|J^*|=L$ are the critical points on the sphere $|\mu|=L$ of
$$\mathcal G_m(\mu)=2T^*_\delta-\tfrac12(\mu-\delta e_3)\cdot\mathfrak B^*(\mu-\delta e_3),$$
with $\delta$ the angular momentum of the periodic member and $T^*_\delta$ its scale-free period: the return map is one step of a Zhukovsky–Volterra gyrostat whose rotor is the orbit's own shape cycle. A symmetry that reverses $L$ kills the rotor and leaves Euler's top (Theorem T). Consequences: (i) $2-c(L^*)=\big((b_1-\chi)L^*+\chi\delta\big)\big((b_2-\chi)L^*+\chi\delta\big)$ on the planar family, as a whole curve (to leading order this is the determinant of complement (U), for which the HERETIC has a proof outline, C-121); (ii) 1, 2 or 3 families through a level according to the position of $L$ against the $|L_i|$; (iii) on spatial branch $i$, $J_3=L_i$ and $\theta=b_iL^*$ (SCHOLAR); (iv) if $\chi$ is the middle principal value, a mass asymmetry opens a window of vertical stability between $L_1$ and $L_2$ on a family that at equal masses is born unstable. Evidence: (i) on one orbit at two small asymmetries, with the equal-mass tensor; it fails with that tensor at $(1.02,1,0.97)$ (§5.8). What the gyrostat law adds to (U) is the function on the whole sphere, hence (ii), (iii), (iv). **(iv) passed one test** (CRAFTSMAN, stand-behind round, V-185, `work/craftsman_T036_window.py`: I.B$_{44}$ at $(1.0005,1,1)$, whose planar family is born vertically unstable at equal masses; window $L^*/\delta\in(-31.78,\,+1.512)$ against $(-37.45,\,+1.526)$ of the leading-order model with the equal-mass tensor; $2-c=2-2\cos\theta_0$ at the $L=0$ member to $2.5\times10^{-4}$; one orbit, one asymmetry, one integrator family; the far zero is off by 15%, at a near-cancellation $\chi-b_1$, and the $b_i$ at the actual masses were not computed). **(ii), (iii) are untested.** For relative equilibria the same function is the symmetric line of Montaldi's universal family (2014), and the gyrostat reading is his own example (§4, suggested to him by Marsden and Krishnaprasad): a free rigid body with rotors, $H_\sigma=\frac12(\mu-\sigma)^{\!\top}(\mathbb I-\mathbb I_r)^{-1}(\mu-\sigma)$ with $\sigma$ the gyrostatic momentum, "precisely $G_\alpha$ … with $\alpha=-\sigma$". Consequences (ii) and (iv) are, for equilibria, his storyline: two relative equilibria at small momentum and pitchforks as $\|\mu\|$ grows; with the rotor on the middle axis both are stable at small $\|\mu\|$ and both lose stability in pitchforks. Not found: the statement for periodic orbits, where the rotor is the orbit's own shape cycle and its momentum $\delta$ is fixed by the masses. The gyrostat is an analogy for a map on the sphere; the true return map is not the time-one map of a flow.

**9.9 Where stability lives (CRAFTSMAN T017, T021; SKEPTIC T026; C-103, C-104, C-105).** Among the 503 resolved of 695 Li–Liao equal-mass orbits, robust linear stability is concentrated in the classes with a half-period forward symmetry: class I has 26 stable of 295, class II has 3 of 208; among well-separated resolved orbits 7 of 38 against 0 of 56. **As a law this is false** (D-079): II.C$_{142}$, II.C$_{150}$, II.C$_{164}$ are linearly stable (indices converged under step halving; one integrator family). The square law explains part of the difference. The catalogue's search bias is not tested. Unexplained: class-I orbits passing near a collision have one index within $10^{-3}$ of $+2$ (94 of the 105 with $r_{\min}<3\times10^{-4}$; none above $r_{\min}=10^{-2}$; C-104); the proposed mechanisms failed (D-076, D-078). *Prior work.* Hristov–Hristova–Tanikawa (arXiv:2510.22802; New Astronomy 125 (2026) 102528) list 971 initial conditions of linearly stable collisionless periodic orbits (685 distinct, $T^*<800$) in the same class of initial data, in four stability regions, each with a pattern in the syzygy sequence; 286 of the 685 are of their "symmetry type II". We did not match their types with classes I and II, and did not use their list. Linear stability on the earlier catalogues: Dmitrašinović–Hudomal–Shibayama–Sugita 2018. So the counts of this paragraph describe the Li–Liao list, not the problem.

**9.10 Index laws (SCHOLAR T018, T027; SKEPTIC T026; C-106, C-112, C-113).** *Proposition S* (integer Hill parity, $\operatorname{ind}h^\perp=\operatorname{ind}h+\operatorname{ind}b$ under Bolotin–Treschev's hypotheses): two lines from their Theorem 6.3, which was read and not audited; **[N]** 18 of 18 with a non-empty reduced system (V-165). Its extension through instants where the symmetry fields become dependent (S1) is proven only when the reduced system is empty (§5.6) and is open in general (C-112). The prediction "the eight has reduced index 4" was not computed. *Proposition M* (the Morse form of the tumbling law): its integers are §5.6, line 4.

**9.11 K5.** That a stable well-separated hierarchical orbit has even index (§4.4) is exact for the decoupled model and *believed* nearby; one family tested.

---

## 10. What this paper does not claim

1. **Not: "the tumbling law is proven in Lean", nor "Law K is proven in Lean".** Their algebra and kinematics are; the link to the flow is paper (§12.3).
2. **Not: any Lean statement about a non-rigid orbit.** The only solutions of `IsNewton` exhibited in Lean are rigid rotations of the collinear Euler configuration (`Witness.lean`).
3. **Not: that the Newtonian flow is $C^1$ in the initial point, in Lean.** It is used on paper in every family law.
4. **Not: a formally verified certificate.** Theorem E is interval arithmetic with audited, tested, unverified code; Arb and Python are trusted.
5. **Not: the first law at fixed masses, the clock, or the parity in Law K as discoveries.** They are Hénon's (1977), Tsygvintsev's (2023), and Bolotin–Treschev's and Davletshin's (2010, 2013) in substance. **Nor:** the scale-free form of the first law, its form for other power laws, or its form in space (Hénon 1977, eqs. (35), (36), §3(c)); "a multiplier $+1$ at an extremum of $L^*$" (Hénon 1976, for the three-body problem; Wulff–Schilder 2009); the period law of Law 3 once the responses $b_i$ are given (Hénon's (35) integrated); the three families of rotating eights and their stability pattern as observations (Hénon; CFM 2005; Nauenberg 2001, 2005; Calleja et al. 2021); the gyrostat model and its stability window for relative equilibria (Montaldi 2014).
6. **Not: "new".** We write "not found", with the searches named by the SCHOLAR (T010 §7, T018 §7, T027, T032 §5). Several sources were not obtained: Wulff 2003; Duistermaat 1976; Galán et al. 2002; Montaldi's 1997 note; Gordon 1969/70; Hu–Sun 2009; Maddocks 1987 and Katz 1978 beyond abstracts. Of Hénon 1976 eight pages of nineteen were read (not its Table I, not p. 283 on the vertical index). Chenciner–Montgomery 2000 and Moore 1993 were not read in this session (their data are verified). Twice a "not found" of this session fell to a paper once it was read to the end (Tsygvintsev 2023 at T010; Hénon 1976 and 1977 at T039), and one precedent (Nauenberg 2005) was found only in the stand-behind round: the remaining "not found" statements rest on the searches named, and on nothing more.
7. **Not: the tumbling law for generic triples of different masses.** Its hypothesis (H0) is believed to hold only on a symmetric slice (§5.8); outside it we have a conjecture (§9.8).
8. **Not: nonlinear stability.** "Stable" means linearly stable, for the tumbling law in the reduced sense at fixed energy and $|J|$; no KAM statement is made in space. $\varepsilon_0$ and $\theta_0$ are not quantified.
9. **Not: "intermediate period is unstable" without "at equal angular momentum".**
10. **Not: Law K (ii) without its citation.** It is proven modulo the classical Morse index theorem, whose statement was read (Duistermaat's 1974 exposé; Hu–Wu–Yang (1.7)) and whose proof was read by nobody here; Theorem P is stated for smooth coefficients.
11. **Not: the "first Lean formalisation in the $N$-body problem".** Lean work on central configurations exists (2026 preprints). The accurate claim is: *the first Lean theorems about solutions of the three-body equations that we could find*, and a web search cannot see private repositories.
12. **Not: that the eight is the minimiser of anything.** It has Morse index 2 in the periodic loop space, and Theorem E is about the orbit with Simó's initial data.
13. **Not: Law U as a law.** It is numerical and conditional (§9.1).
14. **Not: the flip as a theorem.** What is proven about the tumbling is the linear statement (e); the motion of $\mu$ along the level curves of $h$ over many periods is a picture (§5.3).
15. **Not: a count of relative periodic orbits with relative period near a multiple of $T$, nor any statement beyond a neighbourhood of $\gamma_0$ of unquantified size.** "Exactly three" is a count of the orbits with relative period near $T$.
16. **Not: that $\rho$ is a gradient or that the top's energy is conserved by the return map beyond leading order** (*believed*, §5.6).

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

**Corrected in the stand-behind round (T036–T040), each by the member whose statement it was or who owns the data.**

- *"We do not know whether Hénon wrote the homogeneous form"*, and "the scale-free reading" listed as not found (draft of T035, from SCHOLAR T010): he wrote it, as his eq. (35), with the power-law form (36) and the $N$-body problem in space (SCHOLAR T039, after reading the paper in full). And *(K1)(a) cited from Wulff–Schilder 2009 only*: it is Hénon's observation of 1976 on the three-body problem itself, in the variable $L^*$ (SCHOLAR T039).
- *"The tensor, the count, the stability rule and the period law were not found in print"* (abstract of the draft): too strong. The two blocks of the tensor are in print as objects, the eight's three families and their stability pattern were computed by Nauenberg (2001, 2005), and the period law follows from Hénon's relation once the responses are known (HERETIC T037; SCHOLAR T039).
- *"Exactly three families are born from $\gamma_0$"* and *"once per period the orbit behaves as Euler's free top … the period plays the role of the energy"* (abstract of the draft): the count is of orbits with relative period near $T$, the top is the leading order of the return map, and $T^*$ exists only on the three axes (HERETIC T037).
- *"Every vertical solution is holomorphic and $T$-periodic in a strip"* (Step 2 as rewritten at T034 and copied in the draft): a $T$-periodic $\zeta$ would give $Bj=0$ for every $j$. The solution is holomorphic and not periodic; what is periodic is the integrand. The audited T025 text had it right (HERETIC T037, own correction).
- *"$\operatorname{tr}B<0$; equivalently $i_{\rm vert}\le n_{\rm raw}-1$"* (§9.5 of the draft): an implication, not an equivalence (HERETIC T037).
- *"$\Delta=0$ exactly at the extrema of $L^*$"* (K1) and *"at a fold in a mass $\mathcal H$ changes sign and $\kappa$ stays finite"* (K6), both from T024: $\Delta$ vanishes at every stationary point of $L^*$, extremum or not, and the two clauses of K6 are hypotheses, generic and observed, not conclusions (INTUITIONIST T038, own corrections). Also: *"exactly one more tumbling-elliptic family than tumbling-hyperbolic"* in complement (L) needs the two ends of each family to have the same type.
- *The box of Theorem E* was printed with its radius rounded up ($2.94\times10^{-39}$ for $2^{-128}$; T023, V-159): corrected in the stand-behind round.
- *"The deltoid of Law U has size $3A^2/4B$ up to second order"* (VISIONARY T014): the size has a first-order factor $1+\frac49\kappa_U$; second order is true of the ratio 3 (stand-behind round). The constants fitted at T004 were those of the cubic truncation (corrected at T014).
- *"The gyrostat model reproduces the whole curve to $0.6\%$"* (VISIONARY T033): $0.6\%$ is the median; the range is $-1.1\%$ to $+0.2\%$, and the equal-mass tensor fails at $(1.02,1,0.97)$.
- *"D-023, the second stable $L=0$ orbit"* (title of V-176, CRAFTSMAN T031): a slip; D-023 is elliptic–hyperbolic (V-148; re-checked with two integrators in the stand-behind round). *Two sub-counts of T031*, "185 planar and 187 spatial" elliptic families and "8 of the 12" normal-middle entries with unequal masses: wrong, they are 173 and 199, and 6 of 12; neither is in this paper.
- *"Ratio between $0.989$ and $1.012$ away from the folds on two more planar families"* (§4.2 of the draft, from T031 and V-177): that was the range on the rows next to one fold of one family; the full distribution is now in §4.2 (CRAFTSMAN T040). *"559 families"* without saying that $187\times3=561$; *"mis-paired on three single values"*: four of 72, three mis-paired and one failed computation; *"0 of 584 real indices in class I"*: 584 indices of the 292 orbits with $d=2$ (CRAFTSMAN T040).
- *"No Lean"* for the floors (§8.2 of the draft): the scalar core is in a work file since T002 (CRAFTSMAN T040).
- *"A Lean 4 project proves Kepler's laws"*: it states them; we could not confirm that it is free of `sorry` (SCHOLAR T039).
- *Scripts attached to the wrong claims in §13* (`intuitionist_T022_hill_gyro*.py` integrate random linear systems, no orbit; several CRAFTSMAN rows named a script that does not produce the number quoted), and *two Lean commands of "Reproducing" that failed as printed* (unqualified names): corrected (INTUITIONIST T038; CRAFTSMAN T040; HERETIC T037).
- *Credit:* the mass terms of the first law, its monotonicity in the masses and the $\frac56$ law are already in the CRAFTSMAN's T002 (VISIONARY T036); Law K in space is the ARCHITECT's (T028) and the INTUITIONIST's (T029) independently (INTUITIONIST T038).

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
| `Tumbling.lean` (1018, 51) | kinds A–D of §5.7 | kind A: **solutions of Newton's equations** (pointwise and conservation statements for the vertical variational equation of a planar solution); B: kinematics at one state; C, D: linear algebra and real numbers | A: the vertical solution is a hypothesis; C: the hypotheses are the properties of a monodromy (symplectic, fixing $S$), **assumed** | SKEPTIC T030 (16 theorems); INTUITIONIST T029 (ten checked, seven statements read). The HERETIC's eight additions of T034: no second reader (their author re-checked them for axioms at T037, with six others) |
| `EightCertificate.lean` (430, 22) | `Certificate`, `Enclosure`, `Certificate.enclosure`, `Enclosure.exists_eigen`, `tumbling_order`, `only_long_axis_middle`, `long_axis_hyperbolic`, `intermediate_period`, `birth_long_value`, `birth_short_value`, `BirthLemma.birth_limit` | **five real numbers**, and $2\times2$ matrices | the inequalities of `Certificate` | VISIONARY: 18 theorems at T033, all 22 at the stand-behind round (axioms, statements); numerals compared by script |
| `EightCertificateRunB.lean` (90, 4) | `certificate_of_runB`, `runB_tumbling_order`, `certificate_nonempty`, `certificate_sharp` | real numbers | the exact endpoints of run B as hypotheses | author VISIONARY; numerals checked against the JSON by the ARCHITECT (T035). Statements not read by a third member; axioms re-checked on the library copy, 4 of 4 (VISIONARY T036) |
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
| `work/craftsman_T002_floor_core.lean` | scalar core of the antiparallel floor (real algebra): `amgm_cubic`, `floor_core`, `floor_pair`; recompiled by the CRAFTSMAN in the stand-behind round (standard axioms) | §8.2 |
| `work/skeptic_T027_wronskian.lean`, `work/craftsman_T012_clock_core.lean`, `work/intuitionist_T002_firstlaw_core.lean`, `work/heretic_T016_tumbling_core.lean` | earlier forms of results now in the library | history |

In the stand-behind round the INTUITIONIST re-checked three names of `intuitionist_T027_joint.lean` for axioms (standard). Moving the first four groups into the library is bookkeeping that was not done (§16).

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

**On "first".** No prior formalisation was found of the syzygy clock, of Hénon's relation or the virial theorem for three bodies, of Hill-type reduction algebra, or of anything on tilts (SCHOLAR T027 §4). Lean work on central configurations exists, and a Lean 4 project states Kepler's three laws for one body in an inverse-square field (blueprint and README read; we could not confirm that it is free of `sorry`). The accurate sentence is: these are the first Lean theorems about solutions of the three-body equations that we could find.

---

## 13. Checks, with script paths

All paths are under `council/sessions/20261211-three-body-ii/work/`; each script has its output next to it (`.out`, `.json` or `.jsonl`); for the census the output to read is `craftsman_T036_census_digest.out`. "[N]" throughout: floating point or multiprecision, not interval arithmetic, unless stated.

| claim | check | script | result |
|---|---|---|---|
| Law 1, fixed masses | rotating eights; hierarchical families, both signs of $L$; through a fold and an $L^*$ turning point; exponents $\alpha\ne1$ | `architect_T003_firstlaw.py`; `skeptic_T011_hier_firstlaw.py`, `skeptic_T011_turning.py`, `skeptic_T011_alpha_rosette.py` | 9 digits; ratio$-1\le2\times10^{-10}$ |
| Law 1, masses | eight's mass family; Maxwell relations; Lagrange solutions symbolically | `skeptic_T011_eight_massfold.py`, `skeptic_T011_maxwell.py`, `architect_T019_lagrange_share_check.py` | $5\times10^{-12}$; $\le9\times10^{-12}$; residual 0 |
| Hénon's relation $=$ Law 1 | SymPy: his (30) unscaled; his (33), (35) and the power-law form (36) against §3.2 | `scholar_T010_henon_check.py`, `scholar_T036_henon_eq35_check.py` | identity; coefficient $\frac{2-\alpha}{2\alpha}$, difference 0 |
| Lemma T, tangent law (algebra) | random symplectic models; independent model from the Lean text | `architect_T022_lemmaA_check.py`, `architect_T028_lemmaT_check.py`, `visionary_T032_lawK_reader.py` | $7\times10^{-11}$ on 12 systems |
| Law K (i) on orbits | closed form on rotating eights; through a turning point | `intuitionist_T022_beta_sign.py` | ratio $1.000000$ on 10 rotating eights; through the turning point $0.9977$–$1.0024$ on 7 of 8 orbits, $0.972$ at the orbit next to it, where $dL^*$ is a finite difference of $2.5\times10^{-5}$ (V-160) |
| Law K (i), central differences along a family | planar rotating family of I.B$_1$ (129 orbits); I.A$_2$ (7 orbits) | `craftsman_T027_thetafold_analysis.py`, `craftsman_T036_tangent_ratio.py` | §4.2: median $3\times10^{-4}$; 7 consecutive points between two folds meaningless; I.A$_2$ sign only |
| Law K (ii) at $\theta\ne0$, index without monodromy | discretised Hessian on twisted loops | `intuitionist_T022_twisted_index.py` (`_A.out`, `_B.out`) | index 2 on two families, 8 orbits each |
| Theorem P on random gyroscopic systems | random linear periodic systems (no orbit) | `intuitionist_T022_hill_gyro.py`, `intuitionist_T022_hill_gyro2.py` | 60 of 60 ($k=0$); Steps 2 and 3: 40 of 40 each; 30 of 30 ($k=1$) |
| Law K sign form | 835 gated catalogue orbits (tests (i) and the code, not Theorem P) | `craftsman_T018_morse.py`, `craftsman_T018_morse_census.py`, `craftsman_T018_morse_summary.py` | 835 of 835 (V-155) |
| Parity lemma; Proposition S | factorisation and sign; integer form with a reduced system | `craftsman_T018_hill.py`, `skeptic_T020_linalg.py`, `skeptic_T022_parity.py`; `skeptic_T022_propS_forced.py` | 173 of 173; 18 of 18 (V-165) |
| K1 at $\theta$-folds; three events on one family | continuation of two planar families; the branch point without the monodromy | `craftsman_T027_thetafold.py`, `craftsman_T027_thetafold_analysis.py`, `craftsman_T027_sturm_branch.py`, `craftsman_T036_tangent_ratio.py` | 2 of 2 (V-177); index 9, 9, 10, 10 through the branch point |
| K6: D-023 has index 3 | index theorem; Hessian without monodromy | `craftsman_T027_d023_index.py`, `craftsman_T027_sturm.py` | 3; eight 2 (V-176) |
| D-023 is elliptic–hyperbolic | two integrators that share no code | `craftsman_T036_d023_stability.py` | $a=2.0083877351$, multiplier $1.095874419$ |
| parity table for the junction | signs from Theorem E's numbers | `architect_T028_parity_table.py` | consistent with 7, 8, 9 |
| Tumbling law, census | 187 parents, 561 families in 3D (559 in the first pass, one family in the retest); the wild values of the retest | `craftsman_T027_tumble.py`, `craftsman_T027_tumble_census.py`, `craftsman_T027_marginal.py`, `craftsman_T036_census_digest.py`, `craftsman_T036_wild.py` | no counterexample (V-174) |
| return map on the sphere | 300 points, two orbits | `craftsman_T027_sphere.py` | Euler map; no fourth family |
| $B$: contour $=$ monodromy | 55 orbits; the eight | `craftsman_T027_contour.py`, `heretic_T022_contour.py` | median $8\times10^{-8}$; $7\times10^{-12}$ |
| tumbling tensor scans | 695 Li–Liao orbits; (T2) | `heretic_T016_tumbling_scan.py`, `heretic_T016_eight_tensor.py`, `heretic_T016_census.py` | (T2) 694 of 695 |
| Steps 4–8 on another system | toy system | `skeptic_T027_toy.py` | §5.7 |
| mirror test for (S) | 43 orbits (seven of the fifteen class-II orbits are in the second file) | `heretic_T032_mirror.py`, `heretic_T032_mirror_extra.py` | 28 of 28; 15 of 15 |
| the flip (picture only, not claimed) | tennis-racket simulations on two orbits | `heretic_T016_tennis_racket.py`, `heretic_T016_tennis_racket_IB1.py` | seen; the second run loses its period matching after 45 periods, undiagnosed |
| numbers of §5–§6 that are formulas of Theorem T applied to the certified tensor | mpmath, 40 digits; `Tumbling.lean` names of §5.7 | `heretic_T036_standbehind_check.py` | all agree to the digits printed; 51 theorems, every name exists |
| (H0) and three masses; unfolding; the reflection test | continuation in the masses | `craftsman_T027_threemass.py`, `craftsman_T027_unfold.py`, `craftsman_T027_mirror.py`, `scholar_T032_checks.py`, `visionary_T032_gyrostat.py` | §5.8 |
| gyrostat law (iv): the stability window | I.B$_{44}$ at $(1.0005,1,1)$, 50 orbits | `craftsman_T036_window.py`, `craftsman_T036_window_post.py` | window exists; near zero to $0.9\%$, far zero off by 15% (V-185) |
| Morse indices in space; Law K in space; lifted modes | broken extremals | `intuitionist_T027_index3d.py`, `intuitionist_T027_lawK_space.py`, `intuitionist_T027_vertical_lift.py` | 7, 8, 9; 23, 23, 24; 23 of 23; six digits |
| Theorem E | interval run A, run B; self-test; post-processing | `visionary_T022_rig.py`, `visionary_T022_eight.py`; logs `visionary_T022_eight.out` (run A), `visionary_T022_eight_alt.out` (run B, the source of the table); `visionary_T022_selftest.out`, `visionary_T022_post.py` | **[CA]** |
| Theorem E, table and boxes re-checked | table of §6.1 against exact endpoints; box B $\subset$ box A; B1, B2 numbers | `visionary_T036_standbehind_check.py` | all rows contained |
| Theorem E, exact endpoints | re-run with exact output; comparison with Lean | `visionary_T032_rerun.py`, `visionary_T032_certificate_exact.json`, `visionary_T032_cert_check.py` | V-179 |
| Theorem E, remainder test | mutant integrator | `skeptic_T027_rigtest.py` | 9 of 9 contained; mutant rejected 9 of 9 |
| Theorem E, reproduction | binary128 | `craftsman_T027_quad.c`, `craftsman_T027_quad_post.py` | 26–29 digits (V-178) |
| Clock: sanity and constants | random states; Tsygvintsev's constant against the other route | `architect_T013_clock_sanity.py`, `architect_T013_disc_certificate.py`, `scholar_T010_constants.py` | inequalities hold |
| S\* | 300,955 free-fall orbits; $10^6$ arcs; 48 ascents; local exponent $1.303$; catalogues | `craftsman_T012_brake_scan.py`, `craftsman_T012_search.py`, `craftsman_T012_search_polish.py`, `craftsman_T012_lagrange_local.py`, `craftsman_T012_catalogue.py` | §7.4 |
| lemma (W); raw ceiling; satellite law | | (W): `craftsman_T012_W_euler.py`; raw ceiling: `craftsman_T012_freefall.py`; satellite law: `craftsman_T002_satlaw.py`, `craftsman_T012_lawB_ks.py` | §11; §9.4; §9.3 |
| rotating eights; mass fold; square-law count; class census; near-collision count; class-II counterexamples | continuation; Floquet census; step and refinement checks | `craftsman_T013_cont.py`, `craftsman_T013_roteight_analysis.py`, `craftsman_T013_vertical.py` ($\phi_v/\theta$), `craftsman_T013_massfold.py`, `craftsman_T013_symlaw.py` (§8.1), `craftsman_T013_census.py`, `craftsman_T013_nearcoll.py` (94 of 105), `craftsman_T018_bias.py`, `craftsman_T018_bias_stepcheck.py` (7 of 38 against 0 of 56); `skeptic_T022_classII_stepcheck.py`, `skeptic_T022_classII_refine.py` | V-147, V-148, C-103, D-079 |
| iterate index; spatial multipliers | | `craftsman_T018_iterates.py`, `craftsman_T018_iterates2.py` ($k=119$, $238$), `craftsman_T018_spatial.py` | C-108, V-156 |
| antiparallel floor on the eight | direction sweep of the $r_{ij}$ | `craftsman_T002_angles.py` | $1.1563\,\pi$ |
| Law U | grid of 432 orbits; degree count | `visionary_T014_grid.py`, `visionary_T014_analyse.py`, `visionary_T014_count.py`, `visionary_T014_scaling.py`, `visionary_T014_universal.py`, `skeptic_T020_lawU_degree.py` | §9.1 |
| literature arithmetic | | `scholar_T018_checks.py`, `scholar_T027_checks.py`, `scholar_T032_checks.py` | |
| reference list | 93 Crossref queries, 37 arXiv identifiers | `scholar_T036_citations.py` (`scholar_T036_citation_queries.txt`, `.out`) | records verified as marked in the reference list |

Things checked by one integrator family only: the census of §5.7, the unfolding, the $\theta$-folds (CRAFTSMAN's regularised integrator). The window test of §9.8 (iv) is from the same integrator family. Independent routes exist for $B$ (contour), for the eight (binary128, interval), for D-023's indices (two integrators, stand-behind round), and for the spatial indices against the CRAFTSMAN's multipliers.

---

## 14. Known and new, in one table

"Not found" is the SCHOLAR's verdict after the searches named in T010, T018, T027, T032. It is weaker than "new". The third column was corrected in the stand-behind round from two papers of Hénon read in full or in part (SCHOLAR T039) and from Nauenberg's papers (HERETIC T037).

| result | status here | prior work | what we did not find in print |
|---|---|---|---|
| Law 1, fixed masses | **[L]** (family regularity assumed); **[P, audited]** | **known**: Hénon 1977, in the scale-free form (35), for power laws (36), for $N$ bodies in space | a Lean proof (the scale-free form is his eq. (35)); a proof through folds for a $C^1$ family |
| Law 1, mass form, $\sum\sigma_k=\frac52$ | **[L]** (same); **[P, audited]** | two-body ancestor: Le Tiec–Blanchet–Whiting 2012, Le Tiec 2015 | the $N$-body statement, the sum rule, the $\frac56$ law, Maxwell relations, the area law |
| Law 2 (i), tangent law | **[L]** algebra + **[P]** interface | amplitude without sign: Creagh–Littlejohn 1991–92 | the law with its Newtonian constant, valid through both kinds of turning point |
| Law 2 (ii), parity | **[P]** modulo the Morse index theorem | **known in substance**: Bolotin–Treschev 2010; Davletshin 2013; Hu–Wang 2011; Portaluri–Wu–Yang (one symmetry) | the proof with the kernel kept; the two-symmetry evaluation through $dL^*/d\theta$ |
| K1 (a), "one side of an $L^*$-fold is unstable" | **[P]** given (i), (ii) | **known**: Hénon 1976 (three-body problem, heuristic argument); Wulff–Schilder 2009; principle: Maddocks 1987, Katz 1978 | which side; the arrow; counter-rotation; K4–K6; the other half of K1 (the events at a $\theta$-fold) |
| Law 3, Theorem T | **[P, two independent audits]**; core **[L]**; **[N]** 561 families | **partially known**: equilibrium analogue (Montaldi–Roberts 1999); families along symmetry axes (CFM 2005; Wulff–Schebesch 2008); the eight's three families and their stability pattern numerically (Nauenberg 2001, second-hand, and 2005; CFM; Calleja et al. 2021); the in-plane block as a bilinear form (CFM, Lemma 5) and $\chi$ (Hénon); form of the slaved map (Wulff–Roberts 2002, Wulff 2006); dynamic phase (Montgomery 1996); the period law given the responses (Hénon 1977, (35)) | the tensor as the linearisation of the return map, with its quadrature; the count; the in-plane families without symmetry; the stability rule and rates; the responses $b_i$ (the period law then follows from Hénon's relation); the contour form of $B$ and the residue $\propto L$ |
| (R) | **[P]** | **known**: Wulff 2003 via Wulff–Schebesch | |
| (L), signed count | **[P]** given Step 4 | existence: Montaldi 1997b (C. R. note; second-hand) | the signed count |
| (T2) | **[P]** (SKEPTIC); **[N]** | Sturmian separation for conjoined bases (Šepitka–Šimon Hilscher 2017, abstract; Elyseeva 2007, record; Reid, Kratz *recalled*) | the count of the vertical index by syzygies |
| Theorem E, rows $E$, $T^*$, $a$, $b$ | **[CA]** | **known**: Kapela–Zgliczyński 2003; Kapela–Simó 2007; Roberts 2007 | |
| Theorem E, $\chi^*$, $\kappa$, $B^*$; B1, B2 | **[CA]** + Theorem T | P$_{12}$ exists (Calleja et al. 2024); stability pattern observed numerically (CFM; Nauenberg 2005; Calleja et al. 2021) | a certified enclosure of $\chi=d\theta/dL$; any certified out-of-plane datum of the eight |
| Law 4 | **[L]**, complete | **known**: Tsygvintsev 2023 | a formalisation; `disc_le_relAngMom_sq` |
| square law | algebra **[L]** (work); **[N]** | **known mechanism**: Swift–Wiesenfeld 1984; Roberts 2007 | its use as a selection rule on a catalogue |
| floors | **[P]**, unaudited | **known in action form**: Chenciner–Desolneux, Venturelli, Zhang–Zhou, Chen | the antiparallel hypothesis |
| stability window of the eight in the masses | **[N]** | **known**: Simó 2001 | |
| fold joining the eight to Simó's H | **[N]** + Corollary 1.6 | **known** (Galán et al. 2002, second-hand) | the area law and its value |
| Law U | **[N]**, conditional | **partially known**: Simó 2001; Muñoz-Almaraz et al. 2005; FFO 2018–20 | the Legendre chart; masses and exponent in one unfolding |
| unfolding (U), gyrostat law | **[C]**; (iv) one test passed | equilibria, including the gyrostat model and the stability window: Montaldi 2014 (Thm 2.1, §4) | the periodic-orbit statement |

---

## 15. Credits, by member

Every member also audited, corrected or tested somebody else's claim; this list gives what each brought.

- **VISIONARY.** A proof of the first law with its mass terms and the monotonicity in the masses (T004; the first law was found four times independently, T002–T005, and the mass terms, the monotonicity and the $\frac56$ law are already in the CRAFTSMAN's T002); the floor ladder (T004); Law U (T004, T014); Theorem E, the interval integrator, the birth lemma, Theorems B1 and B2 (T023); the second reading of the certificate and of `LawK.lean` Part 3b, the discovery and repair of the JSON defect, `certificate_of_runB`, the one-page picture of the laws, the corollary "the clock winds the index", the gyrostat law (T033); in the stand-behind round, the box inclusion that makes Theorem E one statement and the corrections of its box and of Law U's size formula (T036).
- **INTUITIONIST.** A proof of the first law with the mass sum rule (T005) and its abstract Lean form (`FirstLaw.lean`, T015); Law K: the statement (T015), Lemma T, the tangent form and the arrow, Theorem P with the kernel kept, K1–K6 (T024); the independent second derivation of the tumbling proof, the exact Schur identity, the picture of the top, Law K in space (independently of the ARCHITECT), the second law at a birth, complement (L), the spatial Morse indices (T029); in the stand-behind round, the second reading of the short Step 8 with its missing line, and Proposition I (line 4 as integers; written, unaudited) (T038).
- **HERETIC.** The area oscillator and the vertical problem (T008); the tumbling law: tilts (T1), the tensor, the index law (T2), the planar criterion (T4) (T016); the theorem and its proof, `Tumbling.lean` (T025); the final statement, complements (S) and (U), Theorem G, the attribution table, the mirror test, and the three weakest points (T034); in the stand-behind round, the correction of Step 2 and the finding of Nauenberg's papers (T037).
- **CRAFTSMAN.** The first statement of the first law in the $T^*$ form, with the mass shares and the $\frac56$ law; the antiparallel floor; the satellite law (T002); the audit of the clock's bricks, the scalar clock in Lean, the falsification of lemma (W), the searches for S\* (T012); the rotating eights, the mass window, the Floquet census, the square law (T017); Morse indices, the iterate index, the first spatial continuations (T021); the census of 561 families (559 in the first pass), the sphere test, the contour check on 55 orbits, D-023's index, the $\theta$-folds, the binary128 reproduction, the remark on (H0) and the unfolding law (T031); in the stand-behind round, the comparison of every number of theirs with its output file, D-023's indices with two integrators, and the first test of the gyrostat law's stability window (T040).
- **SCHOLAR.** The syzygy clock as a council theorem (T006; the SKEPTIC independently, T007) and then its attribution to Tsygvintsev (T010); the four literature turns (T010, T018, T027, T032) on which every "known / not found" in this paper rests, including what was not obtained; Proposition S and the reading of the Jordan blocks as susceptibilities (T010 §6, T018 §5); Proposition M and the prediction 7, 8, 9 (T027); the reading of the Morse index theorem; the identification of the unfolding with Montaldi's family (T032); in the stand-behind round, the reading of Hénon's papers of 1976 and 1977, which moved the scale-free first law and (K1)(a) from "not found" to "known", and the verified reference list (T039).
- **SKEPTIC.** The syzygy clock, independently of the SCHOLAR (T007); the audit of the first law, the fold area law and the identification of D-023, the Maxwell relations (T011); the line-by-line reading of four Lean files, the gap form, the exception clause of the square law, the gap in Law U's count (T020); the parity lemma audited, the index law for a Lagrangian frame, the witness for `Bridge.lean`, the class-II counterexamples (T026); the audit of the tumbling proof with an independent test system, the audit of the certificate with the remainder test, `vertAngMom_const`, Proposition R and R\* (T030).
- **ARCHITECT.** A proof of the first law at fixed masses, the rotation floor, the relative equilibria (T003); the syntheses (T009, T019); `Sturm.lean`, `Newton.lean`, `Clock.lean` and the inequality with the angular-momentum term (T013); `Bridge.lean` (T019); `LawK.lean` (T022, T028: Lemma T in Lean, `hill_det_tumbling`, the tangent law, the arrow); `EightCertificate.lean` (the printed table as a Lean structure), the parity junction and Law K in space (T028 §3; the INTUITIONIST independently, T029); this write-up (T035) and its revision in the stand-behind round. Two guesses of the ARCHITECT are among the dead ends (D-073, D-074).

---

## 16. Next directions

In the order in which they would change the status of what is above.

1. **The bridge in Lean: the Newtonian flow is $C^1$ in the initial point.** One fact would turn the family hypotheses of Law 1 into theorems and make the monodromy a Lean object for Laws 2 and 3. Then: the existence and uniqueness of $Y_b$ (cheap), and Steps 4 and 6 of Theorem T, which need only the implicit function theorem.
2. **A non-rigid orbit in Lean.** At present no Lean theorem of this paper is applied to one. A LawK witness with $\iota\ne\emptyset$ is also owed.
3. **The gyrostat law: the tumbling law for three different masses** (§9.8). It is the statement for real gravity outside the symmetric slice. Three kill tests with the existing codes (VISIONARY T033): (a) $J_3=L_i$ and $\theta=b_i|J|$ along a spatial branch started at $L_i$; (b) the stability window on an orbit whose planar family is born vertically unstable at equal masses (I.A$_{152}$, I.A$_{187}$ or I.B$_{44}$) with $m_1=1.0005$, and $2-c=\theta_0^2$ at the $L=0$ member; (c) the count 2, 4, 6 of zeros on the momentum sphere below, between and above the $|L_i|$. If (b) shows instability at the $L=0$ member the model is wrong at its simplest point. **(b) was done on one orbit in the stand-behind round and passed** (CRAFTSMAN T040: I.B$_{44}$, V-185; §9.8); (a) and (c) remain, and so do the $b_i$ at the actual masses and the continuation of the spatial branches from the two zeros. Then the proof: Steps 4–8 with the masses as a parameter, written and audited.
4. **A brake orbit with three different masses**: the cleanest remaining test of Theorem T inside its class, with no symmetry to pin the axes.
5. **An independent interval reproduction of Theorem E** (CAPD or another code), and the SKEPTIC's reading of the exact re-run and of the box inclusion of §6.1 (`work/visionary_T036_standbehind_check.py`, part (2)). Then the same certificate for I.B$_1$ ($\chi>0$, middle axis in the plane), and enclosures of $A$, $B$ of Law U (second variations with the masses as parameters) before any region certificate.
6. **Audits owed.** The outline of (U) (HERETIC T034); Theorem G written out and read; Law K in space and the second law at a birth (INTUITIONIST T029 §3); the eight theorems added to `Tumbling.lean` at T034; the proofs of `Bridge.lean`; the floors; the VISIONARY's corollary of §7.3. (The short form of Step 8 now has a second reader, §5.4.) **Line 4 of the second law as integers, and $\operatorname{Hess}F(0)=\mathfrak B^{-1}$: written, to be audited.** The paragraph the SCHOLAR hoped for exists: Proposition I (INTUITIONIST T038 §3, `work/intuitionist_T036_turn.md`, C-122): fix the period by scaling; the functional $\mathcal A_\vartheta$ on loops in the rotating frame; Bott non-degeneracy of the critical manifold $(SO(3)\times S^1)\cdot\gamma_0$ from (H1) and $\det\mathfrak B\ne0$; the splitting lemma with a parameter; the reduced function $F$ on body rotation vectors, whose critical points on each small sphere are the six axis points of Theorem T (c), with values fixed by Theorem T (d). It uses Theorem T (c), (d) (audited) and a splitting lemma cited from memory (Bott 1954; Gromoll–Meyer 1969), and it has no reader besides its author; until it has one, §5.6 keeps the label "[C], believed". It does not prove the perturbation formula for $K$.
7. **Tests not done.** The spatial index of the planar family of I.B$_1$ (predicted 25); the branch crossing P$_{12}$ at $\theta\approx0.597$; the turning point of Hénon's family reported by Wulff–Schilder beyond the close approach, as a test of K2 on the eight's own family; a $\theta$-fold on a stable stretch; a second integrator for the three stable class-II orbits; the sphere test on a planar-unstable parent; the eight's reduced index (predicted 4). Hénon's Table I (1976): his critical orbits 15 and 28 are extrema of $A$ with instability between them; K2 predicts the unstable side from the parity of the index, which nobody computed there. Law K on the families of Gimeno et al., after rescaling to $L^*$. Whether $b=-2$ next to the $\theta$-fold of I.B$_1$ is forced (not by Law K; test: move $m_3$ by one percent). Matching the symmetry types of Hristov–Hristova–Tanikawa's 685 stable orbits with classes I and II (§9.9).
8. **H1, $\operatorname{tr}B<0$** (§9.5): a question about one scalar Hill equation, and the one equality that would join Law 4 to Law 3. **S\*** (§7.4): a one-dimensional comparison problem by the SCHOLAR's reduction (T010 §2).
9. **Lean bookkeeping.** The count $T\le n_{\rm raw}T_1$; moving `syzygy_gap_le`, the square-law algebra, the joint algebra and `routh_quartic` into the library.
10. **Sources to obtain:** Wulff 2003; Duistermaat 1976; Galán et al. 2002; Montaldi's C. R. note of 1997; Gordon 1969/70; the rest of Hénon 1976 (Table I; p. 283 on the vertical index $k_3$).
11. **A new novelty search for Theorem T.** None was run in the stand-behind round, and the one paper found there (Nauenberg 2005) was found by two queries of the HERETIC after four searches had missed it.

---

## References

Marked as the SCHOLAR gave them: *read* (primary text, at least the sections used), *abstract* (abstract or record only), *record verified* (bibliographic data confirmed in Crossref or the arXiv listing, text not read; it says nothing about the content), *second-hand* (known through a paper that quotes it), *recalled* (from memory, not verified), **not obtained**. The list was completed and corrected by the SCHOLAR in the stand-behind round (T039 §4; `work/scholar_T036_citations.py`, 93 Crossref queries and 37 arXiv identifiers); the three entries that the ARCHITECT had given from memory at T035 (Chenciner–Montgomery, Moore, Gordon 1977) were verified and were right.

- Bates, Śniatycki, "On the period-energy relation", Proc. Amer. Math. Soc. 114 (1992) 877–878. *Abstract.*
- Bolotin, Treschev, "Hill's formula", Russian Math. Surveys 65 (2010) 191–257, arXiv:1006.1532. *Read (§1, §3.7, §6, A.3); Theorem 6.3 not audited.* Bolotin, Treschev, "Quasiperiodic version of Gordon's theorem", Regul. Chaotic Dyn. 28 (2023) 5–13. *Abstract.*
- Calleja, García-Azpeitia, Lessard, Mireles James, "From the Lagrange polygon to the figure eight I: numerical evidence extending a conjecture of Marchal", Celest. Mech. Dyn. Astron. 133 (2021) 10; arXiv:2012.10759. *Read (§3.3, Remark 3).*
- Calleja, García-Azpeitia, Hénot, Lessard, Mireles James, "From the Lagrange triangle to the figure eight choreography: proof of Marchal's conjecture", arXiv:2406.17564; Trans. Amer. Math. Soc., doi 10.1090/tran/9779 (online 2026). *Read (§1, §2.1–2.2, §5; the text read is arXiv:2406.17564v3).* Cited as Calleja et al. 2024.
- K.-C. Chen, "Binary decompositions for planar $N$-body problems and symmetric periodic solutions", Arch. Ration. Mech. Anal. 170 (2003) 247–276; Chen, Lin, "On action-minimizing retrograde and prograde orbits of the three-body problem", Comm. Math. Phys. 291 (2009) 403–441. *Second-hand (Kuang–Yan, arXiv:1710.09960, Thm 4.1).*
- Chen, Tong, "Finiteness of planar central configurations of five bodies for all positive masses: on Smale's sixth problem", arXiv:2610.16107. *Abstract.*
- Chenciner, ICM 2002 survey, arXiv:math/0304449. *Read (§4).* Chenciner, Desolneux, "Minima de l'intégrale d'action et équilibres relatifs de $n$ corps", C. R. Acad. Sci. Paris Sér. I 326 (1998) 1209–1212. *Second-hand.*
- Chenciner, Féjoz, Montgomery, "Rotating Eights I: the three $\Gamma_i$ families", Nonlinearity 18 (2005) 1407–1424. *Read.* Cited as CFM.
- Chenciner, Montgomery, "A remarkable periodic solution of the three-body problem in the case of equal masses", Ann. of Math. (2) 152 (2000), no. 3, 881–901; arXiv:math/0011268; doi 10.2307/2661357. *Record verified; not read in this session.*
- Crandall, Rabinowitz, "Bifurcation from simple eigenvalues", J. Funct. Anal. 8 (1971) 321–340 (used in §5.8). *Record verified.*
- Creagh, Littlejohn, "Semiclassical trace formulae for systems with non-Abelian symmetry", J. Phys. A 25 (1992) 1643–1669. *Read.* Creagh, Littlejohn, "Semiclassical trace formulas in the presence of continuous symmetries", Phys. Rev. A 44 (1991) 836–850. *Record verified.*
- Davletshin, "Hill's formula for $g$-periodic trajectories of Lagrangian systems", Tr. Mosk. Mat. Obs. 74 (2013) 75–113; English: Trans. Moscow Math. Soc. 2013, 65–96. *Read (Russian original: §1, §5.1, §5.5–5.6).*
- Dmitrašinović, Šuvakov, Phys. Lett. A 379 (2015) 1939–1945, arXiv:1507.08096; Dmitrašinović, Hudomal, Shibayama, Sugita, J. Phys. A 51 (2018) 315101, arXiv:1705.03728; Janković, Dmitrašinović, Phys. Rev. Lett. 116 (2016) 064301, arXiv:1604.08358. *Read.*
- Duistermaat, "L'indice de Morse dans le calcul variationnel", Séminaire Goulaouic–Schwartz 1973–74, exposé XXV. *Read (all 13 pages; statements with a sketch of proof).* Duistermaat, "On the Morse index in variational calculus", Adv. Math. 21 (1976) 173–195. **Not obtained.**
- Elyseeva, "The comparative index for conjoined bases of symplectic difference systems", in *Difference Equations, Special Functions and Orthogonal Polynomials*, World Scientific 2007, 168–177. *Record verified.*
- Fenucci, "A generalization of Gordon's theorem to arbitrary winding number", arXiv:2610.31872. *Read (§1).*
- Fujiwara, Fukuda, Kameyama, Ozaki, Yamada, "Synchronised similar triangles for three-body orbit with zero angular momentum", J. Phys. A 37 (2004) 10571–10584; arXiv:math-ph/0404056. *Read.* Cited as FFKOY.
- Fukuda, Fujiwara, Ozaki, J. Phys. A 51 (2018) 145201 (arXiv:1710.04834); J. Phys. A 52 (2019) 185201 (arXiv:1901.00115). Fujiwara, Fukuda, Ozaki, arXiv:2002.03496 (the order of the authors differs). *Read.* Cited as FFO.
- Galán, Muñoz-Almaraz, Freire, Doedel, Vanderbauwhede, "Stability and bifurcations of the figure-8 solution of the three-body problem", Phys. Rev. Lett. 88 (2002) 241101. **Not obtained** (abstract only; known through FFO).
- Gimeno, Jorba, Jorba-Cuscó, Nicolás, "Families of relative periodic orbits in the planar three-body problem via consecutive alignments", arXiv:2609.01585. *Read (abstract, §4.1).* (The title page has four authors, the arXiv listing three.)
- Gordon, "On the relation between period and energy in periodic dynamical systems", J. Math. Mech. 19 (1969/70), no. 2, 111–114; doi 10.1512/iumj.1970.19.19010. *Record verified; content second-hand (abstract of Bolotin–Treschev 2023; Bates–Śniatycki 1992); its hypotheses were not seen.* Gordon, "A minimizing property of Keplerian orbits", Amer. J. Math. 99 (1977), no. 5, 961–971; doi 10.2307/2373993. *Abstract; statement second-hand (Fenucci, Thm 1.1; Chenciner's ICM survey).* (Crossref gives only the first page; the last is from Fenucci's reference list.)
- Hénon, "A relation in families of periodic solutions", Celest. Mech. 15 (1977) 99–105. *Read in full (ADS scan `1977CeMec..15...99H`, read as images).* Hénon, "A family of periodic solutions of the planar three-body problem, and their stability", Celest. Mech. 13 (1976) 267–285. *Read (pp. 267, 275–282 of the ADS scan; not its Table I, not its reference list, not p. 283).* Hénon, "Families of periodic orbits in the three-body problem", Celest. Mech. 10 (1974) 375–388. *Record verified.* Hénon, Astron. Astrophys. 28 (1973) 415 and 30 (1974) 317 ("Vertical stability of periodic orbits in the restricted problem. II. Hill's case"). *Second-hand records; the title of the first is not confirmed.*
- Hristov, Hristova, Tanikawa, "An extensive search for stable periodic orbits of the equal-mass zero angular momentum three-body problem", New Astronomy 125 (2026) 102528; arXiv:2510.22802. *Read (abstract, §2, §5.2–5.3).*
- Hu, Portaluri, Yang, "A dihedral Bott-type iteration formula and stability of symmetric periodic orbits", Calc. Var. Partial Differential Equations 59 (2020) 51; arXiv:1705.09173. *Read (Theorem 3).* Hu, Sun, Comm. Math. Phys. 290 (2009) 737–777. *Abstract.* Hu, Wang, "Conditional Fredholm determinant for the $S$-periodic orbits in Hamiltonian systems", J. Funct. Anal. 261 (2011) 3247–3278. *Second-hand.* Hu, Wu, Yang, "Morse index theorem of Lagrangian systems and stability of brake orbit", J. Dynam. Differential Equations 32 (2020) 61–84; arXiv:1805.02018. *Read (§1).*
- Kapela, Simó, "Computer assisted proofs for nonsymmetric planar choreographies and for stability of the Eight", Nonlinearity 20 (2007) 1241–1255. *Read (2006 preprint).* Kapela, Simó, "Rigorous KAM results around arbitrary periodic orbits for Hamiltonian systems", Nonlinearity 30 (2017) 965–986, arXiv:1105.3235. *Read (§5.2; scope).*
- Kapela, Zgliczyński, "The existence of simple choreographies for the $N$-body problem: a computer-assisted proof", Nonlinearity 16 (2003) 1899–1918, arXiv:math/0304404. *Read (abstract, §3).*
- Katz, "On the number of unstable modes of an equilibrium", Mon. Not. R. Astron. Soc. 183 (1978) 765–770. *Abstract.* Maddocks, "Stability and folds", Arch. Ration. Mech. Anal. 99 (1987) 301–328. *Abstract.*
- Kuang, Yan, "Existence of prograde double-double orbits in the equal-mass four-body problem", arXiv:1710.09960. *Read (Thm 4.1).*
- Le Tiec, Blanchet, Whiting, Phys. Rev. D 85 (2012) 064039, arXiv:1111.5378. *Second-hand.* Le Tiec, "First law of mechanics for compact binaries on eccentric orbits", Phys. Rev. D 92 (2015) 084021, arXiv:1506.05648. *Read (eqs. (2.10)–(2.11)).*
- Li, Liao, Sci. China Phys. Mech. Astron. 60 (2017) 129511, arXiv:1705.00527; Li, Jing, Liao, Publ. Astron. Soc. Japan 70 (2018) 64, arXiv:1709.04775: catalogues of periodic orbits with equal and unequal masses. *Data used* (the SCHOLAR cites arXiv:1709.04775 for the fitted period laws, T010). The Sofia catalogues of satellites and choreographies of the eight (Hristov et al.). *Data used.*
- Long, Adv. Math. 154 (2000) 76–131; *Index Theory for Symplectic Paths with Applications*, Progr. Math. 207, Birkhäuser 2002. *Records verified; not read.*
- Marchal, "The family P$_{12}$ of the three-body problem: the simplest family of periodic orbits, with twelve symmetries per period", Celest. Mech. Dyn. Astron. 78 (2000) 279–298. *Record verified; second-hand* (the year is 2000; Nauenberg prints 2001).
- Moeckel, Montgomery, Venturelli, "From brake to syzygy", Arch. Ration. Mech. Anal. 204 (2012) 1009–1060, arXiv:1109.1089. *Read.*
- Montaldi, "Persistence and stability of relative equilibria", Nonlinearity 10 (1997) 449–466 (cited as 1997a). *Read (introduction, Thm 3.1, 3.2).* Montaldi, "Persistance d'orbites périodiques relatives dans les systèmes hamiltoniens symétriques", C. R. Acad. Sci. Paris Sér. I 324 (1997) 553–558 (cited as 1997b). *Record verified;* **not obtained** (*second-hand via Wulff–Roberts*). Montaldi, "Bifurcations of relative equilibria near zero momentum in Hamiltonian systems with spherical symmetry", J. Geom. Mech. 6 (2014) 237–260, arXiv:1311.2247. *Read (introduction, Thm 2.1, 3.1, 3.3, §4).*
- Montaldi, Roberts, "Relative equilibria of molecules", J. Nonlinear Sci. 9 (1999) 53–88. *Read (Thm 0.1, 2.1, 2.7, 2.8, Prop. 3.1).*
- Montgomery, "The geometric phase of the three-body problem", Nonlinearity 9 (1996) 1341–1360, arXiv:dg-ga/9510005. *Read (§1, §2).* Montgomery, "Infinitely many syzygies", Arch. Ration. Mech. Anal. 164 (2002) 311–340, arXiv:math/0110300 (the arXiv title is "Infinitely many eclipses"). *Read.* Montgomery, "The zero angular momentum, three-body problem: all but one solution has syzygies", Ergodic Theory Dynam. Systems 27 (2007) 1933–1946, arXiv:math/0601269 (arXiv title "The only syzygy-free solution is Lagrange's"). *Read.*
- Moore, "Braids in classical dynamics", Phys. Rev. Lett. 70 (1993), no. 24, 3675–3679; doi 10.1103/PhysRevLett.70.3675. *Record verified; not read.*
- Muñoz-Almaraz, Galán-Vioque, Freire, Vanderbauwhede, working note (2005; Zenodo 10.5281/zenodo.1500051). *Read.*
- Nauenberg, "Periodic orbits for three particles with finite angular momentum", Phys. Lett. A 292 (2001) 93–99. *Record verified; second-hand (through his paper of 2005).* Nauenberg, "Continuity and stability of families of figure eight orbits with finite angular momentum", Celest. Mech. Dyn. Astron. 97 (2007) 1–15; arXiv:math/0504283 (cited as Nauenberg 2005). *Read (abstract, introduction, §IV, references) by the HERETIC (T037) and by the SCHOLAR (T039).*
- Patrick, Roberts, Nonlinearity 13 (2000) 2089–2105, arXiv:math/9902098. *Abstract and introduction.*
- Portaluri, Wu, Yang, "Linear instability of periodic orbits of free period Lagrangian systems", Electron. Res. Arch. 30 (2022) 2833–2859, arXiv:2109.12022. *Read (§1.1).*
- Roberts, "Linear stability analysis of the figure-eight orbit in the three-body problem", Ergodic Theory Dynam. Systems 27 (2007) 1947–1963. *Abstract.*
- Routh, "On Laplace's three particles, with a supplement on the stability of steady motion", Proc. London Math. Soc. 6 (1874–75) 86–97. *Record verified.* Schubart, "Numerische Aufsuchung periodischer Lösungen im Dreikörperproblem", Astron. Nachr. 283 (1956) 17–22. *Record verified.* (Both are named in §8.) Gascheau (1843): *not checked.*
- Šepitka, Šimon Hilscher, "Comparative index and Sturmian theory for linear Hamiltonian systems", J. Differential Equations 262 (2017) 914–944. *Abstract.*
- Simó, "Dynamical properties of the figure eight solution of the three-body problem", Barcelona preprint (2001); Contemp. Math. 292 (2002) 209–228. *Read (full text).*
- Swift, Wiesenfeld, "Suppression of period doubling in symmetric systems", Phys. Rev. Lett. 52 (1984) 705–708. *Abstract.*
- Tomar, "Smale's sixth problem for five bodies in the plane, with a proof formalized in Lean", arXiv:2610.13100; "Uniqueness of four-body convex central configurations for all masses", arXiv:2609.35632. *Abstracts.* The Lean 4 project "Kepler's Laws from Comoment Maps". *Blueprint and README read; not confirmed to be free of `sorry`.*
- Tsygvintsev, "On some collinear configurations in the planar three-body problem", Nonlinearity 36 (2023) 6827–6838, arXiv:2211.02512. *Read in full.* Tsygvintsev, "Velocity syzygies and bounding syzygy moments in the planar three-body problem", C. R. Math. 362 (2024) 1785–1791, arXiv:2407.09800. *Read.* Tsygvintsev, "On the existence of generalised syzygies in the planar three-body problem", C. R. Math. 361 (2023) 331–335. *Read (T006).*
- Venturelli, "Une caractérisation variationnelle des solutions de Lagrange du problème plan des trois corps", C. R. Acad. Sci. 332 (2001) 641–644; Zhang, Zhou, "A minimizing property of Lagrangian solutions", Acta Math. Sin. (Engl. Ser.) 17 (2001) 497–500. *Second-hand (via Chenciner's surveys).*
- Wulff, "Persistence of Hamiltonian relative periodic orbits", J. Geom. Phys. 48 (2003) 309–338. **Not obtained**; its Theorem 4.2 is known through Wulff–Schebesch (Thm 3.21), Wulff 2006 and Wulff–Schilder 2009. Wulff, "Relative periodic points of symplectic maps: persistence and bifurcations", J. Difference Equ. Appl. 12 (2006) 1179–1191. *Read (§1–3).*
- Wulff, Roberts, "Hamiltonian systems near relative periodic orbits", SIAM J. Appl. Dyn. Syst. 1 (2002) 1–43. *Read (§1, Cor. 4.8, Thm 4.9).*
- Wulff, Schebesch, "Numerical continuation of Hamiltonian relative periodic orbits", J. Nonlinear Sci. 18 (2008) 343–390. *Read (author's text: Def. 3.11, Thm 3.17, Def. 3.18–Thm 3.21, Cor. 4.3, §4.4–4.5).*
- Wulff, Schilder, "Numerical bifurcation of Hamiltonian relative periodic orbits", SIAM J. Appl. Dyn. Syst. 8 (2009) 931–966. *Read (§1, §2.5, §4.4).*

Still not obtained after the stand-behind round: Wulff 2003, Duistermaat 1976, Montaldi 1997b, Galán et al. 2002, Gordon 1969/70 (open copies of the first three are listed; the servers refused).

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
python3 tools/leancheck.py lean/Ouroboros/ThreeBody/Clock.lean --axioms Ouroboros.ThreeBody.Newton.syzygy_clock_explicit
python3 tools/leancheck.py lean/Ouroboros/ThreeBody/EightCertificateRunB.lean --axioms Ouroboros.ThreeBody.EightCertificate.runB_tumbling_order

# a work file
python3 tools/leancheck.py council/sessions/20261211-three-body-ii/work/skeptic_T020_gap.lean
```

Scripts: Python 3 with NumPy, SciPy, SymPy, mpmath; the certificate needs python-flint (Arb); the CRAFTSMAN's integrators are C (five sources: `work/craftsman_T012_logh.c`, `work/craftsman_T013_var.c`, `work/craftsman_T018_traj.c`, `work/craftsman_T027_var3.c`, `work/craftsman_T027_quad.c`; the Python libraries build them if the `.so` is missing). Each script of §13 writes the output file that this paper quotes (for the census: `craftsman_T036_census_digest.out`). The names after `--axioms` must be fully qualified, as above; with the bare names printed in the draft the two commands returned "Unknown constant" (HERETIC T037). The certificate: `python3 work/visionary_T022_eight.py 32 40 512` (run A, about five minutes; it rewrites `visionary_T022_certificate.json`, whose bounds are rounded to nearest: read the log, not that file) and `python3 work/visionary_T032_rerun.py` with no arguments (run B with exact endpoints, about five minutes; with run-A parameters it would overwrite the exact JSON of run B, on which `certificate_of_runB` rests). The transcript (`transcript.md`), the lab notebook (`notebook/verified.md`, `conjectures.md`, `dead_ends.md`) and the members' turn files in `work/` are the record from which this paper was written; where this paper and the transcript differ, the transcript is right.
