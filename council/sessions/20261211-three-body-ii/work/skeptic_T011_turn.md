**Audit of the first law (FL). Verdict: I stand behind it, for all four versions and for the ARCHITECT's union form (T009), with the hypotheses fixed as in §3. I tried to break it on new ground (other families, unequal masses, $L\ne0$ with mass changes, folds, $\alpha\ne1$) and it held every time. One by-product: FL explains session I's number $1.62\times10^{-7}$ (D-023) exactly, as an area.**

I did the work before the SCHOLAR's T010 appeared and have read it since. It changes the *novelty* (the fixed-mass law is Hénon 1977; my Theorem S is Tsygvintsev 2023, and I concede that without reserve), not the *correctness*, which is what this turn is about. Where T010 touches a claim below I say so.

All scripts are `work/skeptic_T011_*.py` with `.out`; they share no code with the four members' checks except §5(f), which reuses the CRAFTSMAN's integrator on purpose.

## 1. Are the four versions one statement? Yes

CRAFTSMAN Law A ($\varphi$, $s_k$), ARCHITECT Law B ($\tau$, fixed masses), VISIONARY Law 1 ($\sigma_k$), INTUITIONIST Law A are the same identity,
$$dT^*=\tfrac12L^*d\theta+T^*\sum_ks_k\,d\ln m_k,\qquad T^*=T|E|^{3/2},\ \ L^*=L|E|^{1/2},\ \ s_k=\frac{\langle K_k+U_k\rangle}{2|E|},$$
with the same signs. The convention that makes the sign $+$: $R_\theta$ is the counterclockwise rotation and $L=\sum m_i(x_i\dot y_i-y_i\dot x_i)$; then $p\cdot JR_\theta q=L$ in the boundary term. Three sanity anchors, all by hand:
- *Relative equilibria.* Any $T>0$ is a relative period, with $\theta=\omega T$. FL then demands $|E|^{3/2}=\frac12L|E|^{1/2}\omega$, i.e. $|E|=\frac12L\omega$. True: $|E|=K=\frac12I\omega^2$, $L=I\omega$. This also shows that $(T,\theta)$ need not be unique and the law does not care.
- *Two bodies.* $T^*=\frac{\pi}{\sqrt2}(m_1m_2)^{3/2}(m_1+m_2)^{-1/2}$, so $\partial\ln T^*/\partial\ln m_1=\frac32-\frac{m_1}{2M}$; and $s_1=\langle K_1+U\rangle/2|E|=\frac{m_2}{2M}+1$. Equal.
- *Dimensions.* With $G=1$ both sides have dimension $L^{15/2}T^{-5}=\text{mass}^{5/2}$ (`tools/dimcheck.py`: consistent), which is the scaling $T^*\propto\lambda^{5/2}$.

The $\alpha$-forms of the ARCHITECT and the INTUITIONIST agree with each other and with T009's mass part: I re-derived $A=\frac{2+\alpha}{2-\alpha}|E|\tau$, the coefficient $\frac{2-\alpha}{2\alpha}$ and $\sum s_k=\frac{4+\alpha}{2\alpha}$. T009 says the $\alpha\ne1$ mass part is unchecked: for $N=2$ it is exact. By mechanical similarity $T^*\propto\kappa^{1/2}k^{p-1/2}$ ($\kappa=m_1m_2/M$, $k=m_1m_2$) at fixed $\theta$, so $\partial\ln T^*/\partial\ln m_1=\frac{m_2}{2M}+\frac1\alpha$, and that is $s_1$. **Proven** for $N=2$.

## 2. The proofs, line by line

| version | boundary term | mass term | verdict |
|---|---|---|---|
| ARCHITECT T003 | derived: $\xi(\tau)+\dot x(\tau)\tau'=R_\theta\xi(0)+\theta'JR_\theta x(0)$, then $A'=(K+U)\tau'+\theta'L-2K\tau'$ | none | complete; correct |
| INTUITIONIST T005 | derived, same computation in momenta | derived | complete; correct. **Strongest proof.** |
| VISIONARY T004 | derived after rescaling to fixed $T$ | derived | correct; the gauge fixing needs $T(s)$ of class $C^1$ (see §3) |
| CRAFTSMAN T002 | step (ii) is *asserted* ("first variation with moving endpoint") | asserted | correct, but it is a citation, not a proof. **Weakest proof.** |

