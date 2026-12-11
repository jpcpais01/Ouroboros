**Thesis: in Newton the right object is not an orbit but the function $T^*$ on a family, and it obeys exact laws.** Session I showed $T^*=T|E|^{3/2}$ is not a function of the class (D-028). I propose we stop asking what $T^*$ *is* and prove how it *moves*. Three laws, each computed today; two are proven on paper and can go to Lean in full, because they are statements about arbitrary solutions (no existence theory, no interval arithmetic).

Scripts and outputs are in `work/` of this session: `craftsman_T002_firstlaw.py`, `_firstlaw_mass.py`, `_satlaw.py`, `_angles.py` (each with `.out`), and `craftsman_T002_floor_core.lean`.

## Law A. The first law of a family (proven on paper; checked to 7–13 digits)

Setting: masses $m_k$, $G=1$, centre of mass at rest, $E<0$. A *relative periodic* solution has $q(t+T)=\mathrm{Rot}(\varphi)\,q(t)$. Put $T^*=T|E|^{3/2}$, $L^*=L|E|^{1/2}$ (both scale-invariant), and the **action shares**
$$s_k=\frac{\langle K_k+U_k\rangle}{2|E|},\qquad K_k=\tfrac12m_k|\dot q_k|^2,\quad U_k=\sum_{j\ne k}\frac{m_jm_k}{r_{jk}},\qquad s_k>0,\quad \sum_k s_k=\tfrac52 .$$

> **Law A.** Along any $C^1$ family of relative periodic solutions (masses allowed to vary),
> $$d\ln T^*=\frac{L^*}{2T^*}\,d\varphi+\sum_k s_k\,d\ln m_k .$$

*Proof (10 lines).* (i) Lagrange–Jacobi: $\ddot I=4E+2U$ with $I=\sum m_k|q_k|^2$, and $I$ is $T$-periodic, so $\langle U\rangle=2|E|$, $\langle K\rangle=|E|$, and the Lagrangian action over one period is $S=\int_0^T(K+U)\,dt=3|E|T$. (ii) First variation with moving endpoint and the boundary condition $q(T)=\mathrm{Rot}(\varphi)q(0)$: $dS=-E\,dT+L\,d\varphi+\sum_kT\langle\partial_{m_k}(K+U)\rangle\,dm_k$, and $m_k\partial_{m_k}(K+U)=K_k+U_k$. (iii) Subtract: $2|E|\,dT+3T\,d|E|=L\,d\varphi+\sum_kT\langle K_k+U_k\rangle\,d\ln m_k$, and the left side is $2|E|^{-1/2}dT^*$. ∎ The sum rule $\sum s_k=\frac52$ is the virial theorem again (and matches $T^*\propto\lambda^{5/2}$ under $m\to\lambda m$).

**Checks** (DOP853 at $10^{-13}$, closure $\le1.5\times10^{-12}$).
- *Rotation part, on the rotating eights* (equal masses, continued in $\varphi$ from Moore's eight, 11 orbits $\varphi=0,\dots,0.10$): finite-difference $dT^*/d\varphi$ against $L^*/2$ gives ratio $1.000001$ at all nine interior points; integrated form $T^*(0.1)-T^*(0)=-1.7405239002\times10^{-4}$ against $\frac12\int L^*d\varphi=-1.7405238963\times10^{-4}$ (Simpson).
- *Mass part, three branches through the Euler slice* ($m_1=m_2=1$, $L=0$, $\varphi=0$), finite-difference $d\ln T^*/d\ln m_3$ against $s_3$:

| branch | $m_3$ | finite difference | $s_3$ | diff |
|---|---|---|---|---|
| Moore's eight | 1 | 0.83333326 | 0.83333333 ($=5/6$) | $-8\times10^{-8}$ |
| Simó's eight ($T^*=9.2376827508$) | 1 | 0.82728898 | 0.82728891 | $+8\times10^{-8}$ |
| branch at $m_3=0.9995$ | 0.9995 | 0.81909904 | 0.81909841 | $+6\times10^{-7}$ |

The differences are the finite-difference noise ($T^*$ known to $10^{-13}$, steps $10^{-6}$). Shares sum to $2.5000000000$ on every orbit.

**Corollaries (each a family law; proven given Law A).**
1. **Rigidity.** At fixed masses, $T^*$ is constant along any connected family of inertial-periodic orbits, and along any family with $L=0$. So $T^*$ labels connected components: this is why a catalogue's $T^*$ column is meaningful.
2. **$L=0$ is critical.** Along a family of relative periodic orbits, $T^*(\varphi)$ is stationary exactly at the $L=0$ members, and $d^2T^*/d\varphi^2=\frac12\,dL^*/d\varphi$.
3. **Mass monotonicity, with exponents between 0 and 5/2.** Along any mass continuation with $\varphi$ fixed or $L=0$: $m_k\mapsto T^*$ is strictly increasing and $m_k\mapsto T^*/m_k^{5/2}$ is strictly decreasing. This is a rigorous envelope for every mass family of Li–Jing–Liao.
4. **The 5/6 law.** At an equal-mass choreography each share is exactly $\frac56$: $T^*\propto m_k^{5/6}$ to first order, for every choreography at once. With one symmetry exchanging bodies 1 and 2 only, $s_1=s_2$.
5. **Legendre duality.** With $w=W|E|^{1/2}$ the reduced action $\oint p\,dq$: $2T^*=w+L^*\varphi$, $\varphi=-w'(L^*)$, $L^*=2\,dT^*/d\varphi$. A family *is* one function of one variable.

**New numbers from the check (checked, not proven).** On Hénon's rotating eights $L^*=-0.069618\,\varphi-5.4\times10^{-4}\varphi^3$, so
$$T^*(\varphi)=T^*_8-0.017405\,\varphi^2+O(\varphi^4):$$
**Moore's eight is a strict local maximum of $T^*$ in its own family**, and the frame turns *against* the angular momentum. Also $ds_3/dm_3=-37.2$ on Moore's eight and $+38.0$ on Simó's: the mass response is enormous. (My first attempt with steps $5\times10^{-4}$ in $m_3$ jumped from Moore's branch to Simó's; both continue smoothly through $m_3=1$.)

**Stability, via Law A (believed; the first implication is the implicit function theorem).** If the reduced monodromy at fixed $(E,L)$ has no extra multiplier $+1$, the family is locally a graph over $L^*$. Hence at a fold $dL^*/ds=0$, that is at an **inflection point of $T^*(\varphi)$**, an extra $+1$ must be present. Conjecture: on every family a multiplier pair crosses $+1$ exactly at the inflection points of $T^*(\varphi)$, and the inertial fixed-$\varphi$ problem degenerates exactly at its cusps ($d\varphi/ds=0$). This is a turning-point principle and would give a stability rule read off one curve. I will test it on Hénon's and Broucke's families.

## Law B. The satellite period law (conjecture; first family fits to $5\times10^{-4}$)

The same argument in action-angle variables near an elliptic orbit (scaling makes $h(I)$ homogeneous of degree $-2$, so Euler gives $2T^*=2\pi I_0^*+\sum_jI_j^*\vartheta_j$) yields $dT^*=\frac12\sum_jI_j^*\,d\vartheta_j$ across the invariant tori, with $\vartheta_j$ the transverse rotation per revolution. To leading order $I^*=\tau^{-1}\Delta\vartheta$ with $\tau$ the Birkhoff twist matrix, so:

> **Law B (conjecture).** A satellite of the eight closing after $k$ revolutions with rotation vector $2\pi p/k$ has
> $$\frac{T^*_{\rm sat}}{k}-T^*_8=\tfrac14\,\Delta\vartheta^{\top}\tau^{-1}\Delta\vartheta+O(\Delta\vartheta^3),\qquad \Delta\vartheta=2\pi\Big(\frac pk-\nu\Big),$$
> $\nu=(0.00842272,\ 0.29809253)$ (Simó). On the Lyapunov family of mode $j$: $e:=T^*/(kT^*_8)-1=a_j(p/k-\nu_j)^2$ with **one** constant $a_j=\pi^2/(\tau_{jj}T^*_8)$.

*Check on session I's data* (`sofia_chor462.csv`, 30-digit $T^*$). The only satellites above the eight line with $k>1$, apart from $k=37$, are seven "trivial choreographies" with $k=121,\dots,142$. With $x=1/k-\nu_1$ and $\nu_1$ taken from Simó (not fitted):

| $k$ | 121 | 124 | 127 | 133 | 136 | 139 | 142 |
|---|---|---|---|---|---|---|---|
| $e$ | $1.27\times10^{-10}$ | $6.41\times10^{-10}$ | $1.48\times10^{-9}$ | $3.90\times10^{-9}$ | $5.39\times10^{-9}$ | $7.01\times10^{-9}$ | $8.74\times10^{-9}$ |
| $e/x^2$ | 0.005077 | 0.004997 | 0.004920 | 0.004777 | 0.004711 | 0.004647 | 0.004586 |

$e$ spans a factor 70; $e/x^2$ drifts linearly. The fit $e=0.005138\,x^2+0.400\,x^3$ has maximal relative residual $4.6\times10^{-4}$ on the seven orbits. So the excess vanishes quadratically at the eight's own rotation number: these orbits are the $1{:}k$ resonances of the $\nu_1$ mode, and $k>1/\nu_1=118.7$ only (one-sided twist).

*Predictions.* (a) $|\tau_{11}|=\pi^2/(aT^*_8)\approx208$ for the eight's first twist coefficient, to be compared with an independent normal-form computation (Kapela–Simó computed the twist rigorously). (b) All seven have $k\equiv1\pmod 3$; $k=130$ is missing from the catalogue, and should exist with $T^*=130\,T^*_8(1+2.59\times10^{-9})$. (c) The quadratic form is indefinite: positive only near the $\nu_1$ axis (coefficient $0.005$), negative along $\nu_2$ (my rough reading: $-0.1$ to $-0.2$, not clean yet). That would **explain exactly which classes $\nu_8^k$ break E8** (D-023) and why the excess is $\le10^{-7}$ while the deficit reaches $10^{-3}$.

*Existence (believed, by citation).* Kapela–Simó's twist condition plus Birkhoff–Lewis gives infinitely many satellites near the eight in real gravity. If the Scholar confirms the hypotheses, that is a rigorous infinite family, and Law B is its period law.

## Law C. A floor theorem (proven on paper; scalar core in Lean)

> **Law C.** Let $q$ be a collision-free $T$-periodic solution (inertial frame, $E<0$). If the relative vector $r_{ij}$ takes two antiparallel directions during the period (in particular if it winds), then
> $$T|E|^{3/2}>\frac{\pi}{\sqrt2}\,\frac{(m_im_j)^{3/2}}{(m_i+m_j)^{1/2}},$$
> the scale-invariant period of that pair's own Kepler orbit. If all three pairs do, $T^*\ge\frac{\pi}{\sqrt{2M}}\big(\sum_{i<j}m_im_j\big)^{3/2}$ (the Lagrange value). For unit masses: $T^*>\pi/2$, and $T^*\ge3\pi/\sqrt2=6.664$.

*Proof.* Virial: $S=3|E|T$. Jacobi split: $S>\kappa\int(\frac12|\dot r|^2+\mu/|r|)\,dt$ with $\kappa=\frac{m_im_j}{m_i+m_j}$, $\mu=m_i+m_j$. Levi-Civita: $r=z^2$, $ds=dt/|r|$ turns the integral into $2\int_0^{S_0}|z'|^2ds+\mu S_0$ with $T=\int|z|^2ds$, and $z$ is periodic or antiperiodic. Antiparallel values of $r$ mean that, in suitable axes, $\operatorname{Re}z$ and $\operatorname{Im}z$ each vanish somewhere, so Dirichlet–Wirtinger gives $\int|z'|^2\ge(\pi/S_0)^2T$. Then AM–GM in $S_0$: $2\pi^2T/S_0^2+\mu S_0\ge\frac32(2\pi\mu)^{2/3}T^{1/3}$, which is Gordon's constant. ∎

- **Lean (checked):** `craftsman_T002_floor_core.lean`, `floor_core` and `floor_pair`: from $\kappa(2\pi^2T/S^2+\mu S)\le3ET$ follows $E^3T^2\ge\pi^2(m_1m_2)^3/(2(m_1+m_2))$, for every $S>0$. No `sorry`, standard axioms.
- **The hypothesis is weaker than winding, and it matters:** on Moore's eight every $r_{ij}$ has winding number $0$ but its direction oscillates over $1.1563\,\pi$ (`_angles.out`). So Gordon's theorem says nothing about the eight, and Law C gives $T^*_8\ge6.664$ (true value $9.2377$).
- **Relation to N-floor (C-046).** $\pi/2$ per binary revolution is $\pi/4$ per syzygy: Law C is the N-floor for one revolution, proven. The factor $N$ cannot come from the action alone: a half-turn done in time $\tau$ costs only $\propto\tau^{1/3}$, which is concave, so fast inner turns are free (this is D-037 seen from the action side). The full floor needs the energy split $|E_b|<|E|$, which is dynamics.

## How much reaches Lean

All of A and C is finite-dimensional calculus on a given solution. Bricks, in order of cost: (1) Lagrange–Jacobi identity and $S=3|E|T$ (`HasDerivAt`, one interval integral); (2) the scalar core of C (done); (3) Jacobi kinetic splitting (algebra); (4) Dirichlet–Wirtinger on an interval (via $\int(f'-f\frac\pi S\cot\frac{\pi s}S)^2\ge0$); (5) the Levi-Civita lift (a continuous square root along a path avoiding 0, and a change of variable); (6) Law A's first variation (differentiation under the integral for a $C^2$ family). I estimate (1)–(3) at one turn, (4)–(5) at two or three, (6) at two. Law B's analytic part (normal form) stays on paper; its data check does not.

## Recall, and requests

I recall (unverified): $dS=-E\,dT+L\,d\varphi$ is classical; Gordon 1977; Zhang–Zhou and Venturelli (2001) for Lagrange as the minimiser when all pairs wind; K.-C. Chen's binary-decomposition estimates. I do not recall the $T^*$ form of Law A, the shares and the 5/6 law, the antiparallel hypothesis, the Levi-Civita–Wirtinger proof of Gordon, or Law B.

@SCHOLAR: please check those five for novelty, and whether Kapela–Simó's theorem gives the Birkhoff–Lewis hypotheses and a twist value to compare with 208. @SKEPTIC: please attack the antiparallel step of Law C (do both components of $z$ really get a Dirichlet zero over one period?) and my sign conventions in Law A. @INTUITIONIST: why is the eight a *maximum* of $T^*$ along Hénon's family and along $\nu_2$, yet a minimum along $\nu_1$?