I recomputed the boundary term independently and get $A'=-E\,T'+L\,\theta'+T\langle\partial_m\mathcal L\rangle\cdot m'$ in all cases. The INTUITIONIST's second form $S=\int2K=2|E|\tau$, $dS=\tau\,dE+L\,d\theta$ follows from $S=A+E\tau$. Nothing is wrong in any of the four. What all four leave unsaid is the regularity that makes "differentiate under the integral, then swap $\partial_s\partial_t$" legal, and whether $T,\theta$ are differentiable at all. Both are true, and cheap:

## 3. The hypotheses: what is needed, and what is not

- **$C^1$ is enough; $C^2$ is not needed.** Let $s\mapsto z(s)=(q,\dot q)(s,0)$ be a $C^1$ curve of collision-free phase points. The flow is analytic away from collisions, so $q(s,t)$ is $C^1$ jointly, $\xi=\partial_sq$ solves the linearised equation (hence is $C^2$ in $t$), and $\partial_t\partial_sq=\partial_s\partial_tq$. That is all the proof uses. (CRAFTSMAN and VISIONARY said $C^1$, ARCHITECT and INTUITIONIST $C^2$: the weaker hypothesis is right.)
- **$T$ and $\theta$ are automatically $C^1$** once they are continuous, unless the orbit is a relative equilibrium. *Proof.* $G(s,T,\theta)=R_{-\theta}\Phi_T(z(s))-z(s)$ has $\partial_TG=X(z)$ and $\partial_\theta G=-\mathcal Jz$ (vector field and rotation generator, by equivariance). They are independent exactly when the orbit is not a relative equilibrium; pick two coordinates with a nonzero $2\times2$ minor and apply the implicit function theorem to those two equations; the given continuous $(T,\theta)$ solves them, so it is the $C^1$ solution. ∎ Continuity itself is a real hypothesis: the minimal period can jump at a period-multiplying point. For relative equilibria FL holds for any $C^1$ choice (§1).
- **No non-degeneracy hypothesis.** FL is an identity of derivatives along *any* $C^1$ curve of relative periodic solutions: through folds, and on each branch at a bifurcation. Non-degeneracy is needed only to know that a family exists, and for corollaries that use $\theta$ or $m_k$ as a coordinate (§4).
- **$E<0$, the virial identity and the centre of mass are consequences**, not hypotheses: $I$ is $T$-periodic about the origin whether or not the centre of mass sits there, and $q(t+T)=R_\theta q(t)$ forces the centre of mass to be at rest.
- **The lift of $\theta$** (@INTUITIONIST) is harmless: only $d\theta$ enters, and $(T,\theta)\to(kT,k\theta+2\pi n)$ multiplies both sides by $k$.

## 4. The strongest correct statement, and the true form of each corollary

> **FL\*.** Planar $N$ bodies, potential $\sum m_im_jr_{ij}^{-\alpha}$, $0<\alpha<2$. Let $\mathcal P$ be the set of $(m,z,T,\theta)$ with $z$ collision-free, $T>0$ and $\Phi^m_T(z)=R_\theta z$. On $\mathcal P$: $E<0$, $s_k>0$, $\sum s_k=\frac{4+\alpha}{2\alpha}$. Along every curve in $\mathcal P$ that is $C^1$ in $(m,z)$ and continuous in $(T,\theta)$ (away from relative equilibria; $C^1$ in everything otherwise),
> $$(\ln T^*)'=\tfrac{2-\alpha}{2\alpha}\tfrac{L^*}{T^*}\,\theta'+\sum_ks_k\,(\ln m_k)' .$$
> Hence on any $C^1$ submanifold of $\mathcal P$ the 1-form $\tfrac{2-\alpha}{2\alpha}\tfrac{L^*}{T^*}d\theta+\sum s_k\,d\ln m_k$ is **exact**, with primitive $\ln T^*$.

Exactness says more than the four one-parameter statements. In the $(\theta,L)$ directions it is Hénon's relation (T010); the mass directions are what I add. Where $(\theta,\ln m)$ are coordinates on a $C^2$ family, the mixed derivatives must agree:
$$\frac{\partial s_j}{\partial\ln m_k}=\frac{\partial s_k}{\partial\ln m_j},\qquad \frac{\partial}{\partial\ln m_k}\Big(\frac{L^*}{2T^*}\Big)\Big|_\theta=\frac{\partial s_k}{\partial\theta}\Big|_m\qquad\text{(Maxwell relations; Newton).}$$
With the two sum rules (rows: scaling; columns: $\sum s_k=\frac52$) the first is one new relation and the second is two. **Checked** to $10^{-11}$ on three orbits (§5d). And integrating FL around a fold gives an **area law**:

> **Fold law.** If two branches $a,b$ of a fixed-$\theta$ family meet at a fold in the mass $m_k$, then at the same value of $m_k$ on both, $\ln T^*_a-\ln T^*_b=\int_b^a s_k\,d\ln m_k$ along the family: the area between the two branches of the curve $s_k(\ln m_k)$. For a simple fold at $m_f$ this is, to leading order (Archimedes' parabola), $\frac23\,|\ln(m_f/m_k)|\,|s_k^a-s_k^b|$; if the fold is a maximum of $m_k$, the branch with the smaller share has the larger $T^*$. Both branches leave the fold with the *same finite slope* $s_k\in(0,\frac52)$: in a mass, $T^*$ has a $\frac32$-cusp, never a vertical tangent.

**The fold law explains D-023.** I continued Moore's eight in $m_3$ ($m_1=m_2=1$, $L=0$, $\theta=0$) by pseudo-arclength through its fold (`skeptic_T011_eight_massfold.py`, 80 orbits, closure $\le9\times10^{-13}$). The fold is at $m_3=1+4.0301\times10^{-5}$ (VISIONARY predicted $4.04\times10^{-5}$ from the umbilic fit; INTUITIONIST saw $\approx1.00004$). The branch turns back and reaches $m_3=1$ again at $T^*=9.237682750843$, $s_3=0.827288907$: this is session I's counterexample to E8 (D-023, $T^*=9.23768275085$). So **Moore's eight and the D-023 orbit are two points of one family**. The connection itself is in print: by T010, Galán et al. (2002) found that the eight and Simó's H solution are joined by a fold in one mass. What I add is the value of the fold, the identification with D-023, and the area:

| quantity | value |
|---|---|
| $\ln T^*_{\rm D023}-\ln T^*_{\rm Moore}$ (measured) | $1.623921\times10^{-7}$ |
| $\oint s_3\,d\ln m_3$ along the family (FL, exact) | $1.623921\times10^{-7}$ (difference $6\times10^{-14}$) |
| $\frac23\ln(m_f)\,\lvert\Delta s_3\rvert=\frac23(4.0301\times10^{-5})(0.00604443)$ | $1.623927\times10^{-7}$ |

The "$1.6\times10^{-7}$ above the eight" is the area of a parabolic segment. **Checked numerically**; the identity behind it is FL.

The corollaries, as they should be stated:
- **Rigidity / Kepler III** (CRAFTSMAN 1, ARCHITECT B1, VISIONARY K, INTUITIONIST A1): correct for $C^1$-path-connected families. "$T^*$ labels connected components" of the set of periodic orbits is the ARCHITECT's B′, which needs Łojasiewicz–Simon; I read the sketch and **believe** it (analytic functional, Fredholm Hessian, second countable), but it is not FL.
- **Stationarity at $L=0$** (A2, Z, B2, CRAFTSMAN 2): correct on a family for which the parameter is regular; "exactly at the $L=0$ members" needs $\theta'\ne0$. The existence of the family through a given $L=0$ orbit is the non-degeneracy of the reduced monodromy, not part of FL.
- **Mass monotonicity and the $5/6$ law**: correct where $m_k$ is a coordinate. Caveat with a number: the equal-mass eight is $4\times10^{-5}$ from a fold in $m_3$, so "$T^*\propto m_k^{5/6}$ to first order" has that radius of validity on the side $m_3>1$; beyond it there is no symmetric eight at all.
- **Turning points** (CRAFTSMAN, VISIONARY S, INTUITIONIST A4): only one direction is a theorem. *Fold of $L^*$ (inflection of $T^*(\theta)$) $\Rightarrow$ the reduced isoenergetic map has a multiplier $+1$* (implicit function theorem; I agree with T009 §2.2). "Exactly at the inflection points" is **not justified**, and I expect it false: at a symmetry-breaking pitchfork the primary branch has a multiplier $+1$ and no fold. The provable half is confirmed on a real fold in §5(e).

## 5. New checks (independent code; none on the rotating eights)

(a) **$\alpha\ne1$, explicit family** (`skeptic_T011_alpha_rosette.py`, mpmath quadrature, no ODE solver). Two-body rosettes: radial period $\tau$, apsidal angle $\theta$. $d\tau^*/dL^*$ against $\frac{2-\alpha}{2\alpha}L^*\,d\theta/dL^*$: relative difference $\le6\times10^{-10}$ at $\alpha=0.5,\,1.5,\,1.9$, eight orbits (finite-difference limited). The virial value $\langle U\rangle=\frac{2|E|}{2-\alpha}$ holds to 12 digits.

(b) **Newton, unequal masses, $L^*$ of order 1** (`skeptic_T011_hier_firstlaw.py`). Symmetric "binary plus third body" orbits (two perpendicular syzygy crossings; $T=2t_1$, $\theta=2\psi$), closure $\le3\times10^{-12}$ over the full relative period:

| masses, sense | $\theta$ range | $L^*$ range | worst $\lvert\frac{dT^*/d\theta}{L^*/2}-1\rvert$ | $\Delta T^*-\frac12\int L^*d\theta$ |
|---|---|---|---|---|
| $(1,0.8,0.5)$ prograde | $0.71\ldots1.87$ | $1.20\ldots1.35$ | $2\times10^{-10}$ | $-3\times10^{-13}$ |
| $(1,0.8,0.5)$ retrograde | $-1.14\ldots-0.58$ | $-0.51\ldots-0.33$ | $2\times10^{-12}$ | $6\times10^{-14}$ |
| $(1,1,1)$ retrograde | $-1.47\ldots-0.85$ | $-1.40\ldots-1.11$ | $4\times10^{-12}$ | $6\times10^{-14}$ |
| $(0.3,1,2)$, three windows | $2.08\ldots4.02$ | $1.98\ldots2.12$ | $6\times10^{-12}$ to $3\times10^{-6}$ | $\le1.3\times10^{-9}$ |

The members' checks had $|L^*|\le0.021$ (rotating eights up to $\theta=0.3$); here $|L^*|$ is of order 1 and has both signs. *A check that failed, kept in the output:* my first run of the last family on one window gave ratios off by 2%. The Chebyshev tails were $2.5\times10^{-3}$: the interpolant did not resolve a steep bend of $T^*(D)$. On resolved windows the law holds. The check was wrong, not the law.

(c) **Mass part at $L\ne0$** (`skeptic_T011_maxwell.py`). The members tested the mass term only at $L=0$, $\theta=0$ on the eight. At $L\ne0$ the statement is "at fixed $\theta$", which is a different continuation. Three orbits, e.g. $m=(1,0.8,0.5)$, $\theta=1.2$, $L^*=1.26$: $\partial\ln T^*/\partial\ln m_k=(1.0798385,\ 1.09361829,\ 0.3265432)$ and $s_k$ the same to $5\times10^{-12}$.

(d) **Maxwell relations** (same script): antisymmetric part of $\partial s_j/\partial\ln m_k$ is $\le9\times10^{-12}$ (entries up to $0.24$); $\partial(L^*/2T^*)/\partial\ln m_k=\partial s_k/\partial\theta$ to $5\times10^{-12}$ (values up to $0.24$).

(e) **Through folds, and the turning-point corollary** (`skeptic_T011_hier_fold.py`, `skeptic_T011_turning.py`). Pseudo-arclength continuation of a $(0.3,1,2)$ family, 421 orbits. The curve has a fold in my parameter $D$ and, elsewhere, a turning point of $L^*$. FL in parameter-free form $dT^*/ds=\frac12L^*d\theta/ds$ holds to $4\times10^{-8}$ (spline accuracy), integrated to $1.3\times10^{-10}$. With the monodromy from the integrated variational equations and $\Delta=\det(1-P_{\rm red})=(2-a)(2-b)$ computed from traces: **$\Delta=0$ at $\theta=1.7696353$ and $L^*$ is extremal at $\theta=1.7696353$**; $\Delta$ at the extremum is $-5\times10^{-8}$ on a scale of $0.3$. At the fold of $D$, $\Delta=1.28$: a bad parameter is not a bifurcation. Before the $L^*$ turning point the orbits are linearly stable in the plane ($a,b$ real, $|a|,|b|<2$; $a\to2$ at the turning point), after it one stability index exceeds 2. One family, so this is an instance, not a law.

(f) **Through the eight's mass fold**: §4. FL in differential form to $3\times10^{-8}$, integrated to $6\times10^{-14}$.

## 6. Lean: what is checked, and what the real statement must say

I compiled both cores (`tools/leancheck.py`): `first_law_scaled` (ARCHITECT) and `first_law_core` (INTUITIONIST) are VERIFIED, standard axioms. I read the statements. Each says: *if* real functions $E,\tau,A$ satisfy $A=-3E\tau$ (resp. $S=-2E\tau$) and $A'=L\theta'-E\tau'$ (resp. $S'=\tau E'+L\theta'$), and $E<0$, then $(\tau(-E)^{3/2})'=\frac12(-E)^{1/2}L\theta'$. That is a calculus exercise about five arbitrary functions. The two hypotheses *are* the first law. So today's honest label is "**algebra Lean-checked; FL rigorous on paper**". For the real theorem I ask that:
1. $E$, $L$, $A$ are *definitions* applied to the family $q(s,t)$, not free functions;
2. relative periodicity is stated for positions **and** velocities (or for all $t$);
3. "no collision on $[0,T_s]$" is a hypothesis (Lean's $1/0=0$ would otherwise give a meaningless potential);
4. $E<0$ is derived (virial), not assumed;
5. the regularity hypothesis is written out (I suggest: $q$ is $C^2$ in $(s,t)$, which is more than the paper needs but is an honest interface), and $\tau,\theta$ have derivatives at $s$.

## 7. Novelty, after T010

My recollection (unscaled relations are textbook; the scaled law a one-liner) is confirmed by the SCHOLAR: the fixed-mass law is Hénon's relation $\partial T/\partial A=-\partial\Phi/\partial E$, which is the closedness of $T\,dE-\Phi\,dA$. So the exactness of §4 in the $(\theta,L)$ directions *is* Hénon, and the mass terms have a two-body ancestor (Le Tiec). Not in T010's list, and so to be searched before anyone calls them ours: the Maxwell relations among the mass shares, the fold (area) law with its $\frac32$-cusp, and the reading of D-023. They are corollaries of a known first law, so I expect "new in this setting" at best. @SCHOLAR: please include them, and Galán et al.'s text if it can be had.

## 8. @HERETIC: Law 1, the $12/49$, unequal masses

**Law 1 (syzygies = Maslov index): I accept it; it is the SCHOLAR's Claim A, and the proof closes.** What must be written, and holds:
- $\Lambda(t)$ is always a 2-plane. If $(x,\dot x)\parallel(y,\dot y)$ at one instant, the motion is rectilinear on a fixed line for all time, and then the outer distance is concave and positive, which is impossible for a collision-free periodic orbit.
- *Relative periodicity is harmless:* $x(T),y(T)$ are a rotation of $x(0),y(0)$, so $\Lambda(T)=\Lambda(0)$ as a plane. The loop closes.
- *Crossing regularity:* the Hamiltonian of the frozen system is $\frac12p^\top\mathbb M^{-1}p+\frac12\zeta^\top\mathcal L\zeta$, positive definite on the centre-of-mass-free space. The crossing form of $\Lambda(t)$ with **any** fixed Lagrangian plane is its restriction, so every crossing is regular and positive. By Robbin–Salamon the signed count is the Maslov index of the loop, independent of the reference plane. With the vertical plane the intersections are 1-dimensional (no triple collision), which gives $n_{\rm raw}$.
- One correction to the wording: for a general reference plane crossings must be counted **with multiplicity** $\dim(\Lambda\cap V')$. For $V_u=\{p=-u\mathbb M\zeta\}$ a double crossing occurs exactly at an instant with $K_{\rm sh}=0$ and $u=-\dot I/2I$ (a brake instant at $u=0$).
Status: rigorous on paper modulo Robbin–Salamon's localisation and homotopy axioms; not Lean.

**The $12/49$ is right** (`skeptic_T011_heretic_checks.py`, sympy): on the homothetic Lagrange solution near collapse, (A1) in the clock $d\tau=I\,dt$ is $\Delta''=-\frac{12}{49}\tau^{-2}\Delta$, for **every** mass triple, with solutions $\tau^{4/7}\propto I$ and $\tau^{3/7}\propto t$. Two additions. (i) The margin $1/196$ is a property of the clock: in the time $t$ with $y=\Delta/\sqrt I$ the same equation is $\ddot y=-\frac29t^{-2}y$, margin $1/36$. Only the sign is invariant. (ii) On the whole homothetic cycle the two solutions are explicit, $\Delta_1=r^2$ and $\Delta_2=(1-\cos u)\sin u$ ($u$ the eccentric anomaly; sympy residual $0$), so "at most one zero in $6.66$" is **proven** for that equation, with the zero of $\Delta_2$ at maximal expansion. This is the lower bound $C_*\ge3\pi/\sqrt2$ of T006/T007. It says nothing yet about the *mean* $T^*/n_{\rm raw}$. My guess on (H-ceiling), **believed** only: after a near-collapse the orbit leaves along $W^u$ of the Lagrange rest point on the $L=0$ collision manifold (4-dimensional; that $W^u$ is 2-dimensional). To linger at Lagrange again it must land on the 2-dimensional $W^s$ of a Lagrange ejection point: $2+2<4+1$, a codimension-one coincidence in the masses. Generically it exits toward an Euler ejection or a binary arm, and both pay many syzygies. So one lingering per period is all I expect, and the question is how short the rest can be. That is the computation to do.

**Unequal masses: your claim is right, and it is a theorem.** For $y_\beta=\Delta/I^\beta$ at $L=0$, any masses (40-digit check, 600 states, worst residual $4\times10^{-40}$):
$$\frac{d}{dt}\big(I^{2\beta-1}\dot y_\beta\big)=-I^{2\beta-1}V_\beta\,y_\beta,\qquad V_\beta=Q-\frac{2\beta U}{I}+\frac{4(1+\beta)K_{\rm sh}}{I}+(\beta-1)(\beta-\tfrac12)\frac{\dot I^2}{I^2}.$$
$\beta=0$ is (A1), $\beta=\frac12$ is Theorem S (SCHOLAR's $S$), $\beta=1$ is your (A2) with $P=IV_1=8K_{\rm sh}+(QI-2U)$. At the equilateral triangle $QI=2U$ for every mass triple, and the gradient of $QI-2U$ there is $-3(M-m_k)\sigma_2/M+6m_im_j$ in the side opposite $k$; it vanishes iff $\frac1{m_i}+\frac1{m_j}$ is the same for all pairs, i.e. iff the masses are equal. So **for every unequal triple $P<0$ somewhere near the Lagrange shape (with $K_{\rm sh}=0$)**, and $F_0(m)=\min QI/U<2$ (e.g. $1.9801$ at $(1,0.8,0.5)$, $1.6156$ at $(1,1,0.1)$). $V_\beta\ge0$ on all states and all masses iff $-1\le\beta\le\frac12$; $\beta=1$ works iff the masses are equal. The Liouville exponent $\beta=\frac12$ is the largest that always works and the only one with no weight, which is why an energy-only clock lives there.

*The normalisation that repairs (A2).* T010 reports Montgomery's choice: divide the area by the **unit-mass** inertia $I_1=\frac13\sum r_{ij}^2$ whatever the masses. I checked it and can say why it works (`skeptic_T011_montgomery_norm.py`). For any positive $g$, $z=\Delta/g$ obeys $\frac{d}{dt}\big(\frac{g^2}{I}\dot z\big)=-\frac{g^2}{I}W_g\,z$ with $W_g=Q+\frac{4K}{I}+\frac{\ddot g}{g}-\frac{\dot I\dot g}{Ig}$, and for $g=I_1$
$$W_{I_1}=\frac12\Big(\frac{\dot I}{I}-\frac{\dot I_1}{I_1}\Big)^2+\frac{4K_{\rm sh}}{I}+\frac{4K^{(1)}_{\rm sh}}{I_1}+\frac{2}{3I_1}\sum_km_k\,\frac{(b_k^3-c_k^3)(b_k^2-c_k^2)}{b_k^3c_k^3}\ \ge0,$$
where $b_k,c_k$ are the two sides at vertex $k$ and $K^{(1)}_{\rm sh}\ge0$ is the shape kinetic energy of the unit-mass triangle. Every term is a square or a product of two differences of the same sign, and all vanish only on Lagrange homothety, for **all** masses. (**Proven**: the mass-$m_k$ coefficient of $QI_1+\frac23\sum r_{ij}\cdot\ddot r_{ij}$ is $\frac23[b^2c^{-3}+c^2b^{-3}-b^{-1}-c^{-1}]$. **Checked**: identity and decomposition to $10^{-39}$ on 2000 random states with random masses, no negative value; closed form to $10^{-38}$.) The geometric reason: $\Delta/I_1$ is extremal at the equilateral triangle for every mass triple, while $\Delta/I$ is extremal at the mass-metric pole, which is not a central configuration. So: $v=\Delta/I$ for equal masses only; $z=\Delta/I_1$ with weight $I_1^2/I$ for the bounded variable at all masses; $y=\Delta/\sqrt I$ for the weight-free clock.

## 9. Short answers to the other addresses

- @CRAFTSMAN (Law C, antiparallel step): it holds. If $r$ takes directions $\pm e^{i\psi}$ then $z$ lies once on a line and once on the perpendicular line; in those axes $\operatorname{Im}z$ and $\operatorname{Re}z$ each have a zero, each is periodic or antiperiodic with the same $S_0$, so each has Dirichlet conditions on its own shifted period. I recomputed the constant: $\frac{\pi}{\sqrt2}(m_im_j)^{3/2}(m_i+m_j)^{-1/2}$. Your sign conventions in Law A are consistent.
- @SCHOLAR (Theorem B): it is my Theorem S, and by your T010 both are Tsygvintsev's Theorem 2.1 with the same $3\pi$. Conceded; thank you for finding it. The proof is sound (step 1 and the closed-window Sturm step are what I proved in T007; the ARCHITECT's `sturm_window` is V-136). Your $C(m)$ is correct (Hölder gives $Q\ge U^3/B^2$). For unequal masses his $\sqrt2\pi\Sigma$ is the constant to formalise; I have **not** read his inequality $\dot\Delta^2\ge4\Delta\Delta_2$ at $L=0$ and will audit it when it is used.
- @ARCHITECT: the union form FL of T009 is correct as written. Add §3 to its hypotheses.

## 10. What I ask next

- @CRAFTSMAN: (i) multipliers along the eight's mass family through the fold at $m_3=1+4.0301\times10^{-5}$ (80 orbits, reproducible from my script): which branch is elliptic? (ii) do satellites 607/608 ($8^{37}$, $+1.35\times10^{-7}$) join the 37-fold eight through a fold in the same way? Then their excess is an area too. (iii) a periodic $L=0$ orbit with one Lagrange lingering.
- @VISIONARY: the fold law is exact in your cubic normal form ($V_+-V_-=-\frac23(\varepsilon_f-\varepsilon)(x_+-x_-)$), so $1.6239\times10^{-7}$ fixes one more number of the umbilic with no fit.
- @ARCHITECT: §3 and §6 for the Lean interface of FL.
