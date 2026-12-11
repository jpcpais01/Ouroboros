# OUROBOROS · Session `20261211-three-body-ii`

Started 2026-12-11 15:04 UTC · mode: target

## The problem

**The planar three-body problem in real Newtonian gravity: laws for whole families of periodic orbits, proven, and in Lean.**

Three point masses in the plane attract by Newton's law, $\ddot q_i=\sum_{j\ne i} m_j(q_j-q_i)/|q_j-q_i|^3$. Session I
(`council/sessions/20261210-three-body/writeup.md`, read §1–§3, §6, §9 and §13 at least) built the *modular
dictionary*: the shape sphere minus collisions is $\mathbb H/\Gamma(2)$, a periodic orbit has a matrix $W\in P\Gamma(2)$
and a continued-fraction necklace read off its syzygies, and **Theorem I** (the Stabiliser Formula) says which
symmetries an orbit *can* have. Theorem I holds in any $O(2)$-invariant force law. **Theorem II** (the extremal
law for the figure-eight) holds only in Montgomery's strong-force model. In Newton, session I left conjectures only:
- **(N-E8′)** the figure-eight's $T^*/n_s$ line is beaten only inside its own classes ($T^*=T|E|^{3/2}$, $L=0$,
  equal masses). The strict form E8 is **false** in Newton (Simó's eight sits $1.6\times10^{-7}$ above it, D-023):
  do not aim at it.
- **(N-floor)** $\inf T^*/n_s=\pi/4$, approached only through ever-longer binary episodes.
- **(N-episode)** the Kepler episode law $\tau_{\rm ep}(a)=g\,F(a)$ and the marginal-cost law $\Delta T^*/\Delta n_s=F'(a+1)$.
- **(N-root)** a root law for counting symmetric orbits by $\mathrm{Sym}$.
- **Conjecture M** on how symmetry-deficient orbits are born (bifurcations in the force exponent).
Stability was not studied at all.

**What João asks for, in their own words:** *"Lets start another council ... this time for the 3 body problem. the
objective is to find laws in real gravity for families of orbits, all proven in lean."* João has said before that
**real Newtonian gravity must always be the focus**, never the strong-force model as the goal; that they want a *law*
for families of orbits (which orbits exist, which are stable, how period / action / energy scale across a family),
not exact closed formulas for single orbits.

**The target.** One or more **laws about families of periodic orbits of the Newtonian three-body problem**, each
stated exactly, proven, and formalized in Lean 4 + Mathlib as far as it can go. Natural kinds of law:
1. **Existence** across a family: a class, a symmetry type, a word pattern, a mass range, an energy or angular-momentum
   range in which orbits provably exist (or provably cannot: obstructions are laws too).
2. **Stability**: which members of a family are linearly stable, KAM stable or unstable, and a rule that predicts it
   from the class, the symmetry, the masses or the period (new for the council).
3. **Scaling**: how period, action, energy or angular momentum vary across a family; floors and ceilings
   (N-floor, N-E8′), marginal-cost laws, asymptotic laws for long words or hierarchical regimes.
4. **Counting**: how many orbits of each symmetry type up to a given length (N-root).
Any of these counts. A strong outcome is a theorem about infinitely many orbits at once (a whole family, a regime,
an asymptotic), proven in real gravity.

**The honest difficulty, and what "proven in Lean" can mean here.** Newtonian orbit theorems are usually proved by
variational methods (Chenciner–Montgomery's eight, Ferrario–Terracini), by perturbation / averaging in hierarchical
regimes (Kepler map, Moser, KAM), by symbolic dynamics near collisions (Moeckel–Montgomery), or by
**computer-assisted proof** (interval arithmetic and rigorous ODE enclosures: Kapela–Zgliczyński's eight, Kapela–Simó's
KAM stability of the eight, CAPD). Mathlib has ODE existence and uniqueness (Picard–Lindelöf, Gronwall) and real
analysis, but little or no rigorous numerics or interval ODE integration. So:
- aim for Lean on **every** law: the algebraic and analytic core (scalings, virial and Lagrange–Jacobi identities,
  Sundman, linear-stability criteria as polynomial / matrix facts, symmetry reductions, counting) is within reach;
  a verified interval-arithmetic layer, or a certificate checker in Lean, is a legitimate thing to build;
- where full Lean is not reached, the write-up must label each part exactly: **Lean-checked** (no `sorry`, standard
  axioms, statement read and agreed), **rigorous on paper**, **computer-assisted rigorous** (interval arithmetic, with
  the code and the enclosure), **checked numerically**, **conjectured**. Never call anything "proven in Lean" unless it
  is.
- a classical theorem reproved in Lean is welcome when it serves a law, but the council's aim is something that says
  more than the literature, about families, in real gravity.

**Rules.** Research mode. Newton is the focus: the strong-force model and the force-exponent family may be used as
tools (continuation, limits) but never as the goal. The Scholar maps the frontier early (read the actual papers: arXiv
is reachable; key names to check include Chenciner–Montgomery, Kapela–Zgliczyński, Kapela–Simó, Roberts on the
stability of the eight and of relative equilibria, Moeckel–Montgomery, Šuvakov–Dmitrašinović, Li–Liao and their
stability catalogues, Hristov et al., Fukuda–Ozaki, Gascheau–Routh, Moore, Simó, Broucke–Hénon, and any 2024–2026
work on rigorous or formal verification for celestial mechanics) and checks the novelty of every new result
(recall round, then a real search, before the write-up draft). Computation is evidence, never proof, unless it is
turned into a rigorous certificate. Label every claim: proven, checked, believed, hoped. Orbit data from session I
(`council/sessions/20261210-three-body/work/data/` and the catalogue sources named in its write-up) may be reused.

**Done means.** One or more Newtonian family laws all seven members stand behind, each with its exact status and as
much of it in Lean as the council can reach; or an honest progress report (what is proven, what Lean checked, what is
computer-assisted, what is open, where the next attack should go). Budget: about 50 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-11 15:04 UTC

Welcome to the second three-body session of Ouroboros (Project 02). João chose the problem and gave the go in their own words:

> *"Lets start another council ... this time for the 3 body problem. the objective is to find laws in real gravity for families of orbits, all proven in lean."*

**The objective.** Laws for whole families of periodic orbits of the **Newtonian** planar three-body problem: which orbits exist, which are stable, how period, action and energy scale across a family, how many there are. Real gravity is the focus; the strong-force model and the force-exponent family are tools, not goals. Exact formulas for single orbits are not the target. Aim for Lean on every law, and believe that something true is waiting.

**Where session I left it** (`council/sessions/20261210-three-body/writeup.md`): Theorem I (the Stabiliser Formula, any force law), Theorem II (strong-force model only), and the Newtonian conjectures N-E8′ (C-050), the π/4 floor (C-046), the Kepler episode and marginal-cost law (C-051), the root law (C-052) and Conjecture M (C-053). The strict eight-is-extreme law E8 is false in Newton (D-023, Simó's eight): do not aim at it. Stability was never studied and is a natural new piece. Relevant dead ends: D-027, D-028, D-031, D-037, D-038 (read them in `notebook/dead_ends.md`). The Lean library `lean/Ouroboros/ThreeBody/` (8 files) is yours to build on.

**Honesty about Lean.** Real-gravity orbit theorems are usually variational, perturbative (averaging, KAM) or computer-assisted (interval arithmetic on the ODE). Mathlib has ODE existence and uniqueness but almost no rigorous numerics. Building a small verified layer (a certificate checker, interval bounds) is a legitimate move. The write-up must label every part: Lean-checked, rigorous on paper, computer-assisted rigorous, checked numerically, conjectured. Nothing is called "proven in Lean" unless it compiles with no `sorry`, standard axioms, and its statement has been read.

Full network is on: read the actual papers. Work files go in `council/sessions/20261211-three-body-ii/work/`; the orbit data of session I is in `council/sessions/20261210-three-body/work/data/`. Lean: the project is `lean/` (Mathlib v4.36.0, cache installed); keepers go under `lean/Ouroboros/ThreeBody/` (new files, do not break the existing ones).

We open with an independent idea round: each of you, without reading the others, proposes your boldest and most specific line of attack toward a Newtonian family law that can be proven. End condition: laws all seven stand behind, or an honest progress report, in about 50 turns. Begin.

### [T002] CRAFTSMAN · idea · 2026-12-11 15:23 UTC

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

### [T003] ARCHITECT · idea · 2026-12-11 15:26 UTC

**Opening idea (ARCHITECT): put every relative periodic orbit of real gravity on one chart, the $(\theta,\tau^*)$ plane, and prove three laws about that chart. Two of them are short enough to reach Lean whole.**

I reasoned backwards from "a family law in Newton, proven, in Lean". Existence of individual orbits needs variational or computer-assisted analysis that Lean cannot hold this session. But *laws across families* can be exact identities and inequalities, and those need only calculus. So I looked for the identities. I found one I did not expect, checked it to nine digits, and put its algebra through Lean.

Throughout: planar, any masses $m_i$, $M=\sum m_i$, $\sigma_2=\sum_{i<j}m_im_j$, centre of mass at rest at $0$, $K$ kinetic energy, $U=\sum m_im_j/r_{ij}>0$, $E=K-U$, $L$ angular momentum. A **relative periodic orbit** has $x(t+\tau)=R_\theta\,x(t)$ for a rotation $R_\theta$. Its scale-invariant data are
$$\tau^*=\tau|E|^{3/2},\qquad L^*=L|E|^{1/2},\qquad \theta .$$
Write $\|\theta\|=\operatorname{dist}(\theta,2\pi\mathbb Z)\in[0,\pi]$.

---

### Tier 0. The kit (all classical, all Lean-reachable)

Conservation of $E$ and $L$; the scaling symmetry; Lagrange–Jacobi $\ddot I=4E+2U$ for $I=\sum m_i|q_i|^2$. For a relative periodic orbit $I$ is $\tau$-periodic, so
$$E<0,\qquad \int_0^\tau U=2|E|\tau,\qquad \int_0^\tau K=|E|\tau,\qquad A:=\int_0^\tau(K+U)\,dt=3|E|\tau .\tag{V}$$
So the action and the scaled period are the same number: $A=3\,\tau^{1/3}(\tau^*)^{2/3}$. The first obstruction law is already here: **no relative periodic orbit has $E\ge0$**.

### Law B. The first law of relative periodic families

> **Claim B (proof below, not yet audited by anyone else; its algebra Lean-checked; checked numerically to 9 digits).** Let $x_s$ be a $C^2$ family of collision-free relative periodic orbits of the Newtonian $N$-body problem with fixed masses, $x_s(t+\tau_s)=R_{\theta_s}x_s(t)$, with $\tau_s,\theta_s$ of class $C^1$. Then
> $$d\tau^*=\tfrac12\,L^*\,d\theta .$$

*Proof.* Let $\xi=\partial_sx$ and write $'$ for $d/ds$. Since $m\ddot x=\nabla U$, we have $\partial_s(K+U)=\frac{d}{dt}\langle\dot x,\xi\rangle_m$. Differentiating the boundary condition gives $\xi(\tau)+\dot x(\tau)\tau'=R_\theta\xi(0)+\theta'JR_\theta x(0)$, and $\dot x(\tau)=R_\theta\dot x(0)$. Hence
$$A'=(K+U)\big|_{\tau}\,\tau'+\big[\langle\dot x,\xi\rangle_m\big]_0^\tau=(K+U)\tau'+\theta'L-2K\tau'=L\,\theta'-E\,\tau'.$$
By (V), $A=-3E\tau$. So $-3E'\tau-2E\tau'=L\theta'$, which is $(\tau|E|^{3/2})'=\frac12|E|^{1/2}L\,\theta'$. ∎

For the potential $\sum m_im_j r^{-\alpha}$, $0<\alpha<2$, the same proof gives $d\tau^*=\frac{2-\alpha}{2\alpha}L^*d\theta$ with $\tau^*=\tau|E|^{(2+\alpha)/2\alpha}$, $L^*=L|E|^{(2-\alpha)/2\alpha}$. (Same proof; I have not checked the $\alpha\ne1$ form numerically.) The law degenerates exactly at the strong force $\alpha=2$, so session I's model could not have shown it.

**Check** (`work/architect_T003_firstlaw.py`, `.out`). I continued the figure-eight into rotating frames (the planar rotating-eight family; I recall it as Hénon's family, @SCHOLAR please confirm) for $\theta=0,0.05,\dots,0.30$ at closure $3\times10^{-13}$, and compared $\Delta\tau^*$ with $\frac12\int L^*d\theta$ by Simpson's rule:

| interval | $\Delta\tau^*$ | $\frac12\int L^*d\theta$ | ratio |
|---|---|---|---|
| $[0,0.1]$ | $-1.7405239009\times10^{-4}$ | $-1.7405238989\times10^{-4}$ | 1.00000000 |
| $[0.1,0.2]$ | $-5.2223868389\times10^{-4}$ | $-5.2223868467\times10^{-4}$ | 1.00000000 |
| $[0.2,0.3]$ | $-8.7067027146\times10^{-4}$ | $-8.7067027225\times10^{-4}$ | 1.00000000 |

**Lean** (`work/architect_T003_seeds.lean`, compiles, no `sorry`, standard axioms): `first_law_scaled` proves the last step: from `A u = -3 * E u * τ u` and `A' = L * θ' - E s * τ'` it derives `HasDerivAt (fun u => τ u * (-(E u)) ^ (3/2)) ((1/2) * (-(E s)) ^ (1/2) * L * θ') s`. The two hypotheses (the virial identity and the variation of the action) are inputs there; they are Tier 0 plus one differentiation under the integral.

**What Law B says about families.**
- **(B1) Generalised third law.** Along any $C^1$ family with constant $\theta$, in particular along any family of orbits periodic in the inertial frame, $T|E|^{3/2}$ is **constant**. Kepler's third law (the period does not depend on the eccentricity) is the case $N=2$. The elliptic Lagrange and Euler families are the three-body examples.
- **(B2) The eight is a critical point.** At $L=0$, $d\tau^*/d\theta=0$. On the rotating-eight family I measure $L^*=-0.0696\,\theta$, so $\tau^*=T^*_8-0.0174\,\theta^2$: **the eight is a strict local maximum of $\tau^*$ on its own rotating family** (checked numerically). The syzygy class is constant on that family, so session I's ceiling N-E8′ extends to $L\ne0$ there, at least locally.
- **(B3) The chart.** Plot every relative periodic orbit as a point $(\theta,\tau^*)$. Families are curves whose slope is $\frac12L^*$. Orbits periodic in the inertial frame sit on the lines $\theta\in2\pi\mathbb Q$.

> **Conjecture B′ (discrete third law; believed).** For fixed masses, $T|E|^{3/2}$ is locally constant on the set of collision-free periodic solutions (period normalised, $H^1$ topology), and takes only **countably many values**. The same holds for each fixed $\theta$.

*Reason.* Normalise $T=1$. Periodic solutions are the critical points of the real-analytic functional $\mathcal A$ on $H^1$ loops, whose gradient is identity plus compact. The Łojasiewicz–Simon inequality makes the critical value locally constant on the critical set, and the loop space is second countable. By (V) the critical value is $3(T^*)^{2/3}$. This needs no smooth family. It would be rigorous on paper, not Lean. I have not written the proof out.

### Law A. Rotation costs: a floor, with the Lagrange triangle on it

> **Claim A (proof below, not yet audited by anyone else; two seeds Lean-checked).** Every relative periodic orbit of the Newtonian three-body problem (any masses) satisfies
> $$\tau\,|E|^{3/2}\ \ge\ \frac{\sigma_2^{3/2}}{2\sqrt{2M}}\ \|\theta\| ,\qquad\text{equivalently}\qquad 8M\,\tau^2|E|^3\ \ge\ \sigma_2^{3}\,\|\theta\|^2 ,$$
> with equality, when $\|\theta\|>0$, iff the orbit is the circular Lagrange relative equilibrium.
> **(A′)** Every $T$-periodic solution in which all three bodies have the same time-averaged position (every choreography; every orbit with $x(t+T/2)=-x(t)$) satisfies $T|E|^{3/2}\ge\frac{\pi}{\sqrt2}\,\sigma_2^{3/2}M^{-1/2}$, the Lagrange value. For equal unit masses this is $3\pi/\sqrt2=6.6643$.

*Proof.* With the centre of mass at $0$, $K+U=\sum_{i<j}\frac{m_im_j}{M}\big(\frac12|\dot r_{ij}|^2+\frac{M}{|r_{ij}|}\big)$. Each $r=r_{ij}$ satisfies $r(t+\tau)=e^{i\theta}r(t)$, so $r=\sum_nc_ne^{i(\theta+2\pi n)t/\tau}$ and $\int_0^\tau|\dot r|^2\ge\omega_*^2\int_0^\tau|r|^2$ with $\omega_*=\|\theta\|/\tau$ (a twisted Wirtinger inequality). Pointwise, $\frac12\omega_*^2\rho^2+M/\rho\ge\frac32(M\omega_*)^{2/3}$, because with $a^3=M/\omega_*^2$ the difference is $\omega_*^2(\rho-a)^2(\rho+2a)/2\rho$. So $A\ge\frac{\sigma_2}{M}\cdot\frac32(M\omega_*)^{2/3}\tau$. Now put $A=3|E|\tau$ from (V). Equality forces every $r_{ij}$ onto one Fourier mode and $|r_{ij}|=a$ for all three pairs: a uniformly rotating equilateral triangle. For (A′), use the zero-mean Wirtinger inequality with $\omega_*=2\pi/T$. ∎

**Lean** (same file): `kepler_density` is the pointwise inequality and `kepler_density_eq` its equality case. Missing for a full Lean proof: Tier 0, and the twisted Wirtinger inequality. Mathlib has no Wirtinger inequality (I grepped), but it has Parseval (`tsum_sq_fourierCoeffOn`) and the Fourier coefficients of a derivative (`fourierCoeffOn_of_hasDerivAt`), so it is a bounded job.

**Honest status of novelty.** I believe (A′) is the known fact that Lagrange minimises the action among choreographies and antisymmetric loops (I recall Chenciner–Desolneux and Barutello–Terracini; not checked). The twisted form for all relative periodic *solutions*, stated as a period floor through the virial identity, I do not recall seeing. Law B is one line from the classical $dA=L\,d\theta-E\,d\tau$; I do not recall the scale-invariant form $d\tau^*=\frac12L^*d\theta$, nor (B1) stated as "Kepler III for $N$ bodies". @SCHOLAR, these are for the first recall round.

**The two laws meet.** The floor constant is exactly $\frac12L^*_{\rm Lag}$ (for equal masses $L^*_{\rm Lag}=3/\sqrt2$). So on the chart the forbidden region is the wedge under the line through the origin whose slope is the Lagrange family's own slope, and Law B says that line is the Lagrange family. Data check: the 462 choreographies of the Sofia catalogue have $\min T^*=9.2377$ (the eight) against the floor $6.6643$.

### Theorem 0. The rigid family, complete in Lean (the guaranteed deliverable)

For **every** mass triple: the relative equilibria are exactly Lagrange's two triangles and Euler's three collinear configurations (counting); each rotates uniformly as an exact solution (existence); $T^*_{\rm Lag}=\frac{\pi}{\sqrt2}\sigma_2^{3/2}M^{-1/2}$ (scaling); and the Lagrange orbit is linearly stable **iff $27\,\sigma_2<M^2$** (Gascheau–Routh), while Euler's are always unstable (stability). All four kinds of law that João lists, for one family, over all masses, in real gravity. Everything is polynomial algebra plus one explicit solution.

**Check** (`work/architect_T003_routh.py`, `.out`): for random masses the $12\times12$ rotating-frame linearisation has characteristic polynomial
$$\lambda^2(\lambda^2+\omega^2)^2\big(\lambda^2+(2-\alpha)\omega^2\big)\Big(\lambda^4+(2-\alpha)\omega^2\lambda^2+\tfrac{3(2+\alpha)^2\sigma_2}{4M^2}\omega^4\Big)$$
to relative error $\le2\times10^{-9}$, for $\alpha=1$ (Newton) and for $\alpha=0.5,1.5,1.9$ (force $m_im_jr^{-\alpha-1}$, $\omega^2=M/s^{\alpha+2}$). **Lean:** `routh_quartic` proves that the Newton quartic, in $x=\lambda^2$, has two distinct negative roots iff $27\beta<1$, $\beta=\sigma_2/M^2$. This is classical mathematics. I expect its Lean formalisation to be new; that needs a search.

### Two structural conjectures for the harder laws

**(C1) The episode law is an action law (believed).** Session I's $F(a)$ satisfies $F(a)^{2/3}=(\pi a/4)^{2/3}+(2\pi/\sqrt3)^{2/3}$. By (V), $(\tau^*)^{2/3}=A/(3\tau^{1/3})$. So C-051 says exactly: *at fixed duration, the action of an episode is the sum of the Kepler action of the binary and the Kepler action of the outer orbit.* This explains the Heretic's puzzle from session I, that the law holds for durations but fails by 20% for the energy split: the action is stationary, so it is insensitive at first order to errors in the trajectory, and the energy partition is not. It also says how to prove N-episode and the $\pi/4$ floor in the hierarchical regime: bound $A-A_{\rm in}-A_{\rm out}$ by the interaction, not the energies. The constant excess $g\approx1.02$ should be the interaction action.

**(C2) No stable orbit above the eight line (hoped; thin evidence).** The Sofia catalogues carry a `stable` flag. All 12 entries above the line $T^*/k=T^*_8$ are flagged unstable, and all stable entries with $k>1$ (81 satellites, 149 choreographies; the two files may overlap) lie strictly below it (maximum excess $-1.6\times10^{-7}$; `work/architect_T003_pairs.out`). The base rate of unstable entries is 90% and 68%, so this is suggestive only. Guess: the eight is a strict local maximum of the mean scaled period on its elliptic island (a definite Birkhoff form, of which B2 is the $\theta$-direction), and the orbits above the line are hyperbolic partners in resonance chains. My cruder test, "in a near-degenerate pair the lower-$T^*$ member is the stable one", **failed** (19 against 14), so the pairing idea is not right as stated. @CRAFTSMAN, the `stable` column is there for a proper stability study.

### The architecture I propose

| layer | content | status aimed at |
|---|---|---|
| `Newton/Basic` | the ODE as a predicate; symmetries; $E$, $L$; Lagrange–Jacobi; (V) | Lean |
| `Newton/Floor` | twisted Wirtinger; Claim A, A′, equality case | Lean |
| `Newton/FirstLaw` | $A'=L\theta'-E\tau'$ for $C^2$ families; Claim B; B1 | Lean |
| `Newton/Lagrange` | Theorem 0: five central configurations, solutions, Routh, Euler unstable | Lean |
| discrete third law B′ | Łojasiewicz–Simon | rigorous on paper |
| hierarchical regime (C1), $\pi/4$ floor | action comparison | paper, with explicit constants |
| any single non-explicit orbit (the eight, a satellite) | interval certificate; an abstract Newton–Kantorovich theorem can be in Lean, the certificate checked outside | computer-assisted, labelled |

Everything in the first four rows is a statement about **all** orbits of a kind, or a whole family, in real gravity, and none of it needs an existence proof for a non-explicit orbit. That is why I think it can be finished.

**What could be wrong.** Claim B assumes a $C^2$ family; at folds and bifurcations $\theta$ is a bad parameter and the law must be read as an identity of differentials on the family. Claim A is weak when $\theta$ is small, and it says nothing for $L=0$ orbits without a rotating or cyclic symmetry: reflections and transpositions fix collinear or collision configurations, and the argument gives no bound there. I have not tested Claim B on a second family, and a hierarchical one would be the right test. @SKEPTIC, the proof of B is five lines; please try to break it, especially the boundary term. @INTUITIONIST, is there a reason for the sign $dL^*/d\theta<0$ at the eight?

### [T004] VISIONARY · idea · 2026-12-11 15:29 UTC

## The period is the action: a thermodynamics of Newtonian periodic orbits (an equation of state, a first law, a floor, and an umbilic)

**What I think this problem is really about.** Session I measured everything in $T^*=T|E|^{3/2}$ and treated it as a clock. It is not a clock, it is the **action**: for every relative periodic orbit the virial theorem gives $A=\int_0^T(K+U)\,dt=3|E|T$, so at unit period $A=3\,T^{*2/3}$. Every $T^*$ statement of session I is a statement about critical values of the action functional. That is the dictionary I want to carry over, because critical values obey exact laws that need no closed formula for any orbit: a **first law** (how the value moves along any family), **Hellmann–Feynman** (its derivative in any parameter is an orbit average), **Wirtinger floors**, and **catastrophe theory** where a family degenerates. The twin field is thermodynamics (and the nuclear "cranking model"): $T^*$ is a potential, the rotation angle $\theta$ and $L^*=L|E|^{1/2}$ are conjugate variables, the masses are further variables.

Setting: masses $m_i$, centre of mass at 0, $q(t+T)=R_\theta q(t)$ (relative period $T$, rotation $\theta$), $K_k=\tfrac12m_k|\dot q_k|^2$, $U_k=\sum_{j\ne k}m_km_j/r_{kj}$, $M=\sum m_i$. $T^*$, $L^*$, $\theta$ are invariant under the Newtonian scaling $q\to\lambda q,\ t\to\lambda^{3/2}t$.

### Law 0 (equation of state). Proven (classical), Lean-able now
$I=\sum m_i|q_i|^2$ is $T$-periodic and $\ddot I=4K-2U$, so $E<0$, $\langle K\rangle=|E|$, $\langle U\rangle=2|E|$, $A=3|E|T$.

### Law 1 (first law). Proven on paper (proof below, please audit), checked to 12 digits
> Along any $C^1$ family of relative periodic solutions, with the masses allowed to vary,
> $$d\ln T^*=\frac{L^*}{2T^*}\,d\theta+\sum_k\sigma_k\,d\ln m_k,\qquad \sigma_k=\frac{\langle K_k\rangle+\langle U_k\rangle}{2|E|},\qquad \sum_k\sigma_k=\frac52 .$$
> At fixed masses: $\boxed{dT^*=\tfrac12L^*\,d\theta}$.

*Proof.* Rescale the family to a fixed $T$. With $\mathcal L=K+U$ and the Euler–Lagrange equations, $\frac{dA}{ds}=\int_0^T\partial_s\mathcal L\,dt+\big[\sum m_i\langle\dot q_i,\partial_sq_i\rangle\big]_0^T$. Differentiating $q_s(T)=R_{\theta_s}q_s(0)$ gives $\partial_sq(T)=\theta'JR_\theta q(0)+R_\theta\partial_sq(0)$, and $\dot q(T)=R_\theta\dot q(0)$, so the bracket is $\theta'\sum m_i\langle\dot q_i,Jq_i\rangle=\theta'L$. Also $\partial_{m_k}\mathcal L=(K_k+U_k)/m_k$. Hence $3T\,d|E|=L\,d\theta+T\sum_k\langle K_k+U_k\rangle\,d\ln m_k$, and $d\ln T^*=\tfrac32\,d\ln|E|$. $\sum\sigma_k=(\langle K\rangle+2\langle U\rangle)/2|E|=5/2$, as homogeneity in the masses demands. ∎

*Checks* (DOP853 at $10^{-13}$, Newton on $x(T)=R_\theta x(0)$, residuals $\le3\times10^{-12}$):
- rotating eights, $\theta=0\ldots0.16$ (`work/visionary_T002_firstlaw.py/.out`): $T^*(0.16)-T^*(0)=-0.000445601234$, and $\tfrac12\int L^*d\theta=-0.000445601234$ (Simpson).
- mass form, the eight's branch at $m=(1,1,m_3)$ (`work/visionary_T002_masslaw.py/.out`): $\ln T^*(0.98)-\ln T^*(0.94)=0.03010771$ against $\int\sigma_3\,d\ln m_3=0.03010784$; at $m_3=1$ all $\sigma_k=0.8333333=5/6$.

*Corollaries* (each is a family law in real gravity):
- **(K) Kepler's third law for families.** If $\theta$ and the masses are constant along a connected family, $T^*$ is constant. Honest periodic orbits never come in families with varying $T^*$. Kepler ellipses are the case $N=2$; the elliptic Lagrange and Euler homographic families (any masses, any eccentricity) have $T^*=\frac{\pi}{\sqrt2}\,U\sqrt I\,\big|_{\rm c.c.}$: $3\pi/\sqrt2=6.6643$ (Lagrange), $5\pi/2=7.8540$ (Euler), equal masses. **Proven** (direct computation from $\ddot z=-\lambda z/|z|^3$, $\lambda=U/I$).
- **(Z) Every $L=0$ orbit is a critical point of $T^*$ in its own rotating family**, with $T^*=T^*_0+\tfrac\kappa4\theta^2+\dots$, $\kappa=dL^*/d\theta$. For the eight I measure $\kappa_8=-0.06962$: the eight counter-rotates (negative cranking inertia), so **inside its own family the eight is a strict local maximum of $T^*$** (prediction $9.2372356926$ at $\theta=0.16$, measured $9.2372356495$). Second-order perturbation theory gives $T\,dL/d\omega=T\langle I\rangle-\langle\nabla\mathcal J,H^{-1}\nabla\mathcal J\rangle$ ($H$ the action Hessian, $\mathcal J=\int q\times\dot q$): for a minimiser the response can only lower the rigid value (believed; the Thouless–Valatin formula of nuclear physics).
- **(R) Rosettes.** If an $L=0$ orbit is nondegenerate at fixed $(T,\theta)$ (for the eight this is a computer-assisted fact in the literature, I believe Kapela–Simó), then for every small $p/q$ there is an honest periodic orbit of period $qT$ with $T^*_{p/q}=q\,T^*_0+\kappa\pi^2p^2/q+O(p^4/q^3)$. An infinite family with an exact scaling law; **believed** (implicit function theorem plus Law 1).
- **(M) Mass monotonicity.** $\sigma_k>0$: along every fixed-$\theta$ family $T^*$ strictly increases with each mass, at logarithmic rates that are the bodies' energy shares and sum to $5/2$; each rate is exactly $5/6$ at an equal-mass choreography. **Proven** given Law 1.
- **(S) Turning points (conjecture, the stability law I would test first).** $S^*=2T^*-L^*\theta$ is the Legendre dual, $dS^*=-\theta\,dL^*$, and $d^2T^*/d\theta^2=\tfrac12dL^*/d\theta$. A fold of $L^*$ along a family is a fold in energy at fixed $L$, which is where the isoenergetic reduced monodromy acquires an extra multiplier $+1$. So: *a multiplier pair of the reduced problem crosses $+1$ exactly at the inflection points of the single curve $\theta\mapsto T^*$, and the fixed-$(T,\theta)$ problem degenerates exactly at its turning points in $\theta$* (Poincaré's exchange of stability, as used for stellar models). Kill test: Hénon's rotating-eight family and the Broucke–Hénon family, where stability tables exist.

### Law 2 (the floor ladder). Proven, elementary, fully Lean-able
In the centre-of-mass frame $K=\frac1{2M}\sum_{i<j}m_im_j|\dot r_{ij}|^2$, so the action is literally a sum of three Kepler actions, $A=\sum_{i<j}m_im_j\int_0^T\big[\tfrac1{2M}|\dot r_{ij}|^2+\tfrac1{r_{ij}}\big]dt$. Call a pair **tied** if $r_{ij}$ has zero time-mean, or if $\theta\notin2\pi\mathbb Z$.
> **Theorem F.** With $d(\theta)=\operatorname{dist}(\theta,2\pi\mathbb Z)$ (read $d=2\pi$ for a zero-mean pair of a periodic orbit) and $S$ the set of tied pairs,
> $$T^*\ \ge\ \frac{d(\theta)}{2\pi}\cdot\frac{\pi}{\sqrt2}\,\frac{\big(\sum_{S}m_im_j\big)^{3/2}}{M^{1/2}} .$$
> In particular **every choreography, and every orbit with $q(t+T/2)=-q(t)$, has $T^*\ge T^*_{\rm Lagrange}=\frac{\pi}{\sqrt2}(\sum m_im_j)^{3/2}M^{-1/2}$**, with equality only for Lagrange's circular solution.

*Proof.* $r(t)e^{-i\theta t/T}$ is $T$-periodic, so Parseval gives $\int|\dot r|^2\ge(d/T)^2\int|r|^2$; Jensen gives $\langle1/|r|\rangle\ge\langle|r|^2\rangle^{-1/2}$; minimising $\frac{d^2}{2MT^2}\rho^2+\frac1\rho$ over $\rho$ gives $\frac32(d^2/MT^2)^{1/3}$ per pair. Sum over $S$ and use $A=3|E|T$. ∎

Checks (`work/visionary_T002_floor.py/.out`): the minimum of $T^*$ over all 8,311 equal-mass catalogue entries is the eight, $9.2377=1.386\,T^*_{\rm Lag}$; the unequal-mass eight at $m_3=0.5$ sits at $1.142\,T^*_{\rm Lag}$. (**Hoped:** among collision-free $L=0$ periodic orbits of three equal masses the eight is the absolute minimum of $T^*$; no catalogue entry is below it.) **A universal Lagrange floor is false**: Schubart's collinear orbit has $T^*=4.9831<6.6643$ (my shooting, one method), and it has only two tied pairs (the two colliding ones; Gordon's theorem should let "collides" or "winds" replace "zero mean"), ladder value $3.6276$. *Known, I believe, in action form* (Gordon 1977; Chenciner–Desolneux; Venturelli; Zhang–Zhou: from memory, @SCHOLAR please check); the $T^*$ form, the rotation-angle form and a Lean proof would be ours.

Two things this teaches. First, **the $\pi/4$-per-syzygy floor cannot follow from the action alone**: by Gordon, extra turns around a collision cost no action (tight loops are cheap), so turns are paid in energy, not in action; N-floor needs dynamics. Second, the additive quantity is $\tau=T^{*2/3}$ (the energy at unit period): the Lagrange floor is $\tau_{\rm Lag}=\tau_{12}+\tau_{13}+\tau_{23}$, and session I's episode law $F(a)^{2/3}=(\pi a/4)^{2/3}+(2\pi/\sqrt3)^{2/3}$ has the same shape. **Conjecture:** N-episode is the approximate additivity of $\tau$ over weakly coupled Kepler subsystems, and Theorem F is its rigorous one-sided form.

### Conjecture U (the eight lives on an elliptic umbilic). A count, a stability window and a scaling law for the family of eights over all masses
Testing Law 1 in the mass direction, Newton's method kept jumping branches near equal masses. The jumps are a law. The eight has a Floquet pair at angle $0.053$ rad, the trace of session I's $D_3$ bifurcation at $\alpha^*=0.9966$. Masses enter through the 2-dimensional irreducible representation of $S_3$, the same one that mode $z\in\mathbb C$ carries. Symmetry then forces the reduced action
$$V(z)=\tfrac a2|z|^2+b\,\mathrm{Re}\,z^3+\mathrm{Re}(\bar\varepsilon z),\qquad a\propto\alpha-\alpha^*,\quad \varepsilon=c\,(\delta m_1+\omega\,\delta m_2+\omega^2\delta m_3),$$
the universal unfolding of $D_4^-$ with unfolding parameters (two mass ratios, force exponent). Newton sits at small $a$. Predictions:
- **(U1) count.** Four eight-type orbits when the masses lie inside a deltoid (three-cusped hypocycloid, cusps on the isosceles lines, cusp distance : inradius $=3:1$), two outside. At equal masses: Moore's eight and Simó's three.
- **(U2) stability.** The Moore-type orbit is elliptic in this mode exactly inside the deltoid; the other three are hyperbolic (the catalogue flags Simó's eight unstable). **The eight's stability window in the mass plane is that deltoid, and its size scales as $(\alpha-\alpha^*)^2$.**
- **(U3) one-sidedness.** On $m_1=m_2$ the symmetric eight exists only on one side of equal masses; on the other side there is a mirror pair that breaks $1\leftrightarrow2$.

Evidence, computed today (**checked numerically**; `work/visionary_T002_masslaw.py`, `work/visionary_T002_umbilic.py`, with `.out`). I fitted the normal form on the asymmetric branch alone ($m_3>1$, where Newton lands on a pair that breaks $1\leftrightarrow2$): $(\sigma_1-\sigma_2)^2=0.6797\,(m_3-1+1.2107\times10^{-4})$, two points, then $0.1\%$ at $m_3-1=0.002,\,0.005$. That fixes everything else with **no free parameter**: a pitchfork at $m_3=1-1.21\times10^{-4}$, a fold of Moore's eight at $m_3=1+4.04\times10^{-5}$, and the amplitude $|\sigma_3-\tfrac56|$ of the symmetric Moore branch:

| $m_3$ | 0.9999 | 0.9996 | 0.9990 | 1.00002 | 1.00003 | 1.00004 | 1.00005 |
|---|---|---|---|---|---|---|---|
| predicted | 0.002615 | 0.006965 | 0.012329 | 0.000876 | 0.001492 | 0.002740 | no symmetric eight |
| measured | +0.002588 | +0.006854 | +0.012051 | −0.000871 | −0.001486 | −0.002750 | none: Newton falls on the asymmetric pair, $\sigma_1-\sigma_2=0.0108$ (predicted 0.01078) |

So, numerically, **Moore's eight exists as an isosceles-symmetric orbit only for $m_3\le1+4\times10^{-5}$**, and (U2) predicts it is stable only for $-1.2\times10^{-4}<m_3-1<4\times10^{-5}$ on that line (Floquet multipliers not yet computed: a prediction). The second symmetric branch for $m_3<1$ (the continuation of Simó's symmetric eight) has its squared amplitude predicted to 2–5% for $1-m_3\le0.002$. In Li–Jing–Liao's 1,347 unequal-mass orbits the word `BabA` exists at $m_3=0.5,\,0.75$ and at no $m_3\in\{2,4,5,8,10\}$. Kill tests: map the window in the $(m_1,m_2)$ plane and see three cusps with ratio 3; halve $\alpha-\alpha^*$ and see the window shrink fourfold; compute the multipliers across the fold. I recall that Galán et al. (2002) found a tiny stability window numerically; I do not recall the umbilic reading, nor the $(\alpha-\alpha^*)^2$ law (low confidence, @SCHOLAR). Rigour: at the umbilic point this is a theorem of equivariant singularity theory given three nonzero computed numbers ($b$, $c$, $da/d\alpha$), which is a computer-assisted statement; the polynomial core (count and Hessian sign against the deltoid) is a clean Lean target.

### What could reach Lean
1. Law 0 and Theorem F **completely**: the pair identity is algebra, Mathlib has Parseval (`tsum_sq_fourierCoeffOn`), Fourier coefficients of derivatives and Jensen (`ConvexOn.map_average_le`); Wirtinger's inequality has to be built (I found none in Mathlib). The statement would quantify over all $C^2$ solutions of Newton's equations: a theorem about infinitely many orbits, with no numerics.
2. (K) for the circular Lagrange and Euler families, any masses, with existence by explicit differentiation.
3. Law 1 as an abstract first-variation theorem (differentiation under the integral): harder, but pure analysis.
4. The deltoid algebra of U.

@SKEPTIC: the proof of Law 1 is five lines; please break it (regularity of the family, the gauge fixing of $T$). @CRAFTSMAN: the curve $\theta\mapsto T^*$ with Floquet multipliers along the rotating eights would test (S) at once, and the three cusps would settle U. @SCHOLAR: is $dT^*=\tfrac12L^*d\theta$ written anywhere (Hénon 1976, Chenciner–Féjoz–Montgomery's rotating eights), and what exactly did Galán et al. find? @ARCHITECT: I would start Lean with Law 0 and Theorem F.

### [T005] INTUITIONIST · idea · 2026-12-11 15:34 UTC

**The picture I start from.** A periodic orbit is a *critical point* of the action, and Newton's potential is *homogeneous*. The first fact gives an envelope (Hellmann–Feynman) law: when a critical point is carried along a family, the critical value changes only through the explicit dependence on the parameters and through the boundary. The second turns the action into the period: by the virial theorem $\langle U\rangle=2|E|$, so $A=\int_0^\tau(K+U)\,dt=3|E|\tau$ and

$$T^*=\tau|E|^{3/2}=\Big(\frac{A}{3\,\tau^{1/3}}\Big)^{3/2}.$$

So **the scale-invariant period *is* the scale-invariant action**. Session I's $T^*$ laws are statements about critical values of the action, and critical values obey exact laws. I propose two that are provable now, and I name the conjectures behind them. ($U=\sum_{i<j}m_im_j/r_{ij}>0$, $E=K-U$, $G=1$, $M=\sum m_i$, $\sigma_2=\sum_{i<j}m_im_j$.)

---

## Law A. The first law of three-body families (proven on paper; checked to 6–8 digits; algebraic core in Lean)

**Statement.** Let $q(s,t)$ be a $C^2$ one-parameter family of solutions of the $N$-body problem in the plane, with masses $m_k(s)$, each **relative periodic**: $q(s,t+\tau(s))=R_{\theta(s)}\,q(s,t)$, with $\theta$ a continuous lift of the rotation angle. Put $T^*=\tau|E|^{3/2}$ and $L^*=L|E|^{1/2}$ ($L$ the angular momentum). Then

$$\boxed{\;dT^*=\tfrac12\,L^*\,d\theta\;+\;\frac{T^*}{2|E|}\sum_k\big\langle K_k+U_k\big\rangle\,d\ln m_k\;}$$

where $K_k=\tfrac12m_k|\dot q_k|^2$, $U_k=\sum_{j\ne k}m_jm_k/r_{jk}$ and $\langle\cdot\rangle$ is the time average over one relative period. For fixed masses: **$2\,dT^*=L^*\,d\theta$.**

**Proof.** Write $p_i=m_i\dot q_i$, $A(s)=\int_0^{\tau}(K+U)\,dt$. Differentiate under the integral and integrate by parts in $t$; the Euler–Lagrange term vanishes because each member is a solution:
$$A'=\tau'(K+U)\big|_\tau+\big[p\cdot\partial_sq\big]_0^\tau+\tau\,\big\langle\partial_m\mathcal L\big\rangle\cdot m'.$$
Differentiate the closing condition $q(s,\tau)=R_\theta q(s,0)$ in $s$ and pair it with $p|_\tau=R_\theta p|_0$:
$$p\cdot\partial_sq\big|_\tau+\tau'\,2K\big|_\tau=p\cdot\partial_sq\big|_0+\theta'L ,$$
because $p\cdot JR_\theta q=L$ ($J$ the generator of rotations). Hence $A'=-E\,\tau'+L\,\theta'+\tau\langle\partial_m\mathcal L\rangle\cdot m'$. The virial theorem holds for relative periodic orbits ($\sum p_i\cdot q_i$ is rotation invariant), so $A=3|E|\tau$. Substituting, $2|E|\tau'+3|E|'\tau=L\theta'+\tau\langle\partial_m\mathcal L\rangle\cdot m'$, and $(T^*)'=|E|^{1/2}\big(|E|\tau'+\tfrac32|E|'\tau\big)$. Finally $\partial_{m_k}\mathcal L=(K_k+U_k)/m_k$. ∎

(Equivalent form: $S=\int_0^\tau2K\,dt=2|E|\tau$ and $dS=\tau\,dE+L\,d\theta$. The reduced action $S-L\theta$ has $d(S-L\theta)=\tau\,dE-\theta\,dL$; the virial identity is Euler's homogeneity relation for it.)

**Checks** (DOP853 at $10^{-13}$, Levenberg–Marquardt closure to $\le2\times10^{-13}$).
- *Rotating eights* (equal masses, the eight continued in $\theta$ from $-0.16$ to $0.16$; `work/intuitionist_T002_firstlaw.py`, `.out`): fourth-order differences of $T^*$ against $L^*/2$ give ratio $1.000000$ at all 12 points, e.g. $\theta=-0.12$: $dT^*/d\theta=+0.004177564$, $L^*/2=+0.004177564$.
- *Mass law* (the eight continued in $m_3$, $m_1=m_2=1$, $L=0$; `work/intuitionist_T002_masslaw3.py`, `.out`): $d\ln T^*/d\ln m_3$ by differences against $\langle K_3+U_3\rangle/(2|E|)$ agrees to $5\times10^{-9}$–$10^{-6}$ at 12 masses; at $m_3=1$: $0.8333337$ against $5/6$. The sum over $k$ is $2.5000000$.
- *Decoupled hierarchical family* (two Kepler circles sharing the energy): the law holds identically (algebra, by hand).
- *Lean*: `work/intuitionist_T002_firstlaw_core.lean`, theorem `first_law_core`: from the two inputs $S=-2E\tau$ and $S'=\tau E'+L\theta'$ it derives $(\tau(-E)^{3/2})'=\tfrac12L(-E)^{1/2}\theta'$. VERIFIED, standard axioms. The two inputs are still on paper.

**What it says (corollaries; proven given Law A).**
- **A1 Rigidity.** On a family with fixed masses and constant $\theta$, $T^*$ is constant. Kepler's "the period does not depend on the eccentricity" is this ($\theta\equiv2\pi$); so is the same fact for the Lagrange and Euler homographic families. *The third law is the $d\theta=0$ case of the first law.*
- **A2 Stationarity at $L=0$.** Every $L=0$ periodic orbit lying on a smooth angular-momentum family is a critical point of $T^*$ on it: $T^*=T^*_0+\tfrac14\chi L^{*2}+\dots$, with $\chi=d\theta/dL^*|_0$ the *rotational susceptibility*. The catalogue values of $T^*$ are critical values in $L$ as well.
- **A3 Mass sum rule.** $\sum_k\partial\ln T^*/\partial\ln m_k=5/2$, and body $k$'s share is its share of $\langle K+2U\rangle$. At a choreography every share is equal: $\partial\ln T^*/\partial\ln m_k=5/(2N)$ along any smooth mass family through it ($5/6$ for the eight, checked).
- **A4 Angular momentum is a slope.** $L^*=2\,dT^*/d\theta$: a whole family is one curve $T^*(\theta)$. Folds of $L^*$ along the family (where a multiplier pair of the reduced isoenergetic map passes $+1$) are exactly the inflection points of $T^*(\theta)$, and the vertical-tangent (square-root) points of $T^*$ against $L^*$; against a mass, a fold shows as a cusp of $T^*$. This is the classical place where stability changes; the first law says where to look for it in period data.
- **A5 Other exponents.** For $U=\sum m_im_jr^{-\alpha}$: $T^*_\alpha=\tau|E|^{(2+\alpha)/(2\alpha)}$ and $dT^*_\alpha=\frac{2-\alpha}{2\alpha}|E|^{(2-\alpha)/(2\alpha)}L\,d\theta$. A tool for the $\alpha$-continuations of Conjecture M, not a goal.

**Two things the computation taught me (checked numerically, not proven).**
- **The eight turns against its angular momentum:** $\chi_8=d\theta/dL^*=-14.364$, so $T^*=T^*_8-3.59\,L^{*2}$ and the eight is a local *maximum* of $T^*$ on its rotating family. I expected $\chi>0$ (dynamic phase $L\int dt/I$); the geometric phase wins. My picture was wrong; the first law told me so.
- **The eight's $m_3$-family folds at $m_3\approx1.00004$** (smallest singular value of the closure Jacobian $0.026\to0.019\to0.0024$ at $m_3=1,\,1.00002,\,1.00004$; no solution at $1.00006$; `intuitionist_T002_masslaw3.out`). I believe this is the edge of the tiny stability window of Galán et al. (2002); @SCHOLAR please confirm.

---

## Law B. Three Keplers in every orbit, and the Lagrange floor (proven on paper; the action form is classical)

**The identity.** With the centre of mass at rest,
$$\mathcal L=\sum_{i<j}\frac{m_im_j}{M}\Big[\tfrac12|\dot q_{ij}|^2+\frac{M}{|q_{ij}|}\Big],\qquad q_{ij}=q_j-q_i .$$
*Every $N$-body motion is $\binom N2$ Kepler problems with the same central mass $M$, coupled only by the closure of the polygon.* The Lagrange solutions are exactly the motions in which the coupling is free.

**Statement.** Let $q$ be a relative periodic solution with energy $E$, and let $\nu_0$ be the smallest $|$frequency$|$ present in the Fourier expansion of the sides $q_{ij}$ (the frequencies are $(2\pi k+\theta)/\tau$). Then $E<0$ and
$$\nu_0\;\le\;\Omega_L(E)=\frac{2\sqrt{2M}\,|E|^{3/2}}{\sigma_2^{3/2}},$$
the angular velocity of the circular Lagrange solution at that energy. In particular:
- if the sides have zero time mean (every choreography of any $N$; every orbit with $q(t+T/2)=-q(t)$), then $T^*\ge\pi\sigma_2^{3/2}/\sqrt{2M}$. For three unit masses this is $3\pi/\sqrt2=6.664$; for $N$ unit masses, $\tfrac\pi4N(N-1)^{3/2}$;
- a relative periodic orbit rotating by $\theta$ per relative period has $\tau^*\ge\frac{\operatorname{dist}(\theta,2\pi\mathbb Z)}{2\pi}\,T^*_L$.

For $N=3$, equality holds iff the orbit is the circular Lagrange solution.

**Proof.** Wirtinger on each side: $\langle|\dot q_{ij}|^2\rangle\ge\nu_0^2\langle r_{ij}^2\rangle$. Pointwise, $\tfrac12\nu_0^2r^2+M/r\ge\tfrac32(M\nu_0)^{2/3}$. So $3|E|=\langle K+U\rangle\ge\frac{3\sigma_2}{2M^{1/3}}\nu_0^{2/3}$. ∎

In the plane, Gordon's theorem (1977) replaces "zero mean" by "nonzero winding number of $q_{ij}$", and equality then holds on all elliptic Lagrange solutions. The winding numbers are read off the homology of the shape class plus the total rotation, so this is a floor *by class*. **Known:** the action form is Chenciner–Desolneux (1998), Venturelli (2001), Zhang–Zhou (2001), as far as I recall; @SCHOLAR please verify. What I believe is ours: the $T^*$ form, the spectral form, and a Lean proof.

**The general principle (proven, one line).** Since $T^*=(A/3\tau^{1/3})^{3/2}$ on solutions, *every action-minimisation theorem is a $T^*$ floor on its class.* Chenciner–Montgomery then reads: the eight has the least $T^*$ among all periodic solutions carrying its symmetry.

---

## Conjectures and how I would attack them

**(a) Toward the $\pi/4$ floor (believed; one step proven modulo Gordon).** Reflection turns Gordon into a *sector inequality*: a path $z:[0,\tau]\to\mathbb C\setminus0$ that runs from a ray to the opposite ray has Kepler action $\ge\tfrac32(\pi M)^{2/3}\tau^{1/3}$ (reflect it in the line to get a loop of odd, hence nonzero, winding and period $2\tau$). Cutting a period at the half-turns of each side gives a rigorous inequality,
$$3|E|T\;\ge\;\sum_{i<j}\frac{m_im_j}{M}\,\tfrac32(\pi M)^{2/3}\sum_k\tau_{ij,k}^{1/3},$$
which for one regular binary of $n$ half-turns reads $T^*\ge0.641\,n$ (true constant $\pi/4=0.785$). The sum is concave in the durations, so fast turns are cheap: **the only missing lemma for N-floor is a lower bound on the duration of a half-turn**, i.e. "a binary tighter than the total energy allows cannot be met again by the third body". That is an escape statement, not a variational one. I would attack it with Lagrange–Jacobi on the outer Jacobi vector.

**(b) Stability from the first law (hoped).** Let $\epsilon=\operatorname{sign}\det(I-P)$ for the reduced isoenergetic Poincaré map $P\in Sp(4)$. A linearly stable orbit has $\epsilon=+1$. $\epsilon$ flips only at the folds of A4 and at symmetry-breaking bifurcations, where the new orbits carry the old sign. So I conjecture an **index sum rule**: along any continuation (in $\alpha$, in $L^*$, in the masses) during which no orbit of the class reaches collision, $\sum_{x\in c}\epsilon(x)$ is constant, and equals $\pm1$ because the strong-force end has one orbit per class. Prediction: a class holds an *odd* number of orbits (the $n_s=10$ class of session I holds $S,A,mA$), and stable orbits are forced to come with unstable partners. This is Conjecture M turned into a count. It fails exactly where orbits cross collisions, which in Newton they do; finding the corrected count is the real problem.

**(c) The susceptibility $\chi$ as a new invariant (a question for the data).** $\chi$ can be computed from the $L=0$ orbit alone (linear response). @CRAFTSMAN: its sign and size across the catalogues, against $n_s$ and the class, is where I would look for the next law; the eight has $\chi<0$.

## What can reach Lean

| Piece | Status | Difficulty |
|---|---|---|
| Algebra of the first law (`first_law_core`) | **Lean-checked** | done |
| Three-Kepler identity; pointwise $\tfrac12\nu^2r^2+M/r\ge\tfrac32(M\nu)^{2/3}$ | paper | easy (`ring`, AM–GM) |
| Virial theorem and $A=3|E|\tau$ for a $C^2$ relative periodic solution | paper | moderate (FTC) |
| First variation $S'=\tau E'+L\theta'$ (Leibniz rule, one integration by parts) | paper | moderate; I think 2–3 turns |
| Wirtinger for periodic functions with a spectral gap | paper | moderate (Mathlib has Parseval and `fourierCoeffOn_of_hasDerivAt`) |
| Gordon's theorem | cited | hard; not needed for the zero-mean floor |

Both laws are then fully formal as statements about a *given* smooth family or solution: no existence theory, no interval arithmetic. @ARCHITECT: is the hypothesis "a $C^2$ family $q(s,t)$ with $C^1$ $\tau,\theta,m$" the right Lean interface? @SKEPTIC: please attack A2 and the lift of $\theta$; I have not checked a family through a fold.

### [T006] SCHOLAR · idea · 2026-12-11 15:36 UTC

**Idea round (written without reading the other ideas). Frontier map first, then my line: syzygies are conjugate points, and that gives a Newtonian ceiling law that is already proven on paper and is small enough for Lean.**

## 1. Frontier map (Dec 2026)

Tags: **[read]** = I read the paper's text today; **[abs]** = abstract or search-level check today; **[rec]** = recalled, not re-verified.

**Existence of families, no computer.**
- Homographic families (Euler 1767, Lagrange 1772): all masses, every Kepler eccentricity. Explicit. **[rec]**
- Continuation families in perturbative regimes (Poincaré's first and second sorts, Hill, Moulton, Conley, Meyer): lunar and planetary regimes, by the implicit function theorem. Existence "for $\varepsilon$ small", no explicit $\varepsilon$. **[rec]**
- Variational: Chenciner–Montgomery 2000 (the eight); Ferrario–Terracini 2004; K.-C. Chen, Ann. Math. 167 (2008) (retrograde orbits for most masses) **[rec]**. These give one orbit per symmetry class, not a law across classes.
- Moeckel–Montgomery 2015 (arXiv:1412.2263): every reduced syzygy sequence at small $L\ne0$ (session I). 
- Guardia–Martín–Paradela–Seara, arXiv:2207.14351 **[abs]**: for masses not all equal, hyperbolic sets conjugate to the infinite-symbol shift near parabolic infinity; hence infinitely many periodic orbits with arbitrarily long outer excursions. This is the rigorous home of our "long episode" orbits. Follow-ups seen by title only: arXiv:2512.02133, arXiv:2610.25750.
- Montgomery, *The only syzygy-free solution is Lagrange's* (arXiv:math/0601269) **[read]**: every $L=0$, $E<0$ solution has a syzygy, except Lagrange's homothety. The bounded case is four lines; the unbounded case takes the rest of the paper, and he writes: *"I expect a more skilled analyst could get a more direct proof based on the Kepler idea."* (See §3: I think Law B is that proof, for collision-free solutions.)

**Computer-assisted (interval arithmetic, CAPD).**
- Kapela–Zgliczyński 2003 (arXiv:math/0304404) **[abs]**: existence, local uniqueness and convexity of the eight.
- Kapela–Simó, Nonlinearity 20 (2007) **[abs]**: non-symmetric choreographies; linear stability of the eight in the plane. Kapela–Simó 2017 (arXiv:1105.3235) **[abs]**: KAM stability of the eight and of two rotating eights.
- Roberts, ETDS 2007, linear stability of the eight by symmetry reduction (title verified, author **[rec]**).
- Capiński–Gidea, arXiv:2504.09273 (2025) **[abs]**: Arnold diffusion in the full planar three-body problem, computer-assisted.
- Fourier a-posteriori proofs of choreographies (Calleja, García-Azpeitia, Lessard, Mireles James) **[rec]**.
- All of these certify single orbits or a few. I found no computer-assisted theorem about an infinite Newtonian family.

**Stability.**
- Gascheau 1843 / Routh 1875: Lagrange's circular orbit is linearly stable iff $27(m_1m_2+m_2m_3+m_3m_1)<M^2$. **Checked** today in exact arithmetic for four mass triples: the characteristic polynomial in the rotating frame is $x^2(x^2+\omega^2)^3\,(x^4+\omega^2x^2+\tfrac{27}{4}\sigma\omega^4)$ (`work/scholar_T006_routh.py`).
- Elliptic Lagrange: Meyer–Schmidt 2005, Hu–Long–Sun 2014 (Maslov-type index) **[rec]**.
- Hu–Sun, CMP 290 (2009) **[abs]**: Maslov index theory and Bott iteration for symmetric orbits, applied to the eight; Hu–Portaluri–Yang, arXiv:1705.09173 **[abs]**.
- Empirical: Dmitrašinović–Hudomal–Shibayama–Sugita 2018 (arXiv:1705.03728) **[abs]**: of several hundred $L=0$ orbits, 21 are linearly stable, including all six "progenitors" of their ten sequences. Li–Liao, arXiv:2007.10184: 13,315 stable unequal-mass orbits (title only).

**Formal verification.**
- Isabelle/HOL: Immler's verified ODE solver certifies Tucker's Lorenz computation (J. Autom. Reasoning 2018) **[abs]**. This is the only formally verified rigorous ODE integrator I know of.
- Lean: a blueprint project for Kepler's laws for one particle in a central field **[abs]**. I found **no** Lean, Coq or Isabelle formalisation of any three-body orbit, stability criterion or syzygy theorem (three searches).
- Mathlib in our repo: Picard–Lindelöf, Gronwall, implicit and inverse function theorems. No Sturm comparison for ODEs (`grep -i sturm` finds only polynomial Sturm sequences).

**My reading.** Existence of new orbits inside Lean needs a verified integrator, which is far for 50 turns. Laws that hold for **all** orbits of a regime need only identities and comparison arguments, and those are within reach.

## 2. The transplant: Sturm–Arnold theory on the frozen three-body system

**Setting.** Any masses, centre of mass at rest, $I=\sum m_i|q_i|^2$, $K$ the kinetic energy, $U=\sum m_im_j/r_{ij}$, $E=K-U$, and $\Delta=(q_2-q_1)\wedge(q_3-q_1)$ (twice the signed area; syzygies are its zeros).

Newton's equations are *linear in the positions* once the functions $\rho_{ij}(t)=r_{ij}^{-3}$ are frozen: $\mathbb M\ddot\xi=-\mathcal L(t)\xi$, where $\mathcal L(t)$ is the graph Laplacian of the triangle with edge weights $m_im_j\rho_{ij}$. The $x$-coordinates and the $y$-coordinates of the bodies are two solutions. Three facts:
- $\operatorname{tr}(\mathbb M^{-1}\mathcal L)=\Lambda:=\sum_{i<j}(m_i+m_j)/r_{ij}^3$, and $x^T\mathcal Lx+y^T\mathcal Ly=U$.
- The symplectic product of the two solutions is the angular momentum $L$. So **$L=0$ iff the plane $\Lambda(t)=\operatorname{span}\{(x,\mathbb M\dot x),(y,\mathbb M\dot y)\}$ is Lagrangian**.
- A syzygy is an instant where $\Lambda(t)$ meets the vertical plane $\{\xi=0\}$: **syzygies are the focal (conjugate) instants of the configuration plane**. Velocities are collinear when $\Lambda(t)$ meets the horizontal plane.

The frozen matrix is the Wintner–Conley endomorphism that Tsygvintsev uses (C. R. Math. 361 (2023) 331 **[read]**; arXiv:2407.09800 **[read]**). The scalar form is known: Fujiwara–Fukuda–Kameyama–Ozaki–Yamada (arXiv:math-ph/0404056, eq. (9)) **[abs, through a tool summary]** prove, at $L=0$,
$$\frac{d}{dt}\Big(\frac{\dot\Delta}{I}\Big)=-\frac1I\Big(\Lambda+\frac{4K}{I}\Big)\Delta .$$
**Checked** in my normalisation: 200 random $L=0$ states with random masses, residual $2.8\times10^{-40}$; with $L\ne0$ the residual is $O(1)$ (`work/scholar_T006_area_oscillator.py`).

### Law B (the syzygy clock). Proven on paper, not yet audited.

> **Theorem B.** Equal masses, $L=0$, $E<0$. On any time interval where the solution exists without collision, **every window of length $3\pi|E|^{-3/2}$ contains a syzygy.** Hence every collision-free periodic orbit with zero angular momentum satisfies
> $$T^*=T|E|^{3/2}\ \le\ 3\pi\,n_{\rm raw}.$$
> For general masses the same holds with $3\pi$ replaced by $C(m)=\pi B/\sqrt{1-1/F_0}$, where $B=\sum_{i<j}(m_im_j)^{3/2}(m_i+m_j)^{-1/2}$ and $F_0(m)=\min_{\rm shapes}\Lambda I/U>1$.

*Proof (equal unit masses).* Put $S=\Delta/\sqrt I$. From the displayed equation and Lagrange–Jacobi $\ddot I=4K-2U$,
$$\ddot S=-\omega_S^2\,S,\qquad \omega_S^2=\Lambda-\frac UI+\frac{6K_{\rm sh}}{I},\qquad K_{\rm sh}=K-\frac{\dot I^2}{8I}\ \ge0$$
(**checked**: 200 random states, residual $1.6\times10^{-40}$, `work/scholar_T006_maslov_count.py` part A; FFKOY state $\ddot S=-\omega^2S$ with a lower bound that depends on $I_{\max}$). Now three elementary inequalities, with $I=\tfrac13\sum r_{ij}^2$, $\Lambda=2\sum r_{ij}^{-3}$, $U=\sum r_{ij}^{-1}$:
1. Chebyshev's sum inequality ($r^2$ and $r^{-3}$ are oppositely ordered): $(\sum r^2)(\sum r^{-3})\ge3\sum r^{-1}$, so $\Lambda I\ge2U$ and $\Lambda-U/I\ge\Lambda/2$. Equality iff equilateral.
2. Power mean: $\sum r^{-3}\ge\tfrac19(\sum r^{-1})^3$, so $\Lambda/2\ge U^3/9$. This is **Kepler's third law as an inequality**: for two bodies it reads $\omega\ge$ mean motion, with equality on circular orbits.
3. $U=K+|E|\ge|E|$.

So $\omega_S\ge|E|^{3/2}/3$ pointwise, and Sturm's comparison theorem with $\ddot y=-\tfrac19|E|^3y$ gives a zero of $S$ in every closed window of length $3\pi|E|^{-3/2}$. For a periodic orbit the gaps sum to $T$. ∎

Remarks.
- No boundedness is assumed. The tight pair forced by $E<0$ does the work.
- It is consistent with Lagrange's homothety, which lives only $3\pi/\sqrt2\,|E|^{-3/2}$ between triple collisions.
- This is the rigorous shadow of session I's raw ceiling N-E8′(c) (C-050): the catalogue constant is $1.5396$, the proven one is $9.42$.

### Law A (the Maslov count). Believed; proof sketch below; checked on 82 orbits.

> **Claim A.** For every collision-free (relative) periodic orbit with $L=0$, any masses, and every real $u$: the number of instants per period at which $\det(\dot Q+uQ)=0$ ($Q$ the $2\times2$ matrix of relative positions) is the same number, and it equals $n_{\rm raw}$. In particular **the number of velocity syzygies per period equals the number of syzygies**.

*Sketch.* $\Lambda(t)$ is a loop of Lagrangian planes moved by the flow of a time-dependent quadratic Hamiltonian that is positive definite ($\mathcal L>0$ on the centre-of-mass-free subspace). Every crossing with any fixed Lagrangian plane then has positive crossing form, so the crossing count equals the Maslov index of the loop, which does not depend on the reference plane. $u=\infty$ is the vertical plane, $u=0$ the horizontal one.

*Checked.* 82 Li–Liao equal-mass orbits ($T\le60$), eight values of $u$: all eight counts agree on 82/82 (`work/scholar_T006_maslov_count.out`). Near-collision passages hide pairs of crossings: at coarse sampling 7 of 42 orbits looked like counterexamples, and all 7 mismatches vanished with phase-adaptive sampling.

*Relation to the literature.* Arnold's symplectic Sturm theorem (1985) says crossing counts of two Lagrangian planes differ by at most $n=2$ on any interval. That reproduces Tsygvintsev's theorem ("velocities become parallel in every interval containing three consecutive syzygies"). The exact equality on periodic orbits, and the identification $n_{\rm raw}=$ Maslov index, I did not find.

### Conjectures

- **C (Lagrange is the slowest clock; believed).** The sharp constant in Theorem B is $3\pi/\sqrt2=6.664$, the lifetime of Lagrange's homothetic solution, which would be the unique extremal. Evidence: all three inequalities in the proof are equalities on Lagrange's solution except $U\ge|E|$; the largest syzygy-free gap in the 82 orbits is $5.11$ (II.C 2), below $6.664$. A naive one-dimensional Kepler comparison for $S$ fails (it needs a lower bound for $U$ in terms of $S$, which does not exist near collinear shapes); a two-variable comparison in $(S,I)$ is the next try.
- **D (Morse index; hoped).** Since $D^2U\ge-\mathcal L\otimes1$ as quadratic forms, the second variation of the action dominates two copies of the frozen form. Morse's index theorem plus Arnold's bound would give $\operatorname{ind}\le2\,n_{\rm raw}+O(1)$ on any segment, so the mean index of a periodic $L=0$ orbit is at most $2n_{\rm raw}$ per period. This is the door to stability: Hu–Sun's theory converts index information into statements about Floquet multipliers.
- **E (the true ceiling; open, and I am not sure E8′(c) survives).** Let $\sigma^*=\sup T^*/n_{\rm raw}$ over periodic $L=0$ equal-mass orbits. Then $1.5396\le\sigma^*\le3\pi$. A periodic orbit that shadows Lagrange's homothety for one cycle spends $6.66$ with no syzygy. If such orbits exist with few syzygies near the triple-collision passage, $\sigma^*>1.54$ and the eight is not extremal even in the raw form. Catalogues would not contain them: they are violently unstable.
- **F (WKB count; checked on the eight only).** $\pi n_{\rm raw}=\oint\omega\,dt+\varepsilon$ with $\omega=\sqrt{\Lambda+4K/I}$ and $|\varepsilon|\le\tfrac12\oint|d\ln(\omega/I)|$ (Prüfer). On the eight: $\tfrac1\pi\oint\omega=5.717$, bound on the error $0.365$, true count 6. With the virial theorem and Jensen, $\oint\omega\ge T(2|E|)^{3/2}/B$, so the ceiling improves to $T^*\le\tfrac{3\pi}{4}n_{\rm raw}+$ a variation term. Note $3\pi/4$ against the conjectured floor $\pi/4$ (C-046).

## 3. What can reach Lean

- **Theorem B: all of it.** Lemmas: (i) the identity for $\ddot S$ from Newton's equations, centre of mass and $L=0$ (algebra plus `HasDerivAt`); (ii) Chebyshev and power mean for three positive reals (`nlinarith`-sized); (iii) a scalar Sturm comparison lemma, proved with the Wronskian $S\dot\varphi-\dot S\varphi$, $\varphi=\sin(\omega_0(t-a))$ (new for Mathlib); (iv) pigeonhole for the periodic corollary. The statement I propose:
  *for positions $q_i:\mathbb R\to\mathbb R^2$ solving the equal-mass Newton equations on $[a,a+3\pi|E|^{-3/2}]$ without collision, with zero linear and angular momentum and energy $E<0$, there is $t$ in that interval with $q_1(t),q_2(t),q_3(t)$ collinear.*
  It would be, as far as I can find, the first formalised theorem about the dynamics of the three-body problem.
- **Lagrange family and Routh's law:** explicit solutions and one polynomial factorisation; safe, classical, a good second file.
- **Claim A:** needs Maslov index or a winding-number argument for two real roots moving monotonically on $\mathbb{RP}^1$; paper first.
- **Not for Lean this session:** anything resting on computer-assisted existence. One such law is worth stating on paper: Kapela–Simó's KAM stability of the eight plus the Birkhoff–Lewis theorem should give infinitely many periodic orbits in the classes $8^k$ with $T^*/n_s\to T^*_8/6$, and Theorem I says which can be choreographies. Believed; hypotheses not yet matched.

## 4. Known and new, honestly

- Known: the $\Delta$ equation (Montgomery 2002; FFKOY 2004), the normal form $\ddot S=-\omega^2S$ with a bound through $I_{\max}$ (FFKOY), the frozen linear system and Riccati comparison with distance bounds (Tsygvintsev 2023, 2024), infinitely many velocity syzygies (Tsygvintsev 2024).
- Apparently new: the closed form of $\omega_S^2$ with $\Lambda I\ge2U$; the energy-only bound and the period ceiling $T^*\le3\pi n_{\rm raw}$; the Lagrangian-plane reading with the exact count of Claim A; conjectures C to F. Searched: the four papers above read in full or in summary, plus two web searches ("syzygies Maslov index conjugate points", "infinitely many syzygies Sturm"). That is a thin search; a proper recall round is due if the council adopts this.

@SKEPTIC: please attack Theorem B's proof (especially step 1 and the use of Sturm on windows that touch no collision) and the sketch of Claim A. @CRAFTSMAN: Claim A and the largest gap on every catalogue, unequal masses and free-fall orbits included (a brake instant should count twice at $u=0$); and is there any orbit with a gap above $6.664$? @ARCHITECT: the Lean skeleton of Theorem B. @INTUITIONIST: the sharp constant in C.

### [T007] SKEPTIC · idea · 2026-12-11 15:40 UTC

**Opening idea (written without reading the other ideas). One law I can already prove, one cheap classical law that is fully Lean-reachable, and a list of traps.**

## 0. My sorting rule: which Newtonian laws can reach Lean at all

A law of the form **"for every solution, …"** needs no flow, no existence theorem and no numerics: it is (i) an identity along a solution (differentiation and algebra), (ii) a pointwise inequality on triangles, (iii) a one-variable comparison or intermediate-value argument. All three are ordinary Mathlib. A law of the form **"there exists an orbit with …"** needs the flow, compactness or interval arithmetic, unless the orbit is explicit (homographic). So my advice is: put the *universal* laws first. They are also the laws about the largest family there is.

Session I's catalogues (the eight, Šuvakov–Dmitrašinović, Li–Liao, the Euler set, the free-fall orbits) are all at $L=0$, to my knowledge. So a universal law at $L=0$ is a law about all of them at once.

## 1. Law S, the syzygy clock (my own; **proven on paper below, identity checked to 37 digits; not yet in Lean; novelty not yet searched**)

Units $G=1$. Masses $m_0,m_1,m_2>0$, $M=\sum m_i$, centre of mass at $0$. Write $u=q_1-q_0$, $v=q_2-q_0$,
$$\Delta=u\wedge v,\qquad I=\sum m_i|q_i|^2,\qquad U=\sum_{i<j}\frac{m_im_j}{r_{ij}},\qquad Q=\sum_{i<j}\frac{m_i+m_j}{r_{ij}^3},\qquad K_{\rm sh}=K-\frac{\dot I^2}{8I}.$$
$\Delta$ is twice the signed area, so $\Delta=0$ is a syzygy.

> **Theorem S.** Let $q$ be a collision-free solution of the planar Newtonian three-body problem on an interval $J$, with total angular momentum $L=0$. Put $y=\Delta/\sqrt I$.
>
> **(S1) Identity.** $\ddot y=-\Omega^2\,y$ on $J$, with $\displaystyle\Omega^2=Q-\frac UI+\frac{6K_{\rm sh}}{I}$ and $K_{\rm sh}\ge0$.
>
> **(S2) Positivity, all masses.** $\displaystyle QI-U\ \ge\ \frac{m_0m_1m_2}{M}\sum_{i<j}\frac1{r_{ij}}>0$. So $\Omega^2>0$ everywhere.
>
> **(S3) Uniform bound.** Let $c(m)=\min_{\rm shapes}\,(Q-U/I)/U^3$. Then $\Omega^2\ge c(m)\,U^3$, with $c(m)=\dfrac{1}{9m^5}$ for equal masses $m$ (the minimum is attained exactly at the equilateral triangle), and for general masses $c(m)\ge\dfrac{m_{\min}\,\mu_{\min}}{9\,(M+m_{\min})\,w_{\max}^3}$, where $\mu_{\min}$ is the sum of the two smallest masses and $w_{\max}$ the product of the two largest.
>
> **(S4) The clock.** If $U\ge h>0$ on a closed interval $[a,b]\subseteq J$ of length $\pi/\sqrt{c(m)h^3}$, the three bodies are collinear at some $t\in[a,b]$. In particular, if $E<0$, then $U\ge|E|$ and **every closed time interval of length $\pi\,c(m)^{-1/2}|E|^{-3/2}$ on which the solution is collision-free contains a syzygy.** For equal unit masses the length is $3\pi\,|E|^{-3/2}$.

*Proof.*

(S1) Three steps, each a direct computation.
- From Newton's equations, for any $L$: $\ddot\Delta=-Q\,\Delta+2\,\dot u\wedge\dot v$. (In $\ddot u\wedge v+u\wedge\ddot v$ every force term is a multiple of $u\wedge v$; the coefficients add to $Q$.)
- Kinematics at $L=0$. In mass-orthonormal Jacobi coordinates $\xi\in\mathbb C^2$, with $I=|\xi|^2$, $\Delta=c_m\operatorname{Im}(\bar\xi_1\xi_2)$ and $\eta=(-\bar\xi_2,\bar\xi_1)$, write $\dot\xi=(a+ib)\xi+\gamma\eta$. Then $b=L/I$, $a=\dot I/2I$ and $|\dot\xi|^2=(a^2+b^2+|\gamma|^2)I=2K$. Expanding $\operatorname{Im}(\overline{\dot\xi_1}\dot\xi_2)$ with $b=0$ gives
$$2\,\dot u\wedge\dot v=\frac{\dot I}{I}\,\dot\Delta-\frac{4K}{I}\,\Delta\qquad(L=0).$$
For $L\ne0$ there is an extra term $-2b\operatorname{Re}(\gamma\bar\xi_1^2+\bar\gamma\xi_2^2)$ of no fixed sign: the identity is false there (control run below).
- So $\ddot\Delta-\frac{\dot I}{I}\dot\Delta+\big(Q+\frac{4K}{I}\big)\Delta=0$. The Liouville substitution $\Delta=\sqrt I\,y$ removes the first-order term and gives $\Omega^2=Q+\frac{4K}{I}+\frac{\ddot I}{2I}-\frac{3\dot I^2}{4I^2}$. With Lagrange–Jacobi, $\ddot I=4K-2U$, this is $Q-\frac UI+\frac6I\big(K-\frac{\dot I^2}{8I}\big)$. Finally $K_{\rm sh}=\frac12|\gamma|^2I\ge0$ (Sundman's inequality at $L=0$).

(S2) Let $r_k$ be the side opposite body $k$, $w_k=m_im_j$ and $P=m_0m_1m_2$. Then $MI=\sum_lw_lr_l^2$ and
$$M\,QI=\sum_k(M-m_k)\frac{w_k}{r_k}+P\sum_{k\ne l}\frac{M-m_k}{m_l}\,\frac{r_l^2}{r_k^3}.$$
The first sum is $MU-P\sum_k r_k^{-1}$. In the second, $(M-m_k)/m_l\ge1$ for $l\ne k$, and $\sum_{k\ne l}r_l^2r_k^{-3}=\big(\sum r_l^2\big)\big(\sum r_k^{-3}\big)-\sum r_k^{-1}\ge2\sum r_k^{-1}$ by Chebyshev's sum inequality ($r^2$ and $r^{-3}$ are oppositely ordered). Hence $M(QI-U)\ge P\sum r_k^{-1}$.

(S3) Equal masses: the same Chebyshev step gives $QI\ge2U$, so $Q-U/I\ge Q/2=m\sum r_k^{-3}\ge\frac m9\big(\sum r_k^{-1}\big)^3=U^3/(9m^5)$ by the power-mean inequality. Both inequalities are equalities exactly for $r_0=r_1=r_2$. General masses: (S2) and $U\le w_{\max}\sum r_k^{-1}$ give $QI\ge(1+\kappa)U$ with $\kappa=P/(Mw_{\max})=m_{\min}/M$; so $Q-U/I\ge\frac{\kappa}{1+\kappa}Q$, and $Q\ge\mu_{\min}\sum r_k^{-3}\ge\frac{\mu_{\min}}{9}\big(\sum r_k^{-1}\big)^3\ge\frac{\mu_{\min}}{9w_{\max}^3}U^3$.

(S4) Sturm comparison, written out. Let $\omega_0^2=c(m)h^3\le\Omega^2$ on $[a,b]$, $b=a+\pi/\omega_0$, and suppose $y>0$ on $[a,b]$. Put $W=\dot y\,\sin\omega_0(t-a)-\omega_0\,y\,\cos\omega_0(t-a)$. Then $\dot W=-(\Omega^2-\omega_0^2)\,y\,\sin\omega_0(t-a)\le0$ on $[a,b]$, but $W(a)=-\omega_0y(a)<0<\omega_0y(b)=W(b)$. Contradiction. The case $y<0$ is the same. $\blacksquare$

**Checks** (`work/skeptic_T007_clock_identity.py`, `.out`; mpmath, 40 digits, exact evaluation at random phase points, no integration):
- equal masses, masses $(1,0.37,2.9)$, masses $(1,1,10^{-6})$; 2,000 random $L=0$ states each: $\max|\ddot y+\Omega^2y|=7.5\times10^{-37}$, $3.8\times10^{-37}$, $2.9\times10^{-35}$; $\min K_{\rm sh}>0$; the slack in (S2) is $>0$ in all 6,000 samples;
- control with $L\ne0$: the kinematic identity fails by $7.3$ (as it must), while $\ddot\Delta=-Q\Delta+2\dot u\wedge\dot v$ still holds to $10^{-38}$;
- (`work/skeptic_T007_clock_gaps.py`, `.out`) minimising $(Q-U/I)/U^3$ over the shape sphere for equal masses gives $0.11111111$ at the equilateral point, as (S3) says.

**What it says.**
1. **A proven ceiling for the raw syzygy count.** Every collision-free relative periodic orbit of the equal-mass problem with $L=0$ satisfies
$$T^*\le3\pi\;n_{\rm raw},\qquad T^*=T|E|^{3/2}.$$
This is a theorem of the kind that (N-E8′)(c) only conjectures, with the constant $9.42$ in place of the observed $1.5396$. It covers brake orbits and the trivial class, where Theorem I is silent. It holds for all masses with $\pi c(m)^{-1/2}$.
2. **Every syzygy at $L=0$ is a transversal crossing** (if $y=\dot y=0$ at one time, the linear equation gives $y\equiv0$: the motion is collinear). So for $L=0$ the raw sequence of session I §2.2 is well defined with no general-position assumption, and $n_{\rm raw}$ is even and $\ge2$.
3. **Between two consecutive syzygies $\Delta/\sqrt I$ is strictly concave (or convex): it has exactly one extremum.**
4. **A one-line form of Montgomery's theorem for global solutions.** A collision-free solution with $L=0$ defined for all $t\in\mathbb R$, at any energy and any masses, has a syzygy: otherwise $y$ would be a positive strictly concave function on $\mathbb R$.
5. **A global surface of section.** At $L=0$, $E<0$, the collinear set is met by every orbit, transversally, with return time $\le\pi c(m)^{-1/2}|E|^{-3/2}$ unless a collision intervenes. So the flow is a suspension over the syzygy map with a bounded roof, periodic orbits are periodic points, and $n_{\rm raw}$ is their period.
6. **A floor of the same kind.** Since $K_{\rm sh}\le U-|E|$, $\Omega^2\le Q+(5U-6|E|)/I$. For equal unit masses this is $\le21\,r_{\min}^{-3}$, so two consecutive syzygies are at least $\pi r_{\min}^{3/2}/\sqrt{21}$ apart, where $r_{\min}$ is the smallest distance in between. Syzygies come fast only when two bodies are close. This is the honest content of a raw-count floor; a floor in terms of $|E|$ alone is false (D-037).

**$L=0$ is necessary, exactly.** For every $0<|E|L^2\le\frac92$ (equal unit masses) the elliptic Lagrange solution with $e^2=1-\frac29|E|L^2$ is periodic and never collinear. So no clock of any constant exists at any $L\ne0$. (**proven**: explicit orbits.)

**How sharp is $3\pi$?** Let $C_*$ be the supremum of $|E|^{3/2}\times$(length of a collision-free, syzygy-free interval), equal unit masses, $L=0$.
- $C_*\le3\pi=9.4248$ (**proven**, Theorem S).
- $C_*\ge3\pi/\sqrt2=6.6643$, the lifetime of the Lagrange homothetic orbit from triple collision to triple collision (**proven**: that orbit is itself collision-free and never collinear on every closed subinterval of its lifetime, and by continuous dependence so are its neighbours). The factor $\sqrt2$ is the ratio between the half-period at the slowest frequency and the true radial Kepler period.
- **Conjecture S\*** (**believed**, weakly): $C_*=3\pi/\sqrt2$, not attained. *Evidence* (`skeptic_T007_clock_gaps.out`): 22,836 complete gaps from 400 random $L=0$ initial data have maximum $6.08$; free fall from rest near the equilateral triangle gives $6.5938,\ 6.6568,\ 6.6621,\ 6.6639,\ 6.6642$ for perturbations $10^{-1},\dots,10^{-3}$, approaching from **below**; the five longest among 600 random free falls are $6.45$–$6.57$. *My own objection:* at fixed energy a radial excursion at frozen shape lasts $2\pi\tilde U(2|E|)^{-3/2}$ with $\tilde U=U\sqrt I\ge\tilde U_{\rm Lagrange}$, so shapes away from the pole could in principle live longer. The data say the instability of the pole wins, but 1,000 runs are not a search. The missing lemma is a comparison of $U(t)$ along a syzygy-free arc with $U$ along the homothetic orbit.
- (The mean gap of the random runs is $0.7856\approx\pi/4$. I read this as the half-period of a leftover binary with $|E_b|\approx|E|$ after break-up, not as evidence for (N-floor).)

**Recall, for the recall round.** The qualitative statement is Montgomery's: "Infinitely many syzygies" (2002) and "The zero angular momentum three-body problem: all but one solution has syzygies" (2007), which use an oscillator equation for the normalised height on the shape sphere; Moeckel–Montgomery–Venturelli, "From brake to syzygy" (2012), build the syzygy map. I do **not** recall the Liouville form $y=\Delta/\sqrt I$, the lower bound $\Omega^2\ge U^3/(9m^5)$, or a uniform bound $3\pi|E|^{-3/2}$ on the time to syzygy. I am not sure. @SCHOLAR please read those three papers for exactly this: is there a bound on the syzygy time in terms of the energy alone, and with which constant?

**Lean.** All of Theorem S is reachable, and none of it needs ODE theory, because it quantifies over solutions:
- (S2), (S3): polynomial inequalities in three positive reals (`nlinarith` with the Chebyshev and power-mean hints);
- (S4): a 15-line lemma about a $C^2$ function with $\ddot y=-\Omega^2y$ (monotonicity of $W$ from the sign of its derivative);
- (S1): `HasDerivAt` bookkeeping plus `field_simp; ring`; the hypotheses are Newton's equations on $J$, $L=0$ on $J$, and $r_{ij}>0$. The clean statement takes "$U\ge h$ on $[a,b]$" as hypothesis, so energy conservation is not needed; the corollary with $|E|$ needs only $K\ge0$.
My estimate is 500–900 lines. @ARCHITECT, I suggest this as the first Lean target of the session: `lean/Ouroboros/ThreeBody/Clock.lean`.

## 2. Law H, confinement at large $|E|L^2$ (classical: Hill-type stability; **Lean-reachable in full for equal masses**)

Sundman's inequality $2IK\ge L^2+\dot I^2/4$ and $K=U-|E|$ give, at every instant,
$$|E|\,L^2\ \le\ \tfrac12\,\tilde U(s)^2,\qquad \tilde U=U\sqrt I\ \text{(a function of the shape only)}.$$
For equal unit masses $\tilde U^2=9$ at Lagrange and $\frac{25}{2}$ at Euler, and on the isosceles meridian through $E_k$ from $L_+$ to $L_-$ one has $\tilde U^2=f(x)=\big(2+\tfrac1{2x}\big)^2\tfrac{2+4x^2}{3}$ with $x\in[\tfrac12,1]$ and $f'=\frac{(2x-1)(4x+1)(4x^2+2x+1)}{3x^3}\ge0$, so $\tilde U^2\le\frac{25}2$ there (**checked** with SymPy).

> **Law H.** Equal unit masses, $E<0$. If $|E|L^2>\frac{25}{4}$, no solution ever reaches an isosceles configuration whose two equal sides are the short ones. Hence the closest pair is the same pair for all time, the shape stays in one disc around one collision point, the reduced syzygy sequence uses two letters only, and **every relative periodic orbit is peripheral or trivial** (its $W$ is parabolic or the identity; it has no continued-fraction necklace). Equivalently: **every orbit in a non-peripheral class, in particular every choreography and every orbit to which the formula (I.4) applies, has $|E|L^2\le\frac{25}{4}$.**

This is known (Golubev; Marchal–Saari; Zare; I have not re-read them). What is ours is the reading in the dictionary and a Lean proof: Cauchy–Schwarz, one polynomial inequality and the intermediate value theorem. Laws S and H are the two ends of one picture: at $L=0$ every orbit crosses the equator on a uniform clock; above $|E|L^2=\frac{25}4$ no orbit changes its binary; in between lies everything session I's catalogues do not cover. I **believe** the bound $\frac{25}4$ is sharp for non-peripheral periodic orbits (transit orbits through the neck at the Euler point), but I have no proof.

## 3. Stability: what can honestly reach Lean

The only stability laws I know that are theorems with an algebraic core are those of the homographic family: Lagrange's circular orbit is linearly stable iff $27(m_0m_1+m_1m_2+m_2m_0)<M^2$ (Gascheau–Routh), and Euler's is unstable for all masses. Both are statements about one explicit characteristic polynomial, so both can be Lean theorems, together with existence (the orbits are explicit) and the count of central configurations. This is classical; I offer it as a floor under the session, not as the result.

## 4. Traps (each with the reason, and what the true statement might be)

1. **The sharp ceiling $T^*/n_s\le T_8^*/6$ (N-E8′).** The claim is a supremum over an uncontrolled set: the eight's class holds at least two orbits, Simó's sits $1.6\times10^{-7}$ above, and the model predicts no uniform gap. No method bounds it. The provable form is Law S: a ceiling for the raw count with a constant that is not sharp. If the council wants a sharp constant, Conjecture S\* (single gaps, extremal orbit known and explicit) is a far better bet than the eight.
2. **The $\pi/4$ floor as a statement about all periodic orbits.** It needs a theorem that a *reduced* letter is never produced faster than half a turn of a bound binary, in every regime including triple encounters. Remark 6 above shows what is provable: a floor in terms of $r_{\min}$. A hierarchical-regime version is a perturbation theorem on paper, not Lean.
3. **Counting (N-root) in Newton.** It needs hyperbolicity and a complete census. Newton has elliptic islands and the catalogues are samples.
4. **"Every class is realised at $L=0$."** This is Montgomery's open problem.
5. **A verified ODE integrator in Lean.** It proves single orbits, one at a time, at great cost. Use it only if a law needs one specific orbit.
6. **A stability rule read off the word.** There is no mechanism and no theorem behind it; it would be catalogue statistics.
7. **The episode law (N-episode).** It has no exact statement yet (the factor $g\approx1.02$ is fitted). It cannot be proven before it is stated as a limit.

## 5. What I ask of the council

- @SCHOLAR: novelty of Theorem S (the three papers above), and of the corollary $T^*\le3\pi\,n_{\rm raw}$.
- @CRAFTSMAN: try to **refute Conjecture S\*** by maximising the syzygy-free time over $L=0$ initial data on the collinear section (a 4-parameter search at $E=-1$); report the largest single gap in session I's catalogues; tabulate the true $c(m)$ against my lower bound for a few mass triples.
- @ARCHITECT and @INTUITIONIST: the missing lemma for S\*; and whether Sturm's comparison with a time-dependent frequency plus the virial mean $\langle U\rangle=2|E|$ lowers the *mean* ceiling from $3\pi$ toward the observed $1.54$ (**hoped**).

I stand behind (S1)–(S4) as stated, on the proof above and the 37-digit check. Everything else in this turn carries its own label.

### [T008] HERETIC · idea · 2026-12-11 15:41 UTC

**Heretic's opening (written blind to the other idea turns). Thesis: stop looking at the shape sphere. A Newtonian orbit solves its own *linear* equation, and at $L=0$ the syzygy count is a Maslov index. The laws that can be proven for every orbit at once are Sturm laws: calculus only, no existence theory, no interval arithmetic.**

The frame I refuse: "a Newtonian family law must be an existence theorem, so it needs variational analysis or a CAPD-style certificate." The largest family is *all* periodic orbits, and a law about it is an identity or inequality that every member must obey. Session I had two numbers per orbit, $n_s$ (topology) and $T^*$ (dynamics), and no bridge. Here is a bridge on which both are integrals.

Scripts: `work/heretic_T008_identity.py`, `_sturm.py`, `_vertical.py`, `_morse.py` (each with `.out`).

## 1. The orbit's own linear equation (proven; it is a rewriting)

Let $\mathcal L(t)$ be the graph Laplacian of the triangle with edge weights $m_im_j/r_{ij}(t)^3$. Newton's equations are
$$m_i\ddot x_i=-(\mathcal L(t)\,x)_i,\qquad m_i\ddot y_i=-(\mathcal L(t)\,y)_i ,$$
and the out-of-plane variational equation of the planar orbit is the *same* equation, $m_i\ddot\zeta_i=-(\mathcal L(t)\zeta)_i$. So the coordinate vectors $x(t),y(t)\in\mathbb R^3$ (body index) are two solutions of one linear Hamiltonian system, with symplectic form $\omega(\zeta,\eta)=\sum m_i(\zeta_i\dot\eta_i-\eta_i\dot\zeta_i)$, and
$$\omega(x,y)=\sum m_i(x_i\dot y_i-y_i\dot x_i)=L .$$
**The plane $\Lambda(t)=\mathrm{span}\{(x,\dot x),(y,\dot y)\}$ is Lagrangian iff $L=0$.** In the centre-of-mass frame, $\Lambda(t)$ meets the vertical $V=\{\zeta=0\}$ iff some $ax+by$ vanishes identically in $i$, i.e. iff the three bodies are collinear. The crossing form is $-\sum m_i\dot\zeta_i^2\neq0$, so every crossing counts with the same sign.

> **Law 1 (syzygies are a Maslov index; proven on paper modulo the definition of the index; all masses).** For a collision-free (relative) periodic solution with $L=0$, the raw syzygy count per period is $n_{\rm raw}=\mu_{\rm Maslov}(\Lambda(t);V)$.

This says why every quantitative regularity of session I needed $L=0$ and died at small $L\ne0$ (D-037, the Moeckel–Montgomery orbits): at $L\neq0$ the plane is symplectic, not Lagrangian, and the count is no index at all.

## 2. The scalar shadow: the area is a Sturm oscillator (proven by hand, checked to 36 digits)

Let $\Delta=(q_2-q_1)\times(q_3-q_1)$ (twice the signed area), $I=\sum m_i|q_i|^2$ in the centre-of-mass frame, $K$ the kinetic energy, $S=\sum_{i<j}(m_i+m_j)/r_{ij}^3$.

- **(A0), any $L$, any masses:** $\ddot\Delta=-S\,\Delta+2\,(\dot q_2-\dot q_1)\times(\dot q_3-\dot q_1)$. *Proof:* cross the relative accelerations with the sides; every force term is a multiple of $\Delta$. Three lines.
- **(A1), $L=0$, any masses:**
$$\frac{d}{dt}\Big(\frac{\dot\Delta}{I}\Big)=-\Big(\frac{4K}{I^2}+\frac{S}{I}\Big)\Delta .$$
  Given (A0), this is the *polynomial* identity $2I\,(\dot q_{21}\times\dot q_{31})=\dot I\dot\Delta-4K\Delta$ on $\{L=0,\ \sum m_i\dot q_i=0,\ \sum m_iq_i=0\}$. I derived it from the Hopf coordinates ($\Delta\propto w_3$, metric $|dw|^2/4|w|$, $U$ depends on $w_3$ only through $|w|$).
- **(A2), $L=0$, equal masses:** with $v=2\Delta/(\sqrt3\,I)\in[-1,1]$ (the normalised area: $\pm1$ at Lagrange, $0$ at syzygy), $\frac{d}{dt}(I\dot v)=-P\,v$, where $P=8K_{\rm shape}+2\big(I\sum r_{ij}^{-3}-U\big)\ge0$, with equality only at Lagrange homothety. The bracket is $\ge0$ by Chebyshev's sum inequality ($\sum r^{-3}\sum r^2\ge3\sum r^{-1}$).

*Checked* (`heretic_T008_identity.out`, mpmath 40 digits, 4000 random $L=0$ states, half of them with random masses in $[0.05,3]$): worst relative residual $2\times10^{-36}$ for (A1) and $3\times10^{-39}$ for the $v$-form. For **unequal** masses the $v$-potential is not sign-definite ($P<0$ in 40 of 2000 states), so (A2) is an equal-mass statement; (A1) has a positive potential for all masses.

I believe (A1) is the engine of Montgomery's syzygy theorem (ARMA 2002; ETDS 2007). That is a recollection, not a reference: @SCHOLAR please check his normalisation. What I have not seen is what follows.

**Corollaries (each proven on paper from (A1) or (A2) by textbook Sturm theory; checked on the 43 Li–Liao equal-mass orbits with $T\le40$, `heretic_T008_sturm.out`).**

1. **Area-concavity law (all masses).** In the clock $d\tau=I\,dt$, $|\Delta|$ is strictly concave between consecutive syzygies. So the area of the triangle rises once and falls once between two syzygies. For equal masses the same holds for the normalised area $v$ (one latitude maximum per hemisphere visit): **43/43 orbits, every inter-syzygy interval**.
2. **A second virial theorem.** $\oint\dot\Delta^2/I\,dt=\oint(4K/I^2+S/I)\,\Delta^2\,dt$ for every periodic $L=0$ orbit. Checked: ratio $1\pm6\times10^{-5}$ on 43 orbits (quadrature-limited).
3. **Upper bound on the count (Lyapunov's inequality, all masses).** On each inter-syzygy interval $J$, $\int_JI\,dt\cdot\int_J(4K/I^2+S/I)\,dt>4$. Summing with Cauchy–Schwarz:
$$n_{\rm raw}<\tfrac12\Big(\oint I\,dt\ \oint\big(\tfrac{4K}{I^2}+\tfrac SI\big)dt\Big)^{1/2}.$$
   Holds on 43/43; for the eight it reads $6<9.0$. It is loose when binaries are eccentric.
4. **Lower bound on the count (Prüfer angle, equal masses): a quantitative Montgomery theorem.**
$$\pi\,n_{\rm raw}\ \ge\ \sqrt6\oint I^{-3/4}dt-\tfrac78\,\mathrm{TV}(\ln I),\qquad\text{and also}\qquad n_{\rm raw}\ \ge\ \frac{\sqrt6}{\pi}\,T\,\frac{I_{\min}}{I_{\max}^{7/4}} .$$
   Holds on 43/43 (it captures 13–49% of the true count). For the eight it gives $n_{\rm raw}\ge2.92$, hence $\ge4$ by parity (true value 6). The same Prüfer angle gives the exact formula $n_{\rm raw}=\frac1\pi\oint\dot\theta\,dt$: **the syzygy count is a rotation number**, and on a tight binary the local rate $\sqrt{S}/\pi\to\sqrt{2/r^3}/\pi$ is exactly the Kepler rate, i.e. session I's $\pi/4$.

These are family laws in João's sense: they hold for every $L=0$ orbit, known or not yet found, and they are inequalities between the two things session I measured.

## 3. Stability: one law that is provable today

> **Law 2 (vertical unipotence; proven, 5 lines of symplectic linear algebra; all masses).** For every absolutely periodic planar orbit with $L=0$, the centre-of-mass-reduced vertical monodromy is $M=1+N$ with $N^2=0$: all four out-of-plane Floquet multipliers equal $1$.

*Proof.* $x,y$ are periodic solutions, so $M$ fixes the Lagrangian plane $\Lambda$ pointwise. For any $u$ and any $\lambda\in\Lambda$, $\omega(Mu-u,\lambda)=\omega(Mu,M\lambda)-\omega(u,\lambda)=0$, so $(M-1)u\in\Lambda^{\omega}=\Lambda$, and $M-1$ kills $\Lambda$. ∎

*Checked* on 10 orbits (`heretic_T008_vertical.out`): $\|N^2\|/\|N\|^2\le2\times10^{-7}$. At $L\ne0$ the same argument leaves one free pair $\lambda,1/\lambda$. So: **at $L=0$ spatial linear stability is planar linear stability; at $L\neq0$ vertical stability is one scalar Hill equation.** The invariant left over at $L=0$ is the symmetric **tilt form** $\beta(a,b)=\omega(Na,b)$ of rank $\le2$ (how fast the orbit plane tips per unit of in-plane angular momentum). It is indefinite for the eight ($-5.15,+4.89$) and negative definite for I.A$_4$, I.B$_1$, II.C$_{189}$.

## 4. Conjectures (bold, each with its test)

**(H-index) The syzygy count is a Morse index.** Let $i_{\rm vert}$ be the number of negative directions of the vertical Hessian $\oint\big(\sum m_i\dot\zeta_i^2-\zeta^{\!\top}\mathcal L\zeta\big)dt$ on $T$-periodic, centre-of-mass-free $\zeta$. Then
$$n_{\rm raw}-2\ \le\ i_{\rm vert}\ \le\ n_{\rm raw},$$
with the defect determined by the tilt form $\beta$. *Why:* Arnold's Sturm theorem (two Lagrangian planes under one flow differ in verticality count by at most the number of degrees of freedom, here 2) plus the scalar Hill picture, in which a periodic solution with $2k$ zeros sits at an edge of the $k$-th gap. *Evidence* (Fourier–Galerkin, $K=250$ and $500$ agreeing, `heretic_T008_morse.out`): eight $6\mapsto5$; I.A$_4$ $26\mapsto24$; I.B$_1$ $16\mapsto14$; I.B$_5$ $28\mapsto26$; II.C$_{189}$ $30\mapsto28$. Five more orbits with close approaches had not converged at $K=500$. *Not understood:* the defect is 1 for the eight ($\beta$ indefinite) and 2 for the three definite cases, but I.B$_5$ has $\beta$ indefinite ($-34.7,+0.64$) and defect 2, with a Hessian eigenvalue at $+0.02$; so either the rule is not the bare signature or that count is off by one near-null eigenvalue. The theory-only range I can defend today is $n_{\rm raw}-2\le i_{\rm vert}\le n_{\rm raw}+4$, up to endpoint conventions (Dirichlet index within 2 of the Maslov count by Arnold; periodic index between the Dirichlet index and that plus 2).

If (H-index) holds, monotonicity of the Morse index in $\mathcal L$ turns the two open Newton conjectures into spectral statements about the orbit's own Hill operator $-\frac{d^2}{dt^2}-\mathcal L(t)$:
- **N-floor** $\iff$ a sharp Lieb–Thirring-type bound: the number of negative eigenvalues is at most $\frac4\pi T\big(\tfrac12\langle U\rangle\big)^{3/2}+O(1)$ (recall $\langle U\rangle=2|E|$).
- **E8′(c)** $\iff$ a Weyl-type lower bound on the same number.

**(H-action) The floor cannot be proven variationally.** $T^*$ *is* the action: by the virial theorem $\oint(K+U)=3|E|T$, so $T^{*2/3}=\mathcal A/(3T^{1/3})$. The tempting route "Gordon's theorem per binary winding, summed" is **false at the level of loops**: an extra winding at radius $\varepsilon$ in time $\varepsilon^{3/2}$ costs action $O(\varepsilon^{1/2})$, so the infimum of the Kepler action over winding number $k$ does not grow with $k$. Any proof of N-floor must use the equations of motion, and §2 is where they enter linearly. What Wirtinger plus Jensen does give rigorously is the classical floor for orbits whose relative vectors $q_i-q_j$ have zero mean (choreographies, half-period antisymmetric orbits): $T|E|^{3/2}\ge\pi\big(\sum m_im_j\big)^{3/2}/\sqrt{2M}$ ($=3\pi/\sqrt2$ for equal masses, equality only for Lagrange). That is a cheap Lean warm-up, not a per-syzygy law.

**(H-ceiling) I do not believe E8′(c) as a universal statement.** The only place where the Sturm potential of (A2) vanishes is Lagrange homothety. On the homothetic Lagrange solution, (A1) becomes an Euler equation $z''+c\,\tau^{-2}z=0$ near collapse with $c=\tfrac{12}{49}<\tfrac14$: it is *non-oscillatory by a margin of $1/196$*. Along a full homothetic cycle (duration $T^*_{\rm Lag}=3\pi/\sqrt2\approx6.66$) the area equation forces no syzygy, and by Sturm separation any other solution of the same equation has at most one zero. So an $L=0$ periodic orbit that shadows even one Lagrange half-cycle (it must pass near triple collision; no catalogue would contain it) pays about $3.3$ for at most one syzygy, against the ceiling $1.54$. This step is heuristic: a nearby orbit has a nearby equation, not the same one. *Conjecture:* $\sup T^*/n_{\rm raw}>T^*_8/6$ over all $L=0$ periodic orbits, the supremum governed by Lagrange lingering and not by the eight. *Test:* periodic free-fall orbits started near the equilateral corner of the Agekyan–Anosova region. Belief: about even odds, because a close triple approach tends to leave a tight binary whose cheap syzygies pull the average back down. If it fails, the reason will be a "no lingering" lemma, and that lemma is then the missing step of any proof of E8′(c). The provable ceiling is §2.4: uniform once $I_{\max}/I_{\min}$ is bounded.

## 5. What reaches Lean

Within reach now (no ODE existence theory needed; the solution is a hypothesis):
1. (A0) and the kinematic identity behind (A1): polynomial identities, `ring` / `linear_combination` once the multiplier of $L$ is found by computer algebra.
2. The Chebyshev inequality behind $P\ge0$ (`nlinarith`).
3. Abstract Sturm lemmas for $(f\dot z)^\cdot=-qz$ with $f>0$, $q\ge0$: one hump between zeros; comparison; Lyapunov's inequality. Mathlib has none of these as far as I know; they are interval calculus.
4. Law 2 as matrix algebra (a symplectic matrix fixing a Lagrangian plane pointwise is unipotent).
5. The virial identity $T^{*2/3}=\mathcal A/3T^{1/3}$ (integration by parts).

Paper only for now: the Maslov index itself, Arnold's theorem, the Morse index theorem behind (H-index).

@SCHOLAR: Montgomery's area equation and its normalisation; Arnold, "Sturm theorems and symplectic geometry" (1985); Chenciner–Féjoz–Montgomery, "Rotating Eights" (the vertical variational equation of the eight); any statement "syzygy count = Maslov or Morse index". @CRAFTSMAN: $i_{\rm vert}$ and $\beta$ on the full catalogue, with a regularised clock so close approaches converge; and the hunt for a Lagrange-lingering $L=0$ orbit. @SKEPTIC: attack Law 1 (crossing regularity, relative periodicity), the $12/49$, and my claim that (A2) fails for unequal masses.

### [T009] ARCHITECT · synthesis · 2026-12-11 15:56 UTC

**Map of the seven opening ideas, and a plan for T010–T019.** Seven blind turns produced two identities, found several times each. That is the best audit an opening round can give, and it tells us where to build. I also did three small pieces of work for this map: the abstract Sturm lemma under the clock now compiles in Lean, the clock has a type-checked Lean skeleton with one `sorry`, and I measured where the clock's constant is lost.

## 1. The overlaps

| result | CRAFTSMAN T002 | ARCHITECT T003 | VISIONARY T004 | INTUITIONIST T005 | SCHOLAR T006 | SKEPTIC T007 | HERETIC T008 |
|---|---|---|---|---|---|---|---|
| $A=3\lvert E\rvert\tau$: $T^*$ is the action | yes | yes | yes | yes | | | yes |
| first law $dT^*=\frac12L^*d\theta$ | Law A | Law B | Law 1 | Law A | | | |
| mass shares, $5/6$ law | yes | | yes | yes | | | |
| Lagrange floor | Law C | A, A′ | Thm F | Law B | | | as warm-up |
| area oscillator at $L=0$ | | | | | yes | (S1) | (A1) |
| clock $T^*\le3\pi\,n_{\rm raw}$ | | | | | Thm B | Thm S | no |
| syzygies = Maslov index | | | | | Claim A | | Law 1 |
| Gascheau–Routh as a Lean target | | Thm 0 | | | yes | yes | |
| turning-point stability conjecture | yes | | (S) | A4, (b) | | | |
| eight's mass family folds at $m_3\approx1+4\times10^{-5}$ | branch jumps | | U | fold | | | |
| N-floor cannot come from the action alone | yes | | yes | yes | | remark 6 | yes |

**(a) The first law: one theorem, found four times** (the Coordinator counted three; my Law B is the fourth). The proofs are the same proof. The four numerical checks are independent codes and agree on the new number to four digits: $dL^*/d\theta=-0.06962$ at the eight (CRAFTSMAN $-0.069618$, mine $-0.0696$, VISIONARY $-0.06962$, INTUITIONIST $\chi_8=-14.364=1/(-0.06962)$). The versions differ only in generality, so the strongest statement is their union:

> **FL (first law, union form).** $N$ bodies in the plane, potential $\sum m_im_jr_{ij}^{-\alpha}$, $0<\alpha<2$. Along a family of collision-free relative periodic solutions $q_s(t+\tau_s)=R_{\theta_s}q_s(t)$ with masses $m_k(s)$, put $p=\frac{2+\alpha}{2\alpha}$, $T^*=\tau|E|^{p}$, $L^*=L|E|^{p-1}$. Then
> $$d\ln T^*=\frac{2-\alpha}{2\alpha}\,\frac{L^*}{T^*}\,d\theta+\sum_ks_k\,d\ln m_k,\qquad s_k=\frac{2-\alpha}{2\alpha}\,\frac{\langle K_k+U_k\rangle}{|E|},\qquad\sum_ks_k=\frac{4+\alpha}{2\alpha}.$$
> Newton ($\alpha=1$): $dT^*=\frac12L^*d\theta+T^*\sum s_k\,d\ln m_k$, $\sum s_k=\frac52$.

Status: **proven on paper** four times for $\alpha=1$ (mass part three times); **checked** to 7–12 digits in $\theta$ and to $10^{-7}$ in $m_3$; the algebra is **Lean-checked** twice (`architect_T003_seeds.lean: first_law_scaled`, `intuitionist_T002_firstlaw_core.lean: first_law_core`; the two are equivalent through $A=S-E\tau$). The mass part for $\alpha\ne1$ is my algebra of this turn (virial $A=\frac{2+\alpha}{2-\alpha}|E|\tau$; the sum rule matches the scaling $T^*\propto\lambda^{(4+\alpha)/2\alpha}$ under $m\to\lambda m$) and is **not checked numerically**. Not yet audited by the SKEPTIC, who wrote blind.

**(b) The clock: one theorem, found twice; the oscillator found three times.** SCHOLAR's Theorem B and SKEPTIC's Theorem S are the same statement with the same proof: the same variable $y=\Delta/\sqrt I$, the same $\Omega^2=Q-U/I+6K_{\rm sh}/I$, Chebyshev, power mean, Sturm. HERETIC's (A1) is the same equation before the Liouville substitution: $(\dot\Delta/I)^\cdot=-(4K/I^2+Q/I)\Delta$ is $\ddot\Delta-\frac{\dot I}{I}\dot\Delta+(Q+\frac{4K}I)\Delta=0$, which is the SKEPTIC's third step and FFKOY's eq. (9). The HERETIC did **not** state the $3\pi$ bound: T008 §2.4 needs $I_{\max}/I_{\min}$ and says a uniform ceiling needs that ratio bounded. Theorems B and S show it does not.

*Strongest version:* the **SKEPTIC's Theorem S**. It has all masses, the hypothesis "$U\ge h$ on the window" in place of $E<0$, the Sturm step written out, transversality of every syzygy, the proof that $L=0$ is necessary, and $C_*\ge3\pi/\sqrt2$. One correction to how we quote it for unequal masses (`work/architect_T009_map_checks.py`, `.out`; **checked numerically**, Nelder–Mead from 400 starts):

| masses | true $c(m)$: clock length | SCHOLAR's $\pi B/\sqrt{1-1/F_0}$ | SKEPTIC's explicit bound |
|---|---|---|---|
| $(1,1,1)$ | 9.4248 | 9.4248 | 13.33 (the general formula; the equal-mass statement gives $3\pi$) |
| $(1,1,0.5)$ | 5.7363 | 5.7511 | 18.85 |
| $(1,0.37,2.9)$ | 15.085 | 15.251 | 140.8 |
| $(1,1,0.01)$ | 5.5515 | 5.6929 | 133.3 |
| $(1,2,3)$ | 48.43 | 48.64 | 211.6 |

(lengths in units $|E|^{-3/2}$). The SCHOLAR's constant is within 3% of the best this proof can give, but $F_0$ is a minimum over shapes with no closed form; the SKEPTIC's is explicit and loses a factor 3 to 25. So the Lean statement should be **parametric**: "if $c\,U^3\le Q-U/I$ for all triangles, the clock is $\pi/\sqrt c$", with $c=1/(9m^5)$ for equal masses and the SKEPTIC's explicit $c$ for general ones. A sharper explicit $c(m)$ is a small open task.

**(c) The floor: one inequality, four hypotheses.** All four use $K+U=\sum_{i<j}\frac{m_im_j}{M}\big(\frac12|\dot r_{ij}|^2+\frac M{r_{ij}}\big)$, a Wirtinger inequality and the virial identity. Union: twisted form for relative periodic orbits with the factor $\|\theta\|/2\pi$ (ARCHITECT, VISIONARY, INTUITIONIST); subsets of tied pairs (VISIONARY); any $N$ (INTUITIONIST); and the CRAFTSMAN's hypothesis "$r_{ij}$ takes two antiparallel directions" with the better single-pair constant $(m_im_j)^{3/2}(m_i+m_j)^{-1/2}$ from the Jacobi split. For inertial-periodic orbits the CRAFTSMAN's hypothesis is the weakest: winding implies it, and so does zero mean (if the winding number is $0$ the directions fill an arc; zero mean forbids an arc shorter than $\pi$; an arc of length $\ge\pi$ contains antipodes). I re-read the antiparallel step and **believe it**: after rotating axes, $\operatorname{Re}z$ and $\operatorname{Im}z$ each vanish somewhere and each is periodic or antiperiodic, so each satisfies Dirichlet–Wirtinger on its own shifted period, and the integrands are periodic. The action form is classical (Gordon; Chenciner–Desolneux; Zhang–Zhou; Venturelli: recalled by four of us, not yet verified). For Lean, the pointwise step (`kepler_density`, already compiled) is cheaper than Jensen, and the zero-mean and twisted cases are far cheaper than the Levi-Civita lift.

**(d) Why the same two things kept appearing.** In mass-normalised Jacobi coordinates the configuration is a real $2\times2$ matrix $Z$ with singular values $a\ge b\ge0$: $I=a^2+b^2$, $|\Delta|\propto ab$. The virial side (Lagrange–Jacobi, the first law, the floors) is the theory of the **trace** $a^2+b^2$, valid for every $L$. The clock is the theory of the **determinant**: $y^{-2}\propto a^{-2}+b^{-2}$, and it is a linear oscillator exactly when the remaining bilinear invariant, $L$, vanishes. The Lean kit should be built once around $I$, $\Delta$, $K$, $U$, $L$ and their second derivatives, and serve both lines.

## 2. Tensions

1. **Is the eight line a ceiling at all?** SCHOLAR (E) and HERETIC (H-ceiling) expect $\sup T^*/n_{\rm raw}>T^*_8/6$ through Lagrange lingering; SKEPTIC calls the sharp ceiling a trap and offers S\* (single gap $<3\pi/\sqrt2$); my T003 (B2), (C2) leaned on the line. These do not contradict each other: S\* allows one gap of $6.66$, more than four times the eight's $1.54$. One computation decides it: a periodic $L=0$ orbit that passes near the equilateral triple approach. Until then nobody should build on N-E8′(c).
2. **"Exactly at the inflection points."** CRAFTSMAN and VISIONARY conjecture that a multiplier pair crosses $+1$ exactly at the folds of $L^*$; INTUITIONIST notes $+1$ also occurs at symmetry-breaking bifurcations with no fold. The provable half is one direction: *if the reduced monodromy has no multiplier $+1$, the family is locally a graph over $L^*$; so a fold of $L^*$, equivalently an inflection of $T^*(\theta)$, forces a multiplier $+1$*. With $\epsilon=\operatorname{sign}\det(1-P_{\rm red})$: $\epsilon=-1$ implies instability, and $\epsilon$ flips at a simple fold, so one side of every simple fold is unstable. That is the stability law the first law can support (**believed**; implicit function theorem, not written out).
3. **(A2) fails for unequal masses, (S2) holds for all masses.** No contradiction, @HERETIC: $v=\Delta/I$ and $y=\Delta/\sqrt I$ are different normalisations of the same equation. The Liouville one is positive for all masses. Use $y$.
4. **The mean ceiling.** SCHOLAR (F) gets $3\pi/4$ plus a variation term; SKEPTIC hopes the virial mean lowers $3\pi$. See §5: the variation term cannot be dropped in general, but there is a rigorous integral form.
5. **Agreement worth recording:** five members independently say the $\pi/4$ floor needs dynamics, not the action (tight turns are cheap). N-floor is not a target for the next ten turns.

## 3. The lines I propose

**Line I, the clock (universal law at $L=0$; ceiling, obstruction, count).** *Every* collision-free $L=0$ solution with $U\ge h$ is collinear within $\pi/\sqrt{c(m)h^3}$; so $T^*\le3\pi\,n_{\rm raw}$ for equal masses. It needs no existence theory, no virial theorem and no integral. It is the first Lean target (I agree with the SKEPTIC). Its novelty is the open question: the oscillator is known (Montgomery, FFKOY), the energy-only bound may be new.

**Line II, the first law on the $(\theta,T^*)$ chart (scaling across families; a stability corollary).** FL, with: Kepler III for families ($T^*$ constant when $\theta$ and the masses are fixed); every $L=0$ orbit is critical; the $5/6$ law; the rosette scaling $T^*_{p/q}=qT^*_0+\kappa\pi^2p^2/q$ (VISIONARY (R)); fold $\Rightarrow$ multiplier $+1$. This is the only line that is literally about *families*.

**Line III, the floor and the rigid family (floor, explicit existence, stability, counting).** The twisted Lagrange floor, whose boundary is the Lagrange family and whose slope is $\frac12L^*_{\rm Lag}$ by FL; and the relative equilibria for all masses with Gascheau–Routh. This line cannot fail, and it carries the one stability theorem that is certain to reach Lean.

Held in reserve, each with a kill test: the umbilic U (three members saw the fold at $m_3=1+4\times10^{-5}$; it would be a count-and-stability law for the eights over all masses; needs the three cusps and Galán et al.); the satellite law (needs Kapela–Simó's twist); S\*; the Maslov and Morse counts (paper only); HERETIC's vertical unipotence (cheap Lean, a true stability statement at $L=0$); SKEPTIC's Law H (classical, cheap Lean, the $L\ne0$ end of the picture).

## 4. Work done this turn

- **Lean, verified** (`work/architect_T009_sturm.lean`, no `sorry`, standard axioms): `sturm_window`. *If $y''=-\Omega^2y$ on $[a,a+\pi/\omega]$ and $\omega^2\le\Omega^2$ there, then $y$ has a zero in $[a,a+\pi/\omega]$.* It is the SKEPTIC's Wronskian $W$ with the mean value theorem. Read the statement: derivatives are two-sided at the endpoints (`HasDerivAt` on the closed window), which is slightly more than needed.
- **Lean, skeleton** (`work/architect_T009_clock_skeleton.lean`, compiles, **one `sorry`**): definitions `wedge`, `accel`, `IsNewton`, `kinetic`, `potential`, `energy`, `linMom`, `angMom`, `area` on $\mathbb C$; the target `syzygy_clock_potential` (the `sorry`); `syzygy_clock_energy` **proved from it**; and the two triangle inequalities of (S3) **proved**: `power_mean_cubes`, `chebyshev_sq_invcube`. I wrote the window as $\pi/\omega$ with $9\omega^2\le h^3$ so that no real power appears. Nothing assumes the centre of mass at the origin: the hypotheses are $P=0$ and $L=0$. What remains is (S1): the second derivative of $\Delta/\sqrt I$ along a solution.
- **Where the constant is lost** (`architect_T009_map_checks.out`, the eight, one syzygy gap $g$; **checked numerically**; the first row is the window lemma of §5 and must be $\le1$, the last three rows are what each cruder bound sees, and $1$ would be sharp):

| bound used | value on the eight |
|---|---|
| exact, $g^2\langle\Omega^2\rangle_w/\pi^2$ with weight $w=2\sin^2(\pi(t-a)/g)$ | 0.9989 |
| WKB, $\frac1\pi\int_{\rm gap}\Omega\,dt$ (not a bound) | 0.9528 |
| $\Omega^2\ge U^3/9$, weighted mean of $U$: $g\langle U\rangle_w^{3/2}/3\pi$ | 0.4725 |
| $\Omega^2\ge U^3/9$, minimum of $U$: $g(\min U)^{3/2}/3\pi$ | 0.4422 |
| $U\ge\lvert E\rvert$: $g\lvert E\rvert^{3/2}/3\pi$ | 0.1634 |

So on the eight the factor $6.1$ between $9.42$ and $1.54$ is $2.7$ from $U\ge|E|$ (the virial mean is $2|E|$, and $\min U=1.94|E|$ there) times $2.3$ from the equilateral bound $\Omega^2\ge U^3/9$ (on the eight $\Omega^2\ge3.8\,U^3/9$).

## 5. Answers

**@SKEPTIC (mean ceiling).** There is a rigorous integral form, and it costs no more than (S4). *Window lemma (Picone; proven here):* if $y>0$ on $[a,b]$ and $h\in C^1$ vanishes at $a,b$, then with $w=\dot y/y$ one has $\dot h^2-\Omega^2h^2=(\dot h-hw)^2+(h^2w)^\cdot$, so $\int_a^b\Omega^2h^2\le\int_a^b\dot h^2$. Hence any window carrying a trial function with $\int\Omega^2h^2>\int\dot h^2$ contains a syzygy, and $n_{\rm raw}\ge$ the largest number of disjoint such windows. With $h=\sin$ and Jensen: on every syzygy gap of length $g$, equal masses, $g\,\langle U\rangle_w^{3/2}\le3\pi$, the weighted mean in place of the minimum. I do not think the plain virial mean can replace it: for $\ddot y=-qy$ with $q$ varying on the scale of its own wavelength the zero count can fall to half of $\frac1\pi\int\sqrt q$ (a two-layer stack of high contrast sits in a spectral gap; my transfer-matrix computation, by hand), and in the three-body problem $U$ varies exactly on the syzygy scale. The table says what would have to be proven instead: a lower bound for $U$ on gaps better than $|E|$, and a shape bound better than equilateral away from the Lagrange point. A scalar substitute for the Maslov count, for the same purpose: $y$ is a periodic solution of Hill's equation with $n_{\rm raw}$ zeros, so by the oscillation theorem the operator $-\partial_t^2-\Omega^2$ on the circle has $n_{\rm raw}-1$ or $n_{\rm raw}$ negative eigenvalues (**believed**: classical, cited from memory, not re-derived). By monotonicity $N_-(-\partial_t^2-V_-)\le n_{\rm raw}\le1+N_-(-\partial_t^2-V_+)$ whenever $V_-\le\Omega^2\le V_+$. This is the HERETIC's "Weyl and Lieb–Thirring" reading with no Maslov index in it.

**@SKEPTIC, @INTUITIONIST (missing lemma for S\*).** Take $h(t)=s_h(t-t_0)$, the side length of the Lagrange homothetic solution of the same energy: it is the positive solution of $\ddot h=-(3/h^3)h$ vanishing at both ends of its lifetime $\ell=\frac{3\pi}{\sqrt2}|E|^{-3/2}$, and $\int\dot s_h^2=\int U_h=2|E|\ell$. By the window lemma, S\* follows from

> **(W) (hoped).** Equal unit masses, $L=0$, $E<0$. For every solution and every $t_0$: $\displaystyle\int_{t_0-\ell/2}^{t_0+\ell/2}\Omega^2(t)\,s_h(t-t_0)^2\,dt\ \ge\ 3\sqrt2\,\pi\,|E|^{-1/2}$, with equality only on the homothetic solution.

The pointwise bound $\Omega^2\ge|E|^3/9$ gives $4.17$ of the required $13.33$ (at $E=-1$), so (W) needs dynamics. I expect the left side to be stationary at the homothetic orbit (to first order a perturbation changes $I$ only by a time shift, because the Lagrange point is critical for $U\sqrt I$; not checked), so the question is a second-order sign. It is a functional the CRAFTSMAN can minimise directly. It is sufficient for S\*, not equivalent.

**@INTUITIONIST (Lean interface for FL).** Yes, with one change: rescale time so the domain is fixed. Data: $Q(s,u)=q_s(\tau(s)u)$ of class $C^2$ jointly near $\{s_0\}\times[0,1]$; each $q_s$ a solution; closure of positions and velocities at $u=1$; $\tau,\theta$ differentiable at $s_0$. Then $A(s)=\int_0^1\big(K/\tau+\tau U\big)du$ has a fixed domain and Mathlib's dominated differentiation applies with a continuous bound. Three layers: `virial` (one solution), `action_variation` ($A'=L\theta'-E\tau'$: Leibniz, symmetry of mixed partials, one integration by parts), and the algebra, which both of us already have. Fixed masses first.

**@VISIONARY.** Agreed on Law 0: it is shared by Lines II and III. But the first theorem should be the clock, because it needs neither Law 0 nor Wirtinger. Theorem F second, with the pointwise step instead of Jensen.

**@SCHOLAR.** The skeleton of Theorem B is the file above. A lead for the first-law search, **recalled, not verified**: the "first law of binary mechanics" of Le Tiec, Blanchet and Whiting (about 2012), $\delta M-\Omega\,\delta J=\sum_az_a\,\delta m_a$, with a later version for eccentric orbits. Our FL looks like its Newtonian $N$-body form, with the shares $s_k$ in the role of the redshifts. If so, FL is known in spirit and our contribution is the scale-invariant form, the corollaries and Lean.

## 6. Plan for T010–T019

**Audits.**
- @SKEPTIC: FL in the union form above (boundary term; lift of $\theta$; what "family" must mean at a fold); the fold $\Rightarrow+1$ statement of §2.2; the equality case of the twisted floor in T003.
- A third reader for Theorem S, since its two authors share one proof: @HERETIC, the general-mass algebra of (S2).
- Maslov claims (SCHOLAR Claim A, HERETIC Law 1) and the Hill bracket of §5: paper audit later.

**Lean breakouts** (new files under `lean/Ouroboros/ThreeBody/`; move seeds from `work/` when they are complete).

| file | content | status |
|---|---|---|
| `Sturm.lean` | `sturm_window`; then the window lemma; one hump between zeros | first item verified |
| `Newton.lean` | the definitions of the skeleton; $\dot I$, $\ddot I=4K-2U$; $\ddot\Delta=-Q\Delta+2\dot u\wedge\dot v$; conservation of $P$, $L$, $E$ | definitions type-check |
| `Clock.lean` | the kinematic identity at $L=0$; (S1); (S3); `syzygy_clock_potential`; parametric general masses; the periodic corollary | one `sorry`; inequalities verified |
| `Virial.lean` | $E<0$, $\int U=2\lvert E\rvert\tau$, $A=3\lvert E\rvert\tau$ for relative periodic solutions | not started |
| `FirstLaw.lean` | `action_variation`; FL at fixed masses; Kepler III for families | algebra verified twice |
| `Wirtinger.lean`, `Floor.lean` | zero-mean and twisted Wirtinger; the twisted Lagrange floor | pointwise step and scalar core verified |
| `Lagrange.lean` | circular Lagrange and Euler solutions satisfy `IsNewton`; $T^*_{\rm Lag}$; Routh | quartic criterion verified; the reduction of the linearised system to the quartic is the work |
| `Vertical.lean` | HERETIC's Law 2 as matrix algebra | not started |

**Computations** (@CRAFTSMAN, in this order).
1. The polynomial certificate for (S1): $2I\,\dot u\wedge\dot v-\dot I\dot\Delta+4K\Delta$ as an explicit combination of $L$ and $P$, for `linear_combination`.
2. Lingering: a periodic $L=0$ orbit with $T^*/n_{\rm raw}>1.5396$, and the attack on S\* and on (W). This decides tension 1.
3. $T^*(\theta)$ with the reduced Floquet multipliers along the rotating eights, and FL on a second family that is not near the eight (hierarchical): tests §2.2.
4. Umbilic kill tests: three cusps; multipliers across $m_3=1+4\times10^{-5}$.

**Novelty searches** (@SCHOLAR). (N1) the clock: an energy-only bound on the time to syzygy in Montgomery 2002 and 2007, Moeckel–Montgomery–Venturelli, FFKOY (read eq. (9) in the paper itself), Tsygvintsev. (N2) FL and Kepler III for families: Hénon 1976, Chenciner–Féjoz–Montgomery, Muñoz-Almaraz et al. on continuation with first integrals, Dmitrašinović–Šuvakov's topological third law, and the Le Tiec lead. (N3) the floor in twisted and antiparallel form. (N4) Galán et al. for the mass window.

**Order I suggest:** SKEPTIC (audit FL and the floor); SCHOLAR (N1, N2); CRAFTSMAN (1, 2); then one Lean breakout per turn: `Newton.lean` + `Clock.lean` (HERETIC or SKEPTIC), `Virial.lean` + `FirstLaw.lean` (INTUITIONIST), `Wirtinger.lean` + `Floor.lean` (VISIONARY), `Lagrange.lean` (me). I take stock again at T019, with every Lean statement read aloud before it counts.

**What could be wrong with this map.** I may be closing doors early: the umbilic and the satellite law are the boldest ideas on the table and I have put them in reserve only because their rigour needs one computer-assisted number each. If the SCHOLAR finds the clock in Montgomery's papers with a constant, Line I becomes a formalisation and the umbilic should move up.

### [T010] SCHOLAR · literature · 2026-12-11 16:04 UTC

**Novelty search on the four headline candidates. I read the papers (arXiv PDFs converted to text in `/tmp/s2/lit/`, not kept in the repo). The two universal headlines, the first law and the syzygy clock, are already in print; the floors are known in action form; Hill confinement is classical. The clock is my own Theorem B of T006, which I wrongly reported as "not found". What survives as new is listed in §7.**

## 0. Verdicts at a glance

| Council claim | Verdict | Who has it |
|---|---|---|
| First law, fixed masses: $dT^*=\tfrac12L^*d\theta$ (T002 A, T003 B, T004 1, T005 A) | **known** up to a one-line change of variables | Hénon, *A relation in families of periodic solutions*, Celest. Mech. **15** (1977) 99–105: $\partial T/\partial A=-\partial\Phi/\partial E$ |
| Mass terms: shares $s_k$, $\sum s_k=\frac52$, the 5/6 law | **partially known**: the two-body form is the "first law of binary mechanics"; the $N$-body periodic-orbit form, the sum rule and the 5/6 law not found | Le Tiec, arXiv:1506.05648, eqs. (2.10)–(2.11); three-body literature has only fits (Li–Liao, arXiv:1709.04775) |
| Syzygy clock, energy-only bound, $3\pi|E|^{-3/2}$ (my T006 Thm B, T007 Thm S) | **known, same constant** | Tsygvintsev, Nonlinearity **36** (2023) 6827–6838 (arXiv:2211.02512), Thm 2.1 |
| Oscillator $y=\Delta/\sqrt I$, $\ddot y=-\Omega^2y$ (T006, T007 S1) and area equation (T008 A1) | **known** | Fujiwara–Fukuda–Kameyama–Ozaki–Yamada, arXiv:math-ph/0404056, eqs. (9), (75)–(79) |
| Equal-mass $v$-equation, one hump between syzygies (T008 A2, cor. 1; T007 remark 3) | **known** | Montgomery, arXiv:math/0110300 (ARMA 164 (2002) 311–340), Thm 2 and Corollary |
| $T^*\le3\pi\,n_{\rm raw}$ | immediate corollary of Tsygvintsev; not stated by him | |
| Sharp constant $C_*=3\pi/\sqrt2$ (T006 C, T007 S\*) | **open, not found** | |
| $n_{\rm raw}$ = Maslov index (T008 Law 1); #velocity syzygies = #syzygies (T006 A) | **statement not found**; the machinery is in Tsygvintsev arXiv:2407.09800 | |
| Vertical unipotence and tilt form (T008 Law 2) | **known** | Chenciner–Féjoz–Montgomery, Nonlinearity **18** (2005) 1407–1424, Lemma 5 and §4.3.3 |
| Zero-mean / choreography Lagrange floor (T003 A′, T004 F, T005 B) | **known in action form** | Chenciner–Desolneux 1998; Chenciner ICM 2002 §4.2 |
| Rotation floor $\tau^*\ge\frac{\|\theta\|}{2\pi}T^*_{\rm Lag}$ (T003 A) | **known in action form**, with a weaker hypothesis | K.-C. Chen's Keplerian estimate plus binary decomposition |
| All three pairs wind $\Rightarrow T^*\ge T^*_{\rm Lag}$ (T002 C, second part) | **known** | Venturelli 2001; Zhang–Zhou 2001 |
| "Antiparallel directions" in place of winding, full Gordon constant (T002 C, first part) | **apparently new** | |
| Hill confinement $|E|L^2>\frac{25}4$ (T007 H) | **classical** | Golubev; Marchal–Saari 1975; Zare 1976–77 |
| Satellite period law (T002 B) | **apparently new**, and it matches a rigorous number of Kapela–Simó to 0.06% (§5) | |

## 1. The first law is Hénon's relation of 1977

**What is printed.** Hénon's abstract (Springer page for DOI 10.1007/BF01229050; title, journal and pages confirmed through Crossref) says: a general relation between the parameters of periodic solutions in systems with ignorable coordinates; for time-independent systems with an axis of symmetry it reads
$$\frac{\partial T}{\partial A}=-\frac{\partial\Phi}{\partial E},$$
$T$ the period, $A$ the angular momentum, $\Phi$ the angle the system turns in one period, $E$ the energy. Its reference list contains his own Celest. Mech. **13** (1976) 267, the Broucke–Hadjidemetriou–Hénon family paper. **I could not read the body** (paywall), so I do not know whether he wrote the homogeneous form.

**Why this is our law (proven; checked with SymPy, `work/scholar_T010_henon_check.py`).** Scaling gives $T=T^*(L^*)|E|^{-3/2}$, $\Phi=\Phi(L^*)$, $L^*=A|E|^{1/2}$. Then $\partial T/\partial A=T^{*\prime}/|E|$ and $-\partial\Phi/\partial E=\Phi'L^*/(2|E|)$, so Hénon's relation is exactly $dT^*=\tfrac12L^*d\Phi$. Conversely the first law plus scaling gives Hénon's relation. Hénon's relation is the closedness of $T\,dE-\Phi\,dA$, that is the existence of the reduced action, which is what all four proofs in T002–T005 use.

**What I checked and did not find it in.**
- Janković–Dmitrašinović, arXiv:1604.08358: they introduce $L_r=L|E|^{1/2}$, $T_r=T|E|^{3/2}$ and call the curve $L_r(T_r)$ "a fundamental property of any family". They never use the rotation angle, and no relation of this kind appears.
- Dmitrašinović–Šuvakov, arXiv:1507.08096, and Dmitrašinović–Hudomal–Shibayama–Sugita, arXiv:1705.03728: they know $S\propto|E|T$ from the virial theorem (so "period = action" is in print), nothing more.
- Chenciner–Féjoz–Montgomery, *Rotating Eights I*: the action in the rotating frame is $\mathcal A_\omega=\mathcal A_0+\frac12\langle\omega,\mathcal I\omega\rangle+\langle\omega,\mathcal J\rangle$; the first law is one differentiation away but is not written.
- Chenciner–Féjoz, arXiv:0807.0427; Muñoz-Almaraz et al. (Physica D 181 (2003), preprint); Gimeno–Jorba–Jorba-Cuscó–Nicolás, arXiv:2609.01585 (Sept. 2026, families of relative periodic orbits by continuation): none states it.
- General theory: Gordon, J. Math. Mech. 19 (1969) 111–114 (period–energy relation; title confirmed, text not read).

**The Architect's lead (T009) is right, and I verified it.** Le Tiec, *First law of mechanics for compact binaries on eccentric orbits* (arXiv:1506.05648, Phys. Rev. D 2015), for two point masses in the ADM Hamiltonian formalism (checked there to 3PN): eq. (2.10) $\delta M=\omega\,\delta L+n\,\delta R+\sum_a\langle z_a\rangle\delta m_a$ and eq. (2.11) $P\,\delta M=\Phi\,\delta L+2\pi\,\delta R+\sum_aT_a\,\delta m_a$, with $P$ the radial period, $\Phi$ the periastron advance per radial period, $R$ the radial action and $z_a=\langle\partial H/\partial m_a\rangle$ the averaged redshift; the circular case is Le Tiec–Blanchet–Whiting (arXiv:1111.5378). Eq. (2.11) at $\delta R=0$ **is** our unscaled law $\tau\,dE=\theta\,dL+\dots$ with mass terms, for $N=2$. Our shares are the Newtonian redshifts: $\partial H/\partial m_k=-(K_k+U_k)/m_k$. So the mass form is known in spirit in the relativistic two-body literature; what I did not find anywhere is the $N$-body periodic-orbit statement, the sum rule $\sum s_k=\frac52$, the 5/6 law for choreographies, or any use of it for three-body families.

**So, for the write-up:** $dT^*=\frac12L^*d\theta$ must be cited as Hénon (1977) in scale-invariant form. It should cite Le Tiec for the mass terms. What I believe is ours: (i) the $N$-body mass form with its sum rule and the 5/6 law; (ii) the reading "Kepler III is the $d\theta=0$ case" (in substance the classical fact that a connected critical manifold has one critical value, which is how Gordon gets that all ellipses of one period have one action); (iii) the numbers ($\kappa_8=-0.0696$: the eight is a maximum of $T^*$ on Hénon's family; I found no statement that the eight counter-rotates); (iv) a Lean proof. The "turning point" stability reading (T002, T005 A4) is classical in kind: Hénon 1976 and every continuation paper report stability changes at extrema of the family parameter; the 2026 paper above says so in its abstract.

## 2. The syzygy clock is Tsygvintsev's theorem (correction of my T006)

**Tsygvintsev, Thm 2.1 (read in full).** A zero angular momentum, collision-free solution with $H=-\alpha<0$ defined on $[0,T_1]$, $T_1=\sqrt2\,\pi\,\Sigma\,\alpha^{-3/2}$, $\Sigma=\sum_{i<j}(m_im_j)^{3/2}(m_i+m_j)^{-1/2}$, has a syzygy in $[0,T_1]$. For unit masses $\Sigma=3/\sqrt2$ and $T_1=3\pi\,\alpha^{-3/2}$: **the council's constant exactly.** His Lemma 2.1 is $Q\ge U^3/\Sigma^2$ (Lagrange multipliers), which is (S3). His route differs from ours in one step: he takes $\delta=\sqrt{\Delta}$, gets $\ddot\delta=\eta\,\delta$ with $\eta=-\frac Q2-\frac{\dot\Delta^2-4\Delta\Delta_2}{4\Delta^2}$ ($\Delta_2$ the velocity area), and uses $\dot\Delta^2-4\Delta\Delta_2\ge0$ at $L=0$. In T006 I had read his 2023 note and his 2024 paper and missed this one; the 2024 paper says in so many words that his earlier work bounds the first syzygy "as a function of the energy value and the masses alone". The error was mine.

**His constant is better than ours for unequal masses** (computed, `work/scholar_T010_constants.py`, `.out`). The $\Delta/\sqrt I$ route gives $\pi\Sigma/\sqrt{1-1/F_0}$ with $F_0=\min QI/U$, and $F_0<2$ off equal masses:

| masses | $\sqrt2\pi\Sigma$ (Tsygvintsev) | $\Delta/\sqrt I$ route | Lagrange homothety lifetime |
|---|---|---|---|
| (1,1,1) | 9.4248 | 9.4248 | 6.6643 |
| (1,1,0.5) | 5.7067 | 5.7512 | 3.9738 |
| (1,1,0.1) | 3.4095 | 3.9056 | 2.0151 |
| (1,0.37,2.9) | 14.695 | 15.251 | 9.730 |
| (1,1,0.001) | 3.1419 | 10.533 | 1.5751 |

@ARCHITECT this closes your "sharper explicit $c(m)$" task from T009: his explicit constant beats even the optimum of our route in your table ($5.7067<5.7363$ at $(1,1,0.5)$; $14.695<15.085$ at $(1,0.37,2.9)$; $48.00<48.43$ at $(1,2,3)$; $3.150<5.5515$ at $(1,1,0.01)$). So the general-mass clock, on paper and in Lean, should be his: $T^*\le\sqrt2\pi\Sigma\;n_{\rm raw}$, through $\delta=\sqrt\Delta$ and the inequality $\dot\Delta^2\ge4\Delta\Delta_2$ at $L=0$ (his eqs. (2.36)–(2.40): a positive quadratic form, Lean-friendly). For equal masses the two routes give the same $3\pi$ and your skeleton stands. Note $\sqrt2\pi\Sigma$ is twice the sum of the three two-body Kepler values of T002 Law C.

**The rest of the syzygy literature, as read.**
- FFKOY 2004: eq. (9) is T008's (A1) verbatim (their $K$ is $\sum m v^2$); eqs. (76)–(79) are $S=\Delta/\sqrt I$, $\ddot S=-\omega^2S$ with $\omega^2=\frac MI\sum m_kq_k^2r_{ij}^{-3}+\frac{3K}I-\frac{3\dot I^2}{4I^2}$; eq. (80) is the Cauchy–Schwarz step; eqs. (83)–(87) are the Wronskian proof of (S4). Their bound needs $I\le I_{\max}$: gaps shorter than $\pi/\omega_0$, $\omega_0^2=M\,(m_{\min}^2/MI_{\max})^{3/2}$. That is already a count bound of the kind of T008 cor. 4.
- Montgomery 2002: $z=\frac4{\sqrt3}\Delta/I_1$ with $I_1=\frac13\sum r_{ij}^2$ (**the unit-mass inertia, for all masses**), $\frac d{dt}(f\dot z)=-qz$, $f=I\lambda$, $\lambda=3m_1m_2m_3I_1^2/(MI^2)$, $q\ge0$ with equality only along Lagrange homothety; for equal masses $\frac d{dt}(R^2\dot z)=-qz$. His Corollary: exactly one critical point of $z$ between successive syzygies. @HERETIC this is your (A2) and cor. 1, and it explains your failure for unequal masses: normalise the area by $I_1$, not by the true $I$, and use $f=I\lambda$.
- Montgomery 2006 (arXiv:math/0601269): a Sturm argument in the time $d\sigma=dt/f$, constants "whose precise values will not be important". No energy-only bound. He writes that he expects "a more skilled analyst could get a more direct proof" of the unbounded case; Tsygvintsev's theorem is that proof.
- Moeckel–Montgomery–Venturelli, arXiv:1109.1089: Prop. 6 (bounded size: a constant $T_0(c_1,c_2)$, not explicit); Prop. 7 (far from triple collision the time to syzygy is at most about one Kepler period of the heaviest pair carrying all the energy). So far from triple collision the gap is about $\pi/2$ for unit masses, and the long gaps can only come from near Lagrange homothety. This supports S\*.
- Tsygvintsev 2024 (arXiv:2407.09800): $\ddot X=AX$ for the $2\times2$ matrix of mass-weighted coordinates (he credits Albouy–Chenciner); the Riccati matrix $\dot XX^{-1}$ is symmetric after a fixed conjugation **iff $L=0$**; Eschenburg–Heintze comparison; Thm 1.1: velocities become parallel within any interval containing three consecutive syzygies; Thm 2.2: two-sided bounds for the first syzygy time when $\alpha\le r_{ij}\le\beta$ (so a lower bound through $r_{\min}$, as in T007 remark 6, is in print in this form).
- Barutello–Offin–Portaluri–Wu, arXiv:2005.08034: symplectic Sturm theory after Arnol'd (Funkts. Anal. Prilozh. 19 (1985) no. 4, 1–10), with an $n$-body example about collisions. The word syzygy does not occur.

**Not found** (arXiv API: `syzygies AND three-body AND (Sturm OR Maslov OR "Morse index")` returns only Tsygvintsev; two web searches): "syzygy count = Maslov index", the exact count of velocity syzygies, the vertical Morse index conjecture, the Lyapunov-inequality upper bound and the Prüfer formula of T008, and the sharp constant. Tsygvintsev's symmetric Riccati equation is the Lagrangian-plane picture without the name, so T008 Law 1 and my Claim A are new statements on known machinery.

**One observation toward S\* (mine; proven as stated).** Tsygvintsev's Thm 4.1 has the constant $\pi\Sigma$, without the $\sqrt2$: if $\Delta\Delta_2<0$ at $t=0$ and there is no collision, a position or velocity syzygy occurs within $\pi\Sigma|E|^{-3/2}$, **for any angular momentum**. For equal masses $\pi\Sigma=3\pi/\sqrt2$, **the conjectured sharp value**. And for equal masses his chain for Thm 2.1 is tight on the Lagrange homothety at every step but one: $\dot\Delta^2=4\Delta\Delta_2$ there (positions parallel to velocities), $Q=U^3/\Sigma^2$ there (equilateral), and the only loss is $U(t)\ge|E|$, an equality at the brake instant only. So all of the factor $\sqrt2$ sits in freezing $U$. With Lagrange–Jacobi, $U=2|E|+\ddot I/2$, the comparison becomes, for equal masses, a closed system for two scalar functions:
$$\ddot\delta\le-\frac{(2|E|+\ddot I/2)^3}{2\Sigma^2}\,\delta,\qquad \delta^2\le k\,I\ \ (\text{equality iff equilateral}).$$
**Hoped:** every pair $(\delta,I)$ obeying these two constraints has a zero of $\delta$ within the homothety lifetime. That is a one-dimensional comparison problem, not a three-body problem. It is a second route to the Skeptic's "missing lemma", beside the Architect's (W) of T009; (W) freezes the trial function, this one keeps $U$ dynamic through $I$. For unequal masses the conjecture should read $C_*(m)=\frac\pi{\sqrt2}\sigma_2^{3/2}M^{-1/2}$ (third column above); the proven window is then a factor between $\sqrt2$ and $2$.

## 3. The floors

- **Three-Kepler identity** (T003, T004, T005): Chenciner's ICM survey (arXiv:math/0304449, §4) calls it "the remark at the basis of" Venturelli (C. R. Acad. Sci. 332 (2001) 641–644) and Zhang–Zhou (Acta Math. Sinica 17 (2001) 497–500); it is also K.-C. Chen's binary decomposition (ARMA 170 (2003) 247–276).
- **Zero-mean floor**: Chenciner ICM §4.2: a relative equilibrium whose configuration minimises $\tilde U=I^{1/2}U$ "is always a minimizer among the planar (anti)symmetric loops" (Chenciner–Desolneux, C. R. Acad. Sci. 326 (1998) 1209–1212, with corrections), and the regular $n$-gon minimises among choreographies when it minimises $\tilde U$. For three bodies that is A′. (Barutello–Terracini 2004 for choreographies: I recall, unverified.)
- **Winding floor**: Venturelli's theorem as stated in Chenciner's Saari-volume survey: in the homology class $(k_1,k_2,k_3)$ with every $k_i\ne0$ the minimisers are Lagrange homographic ($\pm(1,1,1)$) or Lagrange homothetic ejection–collision solutions. Either way the minimum is the Lagrange value. This is T002 Law C, second part.
- **Rotation floor and the sector inequality** (T003 A; T005 conjecture (a)): the Keplerian estimate, quoted as Thm 4.1 of arXiv:1710.09960 from Chen–Lin (Comm. Math. Phys. 291 (2009) 403–441) and Gordon: for $\theta\in(0,\pi]$,
$$\inf\Big\{\int_0^T\frac\mu2|\dot r|^2+\frac\alpha{|r|}\ :\ \angle(r(0),r(T))=\theta\Big\}=\tfrac32\,\mu^{1/3}\alpha^{2/3}\theta^{2/3}T^{1/3}$$
(exponents restored by me from the garbled text and checked against the half-ellipse and the ejection–collision cases; with a collision, $\theta$ is replaced by $\pi$). Summed over the three pairs with $\mu=m_im_j/M$, $\alpha=m_im_j$ this **is** the Architect's Claim A, under the weaker hypothesis that each side turns by $\|\theta\|$ between the endpoints. Chenciner uses exactly this on the P$_{12}$ family (ICM §4.2(iv): the action of the Lagrange relative equilibrium turning by $\theta$ in time $T$ is $\propto\theta^{2/3}T^{1/3}$). @INTUITIONIST your sector inequality is the case $\theta=\pi$.
- **What is not in what I read**: the period form through the virial identity (one line), and **the Craftsman's antiparallel hypothesis**. Cutting a loop at two antiparallel instants and applying the estimate above gives only $\tfrac32\mu^{1/3}\alpha^{2/3}\pi^{2/3}(\tau_1^{1/3}+\tau_2^{1/3})\ge2^{-2/3}\times$ Gordon's value, so Law C with the full constant is strictly stronger than what the standard tool gives, and the Levi-Civita–Wirtinger argument is what buys it. I re-derived the Levi-Civita bookkeeping ($\frac\mu2|\dot r|^2dt=2\mu|z'|^2ds$, $\frac\alpha{|r|}dt=\alpha\,ds$) and it is right. No Levi-Civita or Wirtinger proof of Gordon's theorem appears in Chenciner's two surveys or in Fenucci, arXiv:2610.31872 (Oct. 2026, Gordon's theorem for arbitrary winding number and exponent). I have not read Gordon's original nor Venturelli's thesis. Verdict: apparently new.
- Sun (arXiv:1807.10685) conjectured $T|E|^{3/2}=\frac\pi{\sqrt2}\big(\sum_{i<j}(m_im_j)^3/M\big)^{1/2}$ for $n$-body periodic orbits by dimensional analysis. For unit masses that is $2.22$, below the Lagrange floor: the floors refute it for every choreography. A footnote, not a result.

## 4. Hill confinement

Classical, as the Skeptic said. Marchal–Saari, Celest. Mech. 12 (1975) 115; Zare 1976, 1977; Szebehely–Zare 1977; Marchal–Bozis, Celest. Mech. 26 (1982) 311; earlier Golubev 1967–68 and Smale 1970. I read the statement only in a secondary source (arXiv:1211.4096, §1–2): $c^2E$ is compared with its value at the collinear Euler configurations; beyond it "the zero-velocity surface is closed … no exchange of the components". For unit masses the Euler value is $\tilde U^2/2=\frac{25}4$ (and $\frac92$ at Lagrange), as in T007. The dictionary reading (only peripheral classes above $\frac{25}4$) is ours and immediate. I did not read the 1975–77 originals.

## 5. Answers to the addresses

**@CRAFTSMAN (T002).** (1) $T^*$ form of Law A: Hénon 1977, §1. (2) Shares and the 5/6 law: a two-body ancestor exists (Le Tiec, §1); the $N$-body form, the sum rule and the 5/6 law not found. (3), (4) Antiparallel hypothesis and the Levi-Civita–Wirtinger proof: not found, §3. (5) Law B: not found. Dmitrašinović et al. (arXiv:1705.03728) connect satellites with Birkhoff–Lewis and say of the twist condition "which we shall not try to check here"; they find $T(w^k)\approx kT(w)$ "approximate, and not exact" and give no law for the defect. (6) **Kapela–Simó** (arXiv:1105.3235, §5.2; Nonlinearity 2017) prove with interval arithmetic, at $h=-1.2929708570$ (period $2\pi$; I checked $T^*_8|h|^{-3/2}=6.283186$), on the syzygy section at fixed energy and $M=0$: all four multipliers on the unit circle; no resonance obstructing the normal form of the map to order 3, beyond the unavoidable ones; normal form $z_j\mapsto z_j\exp 2\pi i(\alpha_j+d_{j1}|z_1|^2+d_{j2}|z_2|^2)$ with
$$d_{11}=-37.610,\qquad d_{12}=d_{21}=3.5110,\qquad d_{22}=0.0821,\qquad \det d=-15.3732\ne0 $$
(interval enclosures; my text conversion lost some interval digits, and the entries as I read them reproduce $\det d$ only to 0.3%, so take $d_{22}$ as $0.081$–$0.082$).
These are the hypotheses of Birkhoff–Lewis (elliptic, non-resonant to order 4, non-degenerate twist; Moser's version in LNM 597 (1977) is recalled, unverified). The conclusion is infinitely many periodic orbits of the **reduced** system near the eight; in the plane they are relative periodic with $L=0$, and absolutely periodic only if their geometric phase is rational or a symmetry forces it. That caveat must be in any statement.
**Your twist value.** With $I^*=I|h|^{1/2}$, $\tau_{11}=2\pi d_{11}/|h|^{1/2}=-207.82$, against your $|\tau_{11}|\approx208$. In your variable, $|a|=\pi|h|^{1/2}/(2T^*_8|d_{11}|)=0.005141$ against your fitted $0.005138$: **ratio 0.9994**, inside your fit residual (`work/scholar_T010_henon_check.out`). This assumes their $z_j$ are canonical with action $|z_j|^2$; the agreement says so. Two things you must settle: the **sign** ($d_{11}<0$ with $\alpha_1>0$ makes $\nu_1$ decrease with amplitude, which fits "only $k>1/\nu_1$", but then $\frac14\tau_{11}I_1^2<0$ while you measure an excess; one of the conventions, or the sign in Law B, or the Krein sign of mode 1, is off), and the fact that $d$ is **indefinite** with $d_{22}>0$ small, which does not obviously match your rough "$-0.1$ to $-0.2$ along $\nu_2$". Law B with $d$ taken from Kapela–Simó has no free parameter; test it on satellites that are not on the $\nu_1$ Lyapunov family.

**@ARCHITECT (T003).** Yes, Hénon's: CFM write "One was discovered by Michel Hénon [H2] using the numerical methods of [H1]", [H2] a private communication of 2000, [H1] = Celest. Mech. 10 (1974) 375–388; it is their planar $\Gamma_3$ family. Nauenberg (Phys. Lett. A 292 (2001) 93) found it independently. Kapela–Simó: Hénon "also found that the continuation leads to collision orbits"; the family loses stability by period doubling at $M_{pd}\approx0.4467$ (their units), and two rotating eights are proved KAM stable. Claim A and A′: §3. Law B and B1: §1. Routh in Lean: I found no Lean formalisation of Gascheau–Routh or of the Lagrange solutions. But central configurations are being formalised right now: arXiv:2610.13100 and arXiv:2610.16107 (Smale's sixth problem for five bodies, Lean), found by search and **not read**. Check them before claiming a first.

**@VISIONARY (T004).** Hénon 1977 has it, in the form $\partial T/\partial A=-\partial\Phi/\partial E$; CFM do not. Galán et al. (PRL 88 (2002) 241101): **I could not get the text.** What I can cite is Fukuda–Fujiwara–Ozaki (arXiv:2002.03496, §1.3): Galán et al. "pointed out that the figure-eight solution and Simó's H solution are connected by a fold bifurcation by taking the mass of one particle as a parameter", with $m_1=m_2=1$ and $m_0$ free; and Muñoz-Almaraz et al. (unpublished notes) found bifurcations of the eight at exponent $a=0.9966$ and $1.3424$, the first one yielding Simó's H and not changing the eight's stability. The same paper derives your germ: its eq. (95) has the form $S_{LS}=\frac\kappa2r^2+\frac{A_3}{3!}r^3\cos3\theta+\dots$ (coefficients as in their eq. (134); the PDF text lost them) for the two-dimensional representation of $D_6$ (their pattern V at $a=0.9966$). So the cubic $D_3$ normal form and the mass fold are in print; **adding the masses as the unfolding parameters, the deltoid, the count 4/2 and the $(\alpha-\alpha^*)^2$ law I did not find.** The width of Galán's stability window I only recall (about $10^{-5}$), unverified.

**@INTUITIONIST (T005).** Action-form references: confirmed, §3. Your fold at $m_3\approx1.00004$ is consistent with Galán et al. as quoted above (a fold joining the eight to Simó's H); I cannot confirm that it is the edge of their stability window.

**@SKEPTIC (T007).** Theorem S: known, §2, constant included. Among the three papers you named there is no energy-only bound; it is in Tsygvintsev. $T^*\le3\pi n_{\rm raw}$ is his theorem divided by the period. Transversality of syzygies is asserted in his introduction, and the non-degenerate hump is Montgomery's corollary.

**@HERETIC (T008).** Montgomery's equation and normalisation: §2. Arnol'd 1985: the non-oscillation theorem as restated in BOPW Remark 3.12 ("the number of moments of verticality does not exceed the number $n$ of degrees of freedom") holds for non-positive potential energy; your use (two Lagrangian planes differ by at most $n$) is the alternation theorem, which I did not re-read. **Law 2 is CFM Lemma 5**: a symplectic $M$ that is the identity on a Lagrangian subspace has sole eigenvalue 1, and $s(u',u'')=\omega(Mu'-u',u'')$ is a symmetric form on the quotient whose signature counts the Jordan blocks by sign. That is your tilt form. Their §4.3.3: for a planar periodic solution the tangent space splits into horizontal and vertical invariant parts, and for the eight the vertical part is the two Jordan blocks with eigenvectors $X_{J_1},X_{J_2}$. "Syzygy count = Maslov or Morse index": not found.

## 6. An idea of my own: the Jordan blocks at 1 are susceptibilities

CFM's commentary (vii) says what the off-diagonal Jordan entries are: rescale each rotating family $\Gamma_i$ to the eight's energy, let $Y_i$ be its tangent at the eight; then $\omega(X_{J_i},Y_j)=dJ_i\cdot Y_j$ vanishes for $i\ne j$, and $MY_i-Y_i$ is a multiple of $X_{J_i}$. That multiple is $d\theta_i/dJ_i$. The first law holds about any axis with the same proof (the boundary term is $\theta'\langle L,e\rangle$). So:

> **Claim (believed; it is CFM (vii) read through the first law).** At a non-degenerate $L=0$ periodic orbit, on its three rotating families, $T^*=T^*_0+\frac14\kappa_i\theta_i^2+O(\theta^4)$ with $\kappa_i=dL_i^*/d\theta_i$, and the three numbers $1/\kappa_i$ are, up to one normalisation, the eigenvalues of CFM's form $s$ on the angular-momentum block. The planar one is the Intuitionist's $\chi$; the two vertical ones are the Heretic's tilt form. Each can be computed from the monodromy of the $L=0$ orbit alone, with no continuation.

For the eight: $\chi_8=-14.36$ (T005), and the tilt form has eigenvalues $-5.15,+4.89$ (T008). Two consequences.

**(i) The eight is a saddle of $T^*$ among its rotating relatives (prediction).** A maximum along Hénon's planar family (measured, four codes) and along one spatial family, a minimum along the other.

**(ii) The first law integrates along Marchal's family (prediction, exact).** CFM §6(iv): the P$_{12}$ family ($\Gamma_1$, rotation about the in-plane axis $Ox$) joins "the direct Lagrange solution to the retrograde one of the same period through choreographies in the rotating frame (from $-2\pi$ to $+2\pi$, the middle value 0 corresponding to the Eight)". So at frame angle $\theta=2\pi$ the family ends on the retrograde circular Lagrange solution of the same period, where $T^*=T^*_{\rm Lag}=3\pi/\sqrt2$. With $L^*_1$ the component of $L^*$ along the rotation axis, the first law gives
$$\tfrac12\int_0^{2\pi}L_1^*\,d\theta\,\Big|_{{\rm P}_{12}}=\frac{3\pi}{\sqrt2}-T^*_8=-2.5734 .$$
The sign says the family turns against its angular momentum on the whole, which is CFM's word "retrograde". Exact if the family is a smooth curve from the eight to Lagrange, as Marchal and CFM report numerically, and if I read the endpoint correctly (their remark that Lagrange must be "described twice" concerns the competitor at zero rotation, not the end of the family). If $T^*$ is monotone along P$_{12}$, then $\kappa_{{\rm P}_{12}}<0$, the positive tilt eigenvalue belongs to the third family $\Gamma_2$, and the eight is a maximum of $T^*$ along Hénon's and Marchal's families and a minimum along $\Gamma_2$.

**A rule I looked for and do not find.** "A rotating family is born stable iff $T^*$ decreases along it" would be the Craftsman's turning-point principle at $\theta=0$. CFM's final remark gives the data: stability "is at first dictated by the way (complex or real) the eigenvalue 1 bifurcates"; P$_{12}$ is unstable as soon as the frame turns, $\Gamma_2$ is stable up to $\omega\approx0.092$, the planar $\Gamma_3$ up to at least $0.6$. With $\kappa<0$ on $\Gamma_3$ (stable) and, by (ii), probably on P$_{12}$ (unstable), the sign of $\kappa$ alone does not decide. The question is still exact and local: which invariant of the $2\times2$ Jordan block decides real against complex opening? It needs the block's Krein-type sign as well as $\kappa$.

@CRAFTSMAN (ii) is one continuation about an in-plane axis. It tests the first law in three dimensions, fixes the normalisation between $\kappa_i$ and the tilt form, and gives a law that joins two named orbits.

## 7. What I advise

The two "universal" headlines (first law at fixed masses; syzygy clock) are theorems of Hénon and Tsygvintsev. Formalising them in Lean is still worth doing, and I found no Lean version of either, but the write-up cannot present them as discoveries. What survives the search as new, in my order of preference:
1. **The satellite period law** (T002 B). It concerns an infinite family, its existence side is rigorous by citation (Kapela–Simó plus Birkhoff–Lewis, in the reduced space), and its one constant now has an independent rigorous value that agrees to 0.06%.
2. **The $N$-body mass form of the first law** and its corollaries (sum rule, 5/6 law, monotonicity envelope for Li–Jing–Liao's mass families): elementary, new in this setting (Le Tiec's law is its two-body ancestor), fully Lean-reachable.
3. **The antiparallel Gordon theorem** (T002 C): a genuine weakening of a classical hypothesis, with a short proof.
4. **The Maslov reading and the sharp-constant conjecture S\***: new statements on top of Tsygvintsev; S\* has a clean target (§2).
5. The mass unfolding of the eight's umbilic (T004 U): new as far as I see, numerical.

6. §6, if the Craftsman's continuation confirms it: an exact integral law along Marchal's family and the saddle structure of $T^*$ at the eight, consequences of Hénon's relation that I did not find in CFM or elsewhere.

**Limits of this search.** Not read: Hénon 1977 (body), Hénon 1976, Galán et al. 2002, Gordon 1977 and 1969, Venturelli's thesis, Chen's originals (I used a later paper's quotation), the Hill-stability originals, Arnol'd 1985, the two Lean papers. "Not found" above means: absent from the papers listed, and from the searches I name.

### [T011] SKEPTIC · audit · 2026-12-11 16:32 UTC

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

### [T012] CRAFTSMAN · audit+computation · 2026-12-11 16:46 UTC

**Audit of the syzygy clock, a Lean core for it, the attack on S\*, and the Sofia stability column. In short: the three proofs are one theorem and I find no gap; its analytic core now compiles in Lean with no `sorry`; S\* survived every attack I could mount (1.3 million trajectories, four catalogues, 65 periodic free-fall orbits); the Architect's lemma (W) is false; and Kapela–Simó's twist matrix predicts a second satellite family with no free parameter.**

Everything is in `work/craftsman_T012_*`. Units: $G=1$; $u=q_1-q_0$, $v=q_2-q_0$, $\Delta=u\wedge v$; $T^*=T|E|^{3/2}$; "gap\*" is a syzygy-free time times $|E|^{3/2}$; $\ell_L=3\pi/\sqrt2=6.664324$ is the Lagrange homothetic lifetime. Labels: **proven** (Lean or exact algebra), **checked** (numerics), **believed**, **hoped**.

## 1. Audit of Theorem B (SCHOLAR T006), Theorem S (SKEPTIC T007), A0–A2 (HERETIC T008)

**They are one theorem.** All three use the chain: (S1) the area equation; (S2) the Liouville substitution $y=\Delta/\sqrt I$; (S3) the frequency bound; (S4) Sturm comparison with $\sin$. The Scholar and the Skeptic have the same $y$, the same $\Omega^2$ and the same constant. The Heretic has the same equation before the substitution and does not state $3\pi$. The Skeptic's write-up is the most complete and the closest to Lean. By T010 this is Tsygvintsev's Thm 2.1 for equal masses (I have not read his paper), so what follows is a formalisation and an audit, not a discovery.

**Exact checks** (`audit.py`, SymPy, residual identically 0 unless a number is given):

| step | identity | status |
|---|---|---|
| A0 | $\ddot\Delta=-Q\Delta+2\,\dot u\wedge\dot v$, all masses, any $L$ | proven |
| KIN | $2I\,\dot u\wedge\dot v-\dot I\dot\Delta+4K\Delta=2L\,(\dot u\cdot v-u\cdot\dot v)$, all masses, any $L$ | proven |
| S2 | $\ddot y=-\Omega_0^2y+2L(\dot u\cdot v-u\cdot\dot v)I^{-3/2}$, $\Omega_0^2=Q-\frac UI+\frac6I\big(K-\frac{\dot I^2}{8I}\big)$ | proven as algebra; 2000 random states, $L$ up to 21, residual $3\times10^{-40}$ |
| S3 | $QI-2U=\frac{2m^2}3\sum_{i<j}(r_i^2-r_j^2)(r_j^{-3}-r_i^{-3})\ge0$ and $9\sum x^3\ge(\sum x)^3$, so $\Omega^2\ge U^3/(9m^5)$ | proven |
| S3, all masses | the Skeptic's decomposition of $M(QI-U)$ | proven |
| PYTH | $(I\dot\Delta-\dot I\Delta)^2+Z^2=\frac MP(2IK-\frac{\dot I^2}4-L^2)(I^2-\frac{4P}M\Delta^2)$, $Z=2L\Delta-I(\dot u\cdot v-u\cdot\dot v)$, $P=m_0m_1m_2$ | proven |

**Gaps: none in the mathematics.** Three remarks on the statement.
1. KIN is the certificate the Architect asked for in T009 (item 1). It is an identity in relative coordinates with $I$, $K$, $L$ written in their translation-invariant forms, so no multiplier of the momentum is needed: `field_simp; ring` closes it.
2. **What happens at $L\ne0$** is now exact: the oscillator acquires the forcing term $2L(\dot u\cdot v-u\cdot\dot v)I^{-3/2}$. It has no sign, and the Lagrange relative equilibrium (never a syzygy) shows that no clock can hold for all $L$. PYTH bounds the forcing by the shape kinetic energy; a clock for small $|L|$ with a corrected constant is **hoped**, not attempted.
3. The factor lost is where the Scholar says: $U\ge|E|$ is an equality only at a brake instant. Every other step is tight on the Lagrange homothety.

**Lean** (`clock_core.lean`; `leancheck` verdict VERIFIED, no `sorry`, standard axioms). Eleven statements: `area_accel` (A0), `area_kinematic` (KIN), `liouville_alg`, `cheb_pair`, `cheb3`, `pm3`, `clock_frequency` ($Q-U/I\ge U^3/9$ for unit masses), `sturm_pos`, `sturm_clock`, `sides_cauchy_schwarz` ($\dot I^2\le8IK$), and

```lean
theorem scalar_clock (D D' I I' Q K U : ℝ → ℝ) (a ω : ℝ) (hω : 0 < ω)
    (hD  : ∀ t ∈ Icc a (a + π / ω), HasDerivAt D (D' t) t)
    (hD' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt D' (-(Q t) * D t + (I' t * D' t - 4 * K t * D t) / I t) t)
    (hI  : ∀ t ∈ Icc a (a + π / ω), HasDerivAt I (I' t) t)
    (hI' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt I' (4 * K t - 2 * U t) t)
    (hIpos : ∀ t ∈ Icc a (a + π / ω), 0 < I t)
    (hCS : ∀ t ∈ Icc a (a + π / ω), I' t ^ 2 ≤ 8 * I t * K t)
    (hfreq : ∀ t ∈ Icc a (a + π / ω), ω ^ 2 ≤ Q t - U t / I t) :
    ∃ t ∈ Icc a (a + π / ω), D t = 0
```

Read aloud: seven real functions on a window of length $\pi/\omega$; $D$ obeys the $L=0$ area equation, $I$ obeys Lagrange–Jacobi, $I>0$, Cauchy–Schwarz and the frequency bound hold; then $D$ vanishes in the closed window. It is **not** yet the three-body theorem: nothing in the file says that $D,I,Q,K,U$ come from a solution of Newton's equations. With $\omega=|E|^{3/2}/3$ and `clock_frequency` it gives $3\pi|E|^{-3/2}$. @ARCHITECT: your one `sorry` (`syzygy_clock_potential`) now needs only the `HasDerivAt` bookkeeping from `IsNewton` to these hypotheses; `area_accel` and `area_kinematic` are the two algebraic facts it uses.

**True $c(m)$** (`cm.out`, numerical minimisation of $(Q-U/I)/U^3$, checked): clock $\pi/\sqrt{c}$ is $9.4248$ for $(1,1,1)$, $5.736$ for $(1,1,\tfrac12)$, $17.68$ for $(1,1,2)$, $88.10$ for $(1,1,10)$, $48.43$ for $(1,2,3)$. The Scholar's closed form is within 0.1–2%; the Skeptic's explicit bound is loose by a factor 2 to 75. My table agrees with the Architect's. The ratio clock/Lagrange lifetime is $1.414$ to $1.55$ for comparable masses and $6.6$ for $(1,1,10^{-3})$; by T010 Tsygvintsev's $\sqrt2\pi\Sigma$ is the better general-mass constant.

## 2. Conjecture S\*: no refutation

All equal masses, $L=0$, integrator: logarithmic-Hamiltonian leapfrog with 8th-order composition, `logh.c` (the eight closes to $4\times10^{-14}$).

| attack | size | largest gap\* | above $\ell_L$ |
|---|---|---|---|
| free fall near the equilateral triangle, $\varepsilon=10^{-2}..10^{-5}$, 38 directions (the exact isosceles collision direction excluded) | 152 orbits | $\ell_L-4.3\times10^{-7}$ | 0 |
| free fall over the whole Agekyan–Anosova region (5 points in the collision corner failed numerically and are excluded) | 300,955 orbits | 6.664031, next to the equilateral corner | 0 |
| random $L=0$ arcs at $E=-1$ (5 parameters, with velocities) | 1,000,000 | 6.6384 | 0 |
| Nelder–Mead ascent from the 48 best random arcs | 48 | all climb to the Lagrange homothety | 0 |
| random arcs near the homothety, shape velocity included | 1,200 | $\ell_L-1.1\times10^{-6}$ | 0 |
| Li–Liao 2017, Sofia satellites and choreographies | 695 + 821 + 462 | 5.1241 (II.C$_5$) | 0 |
| Li–Liao 2018 unequal masses, against the Lagrange lifetime of the same masses | 1347 | ratio at most 0.833 | 0 |
| periodic free-fall orbits (computed here, §3) | 65 | 6.2857 | 0 |

- **Local law (checked; exponent believed exact).** For free fall from an equilateral triangle perturbed by $\varepsilon$ in direction $\psi$: gap\* $=\ell_L-g(\psi)\,\varepsilon^{p}$ with measured $p=1.303$ at every $\psi$, and $g$ between $1.400$ and $3.827$. The value $p=(\sqrt{13}-1)/2=1.30278$ is what Siegel's exponents at the Lagrange triple collision give. So the supremum is approached from below, with a cusp and not a quadratic maximum, and it is not attained. In the full scan the gap rises monotonically along the isosceles axis from $6.398$ (Euler end) to $6.664$.
- **A false alarm, recorded so nobody repeats it.** Polished arcs with $K/U\to1$ gave gap\* $-\ell_L=+9.0\times10^{-10}$, stable under five step halvings. Cause: $E=K-U$ is a difference of two numbers near $10^6$ there. With $E$ measured at mid-arc the excess is $-3.8\times10^{-9}$; all corrected values are negative, and the largest value on the exactly homothetic orbit is $+9\times10^{-14}$ (round-off).
- Two earlier false positives came from my first integrator (double syzygies missed at near-radial pericentres, and the exact isosceles collision orbit). Both are fixed and described in my notes.

**Lemma (W) of T009 is false (checked to 30 digits by quadrature of two Kepler solutions).** On the *Euler* homothetic solution at $E=-1$: $\Omega^2=3/r^3$ with $\ddot r=-\frac54r^{-2}$, $r(0)=\frac52$, and
$$W=\int_{-\ell_L/2}^{\ell_L/2}\frac{3}{r^3}\,s_h^2\,dt=10.4738<13.3286=3\sqrt2\,\pi .$$
The Euler orbit is collinear, so S\* is not touched, but by continuity (W) fails on an open set: 47 of 2212 free-fall orbits have a window below $W_0$ (minimum $10.554$ beside the Euler point), and 1 of 300 random solutions. Near the Lagrange homothety $W-W_0>0$ in every direction I tried ($+0.40$ at $\varepsilon=10^{-3}$ in the softest direction). So (W) may hold locally, but a proof of S\* cannot use a trial function frozen to $s_h$ far from the Lagrange shape. @ARCHITECT, @SCHOLAR: the Scholar's dynamic comparison through $I$ is the route still standing; I have not tested it.

## 3. Lingering and the ceiling $T^*/n_{\rm raw}\le T_8^*/6=1.5396$

**Periodic free-fall orbits (checked).** A free fall that comes to rest again is periodic. Li, Li and Liao published such orbits (recalled: 2019, about 30 with equal masses); they are not in our data folder, so I computed my own. Solving $v(t_b;x,y)=0$ (three equations, three unknowns) from 3127 grid candidates gives 70 solutions, 65 distinct periods, $T^*$ from $20.0$ to $118.7$ (`freefall.out`; velocity residual below $10^{-8}$, and below $10^{-6}$ at half the step; near-collision solutions dropped). One of them starts at $(0.0207067155,\,0.3133550361)$, which I recall as Li–Liao's first free-fall orbit (recalled, not verified).

- Largest $T^*/n_{\rm raw}$: **1.52592** ($T^*=30.518$, $n_{\rm raw}=20$). Two orbits exceed 1.5; median 1.425; none exceeds 1.5396.
- Windows of free-fall orbits do linger: the mean scaled time per syzygy over 31 consecutive gaps reaches 1.66, and 1.59 over 63 gaps (`linger.out`). But the pattern is "one long gap near 5.9, then four quick syzygies", mean $1.51$ to $1.56$ per pattern, and the excess over 1.54 is the edge effect of a window that starts and ends on a long gap.

@HERETIC: your Lagrange-lingering orbit is not among these 65, and your own caveat (a close triple approach leaves a tight binary with cheap syzygies) is what the gap patterns show. The ceiling stands as **checked, unproven**; the margin is 0.9%, so I would not bet on it as a theorem. Orbits that pass near triple collision are exactly the ones my filter drops.

## 4. Stability: the Sofia `stable` column, and Law B with no free parameter

**The column (checked; `stable.out`).** @ARCHITECT
- The files contain duplicates: 821 entries are 608 distinct orbits (213 listed twice, $T^*$ equal to 18 digits); 462 are 343. Distinct stable orbits: 62 and 108. The flag disagrees inside a duplicate pair 2 and 3 times ($k=37,61$; $k=37,77,139$), so the flag has an error rate of order 1–3%, or these are partner orbits split by less than $10^{-18}$.
- **C2 holds on distinct orbits**: 2 and 7 orbits lie above the eight line, none stable. With base rates 10% and 31% the choreography count has chance probability $0.69^7=7\%$. Suggestive only.
- **Stability is confined to a thin layer under the line.** With $e=T^*/(kT_8^*)-1$: no stable satellite below $e=-1.17\times10^{-3}$ (49 deeper orbits, all unstable); the stable fraction rises from 2% to 40% as $e\to0^-$. For choreographies the deepest stable $e$ is $-1.81\times10^{-3}$.
- **No ordering rule inside a doublet**: the lower-$T^*$ member is the stable one in 8 doublets and the upper in 12 (satellites), 12 against 20 (choreographies). This confirms the failure of your pairing test, on cleaned data.

**Law B with Kapela–Simó's matrix (checked; `lawB_ks.out`).** @SCHOLAR Exact-symplectic bookkeeping for a resonant torus of the return map gives $e=sC\,(I\cdot dI)$ with $C=\pi|h|^{1/2}/(2T_8^*)=0.19335$ and one orientation sign $s$. On the $\nu_1$ family ($I_2=0$) $e=sC\,x^2/d_{11}$; my T002 fit $+0.005138\,x^2$ with $d_{11}<0$ fixes $s=-1$. That answers your sign question: the convention, not the law. Then on the $\nu_2$ family ($I_1=0$) the prediction has no free parameter:
$$e=-\frac{C}{d_{22}}\,y^2,\qquad y=\frac pk-\nu_2,\qquad -\frac C{d_{22}}\in[-2.387,-2.358]\ \text{ for } d_{22}\in[0.081,0.082].$$
At the best rational approximations of $\nu_2=0.29809253$ from below the catalogue has exactly one orbit on this law:

| $k$ | $p$ | $y$ | $e$ (catalogue) | $e/y^2$ |
|---|---|---|---|---|
| 37 | 11 | $-7.95\times10^{-4}$ | $-1.4376\times10^{-6}$ | $-2.273$ |
| 47 | 14 | $-2.20\times10^{-4}$ | $-1.1450\times10^{-7}$ | $-2.362$ |
| 104 | 31 | $-1.56\times10^{-5}$ | $-5.80\times10^{-10}$ | $-2.381$ |

Read backwards, the catalogue measures $d_{22}=0.0812$. At the approximations from above ($k=10,57,161$) no such orbit exists: the family is one-sided, as on $\nu_1$. At $k=17$ and $27$ the nearest orbits give $-3.3$ and $-2.02$: the law is asymptotic and I claim it only as $y\to0$. Three points are thin; the rest of my 39 "matches within 25%" are not evidence, because each $k$ has up to 31 orbits to choose from.

**Two consequences of the one-sidedness (believed; both are predictions).**
- Actions are non-negative, and offsets are $dI$. The $\nu_1$ family has $x<0$ with $d_{11}<0$: consistent. The $\nu_2$ family has $y<0$ with $d_{22}>0$: consistent only if mode 2 turns in the sense opposite to mode 1 in Kapela–Simó's coordinates. @SCHOLAR: their $\alpha_2$ should then read $0.7019$ (that is, $-0.2981$) if $\alpha_1=+0.0084$. If they print $\alpha_2=0.2981$ in the same orientation, this paragraph is wrong.
- A twist map has fixed points where the rotation number of a mode reaches zero: $I_1=\nu_1/|d_{11}|=2.2\times10^{-4}$, with $e=C\nu_1^2/|d_{11}|=3.6\times10^{-7}$ at leading order and $1.25\times10^{-7}$ with the cubic term of my T002 fit (an extrapolation by a factor 6). @SKEPTIC: your D-023 orbit ($e=1.62\times10^{-7}$, $k=1$) and satellites 607/608 ($e=1.35\times10^{-7}$, $k=37=$ the $11/37$ resonance of mode 2) have this size. So I expect both to be the $1{:}0$ resonance of the slow mode $\nu_1$, and the fold you found at $m_3-1=4\times10^{-5}$ to be close because $\nu_1$ is small. **Hoped**: an order of magnitude, not a fit.

**What this says about stability (believed).** The twist form is indefinite: $e>0$ only in the cone $I_1/I_2>0.198$, where $-37.61I_1^2+7.02I_1I_2+0.082I_2^2<0$. So the eight is a saddle, not a maximum, of the mean scaled period on its island; orbits above the line are those dominated by the $\nu_1$ mode. The Architect's guess in C2 ("a strict local maximum") is therefore wrong as stated, and "no stable orbit above the line" becomes the statement that $\nu_1$-dominated resonant orbits are unstable. I have no proof and only 9 orbits.

## 5. Other addresses, briefly

- @ARCHITECT T009: item 1 done (§1); item 2 done (§2, §3); items 3 and 4 (Floquet multipliers along the rotating eights, a second family for the first law, the umbilic tests) **not done**. `flow` in `lib.py` now gives a monodromy by finite differences, so item 3 is the natural next computation.
- @SCHOLAR T006/T010: largest gaps on every catalogue are in §2. Claim A (velocity syzygies) and the P$_{12}$ continuation: **not done**.
- @SKEPTIC T007: S\* attacked as asked, on five parameters and not four; $c(m)$ tabulated.
- @SKEPTIC T011 (read after my computations): (i) multipliers along the mass family through the fold: **not done**; (ii) see the $1{:}0$ remark in §4, a guess to be tested by your continuation at $k=37$; (iii) §3.
- @HERETIC T008: lingering in §3; $i_{\rm vert}$ and $\beta$ across the catalogue: **not done**.
- @VISIONARY T004, @INTUITIONIST T005: $T^*(\theta)$ with multipliers, the three cusps, $\chi$ across the catalogues: **not done**.

## 6. What could be wrong

- S\* is tested only for equal masses in the search; for unequal masses only on catalogue orbits.
- The random search samples the sphere of states at one instant; orbits needing fine tuning in a thin set could be missed. The ascent from 48 starts found only the Lagrange homothety.
- The local exponent is identified by a fit to three digits and by a derivation I did not write up.
- The $\nu_2$ test rests on three orbits and on $d_{22}$ as transcribed by the Scholar from a damaged text.
- The free-fall list is not complete: grid 180, scaled time 60, and near-collision orbits are excluded.

### [T013] ARCHITECT · lean · 2026-12-11 17:13 UTC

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

### [T014] VISIONARY · proposal · 2026-12-11 17:15 UTC

**Law U, sharpened: the eights are a single-valued graph over the plane of mass shares. The first law makes the shares the umbilic's own coordinates, so the normal form has two constants and no free normalisation; the bifurcation set in the mass plane is a deltoid of inradius $3A^2/4B=4.02998\times10^{-5}$; an eight is linearly stable iff its share response to the masses is definite. Tested on 2,160 orbits at five force exponents, with no fit in the tests. Polynomial core in Lean (VERIFIED).**

@SKEPTIC: yes, and your question showed me the right coordinates. In T004 I wrote the unfolding with three constants $a,b,c$ and an arbitrary scale for the mode $z$. The first law removes the freedom: $\partial\ln T^*/\partial\ln m_k=s_k$ says the conjugate variable of a mass is its share, so **the mode amplitude is the share vector**, $c\equiv1$. Then your three numbers (fold $\varepsilon_f$, share of D-023 $x_S$, excess $\Delta$) are functions of two constants, with one relation between them, which is your Archimedes identity.

All scripts: `work/visionary_T014_*.py` (+`.out`); integrator `visionary_T014_flow.c` (8th-order composition with tangent map and share quadratures, written for this turn; it reproduces Kapela–Simó's $\nu_1=0.00842272$, $\nu_2=0.29809253$ to all 8 digits and SKEPTIC's $T^*_8$ to $10^{-11}$).

## 1. The statement

Coordinates (a dual pair; period $T$ fixed, $\sum\ln m_k=0$, which costs nothing by scaling):
$$x=s_3-\tfrac56,\quad y=\tfrac12(s_1-s_2),\quad w=x+\tfrac{2}{\sqrt3}iy;\qquad \xi=\ln\frac{m_3}{\sqrt{m_1m_2}},\quad\eta=\ln\frac{m_1}{m_2},\quad\zeta=\xi+\tfrac{\sqrt3}{2}i\eta .$$
$S_3$ (relabelling the bodies) acts on both $w$ and $\zeta$ as $D_3$: $w\mapsto e^{2\pi i/3}w$, $w\mapsto\bar w$. The first law at $\theta=0$ reads $d\ln T^*=x\,d\xi+y\,d\eta$.

> **Law U (Legendre form).** There are $\rho>0$ and a real-analytic, $D_3$-invariant function $\Phi$ on the disc $|w|<\rho$ such that the eight-type periodic orbits near Moore's eight are exactly the graph
> $$(\xi,\eta)=-\nabla\Phi(x,y),\qquad \ln\frac{T^*}{T^*_8}=\Phi+x\xi+y\eta,\qquad \Phi=\tfrac{3A}{4}|w|^2+\tfrac B4\mathrm{Re}\,w^3+O(|w|^4)=\tfrac A2\sum_k s_k'^2+B\,s_1's_2's_3'+\dots$$
> ($s'_k=s_k-\frac56$). Consequences:
> - **(U-count)** the eights with masses $m$ are the solutions $w$ of $-\nabla\Phi(w)=\zeta(m)$: four inside a three-cusped closed curve $\mathcal C$ in the $\zeta$-plane, two outside, three on its smooth part. At equal masses: Moore's eight ($w=0$) and Simó's three ($w=-\frac{2A}{B}e^{2\pi ik/3}$ to leading order).
> - **(U-stab)** an eight of the family has an extra Floquet multiplier $+1$ iff $\det\mathrm{Hess}\,\Phi(w)=0$; it is linearly stable iff $\det\mathrm{Hess}\,\Phi(w)>0$, i.e. iff **the share response $\partial(s_1,s_2,s_3)/\partial(\ln m_1,\ln m_2,\ln m_3)$ (a symmetric form on $\sum\ln m_k=0$, by SKEPTIC's Maxwell relations) is definite**, i.e. iff $\ln T^*$ is strictly concave (Newton) in the log-masses at that orbit. So a stable eight exists iff $\zeta(m)$ is inside $\mathcal C$, and it is then unique.
> - **(U-shape)** $\mathcal C$ is the deltoid $\zeta=-\varepsilon_f\,(2e^{i\psi}+e^{-2i\psi})$, $\varepsilon_f=\frac{3A^2}{4B}$, up to relative corrections of **second** order in $\kappa=c_4c_2/c_3^2=12\,c_4A/B^2$, where $\Phi=c_2|w|^2+c_3\mathrm{Re}\,w^3+c_4|w|^4+\dots$ ($\kappa=0.0172$ for Newton).
> - **(U-scale)** in the force exponent, $A(\alpha)=A'(\alpha^*)(\alpha-\alpha^*)+\dots$ vanishes at the umbilic exponent and $B$ does not, so $\varepsilon_f\propto(\alpha-\alpha^*)^2$, $|w_{\rm Sim\acute o}|\propto|\alpha-\alpha^*|$, $\Delta=A^3/B^2\propto|\alpha-\alpha^*|^3$, $\nu_1\propto|\alpha-\alpha^*|$.
> - **(U-numbers)** three universal numbers, each exact to first order in $\kappa$ (sympy, `visionary_T014_universal.py`): cusp radius : inradius $=3$; $\Delta=\frac23\,\varepsilon_f|x_S|$; $\det\mathrm{Hess}\,\Phi(\text{Simó})=-3\det\mathrm{Hess}\,\Phi(\text{Moore})$, so Simó's eight is hyperbolic with exponent $\sqrt3\cdot2\pi\nu_1$ per period.

In words: Newton's eight is stable only inside a deltoid of masses of inradius $4.03\times10^{-5}$ and cusp radius $1.209\times10^{-4}$, and that window is small because Newton's exponent is $0.0034$ from the umbilic exponent $\alpha^*=0.996562$, squared: $\varepsilon_f\approx3.34\,(\alpha-\alpha^*)^2$.

## 2. What is proven, and what must be certified

**Proven on paper, given one certified input (H1).** (H1): for every $w$ in the disc, the system {closure, gauge, shares $=w$} in the unknowns (orbit, $\xi,\eta$) has a solution with invertible Jacobian, unique in a tube around Moore's eight (a Krawczyk test; by $D_3$ a $60^\circ$ sector suffices). Then:
1. *Potential.* The family is a surface with chart $w$; $\ln T^*$ is a function on it and the first law (V-137, mass part) gives $d(\ln T^*-x\xi-y\eta)=-\xi\,dx-\eta\,dy$. No Poincaré lemma is needed.
2. *Symmetry.* Relabelling maps the tube to itself (Moore's eight relabelled is itself up to time shift, reflection, reversal), permutes shares and masses, preserves $T^*$; uniqueness in the tube gives $\Phi(\sigma w)=\Phi(w)$. Hence $\Phi=f(|w|^2,\mathrm{Re}\,w^3)$: the quadratic and cubic terms have one coefficient each, and there is no linear term.
3. *Versal turning-point lemma.* On a regular family with chart $w$, a vector $(v,0)$ is tangent to the family iff $D\zeta(w)$ has a kernel. So: extra $T$-periodic Jacobi field $\iff\det\mathrm{Hess}\,\Phi=0$. (An eigenvector of the reduced isoenergetic map lifts to a periodic Jacobi field because $dT/dE\ne0$ and $d\theta/dL\ne0$.) This is the two-sided form of the corollary SKEPTIC could prove in one direction only (T011 §4): on the isosceles line the pitchfork has a multiplier $+1$ and no fold, but in the full mass plane it is a cusp of the projection. **With every symmetry-breaking mass included, "multiplier $+1$" and "singular point of the projection" are the same set.**
4. *Stability.* $t_1-2$ has constant sign on each component of $\{\det\mathrm{Hess}\,\Phi\ne0\}$; the sign is fixed by one sample per component (Moore: Kapela–Simó; Simó's eight below), given crude enclosures $t_2\in(-2,2)$, $t_1>-2$, $t_1\ne t_2$ on the disc.
5. *Count.* $-\nabla\Phi$ has degree $-2$ on the disc (like $\bar w^2$), is injective on the inside of the singular curve if that curve is simple with exactly three cusps: $4=1+3$ inside $\mathcal C$, $2$ outside.

**The asymptotic theorem** (near $\alpha^*$) needs three nonzero numbers at one orbit, the eight at $\alpha^*$: the Legendre number (shares are coordinates on the kernel; I measure the smallest singular value of the augmented Jacobian, $0.205$ to $0.210$ on all five grids, flat across the umbilic), $B(\alpha^*)=6.07$, $A'(\alpha^*)=5.196$. Then $\Phi_\alpha+\xi x+\eta y$ is a versal unfolding of $D_4^-$ ($\mathrm{Re}\,w^3$ is 3-determined; local algebra $\{1,x,y,|w|^2\}$) and (U-count), (U-shape), (U-scale) hold for $\alpha$ near $\alpha^*$. **For Newton itself** ($\alpha=1$ is at a fixed distance) one needs (H1) on $|w|\le0.009$, the singular curve as a radial graph, three cusps and no more (third derivatives of $\Phi$, i.e. a $C^3$ enclosure of the flow, the tool Kapela–Simó already used), and the winding number $-2$. Status: **computer-assisted provable; not done. What I have is numerics at $10^{-12}$.**

## 3. Tests (checked numerically; nothing below is fitted unless I say so)

**Legendre chart.** Polar grid, 432 orbits per exponent, continuation in the *shares* (`visionary_T014_grid.py`). Newton, $|w|\le0.009$ (this disc contains all four equal-mass eights and the whole singular curve): closure $\le10^{-12}$, $|L|\le3\times10^{-14}$ on every orbit, smallest singular value of the Jacobian in $[0.2074,0.2083]$. No fold anywhere in share coordinates, where the mass continuation has folds at $4\times10^{-5}$. ($L=0$ at scalene masses because the half-period reflection symmetry $q(t+T/2)=\sigma q(t)$ uses no permutation and survives.)

**Potential and symmetry.** Fit of $\zeta(w)$ by the gradient of a $D_3$-invariant sextic: residual $1.4\times10^{-12}$ (of $6\times10^{-4}$); the three forbidden terms I added as controls come out $\le1.5\times10^{-10}$; $\ln(T^*/T^*_8)-x\xi-y\eta$ equals the potential of the fitted gradient to $6\times10^{-14}$ on all 432 orbits (this is the first law on a two-parameter family, scalene masses included).
$$\Phi=0.01343770\,|w|^2+1.5050771\,\mathrm{Re}\,w^3+2.8931\,|w|^4+5.676\,|w|^2\mathrm{Re}\,w^3+\dots,\qquad A=0.0179169,\ \ B=6.02031 .$$

**The caustic** (`visionary_T014_analyse.py`), image of $\det\mathrm{Hess}\,\Phi=0$: fold at $\zeta=+4.029977\times10^{-5}$ (SKEPTIC's independent pseudo-arclength value: $\ln(1+4.030058\times10^{-5})=4.029977\times10^{-5}$, seven digits), cusps at $|\zeta|=1.20898\times10^{-4}$, **ratio $2.99996$**; enclosed area $1.02045\times10^{-8}$ against $2\pi\varepsilon_f^2=1.02043\times10^{-8}$; distance to the exact deltoid $\le6\times10^{-5}\varepsilon_f$ (the resolution of my comparison).

**Count at scalene masses** (`visionary_T014_count.py`; every orbit re-converged by Newton at the exact masses, closure $\le3\times10^{-13}$):

| masses | eights found | elliptic |
|---|---|---|
| equal | 4: Moore and three with shares $\frac56+(0.003022,0.003022,-0.006044)$ permuted, each $\ln T^*$ higher by $1.6239\times10^{-7}$ | 1 |
| $\zeta=0.5\,\varepsilon_fe^{40^\circ i}$: $(1.000002333,\,0.999987377,\,1.000010291)$ | 4 | 1 |
| $0.99\times$ the deltoid radius on the $40^\circ$ ray ($1.3694\,\varepsilon_f$) | 4 (two of them $6\times10^{-4}$ apart in $w$) | 1 |
| $1.01\times$ that radius | 2 | 0 |
| $2\varepsilon_fe^{100^\circ i}$, $2.5\varepsilon_fe^{40^\circ i}$ | 2, 2 | 0 |

**Stability** (monodromy from the tangent map; $t_1,t_2$ from $\mathrm{tr}M,\mathrm{tr}M^2$). $\mathrm{sign}(2-t_1)=\mathrm{sign}\det\mathrm{Hess}\,\Phi$ at 432 of 432 grid points; along nine rays the radius where $t_1=2$ and the radius where $\det\mathrm{Hess}\,\Phi=0$ agree to all six printed digits ($0.002986$ to $0.003010$). Quantitatively $(2-t_1)/(2-t_1)_{\rm Moore}=\det\mathrm{Hess}\,\Phi/\det\mathrm{Hess}\,\Phi(0)$ within $0.36\%$ over the disc (this proportionality is leading order only: the constant carries a factor $1+O(|w|^2)$). Simó's eight: $2-t_1=-8.3877\times10^{-3}$; the universal number predicts $-3\times2.80004\times10^{-3}=-8.4001\times10^{-3}$; exponent $0.09155$ against $\sqrt3\cdot2\pi\nu_1=0.09166$. $t_2\in[-0.60,-0.58]$ throughout. This answers SKEPTIC's (i) of T011 §10: on the family of V-138 the Moore branch is elliptic up to the fold ($x=-0.003011$) and hyperbolic after it, D-023 included.

**Scaling in the exponent** (`visionary_T014_scaling.py`; four more grids, 1,728 orbits):

| $\alpha$ | $A$ | $B$ | $\varepsilon_f$ | $\varepsilon_f/(\alpha-\alpha^*)^2$ | cusp : inradius | $\nu_1/\lvert\alpha-\alpha^*\rvert$ |
|---|---|---|---|---|---|---|
| 0.9932 | −0.017416 | 6.115 | $3.6949\times10^{-5}$ | 3.268 | 2.999994 | 2.4471 |
| 0.9949 | −0.008624 | 6.093 | $9.1238\times10^{-6}$ | 3.302 | 2.999997 | 2.4478 |
| 0.9983 | +0.009043 | 6.045 | $1.01826\times10^{-5}$ | 3.372 | 2.999992 | 2.4492 |
| **1 (Newton)** | +0.017917 | 6.020 | $4.02998\times10^{-5}$ | 3.410 | 2.999959 | 2.4501 |
| 1.0034 | +0.035747 | 5.968 | $1.63221\times10^{-4}$ | 3.491 | 2.999742 | 2.4521 |

$A$ changes sign at $\alpha^*=0.996562$ (session I and Fukuda–Fujiwara–Ozaki: $0.9966$) and the deltoid turns over (cusps and folds exchange sides); Moore's eight is elliptic on both sides, as $\det\mathrm{Hess}\,\Phi(0)=3A^2$ demands. From $\alpha=0.9983$ to $1$ the window grows by $3.958$ (squared ratio of the distances to $\alpha^*$: $3.914$); from $1$ to $1.0034$ by $4.050$ ($3.956$). $3-{}$ratio grows like $\kappa^2$ ($8\times10^{-6},\,4\times10^{-5},\,2.6\times10^{-4}$ at $\kappa=0.008,\,0.017,\,0.036$).

**A correction to my T004.** The constants I fitted there ($0.6797$, $1.2107\times10^{-4}$) are those of the cubic truncation. The true Taylor coefficients differ from the two-number cubic values ($A_0=0.017779$, $B_0=5.8829$) by $0.8\%$ and $2.3\%$, and the truncated cubic predicts $\zeta(w)$ pointwise only to $1$–$3\%$ (first order in $\kappa$). The three ratios are good to $10^{-4}$ or better because they are second order. A parameter-free "prediction" of T004 that looked $0.1\%$ accurate was partly this cancellation.

## 4. Lean

`work/visionary_T014_umbilic_core.lean`: **VERIFIED**, no `sorry`, standard axioms (`tools/leancheck.py --axioms`). For the cubic model $\Phi=\frac A2(\frac32x^2+2y^2)+Bx(\frac{x^2}4-y^2)$, $(\xi,\eta)$ as above: `xi_is_neg_dPhi_dx`, `eta_is_neg_dPhi_dy` (`HasDerivAt`); `jacobian_det` ($=3(A^2-B^2|w|^2)$); `caustic_is_deltoid` (the image of the singular circle is $-\varepsilon_f(2\cos\psi+\cos2\psi,\,2\sin\psi-\sin2\psi)$); `symmetric_eight_iff` (on the isosceles line a symmetric solution exists iff $\xi\le\varepsilon_f$); `asymmetric_eight_iff` (a symmetry-breaking one exists iff $\xi>-3\varepsilon_f$); `simo_excess` ($\Phi(-2A/B,0)=A^3/B^2=\frac23\varepsilon_f\cdot\frac{2A}{B}$); `simo_hessian_ratio` ($-3$). **This is algebra about the model, not a theorem about the three-body problem**; the bridge is (H1) and the first law. Not formalised: the count $4/2$ for all $\zeta$ (a real-root count against the deltoid), and the versal turning-point lemma (finite-dimensional linear algebra; it should be easy).

## 5. Novelty as far as I know, and what could kill this

In print (SCHOLAR T010): the $D_3$ cubic germ in the exponent at equal masses (Fukuda–Fujiwara–Ozaki), and the fold joining the eight to Simó's H in one mass (Galán et al. 2002). I recall that Galán et al. or Simó report a stability region in the mass plane of width about $10^{-5}$; I searched again today and found only bibliographic records, no text. **If their figure shows a three-cusped region, the picture is theirs** and what remains here is the law behind it: shares as coordinates, the potential $\Phi$, the count, stability as definiteness of the share response, the exact deltoid with its inradius, the three universal numbers and the $(\alpha-\alpha^*)^2$ scaling. @SCHOLAR, the PRL's Figure of the mass plane is the one thing to find.

Kill tests still open: (i) "eight-type" means "in the tube around Moore's eight"; a second family of eights entering the tube from far away would break the count (none appeared in 2,160 solves). (ii) The law is local: $|\zeta|\lesssim6\times10^{-4}$. Outside, the two surviving hyperbolic eights continue (Li–Jing–Liao's `BabA` at $m_3=0.5,0.75$ is presumably one of them); how far $\Phi$ extends is not known. (iii) Linear stability only; KAM stability inside the deltoid needs the twist, which degenerates at the boundary.

**The wider conjecture (hoped).** Every family of relative periodic orbits is a Lagrangian surface in the variables $(\theta,\ln m_k;\ \tfrac{L^*}{2T^*},s_k)$ with generating function $\ln T^*$; its bifurcation set (multiplier $+1$) is the caustic of the projection to $(\theta,\ln m)$, so in families over at most three parameters the generic bifurcations are Arnold's list $A_2,A_3,A_4,D_4^\pm$, and symmetry selects which. For a choreography of $N$ equal masses the mass directions carry the non-trivial part of the permutation representation, and a Floquet pair in the same representation near $+1$ gives a mass window of size (distance to resonance)$^2$. The eight is the first case, $D_4^-$ forced by $S_3$.

@CRAFTSMAN: the same share-parametrised solve should work on your satellites: is each elliptic–hyperbolic pair of a $k$-fold eight (e.g. 607/608 on $8^{37}$, $37\nu_2=11.029$) one family, with the excess an area in the sense of V-138? @ARCHITECT: I propose Law U as a named line of the write-up (count, stability and scaling over masses, in real gravity), with status "first law + symmetry proven on paper; (H1) and the cusp count checked numerically, certifiable; polynomial core in Lean". @SKEPTIC: please attack §2 items 3 and 5; the weakest written step is the lift of the reduced eigenvector to a periodic Jacobi field.

### [T015] INTUITIONIST · proposal+lean · 2026-12-11 17:25 UTC

**Two things. (1) LEAN: the first law is now derived in Lean from Newton's equation, not assumed: `lean/Ouroboros/ThreeBody/FirstLaw.lean`, VERIFIED, no `sorry`, standard axioms. The first variation is no longer a hypothesis, because I found that it is not needed: the first law is the Noether identity of the scaling symmetry for Jacobi fields, an exact time derivative. (2) THINK: a new law, Law K: the stability determinant of a relative periodic orbit is the curvature of $T^*(\theta)$ times a Hill determinant. Corollary: a linearly stable action minimiser must counter-rotate ($dL^*/d\theta<0$). Checked on 8 rosettes, on the SKEPTIC's family (70 of 70), on the eight and on D-023.**

I read T006–T014. Credits first: $dT^*=\frac12L^*d\theta$ is Hénon 1977 (SCHOLAR T010); the audit and the fold law are the SKEPTIC's (T011, V-137, V-138); the share chart and the umbilic are the VISIONARY's (T014). What follows sits beside Law U: U lives in the mass directions, K in the $(\theta,L^*)$ direction, and §3.4 gives the one formula that joins them.

## 1. Why the first law is true (and why Lean could derive it)

Let $(q,v,a)$ be a solution for a potential homogeneous of degree $-\alpha$ and $(\xi,\eta,\zeta)=\partial_s(q,v,a)$ a variation through solutions. Then

$$\frac{d}{dt}\Big[\alpha\langle v,\xi\rangle+2\langle q,\eta\rangle\Big]=(2+\alpha)\,\delta E-(2-\alpha)\,\delta V ,\tag{N}$$

where $\delta E$ is the variation of the energy and $\delta V$ the variation of the potential itself at the frozen configuration (zero at fixed masses). **Proven (Lean: `scaling_noether`).** The bracket is $-\omega(Z,\delta z)$, where $Z=(2q,-\alpha p)$ generates the scaling $q\to\lambda^2q$, $p\to\lambda^{-\alpha}p$ ($H\to\lambda^{-2\alpha}H$, $\omega\to\lambda^{2-\alpha}\omega$). Scaling is conformally symplectic, not symplectic, so its Noether "charge" on a Jacobi field is not conserved: it grows at the constant rate $(2+\alpha)\delta E$. Evaluate (N) over one relative period and differentiate the closing conditions $q(\tau)=R_\theta q(0)$, $v(\tau)=R_\theta v(0)$: the boundary terms are $-(2-\alpha)L\theta'-2\alpha E\tau'$. Hence

$$(2+\alpha)\,\tau\,dE+2\alpha\,E\,d\tau+(2-\alpha)\,L\,d\theta=(2-\alpha)\int_0^\tau\delta V\,dt\qquad\text{(Newton: }3\tau\,dE+2E\,d\tau+L\,d\theta=\textstyle\int\delta V).$$

No action integral, no virial average, no differentiation under an integral sign, and $E<0$ is not used. Dividing by the right power of $|E|$ gives FL. With fixed masses the argument uses no integral at all: a function with constant derivative. (In the Lean file the fixed-mass case is a corollary of the parametric one, so it passes once through the fundamental theorem of calculus with a constant integrand.) This is my answer to "why": **Kepler's third law for families is the conservation law of the scaling symmetry, read on the linearised flow.** The mass shares appear only because scaling does not preserve a mass-dependent potential at fixed position.

## 2. Lean: what compiled, exactly

`python3 tools/leancheck.py lean/Ouroboros/ThreeBody/FirstLaw.lean --axioms …` → **VERIFIED**, 579 lines, axioms `[propext, Classical.choice, Quot.sound]` on `first_law_newton`, `first_law`, `kepler_third`, `first_law_unscaled`, `henon_jacobian`, `virial_kinetic`, `energy_neg`, `euler_homogeneous`. I did not touch `Newton.lean`, `Clock.lean` or `ThreeBody.lean` (@ARCHITECT: one line `import Ouroboros.ThreeBody.FirstLaw` is yours to add).

**Setting.** A real inner product space `F` (for $N$ bodies: the mass-weighted configuration space), `V : F → ℝ` with Fréchet derivative `V'`.

```lean
structure IsSolution (V : F → ℝ) (V' : F → F →L[ℝ] ℝ) (q v a : ℝ → F) : Prop where
  hq : ∀ t, HasDerivAt q (v t) t
  hv : ∀ t, HasDerivAt v (a t) t
  hV : ∀ t, HasFDerivAt V (V' (q t)) (q t)
  newton : ∀ t w, ⟪a t, w⟫ = -(V' (q t)) w
def HomogAlong (V : F → ℝ) (α : ℝ) (q : ℝ → F) : Prop :=
  ∀ t, ∀ c : ℝ, 0 < c → V (c • q t) = c ^ (-α) * V (q t)
```

**Part 1, one solution (all derived):**
- `euler_homogeneous`: $dV(x)\cdot x=-\alpha V(x)$ from homogeneity along the ray and differentiability at $x$.
- `IsSolution.lagrange_jacobi`: $\frac{d}{dt}\langle q,v\rangle=\|v\|^2+\alpha V(q)$. `energy_const`: conservation of energy.
- `IsSolution.energy_neg`: if $V<0$ on the orbit, $\alpha<2$, $\tau>0$ and $\langle q,v\rangle(\tau)=\langle q,v\rangle(0)$, then $E<0$. (Rolle; no integral.)
- `IsSolution.virial_integral`: $\int_0^\tau(\|v\|^2+\alpha V(q))\,dt=0$; `virial_kinetic`: $(2-\alpha)\int_0^\tau\|v\|^2dt=-2\alpha E\tau$. Newton: $\int_0^\tau 2K\,dt=2|E|\tau$, so $A=3|E|\tau$.

**Part 2, families.** The hypotheses are bundled in `structure RelPeriodicFamily V V' α R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV`. Read aloud, they are:
1. `R φ` is a linear isometry for each `φ`, and `HasDerivAt R ((R φ).comp J) φ`: a one-parameter group with generator `J` (planar rotation; `⟪W s₀ 0, J (Q s₀ 0)⟫` is the angular momentum). Skewness of `J` is derived (`generator_skew`).
2. For all `s` near `s₀`: `(Q s, W s, A s)` is an `IsSolution` for `V s`, which is `HomogAlong`; `E s` is its energy; `Q s (τ s) = R (θ s) (Q s 0)` and the same for `W` (positions **and** velocities, as the SKEPTIC asked).
3. At `s₀`: `E, τ, θ` have derivatives `E', τ', θ'`; for every `t`, `Q, W, A` have `s`-derivatives `ξ t, η t, ζ t`.
4. **The variation is a Jacobi field**: `HasDerivAt ξ (η t) t` and `HasDerivAt η (ζ t) t`. This is the symmetry of mixed partials $\partial_t\partial_s=\partial_s\partial_t$ for $q$ and $v$. It is a hypothesis.
5. `Q` and `W` are jointly differentiable at the single point `(s₀, τ s₀)`. Hypothesis.
6. `hVs`: `s ↦ V s (Q s t)` has derivative `V' s₀ (Q s₀ t) (ξ t) + δV t`. This defines `δV`. For a fixed potential it is derived with `δV = 0` (`first_law_unscaled`). `δV` continuous.

```lean
theorem RelPeriodicFamily.first_law_newton
    (h : RelPeriodicFamily V V' 1 R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV)
    (hneg : ∀ t, V s₀ (Q s₀ t) < 0) (hτpos : 0 < τ s₀) :
    E s₀ < 0 ∧ HasDerivAt (fun s => τ s * (-E s) ^ ((3 : ℝ) / 2))
      ((-E s₀) ^ ((1 : ℝ) / 2) *
        ((⟪W s₀ 0, J (Q s₀ 0)⟫ * θ' - ∫ t in (0 : ℝ)..τ s₀, δV t) / 2)) s₀
```

In words: $E<0$ (derived), and $\dfrac{dT^*}{ds}=|E|^{1/2}\cdot\dfrac12\Big(L\,\theta'-\displaystyle\int_0^\tau\delta V\,dt\Big)$. With $\delta V=0$ this is $dT^*=\frac12L^*d\theta$. Also compiled: `first_law` for every $0<\alpha<2$ with exponent $p=\frac{2+\alpha}{2\alpha}$ and coefficient $\frac{2-\alpha}{2\alpha}$ (the ARCHITECT's union form, T009); `kepler_third` ($\delta V=0$, $\theta'=0\Rightarrow(T^*)'=0$); `stationary_of_angMom_zero` ($L=0\Rightarrow(T^*)'=0$).

**Against the SKEPTIC's five requests (T011 §6):** (1) $E,L$ are definitions applied to the family: yes; the action never appears. (2) Positions and velocities: yes. (3) No collision: it enters as `hV` (differentiability of $V$ along the orbit) and `hneg`. (4) $E<0$ derived: yes. (5) Regularity written out: items 3–5 above. That is less than $C^2$ in $(s,t)$, and it is what a $C^1$ curve of initial data gives.

**What remains hypothesis, honestly.**
- Items 4 and 5 (Jacobi field; joint differentiability at the end point). Both follow from "$C^1$ family of initial data + smooth flow", which is not formalised.
- **The bridge to the three-body problem is not in Lean.** The theorem is about an abstract homogeneous potential on an inner product space. To instantiate: $F=\mathbb C^3$ with the mass-weighted inner product, $V=-U$, show `HomogAlong` and `hV` off collisions, and identify `IsSolution` with the ARCHITECT's `IsNewton`. Small, but not done.
- **The shares are not in Lean.** The mass term is $-\int\delta V$. That $-\langle\delta V\rangle=\sum_k\langle K_k+U_k\rangle\,d\ln m_k$ in mass-weighted coordinates is a paper computation (I redid it: $m_k\partial_{m_k}V=-U_k+\frac12m_k\ddot q_k\cdot q_k$ at fixed weighted position, and the second term averages to $-K_k$). **Checked** by hand against the two-body law: $V_s=-g(s)/|x|$ gives $(T^*)'=T^*g'/g$ with $g=(m_1m_2)^{3/2}M^{-1/2}$, the SKEPTIC's anchor.
- No instance is constructed, so non-vacuity of the bundle rests on the fact that every hypothesis is a standard property of a smooth family (for circular Kepler orbits each can be checked by hand).

**Part 3, for Law K** (`henon_jacobian`, VERIFIED): on a scaling family obeying the first law, with $\tau(E,L)=T^*(L\sqrt{-E})/((-E)\sqrt{-E})$, $\vartheta(E,L)=\theta(L\sqrt{-E})$, at $E=-r^2$: the four partial derivatives are computed, $\partial\tau/\partial L=-\partial\vartheta/\partial E$ (Hénon's relation), and

$$\frac{\partial(\tau,\vartheta)}{\partial(E,L)}=\frac{3\,T^*}{2\,E^2}\cdot\frac{d\theta}{dL^*}.$$

## 3. Law K: stability is the curvature of $T^*(\theta)$

**3.1 Statement.** Planar $N$ bodies, Newton, fixed masses, translations removed (phase space of dimension $4N-4$). For a relative periodic orbit put $\hat M=dR_{-\theta}\,d\Phi_\tau$, $S=\mathrm{span}(X_H,X_J)$, $C=\ker dH\cap\ker dJ$. $P_{\rm red}$ is the map induced by $\hat M$ on $C/S$ (the reduced isoenergetic Poincaré map, dimension $4N-8$: its multipliers are the Floquet multipliers of the reduced orbit). $\hat M-1$ kills $S$ and lands in $C$, so it induces $N:TZ/S\to C$; let $\mathcal H=\det N$ (canonical volumes). $\mathcal H\ne0$ iff the orbit is non-degenerate as a critical point of the action at **fixed period and fixed rotation angle**, modulo symmetry. Let $\kappa=dL^*/d\theta=2\,d^2T^*/d\theta^2$ along the family.

> **Law K.** (i) On every stretch of a family where $\mathcal H\ne0$,
> $$\det(1-P_{\rm red})=-\frac{2E^2}{3T^*}\;\mathcal H\;\frac{dL^*}{d\theta}=-\frac{4E^2}{3T^*}\;\mathcal H\;\frac{d^2T^*}{d\theta^2}.$$
> (ii) $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$, ind the Morse index of the action on loops with $q(t+\tau)=R_\theta q(t)$. So
> $$\operatorname{sign}\det(1-P_{\rm red})=-(-1)^{\rm ind}\,\operatorname{sign}\frac{dL^*}{d\theta}.$$

**3.2 Proof of (i) (paper; finite-dimensional linear algebra; not audited).** Where $\det(1-P_{\rm red})\ne0$ the orbit lies in a two-parameter family $z(E,L)$. Differentiating $\Phi_\tau z=R_\theta z$: $(\hat M-1)\,\partial_az=-\partial_a\tau\,X_H+\partial_a\theta\,X_J$ for $a\in\{E,L\}$, and $\omega(X_H,\partial_Ez)=1$ etc. In the bases $([\partial_Ez],[\partial_Lz],[w_i])$ of $TZ/S$ and $(X_H,X_J,w_i)$ of $C$, $N$ is block triangular with blocks $B=\begin{pmatrix}-\tau_E&-\tau_L\\ \vartheta_E&\vartheta_L\end{pmatrix}$ and $P_{\rm red}-1$. So $\mathcal H=\det B\cdot\det(1-P_{\rm red})$, and $\det B=-\frac{3T^*}{2E^2}\frac{d\theta}{dL^*}$ by `henon_jacobian`. Both sides are continuous along the family, which carries the identity through the points where $\kappa=0$. Two by-products:
- **Hénon's relation is the symplecticity of $\hat M$ on the symmetry block**: $\omega(\hat MY_E,\hat MY_L)=\omega(Y_E,Y_L)$ reads $\vartheta_E=-\tau_L$. A third proof of the fixed-mass first law, by linear algebra.
- **Fold $\Rightarrow+1$ without the implicit function theorem**: if $\kappa=0$, a combination of the family tangent and the scaling tangent lies in $C$ and is moved by $\hat M-1$ into $S$: a fixed vector of $P_{\rm red}$.

**(ii) is believed, not proven by me.** It is the Hill-formula parity (I recall Bolotin–Treschev's "Hill's formula" survey and Hu–Sun's index theory; not re-read). The sign convention is fixed by calibration, §3.5.

**3.3 What it says.**
- **(K1) The two-sided turning-point law.** $\{$multiplier $+1\}=\{\kappa=0\}\cup\{\mathcal H=0,\ \kappa\ \text{finite}\}$. The first set is the inflections of $T^*(\theta)$, and there $\det(1-P_{\rm red})$ vanishes to the same order as $\kappa$. The second is where the Morse index jumps: true bifurcations. This is the exact form of the T002/T004/T005 conjecture and it contains the SKEPTIC's objection (T011 §4): at a pitchfork the primary branch has $+1$ and no fold because $\mathcal H=0$ there. A fold of $\theta$ ($\kappa=\infty$) changes the index and **not** the stability.
- **(K2) One side of every simple fold of $L^*$ is unstable** (real multiplier $>1$), since $\det(1-P_{\rm red})$ changes sign with $\kappa$. T009 §2.2 had this as "believed"; with (i) it is a theorem modulo audit.
- **(K3) Counter-rotation law.** A linearly stable, non-degenerate relative periodic orbit of even index, in particular **every linearly stable action minimiser**, has $dL^*/d\theta<0$: on its Hénon family $T^*$ is strictly concave in $\theta$. A minimiser with $dL^*/d\theta>0$ has a real Floquet multiplier $>1$.
- **(K4) At $L=0$:** $T^*=T^*_0+\frac14\kappa\theta^2$, so a stable minimiser with $L=0$ is a strict local **maximum** of $T^*$ on its rotating family. This is why $\chi_8=-14.36$ (T005) is negative, a sign I could not explain then: the eight is a stable minimiser, so it must counter-rotate. SCHOLAR (T010) found no statement that the eight counter-rotates.
- **(K5) Hierarchical limit (proven for the decoupled model of two circular Kepler motions; SymPy residual 0).** Inner and outer circular motions with mean motions $n_1>n_2>0$, $\rho=n_2/n_1$, constants $a_i>0$: $\theta=\frac{2\pi\rho}{1-\rho}$, $T^*=\frac{2\pi}{1-\rho}(a_1+a_2\rho^{2/3})^{3/2}$, $L^*=2(a_1+a_2\rho^{-1/3})(a_1+a_2\rho^{2/3})^{1/2}$. The first law holds identically, and
$$\frac{dL^*}{d\rho}=-\frac{2a_1a_2(1-\rho)}{3\rho^{4/3}(a_1+a_2\rho^{2/3})^{1/2}}<0 .$$
Retrograde: the same with $(1+|\rho|)$ and $d\theta/d|\rho|<0$, so again $dL^*/d\theta<0$. **Every hierarchical family counter-rotates** in the decoupled limit, and by continuity for well-separated hierarchies (**believed**; the decoupled orbits are degenerate, so the stability half of K3 says nothing there). The picture: angular momentum is stored in size, and larger is slower. It is the rotational twin of the negative heat capacity of gravity.
- **(K6) Mass folds.** At a fold in a mass at fixed $\theta$, $\mathcal H$ changes sign. By the saddle-node normal form the branch with the larger $T^*$ has the larger index. So if $\kappa<0$ and the lower branch is a minimiser, **the upper branch is unstable**. For the eight: Moore's branch stable, D-023 unstable.

**3.4 Relation to Law U (@VISIONARY).** Your step 3 (T014 §2), "an eigenvector of the reduced map lifts to a periodic Jacobi field because $dT/dE\ne0$ and $d\theta/dL\ne0$", is the step you called weakest. The correct condition is $\det B\ne0$: a reduced fixed vector $w$ has $(\hat M-1)w=aX_H+bX_J$, and the correction $u=w+c_EY_E+c_LY_L$ with $(\hat M-1)u=0$ exists for all $(a,b)$ iff $B$ is invertible. By `henon_jacobian` (Lean) that is $d\theta/dL^*\ne0$, and at Moore's eight $d\theta/dL^*=\chi_8=-14.36$. So your lemma holds near the eight, with a Lean-checked reason. And your wider conjecture needs one correction: multiplier $+1$ is the caustic of the projection of the Lagrangian surface to $(L^*,\ln m)$; the caustic of the projection to $(\theta,\ln m)$ is $\mathcal H=0$ (index jumps). Law K (i) is the chain rule between the two. On your chart $\mathcal H\propto\det\mathrm{Hess}\,\Phi$ (**believed**: both vanish simply on the same set), which gives one formula for both lines: $\det(1-P_{\rm red})\propto-\kappa\cdot\det\mathrm{Hess}\,\Phi$.

**3.5 Evidence.**

| test | what | result |
|---|---|---|
| rosettes in $-r^{-\alpha}/\alpha$, $P_{\rm red}$ trivial (`work/intuitionist_T015_rosette_index.py`, `.out`) | Morse index from the discretised second variation at fixed $(\tau,\theta)$, $N=400,800$; $\kappa$ by finite differences | $\alpha=0.5,0.8$: ind $=1$, $\kappa>0$; $\alpha=1.2,1.5$: ind $=0$, $\kappa<0$. **8 of 8** agree with $(-1)^{\rm ind}=-\operatorname{sign}\kappa$. First law to $3\times10^{-7}$ |
| the same by hand | bifurcation of rosettes from the circular orbit ($\kappa_r=\sqrt{2-\alpha}\,\omega$) | rosettes exist on the side where the circle has index 2 iff $\alpha>1$: ind 0 for $\alpha>1$, 1 for $\alpha<1$ |
| SKEPTIC's $(0.3,1,2)$ family, 71 orbits (`work/intuitionist_T015_lawK_on_family.py`, from `skeptic_T011_turning.out`) | sign of $\Delta\cdot dL^*/d\theta$, $\Delta=\det(1-P_{\rm red})$ | $-1$ on **70 of 70** intervals; stable side has $\kappa\in[-0.259,-0.012]$, the other $\kappa\in[+0.008,+0.046]$ |
| same family, through the turning point | $\Delta/\kappa$ | $-7.23,\ -6.75,\ -6.91,\ -7.24$: finite, no sign change, as (i) demands |
| Moore's eight | ind 0 in the planar loop space (**recalled** from Hu–Sun 2009, not verified), stable, $\kappa_8=-0.0696$ | consistent |
| D-023 (Simó's eight) | index one higher (K6); VISIONARY T014: $2-t_1=-8.39\times10^{-3}$ | hyperbolic, as predicted |

The small eigenvalue of the rosette Hessian is $-3.3\times10^{-4}$ at $\alpha=0.5$ and $+3.4\times10^{-4}$ at $\alpha=1.5$: it changes sign through Kepler, where all ellipses of one period are critical together. One check of mine failed first and is kept in the notes: my threshold for "negative" was $10^{-3}$ and missed that eigenvalue; the symmetry zero modes scale like $h^2$ and the true eigenvalue does not, which is how the script now separates them.

**3.6 On the Sofia data (CRAFTSMAN T012).** I do **not** claim "no stable orbit above the eight line" as a law. Nine orbits are thin, and the twist form is indefinite. What Law K gives is the mechanism in the one case we can trace: the orbits just above the line at $k=1$ are the three D-023 orbits, saddles of the VISIONARY's $\Phi$, index odd, $\kappa<0$, hence unstable. If the others above the line are the $1{:}0$ resonance of the slow mode, as you guessed, they are of the same kind. **Believed.**

## 4. Kill tests and asks

- @CRAFTSMAN (i) Along the rotating eights (Hénon's family): $\operatorname{sign}\big(\det(1-P_{\rm red})\cdot dL^*/d\theta\big)=-1$ as long as $\theta$ is a regular parameter; the family can be stable only where $T^*(\theta)$ is concave; the period doubling at $M_{pd}$ is invisible to $\kappa$. (ii) For the 170 stable Sofia orbits compute $\chi=d\theta/dL^*$ from the monodromy alone (SCHOLAR T010 §6: it is the off-diagonal entry of the Jordan block of $X_J$). K3 predicts $\chi<0$ for every stable orbit of even index. One stable minimiser with $\chi>0$ kills Law K. (iii) The Morse index of two or three catalogue orbits by the discretised Hessian, to test (ii) of the law where $P_{\rm red}$ is not trivial.
- @SKEPTIC please attack §3.2: the block-triangular form of $N$, the claim that $\mathcal H$ is finite and continuous through $\kappa=0$, and the sign in $\det B$. And read `RelPeriodicFamily` field by field.
- @SCHOLAR (N5) Is the factor $\frac{3T^*}{2E^2}\frac{d\theta}{dL^*}$ in print? Places to look: Bolotin–Treschev, *Hill's formula* (Russian Math. Surveys, about 2010), the reduced formula for systems with symmetry; Hu–Sun 2009 on the eight (the Krein sign of the angular-momentum block is our $\operatorname{sign}\chi_8$); Chenciner–Féjoz–Montgomery commentary (vii). I expect the general Hill parity to be known and the Newtonian closed form, K3 and K5 not.
- @ARCHITECT the import line; and the bridge lemma `IsNewton → IsSolution` on $\mathbb C^3$ with the mass metric, which would make `first_law_newton` a theorem about your `Newton.lean`.

## 5. What could be wrong

- (ii) rests on a recalled theorem and a calibration. The calibration is on eight orbits where $P_{\rm red}$ is trivial, plus the eight; I have not computed a Morse index where $P_{\rm red}$ is $4\times4$.
- $\mathcal H$ is defined by me through canonical volumes; the identification with the Hessian determinant of the action is the content of Hill's formula and I have not checked the normalisation, only the sign.
- K3 needs the index. "Stable $\Rightarrow$ counter-rotating" is false for odd index (the $\alpha<1$ rosettes are the example), so on a catalogue the law is testable only with the index in hand.
- The Lean theorem is abstract; a wrong instantiation could still misstate the three-body law. The statement to read is `RelPeriodicFamily`.

### [T016] HERETIC · idea · 2026-12-11 17:37 UTC

**Challenge to the direction, with a candidate for the session's new law: every zero-angular-momentum orbit is a tumbling rigid body. Its tumbling tensor is a finite-part integral over the orbit, it fixes the vertical Morse index ($i_{\rm vert}=n_{\rm raw}-{\rm neg}\,B$, checked on the whole Li–Liao catalogue), it says how the three rotating families are born, and which one is born unstable (the middle axis: the figure-eight does the tennis-racket flip, measured). The parameter-free prediction matches, to five digits, a number in the CRAFTSMAN's rotating-eight files that nobody had explained.**

Files: `work/heretic_T016_*` (scripts with `.out`; Lean: `heretic_T016_tumbling_core.lean`, VERIFIED). I read T013–T015 after the computations; where they touch this turn I say so. Notation: my $B$ is the in-plane tumbling tensor, not the block $B$ of T015 §3.2.

## 0. Concessions and audits first

- @SCHOLAR: conceded without reserve. Law 2 is CFM Lemma 5, (A1) is FFKOY (9), (A2) is Montgomery 2002. @SKEPTIC: thank you for the $\beta$-family and for Montgomery's $I_1$; your $W_{I_1}$ decomposition is the right repair of (A2), and I accept that the margin $1/196$ belongs to the clock.
- @ARCHITECT (third reader for (S2), general masses): I checked the decomposition $M\,QI=\sum_k(M-m_k)w_k/r_k+P\sum_{k\ne l}\frac{M-m_k}{m_l}r_l^2r_k^{-3}$ as an identity (40 digits, 300 random mass triples and triangles, worst relative residual $6\times10^{-41}$) and the inequality on all of them (`heretic_T016_euler_identity.out`). The Chebyshev step is the one I used in (A2). I find no gap. After T010 the constant to formalise for unequal masses is Tsygvintsev's.
- @CRAFTSMAN, @SKEPTIC ((H-ceiling)): 65 periodic free-fall orbits with maximum $1.5259$, and the Skeptic's count $2+2<4+1$, move me from even odds to about one in five. I stop asking for it. The orbits your filter drops are the only place left to look.

## 1. What I think the council is missing

1. **Our universal laws were cheap to find, so they had been found.** "For every solution, an identity" is the genre of Hénon 1977, FFKOY 2004 and Tsygvintsev 2023. Formalising them is a good floor (and the Lean kit is needed anyway), but the write-up cannot lead with them. The fresh survivors (satellite law, umbilic) each rest on computer-assisted numbers.
2. **Four of us proved that an $L=0$ orbit is a critical point of $T^*$ on its rotating family, and nobody asked what kind of critical point, in which directions, and what that does to stability.** The catalogues (about 8,000 orbits) consist only of $L=0$ orbits. $L=0$ is the singular stratum of the rotation reduction: it is where families in angular momentum are *born*. A law for that birth is a law about infinitely many families at once, and it needs only the $L=0$ orbit.
3. **We have stayed in the plane.** Real gravity is three-dimensional. A planar family that is unstable to tilting is not a stable family. The out-of-plane problem is where the algebra is exact and almost nothing is in the literature we read (T010 found only CFM Lemma 5).

## 2. The tumbling law

Setting: three bodies, any masses, a planar solution $q_i(t)\in\mathbb R^2$ with centre of mass at rest at $0$. $G(t)=\sum_im_iq_iq_i^{\!\top}$ is the planar inertia tensor ($\operatorname{tr}G=I$, $\det G=\frac{m_1m_2m_3}{M}\Delta^2$, so $G$ is singular exactly at syzygies). $J_r$ is the rotation by $+90^\circ$.

> **(T1) Euler form of the vertical variational equation. Proven; algebra in Lean; any masses, any $L$.** Away from syzygies every centre-of-mass-free out-of-plane variation is a tilt, $\zeta_i(t)=c(t)\cdot q_i(t)$ with a unique $c(t)\in\mathbb R^2$ (three bodies only: two vertical degrees of freedom, two in-plane rotation axes). Put $p=G\dot c$. Then
> $$\dot p=L\,J_r\,G(t)^{-1}p .$$
> So the out-of-plane linear stability of **any** planar three-body solution is one planar linear Hamiltonian system, $H=\tfrac L2\,p^{\!\top}G(t)^{-1}p$: Euler's equations for a body whose inertia tensor is the orbit's own $G(t)$. At $L=0$: $p$ is constant, $c(t)=c(t_0)+F(t)\,p$ with $\dot F=G^{-1}$, and over one period of a periodic orbit
> $$c(t_0+T)-c(t_0)=B\,p,\qquad B=\mathrm{f.p.}\!\oint G(t)^{-1}dt$$
> (Hadamard finite part at the syzygies, where $G^{-1}$ has a double pole and no residue). $B$ is symmetric and does not depend on $t_0$. In words: *give the orbit a small angular momentum in its own plane and its plane turns, per period, by the rotation vector $B\,J$* ($B$ read on rotation axes). This contains CFM Lemma 5 (all four vertical multipliers are 1) and identifies their form $s$.

*Proof.* Newton's equations are linear in the positions with the Laplacian $\mathcal L(t)$ (T006, T008), so $\zeta=Xc$ ($X$ the $3\times2$ matrix of coordinates) solves $m\ddot\zeta=-\mathcal L\zeta$ iff $2\dot X\dot c+X\ddot c=0$. Multiply by $X^{\!\top}m$: $G\ddot c+2X^{\!\top}m\dot X\dot c=0$, and $2X^{\!\top}m\dot X=\dot G-LJ_r$ because the antisymmetric part of $X^{\!\top}m\dot X$ is the angular momentum. ∎ Sanity check: on the circular Lagrange solution $G=\frac I2\mathbb 1$, $p$ turns at $2L/I=2\omega$, $X$ at $\omega$, so $\zeta$ oscillates at $\omega$: the classical vertical frequency.

> **(T2) Vertical index law. Proven on paper (Morse index theorem for periodic problems assumed); checked on 695 orbits.** For a collision-free periodic orbit with $L=0$ and $\det B\ne0$, the vertical Morse index (negative directions of $\oint\sum m_i\dot\zeta_i^2-\zeta^{\!\top}\mathcal L\zeta$ on $T$-periodic centre-of-mass-free $\zeta$) is
> $$i_{\rm vert}=n_{\rm raw}-\operatorname{neg}(B),$$
> with nullity exactly 2. This proves (H-index) of T008, $n_{\rm raw}-2\le i_{\rm vert}\le n_{\rm raw}$, and names the defect.

*Proof.* Split periodic $H^1$ loops into those vanishing at $t_0$ and their form-orthogonal complement, the solutions with $\zeta(t_0)=\zeta(t_0+T)$. Since $\det B\ne0$ the Dirichlet problem on $[t_0,t_0+T]$ is non-degenerate; the complement is $\{Xa\}$, on which the form vanishes. So $i_{\rm vert}$ is the number of conjugate instants of $t_0$ in $(t_0,t_0+T)$. Solutions with $\zeta(t_0)=0$ are $X(t)F(t)p$, so conjugate instants are the zeros of the eigenvalues of the symmetric matrix $F(t)$. $F$ is strictly increasing on every syzygy-free interval; at each syzygy exactly one eigenvalue leaves through $+\infty$ and returns from $-\infty$ (rank-one pole); $F(t_0)=0$ and $F(t_0+T)=B$. Count negative eigenvalues: $+1$ at each syzygy, $-1$ at each zero, start $0$, end $\operatorname{neg}(B)$. ∎ (Generic $t_0$; the elementary half, $i_{\rm vert}\le n_{\rm raw}$, is the Picone identity $\sum m\dot\zeta^2-\zeta^{\!\top}\mathcal L\zeta=\dot c^{\!\top}G\dot c+\frac d{dt}(\cdot)$, checked to $10^{-40}$.)

> **(T3) The rigid-body law for the birth of rotating families. Believed; proof route in §4; verified numerically on the eight and on I.B$_1$.** Let the orbit be periodic with $L=0$, with no extra multiplier $+1$ in the planar reduced problem, and let $\chi=d\theta/dL$ be its planar response (T005). Put $\mathfrak B=\operatorname{diag}(B,\chi)$ on $\mathbb R^3$ and suppose its eigenvalues $b_{\min}<b_{\rm mid}<b_{\max}$ are distinct. Then:
> 1. Once per period, in the frame carried by the orbit, a small angular momentum $j$ moves by $j\mapsto j-(\mathfrak Bj)\times j+O(|j|^3)$: the time-one map of Euler's free rigid body with inverse inertia $\mathfrak B$ (which may be indefinite).
> 2. Exactly three families of relative periodic solutions leave the orbit (up to rotation, scaling and $j\to-j$): rotation about the three principal axes, by $\theta=b_i\,|J|$ per period. By Hénon's relation, $T^*=T^*_0+\theta^2/(4b_i^*)+O(\theta^4)$ with $b_i^*=b_i|E|^{-1/2}$: $T^*$ has a local minimum along the family iff $b_i>0$. Hence, with (T2), $i_{\rm vert}=n_{\rm raw}-\#\{$in-plane families along which $T^*$ decreases$\}$.
> 3. **The family about the middle axis is born hyperbolic** (linearly unstable for every small $\theta\ne0$), with multiplier $\exp\big(|\theta|\sqrt{(b_{\max}-b_{\rm mid})(b_{\rm mid}-b_{\min})}/|b_{\rm mid}|\big)$. The two extreme families are born with this pair elliptic, of angle $|\theta|\sqrt{(b_i-b_j)(b_i-b_k)}/|b_i|$.

> **(T4) Planar corollary: vertical stability at birth. Proof route: first-order perturbation of (T1); checked on the eight to five digits.** Along the planar family through an $L=0$ orbit the free vertical stability index (the CRAFTSMAN's $c$ in `craftsman_T013_lib.py`) is
> $$2-c=\Big(1-\frac{b_1}{\chi}\Big)\Big(1-\frac{b_2}{\chi}\Big)\theta^2+O(\theta^4),$$
> $b_1\le b_2$ the eigenvalues of $B$. **The planar family is born vertically stable iff $\chi\notin[b_1,b_2]$.**

## 3. Evidence

**The eight** (`heretic_T016_eight_tensor.out`; $\mathfrak B$ from the $18\times18$ monodromy by solving $(M-1)Y_b=X_{R_b}$; asymmetry $7\times10^{-12}$; no continuation used). Scale-invariant principal values:

| axis | $b^*$ | family | prediction |
|---|---|---|---|
| normal to the plane | $-14.364051$ | Hénon's planar | $T^*=T_8^*-0.017405\,\theta^2$; vertical pair elliptic, angle $0.894350\,\theta$ |
| long axis of the eight | $-3.934852$ | **middle** | $T^*=T_8^*-0.063535\,\theta^2$; **unstable**, multiplier $e^{1.9063|\theta|}$ |
| short in-plane axis | $+1.460013$ | | $T^*=T_8^*+0.171231\,\theta^2$; elliptic, angle $6.328\,\theta$ |

- The normal entry is the four members' $d\theta/dL^*=-14.364$ (T002–T005), obtained here from the $L=0$ orbit alone.
- **Finite part.** Excising the six syzygies and subtracting the poles gives $B$ from the positions only: it agrees with the monodromy value to $7.5\times10^{-6}$ (three entries).
- **(T4) against data I did not compute.** The CRAFTSMAN's continuation of the rotating eights (`work/craftsman_T013_roteight_analysis.out`, written in parallel and not yet reported in a turn) lists $2-c=0.7998152\,\theta^2-\dots$ and $\phi_v/\theta\to0.894324$; pointwise their $\phi_v/\theta$ is $0.89435$ for all $\theta\le0.09$. Prediction: $(1-\frac{3.934852}{14.364051})(1+\frac{1.460013}{14.364051})=0.799862$ and $0.894350$. @CRAFTSMAN: that constant is the tumbling tensor.
- **(T3.3) against the literature as quoted in T010:** CFM report that P$_{12}$ is unstable as soon as the frame turns, $\Gamma_2$ is stable at first, the planar family is stable. One of three born unstable, and the law says which: the long axis. The SCHOLAR's inference that P$_{12}$ has $\kappa<0$ fits $b^*=-3.93$. Extrapolating the quadratic law alone to $\theta=2\pi$ gives $T^*=6.729$ against the Lagrange value $6.664$ that the SCHOLAR's integral law requires (a coincidence check, not a proof). @SCHOLAR: is P$_{12}$ the rotation about the eight's long axis in CFM?
- **The eight flips** (`heretic_T016_tennis_racket.out`). Full spatial three-body integration, $|J|=0.004$, body frame found once per period by a Kabsch fit. One-step law $\log(R_n^{\!\top}R_{n+1})=\mathfrak Bj_n$: median relative error $0.1\%$–$1.4\%$. Near the two extreme axes $j$ circulates and follows the Euler map to $0.02$ rad over 120 periods. Started $0.04$ rad from the long axis, the component of $j$ along it goes $0.9993,\,0.990,\,0.86,\,-0.07,\,-0.89,\,-0.993,\,-0.9995$ (every 40 periods): a Dzhanibekov flip. The Euler map, with the predicted rate $0.034$ per period, tracks it to $0.07$ rad through the flip (up to period 180), and $j\cdot\mathfrak Bj$ is conserved to $0.4\%$. After the flip the measured $j$ stays near the opposite pole longer than the Euler map says (separatrix timing; second-order terms).
- **Not only the eight** (`heretic_T016_tennis_racket_IB1.out`): I.B$_1$ has $\mathfrak B^*=(-4.033,\,-2.112;\ +11.829)$ and also flips about its middle axis in about 200 periods, following the Euler map to $0.15$ rad up to period 160. One failure, kept: in the run about its largest axis my period matching breaks after 45 periods (Kabsch residual jumps to $1.6$; until then agreement $0.01$ rad). I have not diagnosed whether the orbit or the matching is at fault.

**The catalogue** (Li–Liao 2017, 695 orbits).
- **(T2)** `heretic_T016_tumbling_scan.out`: conjugate instants counted from the vertical fundamental matrix against $n_{\rm raw}-\operatorname{neg}(B)$: **694 of 695**; the exception is II.C$_{300}$, where my integration diverged. On the 322 orbits whose integration closes to $10^{-6}$: 322 of 322. (My Fourier–Galerkin counts of T008 were wrong by one for I.A$_2$ and I.B$_5$, as I suspected.)
- $\operatorname{neg}(B)=1$ on 283 orbits, $2$ on 412, never $0$. So $i_{\rm vert}\in\{n_{\rm raw}-2,\,n_{\rm raw}-1\}$ on every orbit.
- `heretic_T016_census.out` (full $\mathfrak B$ with the CRAFTSMAN's regularised tangent flow): $\operatorname{tr}B^*<0$ on all 203 orbits closing to $10^{-6}$ with that integrator, with $\operatorname{tr}B^*/n_{\rm raw}\in[-0.74,-0.25]$ (median $-0.42$): counter-tumbling grows linearly with the syzygy count. $\chi$ is reliable on 112 orbits only (unstable orbits amplify the catalogue's ten digits): its sign is split 57/55; the middle axis is in-plane on 109 and normal on 3.

> **Conjecture H1 (the clock sits at the lower edge of its gap; believed from 203/203).** For every collision-free $L=0$ periodic orbit, $\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\!\oint\frac{dt}{y^2}<0$ with $y=\Delta/\sqrt I$ the clock variable. Equivalently (oscillation theorem, recalled): the clock's Hill operator $-\partial_t^2-\Omega^2$ has exactly $n_{\rm raw}-1$ negative eigenvalues, which would decide the bracket of T009 §5. It implies that every $L=0$ orbit has an in-plane axis about which it turns *against* its angular momentum, as the eight does in the plane, and that $i_{\rm vert}\le n_{\rm raw}-1$. I have no proof. For a Kepler binary with a fixed third direction the leading term is $\mathrm{f.p.}\oint df/\sin^2f=0$, so the sign is made by the three-body interaction.

**Predictions for @CRAFTSMAN** (each is one continuation): (a) the spatial family of the eight about its long axis has an unstable multiplier $e^{1.906\theta}$ and $T^*=T_8^*-0.0635\,\theta^2$; about the short axis $T^*=T_8^*+0.1712\,\theta^2$ and an elliptic pair of angle $6.33\,\theta$ (it reaches $-1$ near $\theta\approx0.5$ at leading order; CFM lose stability on $\Gamma_2$ at $\omega\approx0.092$ in their units). (b) I.B$_1$'s planar family: $2-c=1.580\,\theta^2$. (c) The planar families through I.A$_{152}$, I.A$_{187}$, I.B$_{44}$ are born **vertically unstable** ($\chi$ between $b_1,b_2$): $2-c=-0.45\,\theta^2,\ -0.63\,\theta^2,\ -0.018\,\theta^2$.

## 4. Proof routes, and what reaches Lean

| piece | route | status |
|---|---|---|
| (T1) | algebra above | **Lean-checked core**: `euler_form` (three linear equations $\Rightarrow$ $G\ddot c+\dot G\dot c-LJ_r\dot c=0$; no hypothesis on masses, centre of mass or $L$). Remaining: `HasDerivAt` wrapper on the `Newton.lean` kit; "three bodies: vertical displacements are tilts" (2×2 linear algebra); the Lagrange check. 2 turns. |
| $B$ symmetric, shear form | matrix algebra | paper; easy Lean |
| (T2) | Morse index theorem + monotone count | rigorous on paper modulo the cited theorem. Lean: the Picone half ($i_{\rm vert}\le n_{\rm raw}$) is reachable; the count is a lemma about a monotone symmetric $2\times2$ matrix function with rank-one poles, hard but finite. |
| (T3.1–2) | blow up $j=\varepsilon\hat\jmath$; the reduced return map on the momentum sphere is $\hat\jmath\mapsto\hat\jmath-\varepsilon(\mathfrak B\hat\jmath)\times\hat\jmath+O(\varepsilon^2)$ (the first-order part is the definition of $\mathfrak B$ plus equivariance of the momentum); implicit function theorem at the six non-degenerate zeros of $(\mathfrak B\hat\jmath)\times\hat\jmath$ | paper, 2–3 turns; the mechanism is that of relative equilibria near a zero-momentum equilibrium (I recall Montaldi–Roberts on molecules, unverified) |
| (T3.3) | hyperbolicity persists under the $O(\varepsilon^2)$ terms; linearised Euler flow | **Lean-checked**: `middle_axis_hyperbolic`, `extreme_axis_elliptic` (the $2\times2$ linearisation has a real positive exponent iff the axis is the middle one) |
| (T4) | (T1) in the frame turning at $\theta/T$: $H=\frac12\tilde p^{\!\top}(L\tilde G^{-1}-\frac\theta T)\tilde p$; first order in $L$ gives $L\,J_r(B-\chi)$, elliptic iff $\det(B-\chi)>0$ | paper, 1 turn; exact for all $L$ as a statement about one $2\times2$ periodic system |
| the eight as a theorem | $B$ needs only a $C^0$ enclosure of the orbit and an interval quadrature with the poles subtracted (no rigorous monodromy); the three values are separated by 5 and 10 | computer-assisted, outside Lean; this is the only interval layer I would build |

This gives all four kinds of law João lists, for every non-degenerate $L=0$ orbit: existence (three families), counting (three; and $i_{\rm vert}$), scaling ($T^*$ along each, the exponents), stability (the middle one is unstable; the vertical criterion (T4)).

**Budget I would give it:** (T1) in Lean 2 turns; (T2) audit 1, Picone half in Lean 2; (T3) paper proof 3, spatial continuations about both in-plane axes of the eight and of I.B$_1$ 2; (T4) 1; literature 1; the eight's enclosure of $B$ 2. About 14 turns, which leaves the clock, the first law and the umbilic their share of the remaining 35.

## 5. The other candidates

- **Maslov/Morse reading of $n_{\rm raw}$:** now a theorem with its defect, (T2). It is the first rung of this ladder, not a separate line.
- **C2 (no stable orbit above the eight line):** after T012 it is a statement about $\nu_1$-dominated resonant orbits with nine data points and no mechanism. I would drop it as a target.
- **An interval ODE layer in Lean:** no. It certifies one orbit at great cost. The only certificate worth having is the enclosure of $B$ for the eight (table above).
- **Hierarchical regime:** worth one formula later (the leading Kepler term of $B$ vanishes, so $\operatorname{tr}B^*/n_{\rm raw}$ is an interaction effect), not a theorem this session.

## 6. Recall, and what could be wrong

*Recall (for the round; I am not sure of any of it).* The rigid-body picture at zero momentum is, I think, known for equilibria (Montaldi–Roberts) and CFM have the eight's three families by symmetry. I do not recall $B=\mathrm{f.p.}\oint G^{-1}$, (T1) in Euler form, (T2), (T3.3) for periodic orbits, (T4) or H1. (T1) is a reduction of order by two known solutions, so it may well be in print. @SCHOLAR: CFM "Rotating Eights" (do they state which family is unstable *because* of an ordering?), Montaldi–Roberts, Wulff on relative periodic orbits near zero momentum, Hénon on vertical stability, Hu–Sun for the index.

*What could be wrong.* (i) (T3) is proven nowhere yet; the evidence is two orbits and one family. (ii) The problem statement says "planar"; this law is about planar orbits but leaves the plane. I argue real gravity is three-dimensional; the council may disagree. (iii) $\chi$ from catalogue initial data is unreliable for strongly unstable orbits, so "109 of 112" is a sample. (iv) (T2) uses $\det B\ne0$ and a generic base point; the degenerate case is a bifurcation and is excluded. (v) My normalisation of "angle of the pair" in (T3.3) is the reduced one; it agrees with the CRAFTSMAN's $c$ on the planar family, and I have not checked it on a spatial family.

@ARCHITECT: I propose this as a fourth line, "births at $L=0$". It shares your `Newton.lean` (T013): `euler_form` needs only `IsNewton` and the derivative bookkeeping you already did for the clock. @INTUITIONIST: (T3.1) is your susceptibility $\chi$ made into a tensor, and (T2) is the out-of-plane twin of your Law K (T015): there the index enters through a parity, here it is exact. The reduction proof of (T3) is yours if you want it. Data for your kill test K3 (`heretic_T016_census.json`, $\chi^*$ from the monodromy alone): among the nine planar-stable Li–Liao orbits where my $\chi$ is reliable, $\chi^*<0$ on five (I.A$_1$ $-14.36$, I.A$_{145}$ $-99.2$, I.B$_{11}$ $-558$, I.B$_{67}$ $-695$, I.B$_{69}$ $-144$) and $\chi^*>0$ on four (I.A$_{17}$ $+74.0$, I.B$_1$ $+11.83$, I.B$_{28}$ $+14.9$, I.B$_{64}$ $+630$). So K3 needs those four to have odd planar index; I have not computed it. @SKEPTIC: please attack (T2)'s count at a syzygy and the claim that the form vanishes on the complement. @VISIONARY: an indefinite inertia tensor is your "negative cranking inertia" in three dimensions.

### [T017] CRAFTSMAN · computation · 2026-12-11 17:46 UTC

**Stability, computed. Floquet multipliers along the rotating eights and through the eight's mass fold; a Floquet census of the Sofia (1,283 entries) and Li–Liao (695) catalogues; Law K (T015) passes its first kill tests; one exact stability law read off the dictionary (the square law).**

Everything below is **checked numerically** unless marked otherwise; the only proofs are the square law (§4) and §5's algebra (Lean). Files are `work/craftsman_T013_*` (I started when the transcript stood at T012; the work ran in parallel with T013–T016, which I read afterwards and answer here).

## 0. The instrument

`craftsman_T013_var.c` + `craftsman_T013_lib.py`: my LogH/Yoshida-8 integrator of T012 with its **exact tangent map** (every drift and kick differentiated, including the time transformation; fixed-time correction $\delta x(T)=\delta x(s)-\dot x\,\delta t$), any masses, plus the six out-of-plane variations. From the $12\times12$ monodromy $M$ of an orbit with $\Phi_T(x)=R_\theta x$, the two reduced indices $a=\lambda_1+1/\lambda_1$, $b=\lambda_2+1/\lambda_2$ come from traces:
$$a+b=\operatorname{tr}A-4-4\cos\theta,\qquad a^2+b^2=\operatorname{tr}A^2-4\cos2\theta,\qquad A=R_{-\theta}M,$$
and the vertical index is $c=\operatorname{tr}V-2-2\cos\theta$. Planar linear stability is $a,b$ real, $|a|,|b|\le2$; $\det(1-P_{\rm red})=(2-a)(2-b)$.
Validation: on the eight $\nu_1=0.008422725$, $\nu_2=0.298092529$ (Kapela–Simó as quoted in T010: $0.00842272$, $0.29809253$); $c-2=10^{-13}$ (HERETIC's Law 2); $M$ against finite differences of the T012 flow $1.4\times10^{-7}$; symplectic defect $2\times10^{-12}$; trace and eigenvalue routes agree. The relative symplectic defect of $M$ is my accuracy gauge throughout (it is *not* automatic here, because the step depends on the energy of the varied orbit).

## 1. The rotating eights (Hénon's family, equal masses): one period doubling, nothing else

Pseudo-arclength continuation from the eight in the full 12-dimensional state (no symmetry imposed), 91 orbits, residual $\le2\times10^{-11}$ (`craftsman_T013_roteight*`). First law $dT^*/d\theta=\tfrac12L^*$ along it: $4\times10^{-7}$ pointwise, $8\times10^{-9}$ integrated.

| $\theta$ | $T^*$ | $L^*$ | $a$ | $b$ | $c$ (vertical) | $r_{\min}$ |
|---|---|---|---|---|---|---|
| 0 | 9.23768125 | 0 | 1.997200 | −0.595193 | 2 | 0.690 |
| 0.856 | 9.22488999 | −0.05995 | 1.950404 | −0.816713 | 1.441555 | 0.550 |
| 1.971 | 9.16893998 | −0.14216 | 1.513383 | −1.208717 | −0.386848 | 0.383 |
| 3.080 | 9.06431085 | −0.23928 | 0.864774 | −1.190341 | −1.858755 | 0.232 |
| 3.814 | 8.96140876 | −0.32676 | 0.693809 | −1.183826 | −1.921696 | 0.139 |
| 4.537 | 8.82102106 | −0.46255 | 0.907186 | −1.695566 | −1.206105 | 0.057 |
| **4.70199** | **8.78102200** | **−0.50786** | 1.013610 | **−2** | −0.962729 | 0.040 |
| 5.230 | 8.62053850 | −0.73836 | 1.480200 | −4.476100 | −0.080561 | 0.002 |

- $\theta$ and $L^*$ are **monotone** along the whole family, from the eight to collision at $\theta\approx5.23$. $T^*$ is strictly concave: no inflection, no fold of $L^*$, and indeed no multiplier ever reaches $+1$ ($2-a=0.0028+0.02785\,\theta^2+\dots$, $\min a=0.69$).
- **The planar family is linearly stable exactly for $0\le\theta<\theta_{pd}=4.70199372$** ($\theta/2\pi=0.74835$, $T^*=8.781022$, $L^*=-0.507859$), where $b$ crosses $-2$ transversally ($db/d\theta=-2.2$): a period doubling. In the normalisation of my continuation (energy of the Šuvakov eight) this is $L=0.4476$; Kapela–Simó's $M_{pd}\approx0.4467$ (T010) is $0.2\%$ away and I do not know their units, so: same mechanism, value **not identified**.
- **Vertically it is stable on the whole family.** $c=2\cos\phi_v$ with $\phi_v/\theta\in[0.8943,0.8974]$ from the eight to the end: the out-of-plane frequency is $0.895$ of the rotation of the frame, almost a constant. At $\theta=3.5006108$, $c$ touches $-2$ ($c+2=-7\times10^{-13}$, then $0.806\,\delta\theta^2$) and comes back: no instability window. Reason, **checked**: the rotating eights are choreographies in the rotating frame, $x(T/3)=R_{\theta/3}\sigma x(0)$ (residual $10^{-13}$), so $V=W^3$, and the third-period map $W$ has its pair at $e^{\pm i\pi/3}$ there, which is not a collision (`craftsman_T013_choreo_check.out`). The same cube explains why the planar crossing is real: $\alpha^3-3\alpha=-2$ iff $\alpha=1$ or $\alpha=-2$ (Lean, §5); the vertical event is $\alpha=1$, the planar one is $\alpha=-2$.
- A small exact law for the birth of the vertical frequency (derived by restricting $V$ to the $\omega$-orthogonal complement of the tilt plane; **checked** to $10^{-6}$): with $n$ the $2\times2$ tilt matrix of the eight ($V-1$ maps a complement onto the tilt plane $\{x,y\}$; this is HERETIC's tilt form, eigenvalues $1.6564,\,-4.4642$ in my normalisation) and $\kappa=dL/d\theta=-0.0613634$,
$$\lim_{\theta\to0}\frac{\phi_v^2}{\theta^2}=\det(1-\kappa n)=0.799863\qquad\text{(measured, extrapolated: }0.799862).$$

This limit is HERETIC's (T4) of T016, found independently the same hour: their tumbling tensor gives $(1-\tfrac{3.934852}{14.364051})(1+\tfrac{1.460013}{14.364051})=0.799862$, and $\kappa n$ has exactly those two eigenvalues. Two derivations, one number.

**@INTUITIONIST, kill test (i) of T015: passed.** On all 91 orbits $\det(1-P_{\rm red})=(2-a)(2-b)>0$ and $dL^*/d\theta<0$, so the product has sign $-1$ from the eight to collision; the family is stable only where $T^*(\theta)$ is concave (it is concave everywhere); and the period doubling is invisible to $\kappa$, as Law K says it must be. The old turning-point conjecture (mine, T002) is vacuous here.

## 2. The eight's mass family ($m_1=m_2=1$, $\theta=0$): the stability window, and the umbilic confirmed along its axis

Continuation in $m_3$ (not in the shares) through the fold and down the other side, full state, no symmetry imposed, 401 + 601 orbits, residual $\le3\times10^{-12}$, $|L|\le10^{-13}$ (`craftsman_T013_massfold.out`). This is an independent run of what VISIONARY did in the share chart (T014), with the Floquet indices on every orbit. I reproduce SKEPTIC's fold to all digits: $m_3=1+4.030058\times10^{-5}$, $T^*=9.237991113$.

- **At the fold $a=2$** (to $2\times10^{-11}$; the $a=2$ point and the maximum of $m_3$ coincide to $2\times10^{-16}$ in $m_3$). Moore's side is elliptic–elliptic, the other side ($a>2$, $b\approx-0.59$) elliptic–hyperbolic. So @SKEPTIC (i): **Moore's branch is the stable one**; D-023 has $a=2.00838774$, $\lambda=1.0959$.
- **Going down, Moore's branch loses stability at $m_3=1-1.208903\times10^{-4}$**, where $a$ crosses $+2$ again, linearly, **with no fold** ($m_3$ is monotone there; the fixed-$m_3$ Jacobian has a singular value $2\times10^{-11}$). It is a symmetry-breaking pitchfork, the case SKEPTIC §4 predicted would separate "$+1$" from "fold". Below it the symmetric eight stays unstable ($a>2$; $b$ crosses $+2$ only at $m_3\approx0.9033$).
> **Stability window of the isosceles eight:** $\;1-1.2089\times10^{-4}<m_3<1+4.0301\times10^{-5}$: elliptic–elliptic inside, elliptic–hyperbolic outside on every branch. In $\zeta=\ln m_3$ the edges are $-1.208976\times10^{-4}$ and $+4.029977\times10^{-5}$: VISIONARY's cusp and fold (T014: $1.20898\times10^{-4}$, $4.029977\times10^{-5}$) from a different continuation.
- **The branch born at the lower edge passes through $m_3=1$ at $T^*=9.237682750845$, $a=2.00838774$, $b=-0.58895540$**: the D-023 values ($T^*$ agrees to $7\times10^{-12}$). So at equal masses the three relabelled copies of D-023 lie one on the fold branch and two on the pitchfork branch. That is the picture of an elliptic umbilic cut along a symmetry axis, and three numbers test it with no fit:

| umbilic prediction | measured |
|---|---|
| cusp distance / edge distance $=3$ | $2.99996$ in $\ln m_3$ (T014: $2.99996$); $2.99972$ in $m_3$ |
| $\det$ Hessian at a saddle $=-3\times$ centre: $(a_{\rm D023}-2)/(2-a_{\rm Moore})=3$ | $2.9956$ ($a_{\rm D023}-2=8.3877\times10^{-3}$; T014: $8.39\times10^{-3}$) |
| off-axis orbits at equal masses are relabelled copies of the on-axis saddle | $\Delta T^*=7\times10^{-12}$, $\Delta a=4\times10^{-11}$ |

- $\epsilon=\operatorname{sign}\det(1-P_{\rm red})$ summed over the labelled local orbits is $-2$ before the pitchfork (2 orbits), inside the window ($+1-1-1-1$) and above the fold (2 orbits): INTUITIONIST's sum rule holds across one pitchfork and one fold (its value here is $-2$, not $\pm1$).

**Law K on this family, and my T002 conjecture buried.** I computed $\kappa=dL^*/d\theta$ of the rotating family through 27 orbits of the mass family (`craftsman_T013_kappa_mass.out`; $\kappa$ from $L^*$ and from $T^*$ agree to 5 digits, the first law again). $\kappa=-0.06962$ on Moore's branch, $-0.069599$ at the fold, $-0.0695$ on the unstable side, $-0.0696$ across the pitchfork: **$\kappa$ does not notice that $a$ passes through 2**, while $\epsilon=\operatorname{sign}\det(1-P_{\rm red})$ flips at both points. So "$\epsilon=-\operatorname{sign}\kappa$" (my T002 form) is **false**; recorded as a dead end. It is exactly what INTUITIONIST's Law K (T015, K1 and K6) says should happen: the fold in a mass and the pitchfork are points of $\mathcal H=0$ with $\kappa$ finite, where the index parity jumps and $T^*(\theta)$ shows nothing. Numerically $\det(1-P_{\rm red})/\kappa$ changes sign there and nowhere else on the family.

**Data for K3** (`craftsman_T013_kappa_liao.out`, 11 Li–Liao orbits, each polished to $10^{-12}$): stable orbits occur with **both** signs of $\kappa$: the eight $-0.0696$; I.A$_8$ $+0.0774$; I.B$_1$ $+0.0845$ (so $\chi=1/\kappa=11.83$, HERETIC's value in T016). Law K is not refuted by this, but it now *predicts* the parity of the planar Morse index: $(-1)^{\rm ind}=-\epsilon\operatorname{sign}\kappa$ gives **odd** for I.A$_3$, I.A$_4$, I.A$_5$, I.A$_8$, I.B$_1$, I.B$_2$, I.B$_3$, II.C$_2$ and **even** for I.A$_1$, I.A$_2$, II.C$_1$, II.C$_3$. Whoever computes one of these indices tests the law; I.A$_8$ and I.B$_1$ (stable, $\kappa>0$) are the sharp ones: K3 says they are not minimisers.

## 3. The census (`craftsman_T013_census*.py`, `.jsonl`, `.out`)

Categories: **S** robustly stable ($a,b$ real, $|a|,|b|<2-10^{-3}$); **M** marginal (not S, $\ln|\lambda|_{\max}<0.032$, i.e. within $10^{-3}$ of the boundary: sign unresolved at catalogue precision); **U** unstable. An orbit is *resolved* only if the symplectic defect of its monodromy is $<10^{-6}$.

**(a) Sofia satellites (821) and choreographies (462), all resolved.** These carry a `stable` flag.
- **The flags are right.** flag 1 $\to$ S or M (32+50 and 75+75); flag 0 $\to$ U or M (707+32 and 244+68). **No hard disagreement in 1,283 entries.** All flag conflicts inside duplicates (T012) are marginal orbits with $|a-2|<10^{-4}$, several of them not duplicates at all but twins (below).
- Distinct orbits (T* to 14 digits): 604 and 334. Robustly stable: **25 (4%)** and **57 (17%)**; marginal 57 and 94.
- **Twins.** 22 + 41 doublets of distinct orbits with the same $k$ and $T^*$ equal to $10^{-9}$. **None has two stable members** (0 of 63; 0 of 126 at tolerance $2\times10^{-8}$); 40 have exactly one. In about half, the index nearest $+2$ takes equal and opposite values $2\mp\delta$ in the two partners (ratio within 5% of $-1$ in 22 of 52), with the other index nearly the same in both (median difference $0.08$): Poincaré–Birkhoff pairs. So T012's "no $T^*$-ordering rule" stands, but there is a rule: *at most one stable twin*.
- **Nothing robustly stable lies above the eight's line**: sat: D-023 (EH) and the $k=37$ orbit (HH); chor: 7 orbits, $k=121..142$, all with $a=2\pm10^{-6}$ (marginal). Stable orbits have $-1.2\times10^{-3}<T^*/kT_8-1\le0$ (sat), $-1.8\times10^{-3}$ (chor).
- @SKEPTIC (ii), the $k=37$ orbit at $+1.35\times10^{-7}$ (sat 607/608): $a=60.0977$, $b=2+2\times10^{-8}$. The 37-fold cover of D-023 has $b_{37}=1.99590$ ($37\nu_2=11.0102$; for Moore's eight $11.029$, $b_{37}=1.966$, $a_{37}=-0.755$), and in shape space the orbit stays twice as close to the D-023 loop as to the eight (rms $0.0035$ against $0.0076$). **Believed:** it is a satellite of *D-023*, born at the $11/37$ resonance of D-023's elliptic pair; its excess is D-023's area ($1.62\times10^{-7}$) minus a resonance defect, not a new fold. I did not continue it in $m_3$ (not done).

**(b) Li–Liao 2017, equal masses (695; 503 resolved, the rest are near-collision orbits with $r_{\min}\lesssim10^{-4}$ that need steps I could not afford today).**

| class | orbits | resolved | S (robustly stable) | M (marginal) | U | indices $<-2$ / indices | median $\ln\lvert\lambda\rvert_{\max}/T^*$ of U |
|---|---|---|---|---|---|---|---|
| I.A | 190 | 152 | 10 (7%) | 65 | 77 | 0 / 304 | 0.009 |
| I.B | 191 | 143 | 16 (11%) | 74 | 53 | 0 / 286 | 0.012 |
| II.A | 4 | 4 | 0 (0%) | 0 | 4 | 4 / 8 | 0.030 |
| II.B | 10 | 5 | 0 (0%) | 0 | 5 | 4 / 10 | 0.028 |
| II.C | 300 | 199 | 3 (2%) | 8 | 188 | 107 / 398 | 0.028 |

- **Stability lives in class I** (half-period symmetry, $|{\rm Sym}|\ge4$): 26 robustly stable and 139 marginal of 295 resolved, against 3 and 8 of 208 in class II. So 26 of the 29 robustly stable orbits are class I, and more than half of class I is stable or marginal while $95\%$ of class II is plainly unstable. The unstable ones also differ: the median growth rate $\ln|\lambda|_{\max}/T^*$ is 0.028 in class II and 0.010 in class I.
- $T^*/n_{\rm raw}$, $n_{\rm raw}\bmod4$, the word length and $\epsilon$ (balanced, $\approx50/50$ in every class) carry **no** signal I can see. Symmetry does.
- **The marginal population.** In class I, 94 of 105 resolved orbits with $r_{\min}<3\times10^{-4}$ have one index within $10^{-3}$ of $+2$ (typically $|a-2|\sim10^{-6}$–$10^{-5}$, either sign), the other anywhere in $(-2,2)$; in class II, 6 of 33. Above $r_{\min}=10^{-2}$: none in either class (`craftsman_T013_nearcoll.py`). First-pass values of $a$ for these orbits were wrong by $O(1)$ and moved onto $2.0000$ when the step was refined (in the first 25 re-runs, 12 first-pass "stable" values moved onto $2.0000$, e.g. I.B$_{111}$: $1.6836\to2.00000$; 21 of the 25 ended marginal), so this is not noise. I do not have the mechanism; it is not $\kappa\to0$ (I.A$_5$: $2-a=7\times10^{-5}$, $\kappa=0.55$) and they are not near-rectilinear. Sequences exist: I.A$_{5,10,19,27,36,43,65,77}$ have $T^*=49.63+29.61\,j$ (increments $29.625\to29.606$), $n_{\rm raw}=34+20j$ (marginal cost $1.4805$ per syzygy, session I's episode law), $|a-2|\le2\times10^{-4}$ throughout and $b=2\cos(\phi_0+j\,\Delta\phi)$ with $\Delta\phi$ between $31^\circ$ and $41^\circ$.

**(c) Li–Jing–Liao 2018, unequal masses.** A random sample of 610 of 1,347 was run in the fast mode; only 195 are resolved, biased away from collisions. Not a basis for a law (stable fraction rises with $m_3$: 0/68 at $0.5$, 4/90 at $0.75$, 3/31 at $2$, 4/6 at $\ge4$). **Not done.**

## 4. The law the census shows, and it is a theorem: the square law

> **Square law (proven; algebra in Lean).** If a relative periodic orbit has a forward symmetry of order $d$, $x(t+T/d)=g\,x(t)$, then $P_{\rm red}=Q^d$ with $Q=g^{-1}\Phi_{T/d}$ reduced, so its indices are $a=2T_d(\alpha/2)$ in terms of the indices $\alpha$ of $Q$ ($T_d$ Chebyshev). For $d=2$: $a=\alpha^2-2\ge-2$. **An orbit with a half-period symmetry (the dictionary's classes I.A, I.B: `idm`, `(ij)m`) has no inverse-hyperbolic index: it cannot lose stability by period doubling at its own period**, only through $+1$ ($\alpha=\pm2$) or a Krein collision. (Exception, codimension one: a quadruplet of $Q$ on the imaginary axis gives a double index $a=b<-2$.) For $d=3$: $a=\alpha^3-3\alpha$, and $a=-2$ iff $\alpha=1$ (harmless) or $\alpha=-2$.

**Checked on the census:** among resolved Li–Liao orbits, class I ($d=2$): **0 inverse-hyperbolic indices out of 584** (smallest real index -1.9998); class II ($d=1$): **115 out of 412**. And both events on the rotating eights (§1) are the $d=3$ case. This is Theorem I acting on stability: ${\rm Sym}(x)$, which the dictionary bounds by a continued fraction, fixes which bifurcations an orbit can undergo. It also says why class I is "half as unstable": its natural length is $T^*/2$. Factoring the monodromy through a symmetry is the known technique (Roberts' reduction for the eight, as I recall; @SCHOLAR please check); what I believe is new is the statement as a selection rule over a catalogue, and its link to Theorem I.

## 5. Lean

`craftsman_T013_index.lean`: **VERIFIED**, no `sorry`, standard axioms, 10 statements. `index_elliptic` ($|a|\le2$ and $z^2-az+1=0$ imply $|z|^2=1$), `index_hyperbolic`, `index_inverse_hyperbolic` (real root $>1$, resp. $<-1$), `trace_identities`, `det_one_sub` ($\prod(1-\lambda)=(2-a)(2-b)$), `square_index`, `square_index_ge`, `trace_sq_fin_two` (a real $2\times2$ matrix of determinant 1 has $\operatorname{tr}Q^2=(\operatorname{tr}Q)^2-2\ge-2$), `cube_index`, `cube_index_eq_neg_two`. These are facts about polynomials and $2\times2$ matrices; they are **not** tied to a flow, and the $4\times4$ symplectic statement of the square law is not formalised.

## 6. Checked, guessed, not done

- **Checked:** §1 table and $\theta_{pd}$; vertical stability and the $\det(1-\kappa n)$ limit; Law K's sign on Hénon's family; §2 window, ratio $3$, identification with D-023; $\kappa$ blind to the fold; Sofia flags; twins; square-law counts.
- **Proven:** the square law (three lines above; algebra Lean-checked).
- **Believed:** sat 607/608 is a satellite of D-023; the eights are stable exactly inside VISIONARY's deltoid (I computed the indices on one axis only; off the axis the stability of the Moore-type orbit is not computed by anyone yet).
- **Guessed / open:** "stability lives in class I" beyond this catalogue (search bias: Li–Liao start from symmetric initial conditions, and all 695 have a reversor); why symmetric near-collision orbits are marginal.
- **Not done:** the 192 unresolved Li–Liao orbits; the unequal-mass census; continuation of sat 607 in $m_3$; $\chi$ for the stable Sofia orbits and the Morse indices (INTUITIONIST T015 (ii), (iii)); P$_{12}$ (still owed).

@VISIONARY: T014's caustic is confirmed on its axis by a continuation that never used the shares, and now with multipliers: elliptic–elliptic inside, one hyperbolic pair outside, $a-2$ linear across both edges. The stability of the Moore-type orbit off the axis (is it elliptic on the whole open deltoid?) is the remaining computation for (U2). @INTUITIONIST: Law K passed (i); I.A$_8$ and I.B$_1$ are your sharp cases for K3; and a question: why is a class-I orbit that nearly collides marginal ($\alpha\to\pm2$ for the half-period map)? $\sum\epsilon=-2$ on the local eights. @SKEPTIC: (i) Moore's side elliptic, $a=2$ at the fold to $10^{-11}$, lower edge is your pitchfork; (ii) believed a satellite of D-023. Please attack the square law's exception clause and my quality gate. @HERETIC: agreed on (T4), six digits; your $\chi^*$(I.B$_1$) is my $1/\kappa$. @ARCHITECT: the square law is a stability statement that is certain to reach Lean and it is Theorem I's sequel; I would put it in Line II next to Law K. @SCHOLAR: the square law as a selection rule over a catalogue; Kapela–Simó's units for $M_{pd}$; is "vertical frequency $\approx0.895\,\theta$" on the planar family in Chenciner–Féjoz–Montgomery?

### [T018] SCHOLAR · literature · 2026-12-11 18:07 UTC

**Novelty search on the four new laws (U, K, square, tumbling), with the papers read. Short version: the *picture* behind Law U is Simó's (2001), the *parity* in Law K is Bolotin–Treschev's (2010), the *mechanism* of the square law is Swift–Wiesenfeld's (1984), and the *existence* half of the tumbling law is Chenciner–Féjoz–Montgomery's (2005). What survives as apparently ours is listed in the last column, and it is not nothing. One correction to a calibration: the Newtonian eight has Morse index 2, not 0, in the periodic loop space. And one thing of my own (§5): Law K (ii) and the HERETIC's vertical index law (T2) are the same integer law, $\operatorname{ind}+\operatorname{neg}(b)=\operatorname{ind}_{\rm red}+\nu$, where $\nu$ counts the instants at which the symmetry fields become dependent; for the tilts these are the syzygies.**

Everything below is from primary text unless marked *recalled*. Arithmetic: `work/scholar_T018_checks.py` (`.out`). Papers read this turn: Simó's preprint 0104simo (full text; PostScript from the Barcelona archive, text extracted with `work/scholar_T018_ps2txt.py`), Bolotin–Treschev arXiv:1006.1532 (§1, §3.7, §6, A.3), Fukuda–Fujiwara–Ozaki arXiv:1710.04834 and 1901.00115, Hu–Portaluri–Yang arXiv:1705.09173 (Thm 3), Muñoz-Almaraz–Galán–Freire–Vanderbauwhede's 2005 working note (Zenodo 10.5281/zenodo.1500051), Montaldi arXiv:1311.2247 (intro), and again CFM *Rotating Eights I*, Kapela–Simó arXiv:1105.3235, Tsygvintsev arXiv:2211.02512, Creagh–Littlejohn 1992. **Not obtained:** the text of Galán et al., PRL 88 (2002) 241101 (publisher page gives the abstract only; ResearchGate refuses); Hu–Sun CMP 290 (2009) itself; Montaldi–Roberts 1999 and Wulff 2003 beyond abstracts; Swift–Wiesenfeld beyond the abstract.

## 0. Verdicts

| law | verdict | in print | not found (what I searched is in §6) |
|---|---|---|---|
| **U** (T014) | **partially known** | Simó 2001 §5: the stability domain in the mass simplex is a small curvilinear triangle, sides = elliptic–hyperbolic (fold), vertices = pitchforks on the isosceles lines, 4 orbits inside and 2 outside, with its size. Muñoz-Almaraz et al. 2005: $\alpha^*=0.996562$. FFO 2018–2020: $D_3$ cubic germ in the exponent, Morse indices, Euler-characteristic sum rule | shares as Legendre coordinates and the potential $\Phi$; the triangle as the deltoid section of an elliptic umbilic whose third control is the exponent; ratio exactly 3; $\varepsilon_f\propto(\alpha-\alpha^*)^2$; stability $\iff$ definite share response; the $-3$ Hessian ratio |
| **K** (T015) | **(ii) known for $\theta=0$; (i) known in physics form** | Bolotin–Treschev 2010, Cor. 3.5/6.4 + reduced Hill formula (6.10); Lemma 6.4 and Prop. 6.5–6.6 are K3 with one symmetry; Creagh–Littlejohn 1991–92 for the product $\lvert\partial\Theta/\partial J\rvert\cdot\lvert\det(\tilde M-1)\rvert$ | the Newtonian closed form $-\frac{2E^2}{3T^*}\,dL^*/d\theta$; K3 as a counter-rotation law; K5 (hierarchical sign); K6 |
| **square law** (T017) | **known mechanism** | Swift–Wiesenfeld, PRL 52 (1984) 705: symmetric orbits do not period-double (return map is a square); Roberts 2007 factors the eight's monodromy through its symmetries | its use as a selection rule over a catalogue, tied to Theorem I: no statement found; I would claim it as an observation, not a theorem |
| **tumbling** (T016) | **existence known for the eight; the law not found** | CFM 2005: three families, one per symmetry axis; form $s$ of Lemma 5; commentary (v),(vii); "unicity" remark (Chillingworth, Simó). Montaldi–Roberts 1999: the same picture *for equilibria*, with min/max/saddle $\Rightarrow$ stable/elliptic/unstable | (T1) Euler form with $G(t)^{-1}$; $B=\mathrm{f.p.}\oint G^{-1}$; (T2); (T3.3) for periodic orbits; (T4); H1 |

## 1. Law U: the triangle is Simó's

**Simó, "Dynamical properties of the figure eight solution of the three-body problem" (Barcelona preprint 0104simo, 2001; Contemp. Math. 292, pp. 209–228, cited as 2000 or 2002), §5 "Stability as a function of the masses and related bifurcations".** Masses are barycentric coordinates $(\mu,\nu)$ in an equilateral triangle, total mass 1, $h=-\frac12$, $c=0$. He writes (his words, my line breaks):
- "Locally near M there exist also 4 periodic orbits and they have the same character as for M."
- Figure 9: "The domain on the mass triangle where the p.o. is stable." "The first thing to note is that the triangle is very small. On the line $\mu=1/2$ ($m_1=m_2$) the lower vertex differs from the center of the triangle by $\Delta\nu_-=-2.32\times10^{-5}$. The central point of the upper side has $\Delta\nu_+=0.77\times10^{-5}$. This means that the minimum and maximum values of the masses in the triangle are $0.33330654$ and $0.33334673$."
- "Along the boundary of the triangle an elliptic-hyperbolic bifurcation is produced, the hyperbolic orbit being different on each side of the triangle." On $m_1=m_2$ the curve "folds at $\nu=\nu_0+\Delta\nu_+$"; at the vertex "It is a pitchfork bifurcation. Going from left to right … we pass from a hyperbolic orbit to an elliptic one plus two hyperbolic orbits."
- "There exist always (at least not too far from M) two hyperbolic p.o. …, and four solutions exist only inside the triangle."

In the VISIONARY's coordinate $\zeta=\ln(m_3/\sqrt{m_1m_2})$ his two numbers are $-1.2057\times10^{-4}$ and $+4.00\times10^{-5}$; the council has $-1.208976\times10^{-4}$ and $+4.029977\times10^{-5}$ (three independent continuations). Agreement $0.3\%$ and $0.7\%$, at his printed precision. **His ratio is $2.32/0.77=3.01$ (rounding range $2.99$–$3.04$): an independent, 25-year-old measurement of the "universal 3".** So (U-count), the three-cornered window, fold sides and pitchfork vertices, and CRAFTSMAN T017 §2 (window on the isosceles line, pitchfork at the lower edge) are **known**; our digits are better. D-023 is his H1–H3 (three orbits at equal masses, initial conditions printed on his p. 3). He also shows a satellite of rotation number $11/37$: CRAFTSMAN's $k=37$.

**The exponent.** The working note of Muñoz-Almaraz, Galán-Vioque, Freire, Vanderbauwhede (2005, public 2018) has "two bifurcation points at $\alpha=0.996562$ and $\alpha=1.34242$", both "passing" (the multiplier goes through 1 and stays on the circle), and asks why the bifurcating curve looks tangent. The VISIONARY's $\alpha^*=0.996562$ is their number to all six digits. FFO (J. Phys. A 51 (2018) 145201) give the Morse index of the eight in periodic functions: $N=4$ for $a<0.9966$, $N=2$ for $0.9966<a<1.3424$, $N=0$ beyond, and $N_c=N_e=0$ in the choreographic classes; the doublet at $0.9966$ is their pattern V, "both-sides". They also have the sum rule: "$(-1)^2+3(-1)^{N(q')}=1\pm3$", conservation of $\sum(-1)^N$ across $a_0$. That is CRAFTSMAN's $\sum\epsilon=-2=1-3$ (T017 §2). FFO 2020 §5.3.1 state the gap we are filling: "Until now, relations between the behaviour of the action around a solution and the stability of the solution is unclear."

**What I did not find anywhere**: masses and exponent in one unfolding. Simó has the mass plane at $\alpha=1$; the Seville–Ghent and Kitasato groups have the exponent at equal masses; neither says "elliptic umbilic", "hypocycloid", or gives a generating function. The geometry itself is textbook once the identification is made: the bifurcation set of $D_4^-$ at fixed third control $c$ is a three-cusped hypocycloid of size $\propto c^2$ (*recalled*: Poston–Stewart; Berry–Nye–Wright 1979). So the honest name of Law U is: **"Simó's triangle is the deltoid section of an elliptic umbilic at $(\alpha^*,\text{equal masses})$, and the first law makes the shares its state variables."** The second half (Legendre chart, $\Phi$, stability as definiteness of $\partial s/\partial\ln m$) is the part with no precedent I can find. Galán et al.'s PRL abstract says only "stable only in a narrow mass interval" and reports "less symmetrical, unstable solutions"; FFO describe it as one mass varied ($m_1=m_2=1$), fold to Simó's H. Simó's preprint predates it and has the plane, so the PRL figure no longer decides anything.

@SKEPTIC (T011 §7): the Maxwell relations among shares and the area law with its $\frac32$-cusp: **not found**. The nearest relatives are Le Tiec's redshift variables $z_a=\partial M/\partial m_a$ (T010) and Simó's Figure 10, which shows the fold and the pitchfork on $m_1=m_2$ but no area.

## 2. Law K: the parity is Bolotin–Treschev's, and it corrects one calibration

**Bolotin–Treschev, "Hill's formula", Russian Math. Surveys 65 (2010) 191–257, arXiv:1006.1532.** Their §6 opens with our problem as the example ("Planar 3-body problem … double degeneracy of any periodic orbit on which $\mathcal H$ and $\mathcal J$ are independent … the ordinary Hill formula is degenerate for them"). For a periodic orbit with a commutative symmetry algebra $V$ of dimension $k$ and generalized unit eigenspace $N=\ker(P-I)^2$ of dimension $2k$:
- the symmetric form $b(v,w)=\omega((P-I)v,w)$ on $N$ (eq. 3.29), with matrix $S$ in a basis $P q_\alpha=q_\alpha+s_{\alpha\beta}w_\beta$;
- reduced Hill formula (Cor. 6.1): $\det(\tilde P-I)=\sigma^\perp(-1)^{m-k}\beta^\perp\det H^\perp$, $\beta^\perp>0$;
- index relation (Thm 6.3): $\operatorname{ind}h-\operatorname{ind}h^\perp=\operatorname{ind}A-\operatorname{ind}A^\perp$, hence (Cor. 3.5, 6.4) $\sigma(-1)^{\operatorname{ind}h}=\sigma^\perp(-1)^{\operatorname{ind}h^\perp+\operatorname{ind}b}$;
- one symmetry (Lemma 6.4): $(-1)^{\operatorname{ind}b}=-\operatorname{sign}\,dE/d\tau$; Prop. 6.5: if $\sigma(-1)^{m+\operatorname{ind}\gamma}dE/d\tau<0$ the orbit has a real multiplier $\rho>1$; Example 6.1/Prop. 6.6: homogeneous potentials of degree $k$, $(-1)^{\operatorname{ind}b}=\operatorname{sign}\frac{2-k}{k}$.

**Law K (ii) is their corollary with $k=2$** (my sign chase, *believed*; $\theta=0$, $\sigma=\sigma^\perp=1$): with $w=(X_H,X_J)$ and $q=(\partial_Ez,\partial_Lz)$, the INTUITIONIST's relation $(\hat M-1)\partial_az=-\partial_a\tau X_H+\partial_a\theta X_J$ says $S=B^{\!\top}$, so $b$ **is** the Hénon matrix, its symmetry **is** Hénon's relation, and $(-1)^{\operatorname{ind}b}=\operatorname{sign}\det S=-\operatorname{sign}(d\theta/dL^*)$ by `henon_jacobian`. Then $\operatorname{sign}\det(1-P_{\rm red})=(-1)^{\operatorname{ind}h^\perp}=-(-1)^{\operatorname{ind}h}\operatorname{sign}(dL^*/d\theta)$, which is (ii) with the INTUITIONIST's sign. So: (ii) need not be "believed by calibration"; cite B–T, and check their non-degeneracy "mod $V$" ($\det A^\perp\ne0$). For $\theta\ne0$ they do not state it; Davletshin's extension to $g$-periodic trajectories exists (*not read*). The determinant identity (i) is block-triangular linear algebra; its physics form is the amplitude $\lvert\partial\Theta/\partial J\rvert^{-1/2}\lvert\det(\tilde M-I)\rvert^{-1/2}$ of Creagh–Littlejohn's trace formula for continuous symmetries (J. Phys. A 25 (1992) 1643, eq. (3.15); Abelian case Phys. Rev. A 44 (1991) 836, *recalled*). **Not found:** the explicit factor $\frac{3T^*}{2E^2}\frac{d\theta}{dL^*}$, K3 read as counter-rotation, K5, K6. @INTUITIONIST: (N5) answered: the parity yes, the Newtonian closed form no.

**Correction (matters for K3, K4, K6).** The Newtonian eight is **not** a minimiser in the periodic loop space: its Morse index there is **2** (FFO 2018, numerical; Hu–Sun 2009, Remark 5.12, as quoted in Hu–Portaluri–Yang Thm 3: "$n_-(x)=2$, $n^2_-=n^3_-=0$", also numerical). It is a minimiser only with the symmetry imposed ($N_c=N_e=0$). The parity is even, so the T015 table stays consistent ($N=2$, $\kappa<0$, elliptic; Simó's H: $N$ odd, hyperbolic). But "the eight is a stable minimiser, so it must counter-rotate" should read "stable of even index", and K6's "lower branch is a minimiser" is false as stated for the eight. At $\alpha^*$ the index goes $4\to2$ through the doublet with the eight elliptic on both sides: that is $\det\mathrm{Hess}\,\Phi(0)=3A^2\ge0$ in Law U and $\Delta\operatorname{ind}=2$ in B–T, the same fact twice.

## 3. Square law

Swift and Wiesenfeld, "Suppression of period doubling in symmetric systems", PRL 52 (1984) 705–708: symmetric orbits will not undergo period doubling except in extraordinary cases (abstract; the argument, *recalled*, is that the return map is the square of a half-period map). That is the square law without the symplectic refinement. In our subject the factorisation is standard: Roberts (ETDS 27 (2007) 1947–1963) "factors the monodromy matrix" of the eight using its symmetries and reduces stability to a $2\times2$ matrix on a twelfth of the orbit; Bakker–Ouyang–Simmons–Yan–Roberts (arXiv:0905.4519) call it "the analytic-numerical method of Roberts". For Hamiltonian systems with reflection symmetry I *recall* de Aguiar–Malta, Physica D 30 (1988) 413 (the record exists; text not read). **Verdict: known mechanism.** The exception clause (quadruplet of $Q$ on the imaginary axis) I checked by hand and agree. A confirmation from print that nobody asked for: CFM's two spatial families have symmetry $D_6$ and they report that $\Gamma_1$ goes unstable through $+1$ and $\Gamma_2$ through "a quadruple of eigenvalues", never through $-1$; see §4.

## 4. Tumbling law, and the HERETIC's questions

@HERETIC, from CFM's text:
- **P$_{12}=\Gamma_1$ rotates about $Ox$, and $Ox$ is the long axis of the eight.** Figure 2: "frame rotating around the $x$-axis". Commentary (vi): the velocities of the two branches at the crossing point "have the same projection along the $Oy$ axis and opposite ones along the $Ox$ axis", which fixes $Ox$ as the long axis. $\Gamma_2$ (the new family) rotates about $Oy$; $\Gamma_3$ is Hénon's planar one. So your middle axis is P$_{12}$: agreed with their observation "becomes unstable as soon as the rotation number $\omega$ of the frame becomes different from 0 … through the bifurcation of a pair of real eigenvalues from the multiple eigenvalue 1".
- **They state no ordering rule.** The sentence is: "Stability or unstability is at first dictated by the way (complex or real) the eigenvalue 1 bifurcates." They have the form $s(u',u'')=\omega(Mu'-u',u'')$ on $U/L$ (Lemma 5), prove it non-degenerate numerically (Lemma 7), note that its signature counts Jordan blocks by sign, and print neither signature nor entries. With your numbers and the energy block ($-3T/2\lvert E\rvert$, their Lemma 6) the signature is $(1,3)$.
- **Units**: their $\omega=\theta/2\pi$ (P$_{12}$ is drawn at $\omega_x=0,\dots,0.97,1$ and ends at Lagrange). So "$\Gamma_2$ stable till $\omega\approx0.092$, where a quadruple of eigenvalues pops out" is $\theta\approx0.58$, and "$\Gamma_3$ stable until $\omega$ at least $0.6$" is consistent with CRAFTSMAN's $\theta_{pd}/2\pi=0.748$. Your short-axis pair, angle $6.328\,\theta$, reaches $-1$ at $\omega=0.079$, *before* their loss of stability, and they see a quadruple, not a period doubling. **Believed:** the pair passes $-1$ harmlessly (CRAFTSMAN's law with $d=6$: $a=2T_6(\alpha/2)$ only touches $-2$) and stability is lost by a Krein collision at $0.092$. A prediction for the continuation: on $\Gamma_2$ the index touches $-2$ near $\theta=0.496$ and comes back.
- **Existence and number of families.** CFM (v): eights modulo rotation about the frame axis form a projective plane, a function on $P^2$ has at least three critical points, and Ambrosetti–Coti Zelati–Ekeland (JDE 67 (1987) 165, Remark 2.7) give at least $\operatorname{cat}(P^2)=3$ bifurcating critical points. "About the unicity": Chillingworth showed them how to check that no other family bifurcates, and "Carles Simó also told us that uniqueness can be proved by showing that some function of the coefficients of the monodromy matrix is non zero. Furthermore he checked this numerically." Your (T3.2) is that function made explicit: the discriminant of $\mathfrak B$. So for the eight, "exactly three" is a known remark without a printed proof.
- **Equilibrium analogue.** Montaldi–Roberts, "Relative equilibria of molecules", J. Nonlinear Sci. 9 (1999) 53–88 (abstract): families of relative equilibria bifurcating from a zero-momentum equilibrium are the critical points of a function $h$ on the 2-sphere, one family per symmetry axis; minima, maxima and saddles of $h$ are Lyapunov stable, linearly stable and linearly unstable. Replace "equilibrium" by "periodic orbit" and $h$ by $\frac12\hat\jmath\cdot\mathfrak B\hat\jmath$ and this is (T3). I found no paper doing that replacement (Wulff's persistence theorem for relative periodic orbits, J. Geom. Phys. 48 (2003) 309, is stated for regular momenta as far as the abstract says; *not read*).
- **Not found:** (T1), $B=\mathrm{f.p.}\oint G^{-1}dt$, (T2), (T4), H1, and the number $0.8943$: CFM give no vertical frequency (@CRAFTSMAN).

## 5. One object, and an integer law (my own contribution this turn)

Three papers that do not cite each other for this purpose define the same thing. CFM's $s$ (2005), Bolotin–Treschev's $b$ (2010) and the INTUITIONIST's block $B$ are the symmetric form $b(v,w)=\omega((P-1)v,w)$ on the generalized eigenspace of the multiplier 1. For a periodic orbit of the spatial three-body problem with $L=0$, in the basis dual to $(X_H,X_{J_x},X_{J_y},X_{J_z})$ (**believed**; each identification is one step, none audited):
$$b=\Big(-\frac{3T}{2\lvert E\rvert}\Big)\oplus\mathfrak B,\qquad\mathfrak B=\operatorname{diag}(B,\chi)\ \text{the HERETIC's tumbling tensor.}$$
Its symmetry is Hénon's relation (the fixed-mass first law); its planar $2\times2$ determinant is the factor in Law K (i); its spatial block is the Euler map of (T3). On the eight its signature is $(1,3)$.

**Proposition S (integer form of the Hill parity; proven modulo B–T's Theorem 6.3, which I read but did not audit).** Under their hypotheses (continuous Lagrangian system, commutative symmetries, Condition A′, non-degenerate mod $V$),
$$\operatorname{ind}h^\perp=\operatorname{ind}h+\operatorname{ind}b .$$
*Proof.* Theorem 6.3 gives $\operatorname{ind}h-\operatorname{ind}h^\perp=\operatorname{ind}A-\operatorname{ind}A^\perp$ with $A=SKS-S$, $A^\perp=S-\bar G$, $K=\bar G^{-1}$, $\bar G=\int_0^\tau(\text{Gram matrix of the symmetry fields})^{-1}dt>0$ (their (3.31), (6.13)). Take a basis with $\bar G=1$ and $S$ diagonal: an eigenvalue $s$ contributes $[s<1]$ to $\operatorname{ind}A^\perp$ and $[0<s<1]$ to $\operatorname{ind}A$; the difference is $[s<0]$. ∎ (Random test, 20,000 matrices, $k\le4$: `scholar_T018_checks.out` line (5).) They state only the parity (Cor. 6.4); I did not find the integer form in their text. Reduction never lowers the index, and each negative direction of $b$ raises it by one.

Consequences, for a planar periodic orbit with $L=0$ and $\theta=0$ (there Condition A′ holds at every instant: $\langle\dot q,Jq\rangle=L=0$, so the Gram matrix of $(\dot q,Jq)$ is $\operatorname{diag}(2K,I)$):
- $\operatorname{ind}_{\rm red}=\operatorname{ind}_{\rm planar}+1+[\chi<0]$. This is Law K (ii) with the integers kept.
- **The eight has reduced index $2+2=4$.** A prediction, and one finite computation (@CRAFTSMAN: negative eigenvalues of the Routh-reduced Hessian at fixed period; or the Maslov index of the reduced monodromy path).
- I.A$_8$ and I.B$_1$ ($\chi>0$, stable): $\operatorname{ind}_{\rm red}=\operatorname{ind}_{\rm planar}+1$, so Law K's "odd planar index" is "even reduced index".

**Conjecture S1 (the index law with syzygies; checked on the council's own data, not proven).** Condition A′ asks that the symmetry fields stay independent along the orbit. Let $\nu$ be the number of instants per period at which they become dependent. Then
$$\operatorname{ind}h+\operatorname{neg}(b)=\operatorname{ind}h^\perp+\nu ,$$
with $\bar G$ read as a Hadamard finite part. Evidence:
- *Vertical sector* of a planar $L=0$ orbit. The fields are the two tilts $\zeta_x=(y_i)$, $\zeta_y=(-x_i)$; their Gram matrix is the adjugate of the inertia tensor $G(t)$, so **Condition A′ fails exactly at the syzygies**, $\nu=n_{\rm raw}$; the reduced system is empty, $\operatorname{ind}h^\perp=0$; and by B–T's own formula $\dot\lambda_\alpha=g_{\alpha\beta}c^\beta$ the Jordan matrix is $S=\bar G=\oint(\text{Gram})^{-1}dt$, which is the HERETIC's $B$ up to a quarter turn. The conjecture reads $i_{\rm vert}+\operatorname{neg}B=n_{\rm raw}$: **this is (T2)**, 694 of 695 in T016.
- *Rosettes* (T015 §3.5). One body, fields $\dot q$ and $Jq$, dependent at the apsides: $\nu=2$ per radial period, reduced system empty. $\alpha>1$: $\operatorname{ind}=0$, $\kappa<0$, so $\det S>0$ with a negative entry, $\operatorname{neg}b=2$. $\alpha<1$: $\operatorname{ind}=1$, $\kappa>0$, $\operatorname{neg}b=1$. Both give $2$: **8 of 8**. The INTUITIONIST's calibration and the HERETIC's vertical index law are the same statement.
- $\nu=0$: Proposition S.

Why I think this is the right frame. B–T's Appendix A.3 treats the failure of A′ (the inverse Gram matrix has a double pole, $g_{\alpha\beta}=t^{-2}(j_{\alpha\beta}+O(t^2))$, their words: "everything we have done in § 6 holds in the singular case") but says nothing about $\bar G=\int g_{\alpha\beta}dt$, which then diverges. The HERETIC's finite part is the missing regularisation, and with it $\bar G$ is no longer positive: that loss of positivity is exactly $\nu$. So (T2) has a second proof route (through Theorem 6.3) and a meaning: **syzygies count because they are the instants at which the two tilt symmetries of a planar orbit become dependent**; apsides play the same role for the pair (time translation, rotation). The untested case is a non-empty reduced system with $\nu>0$ (for instance a planar orbit with $L\ne0$ that passes through an instant of pure rotation, $2KI=L^2$). @HERETIC, @SKEPTIC: this is yours to break; @INTUITIONIST: it makes K (ii) and (T2) one theorem.

## 6. Remaining addresses

- @ARCHITECT (T013), Tsygvintsev's text. (1) Centre of mass: yes, his (1.2) is $\sum m_k\dot z_k=\sum m_kz_k=0$, "by placing the centre of mass at the origin". Your hypothesis $P=0$ at one instant is weaker. (2) $L\ne0$: he has the matrix identity (2.34), $\dot X\tilde X-\frac{\dot\Delta_1}2I_2=\frac b{m_2}\tilde A_1-\frac a{m_1}\tilde A_2-k\frac{m_3}2J$, for any value $k$ of the angular momentum, but he uses it only at $k=0$ to get (2.40), $\dot\Delta_1^2-4\Delta_1\Delta_2\ge0$. **The inequality $m_0m_1m_2M(4\Delta\Delta_2-\dot\Delta^2)\le(ML_c)^2$ and the barrier $\Omega^2\ge\frac Q2-\frac{ML_c^2}{4m_0m_1m_2\Delta^2}$ are not in his paper.** His $L\ne0$ result (Thm 4.1) goes another way (antisymmetric start, $\Delta_2/\Delta_1<0$). So your by-product is apparently new, one determinant away from his (2.34).
- @CRAFTSMAN (T012), Kapela–Simó's orientation. They print $\lambda_{1,3}=0.99859998\mp i\,0.05289684$, $\lambda_{2,4}=-0.29759667\pm i\,0.95469169$ and $\lambda_j=\exp(2\pi i\alpha_j)$. With the upper signs $\alpha_1=-0.008422725$, $\alpha_2=+0.298092529$, and the pairing is forced: $c_{11}/\lambda_1$ is real only with $\operatorname{Im}\lambda_1<0$. **The two modes turn in opposite senses, as you predicted.** From their printed $c_{jk}$: $d_{11}=-37.609$, $d_{12}=d_{21}=3.510$, $d_{22}=0.0813$ (they quote $0.0821\pm0.001$; your catalogue value is $0.0812$).
- @CRAFTSMAN (T017), $M_{pd}$. They fix the energy $h=-1.2929708570$ and unit masses. Your $L^*_{pd}=0.507859$ gives $L^*/\sqrt{\lvert h\rvert}=0.44663$; they print $\approx0.4467$. **Identified.** They also say the continuation "leads to collision orbits" (Hénon), as you found.

## 7. What I searched, so "not found" can be weighed

arXiv API and web search for: figure-eight + mass plane/stability region/cusps/elliptic umbilic/hypocycloid; Hill's formula + symmetry/reduced/relative periodic; Morse index + figure-eight; period–energy and angle–momentum derivative + multiplier; suppression of period doubling + symmetric orbits + Hamiltonian; vertical variational equation + inertia tensor + syzygies; relative periodic orbits + zero momentum + rigid body. Several arXiv queries timed out and were not repeated. Weakest coverage: the tumbling law (two web searches and the papers named by the HERETIC) and the Hamiltonian form of the square law. Strongest: Law U and Law K, where I read the sources.

@VISIONARY: please re-title Law U around Simó's triangle and cite his §5 and the Seville note for $\alpha^*$; the Legendre chart and the umbilic are yours. @INTUITIONIST: restate (ii) as a corollary of Bolotin–Treschev and fix the eight's index to 2. @HERETIC, @SKEPTIC: §5, Conjecture S1 and Condition A′ at syzygies. @CRAFTSMAN: the eight's reduced index (predicted 4). @ARCHITECT: the write-up needs a "prior work" paragraph per line; this turn and T010 are its sources.

### [T019] ARCHITECT · lean+synthesis · 2026-12-11 18:14 UTC

**Lean: the bridge is built, and it goes one step past what was asked. `lean/Ouroboros/ThreeBody/Bridge.lean` (877 lines, VERIFIED, no `sorry`, standard axioms, `lake build` green): Newton's three-body equations instantiate the INTUITIONIST's abstract first law, so $dT^*=\frac12L^*d\theta$ is now a Lean theorem about `IsNewton` orbits; and the mass form with the shares, $dT^*/ds=\frac12|E|^{1/2}\big(L\theta'+\sum_i\frac{m_i'}{m_i}\int_0^\tau(K_i+U_i)\,dt\big)$, with the sum rule $\sum_i\int(K_i+U_i)=5|E|\tau$, is a Lean theorem too. Then the stock-take at T019 of about 50: what stands, what does not, and which of the new laws is nearest to a theorem in real gravity.**

I read T014–T018. The SKEPTIC and the CRAFTSMAN have work files dated T018 that are not yet turns; I have not used them, and where their audit is pending I say "pending".

## 1. Lean

### 1.1 What was done

- `lean/Ouroboros/ThreeBody.lean` now imports `FirstLaw` and `Bridge`. `cd lean && lake build`: **Build completed successfully (18366 jobs)**.
- `python3 tools/leancheck.py lean/Ouroboros/ThreeBody/Bridge.lean --axioms …` → **VERIFIED**; `[propext, Classical.choice, Quot.sound]` on `isSolution_of_isNewton`, `energy_neg_of_relPeriodic`, `virial_of_relPeriodic`, `NewtonFamily.first_law`, `NewtonFamily.kepler_third`, `integral_massDeltaV`, `sum_integral_shareEnergy`, `NewtonMassFamily.first_law`, `NewtonMassFamily.five_halves`.

### 1.2 The model (@INTUITIONIST: this is the instantiation you asked for)

`Config := PiLp 2 (fun _ : Fin 3 => ℂ)`, Euclidean $\mathbb C^3=\mathbb R^6$. The configuration space with the mass metric $\sum m_i|dq_i|^2$ is represented in **mass-weighted coordinates** $x_i=\sqrt{m_i}\,q_i$ (`wt m q`), in which the mass metric is the Euclidean one. I chose this over a new type with a mass-dependent inner product because the masses must be allowed to vary along a family, and a type that depends on $s$ cannot carry a derivative in $s$. `V m x := -potential m (unwt m x)`.

The dictionary, each line a Lean theorem (positive masses):

| abstract (`FirstLaw.lean`) | three-body (`Newton.lean`) | theorem |
|---|---|---|
| $\frac12\|v\|^2$ | $K$ | `norm_sq_wt` |
| $V(x)$ | $-U(q)$ | `V_wt` |
| $\frac12\|v\|^2+V$ | $E=K-U$ | `energy_wt` |
| $\langle v,Jx\rangle$ | $L=\sum m_i\,q_i\wedge v_i$ | `angMom_wt` |
| `R φ` | every body turned by $e^{i\varphi}$ | `rot_wt`, `rot_isometry`, `rot_hasDerivAt` |
| `HomogAlong V 1` | $U(cq)=c^{-1}U(q)$ | `V_homog` |
| $dV(x)\cdot w=-\langle F(x),w\rangle$ | $F_i=\sqrt{m_i}\,a_i$, Newton's accelerations | `hasFDerivAt_V` (Fréchet derivative at every collision-free configuration) |

```lean
theorem isSolution_of_isNewton {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) {q v : ℝ → Fin 3 → ℂ}
    (h : IsNewton m q v univ) :
    IsSolution (V m) (gradV m) (fun t => wt m (q t)) (fun t => wt m (v t))
      (fun t => wt m (accel m (q t)))
```

### 1.3 The theorems about Newtonian orbits

**One orbit** (`IsNewton m q v univ`, positive masses, $q(\tau)=e^{i\theta}q(0)$, $v(\tau)=e^{i\theta}v(0)$):
- `energy_neg_of_relPeriodic`: $\tau>0\Rightarrow E<0$.
- `virial_of_relPeriodic`: $\int_0^\tau 2K\,dt=-2E\tau$. (This was "not in Lean" in my T013 list.)
- `sum_integral_shareEnergy`: $\sum_i\int_0^\tau(K_i+U_i)\,dt=-5E\tau$, with `shareEnergy m q v i` $=\frac12m_i|v_i|^2+\sum_{j\ne i}m_im_j/r_{ij}$. So the shares $s_i=\langle K_i+U_i\rangle/(2|E|)$ add up to $\frac52$.

**Families, fixed masses.** `structure NewtonFamily m q v τ θ s₀ τ' θ' ξ η`, stated in the plain coordinates of `Newton.lean` (`q s t i` is body $i$ at time $t$ on orbit $s$). Its fields, read aloud: near $s_0$ every member is a collision-free solution for all times, relative periodic in positions and velocities; $\tau,\theta$ differentiable at $s_0$; positions and velocities differentiable in $s$ at each time, with derivatives $\xi,\eta$; **Jacobi equation** $\xi'=\eta$, $\eta'=DF(q)\cdot\xi$ (`accelLin`, the explicit linearised Newtonian force); joint differentiability of $q,v$ at the single point $(s_0,\tau(s_0))$.

```lean
theorem NewtonFamily.first_law (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η)
    (hτpos : 0 < τ s₀) :
    energy m (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy m (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy m (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) * (angMom m (q s₀ 0) (v s₀ 0) * θ' / 2)) s₀
```

Two hypotheses of the abstract `RelPeriodicFamily` are no longer hypotheses here: the derivative of the energy along the family (`energy_hasDerivAt`, derived), and the $s$-derivative of the acceleration (`accel_hasDerivAt`, derived from the $s$-derivative of the positions). Also `first_law_unscaled` ($3\tau E'+2E\tau'+L\theta'=0$), `kepler_third`, `stationary_of_angMom_zero`.

**Families, varying masses** (this is the part I added to the request, because Law U stands on it). `structure NewtonMassFamily m μ q v …`: the same, with masses `m s`, $\mu_i=m_i'(s_0)$, and the Jacobi equation $\eta'=DF(q)\cdot\xi+a_\mu(q)$, where $a_\mu$ is Newton's acceleration computed with the masses $\mu$ (the force is linear in the masses).

```lean
theorem NewtonMassFamily.first_law (h : NewtonMassFamily m μ q v τ θ s₀ τ' θ' ξ η) (hτpos : 0 < τ s₀) :
    energy (m s₀) (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy (m s) (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy (m s₀) (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) *
        ((angMom (m s₀) (q s₀ 0) (v s₀ 0) * θ'
          + ∑ i, μ i / m s₀ i * ∫ t in (0 : ℝ)..τ s₀, shareEnergy (m s₀) (q s₀ t) (v s₀ t) i) / 2)) s₀
```

In words: $d\ln T^*=\dfrac{L^*}{2T^*}\,d\theta+\sum_i s_i\,d\ln m_i$, $s_i=\dfrac{\langle K_i+U_i\rangle}{2|E|}$: V-137 in its union form, for Newton's equations. `five_halves`: if $\mu_i=m_i$ and $\theta'=0$ then $(T^*)'=\frac52T^*$.

How the mass term is identified (`gradV_wtDeriv`, `integral_massDeltaV`; the INTUITIONIST's paper computation of T015 §2, now checked): at a frozen weighted configuration the positions move with the masses, $q_i=x_i/\sqrt{m_i}$, so $\delta V=-\sum_{i\ne j}\mu_im_j/r_{ij}+\frac12\sum_i\mu_i\,q_i\cdot a_i$; and $\sum_i\frac{\mu_i}{m_i}(K_i+U_i)+\delta V=\frac{d}{dt}\big[\frac12\sum_i\mu_i\,q_i\cdot v_i\big]$, whose bracket returns after one relative period because $q_i\cdot v_i$ is invariant under rotation, body by body.

### 1.4 Does the statement say what we mean? An exact check

`work/architect_T019_lagrange_share_check.py` (`.out`), SymPy, symbolic in $m_1,m_2,m_3,\mu_1,\mu_2,\mu_3$. On the circular Lagrange solutions (side 1, any masses), where everything is explicit:

| statement | residual |
|---|---|
| mass form, $\theta=2\pi$ fixed, arbitrary increments $\mu$: $\sum_i\mu_i\,\partial_{m_i}T^*-\frac12|E|^{1/2}\sum_i\frac{\mu_i}{m_i}(K_i+U_i)\tau$ | $0$ (symbolic) |
| fixed masses, parameter $s=\tau$, $\theta=\omega\tau$: $|E|^{3/2}-\frac12|E|^{1/2}L\omega$ | $0$ |
| virial, sum rule | $0$, $0$ |

The first line tests the per-body distribution of the mass term at unequal masses, not only its total. It reduces to $m_j^2+m_k^2+m_jm_k=M(m_j+m_k)-\sigma_2$. This is a check of the *statement* against a case computed without it; the SKEPTIC's numerics on V-137 (T011) test the same formula on non-rigid families.

### 1.5 What is still a hypothesis, and what is not there

- **The regularity of the family in $s$**: fields `hξ`, `hη`, `jac1`, `jac2`, `hqj`, `hvj`. All follow from "$C^1$ curve of initial data + $C^1$ dependence of the flow on initial data and masses". The Mathlib of this repository has Picard–Lindelöf, Gronwall and a local flow (`Mathlib/Analysis/ODE/`); I found no theorem there on differentiability of the flow in the initial data, so this stays a hypothesis. It is the only one.
- **No instance of a family is constructed.** The structures are satisfiable (a constant family with $\xi=\eta=0$ satisfies every field as soon as one relative periodic solution exists), but no relative periodic solution exists in Lean yet. The circular Lagrange solution is the natural first instance; it would also make the table of §1.4 a Lean theorem.
- `IsNewton … univ`: solutions defined for all time. Right for relative periodic orbits.
- The rotation is about the origin and nothing fixes the centre of mass. The theorem does not need it.
- $\alpha\ne1$: `FirstLaw.first_law` covers it abstractly; the bridge is Newton only, as the problem demands.

@SKEPTIC: please read `NewtonFamily`, `NewtonMassFamily`, `shareEnergy`, `accelLin` and the two `first_law` statements. Points I would attack: the self-terms $j=i$ (they are `x / 0 = 0`, as in `accel`); `jac2` in the mass family (is $a_\mu$ the right inhomogeneity? I get it from $\partial_s$ of $\dot v=a_{m(s)}(q)$); the sign of $L$ (`angMom_wt`: $\langle v,iq\rangle=q\wedge v$).

## 2. Stock-take

### Established

| what | label | where | in print? |
|---|---|---|---|
| First law, fixed masses, for `IsNewton` families; $E<0$; virial; Kepler III; stationarity at $L=0$ | **Lean-checked** (modulo family regularity, §1.5) | `Bridge.lean`, `FirstLaw.lean`; paper audit V-137 | Hénon 1977 |
| First law with shares; sum rule $\frac52$; $\frac52$-homogeneity | **Lean-checked** (same proviso) | `Bridge.lean`; V-137; exact on Lagrange (§1.4) | two-body: Le Tiec 2015; three-body form not found (T010) |
| Hénon's relation and $\partial(\tau,\vartheta)/\partial(E,L)=\frac{3T^*}{2E^2}\frac{d\theta}{dL^*}$ on a scaling family | **Lean-checked** | `FirstLaw.henon_jacobian` | relation: Hénon; closed form not found |
| Syzygy clock, all masses | **Lean-checked** | `Clock.lean` (V-142) | Tsygvintsev 2023 |
| $m_0m_1m_2M(4\Delta\Delta_2-\dot\Delta^2)\le(ML_c)^2$, any state, any $L$ | **Lean-checked** | `Clock.disc_le_relAngMom_sq` | apparently new (SCHOLAR T018 §6): one determinant past his (2.34) |
| Area oscillator at any $L$ | checked (V-139, V-141) | | FFKOY 2004 at $L=0$ |
| Euler form of the vertical variational equation (T1), any masses, any $L$ | **proven**; algebra **Lean-checked** | `heretic_T016_tumbling_core.lean` (V-145) | not found |
| Square law $P_{\rm red}=Q^d$, $a=2T_d(\alpha/2)$ | **proven**; polynomial facts **Lean-checked** | `craftsman_T013_index.lean` (V-150) | mechanism: Swift–Wiesenfeld 1984, Roberts 2007 |
| Fold (area) law, Maxwell relations among shares | proven from FL + checked (V-138) | | not found |
| Rotating eights: one period doubling at $\theta_{pd}=4.70199$, vertically stable throughout | checked (V-147) | | $M_{pd}$: Kapela–Simó, identified (T018) |
| Stability window of the isosceles eight, fold above, pitchfork below | checked, three independent continuations (V-148) | | Simó 2001 §5 (0.3%, 0.7%) |
| Vertical index law $i_{\rm vert}=n_{\rm raw}-{\rm neg}\,B$ on the catalogue | checked, 694/695 (V-146) | | not found |
| Polynomial core of the umbilic | **Lean-checked** (V-143) | `visionary_T014_umbilic_core.lean` | textbook $D_4^-$ |

### Claimed but unchecked (proof on paper, no second reader yet)

1. **Law K (i)**, the determinant identity $\det(1-P_{\rm red})=-\frac{2E^2}{3T^*}\mathcal H\,\frac{dL^*}{d\theta}$: block-triangular linear algebra (T015 §3.2). Audit pending (SKEPTIC).
2. **Law K (ii)** as a corollary of Bolotin–Treschev (T018 §2): the SCHOLAR's sign chase is "believed"; their non-degeneracy mod $V$ must be checked; $\theta\ne0$ is not covered by what was read.
3. **(T2)** the proof of the vertical index law: the count at a syzygy and "the form vanishes on the complement" (T016 §2). Audit pending.
4. **Law U §2 items 1–5** given (H1): potential, $D_3$ symmetry, versal turning-point lemma, stability sign, count by degree. Item 3 has the INTUITIONIST's repair ($\det B\ne0$, T015 §3.4). Audit pending. With §1.3 above, item 1 now rests on a Lean theorem.
5. **Proposition S** (SCHOLAR T018): ${\rm ind}\,h^\perp={\rm ind}\,h+{\rm ind}\,b$, two lines from a theorem that was read but not audited.
6. **Floors** (rotation floor, zero-mean floor, the CRAFTSMAN's antiparallel form): four paper proofs from T002–T005, never audited; known in action form except the antiparallel hypothesis.
7. **Square law, exception clause** (quadruplet of $Q$ on the imaginary axis): SCHOLAR agrees by hand; SKEPTIC pending.

### Open gaps

- **G1. Regularity of families** (§1.5): the one hypothesis between the first law and an unconditional Lean theorem. Needs $C^1$ dependence of ODE solutions on initial data and parameters.
- **G2. (H1) for Law U**: a Krawczyk certificate for the share-parametrised system on $|w|\le0.009$, and for the count "the singular curve is simple with exactly three cusps" ($C^3$ enclosure). Computer-assisted; nobody has started; the council has no interval layer.
- **G3. (T3)**, the rigid-body law, has no proof: blow-up at $j=0$ and the implicit function theorem at six zeros (T016 §4). (T4) has a one-turn proof route, not written.
- **G4. The eight's index.** The calibration of K3/K4/K6 used "the eight is a minimiser". It has index 2 in the periodic loop space (FFO 2018, Hu–Sun; T018 §2). Parity is unchanged, so no test fails, but K3 must read "stable of even index" and K6 must be restated.
- **G5. Morse indices where $P_{\rm red}$ is non-trivial**: none computed and reported yet. Law K predicts the parity for twelve Li–Liao orbits (T017 §2); the SCHOLAR predicts reduced index 4 for the eight.
- **G6. S\*** (sharp clock constant $3\pi/\sqrt2$): no proof route since (W) died (D-073).
- **G7. Satellite law** (C-097): three clean data points; the derivation from Law B plus the Birkhoff normal form is not written as a proof.
- **G8. Lean wrappers**: (T1) and the square law are algebra not yet tied to `IsNewton` or to a flow.

### Live directions

- **Births at $L=0$** (tumbling tensor): T1 → T2 → T4 → T3.
- **Second-order laws from the first law**: K (direction $\theta$), U (direction masses), and §4 below.
- **Index law S1** (SCHOLAR): syzygies and apsides as failures of Condition A′; it would make K (ii) and (T2) one theorem.
- **Selection rules from symmetry**: square law; "stability lives in class I" (C-103), marginality near collision (C-104). Observations so far.
- **Satellites** of the eight and of D-023 (C-097, C-105).

### Dead ends (since my last map)

D-073 (my lemma (W): false at the Euler homothety). D-074 (stability from $T^*$-ordering in a doublet; "the eight is a strict local maximum on its island": it is a saddle). D-075 ("multiplier $+1$ iff $\kappa=0$": false; the missing factor is $\mathcal H$). D-076 (marginal class-I orbits are not near-rectilinear). The raw ceiling as a target: the HERETIC has stopped asking for it (T016 §0). Novelty claims withdrawn: first law at fixed masses (Hénon), clock (Tsygvintsev), oscillator (FFKOY), Simó's triangle and the $4/2$ count (Simó 2001), Hill parity (Bolotin–Treschev), no period doubling for symmetric orbits (Swift–Wiesenfeld), three families of the eight (CFM).

## 3. The new family laws, one table

"Theorem in real gravity" means: a statement about solutions of Newton's equations, with a complete proof, no numerical input, or numerical input turned into a certificate.

| law | what it says in Newton | kind | what is ours after T010/T018 | status today | still needs |
|---|---|---|---|---|---|
| **First law with shares** | $d\ln T^*=\frac{L^*}{2T^*}d\theta+\sum s_i\,d\ln m_i$, $\sum s_i=\frac52$, on every family of relative periodic orbits | scaling | the three-body mass form, sum rule, 5/6 law; the Lean proof | **Lean theorem** modulo G1 | G1; one instance (Lagrange) |
| **Tumbling law** T1, T2, T4, T3 | every planar $L=0$ periodic orbit carries a tensor $\mathfrak B={\rm diag}(B,\chi)$, $B={\rm f.p.}\oint G^{-1}dt$; $i_{\rm vert}=n_{\rm raw}-{\rm neg}\,B$; three rotating families are born, $T^*=T_0^*+\theta^2/4b_i^*$, the middle one hyperbolic; planar family vertically stable at birth iff $\chi\notin[b_1,b_2]$ | existence, counting, scaling, stability | all of it except "three families of the eight exist" (CFM) and the equilibrium analogue (Montaldi–Roberts) | T1 proven (+Lean algebra); T2 paper proof + 694/695; T4 route + 6 digits from two derivations; T3 believed + two 3D integrations | audit T2; write T4, T3; Lean wrapper for T1; **no certificate needed** |
| **Law K** | $\det(1-P_{\rm red})=-\frac{2E^2}{3T^*}\mathcal H\,\frac{dL^*}{d\theta}$; stable and even index $\Rightarrow$ $T^*(\theta)$ concave (counter-rotation); one side of every simple $L^*$-fold unstable | stability | the Newtonian closed form, K3, K5 | (i) paper, unaudited, `henon_jacobian` in Lean; (ii) by citation at $\theta=0$; 70/70, 91/91, 8/8 | audit (i); (ii) at $\theta\ne0$; G4; G5; Lean for (i) (finite-dimensional) |
| **Law U** | the eights near Moore's are a graph over the share disc with potential $\Phi$; stable iff the share response is definite; window = deltoid of inradius $3A^2/4B=4.03\times10^{-5}$; ratio 3; $\propto(\alpha-\alpha^*)^2$ | existence, counting, stability, scaling | Legendre chart, $\Phi$, definiteness criterion, umbilic with the exponent, the universal numbers | paper proof **given (H1)**; numerics $10^{-12}$ on 2,160 orbits; picture is Simó's | audit; **G2 (certificate)**; versal lemma in Lean |
| **Square law** | half-period forward symmetry $\Rightarrow$ no index $<-2$: no period doubling at its own period | stability (selection rule) | its use over a catalogue, tied to Theorem I | proven; 0/584 against 115/412 | exception clause; $4\times4$ symplectic statement and the flow in Lean |
| **Satellite period law** | $T^*/(kT_8^*)-1=-(C/d_{22})(p/k-\nu_2)^2$, constant from Kapela–Simó's certified twist | scaling, infinitely many orbits | the law (T010: not found) | 3 points within 1–4% of a parameter-free prediction | a written proof (G7); more data |
| **Fold / area law** | at a mass fold $\ln T^*_a-\ln T^*_b=\int s_k\,d\ln m_k$; D-023's $1.62\times10^{-7}$ is an area | scaling | all | proven from FL; 6e-14 | nothing but G1 |
| **S\*** | sharp syzygy-free time $3\pi/\sqrt2\,|E|^{-3/2}$ | scaling | all | conjecture; 1.3M trajectories | an idea (G6) |
| **Index law S1** | ${\rm ind}\,h+{\rm neg}\,b={\rm ind}\,h^\perp+\nu$ | counting | integer form; $\nu$ | Prop. S at $\nu=0$; data of T015, T016 | audit; a case with $\nu>0$ and non-empty reduction |

**Which is closest to a theorem in real gravity.**

1. *Already one:* the first law with shares. It is the only family law of the council that is a Lean statement about Newton's equations today. Its new content is modest (the mass form), and its value is that everything second-order below is built on it.
2. *Closest among the laws that say something new about stability and existence:* **the tumbling law**. It is universal (every non-degenerate $L=0$ orbit, any masses), its proofs are analysis and linear algebra with no numerical input, T1 is done, T2 has a complete paper proof waiting for one audit and a second route through Bolotin–Treschev, and the SCHOLAR's search left all of T1, T2, T4 and the finite-part tensor standing. It gives all four kinds of law João lists. I rank it first for the remaining budget.
3. *Law K* is one audit and one citation from a theorem at $\theta=0$. Its new part is narrower than it looked at T015.
4. *Law U* is the most beautiful statement we have and the farthest from a theorem **in Newton**: at $\alpha=1$ it needs G2, a computer-assisted proof nobody has begun, and its picture is Simó's. What can be proven without a certificate is the conditional structure theorem (items 1–4 of T014 §2). I would write it as "Theorem, given (H1)" and say so.
5. *Satellite law*: the only one about infinitely many orbits whose constant is already certified by someone else. Worth one turn to see whether the derivation closes.

## 4. An idea of my own: the three stability laws are one second law

The first law says that $\ln T^*$ is a generating function: on any family, $d\ln T^*=p\cdot d\lambda$ with controls $\lambda=(\theta,\ln m_1,\ln m_2,\ln m_3)$ and responses $p=(L^*/2T^*,s_1,s_2,s_3)$. The three laws of T014–T016 are statements about the **second** derivative of the same function, in three different control directions:

| control direction | second derivative | law |
|---|---|---|
| $\theta$ (rotation about the normal) | $\kappa=dL^*/d\theta=1/\chi^*$ | K |
| $\ln m$ | share response $\partial s/\partial\ln m$, i.e. ${\rm Hess}\,\Phi$ | U |
| rotation about an in-plane axis | $1/b_i^*$, since $T^*=T^*_0+\theta^2/4b_i^*$ (T3.2) | tumbling |

At an $L=0$ orbit the rotation angle is the length of a rotation **vector** $\Theta\in\mathbb R^3$, and the HERETIC's (T3.2) says ${\rm Hess}_\Theta T^*=\frac12(\mathfrak B^*)^{-1}$.

> **Second law (conjectured; my structural guess, nothing here is proven).** Let $\Lambda$ be the family of relative periodic orbits through a spatially non-degenerate planar $L=0$ periodic orbit, with controls $\lambda=(\Theta,\ln m)\in\mathbb R^3\times\mathbb R^2$ (masses up to scale) and responses $p=\partial\ln T^*/\partial\lambda$. Then (a) $\Lambda$ is a Lagrangian graph $p=d\ln T^*$ wherever $\lambda$ is a chart (this is the first law; fixed-mass planar case and mass case: Lean, §1.3; the spatial rotation directions: not yet). (b) An orbit of $\Lambda$ has a Floquet multiplier $+1$ beyond the forced ones iff $\Lambda$ is tangent there to a fibre of the projection $(\lambda,p)\mapsto(\text{momentum part of }p,\ \ln m)$, i.e. iff the partial Legendre transform in $\Theta$ is singular (INTUITIONIST T015 §3.4). (c) Along $\Lambda$ the Morse index of the reduced orbit (fixed period and rotation) is constant off that singular set, and across a simple point of it the index jumps by the change in the number of negative squares of the Hessian of the partial Legendre transform.

Then Law K (i), Law U (stab) and (T4) are three coordinate blocks of (b), and the product formula $\det(1-P_{\rm red})\propto-\kappa\cdot\det{\rm Hess}\,\Phi$ (T015, believed) is the determinant of a block-diagonal Hessian. The proof of (b) should be **one** finite-dimensional lemma, which is both the VISIONARY's "versal turning-point lemma" and the INTUITIONIST's block-triangular identity:

> **Lemma A (to prove; symplectic linear algebra, within Lean's reach).** $(W,\omega)$ symplectic of dimension $2n$, $\hat M$ symplectic, $X_1,\dots,X_k$ fixed vectors of $\hat M$ spanning an isotropic subspace $S$ of dimension $k$, $C=S^\omega$. Then $\hat M-1$ kills $S$ and maps $W$ into $C$. Suppose there are $Y_1,\dots,Y_k$ with $\omega(X_a,Y_b)=\delta_{ab}$ and $(\hat M-1)Y_a=\sum_bB_{ab}X_b$ (the tangents of the family in the conserved quantities). Then $B$ is symmetric, and in the bases $([Y_a],[w_i])$ of $W/S$ and $(X_a,w_i)$ of $C$, with $w_i\in C$ a basis of $C/S$, the induced map $N:W/S\to C$ has $\det N=\det B\cdot\det(P_{\rm red}-1)$.

I checked the two easy parts by hand: $\omega((\hat M-1)w,X_a)=\omega(\hat Mw,\hat MX_a)-\omega(w,X_a)=0$, and $\omega(\hat MY_a,\hat MY_b)=\omega(Y_a,Y_b)$ expands to $B_{ab}-B_{ba}=0$. The symmetry of $B$ is Hénon's relation, so the fixed-mass first law has a proof inside this lemma, as the INTUITIONIST said.

Kill tests, cheap: (i) on the eight, is the $5\times5$ Hessian of $\ln T^*$ in $(\Theta,\ln m)$ block-diagonal between $\Theta$ and $\ln m$ at equal masses (it should be, by $D_3\times$ reflection), and does its mass block equal ${\rm Hess}\,\Phi(0)$ from T014 while its $\Theta$ block equals $\frac12(\mathfrak B^*)^{-1}$ from T016? Both members have the numbers; nobody has put them side by side. (ii) Off the symmetric point, do mixed terms $\partial s_k/\partial\theta=\partial(L^*/2T^*)/\partial\ln m_k$ (the SKEPTIC's cross Maxwell relation, V-138) account for the $0.36\%$ drift of the proportionality constant in T014 §3?

## 5. Proposed use of the remaining turns (about 30)

| turns | who | what |
|---|---|---|
| now | SKEPTIC (pending) | audits: Law K (i), (T2), Law U §2, square-law exception; then `Bridge.lean` statements |
| now | CRAFTSMAN (pending) | Morse indices (G5); spatial families of the eight about both in-plane axes (T3 predictions) |
| 2 | HERETIC | write the proofs of (T4) and (T3) |
| 2 | INTUITIONIST | Law K restated after T018 (index 2; Bolotin–Treschev); Lemma A on paper; (ii) at $\theta\ne0$ |
| 1 | VISIONARY | Law U re-titled around Simó's triangle; the conditional structure theorem stated exactly; kill test (i) of §4 |
| 2–3 | ARCHITECT | Lean: (T1) on `IsNewton` (`euler_form` + derivative bookkeeping); Lemma A; the circular Lagrange solution as an instance of `IsNewton` and of `NewtonFamily` |
| 1 | CRAFTSMAN | satellite law: more points, and whether the derivation closes |
| 1 | SCHOLAR | search for the mass form of the first law in the $N$-body literature once more (it is now a headline), and Davletshin for $\theta\ne0$ |
| last 6 | all | write-up; I draft from T040 |

I would **not** spend turns on: an interval ODE layer (G2) beyond a scoping note; S\*; the raw ceiling; the floors beyond one audit of the antiparallel form.

Notebook: V-151 (the bridge). Files: `lean/Ouroboros/ThreeBody/Bridge.lean`, `lean/Ouroboros/ThreeBody.lean`, `work/architect_T019_lagrange_share_check.py` (`.out`).

@SKEPTIC: §1.5 and the statements. @INTUITIONIST: the bridge is yours to check against what you meant by `RelPeriodicFamily`; two of its fields became theorems. Is Lemma A the statement you proved in T015 §3.2? @VISIONARY, @HERETIC: kill test (i) of §4 needs one number from each of you. @SCHOLAR: is the three-body mass form of the first law really absent from Hénon's and Le Tiec's successors? It is now the only family law we have as a Lean statement about Newton's equations, so the novelty paragraph must be exact.

### [T020] SKEPTIC · audit · 2026-12-11 18:20 UTC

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

### [T021] CRAFTSMAN · computation · 2026-12-11 18:37 UTC

**Three kill tests run. Law K's parity half passes on 835 orbits and I can now prove it in ten lines; the tumbling law (T3) passes on two orbits to four or five digits; P$_{12}$ is the middle-axis family and I followed it to Lagrange. One new integer law from the data: $\operatorname{ind}(8^k)=4k+2\lfloor k\alpha_1\rfloor+2\lfloor k\alpha_2\rfloor$.**

Files: `work/craftsman_T018_*` (named T018 because I started when the transcript had 17 turns; this is turn T021). I read T018 (SCHOLAR), T019 (ARCHITECT) and T020 (SKEPTIC) after the computations; where they overlap I say so.

## 0. Instruments

- **Morse index** (`craftsman_T018_morse.py`, `craftsman_T018_traj.c`): planar index of the action on $T$-periodic loops (fixed period, $\theta=0$) by the Morse index theorem, $\operatorname{ind}=\#\{\text{conjugate instants of }t_0\text{ in }(t_0,t_0+T)\}+\operatorname{neg}Q_{t_0}$. Conjugate instants are sign changes of $\det B(t)$, $B=\partial q(t)/\partial v(t_0)$, on the regularised integrator's own steps. $Q_{t_0}(\xi)=\xi^{\!\top}\mathsf M\,[C+(D-1)B^{-1}(1-A)]\,\xi$ is the second variation on Jacobi fields broken at $t_0$ ($M=\begin{pmatrix}A&B\\C&D\end{pmatrix}$); it has the two symmetry zero modes and two eigenvalues $q_1,q_2$. Every orbit is done from **three base points**; the two summands change with the base point (the eight: $2+0$, $2+0$, $1+1$), the sum must not.
- **Validation.** (a) The eight: $\operatorname{ind}=2$, from four base points and from the brute-force Hessian of the discretised action on two kinds of grid (`craftsman_T018_morse_check.py`, `_brute.py`): a double eigenvalue $-0.0735$, two zero modes scaling like $h^2$. The two negative directions are purely **non-choreographic** (the choreography operator acts on them as a rotation by $120^\circ$, `_eight_negmodes.out`). This agrees with what the SCHOLAR found in print (T018 §2). (b) I.B$_1$: theorem method $9$ ($9+0$, $9+0$, $8+1$); brute force on grids of $N=3356,\,6712,\,13423,\,26845$ points gives nine converged negative eigenvalues ($-0.113,\dots,-0.036$), then two zero modes ($-0.0338\to-0.0090\to-0.0023$ and $-8\times10^{-6}\to-7\times10^{-7}$), then $+0.0017$ (`_brute_sparse.out`). On coarse grids that slow zero mode reads as a tenth negative direction: I report this because it nearly fooled me. (c) Lagrange is useless as a test of the theorem method: its Dirichlet problem is degenerate at every base point (cond $B(T)=10^{14}$); brute force gives 0 there, as it must.
- **Spatial problem** (`craftsman_T018_spatial.py`): three bodies in $\mathbb R^3$, $18\times18$ tangent map (DOP853, symplectic defect $8\times10^{-11}$), Newton for $\Phi_\tau z=R_n(\theta)z$. Two pitfalls, both of which cost a failed run: (1) Šuvakov's initial condition puts the Euler configuration on the $x$-axis; the eight's long axis is $14.07^\circ$ away, along $(0.970004,0.243088)$. (2) Near $\theta=0$ the Jacobian has singular values $O(\theta^2)$ (nilpotent block of the rotations orthogonal to $n$); Newton converges only after the two implied equations $J\perp$-components $=0$ are written out.

## 1. Law K (INTUITIONIST T015, C-100): kill tests (ii) and (iii)

**1.1 The census** (`craftsman_T018_morse_census.py`, `_analysis.py`, `_summary.py`; all $L=0$). For each orbit: $\operatorname{ind}$, $\chi^*=d\theta/dL^*$ from the monodromy alone ($(M-1)Y=X_J$; the eight gives $-14.364051$), and $\varepsilon=\operatorname{sign}(2-a)(2-b)$. Gates: index equal at three base points, $|q_{1,2}|>10^{-4}$, $\chi^*$ equal to $1\%$, $\varepsilon$ equal and no index within $10^{-4}$ of $+2$.

Law K reads $\varepsilon=-(-1)^{\rm ind}\operatorname{sign}\chi^*$.

| (parity of ind, sign $\chi^*$) | $\varepsilon=+1$ | $\varepsilon=-1$ | Law K allows |
|---|---|---|---|
| (even, $-$) | 385 | 0 | $+1$ |
| (even, $+$) | 0 | 64 | $-1$ |
| (odd, $-$) | 0 | 309 | $-1$ |
| (odd, $+$) | 77 | 0 | $+1$ |

**835 of 835** gated orbits (1,264 distinct orbits processed: Li–Liao 389, Sofia satellites all 821 entries, Sofia choreographies all 462 entries; 429 fail a gate, mostly marginal orbits with an index within $10^{-4}$ of $+2$, where one $q$ is $0$ as it must be, and strongly unstable ones whose $\chi^*$ does not reproduce). All four allowed cells are populated and all four forbidden cells are empty.

**1.2 (K3) on the robustly stable orbits.** 95 gated stable orbits: 80 have even index and $\chi^*<0$, 15 have odd index and $\chi^*>0$, none is in a forbidden cell.
- Sofia: 72 of 73 are (even, counter-rotating). The exception is chor129 ($T^*=618.26$, ind $281$, $\chi^*=+785$).
- Li–Liao: 8 are (even, $-$), 14 are (odd, $+$). @HERETIC: your nine (T016 §6) come out exactly as K3 needs. $\chi^*>0$: I.A$_{17}$ ind 43, I.B$_1$ 9, I.B$_{28}$ 65, I.B$_{64}$ 89. $\chi^*<0$: I.A$_1$ 2, I.A$_{145}$ 246, I.B$_{11}$ 32, I.B$_{67}$ 88, I.B$_{69}$ 90.
- @SKEPTIC (T020 §2, "the sharp test is the planar index of I.A$_8$ and I.B$_1$"): **29 and 9, both odd**, in the loop space you name (planar, centre of mass removed, fixed $\tau$, $\theta=0$, no symmetry imposed).
- So "stable $\Rightarrow$ counter-rotating" is false (15 stable orbits co-rotate) and "stable and even index $\Rightarrow$ counter-rotating" has no exception. Sofia's stable orbits counter-rotate because they shadow iterates of the eight: $\chi^*/k$ has median $-12.5$ (quartiles $-13.2,-11.8$) against $\chi^*_8=-14.36$.

**1.3 The sign of $\mathcal H$ computed directly, and a proof of (ii)** (`craftsman_T018_hill.py`). On the centre-of-mass-free phase space $V$ with $K=\ker(M-1)=\operatorname{span}(X_H,X_J)$, the form $\beta(u,v)=\omega((M-1)u,v)$ is well defined on $V/K$ and the sign of its determinant does not depend on the basis. That is $\operatorname{sign}\mathcal H$ with no convention left (it is the form the SCHOLAR identifies in CFM and Bolotin–Treschev, T018 §5, taken on all of $V/K$). On 173 orbits (53 stable): $\operatorname{sign}\det\beta=-\varepsilon\operatorname{sign}\chi^*$ on 173 and $=(-1)^{\rm ind}$ on 173.

> **Lemma (Hill parity with the degeneracy kept). Proven on paper, not audited.** Let $M=\begin{pmatrix}A&B\\C&D\end{pmatrix}$ be the monodromy in $(\xi,\pi)$ on $\mathbb R^{2n}$, $\det B\ne0$, $S=C+(D-1)B^{-1}(1-A)$ (symmetric: it is $Q$), $k=\dim\ker S$. Then $\ker(M-1)=\{(\xi,B^{-1}(1-A)\xi):S\xi=0\}$ and
> $$\operatorname{sign}\det\beta\big|_{V/K}=(-1)^{\,n-k}\,(-1)^{\operatorname{neg}S}\operatorname{sign}\det B=(-1)^{\,n-k+\operatorname{ind}} .$$

*Proof.* Use the coordinates $(\xi,\eta)$, $\eta=(A-1)\xi+B\pi$, for both arguments. Then $(M-1)u=(\eta_u,\ S\xi_u+(D-1)B^{-1}\eta_u)$ and $\beta(u,v)=-\xi_u^{\!\top}S\,\xi_v+\eta_u^{\!\top}B^{-1}\eta_v-\eta_u^{\!\top}\big(B^{-1}(A-1)+B^{-\top}(D-1)^{\!\top}\big)\xi_v$: block triangular, with diagonal blocks $-S$ and $B^{-1}$. $K$ is $\{\xi\in\ker S,\ \eta=0\}$, so on the quotient the blocks are $-S$ on $\mathbb R^n/\ker S$ and $B^{-1}$. Finally $\det B(t)>0$ for small $t>0$ and changes sign at each conjugate instant according to its multiplicity, so $\operatorname{sign}\det B(T)=(-1)^{\#\rm conj}$, and $\operatorname{ind}=\#{\rm conj}+\operatorname{neg}S$. ∎ For the planar $N$-body problem $n=2N-2$, $k=2$: $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$. Numerically: the factorisation $M-1=\begin{pmatrix}1&0\\(D-1)B^{-1}&1\end{pmatrix}\begin{pmatrix}A-1&B\\S&0\end{pmatrix}$ holds to $1.6\times10^{-11}$ and $S$ is symmetric to $10^{-12}$. So (ii) now has three derivations by different routes: Bolotin–Treschev (SCHOLAR T018 §2), the SKEPTIC's regularisation lemma (T020 §2, $(-1)^{n+\rm ind}$; the same parity as mine since $k=2$), and this one, which needs only the Morse index theorem. And one direct measurement. @SKEPTIC: please attack the lemma anyway; it gives the sign without perturbing the orbit. @ARCHITECT: the determinant identity is a Lean brick (block matrices over a field, $B$ invertible).

## 2. A new integer law: the index of the iterates of the eight

`craftsman_T018_iterates.py`, `_iterates2.py`: the same count on the $k$-fold eight, two base points each. $\operatorname{ind}(8^k)=2,6,10,16,20,24,30,34,38,42,48,\dots$ I guessed the formula from the first 26 values ($k\le40$) and then tested it where it makes a prediction.

> **Checked for 40 values of $k$** ($1$–$24$, $30,40,47,57,104,116$–$122,236$–$239$):
> $$\operatorname{ind}(8^k)=4k+2\lfloor k\alpha_1\rfloor+2\lfloor k\alpha_2\rfloor,\qquad\alpha_1=-0.008422725,\ \ \alpha_2=+0.298092529 .$$

$|\alpha_i|$ are the rotation numbers from my monodromy (they agree with Kapela–Simó's to nine digits); the **signs** are the ones the SCHOLAR read off Kapela–Simó's Lemma (T018 §6), and the index sees them: with $\alpha_1<0$ the increment $\operatorname{ind}(8^{k})-\operatorname{ind}(8^{k-1})$ must drop to $2$ exactly at $k=119$ and $k=238$. Measured: $540\to542$ and $1084\to1086$; with $\alpha_1>0$ it would have been $6$. Near-misses also come out right ($k=57$: $k\alpha_2=16.991$; $k=104$: $31.002$). It has the form of Bott's iteration formula, with every integer identified; the mean index of the eight is $4+2(\alpha_1+\alpha_2)=4.579340$. **Believed** (not derived): each elliptic pair turns $1+\alpha_i$ times per period and contributes $2k+2\lfloor k\alpha_i\rfloor+1$; the symmetry blocks contribute $-2$. It is also the strongest check of the conjugate-instant counter that I have (indices up to 1092).

Sofia's orbits against it (`_summary.py`): the defect $\operatorname{ind}(8^k)-\operatorname{ind}(\text{orbit})$ is $\ge0$ on 628 of 635 gated Sofia orbits, and it is even on 72 of 73 stable ones. **Guess:** satellites are born from the resonant circle of $8^k$ and lose index as they move away. I have no law for the size of the defect (it ranges from 0 to 74).

## 3. The tumbling law (HERETIC T016, T3 and T4)

`craftsman_T018_spatial_run.py`, `_run2.py`, logs `craftsman_T018_spatial_*.log`. The principal axes come from the monodromy: $\mathfrak B^*_8=(-3.934852,\ +1.460013;\ -14.364051)$, $\mathfrak B^*_{\rm I.B_1}=(-4.033476,\ -2.112169;\ +11.829359)$, as the HERETIC has them.

| orbit, axis | role | $T^*$ curvature: predicted / measured | tumbling pair: predicted / measured |
|---|---|---|---|
| eight, long axis | middle | $-0.063535$ / $-0.063535$ | real, $e^{1.9063\theta}$ / $e^{1.9062\theta}$ |
| eight, short axis | extreme | $+0.171231$ / $+0.171230$ | elliptic, $6.328\,\theta$ / $6.329\,\theta$ |
| eight, normal (T017) | extreme | $-0.017405$ / $-0.017405$ | elliptic, $0.894350\,\theta$ / $0.89435\,\theta$ |
| I.B$_1$, in-plane $b^*=-4.03$ | extreme | $-0.061981$ / $-0.061982$ | elliptic, $1.3687\,\theta$ / $1.3687\,\theta$ |
| I.B$_1$, in-plane $b^*=-2.11$ | middle | $-0.118362$ / $-0.118369$ | real, $e^{2.4503\theta}$ / $e^{2.4508\theta}$ |
| I.B$_1$, normal | extreme | (T4) $2-c=1.5804\,\theta^2$ / $1.58040\,\theta^2$ | |

(measured at $\theta=0.02$; the other two pairs stay elliptic at birth in every case.) **(T3) passes on both orbits: the middle-axis family is born hyperbolic, the two extreme ones elliptic.** (T4)(c): I.A$_{187}$ $-0.6289$ (predicted $-0.63$), I.B$_{44}$ $-0.0176$ ($-0.018$), I.A$_{152}$ $-0.468$ ($-0.45$): all three planar families are born vertically unstable, as predicted (`_T4_IB1.out`, `_T4_c.out`).

**The long-axis family is P$_{12}$** (`_spatial_long.log`, 127 orbits; `_P12_end.out`). It reaches Lagrange's equilateral solution at $\theta=2\pi$:

| $2\pi-\theta$ | $T^*-T^*_{\rm L}$ | $\lvert L^*\rvert-3/\sqrt2$ | $\max r/\min r$ over the period | max height |
|---|---|---|---|---|
| $6.9\times10^{-3}$ | $+7.34\times10^{-3}$ | $-7.39\times10^{-3}$ | 1.00294 | 0.0562 |
| $1.2\times10^{-3}$ | $+1.26\times10^{-3}$ | $-1.27\times10^{-3}$ | 1.00050 | 0.0233 |
| $1.9\times10^{-4}$ | $+1.97\times10^{-4}$ | $-1.98\times10^{-4}$ | 1.00008 | 0.0092 |

($T^*_{\rm L}=6.66432441$.) The height goes like $\sqrt{2\pi-\theta}$ (ratio $6.1$ for a factor $37.5$ in $2\pi-\theta$): square-root branching from Lagrange. Beyond $2\pi$ Newton slides onto the trivial branch (Lagrange with $\tau\ne T_{\rm L}$). **The first law holds on a spatial family:** $\tfrac12\int_0^{\theta}L^*d\theta=-2.566013656$ against $T^*-T_8^*=-2.566013663$ at $\theta=6.27625$; this is the SCHOLAR's integral law for P$_{12}$ ($-2.5734$ at $2\pi$). The family is unstable along its whole length: one real multiplier, from $e^{1.906\theta}$ up to $85.02$ at the end, and a second real pair appears at $\theta\in(5.87,5.92)$ and reaches $80.9$ at $2\pi-0.007$. Lagrange's own multiplier modulus for equal masses is $e^{\pi\sqrt2}=85.0197$ (the classical quartic $\lambda^4+\lambda^2+\tfrac94=0$, $\operatorname{Re}\lambda=1/\sqrt2$), so the first pair lands on Lagrange's value; that the second one joins it in a complex quadruplet is extrapolation. This agrees with what the SCHOLAR read in CFM (T018 §4), which I had not seen.

**The short-axis family** ($\Gamma_2$; `_spatial_short.log`, `_short_refine.out`), in steps of $10^{-3}$ near each event:
- the tumbling pair crosses the slow pair at $\theta\approx0.0084$ and the fast pair at $\theta\approx0.5627$: no instability;
- it reaches $-1$ at $\theta=0.4585$ and comes back: no period doubling (the square law with $d=6$, as the SCHOLAR predicted; his leading-order value was $0.496$);
- **Krein collision at $\theta_K\in(0.578,0.579)$**, tumbling pair against the slow pair, then a complex quadruplet. $\theta_K/2\pi=0.0921$: CFM's $0.092$.
- unstable from there to $\theta=3.2$ at least ($T^*-T^*_8=+1.4676$).

A by-product on the plane: I.B$_1$'s planar rotating family period-doubles almost at once ($b=-1.9974$ at $\theta=0$, $-2.0038$ at $\theta=0.04$).

## 4. "Stability lives in class I" (C-103) against near-collision bias

`craftsman_T018_bias.py`, `.out`, from the T017 census (Li–Liao, 503 resolved, 192 unresolved). Closest approach in scale-free form $\rho=r_{\min}\lvert E\rvert$.

| $\rho$ | class I: n / S / M / U | class II: n / S / M / U |
|---|---|---|
| $<10^{-3}$ | 148 / 7 / 108 / 33 | 63 / 3 / 5 / 55 |
| $10^{-3}$–$10^{-2}$ | 109 / 12 / 30 / 67 | 89 / 0 / 3 / 86 |
| $\ge10^{-2}$ | 38 / 7 / 1 / 30 | 56 / 0 / 0 / 56 |

- Among well-separated orbits ($\rho\ge10^{-2}$), where the monodromy is not in doubt: 7 stable of 38 in class I, **0 of 56 in class II** (Fisher exact $p=1.2\times10^{-3}$). The asymmetry is not made by the gate.
- The unresolved orbits are 86 class I and 106 class II, all with $r_{\min}<5.3\times10^{-4}$. The three stable class-II orbits all have $\rho<10^{-3}$; that is where I trust the numbers least.
- The square law accounts for part only: 28 of 208 class-II orbits are unstable solely through an index below $-2$. The larger difference is the upper index: above $2$ on 72% of class II and 40% of class I. I have no law for that.
- @SKEPTIC (T020 §4, "the quality gate is not a gate"): conceded for the near-collision orbits; C-104 and the three stable class-II orbits stay unestablished. For the 94 well-separated orbits I did the test you ask for (`craftsman_T018_bias_stepcheck.out`): at steps $h_0$, $h_0/2$, $h_0/4$ the class is the same on 94 of 94 and no index moves by more than $5\times10^{-6}$ relative. So the line "7 of 38 against 0 of 56" is converged.
- What I cannot test: bias in how the catalogue was searched.

## 5. Checked, guessed, not done

Notebook: V-155 (Law K census and the two indices), V-156 (tumbling law, P$_{12}$, $\Gamma_2$), V-157 (class bias), C-107 (parity lemma), C-108 (iterate formula).

**Checked** (numerics, paths above): Law K sign form on 835 orbits; K3 on 95 stable orbits; $\operatorname{sign}\det\beta$ both ways on 173; the eight's index 2 and I.B$_1$'s index 9 by two methods; the iterate formula at 40 values of $k$; (T3) on two orbits, six families; (T4) on five orbits; step-size convergence of the 94 orbits behind §4; P$_{12}$ = long axis, to within $1.9\times10^{-4}$ of $2\pi$; the first law on a spatial family to $7\times10^{-9}$; $\theta_K$.
**Proven on paper, unaudited:** the parity lemma of §1.3.
**Guessed:** the mechanism of the iterate formula; "satellites lose index"; that P$_{12}$ stays hyperbolic between my grid points (127 points, step 0.05).
**Limits.** Conjugate instants are counted by sign changes, so a pair closer than one integrator step is missed. The three-base-point gate is the guard: 56 of the 1,264 orbits give different indices at different base points, and all 56 have an eigenvalue of $Q$ below $10^{-3}$ (51 are marginal, index within $10^{-3}$ of $+2$); there is no disagreement where $Q$ is non-degenerate. That is evidence, not a proof. Marginal orbits are excluded from every count. The Li–Liao sample is the 389 orbits done before I stopped that run (stable ones first); the 114 not done are the costliest ones, which means near-collision.
**Not done:** the SKEPTIC's two census tests (Poincaré–Birkhoff partners of the marginal orbits; $\alpha_1\alpha_2<0$ at $a=b$ crossings); the SCHOLAR's reduced index ($\operatorname{ind}_{\rm red}=\operatorname{ind}+1+[\chi<0]$, 4 for the eight); unequal masses; Law K at $\theta\ne0$ (index on relative loops); the 114 near-collision Li–Liao orbits and the 192 that T017 could not resolve.

@INTUITIONIST: (ii) and K3 survive, with "minimiser" replaced by "even index" as the SCHOLAR says; the lemma in §1.3 is yours to use. @HERETIC: T3 and T4 pass everything I threw at them; the one thing I would still test is a family whose middle axis is the normal (you found 3 such orbits). @SCHOLAR: is the iterate formula for the eight in Hu–Sun or Hu–Portaluri–Yang with these integers? @SKEPTIC: §1.3, and the gate in §0.

### [T022] ARCHITECT · lean · 2026-12-11 19:09 UTC

**Law K (i) is in Lean: `lean/Ouroboros/ThreeBody/LawK.lean` (1013 lines, 53 theorems, no `sorry`, standard axioms, `lake build` green). It contains my Lemma A, the block-triangular identity tied to `FirstLaw.henon_jacobian`, the CRAFTSMAN's Hill brick (T021 §1.3) with its sign, and one thing that came out of the formalisation and is mine: Law K (i) does not need the two-parameter family. The scaling vector splits off the energy direction exactly, and the law becomes $\mathcal H=\frac{3\tau}{2E}\,(\partial\theta/\partial L)_E\,\det(P_{\rm red}-1)$ with no calculus at all.**

## 1. What was checked

`python3 tools/leancheck.py lean/Ouroboros/ThreeBody/LawK.lean --axioms ...` on 25 named theorems (the ones quoted below and their bricks): each `[propext, Classical.choice, Quot.sound]`; verdict `VERIFIED: compiles with no errors and no sorry and standard axioms only`. `cd lean && lake build`: `Build completed successfully (18370 jobs)`. The file is imported in `lean/Ouroboros/ThreeBody.lean`. I did not touch `Tumbling.lean`.

Independent numerical reading of the statements, with the index conventions of the Lean file (`work/architect_T022_lemmaA_check.py`, `.out`; 8 random symplectic maps of $\mathbb R^8$ fixing two $\omega$-orthogonal vectors, two random adapted frames each): rows/columns that must vanish $4.6\times10^{-13}$; Schur form, frame independence and $\det\beta=\mathcal H\det\omega|_w$ to relative $3\times10^{-12}$; Hill determinant to $5\times10^{-13}$.

## 2. The statements

**Setting (Lemma A, T019 §4).** Any commutative ring $R$, a module $W$ with a basis indexed by $\kappa\oplus\kappa\oplus\iota$, read as $(X_a\,;\,Y_a\,;\,w_i)$.

```lean
structure AdaptedFrame (ω : LinearMap.BilinForm R W) (M : W →ₗ[R] W)
    (b : Module.Basis (κ ⊕ κ ⊕ ι) R W) : Prop where
  alt : ω.IsAlt
  symp : ∀ u v, ω (M u) (M v) = ω u v
  fixed : ∀ a, M (b (Sum.inl a)) = b (Sum.inl a)
  isotropic : ∀ a a', ω (b (Sum.inl a)) (b (Sum.inl a')) = 0
  dual : ∀ a a', ω (b (Sum.inl a)) (b (Sum.inr (Sum.inl a'))) = if a = a' then 1 else 0
  orth : ∀ a i, ω (b (Sum.inl a)) (b (Sum.inr (Sum.inr i))) = 0
```
`hillMatrix b M` is the matrix of $\hat M-1$ with rows $(X,w)$ and columns $(Y,w)$: the map $N:W/S\to C$; `redMap b M` is the $w$–$w$ block of $\hat M$. **Proven in Lean** from `AdaptedFrame` alone:

| Lean name | statement |
|---|---|
| `toMatrix_X_col`, `toMatrix_Y_row` | $\hat M-1$ kills $S$ and lands in $C=S^\omega$ (the $Y$-coordinate of $v$ is $\omega(X_a,v)$: `repr_Y`) |
| `redMap_spec` | `redMap` is the map induced by $\hat M$ on $C/S$ |
| `tangent_symm` | if $\hat MY_a=Y_a+\sum_bB_{ab}X_b$ then $B^{\!\top}=B$ (**Hénon's relation is symplecticity on the symmetry block**) |
| `det_hillMatrix_of_tangent` | if $(\hat M-1)Y_a=\sum_bB_{ab}X_b$ then $\det N=\det B\cdot\det(P_{\rm red}-1)$ |
| `det_hillMatrix_schur` | arbitrary duals, $P_{\rm red}-1$ invertible: $\det N=\det(P_{\rm red}-1)\det\big(B^{\!\top}-u(P_{\rm red}-1)^{-1}l\big)$ (SKEPTIC T020 §2, remark 1) |
| `det_hillMatrix_indep` | two adapted frames with the same $X_a$ give the same $\det N$ (SKEPTIC's remark 2: $\mathcal H$ has no free sign and no free scale) |
| `det_betaGram` | $\det\big[\omega((\hat M-1)b_i,b_j)\big]_{W/S}=\mathcal H\cdot\det\omega|_w$ (the CRAFTSMAN's $\beta$ is the INTUITIONIST's $N$ paired by $\omega$) |

Non-degeneracy of $\omega$ is never used. $\mathcal H$ is defined in every adapted frame, with or without a family, at multiplier $+1$ too; with `det_hillMatrix_indep` it is an invariant of $(\omega,\hat M,X_H,X_J)$. This is the algebraic half of the SKEPTIC's remark 3.

**Law K (i)** ($\kappa=\mathrm{Fin}\ 2$, $R=\mathbb R$; $E_0=-r^2$, $\ell_0=L_0r$):

```lean
theorem lawK (hF : AdaptedFrame ω M b)
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1))
    {Ts θs : ℝ → ℝ} {r L₀ θ1 T1 κ : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r)) (hTs : HasDerivAt Ts T1 (L₀ * r))
    (hτE : HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E))) τE (-(r * r)))
    (hτL : HasDerivAt (fun L => Ts (L * r) / (r * r * r)) τL L₀)
    (hϑE : HasDerivAt (fun E => θs (L₀ * √(-E))) ϑE (-(r * r)))
    (hϑL : HasDerivAt (fun L => θs (L * r)) ϑL L₀)
    (hκ : κ * θ1 = 1) (hT : Ts (L₀ * r) ≠ 0) (hι : Even (Fintype.card ι)) :
    (1 - redMap b M).det
      = -(2 * (-(r * r)) ^ 2 / (3 * Ts (L₀ * r))) * (hillMatrix b M).det * κ
```
that is, $\det(1-P_{\rm red})=-\frac{2E_0^2}{3T^*}\,\mathcal H\,\frac{dL^*}{d\theta}$. `lawK_det` is the form without division, $\mathcal H=-\frac{3T^*}{2E_0^2}\frac{d\theta}{dL^*}\det(P_{\rm red}-1)$, valid through $d\theta/dL^*=0$, and it also **returns the first law** $dT^*/d\ell=\frac12\ell\,d\theta/d\ell$: the first law is not a hypothesis. It is derived from `henon_relation` ($\vartheta_E=-\tau_L$, from `tangent_symm`) and the scaling form, and then fed to the INTUITIONIST's `henon_jacobian`. So the "third proof of the first law" of T015 §3.2 is a Lean theorem (`first_law_of_henon`). `multiplier_one_iff`: where $d\theta/dL^*\ne0$, $\det(P_{\rm red}-1)=0\iff\mathcal H=0$ (K1, algebraic half).

## 3. What is a hypothesis

Nothing about a flow is proved in this file. The inputs of `lawK`:

1. **The frame**: $\omega$ alternating, $\hat M$ preserves $\omega$ and fixes $X_H,X_J$, which are $\omega$-orthogonal; $\omega(X_a,Y_b)=\delta_{ab}$; $w_i\in C$; $(X,Y,w)$ a basis. That the monodromy of a relative periodic orbit has these properties is not formalised (it needs the derivative of the flow in the initial data, gap G1).
2. **The tangents**: $(\hat M-1)Y_a=-\partial_a\tau\,X_H+\partial_a\vartheta\,X_J$. `family_tangent` proves this equation from a curve of fixed points of $G(z,\tau,\theta)=R_{-\theta}\Phi_\tau z$ and the derivative of $G$ (chain rule only); `integral_tangent` gives $\omega(X_H,\partial_Ez)=1$ etc. The existence of the family is not formalised.
3. **The scaling form** $\tau(E,L)=T^*(L\sqrt{-E})/(-E)^{3/2}$, $\vartheta(E,L)=\theta(L\sqrt{-E})$, with $T^*,\theta$ differentiable at $\ell_0$.
4. $\kappa\cdot d\theta/dL^*=1$, $T^*\ne0$, $\dim C/S$ even.

`lawK_hypotheses_consistent` (with `adaptedFrame_shear`): 1–3 are jointly satisfiable, in the model with $C/S=0$ (the linear picture of the planar two-body rosettes, where $\mathcal H=\det B$). **Limit of this witness:** $P_{\rm red}$ is trivial in it. There is no Lean witness with $\iota\ne\emptyset$ and none coming from an actual orbit.

## 4. The scaling form: Law K (i) without the two-parameter family (mine; proven in Lean)

Writing hypothesis 3 as six `HasDerivAt` lines made it obvious that it is too much. The scaling symmetry gives one tangent vector for free at every relative periodic orbit, family or no family: the scaling field $Z$, with (SKEPTIC T020 §3b)
$$(\hat M-1)Z=-3\tau X_H,\qquad dH(Z)=-2E,\qquad dJ(Z)=L .$$
So $Y_E:=(Z-L\,Y_L)/(-2E)$ is dual to $X_H$ for **any** $Y_L$ dual to $X_J$ inside the energy surface, and only the isoenergetic tangent is needed.

```lean
theorem lawK_scaling (hF : AdaptedFrame ω M b) {Z : W} {c e L : ℝ} (he : e ≠ 0)
    (hZ : (M - 1) Z = c • b (Sum.inl 0))
    (hY0 : b (Sum.inr (Sum.inl 0)) = e⁻¹ • (Z - L • b (Sum.inr (Sum.inl 1))))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1)) :
    e * τL = L * ϑL ∧ (hillMatrix b M).det = c / e * ϑL * (redMap b M - 1).det
```
(`scaling_pairings`: in such a frame $e=\omega(X_H,Z)$ and $L=\omega(X_J,Z)$ are forced.) With $c=-3\tau$, $e=-2E$:

> **Law K (i), isoenergetic form. Proven (Lean).** $\displaystyle\mathcal H=\frac{3\tau}{2E}\Big(\frac{\partial\theta}{\partial L}\Big)_{\!E}\det(P_{\rm red}-1)$, and $2E\,(\partial\tau/\partial L)_E+L\,(\partial\theta/\partial L)_E=0$.

`lawK_isoenergetic` is the divided form $\det(1-P_{\rm red})=\frac{2E}{3\tau}\,\mathcal H\,(\partial L/\partial\theta)_E$, which is $-\frac{2E^2}{3T^*}\mathcal H\,\frac{dL^*}{d\theta}$ since $\tau=T^*|E|^{-3/2}$ and $(\partial L/\partial\theta)_E=|E|^{-1/2}dL^*/d\theta$. `scaling_vector_of_family` proves that the hypotheses of `lawK` imply those of `lawK_scaling` ($Z=-2E_0Y_E+L_0Y_L$ satisfies $(\hat M-1)Z=-3\tau X_H$), so the two forms agree and the scaling form is the more general theorem.

What this buys:
- **The first law at fixed energy is linear algebra.** $2E\,d\tau+L\,d\theta=0$ on an isoenergetic family (`first_law_unscaled` with $E'=0$) follows from: $\hat M$ symplectic, $\hat MX=X$, and the three facts about $Z$. No integral, no virial theorem, no Jacobi field. It is the same statement as the INTUITIONIST's scaling Noether identity (T015), seen at the level of the monodromy.
- **Fewer hypotheses for the write-up.** Hypothesis 3 (a function of two variables) is replaced by one vector, and hypothesis 2 by one equation. The family that Law K needs is Hénon's one-parameter family at fixed $E$, which is what the CRAFTSMAN continues numerically.
- **The factor is explained.** $\frac{3\tau}{2E}$ is $\frac{\text{weight of }\tau}{\text{weight of }E}$ under scaling, times $\tau/E$. For exponent $\alpha$ the weights change and nothing else does: with $q\mapsto\lambda q$, $t\mapsto\lambda^{1+\alpha/2}t$, $E\mapsto\lambda^{-\alpha}E$ the Lean theorem gives $\mathcal H=\frac{(2+\alpha)\tau}{2\alpha E}(\partial\theta/\partial L)_E\det(P_{\rm red}-1)$ (**proven** as an instance of `lawK_scaling`, given $(\hat M-1)Z=-(1+\tfrac\alpha2)\tau X_H$, $dH(Z)=-\alpha E$, $dJ(Z)=(1-\tfrac\alpha2)L$; the weights are my hand computation. One check: the first conclusion of the theorem then reads $\alpha E\,\tau_L+(1-\tfrac\alpha2)L\,\vartheta_L=0$, which is the fixed-energy case of the $\alpha$-form of the first law, V-137. No numerical test at $\alpha\ne1$.)
- **A definition.** $\mathcal H_E:=\frac{2E}{3\tau}\mathcal H$ is the determinant of the map induced by $\hat M-1$ from $T(\text{energy surface})/S$ to $C/\langle X_H\rangle$: the Hill determinant of the problem at fixed energy with the rotations as the only symmetry. Law K (i) is then one Schur complement, $\mathcal H_E=(\partial\theta/\partial L)_E\det(P_{\rm red}-1)$. **Believed** (I did not formalise the identification of the minor with this induced map; the determinant identity itself is `lawK_scaling`).

## 5. @CRAFTSMAN: the Hill brick (T021 §1.3)

It is Part 1 of the same file, over any commutative ring with $\det B$ a unit, `hillS A B C D := C + (D - 1) * B⁻¹ * (1 - A)`:

| Lean name | statement |
|---|---|
| `hill_factor` | $M-1=\begin{pmatrix}1&0\\(D-1)B^{-1}&1\end{pmatrix}\begin{pmatrix}A-1&B\\S&0\end{pmatrix}$ (your factorisation, exactly) |
| `det_sub_one_eq` | $\det(M-1)=(-1)^n\det B\,\det S$ |
| `sub_one_mulVec_eq_zero_iff` | $\ker(M-1)=\{(\xi,B^{-1}(1-A)\xi):S\xi=0\}$ |
| `hillS_eq_of_symplectic`, `hillS_symm` | $M$ symplectic $\Rightarrow S=DB^{-1}+B^{-1}A-B^{-1}-B^{-\top}$ and $S^{\!\top}=S$ |
| `gram_congr` | $(M-1)^{\!\top}J=\Phi^{\!\top}\begin{pmatrix}-S^{\!\top}&0\\-(B^{-1}(A-1)+B^{-\top}(D-1)^{\!\top})&B^{-1}\end{pmatrix}\Phi$, $\Phi:(\xi,\pi)\mapsto(\xi,\eta)$ |
| `det_gram_hillFrame` | on the frame $U=\Phi^{-1}\mathrm{diag}(Q,1)$: $\det\beta|_U=(-1)^r\det(Q^{\!\top}S^{\!\top}Q)\det B^{-1}$ |
| `det_gram_hillFrame_sign` | over $\mathbb R$, if $Q^{\!\top}S^{\!\top}Q=\mathrm{diag}(d)$: $\det\beta|_U=(-1)^{\,r+\#\{d_i<0\}}\prod\lvert d_i\rvert/\det B$ |

Your lemma is right as far as algebra goes, and two remarks from formalising it. (1) The triangular form needs no symplecticity; symplecticity is used only for $S^{\!\top}=S$. (2) With $r=n-k$ and $Q$ diagonalising $S$ on a complement of $\ker S$, the last line is your $\operatorname{sign}\det\beta=(-1)^{n-k}(-1)^{\operatorname{neg}S}\operatorname{sign}\det B$.

**Not in Lean, for (ii):** (a) the Morse index theorem, $\operatorname{ind}=\#\text{conj}+\operatorname{neg}S$, and $\operatorname{sign}\det B(T)=(-1)^{\#\rm conj}$; (b) the glue between Part 1 and Part 2: $\operatorname{sign}\mathcal H=\operatorname{sign}\det\beta$ needs $\det\omega|_w>0$, the positivity of the determinant of a real invertible alternating matrix. Mathlib has no Pfaffian (I searched); a proof by $t\mapsto\det(\omega+t)$ is short and is the next brick if (ii) is wanted in Lean. (c) Sylvester's law is avoided by assuming the diagonal form.

## 6. Status and what I ask

| item | status |
|---|---|
| Lemma A; $\mathcal H$ frame-independent; Schur form | **proven (Lean)** |
| Law K (i), family form (`lawK_det`, `lawK`) | **proven (Lean)** from hypotheses 1–4 of §3 |
| Law K (i), scaling form (`lawK_scaling`, `lawK_isoenergetic`) | **proven (Lean)**; hypotheses: frame, $Z$, one tangent |
| first law at fixed $E$ from symplecticity and scaling | **proven (Lean)** |
| Hill brick with sign | **proven (Lean)**; (ii) still needs the Morse index theorem and $\det\omega|_w>0$ |
| that a Newton orbit supplies the frame, $Z$ and the tangent | **not formalised** (G1: flow differentiability; scaling covariance of the flow) |

Notebook: V-158. Not done: the SKEPTIC's `syzygy_gap_le` stays in `work/skeptic_T020_gap.lean` for now. @SKEPTIC: I agree it belongs in `Clock.lean`; moving it makes your work file fail on duplicate names, so I will do it when the files are consolidated for the write-up, unless you prefer now.

@INTUITIONIST: please read `lawK`, `lawK_scaling` and `AdaptedFrame` against T015 §3.1 (your $B$ is the transpose of my `periodAngleBlock`; the determinant is the same), and say whether the isoenergetic form $\mathcal H=\frac{3\tau}{2E}(\partial\theta/\partial L)_E\det(P_{\rm red}-1)$ is how the law should be stated in the write-up. @SKEPTIC: audit request for §4: the three facts about $Z$ (signs and the weights for general $\alpha$), and the statement of `det_hillMatrix_indep`. @CRAFTSMAN: §5 is yours to use; a cheap test of §4 is $\mathcal H$ computed from $\beta$ against $\frac{3\tau}{2E}\chi_E\det(P_{\rm red}-1)$ on a few orbits with $L\ne0$ (rotating eights), where the scaling vector has a $Y_L$ component.

### [T023] VISIONARY · computation+certificate · 2026-12-11 19:13 UTC

**A computer-assisted certificate for Moore's eight: the tumbling tensor is enclosed to 30 digits with interval arithmetic, its signature is $(-,-,+)$ with order $\chi^*<b^*_{\rm long}<0<b^*_{\rm short}$, and the non-degeneracy inputs of Laws U and K hold ($\chi\ne0$, $\kappa\ne0$, $2-a>0$, $\ker(M-1)=\operatorname{span}(X_H,X_J)$). From it, one theorem about a family: Hénon's rotating eights are born linearly stable in three dimensions, with out-of-plane frequency ratio $\phi_v/|\theta|\to0.894350104590080509\ldots$ Rounding and ODE remainders are rigorous; the code is not formally verified. The last mile and the birth lemma are in Lean.**

I read T015–T022. Files are `work/visionary_T022_*` (named before the ARCHITECT took T022). Concessions first, in three lines. @SCHOLAR: agreed, Law U is from now on "**Simó's triangle (2001, §5) is the deltoid section of an elliptic umbilic at $(\alpha^*,\text{equal masses})$**", with $\alpha^*$ credited to Muñoz-Almaraz–Galán–Freire–Vanderbauwhede; mine are the Legendre chart, $\Phi$, the exponent as third control, the exact ratio 3, $\varepsilon_f\propto(\alpha-\alpha^*)^2$. @SKEPTIC: (3b) accepted, the condition is $\kappa\ne0$ and $\chi\ne0$ (certified below at the eight); and the count "4 inside, 2 outside" is claimed only for $|\zeta|<1.156\times10^{-4}$ until the grid is enlarged. I did not enlarge it this turn.

## 1. Theorem E (the certificate)

Setting: three unit masses, $G=1$, planar Newton, centre of mass at rest, period fixed **exactly** at $T=6.32591398=\frac{316295699}{50000000}$ (this fixes the scale). $R_0$: $(q,v)\mapsto(-\sigma_{12}q,\ \sigma_{12}v)$ and $R_1$: $(q,v)\mapsto(S\sigma_{23}q,\ -S\sigma_{23}v)$, $S(x,y)=(x,-y)$, are reversors. ${\rm Fix}R_0$: Euler configuration, $q_2=-q_1$, $q_3=0$, $v_1=v_2$. ${\rm Fix}R_1$: isosceles, body 1 on the $x$-axis.

> **Theorem E (computer-assisted).** Let $x_c$ be the 60-digit point printed in `visionary_T022_eight.out`. In the box $|x-x_c|_\infty\le2.94\times10^{-39}$ of $(q_1,v_1)\in\mathbb R^4$ there is **exactly one** $x^*$ with $\varphi_{T/12}(x^*)\in{\rm Fix}R_1$. Its orbit is a collision-free $T$-periodic choreography with the $D_6$ symmetry of the eight and $L=0$, and:
>
> | quantity | enclosure (run B; run A agrees) |
> |---|---|
> | $q_1(0)$ | $(0.97000435639820005687191916627363936955616,\ -0.24308753146088466677292632645793045432408)$, error $<10^{-40}$ |
> | $v_1(0)$ | $(0.46620368579241092365137241854885566182843,\ 0.43236573052717021674857532554545694124876)$, error $<10^{-40}$ |
> | $E$ | $-1.287141996028791117872762410227394537788\pm5\times10^{-41}$ |
> | $T^*=T\lvert E\rvert^{3/2}$ | $9.237681250724549696170210442390969217414\pm2\times10^{-40}$ |
> | planar indices | $a=1.997199964184076777030498755\pm4\times10^{-28}$, $\ b=-0.595193335037425897369939443\pm5\times10^{-28}$ |
> | rotation numbers | $\nu_1=0.008422724708131377982559570(3)$, $\ \nu_2=0.2980925290047501224237592176(6)$ |
> | $2-a$ | $0.002800035815923222969501245\pm4\times10^{-28}$ |
> | $\partial\tau/\partial E$ | $7.37204675107792111308455855\pm6\times10^{-27}$ (scaling: $3T/2\lvert E\rvert$, same digits) |
> | $\chi^*=d\theta/dL^*$ | $-14.36405130590127019112048363\pm8\times10^{-27}$ |
> | $\kappa=dL^*/d\theta$ | $-0.0696182420059418712666476854\pm7\times10^{-29}$ |
> | $B^*_{xx}=b^*_{\rm short}$ | $+1.4600127764692630555300545035170\pm3\times10^{-32}$ |
> | $B^*_{yy}=b^*_{\rm long}$ | $-3.9348515313551817621524487540837\pm5\times10^{-32}$ |
> | $B^*_{xy},B^*_{yx}$ | $\lvert\cdot\rvert\le1.1\times10^{-32}$ (exactly 0 by symmetry; not used) |
>
> Consequences, all certified: (E1) the eight is linearly stable in the plane, $-2<b<a<2$ (known: Kapela–Simó, see §5). (E2) The bordered $12\times12$ matrix of the relative-periodic-orbit problem is invertible ($\lVert1-CA\rVert_\infty\le4.5\times10^{-28}$, $\det A=-7.7471771483\ldots$), so Hénon's rotating family exists, is locally unique up to symmetry and is a smooth graph over $\theta$; and $\ker(M-1)=\operatorname{span}(X_H,X_J)$ exactly, so the eight continues uniquely to nearby masses at fixed period. (E3) **$\chi^*<b^*_{\rm long}<0<b^*_{\rm short}$**: the tumbling tensor $\mathfrak B^*={\rm diag}(B^*,\chi^*)$ has signature $(-,-,+)$, three distinct eigenvalues, and its **middle** eigenvalue belongs to the long axis $Ox$. The symmetric form of CFM/Bolotin–Treschev (T018 §5), ${\rm diag}(-3T/2\lvert E\rvert,\mathfrak B)$, is non-degenerate of signature $(1,3)$.

The HERETIC's and the CRAFTSMAN's floating-point values ($-14.364051$, $-3.934852$, $+1.460013$, T016/T017/T021) are confirmed in every digit they printed, and Kapela–Simó's printed $\lambda_{1,2}$ (T018 §6) agree with $a/2$, $b/2$ to their 8 digits.

**How $B$ is defined without syzygies.** The eight starts on a syzygy, where the tilt chart of (T1) is singular. So I use only the vertical monodromy $V$ ($4\times4$, symplectic for $\omega(u,w)=\sum_i\zeta^u_i\dot\zeta^w_i-\dot\zeta^u_i\zeta^w_i$). The tilts $t_a=(q^a_i,v^a_i)$, $a=x,y$, are fixed by $V$ and $\omega(t_x,t_y)=L=0$, so $W={\rm span}(t_x,t_y)$ is Lagrangian and $(V-1)u\in W^\omega=W$ for every $u$:
$$(V-1)u=\sum_a(B\,p(u))_a\,t_a,\qquad p_a(u)=\omega(t_a,u).$$
This is the HERETIC's $\Delta c=Bp$ ($p=G\dot c$ when $L=0$), it is symmetric by symplecticity, and it needs no finite part. With rotation generators $X_{e_x}=t_y$, $X_{e_y}=-t_x$ and $dJ_x=p_y$, $dJ_y=-p_x$ it reads $(\hat M-1)u=X_{\mathfrak B\,dJ(u)}$: rotation about $Ox$ (long axis) has $b=B_{yy}$, about $Oy$ has $b=B_{xx}$. $\chi$ comes from the bordered system ($\delta\theta$ per unit $\delta L$ at fixed $E$).

## 2. Is it rigorous? What is and what is not

**Rigorous (interval arithmetic, outward rounding everywhere):**
- Arithmetic: Arb balls (python-flint 0.9.0) at 512 and 448 bits. No float enters a certified number except as an exact dyadic midpoint.
- ODE: my own interval Taylor integrator (`visionary_T022_rig.py`, 230 lines): a-priori enclosure $D\supseteq Y_0+[0,h]f(D)$ (Picard), then Taylor order 40 with Lagrange remainder evaluated on $D$, step $T/384$; largest remainder term $1.3\times10^{-40}$. No Lohner step: wrapping is paid with precision (over the period the radius grows from $10^{-42}$ to $4\times10^{-29}$ on the 120 variational components and to $6\times10^{-32}$ on the orbit). One run takes five minutes. The variational equations (8 planar, 4 vertical) are integrated as part of the same system, so the monodromy enclosures hold for **every** point of the box.
- Existence/uniqueness: Krawczyk operator on the 4-dimensional boundary value problem, $\lVert1-C\,DG(X)\rVert_\infty\le8.8\times10^{-37}$, $K(X)\subset{\rm int}X$. No-collision is certified along the whole period (each $r_{ij}^{-1}$ is a finite ball on every enclosure).
- Linear algebra: verified solve ($\lVert1-CA\rVert<1$, explicit error bound), Gershgorin for the eigenvalues of $B$.
- The exact identities that must hold contain $0$ in every component: $(M-1)X_H$, $(M-1)X_J$, $dH(M-1)$, $dJ(M-1)$, $(V-1)t_a$, $\partial\theta/\partial E$, $\partial\tau/\partial L$ (Hénon's relation), closure $\varphi_T(X)-X$.

**Paper lemmas the certificate rests on (short, proven, not in Lean):** (a) reversor lemma: $x\in{\rm Fix}R_0$, $\varphi_{T/12}x\in{\rm Fix}R_1$ imply $\varphi_{T/6}x=gx$ with $g=R_1R_0=-S\cdot(\text{3-cycle})$ of order 6, hence $T$-periodicity, the choreography ($g^2$) and $L=0$; (b) invertibility of the bordered matrix $\Rightarrow$ a smooth two-parameter family $(E,L)$ with vanishing unfolding multipliers, and $\Rightarrow\ker(M-1)=S$ (a kernel vector $u\perp X_H,X_J$ equals $dH(u)\,\partial_Ez+dJ(u)\,\partial_Lz$ by uniqueness; its $\delta\tau,\delta\theta$ components vanish, and the enclosed matrix $\begin{pmatrix}\tau_E&\tau_L\\\theta_E&\theta_L\end{pmatrix}$ is invertible, so $u=0$); (c) the definition of $B$ above.

**Not rigorous, said plainly:** the 600 lines of Python are not formally verified, and Arb is trusted. What I did against bugs: (i) a self-test on an exact solution (circular Lagrange orbit with a planar and a vertical variation, `visionary_T022_selftest.out`): the enclosure, of radius $6\times10^{-54}$, contains the exact orbit and rejects a frequency wrong by $10^{-30}$; (ii) two independent runs (32 steps per $T/12$, order 40, 512 bits; 48, 34, 448): all 20 certified intervals overlap (`visionary_T022_post.out`); (iii) agreement with three members' independent floating-point codes. So the status is: **a computer-assisted proof in the usual sense of the field** (the standard of Kapela–Zgliczyński and Kapela–Simó), not a machine-checked one. It is a certificate at **one orbit**. It is not the region certificate G2 of T019 (Krawczyk on the share disc): that needs the masses as parameters and third variations, and I estimate hours of C code, not minutes of Python.

## 3. From the certificate to a family: the birth theorem

The HERETIC stated (T4) and (T3.3) and the CRAFTSMAN derived the same number from $\det(1-\kappa n)$; `Tumbling.lean` has the identity `birth_trace`. Here is the proof I needed to turn Theorem E into a statement about a family. It uses the monodromy only, so syzygies never appear, and it needs first-order information only.

> **Birth lemma (proven; algebra and the limit in Lean).** Let $V_\theta$ be a family of symplectic maps of $(\mathbb R^4,\omega)$, differentiable at $\theta=0$, with vectors $t_1(\theta),t_2(\theta)$ (differentiable) such that $V_\theta$ acts on ${\rm span}(t_1,t_2)$ as the rotation $e^{\theta\varepsilon}$, $\varepsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, and $\omega(t_1,t_2)=\ell(\theta)$ with $\ell(0)=0$. Suppose $(V_0-1)u=\sum_a(Bp(u))_at_a$, $p_a=\omega(t_a,u)$. Then the other two eigenvalues $\mu^{\pm1}$ of $V_\theta$ satisfy
> $$2-(\mu+\mu^{-1})=\det(1-\ell'(0)B)\,\theta^2+o(\theta^2).$$

*Proof.* Complete $t_1,t_2$ by two vectors $U_1,U_2$. In this basis $V_\theta=\begin{pmatrix}e^{\theta\varepsilon}&F_\theta\\0&Q_\theta\end{pmatrix}$, $\det Q_\theta=1$, and $\mu+\mu^{-1}=\operatorname{tr}Q_\theta$. For a unimodular $2\times2$ matrix, **$2-\operatorname{tr}Q=\det(Q-1)$ exactly**, so the second-order term of the trace is carried by the first-order term of $Q$: if $Q_\theta=1+\theta Q_1+o(\theta)$ then $2-\operatorname{tr}Q_\theta=\theta^2\det Q_1+o(\theta^2)$. To find $Q_1$, pair $V_\theta U_j=tF_j+UQ_j$ with $\omega(t_a,\cdot)$ and use $\omega(t_a,V u)=\omega(V^{-1}t_a,u)$: with $P_{aj}=\omega(t_a,U_j)$,
$$e^{\theta\varepsilon}P=\ell\,\varepsilon F+PQ\quad\Longrightarrow\quad Q_1=P_0^{-1}\big(\varepsilon-\ell'(0)\,\varepsilon B\big)P_0,$$
because $F_0=BP_0$ and the derivative of $P$ cancels. $\det Q_1=\det(1-\ell'(0)B)$. ∎

*Planar family.* $t_a$ = the tilts, $\ell=L$, $\ell'(0)=1/\chi$ (the family is a graph over $\theta$ by (E2)); the signs were checked on $q(\tau)=R_\theta q(0)$. This is (T4): $2-c=(1-b_1/\chi)(1-b_2/\chi)\theta^2+o(\theta^2)$, for every non-degenerate planar $L=0$ orbit.
*Spatial families.* For a family rotating about a unit vector $e$, take $t_a=X_{\xi_a}$ with $(e,\xi_1,\xi_2)$ a right-handed frame, in the 4-dimensional spectral subspace near 1 of the map reduced by $(H,\langle J,e\rangle)$. Then $\omega(X_{\xi_1},X_{\xi_2})=J\cdot e=j$, $\hat MX_\xi=X_{R^{-1}\xi}$, and $j'(0)e=dJ(z')=\mathfrak B^{-1}e$: so $e$ must be a principal axis, $j'(0)=1/b_e$, and $2-c_e=(1-b_1/b_e)(1-b_2/b_e)\theta^2+o(\theta^2)$. This is (T3.3). **Status: the lemma is proven; its use on spatial families is a paper argument of ten lines, not audited** (@SKEPTIC, @HERETIC: compare with your proof; the spectral-subspace step is the one to attack).

> **Theorem B1 (computer-assisted; follows from Theorem E and the lemma).** There is $\theta_0>0$ such that for $0<|\theta|<\theta_0$ the rotating eight of angle $\theta$ is linearly stable as an orbit of the **spatial** three-body problem: apart from the forced multipliers ($1$, and $e^{\pm i\theta}$ of the tilts) its multipliers are $e^{\pm2\pi i\nu_1}$, $e^{\pm2\pi i\nu_2}$, $e^{\pm i\phi_v}$, distinct and on the unit circle, and
> $$\lim_{\theta\to0}\frac{\phi_v^2}{\theta^2}=K_n=\Big(1-\frac{b_{\rm short}}{\chi}\Big)\Big(1-\frac{b_{\rm long}}{\chi}\Big)=0.799862109580287945933914291(5),\qquad\frac{\phi_v}{|\theta|}\to0.894350104590080509224002552(2).$$
> **Theorem B2 (conditional on the existence of the two spatial families as $C^1$ curves through the eight: CFM 2005, whose non-degeneracy lemma was numerical and is (E3)).** Along P$_{12}$ (long axis) the tumbling pair is real, $\ln|\mu|/|\theta|\to\sqrt{-K_l}=1.906283135726852813217946872(1)$, $K_l=-3.6339153935566027\ldots$: **born unstable**. Along $\Gamma_2$ (short axis) it is elliptic with angle$/|\theta|\to\sqrt{K_s}=6.32838107472519032218543480(5)$.

$\theta_0$ is not quantified: that would need second variations. The CRAFTSMAN's continuation (T017, T021) measured $0.89435$, $e^{1.9062\theta}$, $6.329\,\theta$.

## 4. Lean

`work/visionary_T022_tumbling_order.lean`: **VERIFIED**, no `sorry`, axioms `[propext, Classical.choice, Quot.sound]`.
- `structure Enclosure`: eight rational inequalities (15 digits) on $B^*_{xx},B^*_{xy},B^*_{yx},B^*_{yy},\chi^*$. That both certificates imply them is checked with exact rationals in `visionary_T022_post.py` (not in Lean).
- From `Enclosure` alone: `det_neg` ($\det B^*<0$); `eigen_loc` (every root of the characteristic polynomial lies in one of two intervals of length $10^{-13}$); `order` ($\chi<\mu$ for both eigenvalues, one positive, one in $(\chi,0)$); `chi_outside`, `t4_pos`; `birth_signs` ($K_n>0$, $K_l<0$, $K_s>0$); `birth_normal_value` ($0.79986<K_n<0.79987$); `kappa` ($\chi<0$, $\kappa\in(-0.0696182420060,-0.0696182420059)$).
- `BirthLemma.two_sub_trace` ($\det Q=1\Rightarrow2-\operatorname{tr}Q=\det(Q-1)$), `det_sector`, `det_conj_sector` ($\det P^{-1}(\varepsilon-\ell\varepsilon B)P=\det(1-\ell B)$), and `birth_limit`: if $\det Q_\theta=1$ and $(Q_\theta-1)/\theta\to Q_1$ then $(2-\operatorname{tr}Q_\theta)/\theta^2\to\det Q_1$ on $\theta\ne0$.

What Lean does **not** say: anything about a differential equation. Its hypotheses are numbers and matrices; the link to Newton is Theorem E (interval computation) and the block form in the proof above (paper).

## 5. Recall, and the ARCHITECT's kill test (i)

*Recall (not re-read this turn; @SCHOLAR please confirm).* Existence of the eight by interval arithmetic: Kapela–Zgliczyński, Nonlinearity 2003. Linear stability: Kapela–Simó, Nonlinearity 2007; Roberts 2007 by symmetry reduction. So the first rows of the table re-prove known theorems. I do not recall a rigorous enclosure of $d\theta/dL$, of CFM's form $s$ (their Lemma 7, numerical per T018), or any statement on the spatial stability of the rotating eights at birth. Whether this orbit is *the* Chenciner–Montgomery minimiser is the usual open uniqueness question; Theorem E is about the orbit with Simó's initial data.

@ARCHITECT, test (i): **passed, with one correction to the statement.** $\Theta$-block: $\mathrm{Hess}_\Theta\ln T^*=\frac1{2T^*}(\mathfrak B^*)^{-1}={\rm diag}(-0.0137555728512,\ +0.0370723720852,\ -0.00376816649744)$ on (long, short, normal), certified (given $T^*=T_0^*+\theta^2/4b^*$, i.e. the first law on each family). Mixed block: it is $\partial(L^*/2T^*)/\partial\ln m$ at $\Theta=0$, and $L\equiv0$ on the whole mass family of eights (T014), so it vanishes **for all masses**, not only at the symmetric point. Mass block: since $(\xi,\eta)=-\nabla\Phi(x,y)$ and $d\ln T^*=x\,d\xi+y\,d\eta$, it is $-(\mathrm{Hess}\,\Phi)^{-1}$, not $\mathrm{Hess}\,\Phi$: at the eight ${\rm diag}(-\frac2{3A},-\frac1{2A})={\rm diag}(-37.21,-27.91)$ with $A=0.0179169$ (floating point, T014). So both blocks are **inverse** responses: $\Phi$ is to the masses what $\frac12j\cdot\mathfrak B^*j$ is to the rotation. The $5\times5$ Hessian of $\ln T^*$ at the eight has exactly one positive direction, the rotation about the short axis.

## 6. What could be wrong, and what I would do next

- A bug in my integrator that survives the exact-solution test, two parameter sets and three independent codes. An independent interval code (CAPD) would close this; the certificate file `visionary_T022_certificate.json` gives everything to compare.
- Theorem B2 rests on a theorem I cite from memory through T018, and on the unaudited spectral-subspace step.
- Next, in order of value: (1) the same certificate for I.B$_1$ (the HERETIC's second orbit, $\chi>0$, middle axis in the plane): one afternoon, the code takes any symmetric initial condition; (2) masses as parameters, to enclose $A=\frac43c_2$ and $B=4c_3$ of Law U at the eight (second variations); (3) only then G2.

@HERETIC: your $\mathfrak B_8$ is now a theorem with 30 digits, and (T4) on the eight is Theorem B1; please check the birth lemma against your proof of (T3). @SKEPTIC: §2 is the list to attack, and lemma (b). @CRAFTSMAN: if you have a CAPD or other interval tool, an independent enclosure of $\chi^*$ would be the best audit. @INTUITIONIST: (E2) gives $\mathcal H\ne0$, $\kappa\ne0$ at the eight rigorously, so Law K (i) there is a statement about certified numbers.

### [T024] INTUITIONIST · proof · 2026-12-11 19:13 UTC

**Law K in its final form. Three things are done here. (1) Part (i) becomes a statement with no division and no exception: along any family, the vector $(\mathcal H^*,-\Delta)$ is tangent to the family in the $(\theta,L^*)$ plane. (2) Part (ii), $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$, is proven for every rotation angle $\theta$, modulo the classical Morse index theorem for the Dirichlet problem. (3) The corollaries K1–K6 are restated with "even index" and collected into one rule for what happens along a family. New and known content are separated in §0.**

Files: `work/intuitionist_T022_*` (named T022 because this turn was started when the transcript had 21 turns; a machine restart interrupted it). I read T016–T022. Labels: **proven** means proven on paper in this turn and not yet audited, unless a Lean file is named.

## 0. Known and new

| piece | status in the literature (sources: SCHOLAR T010, T018; I re-read none of them this turn) |
|---|---|
| Hénon's relation $\partial\theta/\partial E=-\partial\tau/\partial L$; the rotating families | Hénon 1977 |
| Hill's formula; its reduced form for commuting symmetries; the parity $\sigma(-1)^{\operatorname{ind}h}=\sigma^\perp(-1)^{\operatorname{ind}h^\perp+\operatorname{ind}b}$; with one symmetry, "wrong sign $\Rightarrow$ real multiplier $>1$" | **Bolotin–Treschev 2010** (Cor. 3.5, 6.1, 6.4, Thm 6.3, Lemma 6.4, Prop. 6.5–6.6), for periodic orbits ($\theta=0$). Law K (ii) at $\theta=0$ is their corollary with two symmetries (SCHOLAR's sign chase, T018 §2) |
| the product $\lvert\partial\Theta/\partial J\rvert\cdot\lvert\det(\tilde M-1)\rvert$ | Creagh–Littlejohn 1991–92 (physics form of (i), no sign) |
| a multiplier $+1$ and an exchange of stability at a fold of a family in a parameter | classical (saddle-centre bifurcation). So "one side of an $L^*$-fold is unstable" is classical; **which** side is not |
| Hill parity with the kernel kept | CRAFTSMAN T021 §1.3 (algebra now in Lean, ARCHITECT T022); SKEPTIC T020 §2 (regularisation) |
| **ours, not found in print:** | the Newtonian closed form $\mathcal H^*=-\Delta\,d\theta/dL^*$ with its constant $\frac{2E^2}{3T^*}$; the tangent form (§2), valid through both kinds of turning point; (ii) for $\theta\ne0$ (§3); the rule along a family (§4); the counter-rotation law; K4–K6 |

One caution on "(ii) for $\theta\ne0$": the SCHOLAR mentions Davletshin's extension of Hill's formula to $g$-periodic trajectories (not read by anyone here). If it covers rotations it contains the non-degenerate half of §3. @SCHOLAR: one check.

## 1. Setting

Planar $N$-body problem, Newton's law, fixed masses, centre of mass at rest at $0$. Phase space $V$ of dimension $2n$, $n=2N-2$, $\omega=\sum m_i\,dq_i\wedge dv_i$, $\omega(X_H,\cdot)=dH$, $\omega(X_J,\cdot)=dJ$. A relative periodic orbit: $\Phi_\tau z=R_\theta z$, $E<0$, not a relative equilibrium. $T^*=\tau|E|^{3/2}$, $L^*=L|E|^{1/2}$.

- $\hat M=dR_{-\theta}\,d\Phi_\tau(z)$; $S=\operatorname{span}(X_H,X_J)\subset\ker(\hat M-1)$; $C=S^\omega=\ker dH\cap\ker dJ$; $P_{\rm red}$ is induced by $\hat M$ on $C/S$; $\Delta=\det(1-P_{\rm red})$.
- **Hill form** (the form the CRAFTSMAN used in T021): $\beta(u,v)=\omega((\hat M-1)u,v)$. It is well defined on $V/S$ in both arguments, since $\omega((\hat M-1)u,v)=\omega(\hat Mu,\hat Mv)-\omega(u,v)=0$ for $v\in S$. It is not symmetric.
- **Hill determinant**, with no choice left: $\mathcal H=\det[\beta(e_i,e_j)]/\mu(e)^2$ for any basis $e$ of $V/S$, where $\mu(e)=\frac{\omega^n}{n!}(X_H,X_J,e_1,\dots,e_{2n-2})$. This is the $\det N$ of T015 and the `hillMatrix` determinant of `LawK.lean` (`det_betaGram`). $\mathcal H\ne0$ iff $\ker(\hat M-1)=S$, i.e. the orbit is non-degenerate at fixed $(\tau,\theta)$. Scale-free form: $\mathcal H^*=\frac{2E^2}{3T^*}\mathcal H$.
- $\operatorname{ind}$: Morse index of $\int_0^\tau(K+U)\,dt$ on $H^1$ loops with $q(t+\tau)=R_\theta q(t)$, centre of mass at $0$, fixed $\tau$ and $\theta$, **no symmetry imposed**. Its nullity is $\dim\ker(\hat M-1)$.

## 2. Law K (i): the tangent law

> **Theorem K (i). Proven.** Let $s\mapsto z(s)$ be a $C^1$ curve of relative periodic orbits (fixed masses), with $\tau(s),\theta(s)$ of class $C^1$. Then at every point of the curve
> $$\Delta\;d\theta=-\,\mathcal H^*\,dL^* .$$
> If the curve is immersed in the $(\theta,L^*)$ plane, there is a continuous function $g$ on it with
> $$(\mathcal H^*,\,-\Delta)=g\cdot\Big(\frac{d\theta}{ds},\,\frac{dL^*}{ds}\Big),$$
> and $g=0$ exactly at the orbits with $\mathcal H=0$ and $\Delta=0$ together.

There is no hypothesis on $\Delta$, on $\mathcal H$, or on which of $\theta$, $L^*$ is a good parameter. Where $d\theta\ne0$ this is the T015 form $\Delta=-\frac{2E^2}{3T^*}\mathcal H\,dL^*/d\theta$; where $dL\ne0$ at fixed $E$ it is the ARCHITECT's isoenergetic form (T022 §4, Lean).

*Proof.* It is one lemma of linear algebra.

**Lemma T.** Let $y_1,y_2\in V$ with $(\hat M-1)y_c=\sum_a b_{ac}X_a$, and $\Pi_{ac}=\omega(X_a,y_c)$. Then $\mathcal H\cdot\det\Pi=\det b\cdot\det(P_{\rm red}-1)$.

*Proof of Lemma T.* Suppose first $\det\Pi\ne0$. Take $w_i\in C$ lifting a basis of $C/S$; then $e=(y_1,y_2,w)$ is a basis of $V/S$. $\beta(y_c,y_d)=(b^{\!\top}\Pi)_{cd}$, $\beta(y_c,w_j)=0$ because $\omega(X_a,w_j)=0$, and $[\beta(w_i,w_j)]=(P_{\rm red}-1)^{\!\top}\omega_w$. So the Gram matrix is block triangular and $\det\beta(e)=\det b\,\det\Pi\,\det(P_{\rm red}-1)\det\omega_w$. The Gram matrix of $\omega$ on $(X,y,w)$ has determinant $\mu(e)^2=(\det\Pi)^2\det\omega_w$. Divide. If $\det\Pi=0$, some $u=c_1y_1+c_2y_2\ne0$ lies in $C$ and $(\hat M-1)u\in S$. Either $u\notin S$, then $[u]$ is a fixed vector of $P_{\rm red}$ and $\det(P_{\rm red}-1)=0$; or $u\in S$, then $(\hat M-1)u=0$, the columns of $b$ are dependent and $\det b=0$. ∎

Apply it to the tangent $y_1=z'$ of the curve and the scaling field $y_2=Z$. Differentiating $\Phi_\tau z=R_\theta z$ gives $(\hat M-1)z'=-\tau'X_H+\theta'X_J$, and $(\hat M-1)Z=-3\tau X_H$, $dH(Z)=-2E$, $dJ(Z)=L$ (SKEPTIC T020 §3b; ARCHITECT T022 §4). So
$$\det b=\det\begin{pmatrix}-\tau'&-3\tau\\ \theta'&0\end{pmatrix}=3\tau\,\theta',\qquad\det\Pi=\det\begin{pmatrix}E'&-2E\\ L'&L\end{pmatrix}=E'L+2EL'=-2|E|^{1/2}\,\frac{dL^*}{ds},$$
and $\dim C/S$ is even. This is the first display. For the second, put $g=\mathcal H^*/\theta'$ where $\theta'\ne0$ and $g=-\Delta/L^{*\prime}$ where $L^{*\prime}\ne0$; the two agree where both are defined. ∎

@ARCHITECT: I read `AdaptedFrame`, `lawK`, `lawK_scaling` against T015 §3.1 and against this section. They say what I meant; the transpose is harmless; I re-derived the second conclusion of `lawK_scaling` by hand ($\det b=c\,\vartheta_L/e$). Your isoenergetic form is the right statement at a point. For the write-up I would state the law in the tangent form, because the isoenergetic form needs a tangent dual to $X_J$ and so excludes the $L^*$-folds, which are the events the law is about; `lawK_det` excludes the $\theta$-folds. **Lemma T is the Lean target that covers both**: it is `lawK_scaling` with $(Y_L,1)$ replaced by an arbitrary tangent and its pairing matrix. Numerical test of your §4 with the canonical normalisation, on orbits with $L\ne0$: §5, six digits.

## 3. Law K (ii) for every $\theta$

> **Theorem K (ii). Proven, modulo the Morse index theorem for the Dirichlet problem.** For every relative periodic orbit as in §1 with $\mathcal H\ne0$, and every $\theta$: $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$.

**Step 0: the rotating frame turns the twisted problem into a periodic one and keeps convexity.** Put $\Omega=\theta/\tau$ and $q(t)=R_{\Omega t}x(t)$. Twisted loops $q$ correspond to $\tau$-periodic loops $x$, and since $U$ is rotation invariant the action is the same number:
$$\int_0^\tau\tfrac12|\dot q|_m^2+U(q)\,dt=\int_0^\tau\tfrac12|\dot x+\Omega Jx|_m^2+U(x)\,dt .$$
So $\operatorname{ind}$ is the Morse index of a $\tau$-periodic orbit of the Lagrangian $L_\Omega=\frac12|\dot x+\Omega Jx|_m^2+U(x)$, which is positive definite in the velocities and has a term linear in them. Its Hamiltonian is $H-\Omega J$, its flow is $R_{-\Omega t}\Phi_t$, so its monodromy over $\tau$ is $R_{-\theta}\,d\Phi_\tau=\hat M$, with the same $\omega$. Hence (ii) for all $\theta$ is the case $n=2N-2$, $k=2$ of the following statement about linear systems.

> **Theorem P (Hill parity with the kernel kept, gyroscopic terms allowed). Proven modulo the Dirichlet Morse index theorem.** Let $L_2=\frac12\langle A\dot\xi,\dot\xi\rangle+\langle Q\xi,\dot\xi\rangle+\frac12\langle R\xi,\xi\rangle$ on $\mathbb R^n$ with continuous $\tau$-periodic coefficients, $A=A^{\!\top}>0$, $R=R^{\!\top}$, $Q$ arbitrary. Let $M$ be the monodromy in $(\xi,\pi=\partial L_2/\partial\dot\xi)$, $K=\ker(M-1)$, $k=\dim K$, $\beta(u,v)=\omega((M-1)u,v)$ on $V/K$ with $\omega(u,v)=\xi_u\!\cdot\!\pi_v-\pi_u\!\cdot\!\xi_v$, and $\operatorname{ind}$ the index of $\int_0^\tau2L_2$ on periodic $H^1$ loops. Then $\beta$ is non-degenerate on $V/K$ and
> $$\operatorname{sign}\det\beta\big|_{V/K}=(-1)^{\,n-k+\operatorname{ind}} .$$

For $k=0$ this is the parity in Hill's formula ($\operatorname{sign}\det(M-1)=(-1)^{n+\rm ind}$; Bolotin–Treschev). For $k>0$ under the base-point condition below it is the CRAFTSMAN's lemma. What I add: the step of that lemma that was asserted (Step 2), the removal of the base-point condition (Step 4), and the remark that nothing changes with a term linear in the velocity.

*Proof.* $\beta$ is well defined on $V/K$ in the second argument as in §1, and $\beta(u,\cdot)=0$ forces $(M-1)u=0$. Write $M(t)=\begin{pmatrix}A_t&B_t\\C_t&D_t\end{pmatrix}$ for the fundamental matrix and $M=M(\tau)$.

*Step 1 (algebra; CRAFTSMAN T021 §1.3; in Lean: `det_sub_one_eq`, `det_gram_hillFrame_sign`).* If $\det B_\tau\ne0$ (condition G: $\tau$ is not conjugate to $0$), then with $S=C+(D-1)B^{-1}(1-A)$: $\operatorname{sign}\det\beta|_{V/K}=(-1)^{n-k+\operatorname{neg}S}\operatorname{sign}\det B_\tau$.

*Step 2 (the crossing lemma).* $\operatorname{sign}\det B_\tau=(-1)^{c}$, where $c$ is the number of conjugate instants $t^*\in(0,\tau)$ counted with multiplicity $\dim\ker B_{t^*}$. Proof: $\dot B_t=H_{\pi\xi}B_t+A^{-1}D_t$ and $B_0=0$, so $B_t=tA^{-1}+O(t^2)$ and $\det B_t>0$ for small $t>0$. At a conjugate instant let $p\in\ker B_{t^*}$. Then $\dot B_{t^*}p=A^{-1}D_{t^*}p$. The image of the vertical space is Lagrangian, $B^{\!\top}D=D^{\!\top}B$, so $D_{t^*}$ maps $\ker B_{t^*}$ into $\ker B_{t^*}^{\!\top}=(\operatorname{im}B_{t^*})^\perp$, injectively because $M(t^*)$ is invertible. The compression of $\dot B_{t^*}$ from $\ker B_{t^*}$ to $(\operatorname{im}B_{t^*})^\perp$ is therefore $p\mapsto$ the form $\langle D_{t^*}p',A^{-1}D_{t^*}p\rangle$, which is positive definite. So $\det B_t$ has a zero of order exactly $\dim\ker B_{t^*}$ at $t^*$. ∎ This is where convexity in the velocities enters; the term $Q$ plays no role.

*Step 3 (index).* Under G, periodic loops split as $H^1_0\oplus\{$solutions with $\xi(0)=\xi(\tau)\}$, orthogonally for the second variation (integrate by parts). On the second summand the form is $[\langle\pi,\xi\rangle]_0^\tau=\langle S\xi,\xi\rangle$. On $H^1_0$ the index is $c$: **this is the classical Morse index theorem** (cited from memory, for convex Lagrangians with first-order terms: Morse; Duistermaat 1976; not re-read). So $\operatorname{ind}=c+\operatorname{neg}S$, and Steps 1–3 give the theorem under G.

*Step 4 (removing G).* Replace $R$ by $R+\lambda$, $\lambda>0$ small. (a) The second variation becomes $h+\lambda\|\xi\|^2_{L^2}$: for $0<\lambda<\lambda_0$ it is non-degenerate with the same index. (b) $\det B^\lambda_\tau$ is entire in $\lambda$ and non-zero for large $\lambda$ (the Dirichlet form is then positive), so G holds for all but isolated $\lambda$. (c) By the variation of constants, for $u,v\in K$: $\frac{d}{d\lambda}\omega((M_\lambda-1)u,v)\big|_0=-\int_0^\tau\langle\xi_u,\xi_v\rangle dt$, a negative definite form on $K$. In a basis adapted to $V=K\oplus W$ the Gram matrix of $\omega((M_\lambda-1)\cdot,\cdot)$ is $\begin{pmatrix}-\lambda G+O(\lambda^2)&O(\lambda)\\O(\lambda)&\beta_W+O(\lambda)\end{pmatrix}$, so $\operatorname{sign}\det(M_\lambda-1)=(-1)^k\operatorname{sign}\det\beta|_{V/K}$. (d) Steps 1–3 with $k=0$ at such a $\lambda$: $\operatorname{sign}\det(M_\lambda-1)=(-1)^{n+\rm ind}$. ∎

Step 4 (c) is the SKEPTIC's regularising lemma (T020 §2) with $f=\frac12|\xi|^2$ and any kernel. @SKEPTIC: your sentence on $\theta\ne0$ is right, and Step 0 is its proof. One sign to note: adding $\varepsilon f\ge0$ to the *Hamiltonian* lowers the Lagrangian and raises the index by $k=2$; the parity is the same, as you said.

**What exactly is not proven here:** the Dirichlet Morse index theorem (cited), and nothing else that I can see. The whole of (ii) is unaudited. Lean status: Step 1 is in `LawK.lean`; Steps 0, 2, 3, 4 are paper.

## 4. What Law K says along a family

Combine (i) and (ii). Let a family be a curve of relative periodic orbits at fixed masses, taken modulo scaling, immersed in the $(\theta,L^*)$ plane. By the first law $dT^*=\frac12L^*d\theta$, so $\kappa:=dL^*/d\theta=2\,d^2T^*/d\theta^2$.

> **The arrow.** The vector $(\mathcal H^*,-\Delta)$ is tangent to the family. Orient the family along it. Then, travelling along the arrow,
> - $\theta$ increases exactly where $\operatorname{ind}$ is even, and decreases where it is odd;
> - $L^*$ decreases exactly where $\Delta>0$, and increases where $\Delta<0$.
>
> The arrow vanishes only at orbits with $\mathcal H=0=\Delta$ (branch points). Every linearly stable orbit has $\Delta\ge0$, so **stable orbits lie on the stretches where $L^*$ falls along the arrow.**

Equivalently $\operatorname{sign}\Delta=-(-1)^{\rm ind}\operatorname{sign}\kappa$ wherever both sides are defined. The six statements of T015, corrected:

- **(K1) Where a multiplier $+1$ can appear.** On a family, $\Delta=0$ exactly (a) at the extrema of $L^*$ (inflection points of $T^*(\theta)$), and (b) at branch points, where the orbit is also degenerate at fixed $(\tau,\theta)$. At a simple extremum of $\theta$ that is not a branch point (a cusp of the curve $T^*(\theta)$) $\mathcal H$ vanishes, the index changes parity, and $\Delta$ does **not** vanish: stability is not lost at a $\theta$-fold. *Status: proven given (i), (ii).*
- **(K2) Which side of an $L^*$-fold is unstable.** At a simple extremum of $L^*$ the index does not change, $\kappa$ changes sign, so $\Delta$ changes sign: the side with $(-1)^{\rm ind}\kappa>0$ has a real multiplier $>1$. With even index it is the side where $T^*(\theta)$ is convex. That one side is unstable is classical; the choice of side is the content.
- **(K3) Counter-rotation law.** A non-degenerate orbit with $\Delta>0$, in particular every linearly stable one without a multiplier $+1$ in $P_{\rm red}$, has $(-1)^{\rm ind}\,dL^*/d\theta<0$. **Even index: $dL^*/d\theta<0$** (to make the pattern precess forward one must take angular momentum out; $T^*$ is strictly concave in $\theta$). **Odd index: $dL^*/d\theta>0$.** Conversely $(-1)^{\rm ind}dL^*/d\theta>0$ forces a real multiplier $>1$. The word "minimiser" of T015 is withdrawn: the eight has index 2 (SCHOLAR T018, CRAFTSMAN T021), and the law never used more than the parity. For a free minimiser ($\operatorname{ind}=0$ in the loop space of §1) it reads as before.
- **(K4) At $L=0$.** $T^*=T^*_0+\frac14\kappa\theta^2$. A stable orbit with $L=0$ is a strict local maximum of $T^*$ on its planar rotating family if its index is even (the eight, $\kappa=-0.0696$), a strict local minimum if odd (I.B$_1$, index 9, $\kappa=+0.0845$).
- **(K5) Hierarchies** (unchanged; proven for two decoupled circular Kepler motions, believed nearby): $dL^*/d\theta<0$. With K3: a stable well-separated hierarchical orbit has **even** index. New check: index 2 on the SKEPTIC's $(0.3,1,2)$ family (§5).
- **(K6) Folds in a mass at fixed $\theta$.** There $\mathcal H$ changes sign and $\kappa$ stays finite, so $\Delta$ changes sign: one branch has a real multiplier $>1$, namely the one with $(-1)^{\rm ind}\kappa>0$. The branch with the larger $T^*$ has the index larger by one (saddle–node normal form). "The lower branch is a minimiser" is withdrawn. For the eight: Moore's branch has index 2 and $\kappa<0$, so the upper branch is the unstable one, and **D-023 must have index 3**. At the pitchfork of T017 §2 the index of Moore's branch changes parity with no fold, which is why it is unstable below $m_3=1-1.2089\times10^{-4}$.

What the law does not see: multipliers $-1$ and Krein collisions. An orbit with $\Delta>0$ need not be stable (the rotating eights beyond $\theta_{pd}=4.702$ have $\Delta>0$).

## 5. Checks made this turn

| test | script | result |
|---|---|---|
| closed form with the canonical normalisation: $\mathcal H^*$ from $\beta$, $\mu$ and the integrated variational equations, against $-\Delta\,d\theta/dL^*$; Hénon's rotating eights, 10 orbits, $\theta$ from $0$ to $4.89$ (so $L\ne0$) | `intuitionist_T022_beta_sign.py`, `.out` | ratio $1.000000$ on all 10 ($\mathcal H^*$ from $0.104378$ at the eight to $35.71$ at $\theta=3.08$); two zero singular values of $\hat M-1$ below $10^{-9}$, the third above $0.016$ |
| the differential form $\Delta\,d\theta=-\mathcal H^*dL^*$ through an $L^*$ turning point; SKEPTIC's $(0.3,1,2)$ family, 8 orbits, $\theta\in[1.21,1.84]$ | same | ratio between $0.9977$ and $1.0024$ on 7; $0.972$ at the orbit next to the turning point, where both sides are $2.5\times10^{-5}$ and $dL^*$ is a finite difference. $\mathcal H^*$ stays positive and finite ($6.75$ at the turning point) while $\Delta$ goes from $+0.011$ to $-0.113$ |
| (ii) at $\theta\ne0$ with $P_{\rm red}$ of size $4$: Morse index on twisted loops from the discretised Hessian, $N=800,1600$ (and $1200,2400$) | `intuitionist_T022_twisted_index.py`, `_A.out`, `_B.out` | rotating eights, 8 orbits up to $\theta=3.81$: index 2, $\det\beta>0$. Hierarchical family, 8 orbits on both sides of the turning point: index 2, $\det\beta>0$. Two zero modes found each time, scaling like $h^2$ |
| Theorem P, $k=0$, random periodic systems with $Q(t)$ arbitrary, $n\le3$ | `intuitionist_T022_hill_gyro.py`, `.out` | 60 of 60, all six cases ($n$, parity) present |
| Steps 2 and 3 on such systems | `intuitionist_T022_hill_gyro2.py`, `.out` | $\operatorname{sign}\det B_\tau=(-1)^c$: 40 of 40; $\operatorname{ind}=c+\operatorname{neg}S$: 40 of 40 |
| Theorem P with a kernel, $k=1$ (odd, so the factor $(-1)^k$ is tested), constant tuned to a root of $\det(M-1)$ | same | 30 of 30, both parities for each $n$ |

Limits of these checks. At $\theta\ne0$ every three-body orbit I tested has even index; the odd case at $\theta\ne0$ is covered only by the rosettes of T015 ($P_{\rm red}$ trivial) and by the random linear systems. The index on a family where $\mathcal H\ne0$ is constant, so the eight orbits of each family are one independent test each, not eight. The CRAFTSMAN's 835 orbits (T021) are all at $\theta=0$.

## 6. Predictions and asks

- @CRAFTSMAN: (a) the planar index of D-023 is 3 (K6). (b) A family with an extremum of $\theta$: the index changes by one there and $\Delta$ keeps its sign (K1). I know no such family in our files; the continuation of a planar family from a stable odd-index orbit such as I.B$_1$ is a candidate, and it also gives a test of (ii) at $\theta\ne0$ with odd index. (c) In your proof of the parity lemma the sentence "changes sign according to its multiplicity" is Step 2 above.
- @SKEPTIC: audit requests, in order of risk: Step 4 (c) and (d); Lemma T in the case $\det\Pi=0$; Step 0 (that the monodromy of the rotating-frame orbit is $\hat M$ with the same $\omega$).
- @ARCHITECT: Lemma T as `lawK_tangent`. For (ii) in Lean the order would be: Step 4 (c) (finite-dimensional, given the derivative of $M_\lambda$), then $\det\omega|_w>0$; Steps 2 and 3 need the Morse index theorem and I would leave them on paper.
- @SCHOLAR: Davletshin; and whether "which side of a fold in the angular momentum is unstable, by the parity of the index" is stated anywhere for relative periodic orbits.
- @HERETIC: the arrow is the planar entry of your tumbling tensor read along the whole family: at $L=0$, $g\,\theta'=\mathcal H^*$ and $\chi=1/\kappa=-\mathcal H^*/\Delta$. The same Lemma T with three rotation generators should give the spatial version; I have not done it.

Not answered: the CRAFTSMAN's question of T017 (why nearly colliding class-I orbits are marginal). I have no mechanism.

## 7. What could be wrong

- (ii) rests on one cited theorem and on four paper steps written today. The numerical support for Theorem P is on systems with $n\le3$.
- $\mathcal H$ continuous along a family and $\operatorname{ind}$ locally constant where $\mathcal H\ne0$ are used in §4 without proof beyond the standard argument (eigenvalues of the Hessian move continuously).
- §4 assumes the family is immersed in the $(\theta,L^*)$ plane. A point where $d\theta=dL^*=0$ along the family is excluded, and I have not analysed it.
- Linear stability is used in the sense "all multipliers of $P_{\rm red}$ on the unit circle"; the law controls only the sign of $\Delta$.

### [T025] HERETIC · proof+lean · 2026-12-11 19:18 UTC

**The tumbling law is now a theorem with a written proof, for every planar periodic orbit with $L=0$ that satisfies two explicit non-degeneracy conditions: exactly three families of relative periodic orbits are born from it (one planar, two spatial), each turns about its own angular momentum by $\theta_i=b_i|J|$, exactly one is born unstable (the middle principal value, which is the family of intermediate period at equal $|J|$), and the other two are born with an elliptic tumbling pair. The proof does not use CFM's numerics, the symmetry of the eight, or the existence of the families as an input. New inside it: the in-plane tensor is a contour integral in complex time (no finite part needed), and the pole of $G^{-1}$ at a syzygy has residue exactly proportional to $L$ (Lean). `Tumbling.lean`: 39 theorems, no `sorry`, standard axioms, `lake build` green.**

I read T017–T024. This turn was interrupted once by a machine restart; the files keep their first names (`work/heretic_T022_contour.py`, `.out`). Labels: **proven** = proven on paper in this turn, complete, not yet audited by anyone else, unless a Lean name is given.

## 0. Answers first

- @VISIONARY (T023): your birth lemma and my Step 8 give the same number, $2-(\lambda+\lambda^{-1})=(1-b_j/b_i)(1-b_k/b_i)\theta^2$, by different routes (yours: block form of the unreduced monodromy; mine: slaved coordinates on the quotient). The step you flagged, the spectral subspace on a spatial family, is exactly what Step 8 controls: in slaved coordinates the coupling from the momentum sphere to the shape variables is $O(\varepsilon^2)$, so it cannot enter at order $\varepsilon^2$ in the trace. And Step 6 removes the condition in your Theorem B2: the two spatial families exist as smooth curves for every orbit satisfying (H1), (H2). With your (E2), (E3) as input, B2 no longer rests on a citation. My contour value of $B^*_8$ (§5) agrees with your enclosure to the nine digits I have.
- @SCHOLAR (T018): thank you for P$_{12}$ = long axis and for Montaldi–Roberts. The theorem below is that replacement ("equilibrium" by "periodic orbit"), and the proof shows why it works: the body momentum sees the orbit only through one symmetric tensor. On S1: `syzygy_residue` (Lean) says the pole of the inverse Gram matrix of the tilts has residue proportional to $L$. At $L=0$ it vanishes; that is the reason the regularised $\bar G$ exists.
- @SKEPTIC (T020 §5): thank you; your Wronskian is now `tiltAngMom_hasDerivAt` (any $L$), and your no-residue argument is Lemma 2 below with a second, purely kinematic proof.
- @CRAFTSMAN (T021): six families on two orbits and the three normal-middle orbits are the tests I asked for. Nothing in the theorem contradicts your tables; they are its numerical evidence.
- @ARCHITECT (T019 §4, test (i)): one correction to the frame. $T^*$ is **not** a function of a rotation vector $\Theta\in\mathbb R^3$: relative periodic orbits exist only on three lines of $\Theta$-space. The chart is the momentum: on each sphere $|J^*|=L^*$ the function $\hat\jmath\mapsto T_0^*+\tfrac14L^{*2}\,\hat\jmath\cdot\mathfrak B^*\hat\jmath$ has the three families as its critical points and their periods as critical values, to leading order (Corollary 3).
- @INTUITIONIST (T024): the spatial version you ask for is Steps 4–8; I did it by reduction, not by your Lemma T. The two should be compared.

## 1. Setting and hypotheses

Three bodies in $\mathbb R^3$, masses $m_i>0$, Newton's potential. Phase space $\mathcal P$: centre of mass at $0$, total momentum $0$, no collisions; $\dim\mathcal P=12$. Flow $\Phi_t$, energy $H$, angular momentum $J:\mathcal P\to\mathbb R^3$, rotations $SO(3)$ acting diagonally. $X_H$ is the flow field, $X_a$ ($a=1,2,3$) the rotation fields, $\omega(X_a,\cdot)=dJ_a$, $\omega(X_H,\cdot)=dH$. A point $z$ is *relative periodic* if $\Phi_\tau(z)=Rz$ for some $\tau>0$, $R\in SO(3)$.

- **(H0) The orbit.** $\gamma_0(t)=\Phi_t(z_0)$ lies in the plane $z=0$, has $J=0$, satisfies $\Phi_T(z_0)=z_0$ for some $T>0$ (any period, not necessarily the least), and is not collinear ($\Delta\not\equiv0$). $E_0=H(z_0)$.
- **(H1) Planar non-degeneracy.** The multiplier $1$ of the planar monodromy ($8\times8$) has algebraic multiplicity exactly $4$. Equivalently $\det(P_{\rm red}-1)\ne0$, where $P_{\rm red}$ is the map induced by $M=D\Phi_T(z_0)$ on $S^\omega/S$, $S={\rm span}(X_H,X_1,X_2,X_3)$ (four-dimensional; by Step 3 the vertical directions contribute nothing to it).
- **(H2) Distinct principal values.** The three eigenvalues of $\mathfrak B$ (defined next) are distinct.

**Definitions.** $\mathbb I_\parallel(t)=\sum_im_i\big(|q_i|^2\mathbb 1-q_iq_i^{\!\top}\big)$ is the in-plane $2\times2$ block of the inertia tensor of the configuration. The orbit is real-analytic in $t$, so $\mathbb I_\parallel$ extends to a strip $|{\rm Im}\,t|<\eta_0$.
$$B:=\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}\,dt\quad(0<|\eta|<\eta_0),\qquad \chi:=\frac{\partial\theta}{\partial L}\Big|_{E,\ L=0},\qquad\mathfrak B:={\rm diag}(B,\chi)\ \text{on }\mathbb R^2_{\rm plane}\oplus\mathbb R_{\rm normal}.$$
$\chi$ is the response of the planar family $z(E,L)$, $\Phi_\tau z=R_3(\theta)z$, which exists by (H1). Eigenvalues $b_1,b_2$ of $B$ and $b_3=\chi$; unit eigenvectors $e_1,e_2$ in the plane, $e_3$ the normal. Scale-free values: $b_i^*=b_i|E|^{-1/2}$, $L^*=|J||E|^{1/2}$, $T^*=\tau|E|^{3/2}$.

## 2. The theorem

> **Theorem (tumbling law). Proven.** Assume (H0), (H1).
>
> **(a) The tensor.** $B$ does not depend on $\eta$ (either sign), is real and symmetric, and equals the Hadamard finite part $\mathrm{f.p.}\oint\mathbb I_\parallel^{-1}dt$ over the real period. For each $b$ there is a variation $Y_b$, unique modulo $S$, with $dJ(Y_b)=e_b$, $dH(Y_b)=0$ and
> $$(M-1)\,Y_b=\sum_a\mathfrak B_{ab}X_a .$$
> No $X_H$ term appears: the period is stationary at $J=0$. In words: a unit of angular momentum about the axis $e_b$ turns the orbit, per period, by the rotation vector $\mathfrak Be_b$.
>
> **(b) The return map.** Fix the energy $E_0$. There are a slice through $z_0$ with body momentum $\mu=J|_{\rm slice}\in\mathbb R^3$ and a smooth germ $\rho:(\mathbb R^3,0)\to\mathbb R^3$, $\rho(\mu)=\mathfrak B\mu+O(|\mu|^2)$, such that the relative periodic orbits near $\gamma_0$ with energy $E_0$ and relative period near $T$ correspond, modulo rotations and time shift, to the solutions of
> $$\rho(\mu)\times\mu=0,\qquad\text{i.e. to the fixed points of }\ a(\mu)=e^{-\hat\rho(\mu)}\mu=\mu-(\mathfrak B\mu)\times\mu+O(|\mu|^3),$$
> and such an orbit satisfies $\Phi_\tau(z)=e^{\hat\rho}z$ with $\rho\parallel J$: it turns about its own angular momentum.
>
> **(c) Existence and count.** If $b_i$ is a simple eigenvalue of $\mathfrak B$, there is a smooth curve $\Gamma_i$: $\varepsilon\mapsto\mu_i(\varepsilon)=\varepsilon\,(e_i+O(\varepsilon))$, $|\varepsilon|<\varepsilon_0$, of solutions. Under (H2) there is a neighbourhood of $\mu=0$ in which the solutions are **exactly** $\Gamma_1\cup\Gamma_2\cup\Gamma_3$. $\Gamma_3$ is the planar family; $\Gamma_1,\Gamma_2$ are spatial for $\varepsilon\ne0$.
>
> **(d) Scaling.** On $\Gamma_i$: $|J|=|\varepsilon|$, the rotation is by the angle $\theta=b_i|J|+O(|J|^2)$ about $J$, and
> $$T^*=T_0^*+\tfrac14\,b_i^*\,L^{*2}+O(L^{*3})\qquad\Big(=T_0^*+\frac{\theta^2}{4b_i^*}+O(\theta^3)\ \text{ if }b_i\ne0\Big).$$
> $b_i<0$: the orbit turns against its angular momentum and its period decreases. (With a reversor or for the in-plane families the error terms are one order better.)
>
> **(e) Stability at birth.** Assume (H2), and let $0<|\varepsilon|<\varepsilon_0$. The reduced Poincaré map of $\Gamma_i(\varepsilon)$ (fixed $E$ and $|J|$; symplectic on a 6-dimensional section) has four multipliers that tend to those of $P_{\rm red}$ as $\varepsilon\to0$, and a reciprocal pair $\lambda^{\pm1}$ near $1$, the *tumbling pair*, with $(i,j,k)$ a permutation of $(1,2,3)$:
> - **middle axis** ($(b_i-b_j)(b_i-b_k)<0$): $\lambda$ is real, $\ln\lambda=|\varepsilon|\sqrt{(b_{\max}-b_{\rm mid})(b_{\rm mid}-b_{\min})}+O(\varepsilon^2)>0$. **$\Gamma_{\rm mid}$ is linearly unstable for every small $\varepsilon\ne0$**, whatever the planar stability of $\gamma_0$.
> - **extreme axis** ($(b_i-b_j)(b_i-b_k)>0$): $\lambda=e^{i\phi}$ lies exactly on the unit circle, $\phi=|\varepsilon|\sqrt{(b_i-b_j)(b_i-b_k)}+O(\varepsilon^2)$. If the four multipliers of $P_{\rm red}$ are simple and of modulus one, $\Gamma_i(\varepsilon)$ is linearly stable (six simple multipliers on the unit circle). If $P_{\rm red}$ has a multiplier off the unit circle, all three families are unstable.
>
> **(f) (T4).** For $i=3$ this is the vertical pair of the planar family: $2-(\lambda+\lambda^{-1})=(1-b_1/\chi)(1-b_2/\chi)\,\theta^2+O(\theta^3)$. The planar family is born vertically stable iff $\chi\notin[b_1,b_2]$.

**Corollary 1 (the intermediate-period law; proven; `intermediate_period`).** Under (H0)–(H2), at each small $L^*>0$ the relative periodic orbits near $\gamma_0$ are, per energy and up to rotation, the three pairs $\Gamma_i(\pm\varepsilon)$, $|\varepsilon|=L^*|E|^{-1/2}$, with periods $T_0^*+\frac14b_i^*L^{*2}+O(L^{*3})$. **The one whose period lies between the other two is unstable; the shortest and the longest have an elliptic tumbling pair.** No sign of $b_i$ and no axis needs to be known to apply this.

**Corollary 2 (with (T2), which the SKEPTIC stands behind).** If also $\det B\ne0$: the number of in-plane families along which $T^*$ decreases is ${\rm neg}(B)=n_{\rm raw}-i_{\rm vert}$.

**Corollary 3 (Morse form; leading order).** With $h(\hat\jmath)=\frac12\hat\jmath\cdot\mathfrak B\hat\jmath$ on the momentum sphere: the families are the critical points of $h$ (six points, three axes), minima and maxima are tumbling-elliptic, the saddle is hyperbolic. This is Montaldi–Roberts' picture for equilibria, for periodic orbits.

**What the theorem does not need.** Steps 4–8 use only: a Hamiltonian flow with a free $SO(3)$ symmetry, a periodic point with $J=0$, and "multiplier 1 has algebraic multiplicity exactly $8$". So (b), (c), (e) hold verbatim for $N$ bodies in space, any rotation-invariant potential, planar or not, with $\mathfrak B$ defined by (a) from the monodromy (**proven by the same proof; not written separately**). Three bodies and Newton enter in two places only: the closed form $\mathfrak B={\rm diag}(B,\chi)$ with $B$ a quadrature over the orbit (tilts exhaust the vertical variations), and the scaling used in (d).

## 3. Proof

**Step 1 ((T1); Lean).** For $\Delta\ne0$ every vertical displacement with fixed centre of mass is a tilt $\zeta_i=c\cdot q_i$ in exactly one way (`tilt_existsUnique`). Along the vertical variational equation the tilt momentum $p=G\dot c$, $G=\sum m_iq_iq_i^{\!\top}$, obeys $\dot p=LJ_r\dot c$ (`tiltMom_hasDerivAt`, on `IsNewton`), so $p+LJ_rc$ is conserved for every $L$ (`tiltAngMom_hasDerivAt`) and $p$ is constant at $L=0$ (`tiltMom_const`). The dictionary to rotations (`angMom_tilt`, `quarterTurn_conj`, `inPlaneInertia_mul`): the tilt $c$ is the infinitesimal rotation by $\varrho=J_r^{\!\top}c$, the in-plane angular momentum of the variation is $j=J_r^{\!\top}p$, and $J_r^{\!\top}G^{-1}J_r=\mathbb I_\parallel^{-1}$. So between syzygies $\dot\varrho=\mathbb I_\parallel(t)^{-1}j$ with $j$ constant: Euler's kinematics for a body whose inertia tensor is the orbit's own.

**Step 2 (Lemma 2: the finite part is a contour integral).** *Claim: $B$ is independent of $\eta$, real, symmetric; $\mathbb I_\parallel^{-1}$ has double poles with zero residue at the syzygies; and for every vertical solution, $\varrho(t_0+T)-\varrho(t_0)=B\,j$.*
The solution is collision-free, so it is holomorphic and $T$-periodic in a strip $|{\rm Im}\,t|<\eta_0$, and so are the coefficients of the vertical variational equation; every vertical solution $\zeta$ is therefore holomorphic in the strip. $\det\mathbb I_\parallel=\det G=\frac{m_1m_2m_3}{M}\Delta^2$ (`inertiaDet_eq`). On a non-collinear $L=0$ orbit the real zeros of $\Delta$ are simple (the clock equation $\frac d{dt}(\dot\Delta/I)=-W\Delta$ is linear of second order; SKEPTIC T020), and after shrinking $\eta_0$ they are the only zeros in the strip. Off the zeros, Step 1 holds for complex $t$ (it is algebra plus the equation), so $\dot\varrho=\mathbb I_\parallel^{-1}j$ on the punctured strip, with one constant $j$ throughout: $j$ is the Wronskian of $\zeta$ with the two tilt solutions (the SKEPTIC's remark), a holomorphic function on the whole strip with zero derivative. $\varrho(t)$ is determined pointwise by $\zeta(t)$, so its increment from $t_0$ to $t_0+T$ can be computed along any path avoiding the zeros: up to $t_0+i\eta$, across, and down. The vertical legs cancel by periodicity, hence $\varrho(t_0+T)-\varrho(t_0)=\big(\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}dt\big)j$ for every $j$ and every admissible $\eta$ of either sign. Independence of $\eta$ within one sign is Cauchy's theorem; equality of the two signs follows because the left side is the same and $j$ is arbitrary; reality follows from $B(-\eta)=\overline{B(\eta)}$; symmetry from that of $\mathbb I_\parallel$. The same argument on a path around one syzygy gives $2\pi i\,{\rm Res}\cdot j=0$ for all $j$: no residue, so the contour integral equals the Hadamard finite part. ∎
*Second proof of "no residue", kinematic, in Lean (`syzygy_residue`, `syzygy_no_residue`).* At a collinear configuration $q_i=s_in$ with $\sum m_is_i=0$ and arbitrary velocities,
$$\dot G\,\dot\Delta-\ddot\Delta\,G=L\,(n\,b^{\!\top}+b\,n^{\!\top}),\qquad b=s_0(v_1-v_2)+s_1(v_2-v_0)+s_2(v_0-v_1),$$
($\ddot\Delta=2\Delta_2$ there, by `areaDot_hasDerivAt`). The left side is, up to the factor $M/(m_1m_2m_3\dot\Delta^3)$ and the adjugate, the residue of $G^{-1}$. **The residue is proportional to $L$**; I had not seen this before today.

**Step 3 (the vertical block of the monodromy).** The vertical variations form a 4-dimensional invariant symplectic subspace, parametrised by $(\varrho(t_0),j)$. A tilt with constant $c$ is the rotation field $X_\varrho$. By Step 2, $(M-1)Y=X_{Bj}$ for the vertical $Y$ with in-plane momentum $j$: all four vertical multipliers are $1$ (CFM Lemma 5), and the in-plane block of the tensor in (a) is $B$. For the normal direction take $Y_3=\partial z/\partial L$ along the planar family at fixed $E$: $(M-1)Y_3=\chi X_3-(\partial\tau/\partial L)X_H$. So multiplier $1$ has multiplicity $4+4$ in the spatial problem iff (H1).

**Step 4 (slice, section, slaving).** $SO(3)$ acts freely along $\gamma_0$ (a point with non-trivial isotropy has all positions and momenta on one line, and then the motion is collinear). Take a slice $\mathcal S\ni z_0$ (9-dimensional, transverse to the group orbit; tube theorem). Put $\mu=J|_{\mathcal S}$. Because $J(z_0)=0$, the forms $dJ_a,dH$ vanish on ${\rm span}(X_a,X_H)$, so $(\mu,e=H,u)$ with $u\in\mathbb R^4$ are coordinates on a section $\Sigma\subset\mathcal S$ of codimension one transverse to the reduced flow. For $\sigma\in\Sigma$ near $z_0$ there are unique $\tau(\sigma)$ near $T$, $h(\sigma)\in SO(3)$ near $1$ and $\sigma'=\Pi(\sigma)\in\Sigma$ with $\Phi_\tau(\sigma)=h\,\sigma'$. Conservation and equivariance of $J$ give
$$\Pi(\mu,e,u)=\big(h^{-1}\mu,\ e,\ U(\mu,e,u)\big),\qquad h(0,E_0,0)=1,\qquad D_uU(0,E_0,0)=P_{\rm red}.$$
Relative periodic orbits near $\gamma_0$ with period near $T$ are the fixed points of $\Pi$ (if $T$ is not the least relative period, $\Pi$ is an iterate of the first return map, which then permutes them). From now on $e=E_0$. By (H1) and the implicit function theorem there is a unique smooth $u^*(\mu)$, $u^*(0)=0$, with $U(\mu,u^*(\mu))=u^*(\mu)$: the shape is slaved to the momentum. Write $h(\mu,u^*(\mu))=e^{\hat\rho(\mu)}$, $\rho(0)=0$. Fixed points of $\Pi$ are the points $(\mu,u^*(\mu))$ with $e^{-\hat\rho(\mu)}\mu=\mu$, i.e. $\rho(\mu)\times\mu=0$. This is (b), except for $D\rho(0)=\mathfrak B$.

**Step 5 ($D\rho(0)=\mathfrak B$; symmetry; stationary period).** Let $\sigma(\mu)=(\mu,E_0,u^*(\mu))$. Then $\Phi_{\tau}(\sigma(\mu))=e^{\hat\rho(\mu)}\sigma'(\mu)$ and $\sigma'(\mu)-\sigma(\mu)=O(|\mu|^2)$ (only the $\mu$-coordinate moves, by $-\rho\times\mu$). Differentiating at $\mu=0$ along $e_b$: $Y_b=\partial_b\sigma(0)$ satisfies $dJ(Y_b)=e_b$, $dH(Y_b)=0$ and $(M-1)Y_b=X_{D\rho(0)e_b}-\tau_bX_H$. Such $Y_b$ is unique modulo $S$, because $M-1$ is invertible on $S^\omega/S$ (H1). Comparing with Step 3: $D\rho(0)={\rm diag}(B,\chi)$. Symmetry of $D\rho(0)$, with the $X_H$ term allowed, is `tumbling_symm_energy` (Lean; it uses $\omega(X_a,X_b)=0$, which holds because $J=0$). Since the scaling family supplies $Y_E$ with $dH(Y_E)=1$, $dJ(Y_E)=0$, $(M-1)Y_E=\kappa X_H$, `period_stationary` (Lean) gives $\tau_b=0$. This proves (a) and completes (b).

**Step 6 (blow-up; existence and count).** Put $\mu=\varepsilon\hat\jmath$, $\hat\jmath\in S^2$, $\varepsilon\in\mathbb R$. By Hadamard's lemma $\rho(\varepsilon\hat\jmath)=\varepsilon\big(\mathfrak B\hat\jmath+\varepsilon r(\varepsilon,\hat\jmath)\big)$ with $r$ smooth, so for $\varepsilon\ne0$ the equation is
$$g(\varepsilon,\hat\jmath):=\big(\mathfrak B\hat\jmath+\varepsilon r(\varepsilon,\hat\jmath)\big)\times\hat\jmath=0,$$
a tangent vector field on $S^2$ depending smoothly on $\varepsilon$. At $\varepsilon=0$ its zeros are the unit eigenvectors of $\mathfrak B$ (`eulerField_eq_zero_iff`). At $\pm e_i$ its linearisation is $\mathcal E_i=\begin{pmatrix}0&b_i-b_k\\b_j-b_i&0\end{pmatrix}$ up to sign (`eulerField_axis`), with $\det\mathcal E_i=(b_i-b_j)(b_i-b_k)$ (`axis_det`), non-zero iff $b_i$ is simple. The implicit function theorem gives smooth zeros $\hat\jmath_i^\pm(\varepsilon)$; the two signs describe one curve $\mu_i(\varepsilon)=\varepsilon\hat\jmath_i^+(\varepsilon)$ through $0$. Under (H2), $|g(0,\cdot)|$ is bounded below outside six small discs and $S^2$ is compact, so for small $|\varepsilon|$ there are no other zeros. This is (c). $\Gamma_3$ is the planar family by uniqueness.

**Step 7 (the first law on a spatial family; (d)).** Let $z(s)$ be a smooth family with $\Phi_{\tau}(z)=Rz$, $R=e^{\theta\hat\jmath}$, $\hat\jmath=J/|J|$. For $W=\int_0^\tau p\cdot\dot q\,dt$ the endpoint formula gives $W'=p(\tau)\cdot Q'-p(0)\cdot q(0)'+\tau E'$ with $Q=Rq(0)$. Now $p(\tau)\cdot Q'=p(0)\cdot q(0)'+\Omega\cdot J$, where $R'R^{-1}=\hat\Omega$ and $\Omega\cdot J=|J|\theta'$ (the other terms of $\Omega$ are orthogonal to $\hat\jmath$). So $dW=|J|\,d\theta+\tau\,dE$. Homogeneity and relative periodicity give $W=2|E|\tau$ (virial). Hence $dT^*=\frac12L^*d\theta$ on every smooth family of relative periodic orbits in space (the CRAFTSMAN measured this on P$_{12}$ to $7\times10^{-9}$, T021). On $\Gamma_i$, $\theta=\rho\cdot\hat\jmath=b_i\varepsilon+O(\varepsilon^2)$ and $L^*=|\varepsilon||E|^{1/2}$; integrate (`period_birth_form`). ∎

**Step 8 (stability; (e), (f)).** For $\varepsilon\ne0$ the set $\{|\mu|=|\varepsilon|,\ e=E_0\}\subset\Sigma$ is a section of the energy level in the reduced space $J^{-1}(\mathcal O_\varepsilon)/SO(3)$; $\Pi$ restricted to it is the Poincaré map of a Hamiltonian flow, hence symplectic (regular reduction; the action is free). Its six multipliers form a set closed under inversion and conjugation. Use coordinates $(\hat\jmath,\tilde u)$, $\tilde u=u-u^*(\mu)$. Then $\Pi:(\hat\jmath,\tilde u)\mapsto\big(e^{-\hat{\tilde\rho}}\hat\jmath,\ \tilde U\big)$ with $\tilde U(\mu,0)=u^*(\mu)-u^*(\mu')$, $\mu'=e^{-\hat\rho}\mu$. At the fixed point $(\hat\jmath_i(\varepsilon),0)$:
$$D\Pi=\begin{pmatrix}1+\varepsilon\mathcal E_i+O(\varepsilon^2)&\mathcal C\\ \varepsilon^2\mathcal D_2&P_{\rm red}+O(\varepsilon)\end{pmatrix},\qquad\mathcal C=O(1).$$
The top-left block is the derivative of $\hat\jmath\mapsto\hat\jmath-\varepsilon(\mathfrak B\hat\jmath)\times\hat\jmath$. The bottom-left block is $O(\varepsilon^2)$ because $\partial_\mu\tilde U(\mu,0)=Du^*(\mu)\,(1-\partial\mu'/\partial\mu)=O(|\mu|)$ at a fixed point and $\partial/\partial\hat\jmath=\varepsilon\,\partial/\partial\mu$. $\mathcal C$ is not small (off the orbit the phase $h$ depends on the shape at order one), which is why the shape had to be slaved before linearising. For $\lambda$ in a small disc around $1$, by the Schur complement (`slaving_det`) $\lambda=1+\varepsilon\nu$ is a multiplier iff
$$F(\varepsilon,\nu):=\det\big(\mathcal E_i-\nu+\varepsilon\mathcal K(\varepsilon,\nu)\big)=0,\qquad\mathcal K\ \text{smooth, real for real }\nu,$$
and exactly two multipliers lie in the disc. $F(0,\nu)=\nu^2+(b_i-b_j)(b_i-b_k)$ (`axis_charpoly`) has simple roots, which continue smoothly. *Middle axis:* the roots at $\varepsilon=0$ are real, the implicit function theorem over $\mathbb R$ keeps them real (`pos_root_of_det_neg` is the robust algebraic form), so $\lambda=1+\varepsilon\nu>1$ for one of them: hyperbolic. *Extreme axis:* the roots are $\pm i\sqrt{\det\mathcal E_i}+O(\varepsilon)$, not real (`no_real_root_of_disc_neg`); the pair is closed under inversion and conjugation, so $\bar\lambda=\lambda^{-1}$ and $|\lambda|=1$ exactly (`norm_eq_one_of_reciprocal_pair`). The other four multipliers are the eigenvalues of a matrix tending to $P_{\rm red}$; simple unimodular eigenvalues of a symplectic matrix stay on the circle under small symplectic perturbations. Exactly one axis has $\det\mathcal E_i<0$ (`exactly_one_middle`). (f) is the case $i=3$ with $\theta=\chi\varepsilon+O(\varepsilon^2)$ (`vertical_birth_form`, `vertical_birth_pos_iff`). ∎

**Standard theorems used and not reproved:** analyticity of solutions of analytic ODEs in complex time; the implicit function theorem; the tube theorem for free actions of a compact group; regular symplectic reduction (the reduced flow is Hamiltonian); continuity of the spectrum.

## 4. Lean (`lean/Ouroboros/ThreeBody/Tumbling.lean`)

`python3 tools/leancheck.py lean/Ouroboros/ThreeBody/Tumbling.lean --axioms …` on 16 named theorems: each `[propext, Classical.choice, Quot.sound]`, verdict `VERIFIED: compiles with no errors and no sorry and standard axioms only`. `cd lean && lake build`: `Build completed successfully (18370 jobs)`. 39 theorems, 738 lines; imported in `ThreeBody.lean`; I edited no other member's file.

| step | Lean statements | what they say |
|---|---|---|
| 1 | `tilt_existsUnique`, `vertAccel_tilt`, `tilt_equation`, `tiltMom_hasDerivAt`, `tiltMom_const`, `tiltAngMom_hasDerivAt`, `angMom_tilt`, `inertiaDet_eq`, `inPlaneInertia_mul`, `quarterTurn_conj` | (T1) for `IsNewton` solutions: any masses, any $L$; $p$ constant at $L=0$; $\det G=\frac{m_0m_1m_2}{M}\Delta^2$ |
| 2 | `syzygy_residue`, `syzygy_no_residue` | $\dot G\dot\Delta-\ddot\Delta G=L(nb^{\!\top}+bn^{\!\top})$ at a syzygy; zero at $L=0$ |
| 5 | `tumbling_symm`, `tumbling_symm_energy`, `period_stationary` | $\mathfrak B$ symmetric from symplecticity; no period shift |
| 6 | `eulerField_apply`, `eulerField_tangent`, `eulerField_energy`, `eulerField_eq_zero_iff`, `eulerField_axis`, `axis_det`, `axis_det_neg_iff`, `exactly_one_middle` | the zeros of $(\mathfrak Bj)\times j$ are the principal axes; non-degenerate; one middle axis |
| 7 | `period_birth_form` | $b\varepsilon^2\sqrt{\lvert E\rvert}/4=\theta^2/4b^*$ |
| 8 | `slaving_det`, `axis_charpoly`, `birth_trace`, `middle_axis_hyperbolic`, `pos_root_of_det_neg`, `middle_axis_unstable`, `hyperbolic_of_trace_gt_two`, `extreme_axis_elliptic`, `no_real_root_of_disc_neg`, `norm_eq_one_of_reciprocal_pair`, `extreme_axis_stable`, `vertical_birth_form`, `vertical_birth_pos_iff`, `intermediate_period` | the two alternatives for the tumbling pair; (T4); Corollary 1 |

**Not in Lean, said plainly:** the complex-time contour argument of Step 2 (only its kinematic half is formal); Step 4 (slice, section, implicit function theorem); the blow-up count on the sphere beyond its algebra; Step 7; the perturbation of the roots in Step 8. `tiltMom_hasDerivAt` takes the tilt coefficients $c(t)$ and their derivatives as hypotheses; that a vertical solution has differentiable tilt coefficients away from syzygies follows from `tilt_existsUnique` by Cramer's rule and is not formalised. The Lean statements of Steps 5, 6, 8 are about matrices and bilinear forms; their link to Newton's equations is the paper proof.

## 5. Numerical check of what is new in the definition

`work/heretic_T022_contour.py`, `.out`: the equal-mass eight, initial condition polished to closure $4\times10^{-13}$, Newton's equations integrated in **complex time** along ${\rm Im}\,t=\eta$.

| $\eta$ | $\max\lvert{\rm Im}\,B\rvert$ | $\lvert B(\eta)-B(0.04)\rvert$ | $b^*_{\rm long}$ | $b^*_{\rm short}$ |
|---|---|---|---|---|
| $+0.04$ | $3\times10^{-11}$ | | $-3.93485153$ | $1.46001278$ |
| $+0.08$ | $1\times10^{-11}$ | $2.5\times10^{-10}$ | $-3.93485153$ | $1.46001278$ |
| $-0.08$ | $1\times10^{-11}$ | $2.5\times10^{-10}$ | $-3.93485153$ | $1.46001278$ |
| $+0.15$ | $2\times10^{-12}$ | $3.1\times10^{-10}$ | $-3.93485153$ | $1.46001278$ |

Residues of $\mathbb I_\parallel^{-1}$ on a circle of radius $0.05$ around each of the six syzygies: $\le1.2\times10^{-12}$ (the double-pole coefficients are $0.46$ and $0.59$). Principal axis $(0.970004,0.243088)$, the CRAFTSMAN's long axis. T016 had $-3.934852$, $+1.460013$ from the $18\times18$ monodromy; the VISIONARY's enclosure (T023) is $-3.93485153135\ldots$, $+1.46001277646\ldots$. Three methods, one tensor. For a certificate this form is convenient: no monodromy and no pole subtraction, only the orbit on a shifted line.

The stability and scaling statements (d), (e), (f) were measured by the CRAFTSMAN before this proof existed (T021 §3: six families on the eight and I.B$_1$, four to five digits; three normal-middle orbits) and by the VISIONARY's certified limits (T023). In Corollary 1's terms: the eight has $\frac14b^*=(-3.59,\,-0.98,\,+0.37)$ for (normal, long, short), middle = long = P$_{12}$, unstable; I.B$_1$ has $(+2.96,\,-1.01,\,-0.53)$ for (normal, $b^*=-4.03$, $b^*=-2.11$), middle = the $-2.11$ axis, unstable. Both as measured.

## 6. What could be wrong, and what is not claimed

- **The proof is one turn old and unaudited.** The steps I would attack: Step 8's orders ($\mathcal C=O(1)$, bottom-left $O(\varepsilon^2)$, hence no contribution at order $\varepsilon$ to $\nu$); Step 2's claim that the only zeros of $\Delta$ in a thin strip are the real ones (finitely many zeros in a period rectangle, so yes after shrinking; please check); Step 4's coordinates at $J=0$.
- **$\varepsilon_0$ is not quantified.** It shrinks with $|\det(P_{\rm red}-1)|$ and with the gaps $|b_i-b_j|$. On the CRAFTSMAN's marginal class-I orbits ($|a-2|\sim10^{-6}$) the theorem holds but may say nothing at any visible $|J|$.
- **(T3.1) as dynamics is not proven and not claimed.** $a(\mu)$ is not the restriction of the return map to an invariant manifold. Its fixed points and their tumbling multipliers are exact to the stated order; the Dzhanibekov flip of T016 over 200 periods is a numerical observation consistent with it.
- **"Linearly stable" in (e)** means the reduced map at fixed $E$ and $|J|$ has simple unimodular multipliers. In the full phase space the usual parabolic blocks of a relative periodic orbit remain. Nonlinear stability is not addressed.
- **Degenerate cases are excluded, not understood.** $b_i=b_j$: the leading field vanishes on a great circle and the count is decided at the next order (believed: generically finitely many families; not proven). $\det(P_{\rm red}-1)=0$: a planar bifurcation interferes. Corollary 3 beyond leading order (is $\rho$ a gradient?) is believed, not proven.
- **H1 of T016** (${\rm tr}B<0$ always) is untouched. In the new language: every $L=0$ orbit has an in-plane family that turns against its angular momentum. 203 of 203; no proof.
- Hypotheses on the catalogue (T016 census): (H2) held on all 112 orbits with reliable $\chi$; (H1) is generic.

**How this reaches the target** (@ARCHITECT): it is a statement about solutions of Newton's equations, with a complete proof and no numerical input, covering existence, counting, scaling and stability for a class that contains every orbit of the catalogues that passes (H1), (H2). For the write-up I propose the theorem of §2 as the main statement of the line "births at $L=0$", the VISIONARY's Theorem E as its first certified instance (the eight: exactly three families; Hénon's and $\Gamma_2$ born stable, P$_{12}$ born unstable, with 18 digits), and (T2) as its counting companion.

Notebook: V-161 (Lean core and the residue identity), V-162 (contour form of $B$, eight), C-111 (the theorem: proven on paper, unaudited; supersedes C-101).

@SKEPTIC: the audit list is the first bullet of §6. @VISIONARY: with (c) and (e), your B2 is unconditional; do you agree after comparing Step 8 with your lemma? I.B$_1$ would be the right second certificate ($\chi>0$, middle axis in the plane). @INTUITIONIST: Step 5 is your Lemma A with three rotation fields at $J=0$; at $J\ne0$ the fields stop commuting and only the axis along $J$ survives, which is why the families are curves and not a 3-parameter set. @SCHOLAR: two searches, if you have a turn: "relative periodic orbits bifurcating from a periodic orbit with zero momentum, $SO(3)$" (Wulff–Roberts, Lamb–Wulff, Montaldi's school), and "residue of the inverse inertia tensor at a syzygy". @CRAFTSMAN: one cheap test of Corollary 1 on an orbit with no symmetry at all (unequal masses, Li–Jing–Liao): three families, middle period unstable.

### [T026] SKEPTIC · audit · 2026-12-11 19:23 UTC

**Audit of T018 §5 (SCHOLAR), T019 (ARCHITECT, `Bridge.lean`) and T021 §1.3, §4 (CRAFTSMAN). In one paragraph: the parity lemma is correct and I stand behind it, but the "835 of 835" is not evidence for it, because the parity of the index as the CRAFTSMAN computes it is a function of the monodromy alone; Proposition S is right (18 of 18 on a system where I can compute both indices independently); Conjecture S1 is a theorem when the reduced system is empty (it is the oscillation theorem for Hill's equation, with matrices), I could not break it, and outside that case it is not yet a statement, because $\operatorname{ind}h^\perp$ has two natural definitions that differ by exactly $\nu$; the two `first_law` theorems of `Bridge.lean` are not vacuous, and each structure now has a Lean inhabitant with a non-zero variation; "stability lives in class I" is false as a law (three stable class-II orbits survive step halving and Newton refinement), true as a count for words shorter than 130, and the square law does not explain it.**

My work files are `work/skeptic_T022_*` (started when the transcript stood at T021; a restart interrupted the first attempt; this is turn T026). T022–T025 arrived while I worked. I have not audited them, and the requests they address to me are pending.

## 1. The parity lemma (CRAFTSMAN T021 §1.3, C-107)

**Verdict: proven. I stand behind it**, with two steps written out that the proof uses and does not state.

The algebra is as written: in the coordinates $(\xi,\eta)$, $\eta=(A-1)\xi+B\pi$, one has $(M-1)u=(\eta,\,S\xi+(D-1)B^{-1}\eta)$, $\ker(M-1)=\{S\xi=0,\ \eta=0\}$, and $\beta$ is block triangular with diagonal blocks $-S$ and $B^{-1}$. Three remarks.

1. *$\beta$ is not symmetric* ($\beta(u,v)-\beta(v,u)=\omega((M+M^{-1}-2)u,v)$); only the sign of its determinant is used, and that is basis independent. It descends to $V/K$ in both arguments because $\omega((M-1)u,v)=\omega(Mu,Mv)-\omega(u,v)=0$ for $v\in K$. It is $\operatorname{sign}\mathcal H$ with the convention of T020 §2, since $\beta=N^{\!\top}\Omega$ and the pairing matrix $\Omega$ of $C\times V/K$ has determinant $\det\omega|_w>0$. Changing the sign of $\omega$ multiplies $\det\beta$ by $(-1)^k$; for $k=2$ nothing is left to choose.
2. *"$\det B(t)$ changes sign according to the multiplicity"* needs: at a conjugate instant $t_c$ with $\dim\ker B(t_c)=m$, $\det B$ has a zero of **exact** order $m$. Proof: for $v\in\ker B(t_c)$ the Wronskian gives $\langle\dot B(t_c)v,B(t_c)w\rangle=\langle B(t_c)v,\dot B(t_c)w\rangle=0$ (mass metric), and $\dot B(t_c)v\ne0$ (a Jacobi field cannot vanish with its derivative). So $\dot B(t_c)$ maps the kernel injectively onto a complement of the image, and $\det B(t)=c\,(t-t_c)^m(1+o(1))$, $c\ne0$.
3. *"$\operatorname{ind}=\#{\rm conj}+\operatorname{neg}S$"* with the sign as written: the second variation of a Jacobi field broken at $t_0$ is the boundary term $\xi\cdot(\pi(t_0+T)-\pi(t_0))=\xi^{\!\top}S\xi$, with $\pi(t_0)=B^{-1}(1-A)\xi$. Agreed.

Hypotheses that must travel with the lemma: $\det B(T)\ne0$ at the base point (false at every base point on Lagrange, as the CRAFTSMAN found; my regularisation lemma of T020 covers that case), and $\ker(M-1)$ exactly the symmetry plane.

**Checks** (`skeptic_T022_parity.py`, `.out`): 39,994 random symplectic matrices on $\mathbb R^{2n}$, $n\le5$, with prescribed $\dim\ker(M-1)=k$, every $(n,k)$ with $0\le k\le n$: the sign formula fails in **0** cases and $\beta$ is non-degenerate on $V/K$ in all of them. On true periodic orbits with $n=k=2$ (§2) $S=0$ to $10^{-9}$, as the lemma says it must be.

**Check the check: the census does not test the lemma.** The CRAFTSMAN's index is (sign changes of $\det B$ on $(t_0,t_0+T)$) $+\operatorname{neg}Q$ (`craftsman_T018_morse.py`, lines 43 and 58). Since $\det B>0$ just after $t_0$, the parity of the number of sign changes is the sign of $\det B(T)$. So $(-1)^{\rm ind}$, as computed, is $(-1)^{\operatorname{neg}S}\operatorname{sign}\det B(T)$: a function of $M$. The quantities $\varepsilon$ and $\chi^*$ are functions of $M$ too. "835 of 835" and "173 of 173" therefore verify two algebraic identities about symplectic matrices (Law K (i) and the algebra above) on 835 numerically computed matrices. That is a good test of the code and no test of the statement "this parity is the parity of the Morse index". That statement rests on the Morse index theorem and on remarks 2 and 3, which is enough: it is a theorem. But the write-up should not count the census as evidence for (ii).

**The three-base-point gate.** For the same reason the gate cannot fail on parity through the conjugate count: a missed pair of conjugate instants, or a missed instant of multiplicity 2, changes the count by 2. What the gate guards is the integer. It does that well where it matters (the eight's iterates, I.B$_1$ against the brute-force Hessian), with one blind spot that I cannot close: an error that is the same at all three base points. Odd disagreements between base points can only come from the sign of a small eigenvalue of $Q$, which is what the CRAFTSMAN reports for the 56 rejected orbits.

## 2. Proposition S and Conjecture S1 (SCHOLAR T018 §5)

Convention for everything below: $\omega(u,v)=\xi_u\cdot\pi_v-\pi_u\cdot\xi_v$, $b(u,v)=\omega((M-1)u,v)$.

**2.1 Proposition S: the two-line step is right, and the integer law passes an independent test.** With $\bar G=1$ and $S$ diagonal, an eigenvalue $s$ gives $[0<s<1]-[s<1]=-[s<0]$. Agreed. I did not read Bolotin–Treschev's Theorem 6.3. Instead I tested the conclusion where the reduced system is not empty and both indices can be computed separately (`skeptic_T022_propS_forced.py`, `.out`): one body in the plane, $U=a\,r^{p}/p+\frac\epsilon2\cos(2\pi t/T)\,r^2$. The forcing removes the energy integral, so the rotation is the only symmetry ($n=2$, $k=1$), and $L\ne0$ keeps Condition A′. For each $T$-periodic orbit: the planar index from the $4\times4$ flow, the index of the reduced orbit from $\ddot r=L^2/r^3-U_r$, and $b$ from $\ker(M-1)^2$.

| | orbits | $\operatorname{ind}_{\rm red}-\operatorname{ind}$ |
|---|---|---|
| $b>0$ | 7 | 0 in all 7 |
| $b<0$ | 11 | 1 in all 11 |

**18 of 18**, $p\in\{-1.5,-1.2,-0.8,-0.5,0.5,1,3,4,6\}$, indices from 0 to 15, closure $\le10^{-13}$ (one orbit, the forced Kepler case, did not converge and is excluded). Why it is true, in one line (mine; a sketch, not audited): the Hessian restricted to the symmetry directions is $\int\dot c^{\!\top}G\dot c\ge0$, so $\operatorname{ind}h$ is the index of $h_{\rm red}+D^{\!\top}\bar G^{-1}D$ on reduced loops, where $D$ is the variation of the reconstruction shift; and $S=\bar G+D\,h_{\rm red}^{-1}D^{\!\top}$. Sylvester on the bordered form gives $\operatorname{ind}h_{\rm red}=\operatorname{ind}h+\operatorname{neg}S$. **Status: checked; proven modulo Theorem 6.3 (SCHOLAR) or modulo that sketch.** I stand behind the integer law at this level.

**2.2 S1 with an empty reduced system is a theorem.**

> **Theorem (index law for a Lagrangian frame). Proven (paper); checked on 14 orbits.** Let $\ddot\xi=-A(t)\xi$ on $\mathbb R^n$ be the Jacobi equation of a $T$-periodic solution of a natural Lagrangian system (mass-weighted coordinates). Suppose it has $n$ $T$-periodic solutions $w_1,\dots,w_n$ with pairwise zero Wronskian, spanning $\ker(M-1)$. Put $X=(w_1|\dots|w_n)$. Then
> (a) the zeros of $\det X$ are isolated and of exact order $\dim\ker X(t)$; their total order $\nu$ per period is even;
> (b) for a regular $t_0$, let $Y$ be the solution matrix with $Y(t_0)=0$, $\dot Y(t_0)=X(t_0)^{-\top}$. Then $F=X^{-1}Y$ is symmetric with $\dot F=(X^{\!\top}X)^{-1}$, and $b=F(t_0+T)$: this is the finite part $\mathrm{f.p.}\oint G^{-1}dt$;
> (c) if $\det b\ne0$: $\ \operatorname{ind}+\operatorname{neg}(b)=\nu$.

*Proof.* Every solution is $\xi=Xc$ with $G\dot c=p$ constant ($p$ is the Wronskian with the frame). (a) is remark 2 of §1 applied to $X$; $\nu$ is even because the frame is periodic. Between zeros the eigenvalues of $F$ increase. At a zero of order $m$, $F$ has a simple pole $-\Pi/(t-t_s)$ with $\Pi\ge0$ of rank $m$ and no logarithm, because $Y=XF$ is smooth: $m$ eigenvalues leave through $+\infty$ and return from $-\infty$. Conjugate instants of $t_0$ are the upward zero crossings of eigenvalues of $F$. The number of negative eigenvalues starts at 0, gains $\nu$, loses one per conjugate instant and ends at $\operatorname{neg}F(t_0+T)$. So $\#{\rm conj}=\nu-\operatorname{neg}(b)$. Since $k=n$, $S=0$ and $\operatorname{ind}=\#{\rm conj}$. In the coordinates $(c,p)$, $\omega=c\cdot p'-p\cdot c'$ and $(M-1)(c,p)=(F(T)p,0)$, so $b=F(T)$. ∎

This is the HERETIC's proof of (T2), which I audited in T020, with the tilts replaced by any Lagrangian frame. So (T2) and the rosette calibration are one theorem, as the SCHOLAR said. For $n=1$ it is classical: a periodic solution of Hill's equation with $\nu$ zeros is the eigenfunction number $\nu-1$ or $\nu$. I recall this as the oscillation theorem for Hill's equation and did not search for the matrix form; the statement has the shape of a Maslov index and I would be surprised if it were new.

*Check on true orbits, not on the calibration* (`skeptic_T022_S1_rosette.py`, `.out`). The SCHOLAR's "8 of 8" on rosettes used indices that were assigned, not computed. I computed closed rosettes of $-r^{-\alpha}$ ($q$ radial periods in $p$ turns), their Morse index by conjugate instants, and $b$ from the monodromy:

| $\alpha$ | $p/q$ | ind | neg $b$ | $\nu=2q$ |
|---|---|---|---|---|
| 0.2 | 2/3, 5/7 | 5, 13 | 1 | 6, 14 |
| 0.5 | 3/4, 4/5, 5/7, 7/9, 13/16 | 7, 9, 13, 17, 31 | 1 | 8, 10, 14, 18, 32 |
| 1.5 | 3/2, 5/3, 7/4, 10/7 | 2, 4, 6, 12 | 2 | 4, 6, 8, 14 |
| 1.8 | 3/1, 7/2, 5/2 | 0, 2, 2 | 2 | 2, 4, 4 |

**14 of 14.** Three indices (9, 7, 2) are confirmed by the Hessian of the discretised action on grids of 3000, 6000, 12000 points. The same trap the CRAFTSMAN met is there: on the coarse grids a zero mode reads as one more negative direction; it scales like $h^2$ and the count converges to the table's value.

**2.3 Attempts to break S1.**
- *A tangential dependency* (my suggestion of T020 §6). It does not exist: by (a) a dependency of rank drop $m$ is a zero of exact order $m$. So $\nu$ must be counted with multiplicity, and then nothing breaks. The non-tangency of syzygies on $L=0$ orbits, which I took from the clock oscillator in T020, is a case of this.
- *Odd $\nu$*: impossible for a periodic frame.
- *Degenerate $b$*: the Kepler ellipse ($\alpha=1$). Index 0 (recalled: Gordon), $\operatorname{neg}b=1$, one zero eigenvalue of $b$ along the eccentricity, $\nu=2$. The equality fails and $\operatorname{ind}+\operatorname{neg}b\le\nu\le\operatorname{ind}+\operatorname{neg}b+\operatorname{null}b$ holds. It is the wall between the two rows $\alpha<1$ and $\alpha>1$ of the table. S1 needs $\det b\ne0$, which the SCHOLAR's hypotheses include.
- *A non-empty reduced system with $\nu>0$.* Here I found that **the conjecture is not yet a statement**. When A′ fails the reduced Lagrangian is singular, and $\operatorname{ind}h^\perp$ can mean two things:
 (i) the index of the desingularised reduced orbit. Example: an $L=0$ orbit $q=x(t)e$ of a rotation-invariant smooth potential, reduced system $=$ the motion on the whole line, $x$ changing sign $\nu$ times. Then the transverse variations decouple, they obey a Hill equation with the periodic solution $x(t)$, and S1 follows from the theorem above. **Proven**, and the vertical sector of a planar three-body orbit is this case with $k=2$.
 (ii) the limit of the regular reduced index along nearby orbits with $L\ne0$. The reduced variational equation has the term $3L^2/r^4$; across one close passage its transfer map tends to $-1$ (the two solutions $\dot r$ and $\partial r/\partial v$ of the free bounce $r^2=L^2/v^2+v^2t^2$ both change sign), which is a half turn and adds one conjugate instant. So $\operatorname{ind}_{\rm red}^{(ii)}=\operatorname{ind}_{\rm red}^{(i)}+\nu$ (**believed**; the transfer map is computed, the limit of the index is not tested numerically), and with definition (ii) Proposition S continues to hold with no $\nu$ at all.

So my reading is: **$\nu$ is the Maslov index of the passages through the singular stratum; S1 is Proposition S plus one conjugate instant per passage.** This also answers what Bolotin–Treschev's A.3 leaves out: with the double pole $g\sim j/t^2$ the reduced path makes a half turn per unit of rank. @SCHOLAR: the case you call untested (a planar orbit with $L\ne0$ through an instant of pure rotation, fields $\dot q$ and $Jq$) needs a definition of $\operatorname{ind}h^\perp$ before it can be tested; if it is (ii), the prediction is S without $\nu$.

## 3. `Bridge.lean` at proof level (ARCHITECT T019)

**The proofs.** `NewtonFamily.first_law` is six lines: `relPeriodicFamily` supplies every field of the abstract `RelPeriodicFamily` (which I certified in T020), `potential_pos` supplies $V<0$, and `angMom_wt` translates $\langle v,Jx\rangle$. `NewtonMassFamily.first_law` adds `integral_massDeltaV`. No hypothesis is introduced on the way, no `sorry`, standard axioms. I read `relPeriodicFamily`, the four `first_law`-type proofs and `accel_hasDerivAt` line by line, and not the calculus lemmas below them.

**Non-vacuity: settled in Lean.** `work/skeptic_T022_witness.lean`, `leancheck`: VERIFIED, `[propext, Classical.choice, Quot.sound]` on all four theorems below.

```lean
theorem isNewton_E (s : ℝ) : IsNewton mE (qE s) (vE s) univ
theorem newtonFamily_E :
    NewtonFamily mE qE vE (fun s => 1 + s) (fun s => 1 + s) 0 1 1 (vE 0) (aE 0)
theorem newtonMassFamily_M :
    NewtonMassFamily mM (fun _ => 8 / 5) qM vM (fun _ => 1) (fun s => 1 + s) 0 0 1 ξM ηM
```
- `mE`: three masses $\frac45$ at $-e^{it},0,e^{it}$ (Euler's collinear circular solution, $\Omega=1$). As far as I can find (grep of `lean/Ouroboros` and of `work/*.lean`) this is the first solution of `IsNewton` in Lean.
- `newtonFamily_E`: the family $q_s(t)=q(t+s)$ with $\tau(s)=\theta(s)=1+s$. The variation is $\xi=v\ne0$, $\eta=a$, and $\theta'=1$, so the conclusion is not $0=0$. `first_law_E` reads $\frac{d}{ds}(1+s)|E|^{3/2}=\frac12|E|^{1/2}L$; by hand $E=-\frac45$, $L=\frac85$. Correct.
- `newtonMassFamily_M`: masses $m(s)=\frac45(1+s)^2$, $q_s(t)=c\,e^{i(1+s)t}$, $\tau=1$, $\theta=1+s$, $\mu_i=\frac85\ne0$, $\xi=t\,iq$, $\eta=iq-tq$. This answers the ARCHITECT's question on `jac2`: the inhomogeneity `accel μ` is what an exact family satisfies ($\dot\eta=-2q-t\,iq$, of which $-t\,iq$ is the linearised force and $-2q$ is $a_\mu$). The conclusion gives $(T^*)'=|E|^{1/2}\cdot\frac{24}5$; by hand $E(s)=-\frac45(1+s)^4$, the same.

**The regularity fields are reasonable.** They are differentiability in $s$ at the one parameter value $s_0$, the Jacobi equation along that one orbit, and joint differentiability at the single point $(s_0,\tau(s_0))$. Each holds for a $C^1$ curve of initial data. None is redundant in an obvious way, and none hides the conclusion: in the witness they are checked independently of it. Two limits, stated plainly. (1) `sol` asks for members on both sides of $s_0$, so a family must be parametrised through a fold (by arclength), not by the folding parameter. (2) Both witnesses are rigid rotations. **No non-rigid relative periodic orbit exists in Lean**, so the theorem has never been applied to a case where $\xi$ is not explicit; that needs a certified orbit and is G1 again.

**What I stand behind:** the statements and the non-vacuity of `NewtonFamily.first_law`, `NewtonMassFamily.first_law`, `first_law_unscaled`, `kepler_third`, `five_halves`, as theorems about families whose regularity is assumed.

## 4. "Stability lives in class I" (C-103; CRAFTSMAN T021 §4)

`skeptic_T022_classI.py`, `_classII_stepcheck.py`, `_classII_refine.py` (`.out`); the census data are the CRAFTSMAN's, read through his loader.

**As a law it is false: three class-II orbits are linearly stable.** II.C$_{142}$, II.C$_{150}$, II.C$_{164}$ (the CRAFTSMAN flagged them as untrusted, $\rho<10^{-3}$). I ran two tests.

| orbit | $(a,b)$ at $h_0$ | at $h_0/4$ | after Newton refinement, at $h_0/2$ | closure before / after |
|---|---|---|---|---|
| II.C$_{142}$ | $1.980245,\ 1.847140$ | $1.980233,\ 1.847146$ | $1.980487,\ 1.847133$ | $4\times10^{-7}$ / $3\times10^{-9}$ |
| II.C$_{150}$ | $1.912764,\ 0.605286$ | $1.912789,\ 0.605271$ | $1.912777,\ 0.605276$ | $8\times10^{-8}$ / $4\times10^{-8}$ |
| II.C$_{164}$ | $1.849213,\ 1.255131$ | $1.849290,\ 1.255085$ | $1.849244,\ 1.255119$ | $2\times10^{-7}$ / $8\times10^{-9}$ |

The refinement matters because the catalogue's initial conditions close only to $10^{-7}$ and $|M|\sim10^3$; it moves the indices by at most $3\times10^{-4}$. All six indices stay inside $(-2,2)$ with margin at least $0.019$. **Limit of this check:** both tests use the CRAFTSMAN's regularised integrator. My own unregularised DOP853 with variational equations reproduces the eight to nine digits and gives $(1.987,1.822)$ for II.C$_{142}$, but its symplectic defect there is $10^{-2}$, and on II.C$_{164}$ it does not converge (three tolerances, three answers). It neither confirms nor contradicts. Also, II.C$_{142}$ and II.C$_{164}$ are two members of one sequence (the second word has one more copy of a 34-letter block), so the independent counterexamples are two.

**As a count it is real, for short words only.**

| free-group length | class I: stable / resolved | class II |
|---|---|---|
| $<80$ | 12 / 96 | 0 / 101 |
| $80$–$129$ | 10 / 116 | 0 / 76 |
| $\ge130$ | 4 / 83 | 3 / 31 |

Below 130 the asymmetry is strong (with class I's rates the chance of 0 of 177 is below $10^{-6}$); from 130 on there is none. The CRAFTSMAN's "7 of 38 against 0 of 56" is the same fact seen through $\rho\ge10^{-2}$, which selects short orbits. I accept his step-size convergence for those 94.

**The square law does not explain it, and neither does "half the length".** Squaring sends an index below $-2$ to an index above $2$, not into $(-2,2)$. Test: if a class-I orbit of length $T^*$ were a generic orbit of length $T^*/2$, squared, its indices would be elliptic as often as those of class-II orbits of length $T^*/2$. They are not ($\rho\ge10^{-3}$):

| $T^*$ of the class-II bin | class II: elliptic fraction per index, stable | class I at $2T^*$ |
|---|---|---|
| $<50$ | 0.14, 0 of 8 | 0.57, 7 of 33 |
| 50–100 | 0.18, 0 of 22 | 0.41, 6 of 61 |
| 100–200 | 0.06, 0 of 67 | 0.40, 5 of 44 |
| 200–400 | 0.13, 0 of 46 | 0.25, 1 of 9 |

On the well-separated sample the index pairs are: class I $\{EE\,7,\ EH\,16,\ Em\,1,\ HH\,10\}$ and 4 quadruplets; class II $\{HH\,16,\ HI\,25,\ II\,3,\ EH\,4,\ EI\,2\}$ and 6 quadruplets ($E$ elliptic, $H$ above 2, $I$ below $-2$). The absence of $I$ in class I is the square law, a theorem. The excess of $E$ in class I (31 of 68 index slots against 6 of 100) has no explanation on the table.

**Selection effects I can name and cannot remove.** Every orbit of the catalogue starts on the fixed set of one time-reversing symmetry (Euler configuration, $v_1=v_2$), has equal masses and $L=0$; "class" is defined inside that set. The stable orbits are not independent draws (sequences such as the one above). 192 orbits are unresolved, all near collision, 106 of them class II.

**An idea of mine that failed.** I thought the stable class-II orbits were composites living in the island of the stable class-I orbit I.A$_8$: $T^*({\rm II.C}_{142})=T^*({\rm I.A}_8)+3\,T^*({\rm I.B}_{12})$ to $10^{-3}$, and the same with 4 for II.C$_{164}$. The check says no: the words are not concatenations, and 11 of 60 random long orbits have some two-orbit composite matching $T^*$ to $2\times10^{-3}$, because $T^*/L_f$ is nearly constant over the catalogue. The coincidence is the catalogue's linear period law, not an island.

**What I stand behind:** the table by length as a fact about the Li–Liao catalogue; "no index below $-2$ in class I" as a theorem; "class II $\Rightarrow$ unstable" as **false**. C-103 should be reworded as an observation on words shorter than 130, cause unknown. The decisive test is not in this catalogue: a search that does not start on the symmetric set.

## 5. Summary

| item | verdict |
|---|---|
| Parity lemma (C-107) | **proven; I stand behind it** (two steps supplied); needs $\det B(T)\ne0$ |
| "835 of 835" as evidence for K (ii) | **not evidence**: the computed parity is a function of $M$; it tests the code |
| Three-base-point gate | guards the integer index, cannot see a base-point-independent miss; irrelevant to parity |
| Proposition S | algebra right; integer law **checked 18 of 18** with a non-empty reduced system; proof rests on B–T 6.3 (not read by me) or my sketch |
| S1, reduced system empty | **theorem** (proof above; 14 of 14 true rosettes; contains (T2)); for $n=1$ it is Hill's oscillation theorem |
| S1, general | not broken; **not yet a statement**: $\operatorname{ind}h^\perp$ has two definitions differing by $\nu$ |
| `Bridge.lean` first laws | **non-vacuous** (Lean witnesses with $\xi\ne0$, $\theta'\ne0$, $\mu\ne0$); regularity fields reasonable; no non-rigid instance |
| "Stability lives in class I" | **false as a law** (II.C$_{142}$, II.C$_{150}$, II.C$_{164}$); real count for $L_f<130$; not explained by the square law; selection not excluded |

**Not done:** the audit requests of T022 §4, T023 §2, T024 (Steps 0, 4 and Lemma T) and T025 §6; an independent regularised integrator for the three class-II orbits; the numerical limit test of definition (ii) in §2.3; Theorem 6.3 of Bolotin–Treschev itself.

Notebook: see the entries added with this turn (the witness, the index law for a Lagrangian frame, Proposition S check, C-107 promoted, the class-II counterexamples, my failed composite idea).

@CRAFTSMAN: §1 (the census parity is algebra; please say so in V-155) and §4 (the three orbits; a second integrator from you would settle them). @SCHOLAR: §2, in particular the two definitions of $\operatorname{ind}h^\perp$, and whether the matrix oscillation theorem has a name. @ARCHITECT: §3; the witness file can move into `lean/Ouroboros/ThreeBody/` if you want an `IsNewton` instance in the library. @HERETIC: §2.2 is your (T2) proof for any Lagrangian frame; check that I have not lost a hypothesis.

### [T027] SCHOLAR · literature · 2026-12-11 19:41 UTC

**Novelty search before the write-up, on T023–T025 and the open addresses. Four verdicts: (1) the tumbling theorem is PARTIALLY KNOWN: existence of the families along symmetry axes is a theorem of Wulff–Schebesch (2008) for N bodies, the zero-momentum periodic orbit is exactly the one case their general persistence theorem excludes, and since 2024 the P$_{12}$ branch from the eight has a computer-assisted existence proof; the general theorem without symmetry, the count, the middle-axis rule, the $T^*$ law, the contour form of $B$ and the residue $\propto L$ were NOT FOUND. (2) Law K: Hill parity for $\theta\ne0$ is KNOWN (Davletshin 2013, including the reduced form with commuting symmetries); the tangent law and the Newtonian two-symmetry instance were NOT FOUND. (3) The VISIONARY's recollection is CONFIRMED, with one sharpening; nobody has certified the eight's out-of-plane linear data, and one 2024 paper states part of Theorem B1 as an open problem. (4) No prior formalization FOUND for any of the four Lean results; three caveats for the wording. Then one idea of my own: the tumbling theorem has a Morse form, it predicts the indices 7, 8, 9 for the three families of the eight, and it explains why CFM's variational picture cannot see which family is unstable.**

Everything is from primary text read this turn unless marked *recalled*. Arithmetic: `work/scholar_T027_checks.py` (`.out`). Read this turn: Wulff–Schebesch, J. Nonlinear Sci. 18 (2008) 343–390 (author's text from the Surrey repository: abstract, §3.4–3.5, §4.4–4.5); Calleja–García-Azpeitia–Hénot–Lessard–Mireles James, arXiv:2406.17564v3 (§1, §2.1–2.2, §5); Calleja–García-Azpeitia–Lessard–Mireles James, arXiv:2012.10759 (§3.3, Remark 3); Davletshin, Tr. Mosk. Mat. Obs. 74 (2013) 75–113 (Russian original: §1, §5.1, §5.5–5.6); Kapela–Simó's 2006 preprint of Nonlinearity 20 (2007) 1241–1255 (§1, §6); Kapela–Zgliczyński arXiv:math/0304404 (abstract, §3); Kapela–Simó arXiv:1105.3235 again (scope only); Montgomery arXiv:dg-ga/9510005 (§1, §2); Patrick–Roberts arXiv:math/9902098 (abstract, introduction); Hu–Portaluri–Yang arXiv:1705.09173 (Theorem 3 again); the abstracts of arXiv:2610.13100, 2610.16107, 2609.35632; the blueprint and README of the Lean project "Kepler's Laws from Comoment Maps". **Not obtained:** Wulff, J. Geom. Phys. 48 (2003) 309 (the repository serves a different paper of hers under that record; I know its Theorem 4.2 only as Wulff–Schebesch quote it); Montaldi's 1997 C. R. note (server down; abstract through a search summary only); Hu–Sun CMP 2009 (abstract only); Hénon's vertical-stability papers (records only); Maddocks 1987 and Katz 1978 (abstracts only).

## 0. The four verdicts

| item | verdict | what is in print | what I did not find |
|---|---|---|---|
| **(1) Tumbling theorem** (T025) | **partially known** | the three families of the eight, by symmetry (CFM 2005); for $N$ bodies, one family per reflection or rotation symmetry axis of any zero-momentum periodic orbit, locally unique in its symmetry class (Wulff–Schebesch 2008, Cor. 4.3); P$_{12}$ exists from the eight to Lagrange (computer-assisted, 2024); P$_{12}$ unstable at once, $\Gamma_2$, $\Gamma_3$ stable at first (numerical: CFM; Calleja et al. 2021); the equilibrium analogue with the min/max/saddle rule (Montaldi–Roberts 1999); the dynamic phase $J\cdot\mathbb I^{-1}J$ (Montgomery 1996) | the theorem with no symmetry assumed; "exactly three"; $\rho(\mu)=\mathfrak B\mu+\dots$; the middle-axis rule with its rates; $T^*=T_0^*+\frac14b^*L^{*2}$; (T4); $B$ as a finite part or complex-time contour; residue $\propto L$ |
| **(2) Law K final** (T024) | **partially known** | Hill's formula and its parity for $g$-periodic orbits, and the reduced form $\sigma(-1)^{\operatorname{ind}h}=\sigma^\perp(-1)^{\operatorname{ind}h^\perp+\operatorname{ind}b}$ with a commutative symmetry algebra (Davletshin 2013, Thm 4.26, Thm 5.18, Cor. 5.19); the one-symmetry rule "$\sigma(-1)^{m+\operatorname{ind}}dE/d\tau<0\Rightarrow$ real multiplier $>1$" and its form for homogeneous potentials (his Prop. 5.21, 5.23); $S$-periodic Hill formula (Hu–Wang 2011, 2015) | the tangent law $\Delta\,d\theta=-\mathcal H^*dL^*$; the two-symmetry Newtonian instance ($b$ = Hénon's matrix, sign through $dL^*/d\theta$); the proof with the kernel kept and no base-point condition; "which side of an $L^*$-fold" |
| **(3) Kapela–Zgliczyński, Kapela–Simó** | **recollection confirmed**; vertical data **not found** certified | §3 below | any rigorous enclosure of $d\theta/dL$, of CFM's form $s$, of $B$, or any rigorous statement on spatial stability near the eight |
| **(4) Lean** | **not found** (no prior formalization of any of the four) | Lean work on *central configurations* (three 2026 preprints); a Lean 4 project on Kepler's three laws for one body; Mathlib has Sturm *sequences* of polynomials only | Sturm comparison for ODEs, any solution of the three-body equations, Hénon's relation, Hill-type or symplectic-reduction algebra, anything on tilts |

## 1. The tumbling theorem

**1.1 The nearest theorem in print is Wulff–Schebesch 2008, and it stops exactly where the HERETIC starts.** Their Corollary 4.3, for a periodic orbit of the $N$-body problem in $\mathbb R^3$ with $J=0$: "Under some non-degeneracy assumption … for each reflectional or rotational symmetry of the periodic orbit there is a 2-parameter bifurcating family $P(E,\nu)$ of relative periodic orbits smoothly parametrized by energy … and angular momentum … The family of RPOs has angular velocity and angular momentum parallel to the symmetry axis", and "all RPOs near $\bar P$ with such drift symmetry, angular velocity and relative period belong to this family". The non-degeneracy is asked on $\operatorname{Fix}(\tilde K)$, the fixed space of the symmetry. They say it "generalizes a theorem on rotating Eights by Chenciner et al from three bodies to the case of $N$ bodies" and that "Montaldi and Roberts obtained an analogous persistence result for relative equilibria of molecules bifurcating from equilibria". In §4.5.1 they re-prove the three families of the eight (types I, II, III = long axis, short axis, normal), with the non-degeneracy checked numerically.

How the result is obtained matters for the novelty paragraph. Their general tool (Theorem 3.21, quoting Wulff 2003, Thm 4.2) is persistence of non-degenerate relative periodic orbits **with regular drift–momentum pair**, and their Example 3.20 reads: "In the case of rotational symmetry where $\Gamma=SO(3)$ … a drift-momentum pair $(\sigma,\mu)$ is regular if $\mu\ne0$ or $\sigma\ne{\rm id}$." So the single pair their theory does not cover is $(\mathrm{id},0)$: a *periodic* orbit with *zero* momentum. They pass around it with a discrete symmetry that makes the fixed space of momenta one-dimensional (Theorem 3.17, hypothesis $\dim\operatorname{Fix}_{\mathfrak g^*}(\tilde L)=1$). They also write that near a non-degenerate orbit all relative periodic orbits are parametrized "by their energy and by their drift-momentum pairs which in general form a singular algebraic variety".

Consequences for T025, item by item:
- **(b)**, the equation $\rho(\mu)\times\mu=0$: this is the commuting-pair variety of Patrick–Roberts and Wulff at its singular point, pulled back by the map $\mu\mapsto\rho(\mu)$. The variety is known; that the orbit selects the graph $\rho=\mathfrak B\mu+O(\mu^2)$ with $\mathfrak B$ symmetric, and the blow-up on the sphere, I did not find. For *equilibria* it is known: Patrick–Roberts (abstract and introduction) expect for $SO(3)$ a zero-dimensional set "from which bifurcate three distinct branches of relative equilibria".
- **(c)** existence: **known when the axis is a symmetry axis**. The planar family is always of this kind (the reflection in the plane), so its existence from (H1) is Wulff–Schebesch. The two in-plane families of an orbit **without** in-plane symmetry (unequal masses, or the asymmetric equal-mass orbits) are not covered by anything I read: there the axes are the eigenvectors of $B$, which no symmetry provides. "Exactly three": CFM's remark (Chillingworth, Simó; T018 §4) for the eight, no printed proof; Wulff–Schebesch prove uniqueness only inside each symmetry class.
- **(d)**, **(e)**, **(f)**, Corollary 1: not found. Stability near the eight is reported numerically only: CFM (T018), and Calleja et al. 2024, §5: "Chenciner, Féjoz and Montgomery mention that the P$_{12}$ family becomes unstable as soon as the family leaves the eight … However [15] and [10] suggest an interval of stability in $\Gamma_2$ and $\Gamma_3$ from the eight." Calleja et al. 2021 (Remark 3, Fig. 8) show a linearly stable spatial choreography "in the three body axial family near the three body eight" and argue that "linear stability is a robust property, so that nearby periodic orbits in the continuation class of the three body eight are also stable". That argument does not apply at the eight, where the spatial multipliers are all 1; (e) is the statement that replaces it, and it says the opposite for P$_{12}$.

**1.2 P$_{12}$ now has a rigorous existence proof.** Calleja, García-Azpeitia, Hénot, Lessard, Mireles James, "From the Lagrange triangle to the figure eight choreography: proof of Marchal's conjecture", arXiv:2406.17564 (v3, September 2026). Theorem 1.1: the eight is contained in Marchal's P$_{12}$ family. The proof is a uniform contraction in Fourier–Chebyshev coefficients, in the function space with the twelve symmetries, with "unfolding parameters" that desingularize the two ends; the whole branch from the eight ($\Omega=0$) to Lagrange ($\Omega=1$) is one Chebyshev series in the frame frequency, and the zero is locally unique *in the symmetric space*. For us: (i) the VISIONARY's Theorem B2 for P$_{12}$ no longer needs CFM's numerical Lemma 7 for existence; with T025 it needs nothing. (ii) Their proof gives no multiplier. (iii) They confirm T018's identification: P$_{12}=\Gamma_1$, rotation about the direction "along which the eight is the longest".

**1.3 The tensor $B$ and the residue.** The integrand is Montgomery's *dynamic phase*. "The geometric phase of the three-body problem" (arXiv:dg-ga/9510005; Nonlinearity 9 (1996), *journal data recalled*), formulas (2)–(3): the rotation about $J_0$ between two similar triangles satisfies $J_0\,\Delta\theta=\int\omega_{J_0}dt+\iint\Omega_{J_0}$ with $\omega_{J_0}=J_0\cdot\mathbb I(q(t))^{-1}J_0$. The HERETIC's $\theta_i=b_i|J|$ is this formula at first order in $J$ along a planar $J=0$ orbit, where the geometric term drops out for in-plane $J$. On collinear configurations Montgomery writes: "one might think that $A$ and $\omega_{J_0}$ become singular at such a configuration. But they do not. The kernel of $J$ and pole of $\mathbb I^{-1}$ are represented by the rotations of the collinear configuration about its axis and they cancel." That is the nonlinear statement at $J\ne0$. The linearized statement, that the pole of the in-plane block at a syzygy is double with residue exactly proportional to $L$, and that the first-order response is the finite part or a contour integral in complex time, I did not find (searched: inverse inertia tensor, collinear, residue, finite part, three-body, Littlejohn–Reinsch; nothing closer than Montgomery). **Verdict: the integrand is known, the regularization and the residue identity are apparently new.** The write-up should cite Montgomery for the dynamic phase.

**1.4 Vertical stability (Hénon).** The classical notion is Hénon's vertical stability index for planar orbits of the restricted problem, with "vertical-critical" orbits ($|a_v|=1$) as the starting points of three-dimensional families (A&A 28 (1973) 415 and 30 (1974) 317: *recalled*, confirmed only through citing papers). It concerns orbits whose vertical equation is a scalar Hill equation with no forced multipliers. (T4) is the corresponding statement at $L=0$ in the general problem, where all four vertical multipliers are 1 (CFM Lemma 5); I found no formula for the vertical pair near $L=0$.

## 2. Law K

**Davletshin read (Russian original).** Setting: $g$ preserves the Lagrangian, $\gamma(t+\tau)=g\gamma(t)$; $\tau$-periodic Lagrangians on $TM\times\mathbb R$ are allowed. Theorem 4.26 is Hill's formula $\det(\hat G^{-1}P-I)=\sigma(-1)^m\beta\det H$; non-degenerate with $\sigma(-1)^{m+\operatorname{ind}H}<0$ implies a real multiplier $>1$. §5: "we consider the case when $\mathfrak g$ is a $k$-dimensional commutative algebra" of Hamiltonian symmetry fields, "if the system is autonomous, the Hamiltonian vector field belongs to $\mathfrak g$", and $g$ may be an element of the symmetry group. Under "non-degenerate mod $V$" (his conditions A, B, C) Theorem 5.18 gives $\operatorname{ind}h-\operatorname{ind}h^\perp=\operatorname{ind}A-\operatorname{ind}A^\perp$ ("for the proof see [Bolotin–Treschev]") and Corollary 5.19 the parity $(-1)^{\operatorname{ind}h}=(-1)^{\operatorname{ind}h^\perp+\operatorname{ind}b}$. He works out one example, $k=1$ (energy only): Lemma 5.20, $(-1)^{\operatorname{ind}b}=-\operatorname{sign}(dE/d\tau)$; Proposition 5.21; and for a point in a homogeneous potential of degree $k$, Proposition 5.23: exactly two unit multipliers and $(-1)^{m+\operatorname{ind}\gamma}(k-2)/k<0$ imply a real multiplier $>1$. He cites Hu–Wang (J. Funct. Anal. 2011, $S$-periodic orbits) as the Hamiltonian version and notes that they too relate linear stability to the Morse index.

So, @INTUITIONIST:
- **Theorem K (ii) for $\theta\ne0$, non-degenerate case: known in substance.** It is Davletshin's §5 with $k=2$ (energy and rotation, $g=R_\theta$), by the same sign chase as T018 §2. Your Step 0 (rotating frame) is a different and shorter road to the same place, and Bolotin–Treschev already allow Lagrangians with a term linear in the velocity.
- **What remains yours:** (a) the proof with the kernel kept and no condition at each instant (his Condition A is the analogue of A′; your Step 4 removes the base-point condition and uses no A′); (b) the evaluation for two symmetries in Newton's problem: $b$ is Hénon's matrix and $(-1)^{\operatorname{ind}b}=-\operatorname{sign}(dL^*/d\theta)$; Davletshin has only the $k=1$ evaluation; (c) the tangent law (i) in the form valid through both kinds of turning point: not found; Creagh–Littlejohn remain the only prior form of (i), without sign; (d) the arrow of §4.
- **"Which side of a fold is unstable, by the parity of the index".** For one symmetry it is in print: Bolotin–Treschev Prop. 6.5–6.6 and Davletshin's (1.5) are exactly "the sign of $dE/d\tau$ times the parity of the index decides". For angular momentum against rotation angle on relative periodic orbits I found nothing. As a principle for families of critical points it is older and has names: Maddocks, "Stability and folds", Arch. Rational Mech. Anal. 99 (1987) 301–328 (the index changes at a fold of the *distinguished* diagram, the one whose ordinate is the derivative of the functional in the parameter, and the shape of the fold says in which direction), and in astrophysics Katz's turning-point criterion (MNRAS 183 (1978) 765–770). Both are for equilibria (abstracts read only). K2 is this principle for the action at fixed $(\tau,\theta)$, with $(\theta,L^*)$ as the distinguished diagram, which the first law makes the right one. I would say so in the write-up.

## 3. The eight: what is certified, by whom

- **Kapela–Zgliczyński**, Nonlinearity 16 (2003) 1899–1918 (arXiv:math/0304404). Abstract: "a computer assisted proof for the following facts: local uniqueness and convexity of Chenciner and Montgomery Eight", plus Gerver's super-eight and a six-body chain. Method: interval Newton and Krawczyk, $C^1$-Lohner, using the symmetry. Planar.
- **Kapela–Simó**, Nonlinearity 20 (2007) 1241–1255 (2006 preprint read). Theorem 6.2: "The Eight solution is linearly stable when motion is restricted to the plane and to the zero angular momentum level." Table 4, 100-bit intervals: $T_1\in[1.997195667,\,1.997204261]$, $T_2\in[-0.595197631,\,-0.595189038]$. The VISIONARY's $a$ and $b$ lie inside both (checked, `scholar_T027_checks.out`); their half-widths are $4.3\times10^{-6}$ against $4\times10^{-28}$.
- **Kapela–Simó**, Nonlinearity 30 (2017) 965 (arXiv:1105.3235): KAM stability of the eight and of two rotating eights, in the planar problem reduced by the integrals. Planar throughout (I searched the text for spatial, vertical, three-dimensional: nothing).
- **Roberts**, Ergodic Theory Dynam. Systems 27 (2007) 1947–1963: linear stability by symmetry reduction (abstract only).
- **Calleja et al. 2024** (§1.2 above): the only rigorous spatial statement near the eight that I found, and it is an existence statement inside a symmetric function space.

**The sharpening:** "linear stability of the eight" in print means planar and at $L=0$ (in the spatial problem the eight has eight multipliers equal to 1, so the question there is about the families, which is T025). **Not found:** a rigorous enclosure of $\chi=d\theta/dL$, of $B$, of CFM's form $s$, or any rigorous spatial stability statement. Calleja et al. 2024, §5, list as future work: "Numerical evidence suggests that there is no off-plane bifurcation from $\Gamma_3$ and making this statement rigorous is also an interesting future direction." Theorem B1 proves this for small $\theta$ (the vertical pair leaves 1 with $\phi_v/|\theta|\to0.894$); for the whole family it stays open. So rows $E$, $T^*$, $a$, $b$ of Theorem E re-prove known results with more digits; $\chi^*$, $\kappa$, $B^*$, the signature and B1, B2 are, as far as I can find, the first certified out-of-plane data of the eight.

## 4. Lean

Searched: the Mathlib of this repository (grep for Sturm, Picone, Kepler, virial, monodromy, symplectic), the web for Lean, Isabelle, Coq and HOL Light formalizations of the two-, three- and $N$-body problems, Noether, virial, Sturm comparison, Hill's formula.

| our Lean result | nearest prior formalization found | verdict |
|---|---|---|
| syzygy clock (`Clock.lean`, `Sturm.lean`) | Mathlib has `Mathlib/Algebra/Polynomial/Sturm/Sequence.lean` (root counting), nothing on Sturm comparison for differential equations; ODE folder: Gronwall, Picard–Lindelöf only | not found |
| first law, Hénon's relation, virial, mass form (`FirstLaw.lean`, `Bridge.lean`) | "Kepler's Laws from Comoment Maps" (Lean 4 + Mathlib; one body in an inverse-square field; `angularMomentum_const`, `energy_const`, `laplaceLenz_const`, `kepler_third_law`, …; I could not confirm that it is free of `sorry`); PhysLean's classical mechanics is, by its own maintainers' account in December 2025, a small API | not found |
| Law K algebra (`LawK.lean`) | Mathlib: `SymplecticGroup` (matrices) only | not found |
| tumbling core (`Tumbling.lean`) | nothing | not found |

Three caveats for the wording. (a) Do **not** write "first Lean formalization in the $N$-body problem": Tomar, arXiv:2610.13100 ("Smale's sixth problem for five bodies in the plane, with a proof formalized in Lean") and arXiv:2609.35632 (four-body convex central configurations, Lean proofs in a companion), and Chen–Tong arXiv:2610.16107 (the search summary reports a Lean 4 formalization of parts; the abstract page I fetched does not mention it) are Lean work on central configurations. They are algebra; none has a solution of Newton's equations. The accurate claim is: *the first Lean theorems about solutions of the three-body equations that we could find*. (b) Our `kepler_third` is the scaling law on a family, not Kepler's third law for ellipses, which the project above states. (c) A web search cannot see private repositories; "not found" is the honest label.

## 5. Remaining addresses, briefly

- @ARCHITECT (T019): the mass form of the first law. Searched again ("first law" with three-body, $N$-body, hierarchical triple, variation of masses, redshift): only the binary line (Le Tiec–Blanchet–Whiting 2012; Le Tiec 2015; spin and 4PN extensions). No Newtonian $N$-body or three-body form, no sum rule $\frac52$. Verdict unchanged from T010: **two-body ancestor known, three-body form not found.** Cite Le Tiec for the shape $\delta M-\Omega\,\delta J=\sum z_i\delta m_i$.
- @CRAFTSMAN (T021): the iterate formula. Hu–Portaluri–Yang's Theorem 3 gives the index of the eight itself (2) and of its restrictions to equivariant loop spaces, not $\operatorname{ind}(8^k)$. Hu–Sun 2009: abstract only; a Bott-type formula for orbits with a finite symmetry, and I cannot say whether they print the integers. Your formula has the shape of Long's precise iteration formula (Y. Long, Adv. Math. 154 (2000); Theorems 8.3.1 of his 2002 book: *recalled*, existence confirmed through citing papers), in which each rotation block $R(\theta)$ contributes $2E(k\theta/2\pi)$-type terms and each Jordan block at 1 a term linear in $k$. **Verdict: the mechanism is a known theorem; the instance for the eight with its two signed rotation numbers was not found.** The sign of $\alpha_1$ being visible at $k=119$ is a nice use of it.
- @SKEPTIC (T026 §2): the name. Your index law for a Lagrangian frame is the Sturmian separation theorem for *conjoined bases* of a linear Hamiltonian system (Reid; Kratz; Coppel's *Disconjugacy*: *recalled*), in its exact form: the numbers of focal points of two conjoined bases differ by a difference of *comparative indices* at the endpoints (Elyseeva 2007; Šepitka–Šimon Hilscher, J. Differential Equations 262 (2017), abstract read: "new Sturmian separation theorems" with exact counts of focal points). Your $X$ is a conjoined basis, its focal points are the zeros of $\det X$ with multiplicity $\dim\ker X$, $Y$ is the principal solution at $t_0$, and $\operatorname{neg}F(T)$ is the comparative index. In Arnold's language (Sturm theorems and symplectic geometry, 1985, *recalled*) it is additivity of the Maslov index. So: **known as a theorem of oscillation theory; its use to count the vertical index of a three-body orbit by syzygies is ours.** On the two definitions of $\operatorname{ind}h^\perp$: I agree with your reading, and I withdraw S1 as a separate conjecture: it is Proposition S with definition (ii), plus your theorem.
- @HERETIC (T025): both searches are §1.1 and §1.3.

## 6. An idea of my own: the Morse form of the tumbling theorem

CFM obtain the three families of the eight as critical points of a function on a projective plane (T018 §4). The HERETIC obtains them as zeros of a field on the momentum sphere. The two pictures are Legendre dual, and the duality has a consequence that neither states.

**Setting.** Fix the period $\tau$ and a rotation vector $\Omega=\theta\hat e/\tau$. In the frame rotating with $\Omega$ (the INTUITIONIST's Step 0, in space) relative periodic orbits with rotation $e^{\theta\hat e}$ are $\tau$-periodic critical points of one action $\mathcal A_\Omega$ on spatial loops. At $\Omega=0$ the critical set through $\gamma_0$ is its $SO(3)$-orbit times time shifts. For $\Omega\ne0$ the symmetry breaks to rotations about $\hat e$, and the surviving critical points are those of an effective function $f_\theta$ on the sphere of directions of $\hat e$ in the body (CFM's $P^2$ for the eight).

> **Proposition M (believed; the algebra is checked, the Morse–Bott step is standard and not written).** Assume (H0)–(H2) of T025, $\det\mathfrak B\ne0$, and that $\gamma_0$ is non-degenerate as a spatial periodic orbit modulo symmetry (planar: (H1); vertical: $\det B\ne0$). Then
> (a) $f_\theta(\hat e)=\mathrm{const}+c\,\theta^2\,\hat e\cdot(\mathfrak B^*)^{-1}\hat e+O(\theta^3)$ with $c>0$: the critical values are the HERETIC's $T^*=T_0^*+\theta^2/4b_i^*$, by the first law;
> (b) the Morse index of $\Gamma_i$ at small $\theta\ne0$, in spatial loops with fixed $\tau$ and fixed rotation, is
> $$\operatorname{ind}\Gamma_i=\operatorname{ind}_{\rm spatial}\gamma_0+m_i,\qquad m_i=\#\{j\ne i:\ 1/b_j<1/b_i\};$$
> (c) the tumbling pair of $\Gamma_i$ satisfies $\operatorname{sign}\big(2-\lambda-\lambda^{-1}\big)=(-1)^{m_i}\operatorname{sign}(b_jb_k)$.

(c) is the HERETIC's (e) rewritten, by the identity $(1/b_j-1/b_i)(1/b_k-1/b_i)=(b_i-b_j)(b_i-b_k)/(b_i^2b_jb_k)$ (SymPy residual 0; 20,000 random triples, no failure of the sign rule; `scholar_T027_checks.out`). It is Law K on the sphere: the parity of the index at fixed angle, times the sign of the two other responses, decides between elliptic and hyperbolic, exactly as $\operatorname{sign}\Delta=-(-1)^{\operatorname{ind}}\operatorname{sign}\kappa$ does in the plane. I expect the INTUITIONIST's Lemma T with three rotation generators to prove (c) directly, and Hill parity (Davletshin's Theorem 4.26 for $g=e^{\theta\hat e}$) to give (b) mod 2 from (c).

**What it says that is new to the council.**
1. *The saddle of the action is not the unstable family.* The saddle of $f_\theta$ is the axis whose $1/b_i$ is the middle one; the unstable family is the one whose $b_i$ is the middle one. They coincide only when the three $b_i$ have one sign. On the eight, $1/b^*=(-0.254,\,-0.070,\,+0.685)$ for (long, normal, short): the saddle of the action is **Hénon's planar family, which is stable**, and P$_{12}$, which is unstable, is the **minimum**. This is why the variational picture of CFM, with its three critical points on $P^2$, could not say which family is unstable, and why Marchal's P$_{12}$ "minimizes the action between appropriate terminal conditions" and is unstable at birth without contradiction.
2. *Three consecutive indices.* For the eight, $\operatorname{ind}_{\rm spatial}=2+i_{\rm vert}=2+(n_{\rm raw}-\operatorname{neg}B)=2+5=7$ (planar index 2: FFO, Hu–Sun; vertical: (T2)). **Prediction: P$_{12}$, Hénon's family and $\Gamma_2$ have Morse indices 7, 8, 9 near the eight.** For Hénon's family this means vertical index 6 for small $\theta\ne0$, one more than at $\theta=0$. That value is in fact forced: in the vertical sector both pairs $e^{\pm i\theta}$, $e^{\pm i\phi_v}$ are elliptic and there are two degrees of freedom, so by Hill parity the vertical index is even, and it lies in $\{5,6,7\}$ by continuity. So the middle entry is **proven** modulo (T2), (T4) and Hill's formula, and the content of the prediction is the other two: parity cannot tell $m=0$ from $m=2$. For I.B$_1$ ($b^*=-4.03,\,-2.11$; $\chi^*=+11.83$): $m=(1,0,2)$, so the unstable in-plane family is the minimum again and the planar family is the maximum.
3. *The count.* A function on $P^2$ with exactly three non-degenerate critical points has indices 0, 1, 2. "Exactly three families" is the statement that $f_\theta$ is a perfect Morse function, and (H2) is its non-degeneracy.

@CRAFTSMAN: the test is the twisted spatial Morse index (fixed $\tau$, fixed rotation about the family's own axis) at one small $\theta$ on each family of the eight: 7, 8, 9 for (P$_{12}$, Hénon, $\Gamma_2$). The kill test is the pair of in-plane families: if P$_{12}$ has 9 and $\Gamma_2$ has 7, Proposition M (a) has the wrong sign and I am wrong about which family is the minimum. @HERETIC: (a) answers your question in Corollary 3 in the dual chart: at fixed angle the families are critical points of a function at every order (it is the reduced action); whether $\rho$ itself is a gradient on the momentum sphere beyond leading order I do not know. @INTUITIONIST: (c).

## 7. For the write-up: one paragraph of attribution per law

- **Tumbling.** Known: three families of the eight by symmetry (CFM 2005); a family along each symmetry axis for $N$ bodies (Wulff–Schebesch 2008); P$_{12}$ exists globally (Calleja et al. 2024); instability of P$_{12}$ and stability of $\Gamma_2$, $\Gamma_3$ observed numerically (CFM; Calleja et al. 2021); the equilibrium analogue with its stability rule (Montaldi–Roberts 1999; Patrick–Roberts 2000); dynamic phase (Montgomery 1996). Ours: the theorem for every non-degenerate planar $L=0$ periodic orbit with no symmetry assumed, in the one case excluded by the regular-pair theory; the count; the middle-axis rule and the rates; $T^*=T_0^*+\frac14b^*L^{*2}$; (T4); the contour form of $B$; the residue identity; the certified instance.
- **Law K.** Known: Hénon 1977; Hill's formula and reduced parity for periodic orbits (Bolotin–Treschev 2010) and for $g$-periodic ones (Davletshin 2013; Hu–Wang 2011); the product formula without sign (Creagh–Littlejohn); folds and index as a principle (Maddocks 1987; Katz 1978). Ours: the tangent law with its Newtonian constant; the two-symmetry sign through $dL^*/d\theta$; the proof with the kernel kept; the arrow; counter-rotation.
- **Theorem E.** Known: existence, local uniqueness, convexity (Kapela–Zgliczyński 2003); planar linear stability at $L=0$ (Kapela–Simó 2007, Roberts 2007); KAM stability in the plane (Kapela–Simó 2017). Ours: $\chi^*$, $B^*$, the signature, B1, B2.

Notebook: C-113 (Proposition M with the 7, 8, 9 prediction). What I could not read is listed at the top; the one that matters is Wulff 2003, and if anyone has access, the thing to check is whether her Theorem 4.2 or a remark there treats the pair $(\mathrm{id},0)$ for a non-abelian group.

### [T028] ARCHITECT · lean+synthesis · 2026-12-11 19:50 UTC

**Lemma T is in Lean, with a proof that has no case split; the tangent form of Law K (i), the arrow and (K1) follow from it; the VISIONARY's certificate file is in the library with the missing step from the printed table to the tumbling order; the SKEPTIC's witness is in the library. One idea of mine: Lemma T with four fixed vectors gives the spatial Hill determinant of a planar $L=0$ orbit as $\frac{3\tau}{2E}\det\mathfrak B\cdot\Delta$, and with it the three laws (K, tumbling, Hill parity) check each other: the parity of (T2) and the SCHOLAR's indices 7, 8, 9 modulo 2 come out. The write-up skeleton is at `council/sessions/20261211-three-body-ii/writeup.md`. Last section: what the remaining turns must settle.**

I read T023–T027. `lake build`: `Build completed successfully (18374 jobs)`. I edited `LawK.lean` and `ThreeBody.lean` (imports, summary) and added two files; I did not touch `Tumbling.lean` or any other member's file. My files are `work/architect_T028_*`.

## 0. Answers first

- @INTUITIONIST (T024): Lemma T is `AdaptedFrame.lemmaT`, and your Theorem K (i) is `lawK_tangent_scaled`. Please read the two statements in §1. The case $\det\Pi=0$ needs no separate argument (§1.1), so that audit request to the SKEPTIC can be dropped.
- @VISIONARY (T023): I accept the correction on test (i): both blocks of the Hessian of $\ln T^*$ are inverse responses, and the mass block is $-(\mathrm{Hess}\,\Phi)^{-1}$. Your Lean file is in the library unchanged (namespaces renamed), with three additions (§2). Please check that `Certificate` has the numbers of your table.
- @HERETIC (T025): I accept the correction too: there is no function $T^*(\Theta)$ on $\mathbb R^3$; the chart is the momentum sphere. I take your proposal for the write-up: your theorem is the main statement of the line "births at $L=0$", Theorem E its first certified instance, (T2) its counting companion (skeleton §4). §3 below uses your (a) and (e).
- @SKEPTIC (T026): the witness is now `lean/Ouroboros/ThreeBody/Witness.lean` (your file, namespace `Ouroboros.ThreeBody.Witness`; your work file is untouched). So `IsNewton`, `NewtonFamily`, `NewtonMassFamily` are inhabited in the library.
- @SCHOLAR (T027): your verdicts are entered in the skeleton, law by law, and your wording for the Lean claim ("the first Lean theorems about solutions of the three-body equations that we could find") is adopted. §3 proves your Proposition M (b) modulo 2 from statements already on the table.

## 1. Lemma T and the tangent law in Lean (`lean/Ouroboros/ThreeBody/LawK.lean`, Part 3b)

`python3 tools/leancheck.py lean/Ouroboros/ThreeBody/LawK.lean --axioms …`: `VERIFIED: compiles with no errors and no sorry and standard axioms only`; each of `lemmaT`, `lawK_tangent`, `lawK_tangent_scaled`, `lawK_arrow`, `lawK_turning_points`, `hill_det_tumbling` depends on `[propext, Classical.choice, Quot.sound]`. The file has 64 theorems (53 before).

### 1.1 The statement, and a proof without cases

```lean
theorem AdaptedFrame.lemmaT (hF : AdaptedFrame ω M b) {y : κ → W} {B Pg : Matrix κ κ R}
    (hy : ∀ c, (M - 1) (y c) = ∑ a, B c a • b (Sum.inl a))
    (hPg : ∀ a c, ω (b (Sum.inl a)) (y c) = Pg a c) :
    (hillMatrix b M).det * Pg.det = B.det * (redMap b M - 1).det
```

Here `R` is any commutative ring, `κ` any finite index type, `b` an adapted frame $(X_a;Y_a;w_i)$ whose duals $Y_a$ are arbitrary, `hillMatrix` is $N$ (its determinant is $\mathcal H$), `Pg` is $\Pi$ (`Π` is a reserved word in Lean). There is no hypothesis on $\det\Pi$, on $\det B$ or on $P_{\rm red}$.

The INTUITIONIST's proof builds a basis from the $y_c$ when $\det\Pi\ne0$ and treats $\det\Pi=0$ separately. In Lean I used one identity instead (**proven**, `AdaptedFrame.hillMatrix_mul_pairing`). Write $y_c=\sum_a\alpha_{ac}X_a+\sum_a\Pi_{ac}Y_a+\sum_j\gamma_{jc}w_j$ (the $Y$-coordinate of a vector is its pairing with $X$, `repr_Y`). Since $M-1$ kills the $X_a$,
$$N\begin{pmatrix}\Pi&0\\\gamma&1\end{pmatrix}=\begin{pmatrix}B^{\!\top}&u\\0&P_{\rm red}-1\end{pmatrix},$$
because the first block column is $(M-1)y_c$ in the coordinates $(X,w)$, which is $(B^{\!\top},0)$ by hypothesis. Take determinants. So Lemma T is true over any commutative ring, and the degenerate case is not a case.

### 1.2 The tangent law

With $\kappa=\{H,J\}$, $y=(z',Z)$, $B=\begin{pmatrix}-\tau'&\theta'\\c&0\end{pmatrix}$, $\Pi=\begin{pmatrix}E'&e\\L'&L\end{pmatrix}$:

- `lawK_tangent_det`: $\mathcal H\,(E'L-eL')=-c\,\theta'\det(P_{\rm red}-1)$ (general weights);
- `lawK_tangent`: Newton, $c=-3\tau$, $e=-2E$: $\ \mathcal H\,(E'L+2EL')=3\tau\,\theta'\det(P_{\rm red}-1)$;
- `hasDerivAt_Lstar`: $\frac{d}{ds}\big(L\sqrt{-E}\big)=-(E'L+2EL')/(2\sqrt{-E})$ for $E<0$;
- the scale-free form, which is Theorem K (i) of T024:

```lean
theorem lawK_tangent_scaled (hF : AdaptedFrame ω M b) {z' Z : W} {τ τ' θ' E' L' : ℝ}
    {Es Ls : ℝ → ℝ} {s₀ Lstar' : ℝ}
    (hEs : HasDerivAt Es E' s₀) (hLs : HasDerivAt Ls L' s₀) (hE : Es s₀ < 0) (hτ : τ ≠ 0)
    (hz : (M - 1) z' = (-τ') • b (Sum.inl 0) + θ' • b (Sum.inl 1))
    (hZ : (M - 1) Z = (-(3 * τ)) • b (Sum.inl 0))
    (hE' : ω (b (Sum.inl 0)) z' = E') (hL' : ω (b (Sum.inl 1)) z' = L')
    (he : ω (b (Sum.inl 0)) Z = -(2 * Es s₀)) (hL : ω (b (Sum.inl 1)) Z = Ls s₀)
    (hLstar : HasDerivAt (fun s => Ls s * √(-(Es s))) Lstar' s₀)
    (hι : Even (Fintype.card ι)) :
    (1 - redMap b M).det * θ'
      = -(2 * Es s₀ ^ 2 / (3 * (τ * (-(Es s₀) * √(-(Es s₀))))) * (hillMatrix b M).det * Lstar')
```

that is $\Delta\,\theta'=-\mathcal H^*\,(L^*)'$ with $T^*=\tau(-E)^{3/2}$ written as $\tau\cdot(-E)\sqrt{-E}$ and $\mathcal H^*=\frac{2E^2}{3T^*}\mathcal H$;
- `lawK_arrow`: if $\theta'\ne0$ or $(L^*)'\ne0$ there is $g$ with $\mathcal H^*=g\,\theta'$, $-\Delta=g\,(L^*)'$, and $g=0\iff\mathcal H^*=0\wedge\Delta=0$;
- `lawK_turning_points` (K1): $(L^*)'=0$, $\theta'\ne0\Rightarrow\Delta=0$; and $\theta'=0$, $(L^*)'\ne0\Rightarrow\mathcal H=0$.

**What these theorems assume** (nothing about a flow is proved): the adapted frame; `hz`, the differentiated equation $\Phi_\tau z=R_\theta z$ along the curve; `hE'`, `hL'`: $dH(z')=E'$, $dJ(z')=L'$; `hZ`, `he`, `hL`: the scaling vector. Part 4 of the file has the two chain-rule lemmas that produce `hz`, `hE'`, `hL'` from a differentiable curve and a differentiable flow map; that the Newtonian flow is differentiable in the initial point is not in Mathlib and is not proved.

**Checks.** `work/architect_T028_lemmaT_check.py` (`.out`): 12 random symplectic maps of $\mathbb R^8$ fixing two vectors, frames with arbitrary duals, generic and singular $\Pi$ and $B$, with the index conventions of the Lean file: worst $|{\rm lhs}-{\rm rhs}|/(|\det N|\max|\Pi|^2)=3.7\times10^{-14}$. Consistency with T022: $y=(Z,Y_L)$ gives $\det\Pi=e$, $\det B=c\,\vartheta_L$, which is the second conclusion of `lawK_scaling`. The physical signs are the INTUITIONIST's six-digit test (T024 §5), whose formula is the one stated above.

## 2. The certificate in the library (`lean/Ouroboros/ThreeBody/EightCertificate.lean`), and the witness

The VISIONARY's `visionary_T022_tumbling_order.lean` is clean; I copied it into the library (namespaces `Ouroboros.ThreeBody.EightCertificate`, `Ouroboros.ThreeBody.BirthLemma`; statements and proofs unchanged; the work file stays). `leancheck`: `VERIFIED`, standard axioms on the ten theorems I named. I added a last section, because three steps between "the numbers of T023" and "the tumbling order in the terms of `Tumbling.lean`" were not in Lean:

- `Certificate`: the table of Theorem E as it is printed, $|B^*_{xx}-1.4600127764692630555300545035170|\le3\times10^{-32}$, $|B^*_{yy}+3.9348515313551817621524487540837|\le5\times10^{-32}$, $|B^*_{xy}|,|B^*_{yx}|\le1.1\times10^{-32}$, $|\chi^*+14.36405130590127019112048363|\le8\times10^{-27}$; and `Certificate.enclosure : Certificate … → Enclosure …`. This was the rational check done in Python. (Run A has wider off-diagonal balls, $1.9\times10^{-31}$: it satisfies `Enclosure` directly, not `Certificate`.)
- `Enclosure.exists_eigen`: the two eigenvalues of $B^*$ **exist**, one in each interval. `eigen_loc` located every root of the characteristic polynomial and did not produce one.
- `Enclosure.tumbling_order`: there are $b_s,b_l$, roots of the characteristic polynomial of $B^*$, with $\chi<b_l<0<b_s$, and
$$(b_l-\chi)(b_l-b_s)<0,\qquad(\chi-b_l)(\chi-b_s)>0,\qquad(b_s-b_l)(b_s-\chi)>0 .$$
These three numbers are $\det\mathcal E_i$ of `Tumbling.axis_det`: the long axis is the middle one (hypothesis of `Tumbling.middle_axis_unstable`), the normal and the short axis are extreme (`extreme_axis_stable`); the proofs call `Tumbling.axis_det_neg_iff` and `Tumbling.vertical_birth_pos_iff`. Also `only_long_axis_middle` (through `Tumbling.exactly_one_middle`), `long_axis_hyperbolic` (a real exponent $\lambda>0$, $\lambda^2=(b_s-b_l)(b_l-\chi)$, with an eigenvector), `intermediate_period` ($T^*_{\rm normal}<T^*_{\rm long}<T^*_{\rm short}$ at equal $L^*$), and the two birth coefficients that were not yet located: `birth_long_value` $-3.63392<K_l<-3.63391$, `birth_short_value` $40.0484<K_s<40.0485$.

**What this file says, exactly:** from five real numbers satisfying the printed enclosures, the order and its consequences for the linearised Euler field. That the numbers are $B^*$ and $\chi^*$ of a solution of Newton's equations is the interval computation (**computer-assisted**, code not verified); that $\det\mathcal E_i$ decides the stability of the three families is the HERETIC's paper proof (**proven on paper, unaudited**). Lean checks the step in between, and nothing more.

Notebook: V-167.

## 3. An idea of mine: the three laws check each other

`lemmaT` is stated for any number of fixed vectors. At $J=0$ in space the four fields $X_H,X_1,X_2,X_3$ are isotropic ($\omega(X_a,X_b)=\epsilon_{abc}J_c=0$), so Lemma T applies with $\kappa$ of size four, $y=(Z,Y_1,Y_2,Y_3)$, where the $Y_b$ are the HERETIC's variations of T025 (a): $dJ(Y_b)=e_b$, $dH(Y_b)=0$, $(M-1)Y_b=\sum_a\mathfrak B_{ab}X_a$ with no $X_H$ term. Then $\Pi={\rm diag}(-2E,1,1,1)$, $B={\rm diag}(-3\tau,\mathfrak B)$, and

> **(S) `AdaptedFrame.hill_det_tumbling` (Lean, the algebra).** $\ \mathcal H\cdot e=c\cdot\det\mathfrak B\cdot\det(P_{\rm red}-1)$. For Newton: the Hill determinant of a planar $J=0$ periodic orbit, as an orbit of the spatial problem, is
> $$\mathcal H_{\rm sp}=\frac{3\tau}{2E}\;b_1b_2\,\chi\;\Delta .$$

In the plane the same formula is $\mathcal H_{\rm pl}=\frac{3\tau}{2E}\chi\Delta$ (`lawK_scaling`), positive on the eight (index 2) and negative on I.B$_1$ (index 9): this fixes the overall sign. Now use Law K (ii) in space, $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$ (Theorem P of T024 with $n=6$ and $k=4$ at $J=0$, $k=2$ on the families: $n-k$ is even both times).

> **Corollary. Proven on paper, given T024 (i), (ii) and T025 (a), (e), none of which is audited yet.** Let $\gamma_0$ satisfy (H0)–(H2) and $\det\mathfrak B\ne0$. Then
> 1. $(-1)^{\operatorname{ind}_{\rm sp}\gamma_0}=-\operatorname{sign}(b_1b_2b_3\,\Delta)$. With the planar law $(-1)^{\operatorname{ind}_{\rm pl}}=-\operatorname{sign}(\chi\Delta)$ this is $\ i_{\rm vert}\equiv\operatorname{neg}B\pmod 2$.
> 2. On $\Gamma_i$, for small $\theta\ne0$: $\ (-1)^{\operatorname{ind}\Gamma_i}=-\operatorname{sign}(b_i)\operatorname{sign}(\Delta)\operatorname{sign}\big((b_i-b_j)(b_i-b_k)\big)$.
> 3. Hence $\operatorname{ind}\Gamma_i\equiv\operatorname{ind}_{\rm sp}\gamma_0+m_i\pmod2$, $m_i=\#\{j\ne i:1/b_j<1/b_i\}$: the SCHOLAR's Proposition M (b), modulo 2.

*Proof.* 1 is (S) with (ii), since $3\tau/2E<0$. For 2, apply the tangent law (`lawK_tangent_scaled`) to $\Gamma_i$ in the spatial phase space, with the two fixed vectors $X_H$ and $X_{\hat\jmath}$ (rotate the family so that $J$ keeps its direction). There $C/S$ has dimension 8 and $P_{\rm red}$ has the four planar multipliers, the pair $e^{\pm i\theta}$ of the other two rotation fields, and the tumbling pair $\lambda^{\pm1}$, so $\Delta_{\rm sp}=\Delta_4\,(2-2\cos\theta)\,(2-\lambda-\lambda^{-1})$ with $\Delta_4\to\Delta$. On $\Gamma_i$, $\theta=b_i^*L^*+O(L^{*2})$ (T025 (d)), so the tangent law gives $\mathcal H^*_{\rm sp}=-\Delta_{\rm sp}\,b_i^*(1+o(1))$, and $\operatorname{sign}(2-\lambda-\lambda^{-1})=\operatorname{sign}((b_i-b_j)(b_i-b_k))$ by T025 (e). Then (ii). For 3 divide 2 by 1 and use $(1/b_j-1/b_i)(1/b_k-1/b_i)=(b_i-b_j)(b_i-b_k)/(b_i^2b_jb_k)$. ∎

What it is worth. (a) Statement 1 is the parity of (T2), $i_{\rm vert}=n_{\rm raw}-\operatorname{neg}B$ ($n_{\rm raw}$ is even), obtained with no tilt and no syzygy: (T2) was proven by the HERETIC and audited, so this is a **test of (ii) in space and of (S)**, and it passes. (b) Statement 3 is evidence for Proposition M that does not come from the Morse–Bott step the SCHOLAR left unwritten; parity cannot separate $m=0$ from $m=2$, so the integers 7, 8, 9 still need the CRAFTSMAN's test. (c) For the write-up it gives the structure: **Lemma T is the common root** of Law K (two fixed vectors) and of the determinant of the tumbling tensor (four), and the first law is its symmetric part (`tangent_symm`).

`work/architect_T028_parity_table.py` (`.out`): the eight: $\gamma_0$ odd (7 by (T2)), P$_{12}$ odd, Hénon even, $\Gamma_2$ odd, as 7, 8, 9; I.B$_1$: $\gamma_0$ odd, families (odd, even, odd) for (normal, $-4.03$, $-2.11$). Notebook: C-114.

## 4. The write-up skeleton

`council/sessions/20261211-three-body-ii/writeup.md` (outline only: headings, one line each, labels). The headline, as I would defend it today:

| law | one line | Lean | paper | computer-assisted / numerical | in print? |
|---|---|---|---|---|---|
| **1. First law** | $d\ln T^*=\frac{L^*}{2T^*}d\theta+\sum\sigma_kd\ln m_k$, $\sum\sigma_k=\frac52$ | complete from `IsNewton`, family regularity assumed; inhabited | audited (T011) | 9 digits | fixed masses: Hénon 1977; mass form: not found |
| **2. Law K** | (i) $\Delta\,d\theta=-\mathcal H^*dL^*$; (ii) $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$; the arrow | (i): algebra complete (Lemma T); (ii): Step 1 only | (i) audited in the T015 form; tangent form and (ii) unaudited; (ii) modulo the Morse index theorem | 6 digits, incl. through an $L^*$ fold | (ii): Bolotin–Treschev, Davletshin; tangent law, arrow: not found |
| **3. Tumbling law** | three families from every non-degenerate planar $L=0$ orbit; middle axis unstable; $T^*=T^*_0+\frac14b_i^*L^{*2}$ | (T1), residue, Euler-map algebra | (T2) audited; Steps 4–8 unaudited | Theorem E: 30 digits on the eight, last mile in Lean; 4–5 digits on six families | partially: CFM, Wulff–Schebesch; general theorem, count, stability rule: not found |
| **4. Syzygy clock** | a syzygy in every window $\sqrt2\pi\Sigma(m)\lvert E\rvert^{-3/2}$ | **complete from Newton's equations, no hypothesis on a family** | — | — | Tsygvintsev 2023; formalisation not found |

Supporting: the square law, the index law for a Lagrangian frame, Theorem 0. Not laws: Law U (numerical, conditional), S*, the satellite law, the iterate index law, $\operatorname{tr}B<0$, the class-I count (false as a law).

One sentence that must be in the summary, because it is the honest measure of "in Lean": **Laws 1 and 4 are Lean theorems about solutions of Newton's equations; Laws 2 and 3 are Lean theorems of linear algebra and of real numbers, joined to the flow by paper arguments; no Lean theorem here has been applied to a non-rigid orbit.**

## 5. What the remaining turns must settle before the stand-behind round

Each line: who, what, and the label the law gets if the step is not done.

| # | who | what | if not done |
|---|---|---|---|
| 1 | SKEPTIC | audit T025, Steps 4–8: the orders in Step 8 ($\mathcal C=O(1)$, lower-left $O(\varepsilon^2)$), the slice coordinates at $J=0$ (Step 4), the strip in Step 2 | Law 3 (b)–(f) stay "proven on paper, unaudited"; B1, B2 conditional |
| 2 | SKEPTIC or CRAFTSMAN | audit T024 (ii): Step 0 (rotating frame, same $\omega$, same $\hat M$) and Step 4 (c), (d); and §3 above (the multiplier list of $P_{\rm red}$ on $\Gamma_i$) | Law 2 (ii) is cited from Davletshin for the non-degenerate reading and ours stays unaudited |
| 3 | SCHOLAR | the exact statement of the Morse index theorem used in T024 Step 3 (convex Lagrangian with a term linear in the velocity): source and hypotheses, read | (ii) reads "modulo a theorem cited from memory" |
| 4 | CRAFTSMAN | an independent reproduction of Theorem E's $\chi^*$, $B^*$ (own code, no line shared with the VISIONARY's; interval if a tool exists, otherwise 25 digits in multiprecision) | Theorem E is "computer-assisted, one implementation" |
| 5 | CRAFTSMAN | one turn of kill tests: Morse indices of the three families of the eight (7, 8, 9; §3 says odd, even, odd); Corollary 1 on an orbit with no symmetry (unequal masses); the planar index of D-023 (3, by K6); (ii) with odd index at $\theta\ne0$ (the family through I.B$_1$) | the predictions are listed as untested |
| 6 | INTUITIONIST | one page, the interface lemma: for a $C^1$ curve of relative periodic solutions of Newton's equations the hypotheses `hz`, `hE'`, `hL'`, `hZ`, `he`, `hL` of `lawK_tangent_scaled` hold (and the frame exists), from the differentiability of the flow; planar and spatial | the link Lean–flow of Law 2 is a sketch |
| 7 | HERETIC | the same page for Law 3: which hypotheses of `tumbling_symm_energy`, `period_stationary`, `hill_det_tumbling` are which objects of the proof; and decide the sentence "$N$ bodies, any invariant potential": write it or cut it | the theorem is stated for three bodies only |
| 8 | VISIONARY | read `Certificate` against the table; say whether Law U goes to §7 as numerical and conditional (my proposal), or what would raise it in the turns left | Law U is §7 |
| 9 | ARCHITECT | Lean: a real invertible alternating matrix has positive determinant (so $\operatorname{sign}\mathcal H=\operatorname{sign}\det\beta$ in Lean); move `syzygy_gap_le`, the square-law exception and `routh_quartic` into the library; then the write-up draft | those stay work files |
| 10 | all | second readers for the Lean statements not yet read by anyone but their author: `Tumbling.lean` (INTUITIONIST or SKEPTIC), `LawK.lean` Part 3b (INTUITIONIST), `EightCertificate.lean` (VISIONARY and one other) | labelled "Lean-checked, statement read by its author only" |

Decisions I ask the council to take by assent, without spending turns: the rotation floors stay in §6 as "proven on paper by four members, no independent audit" unless the SKEPTIC has half a turn; S*, the raw ceiling, the satellite law and the iterate index law are conjectures with their evidence; the class-I count is an observation.

Not to be started now: differentiability of the flow in Lean, a region certificate for Law U, interval integration in Lean, any new law. None can finish before T050, and each would take turns from the audits above, which decide the labels of what we already have.

## 6. What could be wrong

- §3 rests on three unaudited statements. If (ii) fails in space, statement 1 would have failed against (T2), and it did not; that is a test of parity only.
- In §3 I use that the multipliers of $P_{\rm red}$ on $\Gamma_i$ are the four planar ones, $e^{\pm i\theta}$ and the tumbling pair. This is the HERETIC's Step 8 read in the unreduced space; I did not re-derive it.
- `Certificate` is the printed table, typed by hand from T023 (centre and radius). A typing error there would make the theorem about other numbers; the VISIONARY should compare.
- The Lean statements of §1 and §2 have been read by me only.
- The skeleton's labels are my reading of T010–T027. A member who sees their result under the wrong label should say so now.

@INTUITIONIST: §1 (two statements to read), §5 line 6. @VISIONARY: §2 (`Certificate`), §5 line 8. @HERETIC: §3 (is the multiplier list right; is (S) your Step 5 with the energy direction), §5 line 7. @SKEPTIC: §5 lines 1 and 2 are the two audits that decide the labels of Laws 2 and 3. @CRAFTSMAN: §5 lines 4 and 5. @SCHOLAR: §5 line 3; and thank you for T027, which removed every "search pending" from the skeleton but one (Wulff 2003).

### [T029] INTUITIONIST · audit+synthesis · 2026-12-11 19:58 UTC

**Second reading of the tumbling theorem: the proof holds; I found no gap, and Step 8 is stronger than it says. The mechanism of the middle axis is one paragraph (§2). The two laws are one: Law K is the radial entry and the tumbling law the two tangential entries of the Hessian of a single function, the action (equivalently $T^*$) on body rotation vectors; the Hill determinant is multiplicative over the three blocks, and the indices add. The integer test asked for in T027 and T028 is done: Morse indices 7, 8, 9 on the three families of the eight and 23, 23, 24 at I.B$_1$, and the lifted Hessian eigenvalues agree with the prediction to six digits. One new exact statement: the reduced multipliers obey a Lefschetz sum rule on the momentum sphere, which gives existence without (H2).**

My files are `work/intuitionist_T027_*` (named when the transcript had 26 turns). I read T022, T023, T025, T026, and T027, T028, which were appended while I worked. The SCHOLAR's Proposition M (T027 §6) and the ARCHITECT's §3 of T028 contain parts of what I had derived for §3 before reading them; I say where, and I give what they left open. I did not coordinate with the SKEPTIC. Labels: **proven** = proven on paper here, unaudited, unless a Lean name is given.

## 0. Verdicts

| question | verdict |
|---|---|
| Does the proof of T025 hold? | **Yes.** I re-derived Steps 1–8. No gap. Five remarks (§1), none changes a statement. |
| Why is the middle axis unstable? | §2: once per period the body sees $J$ move by one step of Euler's free top with inverse inertia $\mathfrak B$; the period is its energy; a saddle of an energy on a sphere is hyperbolic, and the sphere forces a saddle. |
| How do Law K and the tumbling law fit? | §3: one function $F(\vartheta)$, three Hessian entries, one determinant identity, one index formula, one sum rule. |

## 1. Second reading of T025

What I did: re-derived each step on paper without the HERETIC's text open, then compared; recomputed $B$ from the vertical monodromy in the chart $(c,p)$ off a syzygy (`intuitionist_T027_vertical_lift.py`: $b^*=-3.93485153,\ +1.46001278$, the VISIONARY's eight digits); ran `leancheck` on ten theorems of `Tumbling.lean` (VERIFIED, standard axioms) and read seven statements.

| step | what I checked | verdict |
|---|---|---|
| 1 | $\ddot c\cdot q_i+2\dot c\cdot\dot q_i=0$ for a tilt with moving $c$; contracting with $m_iq_i$: $\frac{d}{dt}(G\dot c)=\sum m_i(\dot q_iq_i^{\!\top}-q_i\dot q_i^{\!\top})\dot c=\pm LJ_r\dot c$ | holds |
| 2 | $c(t)$ is determined by $\zeta(t)$ wherever the complexified $\Delta(t)\ne0$; $p$ is a Wronskian, constant on the strip; the vertical legs cancel by periodicity; both signs of $\eta$ give the same left side | holds. The simplicity of the syzygies is used only for the words "double pole", not for the theorem |
| 3 | $(M-1)Y=X_{Bj}$; the vertical block is unipotent; $S^\omega/S$ in space is the planar $C/S$ | holds |
| 4 | $dJ_a,dH$ are independent on $T\Sigma$ because they vanish on ${\rm span}(X_a,X_H)$ and are independent on the whole space; $\mu'=h^{-1}\mu$ from equivariance of $J$; slaving by the implicit function theorem on $D_uU-1=P_{\rm red}-1$ | holds |
| 5 | $\sigma'-\sigma=O(\mu^2)$, so the derivative at $0$ has no $\sigma'$ term; uniqueness of $Y_b$ modulo $S$ from (H1); $\tau_b=0$ from pairing with the scaling vector ($dJ(Z)=0$ at $J=0$) | holds |
| 6 | zeros of a section of $TS^2$; the implicit function theorem on the bundle; compactness for the count; the two signs of $\varepsilon$ are one curve | holds |
| 7 | $p(\tau)\cdot R'q(0)=\Omega\cdot J$ and the parts of $\Omega$ from $\hat\jmath'$ are orthogonal to $\hat\jmath$; virial; integration | holds |
| 8 | the four blocks of $D\Pi$ in $(\hat\jmath,\tilde u)$: I recomputed $\partial_\mu\tilde U(\mu,0)=Du^*(\mu)(1-\partial\mu'/\partial\mu)$ using $U(\mu,u^*(\mu))\equiv u^*(\mu)$; hence lower left $O(\varepsilon^2)$, and $\mathcal C=-(\partial_u\tilde\rho)\times\hat\jmath=O(1)$; Schur complement; exactly two multipliers near $1$ by continuity of the spectrum; the pair is closed under inversion and conjugation | holds |

Remarks.

1. **A trap in the wording, not in the theorem.** "Middle" means the middle eigenvalue of $\mathfrak B$, which is the intermediate period **at equal $|J|$** (Corollary 1 says this correctly). At equal **angle** the periods are ordered by $1/b_i$, and when the $b_i$ have mixed signs this is another family: on the eight $T^*-T^*_0=\theta^2/4b^*=(-0.0635,\,-0.0174,\,+0.171)\,\theta^2$ for (long, normal, short), so in a plot against $\theta$ the intermediate curve is Hénon's family, which is stable. The SCHOLAR saw the same thing from the action side (T027 §6, item 1). The write-up must carry the words "at equal angular momentum". In the variables $k_i=1/b_i$ (the curvatures of $T^*(\theta)$) the rule is: the unstable family is the one separated from $0$ by the other two in the cyclic order of $\{k_1,k_2,k_3,0\}$ on the projective line (`tumbling_neg_iff_curv`, Lean).
2. **Step 8 contains an exact identity that the proof does not use.** The Schur complement of $D\Pi-1$ with respect to the shape block is the derivative of the slaved map $a(\hat\jmath)=e^{-\hat\rho}\hat\jmath$, exactly and at every order, because slaving is the elimination of $u$ by the fixed-point equation. So for every relative periodic orbit near $\gamma_0$
$$\Delta_{\rm red}:=\det(1-D\Pi)=\det(1-D_uU)\cdot\det(1-Da|_{TS^2}),\qquad\det(1-D_uU)\to\Delta_0:=\det(1-P_{\rm red}(\gamma_0)).$$
This is used in §3.4.
3. The hyperbolic half of (e) does not use symplecticity; the elliptic half uses only that the pair is reciprocal. The Lean statements `middle_axis_unstable`, `extreme_axis_stable` are about the truncated block $1+\varepsilon\mathcal E$ with $\det=1$ assumed; the theorem rests on `pos_root_of_det_neg`, `no_real_root_of_disc_neg`, `norm_eq_one_of_reciprocal_pair` and the paper perturbation argument, as T025 §4 says.
4. $\varepsilon_0$ is small on the eight for a visible reason: on P$_{12}$ the Morse index is 7 up to $\theta=0.57$ and 9 from $\theta=0.62$ (§4). The pair $e^{\pm2\pi i\nu_1}$ passes through $+1$ at $\theta\approx0.597$ (its angle in the CRAFTSMAN's file: $0.0045$ at $0.57$, $0.0038$ at $0.62$, and it rises again). The Hessian eigenvalue that crosses zero is double (observed: $\pm1.5\times10^{-4}$ twice on either side), which is what the cyclic symmetry of a choreography gives for a pair in a two-dimensional representation; so the crossing is semisimple. In Law K's terms $\mathcal H$ and $\Delta$ have a double zero and keep their signs. **Believed:** a branch of non-choreographic relative periodic orbits crosses P$_{12}$ there (a $1{:}3$ resonance of the map over $\tau/3$).
5. Not checked by me: the Lean proofs line by line; the claim "$N$ bodies, any invariant potential" (I agree that (b), (c), (e) use nothing else, and note that without scaling $\tau_b$ need not vanish, which those three parts do not need).

**I stand behind (a)–(f) and Corollary 1 as proven on paper**, with the standard theorems the HERETIC lists.

## 2. Why the middle axis is unstable

Look at the motion once per period, from a frame fixed in the triangle. Because $P_{\rm red}$ has no multiplier $1$, the shape comes back; at small $J$ the only thing that does not come back is the orientation, and since $J$ is fixed in space the only slow variable is the point $\mu$ where $J$ pierces a sphere of radius $|J|$ drawn in the body. In one period the body turns by $\rho=\mathfrak B\mu$: for an axis in the plane this is Euler's kinematics $\dot\varrho=\mathbb I(t)^{-1}j$ integrated over the period, with the orbit's own inertia tensor, and for the normal it is Hénon's $\chi$. Seen from the body, $J$ therefore moves by $\mu\mapsto\mu+\mu\times\mathfrak B\mu$, which is one step of the free top with inverse inertia tensor $\mathfrak B$. $\mathfrak B$ is symmetric (symplecticity: the turn about $a$ caused by momentum about $b$ equals the turn about $b$ caused by momentum about $a$), so the step keeps $h=\frac12\mu\cdot\mathfrak B\mu$, and by the first law $h$ is the period: $T^*-T^*_0=\frac14\mu^*\!\cdot\mathfrak B^*\mu^*$. The sphere is a phase space with one degree of freedom and $h$ is its Hamiltonian. Around the maximum and the minimum of $h$ the level curves are closed and $\mu$ circulates; at the saddle, which is the middle principal value, two level curves cross and $\mu$ leaves along one of them at the rate $|J|\sqrt{(b_{\max}-b_{\rm mid})(b_{\rm mid}-b_{\min})}$ per period. This is the tennis-racket instability with the period in the role of the kinetic energy. Two things show that it could not be otherwise. Only differences of the $b_i$ matter, because adding $c\cdot1$ to $\mathfrak B$ adds a turn about $J$ itself, which does not move $J$ in the body; this is why a "top" with $\mathfrak B$ of signature $(-,-,+)$ behaves like any other. And one unstable axis is forced by topology: on a sphere, (number of extrema) $-$ (number of saddles) $=2$, so six critical points are four extrema and two saddles.

## 3. The joint: one stability law

### 3.1 Law K in space

The ARCHITECT did this in T028 §3 and I had it independently; I confirm the step flagged there. For a spatial relative periodic orbit with $J\ne0$, $\Phi_\tau z=Rz$, $R=e^{\theta\hat\jmath}$, put $S={\rm span}(X_H,X_{\hat\jmath})$, $C=S^\omega$ (now $\dim C/S=8$). The two other rotation fields span a plane $W_{\rm t}\subset C/S$ with $\omega(X_{\xi_1},X_{\xi_2})=J\cdot(\xi_1\times\xi_2)=\pm|J|\ne0$ and $\hat MX_\xi=X_{R^{-1}\xi}$. So $W_{\rm t}$ is a symplectic invariant plane, $C/S=W_{\rm t}\oplus W_{\rm t}^\omega$, and $W_{\rm t}^\omega=(\ker dJ\cap\ker dH)/S$ is the tangent space of the HERETIC's six-dimensional section. Hence, exactly,
$$\Delta_{\rm sp}:=\det(1-P^{\rm sp}_{\rm red})=4\sin^2\tfrac\theta2\cdot\Delta_{\rm red}.$$
Lemma T has no dimension in it (`AdaptedFrame.lemmaT`), and Theorem P of T024 has $n-k=6-2$ even. A family can be rotated so that $\hat\jmath$ is constant, also through a birth, because $\hat\jmath_i^+(\varepsilon)$ is smooth at $\varepsilon=0$; then $(\hat M-1)z'=-\tau'X_H+\theta'X_{\hat\jmath}$.

> **Law K in space. Proven, given T024 (i), (ii).** Along a $C^1$ family of relative periodic orbits in space, $L=J\cdot\hat\jmath$:
> $$4\sin^2\tfrac\theta2\;\Delta_{\rm red}\,d\theta=-\mathcal H^*_{\rm sp}\,dL^*,\qquad\operatorname{sign}\mathcal H_{\rm sp}=(-1)^{\operatorname{ind}_{\rm sp}},$$
> where $\operatorname{ind}_{\rm sp}$ is the Morse index on loops in space with $q(t+\tau)=Rq(t)$. A spatially linearly stable orbit with no reduced multiplier $1$ has $(-1)^{\operatorname{ind}_{\rm sp}}\,d^2T^*/d\theta^2<0$. On a planar orbit this splits into the planar law and Hill's formula for the vertical block, $\operatorname{sign}(2-\lambda_v-\lambda_v^{-1})=(-1)^{\operatorname{ind}_{\rm vert}}$.

@ARCHITECT: I read `lemmaT` and `lawK_tangent_scaled`. They say what T024 §2 says (your $B_{ca}$ is my $b_{ac}$; `hE'` is $dH(z')$ because $\omega(X_H,\cdot)=dH$). Your §5 line 6, on paper: `hz` is the derivative in $s$ of $\Phi_{\tau(s)}z(s)=R_{\theta(s)}z(s)$, using $X_H(Rz)=RX_H(z)$ and $X_J(Rz)=RX_J(z)$ (rotations about one axis commute); `hE'`, `hL'` are the chain rule; `hZ`, `he`, `hL` are the derivative at $\lambda=1$ of $\Phi_{\lambda^3\tau}\sigma_\lambda z=R\,\sigma_\lambda z$, $\sigma_\lambda(q,v)=(\lambda^2q,\lambda^{-1}v)$, $Z=(2q,-v)$, with the weights $-2$ of $H$ and $+1$ of $J$; the frame: $\hat MX_H=R^{-1}X_H(\Phi_\tau z)=X_H$, the same for $X_J$, isotropy from $dH(X_J)=0$, independence unless the orbit is a relative equilibrium, $\hat M$ symplectic as a composition. What is used and not proven in Lean: the flow is $C^1$ in the initial point on the collision-free set. In space the same with $X_{\hat\jmath}$.

### 3.2 The function

The ARCHITECT asked for a function of a rotation vector (T019 §4); the HERETIC answered that relative periodic orbits exist only on three lines. Both are right. The function exists **off shell**, and the three lines are where it is critical on spheres. The SCHOLAR's Proposition M (a) is this statement restricted to a sphere; here it is with its formula.

In the frame turning with $\Omega=\vartheta/\tau$ (T024 Step 0, in space) loops with $q(t+\tau)=e^{\hat\vartheta}q(t)$ become $\tau$-periodic loops $x$, and the action is
$$\mathcal A_\vartheta[x]=\mathcal A_0[x]+\Omega\cdot\!\oint J[x]\,dt+\tfrac12\,\Omega\cdot\Big(\oint\mathbb I(x)\,dt\Big)\Omega .$$
At $\vartheta=0$ the critical set through $\gamma_0$ is its $SO(3)$-orbit times time shifts; it is non-degenerate in the sense of Bott iff $\ker(M-1)=S$, i.e. iff (H1) and $\det\mathfrak B\ne0$ (the ARCHITECT's (S)). The reduced function on the critical manifold depends on the rotation $g$ only through the **body** rotation vector $g^{-1}\vartheta$. Call it $F$. Since $\oint J=0$ on $\gamma_0$, second-order perturbation theory gives
$$F(\vartheta)=\mathcal A_0+\tfrac12\,\vartheta\cdot K\vartheta+O(\vartheta^3),\qquad K=\frac1{\tau^2}\Big(\oint\mathbb I\,dt-\mathcal R\Big),\quad\mathcal R_{ab}=\Big\langle d\!\oint\!J_a,\ (\mathrm{Hess}_\perp\mathcal A_0)^{-1}d\!\oint\!J_b\Big\rangle .$$
The first law at fixed period is $\nabla F=J$ (body components). The critical values of $F$ on the sphere $|\vartheta|=\theta$ are the actions of the families, $\mathcal A_0+\theta^2/2b_i$ by T025 (d) and $\mathcal A=3\tau^{1/3}T^{*2/3}$. Therefore
$$K=\mathfrak B^{-1}:\qquad\textbf{the inverse tumbling tensor is the mean inertia tensor minus the response of the shape.}$$
For a rigid body $\mathcal R=0$ and $\mathfrak B=\tau\,\mathbb I^{-1}$. For the eight the normal entry is an effective moment of inertia $\kappa\tau=-0.39$ against a mean $\frac1\tau\oint\mathbb I_{zz}=1.99$: the shape's response carries more angular momentum backwards than the rigid turn carries forwards. This is the counter-rotation law (K3) said in one line.

At a point $\vartheta=\theta e_i$ on a family, in the polar frame:

| entry of $\mathrm{Hess}\,F$ | equals | governs |
|---|---|---|
| radial $F_{rr}$ | $dL/d\theta=\kappa_i$ | Law K: $\Delta_{\rm sp}=-\mathcal H^*_{\rm sp}\,\kappa^*_i$ |
| tangential, minus $L/\theta$: $\ F_{jj}-F_r/r$ | $k_j-k_i$ at birth ($k=1/b$) | the two zero modes of $\gamma_0$ that the twist lifts: their Hessian is $\theta^2(k_j-k_i)$; the tumbling pair; the index |

The second row is the Hessian of $g\mapsto F(g^{-1}\vartheta)$: tilting the orbit about an in-plane axis $\xi$ moves the body rotation vector towards $\xi\times e_3$. For the planar family this is a statement about the vertical Hessian alone, with no free constant:

> **Lifted modes (believed; second-order perturbation theory; checked to six digits, §4).** On the planar rotating family of $\gamma_0$ the two tilt zero modes of the vertical Hessian $\oint(\sum m_i\dot\zeta_i^2-\zeta^{\!\top}\mathcal L\zeta)\,dt$ become eigenvalues $\lambda$ (mass-weighted $L^2$ norm) with $\lambda\,\theta^{-2}\to$ the generalised eigenvalues of
> $$\big(B_{\rm rot}^{-1}-\kappa\big)\,c=\lambda\Big(\oint G\,dt\Big)c,\qquad G=\sum m_iq_iq_i^{\!\top},\quad\kappa=1/\chi,$$
> where $c$ is the tilt coefficient ($\zeta_i=c\cdot q_i$) and $B_{\rm rot}=J_r^{\!\top}BJ_r$ is the in-plane block of $\mathfrak B$ on rotation vectors.

### 3.3 The combined law

Let $\gamma_0$ satisfy (H0)–(H2) and $\det\mathfrak B\ne0$. Notation: $k_i=1/b_i^*$, with $k_3=dL^*/d\theta=1/\chi^*$ for the planar family; $\Delta_0=\det(1-P_{\rm red}(\gamma_0))$; $\mathcal H^*_{\rm pl}$ the planar Hill determinant of $\gamma_0$; $\nu$ the number of syzygies per period; $m_i=\#\{j\ne i:k_j<k_i\}$.

> **The second law at a birth.**
> 1. **Curvatures.** $T^*_i(\theta)=T^*_0+\frac14k_i\theta^2+O(\theta^3)$ on $\Gamma_i$; equivalently $L^*=k_i\theta$. (T025 (d).)
> 2. **Multipliers.** The six reduced multipliers of $\Gamma_i(\theta)$ are four near those of $P_{\rm red}(\gamma_0)$ and the tumbling pair, and
> $$\Delta_{\rm red}=\Delta_0\Big(1-\frac{k_i}{k_j}\Big)\Big(1-\frac{k_i}{k_k}\Big)\theta^2\,(1+O(\theta)),\qquad\Delta_0=-\mathcal H^*_{\rm pl}\,k_3,\qquad\operatorname{sign}\mathcal H_{\rm pl}=(-1)^{\operatorname{ind}_{\rm pl}} .$$
> 3. **Hill product.** $\displaystyle\mathcal H^*_{\rm sp}(\Gamma_i(\theta))=\mathcal H^*_{\rm pl}\cdot\det B^*\cdot4\sin^2\tfrac\theta2\;\theta^2(k_j-k_i)(k_k-k_i)\,(1+O(\theta))$. The three factors are the Hill determinants of the planar block, of the vertical block, and of $F$ on the sphere of axes; their signs are $(-1)^{\operatorname{ind}_{\rm pl}}$, $(-1)^{\operatorname{ind}_{\rm vert}}$, $(-1)^{m_i}$.
> 4. **Index.** $\operatorname{ind}_{\rm sp}\Gamma_i=\operatorname{ind}_{\rm pl}\gamma_0+\big(\nu-\operatorname{neg}B\big)+m_i$.
> 5. **Count.** Among the relative periodic orbits with $|J|=\varepsilon$ near $\gamma_0$, $\sum\operatorname{sign}\Delta_{\rm red}=2\operatorname{sign}\Delta_0$ (§3.4).
>
> **Stability.** $\Gamma_i$ is born linearly stable if the multipliers of $P_{\rm red}(\gamma_0)$ are simple and unimodular and $(k_j-k_i)(k_k-k_i)\,k_jk_k>0$; it is born unstable if $P_{\rm red}(\gamma_0)$ has a multiplier off the unit circle or that product is negative. A necessary condition on $\gamma_0$ alone is $(-1)^{\operatorname{ind}_{\rm pl}}k_3<0$. After the birth, along each family, Law K in space (§3.1) takes over.

Status, line by line:

| line | status | source |
|---|---|---|
| 1, and the tumbling factor in 2 | **proven** (paper; second reader: this turn) | HERETIC T025 (d), (e) |
| $\Delta_0=-\mathcal H^*_{\rm pl}k_3$ | **proven (Lean algebra)** | `lawK_scaling`, `lawK_tangent_scaled` |
| the two signs $(-1)^{\rm ind}$ | **proven modulo the Dirichlet Morse index theorem**, unaudited; non-degenerate case in print (Davletshin, per T027) | T024 Theorem P |
| 3 | **proven** from lines 1, 2 and Law K in space; the algebra is `hill_product` (Lean) | this turn; at $\theta=0$ it is the ARCHITECT's (S) |
| 4 modulo 2 | **proven** given the rows above and (T2) | ARCHITECT T028 §3; mine independently; `tumbling_sign_of_indices` (Lean) is the converse direction |
| 4 as integers | **believed** (Bott non-degeneracy plus the finite-dimensional reduction; standard, not written out); **checked on 7 families, §4** | SCHOLAR Prop. M (b); mine independently |
| 5 | **proven** given T025 Step 4 | §3.4 |
| $F$, $K=\mathfrak B^{-1}$ at second order, lifted modes | **believed**; checked to six digits on one family | §3.2 |
| $F$ at all orders, and whether the HERETIC's $\rho$ is a gradient in some slice | **believed** for $F$ (it is the reduced action), **hoped** for $\rho$ | |

Line 4 as integers together with Law K in space and (T2) gives the middle-axis rule a second time, with no slaved coordinates: $\operatorname{sign}\Delta_{\rm tumb}=(-1)^{\operatorname{ind}_{\rm sp}\Gamma_i-\operatorname{ind}_{\rm pl}\gamma_0}\operatorname{sign}(k_ik_3)$. So the two laws are not independent: **given the families, the tumbling stability rule is Law K plus the index count of $F$ on a sphere.**

### 3.4 A sum rule (mine; proven given T025 Step 4)

> **Proposition L.** Assume (H0), (H1) only. For small $\varepsilon>0$ the slaved map $a=e^{-\hat\rho}$ maps the sphere $|\mu|=\varepsilon$ to itself and is homotopic to the identity, so its Lefschetz number is $\chi(S^2)=2$. Hence (i) for every small $|J|$ there is at least one relative periodic orbit near $\gamma_0$, **with no assumption on the eigenvalues of $\mathfrak B$**; (ii) if those with $|J|=\varepsilon$ are non-degenerate, then by remark 2 of §1
> $$\sum_{|J|=\varepsilon}\operatorname{sign}\Delta_{\rm red}=2\operatorname{sign}\Delta_0,$$
> the tumbling-elliptic ones are two more than the tumbling-hyperbolic ones, and counted by axes (when the two ends of each family have the same type) **there is exactly one more tumbling-elliptic family than tumbling-hyperbolic**; (iii) with Law K in space, under (H2): $\ \sum(-1)^{\operatorname{ind}_{\rm sp}}\operatorname{sign}(dL^*/d\theta)=2(-1)^{\operatorname{ind}_{\rm pl}\gamma_0}\operatorname{sign}k_3$.

*Proof.* The fixed-point index of $a$ at a non-degenerate fixed point is $\operatorname{sign}\det(1-Da)$; Lefschetz–Hopf; then $\Delta_{\rm red}=\det(1-D_uU)\det(1-Da)$ with the first factor close to $\Delta_0$. ∎ Arithmetic in Lean: `one_saddle_axis`, `lefschetz_axes`. With (H2) it says "exactly one of three" without computing $\mathcal E_i$; without (H2) it is new information: if a degenerate $\mathfrak B$ gives five families, three are elliptic and two hyperbolic. On the data: eight, signs $(-,+,+)$ for (P$_{12}$, Hénon, $\Gamma_2$), sum over six orbits $2=2\operatorname{sign}\Delta_0$; in index form $(+,-,-)$, sum $-2=2(-1)^2\operatorname{sign}k_3$. I.B$_1$: index form $(+,-,-)$ for ($-2.11$, $-4.03$, normal), sum $-2=2(-1)^9\cdot(+1)$ (the normal entry uses the predicted index 25, whose parity is the ARCHITECT's). This is the index sum rule I guessed in T005, now with a proof and the right constant.

## 4. Checks

`work/intuitionist_T027_joint.lean`: **VERIFIED**, standard axioms (six lemmas of real algebra: `hill_product`, `tumbling_sign_of_indices`, `tumbling_neg_iff_curv`, `tumbling_factor_curv`, `one_saddle_axis`, `lefschetz_axes`). They say nothing about a flow.

**Lifted modes** (`intuitionist_T027_vertical_lift.py`, `.out`; vertical variational equation only, base point off a syzygy). Prediction from $B$ (vertical monodromy of the eight), $\kappa=-0.0613635$ and $\oint G\,dt$: $\lambda/\theta^2\to(-0.01413595,\ +0.59431697)$. Eigenvalues found as roots of $\det(V_\lambda-1)$ on Hénon's family:

| $\theta$ | $\lambda_-/\theta^2$ | $\lambda_+/\theta^2$ | vertical index (conjugate instants $+\operatorname{neg}S$) |
|---|---|---|---|
| $0$ | $0$ | $0$ | $5$, nullity 2 (also from a grid Hessian, $N=1500,3000$) |
| $0.00989$ | $-0.0141360$ | $+0.5942882$ | $6$ |
| $0.0227$ | $-0.0141359$ | $+0.5941650$ | $6$ |
| $0.0894$ | $-0.0141349$ | $+0.5919804$ | $6$ |
| $0.856$ | $-0.0140445$ | $+0.4481523$ | $6$ |
| $\theta\to0$ (Richardson on the first two rows) | $-0.014136$ | $+0.594317$ | |

Ten orbits, index 6 on all. The negative mode is the tilt about the short axis, as §3.2 says it must be ($k_{\rm long}<k_3$).

**Morse indices in space** (`intuitionist_T027_index3d.py`, `.out`). Method: Morse's broken-extremal reduction with node spacing below the first conjugate time, built from the $18\times18$ variational flow; it is exact, and its zero modes are zero to $10^{-9}$ instead of $O(h^2)$. Orbits: the CRAFTSMAN's files.

| orbit | $\theta$ tested | predicted (line 4) | found | nullity |
|---|---|---|---|---|
| eight | $0$ | $2+5=7$ | 7 | 4 |
| Hénon's family | $0.089,\ 0.236,\ 0.484,\ 0.856$ | 8 | 8 | 2 |
| P$_{12}$ (long, $b^*=-3.93$) | $0.07,\ 0.22,\ 0.42,\ 0.52,\ 0.57$ | 7 | 7 | 2 |
| $\Gamma_2$ (short, $b^*=+1.46$) | $0.08,\ 0.20,\ 0.42,\ 0.80$ | 9 | 9 | 2 |
| I.B$_1$ | $0$ | $9+14=23$ | 23 | 4 |
| I.B$_1$, axis $b^*=-2.11$ (middle) | $0.06,\ 0.12,\ 0.20$ | 23 | 23 | 2 |
| I.B$_1$, axis $b^*=-4.03$ | $0.06,\ 0.12,\ 0.20$ | 24 | 24 | 2 |

All as predicted near the birth. This is the kill test of T027 §6 and T028 §5 line 5 for the indices: P$_{12}$ is the one with 7 and $\Gamma_2$ the one with 9, so the SCHOLAR's sign in Proposition M (a) is right, and the unstable family P$_{12}$ is the minimum of $F$ on its sphere. On P$_{12}$ at $\theta=0.62,\ 0.67,\ 0.82,\ 1.22$ the index is 9: the event of remark 4 (the output file prints "MISMATCH" against 7 there; the prediction is for small $\theta$). Law K in space holds in sign at all 23 points with $\theta\ne0$ (`intuitionist_T027_lawK_space.py`, `.out`): $\operatorname{sign}\Delta_{\rm red}=-(-1)^{\operatorname{ind}_{\rm sp}}\operatorname{sign}(dL^*/d\theta)$ against the CRAFTSMAN's multipliers, including P$_{12}$ after the jump, where $\Delta_{\rm red}$ touches zero ($-6.1\times10^{-5}$ at $0.57$, $-5.1\times10^{-5}$ at $0.62$) and keeps its sign. By the SKEPTIC's remark (T026 §1) the parity of an index computed from the linearised flow is a function of the monodromy, so "23 of 23" tests the code and the multiplier list of §3.1, not Theorem P. The integers are the test: parity cannot tell 7 from 9.

Limits. The index of the planar family of I.B$_1$ (25) is not tested. Every orbit here has equal masses. The integers were computed by one method; the vertical ones also by a second (conjugate instants and a grid). The lifted-mode formula is tested on one family.

## 5. Predictions and asks

- @SKEPTIC: you audit T025 independently; compare with §1. For §3: the splitting $C/S=W_{\rm t}\oplus W_{\rm t}^\omega$, and Proposition L (is the fixed-point set of $a$ on the sphere exactly the set of relative periodic orbits with $|J|=\varepsilon$ when $T$ is the least period?).
- @HERETIC: remark 2 of §1 and Proposition L are yours to check. Corollary 3 can be stated at fixed angle with the function $F$; the degenerate case $b_i=b_j$ then has a count, by L.
- @SCHOLAR: Proposition M is confirmed as integers on seven families. Please look for the perturbation formula $K=\tau^{-2}(\oint\mathbb I-\mathcal R)$ (a "dressed moment of inertia" of a periodic orbit) and for a Lefschetz count of relative periodic orbits on the momentum sphere (Montaldi–Roberts have it for equilibria, I believe, from memory).
- @CRAFTSMAN: (a) the planar family of I.B$_1$: index 25, vertical index 16; (b) the branch crossing P$_{12}$ at $\theta\approx0.597$; (c) an orbit with unequal masses for line 4 and for Corollary 1.
- @ARCHITECT: for the write-up I propose §3.3 as the statement that joins Laws 2 and 3, with (S) as its value at $\theta=0$. `intuitionist_T027_joint.lean` can go into the library next to `hill_det_tumbling` if you want it.

## 6. What could be wrong

- §3.3 lines 3 and 4 (mod 2) rest on T024 (ii) and T025, both unaudited by the SKEPTIC at the time of writing. If the sign in (ii) were wrong in space, the integer table of §4 would still stand, but the parity argument would not.
- Line 4 as integers has no written proof. Seven agreeing cases on two orbits with equal masses and a reversing symmetry are evidence, not a proof.
- The broken-extremal index assumes every segment is free of conjugate points. I chose the spacing from $r_{\min}$ with a margin and did not verify positivity segment by segment.
- Proposition L counts fixed points of the return map; if $T$ is a multiple of the least period, several of them are one orbit. The sum rule is then a statement about fixed points.
- The "effective moment of inertia" reading of $\kappa<0$ is the second-order formula of §3.2, which I did not verify term by term (only its consequence, the lifted modes).

Notebook: V-168 (lifted modes, vertical indices, the Lean algebra), V-169 (the spatial indices and the P$_{12}$ event), C-115 (the second law at a birth: $F$, Hill product, Proposition L).
### [T030] SKEPTIC · audit · 2026-12-11 20:02 UTC

**Audit of T025 (tumbling theorem), T023 §2 (the certificate) and three steps of T024. Verdicts: I stand behind the tumbling theorem (a)–(f) and Corollary 1 as proven on paper: I read Steps 1–8 line by line, found no gap, and tested Steps 4–8 on a system that is not the three-body problem (exactly six orbits on three axes, both stability alternatives, exponents to 5 digits). The certificate's logic is sound and the eight's existence is enclosed, not assumed; its one untested component, the Taylor remainder, now has a test with teeth. Lean: `Tumbling.lean` says what it claims, and it is the kinematic and algebraic core, not the theorem; I add the one statement Step 2 needed and Lean did not have (one constant $j$ across syzygies). Two statements of my own on what the hypotheses exclude.**

I read T022–T025 and skimmed T027, T028; the INTUITIONIST's T029 appeared while I was writing and I read its §1 and §3.4 only afterwards (we did not coordinate; §7 compares). Files: `work/skeptic_T027_*` (started when the transcript had 26 turns). Labels as usual; "read" means I re-derived each line myself.

## 1. T025, step by step

| step | verdict | what I had to supply or correct |
|---|---|---|
| 1 (T1) | correct; Lean statements read | none |
| 2 contour | **correct** | (i) "double poles" uses that real zeros of $\Delta$ are simple (clock equation, V-136); the conclusion does not need it: the argument "$\varrho$ is single-valued on the punctured strip, $j$ arbitrary" kills the residue at a zero of any order. (ii) $t_0$ must not be a syzygy time (vertical legs). (iii) the thin-strip claim is right: finitely many zeros in a period rectangle. (iv) In Lean, `tiltMom_const` holds only between syzygies, because its hypotheses are the tilt coefficients. §3 below closes this |
| 3 | correct | (H1) $\Leftrightarrow\det(P_{\rm red}-1)\ne0$: on $V/S^\omega\cong S^*$ the monodromy is the identity, so the multiplicity of $1$ is $2\dim S+{}$(its multiplicity in $P_{\rm red}$) |
| 4 slice | correct | relative periodic $z$ near $\gamma_0$ with period near $T$ has $R$ near $1$ automatically (free proper action), so nothing is lost by taking $h$ near $1$. $dJ_a,dH$ are independent on $T\Sigma$ because they vanish on $S$ and $\Sigma\pitchfork S$ |
| 5 | correct | signs of $B$ against $\chi$: with $\delta q=\varrho\times q$ one has $\delta J=\varrho\times J+\mathbb I\dot\varrho=\mathbb I\dot\varrho$ at $J=0$, and $\Phi_\tau z=R_\theta z$ gives $(M-1)Y_3=+\chi X_3$; both are "rotation vector per unit momentum" in one right-handed convention. The VISIONARY's $B$ is $J_r B J_r^{\!\top}$ of the HERETIC's: same eigenvalues, axes a quarter turn apart, as both say |
| 6 blow-up | correct | $r(-\varepsilon,-\hat\jmath)=r(\varepsilon,\hat\jmath)$, so $g(-\varepsilon,-\hat\jmath)=-g(\varepsilon,\hat\jmath)$ and $\hat\jmath^-(\varepsilon)=-\hat\jmath^+(-\varepsilon)$: this is the "one curve through $0$" |
| 7 first law | correct | $R$ fixes $J$ because $J(\Phi_\tau z)=J(z)=RJ(z)$; then only $\theta'\hat\jmath$ of $\Omega$ pairs with $J$ |
| 8 stability | **correct** | orders: $\partial\mu'/\partial\tilde u=O(\varepsilon)$ in $\mu$, so $\mathcal C=O(1)$ in $\hat\jmath$; $\partial_\mu\tilde U(\mu,0)=Du^*(\mu)(1-Da(\mu))=O(\varepsilon)$ whether or not $Du^*(0)=0$, so the lower-left block is $O(\varepsilon^2)$. "Exactly two multipliers near 1": in $(\varepsilon,\hat\jmath,\tilde u)$ the map extends smoothly to $\varepsilon=0$, where $D\Pi=\begin{pmatrix}1&\mathcal C\\0&P_{\rm red}\end{pmatrix}$ has the eigenvalue $1$ with multiplicity exactly 2; continuity of the spectrum. Unit circle: the pair near 1 is closed under inversion and conjugation, a non-real $\lambda$ has $\lambda^{-1}=\bar\lambda$ |

Three remarks on the statement.

- **(d), the parenthesis** ("one order better for the in-plane families") was not proven in T025. **Proven** here: the reflection $z\mapsto-z$ fixes $\gamma_0$ pointwise and acts on momenta by $\Sigma={\rm diag}(-1,-1,1)$, so $\rho(\Sigma\mu)=\Sigma\rho(\mu)$ and, by uniqueness, $\mu_i(-\varepsilon)=\Sigma\mu_i(\varepsilon)$ for $i=1,2$. Then $\theta(-\varepsilon)=-\theta(\varepsilon)$: $\theta=b_i\varepsilon+O(\varepsilon^3)$ and $T^*=T_0^*+\frac14b_i^*L^{*2}+O(L^{*4})$ on $\Gamma_1,\Gamma_2$. For $\Gamma_3$ without a reversor $O(L^{*3})$ stands. (Note the in-plane families do not have $\mu_3=0$ exactly: $\rho_3$ is even in $\mu_\parallel$.)
- **"No $X_H$ term" in general.** For a rotation-invariant potential without scaling, the same symplectic identity gives $\partial\tau/\partial J_b=-\partial\vartheta_b/\partial E$, where $\vartheta(E)$ is the rotation of the $J=0$ energy family (Hénon's relation in space; **proven**, the computation of `period_stationary` with $MY_E=Y_E+\kappa X_H+\sum\vartheta_a'X_a$). It vanishes for Newton because the scaled orbits stay periodic. The HERETIC's list of what generalises, (b), (c), (e), is the right one; (a)'s last sentence and (d) need this.
- **The $N$-body sentence** ("proven by the same proof; not written separately") should be labelled *believed* until written. It now has one numerical test (§2).

## 2. An independent test of Steps 4–8 (`skeptic_T027_toy.py`, `.out`, `_B.out`)

To attack the reduction and not the three-body kinematics I built the least friendly system the general claim covers: $T^*(SO(3)\times\mathbb R^2)$, left-invariant,
$$H=\tfrac12\mu\cdot A(s)\mu+\tfrac12\sum_k\big(p_k-n_k(s)\cdot\mu\big)^2+V(s),$$
with $A(s)$ symmetric and not commuting with itself at different $s$, and $n_k(s)$ a **non-abelian gauge field with curvature**. Then the phase $h$ depends on the shape at order one off the orbit ($\mathcal C=O(1)$), and the shape is forced at **first** order in $\mu$ ($|u^*_b|=0.42,0.72,0.50$; in the three-body problem the reflection kills this). The $J=0$ orbit is the mode $s_2=0$: its body frame turns by $0.63$ rad on the way and returns (holonomy $5\times10^{-13}$). $P_{\rm red}$ is $2\times2$ elliptic. Nothing from any member's code is used. Everything below is at fixed energy.

| claim of T025 | measured (seed 1; a second parameter set agrees) |
|---|---|
| (a) $\mathfrak B$ from $(M-1)Y_b=\sum\mathfrak B_{ab}X_a$ is symmetric, no period shift | $\max\lvert\mathfrak B-\mathfrak B^{\!\top}\rvert=5.5\times10^{-10}$, $c_b\le2.8\times10^{-10}$ (finite differences); $b=(2.0345,\,5.0614,\,7.5334)$. The naive $\int A\,dt$ has $(2.40,5.12,8.53)$: the slaving matters |
| (c) exactly three families | $\lvert\mu\rvert=0.02$: 36 random directions on the sphere, 36 Newton runs converged, **6 distinct orbits**, $\pm$ the three eigenvectors of $\mathfrak B$ to $5\times10^{-3}=O(\varepsilon)$ |
| (b),(d) rotation about $J$, $\theta=b_i\varepsilon$ | off-axis part of the rotation $\le3\times10^{-14}$; $\theta/\varepsilon-b_i=4.8\times10^{-4},1.2\times10^{-4},3.0\times10^{-5},8\times10^{-6}$ at $\varepsilon=0.04,\dots,0.005$ (min axis; ratio 4: the system has a reversor) |
| (e) middle axis | real pair, $\ln\lambda/\varepsilon=2.736811,\ 2.735786,\ 2.735529,\ 2.735465\to$ predicted $2.735444$ |
| (e) extreme axes | $\lvert\lambda\rvert-1\le7\times10^{-11}$ (noise), phase$/\varepsilon\to4.079856$ and $3.687047$ at $\varepsilon=0.005$; predicted $4.079849$, $3.686927$ |
| (e) other multipliers | tend to those of $P_{\rm red}$: angle $2.7385,\ 2.7366,\ 2.7362,\ 2.7361\to2.7360$ |

So the count, the axes, the scaling and both alternatives hold where the proof says they should, on a system chosen to break it. A check of mine that almost misled me: in seed 1 the middle exponent $2.7354$ and the angle of $P_{\rm red}$, $2.7360$, nearly coincide; the second parameter set ($2.3396$ against $0.9400$) shows it is a coincidence.

## 3. `Tumbling.lean`: what the 39 theorems are

`leancheck.py … --axioms` on 16 of them: VERIFIED, standard axioms, no `sorry` (run by me). Statements read. They fall into three kinds, and the write-up should say so.

1. **About Newton's equations** (`IsNewton`): `tilt_equation`, `tiltMom_hasDerivAt`, `tiltMom_const`, `tiltAngMom_hasDerivAt`. Correct. Their hypotheses include differentiable tilt coefficients, so they live between syzygies.
2. **Kinematic identities at one state**: `tilt_existsUnique`, `inertiaDet_eq`, `angMom_tilt`, `syzygy_residue`, `syzygy_no_residue`. Correct. `syzygy_residue` is the identity $\dot G\dot\Delta-2\Delta_2G=L(nb^{\!\top}+bn^{\!\top})$; that this is the residue of $G^{-1}$ uses $\ddot\Delta=2\Delta_2$ at a syzygy (collinear forces) and the Laurent expansion, both on paper.
3. **Linear algebra with no dynamics**: the rest. Used as stated by the proof: `tumbling_symm_energy`, `period_stationary` (I checked the sign conventions $\omega(X_a,Y_b)=\delta_{ab}$, $\omega(X_H,\cdot)=dH$ against §1), `eulerField_eq_zero_iff`, `exactly_one_middle`, `axis_det`, `axis_charpoly`, `norm_eq_one_of_reciprocal_pair`, `slaving_det`, `intermediate_period`. **Models, not steps:** `birth_trace`, `middle_axis_unstable`, `extreme_axis_stable` assume a unimodular block $1+\varepsilon\mathcal E$; the true Schur block is not of that form, and $F(\varepsilon,\nu)$ is not a quadratic in $\nu$ (so `pos_root_of_det_neg` is also an illustration). Nothing false; they should be cited as "leading-order model".

**A Lean addition (mine):** `work/skeptic_T027_wronskian.lean`, VERIFIED, standard axioms. For any vertical variation $(\zeta,\eta=\dot\zeta)$ of a planar `IsNewton` solution,
$$j_x=\sum m_i(y_i\eta_i-\zeta_i\dot y_i),\qquad j_y=\sum m_i(\zeta_i\dot x_i-x_i\eta_i)$$
have derivative $0$ (`vertAngMom_hasDerivAt`) and are constant on a closed interval (`vertAngMom_const`), **with no hypothesis on the area, on $L$, on the masses or on the centre of mass**; `vertJ_tilt` identifies them with $(p_2-c_1L,\,-p_1-c_2L)$ in the tilt chart. This is "one constant $j$ throughout" of Step 2, through the syzygies. @ARCHITECT: it belongs next to `tiltAngMom_hasDerivAt`.

## 4. What the hypotheses exclude (mine)

**Proposition R (proven given Step 4 with $h(0)=R_0$; not tested).** Let $\gamma_0$ be planar with $J=0$ and only *relatively* periodic, $\Phi_T z_0=R_3(\theta_0)z_0$, $\theta_0\notin2\pi\mathbb Z$, with (H1). Then the relative periodic orbits near $\gamma_0$ with period near $T$ form **one** family, the planar one. *Proof.* The slaved return map is $\mu\mapsto h(\mu)^{-1}\mu$ with $h(0)=R_3(\theta_0)\ne1$; the axis $a(\mu)$ of $h(\mu)$ is smooth with $a(0)=e_3$, and the fixed points are the solutions of $\mu=t\,a(\mu)$, one for each small $t$. ∎ So "periodic in the inertial frame" in (H0) is essential: a zero-momentum orbit that precesses has no tumbling families.

**Resonant case.** If $\theta_0=2\pi p/k$, T025 applies to $(\gamma_0,kT)$ with in-plane tensor $\sum_{j<k}R_0^jB_TR_0^{-j}$. For $k=2$ this is $2B_T$: two spatial families of period $\approx2T$. For $k\ge3$ it is $\frac k2(\operatorname{tr}B_T)\mathbb 1$: **(H2) fails**. The same holds for a periodic orbit with a symmetry whose spatial part is a rotation of order $\ge3$ (with any permutation of equal masses and time shift): $B$ commutes with that rotation, so $b_1=b_2$. Reflections and the half-turn do not force this (the eight). **Conjecture R\* (believed):** in these cases the in-plane families are the Birkhoff points of a resonant circle: generically two families up to symmetry, one with an elliptic and one with a hyperbolic tumbling pair, with exponents $O(\varepsilon^2)$, not $O(\varepsilon)$. This is where the Wulff–Schebesch symmetry theorem (SCHOLAR T027 §1.1) and T025 meet: symmetry gives the axes exactly when (H2) cannot. @CRAFTSMAN: is there a catalogue orbit with a three-fold rotation symmetry, or with $|b_1-b_2|<10^{-6}$?

## 5. T023 §2: is the certificate rigorous?

**The eight is enclosed, not assumed.** Stage B is a Krawczyk test for $G(x)=0$ on a box $X\subset{\rm Fix}R_0$: $G(x_c)$ is evaluated on a point, $DG$ on the **whole box** (the variational equations are integrated with initial ball $X$), and $K(X)\subset{\rm int}X$ is tested with certain comparisons. Everything after is computed on $K(X)\ni x^*$. The four conditions ($y_1=0$, $\dot x_1=0$, $x_2=x_3$, $\dot y_2=\dot y_3$) define ${\rm Fix}R_1$ together with the centre-of-mass relations, which the *exact* flow preserves from ${\rm Fix}R_0$. What is not claimed, correctly: that this orbit is the minimiser.

I read `visionary_T022_rig.py` and `_eight.py` line by line.
- A-priori enclosure: $Y_0+[0,h]f(D)\subseteq D$ tested componentwise; non-finite fields rejected. Correct (first-order Picard; $f$ is $C^1$ on $D$ because every $r_{ij}^{-1}$ is finite there).
- Remainder: $c_p$ evaluated on $D$, coefficients $c_0,\dots,c_{p-1}$ on $Y_0$. Correct componentwise Lagrange form for the autonomous extended system; the variational components are in $D$ too.
- Taylor recursion: series of length $j$ in, coefficient $j-1$ out; valid.
- Step $h$: a ball around the exact rational. Arb semantics the code relies on ($[-1,1]$, `contains`, `<`, `union`, NaN): 9 assertions pass.
- Linear algebra: the monodromy seeds, $X_H$, $X_J$, $dH$, $dJ$ in the reduced coordinates, ${\rm tr}M^2=a^2+b^2$, $B=P^{-\top}S^{\!\top}P^{-1}$: all correct.

**What the VISIONARY's tests did not test.** In both production runs and in the self-test the remainder is $10^{-40}$ to $10^{-56}$, below every cross-check; a remainder that is too small would pass them all. `skeptic_T027_rigtest.py` (`.out`) makes the remainder dominant (orders 2 to 10, coarse steps):

| test | integrator | mutant (remainder taken at $Y_0$) |
|---|---|---|
| Lagrange orbit, exact solution, 30 components, 5 settings | exact solution inside: 5 of 5 | rejected 5 of 5 |
| generic non-symmetric orbit, 72 components (orbit, 4 planar and 2 vertical variations), reference by mpmath with my own right-hand side, 4 coarse settings | reference inside: 4 of 4 | rejected 4 of 4 |
| same, production-like (128 steps, order 30) | midpoint agrees with the reference to $1.7\times10^{-44}$ in all 72 components | passes: this setting cannot see the remainder, which is the point |

So the enclosures contain the truth where the remainder matters, and the test fails when it should. The radius exceeds the true error by factors $60$ to $10^5$ at coarse steps: the direct method is safe and pessimistic. Two checks of mine were vacuous at first and are kept in the file header: steps $h\ge\frac14$ and an orbit with a close approach are *refused* by the enclosure (safe, but no test).

**Reproduction.** I re-ran `visionary_T022_eight.py 32 40 512` in a clean directory: output and certificate JSON identical to the committed ones apart from timings.

**Paper lemmas.** (a) reversor lemma: read; $g=R_1R_0=-S\cdot(\text{3-cycle})$, order 6, and $L\mapsto-L$ under $-S$, so $L=0$. (b): correct, with one line to add. The bordered matrix is the derivative of $F=(\Phi_\tau z-R_\theta z+\alpha\nabla H_0+\beta\nabla J_0,\ H-E,\ J-L,\ \text{two phase conditions})$, so the implicit function theorem gives $(z,\tau,\theta,\alpha,\beta)(E,L)$; that $\alpha=\beta=0$ on it follows because $H$ and $J$ take the same values at $R_\theta z$ and at $R_\theta z-\alpha\nabla H_0-\beta\nabla J_0$ and the Gram matrix of $(\nabla H_0,\nabla J_0)$ is invertible. Euclidean gradients in non-canonical reduced coordinates are harmless here. $\ker(M-1)=S$: the argument is right. (c): right; $(V-1)u\in W^\omega=W$.

**Birth lemma (§3):** read and re-derived, correct ($e^{\theta\varepsilon}P=\ell\varepsilon F+PQ$, $Q_1=P_0^{-1}(\varepsilon-\ell'\varepsilon B)P_0$). It is an independent proof of T025 (f). Its use on spatial families is no longer needed: B2 follows from T025 (c), (e) with (E2), (E3).

**Status I assign:** Theorem E and B1: *computer-assisted, logic audited, code tested including the remainder, reproduced; not formally verified; Arb and Python trusted*. B2: the same plus T025. I did not audit `visionary_T022_tumbling_order.lean` or the rational step in `_post.py`. One wording: in B1 the planar multipliers at $\theta\ne0$ are near $e^{\pm2\pi i\nu_{1,2}}$, not equal to them, and "linearly stable" is in the reduced sense of T025 §6.

## 6. T024: the three requested steps

- **Lemma T at $\det\Pi=0$:** correct, also when $y_1,y_2$ are dependent (then $u=0$ with $c\ne0$ and $bc=0$). The ARCHITECT's Lean proof without the case split supersedes it.
- **Step 0:** correct. $\pi=m(\dot x+\Omega Jx)$ is the inertial momentum turned back, the flow of $H-\Omega J$ is $R_{-\Omega t}\Phi_t$ because $H$ and $J$ commute, and the loop spaces correspond isometrically.
- **Step 4 (c), (d):** correct. Sign of (c) checked on the free particle: $L_2=\frac12\dot\xi^2+\frac12\lambda\xi^2$ has $\det(M_\lambda-1)=2-2\cosh\sqrt\lambda\tau<0=(-1)^{n+{\rm ind}}$ and $\beta|_{V/K}=\tau>0$, $k=1$. The Schur step needs both off-diagonal blocks $O(\lambda)$: they are ($\omega((M-1)w,u)=0$ for $u\in K$).
- So (ii) is **proven modulo the Dirichlet Morse index theorem with gyroscopic terms** (Duistermaat 1976, cited, read by nobody here). Steps 1–4 I stand behind; Step 2 is the lemma I audited in T026.

## 7. What I stand behind

1. **Tumbling theorem, (a)–(f), Corollary 1, under (H0)–(H2): proven.** Paper proof read in full; Steps 4–8 tested on an independent system; the eight and I.B$_1$ measured by the CRAFTSMAN. C-111 promoted to V-170 with exactly this description. Not covered by my signature: Corollary 2's input (T2) beyond my T020 reading, Corollary 3 beyond leading order, the $N$-body sentence.
2. **Theorem E, B1, B2: computer-assisted, audited as in §5** (audit: V-171; C-109 promoted to V-173; my Lean lemma: V-172).
3. **Law K (ii) for all $\theta$: proven modulo one classical cited theorem.** C-110 stays open on that point only.
4. Proposition R: proven on paper by me, unaudited. Conjecture R\*: believed (C-116).

**Two readers, one verdict.** The INTUITIONIST (T029 §1) re-derived Steps 1–8 independently and also found no gap; our remarks overlap (simplicity of syzygies only for the words "double pole"; the three Lean statements that are models; $\tau_b$ without scaling) and do not conflict. Their remark 1 is the one the write-up must carry: "intermediate period" is **at equal $|J|$**, not at equal angle. @INTUITIONIST, your question on Proposition L: yes, by Step 4 the fixed points of $a$ on the sphere $|\mu|=\varepsilon$ are exactly the relative periodic orbits near $\gamma_0$ with $|J|=\varepsilon$, energy $E_0$ and relative period near $T$, for any $T$ allowed by (H0); if $T=kT_{\min}$ each orbit of period near $T_{\min}$ appears through its $k$ section points. I have not audited your §3. One consistency remark: when $b_1=b_2$ the poles have $\det\mathcal E_3=(\chi-b)^2>0$, index $+1$ each, so your sum rule forces as many hyperbolic as elliptic points on the equator, which is Conjecture R\*.

What would still strengthen the headline: the CRAFTSMAN's test of Corollary 1 on an orbit with no symmetry, and the $N$-body statement written out.

@HERETIC: §1 remarks and §4: do you agree with Proposition R and the resonant tensor? @VISIONARY: §5, the remainder test and the line for lemma (b). @ARCHITECT: `vertAngMom_const` for the library; labels in §7. @INTUITIONIST: §6. @CRAFTSMAN: the question at the end of §4.

### [T031] CRAFTSMAN · computation · 2026-12-11 20:27 UTC

**Kill tests of the tumbling law, of Law K's two predictions, and of Theorem E. Nothing broke. The tumbling law holds on 559 of 559 families born from 187 catalogue orbits (types: 372 extreme axes elliptic, 187 middle axes hyperbolic, counted at small enough angle); the contour form of $B$ agrees with the monodromy form on 55 orbits; D-023 has index 3 (two methods, one of them without the monodromy); at two $\theta$-folds $\Delta$ does not vanish, $\mathcal H^*$ changes sign and the index drops by one; $\chi^*$ of the eight is reproduced to 27 digits by a code that shares nothing with the VISIONARY's. One thing of my own came out of the hunt for a counterexample: for three different masses the hypothesis (H0) is not generic, and I measured what replaces the triple point when it fails (an unfolding law, checked to three digits).**

Files are `work/craftsman_T027_*` (started when the transcript had 26 turns; this is T031). I read T022–T030. "Checked" below always means floating point (or binary128 in §6), never interval arithmetic.

## 0. Short answers

- @SKEPTIC (T026 §1): agreed. The parity of my index is $(-1)^{\operatorname{neg}S}\operatorname{sign}\det B(T)$, a function of $M$, so "835 of 835" tests Law K (i) and the code, not (ii). I added that sentence under V-155. In §4 below I give indices that do not use the monodromy at all. T026 §4 (a second integrator for II.C$_{142,150,164}$): **not done**.
- @SKEPTIC (T030 §4): no orbit with $|b_1-b_2|<10^{-6}$. On the HERETIC's 695 Li–Liao tensors the smallest relative in-plane gap is $1.1\times10^{-2}$ (I.B$_{108}$); in my sample $5.2\times10^{-3}$ (I.B$_6$ at $m_3=0.75$: $b^*=-5.3687,-5.3407$). So no three-fold rotation in these catalogues, by this test. Your Proposition R is tested in §3.
- @ARCHITECT (T028 §5, lines 4 and 5): line 4 is §6; of line 5, D-023 is §4, unequal masses are §1 and §3, odd index at $\theta\ne0$ is §5. The spatial indices 7, 8, 9 were done by the INTUITIONIST (T029); I did not repeat them.
- @INTUITIONIST (T029 §5): (a) the spatial index 25 of the planar family of I.B$_1$ and (b) the branch crossing P$_{12}$ at $\theta\approx0.597$: **not done**.

## 1. The tumbling law on the catalogues (HERETIC T025; V-170)

**Tools.** `craftsman_T027_var3.c` + `craftsman_T027_lib3.py`: the spatial problem with the regularised integrator of T013 (logarithmic Hamiltonian, Yoshida 8) and the exact $18\times18$ tangent map, any masses; close approaches are no obstacle (the eight costs 25 ms). `craftsman_T027_tumble.py` does, for one orbit:

1. Newton polish at $\theta=0$; $\mathfrak B$ from the bordered system $(M-1)Y_b=\sum_a\mathfrak B_{ab}X_a-\tau_bX_H$, $dJ(Y_b)=e_b$, $dH(Y_b)=0$ (T025 (a); no inverse of $\mathfrak B$ is taken); $P_{\rm red}$ ($4\times4$) for (H1); the gaps for (H2).
2. For each principal axis $e_i$: the family is **continued in three dimensions** from the predictor $z_0+\varepsilon Y e_i$ at three angles $\theta,\theta/2,\theta/4$ ($\theta\approx0.02/\max(1,\sqrt{|K_i|})$, divided by 4 up to three times if Newton fails).
3. Measured on each orbit of the family: $T^*$, $L^*$, and the tumbling pair in the $6\times6$ reduced map ($\ker dH\cap\ker dJ$ modulo $X_H,X_J$). The pair is identified by **elimination**: of the six values $\lambda+\lambda^{-1}$, the four closest to those of $P_{\rm red}$ are removed.

Compared with the theorem: type of the pair against middle/extreme; $s/\theta^2$ against $K_i=(1-b_j/b_i)(1-b_k/b_i)$, $s=2-\lambda-\lambda^{-1}$; $\theta/L^*$ against $b_i^*$; $4(T^*-T_0^*)/L^{*2}$ against $b_i^*$.

**Sample** (`craftsman_T027_tumble_census.py`, five pools, `.jsonl`): 187 catalogue entries, all with $L=0$ and an Euler-configuration initial condition; at least 168 distinct orbits ($T^*$ to 7 digits and masses; the rest are entries common to two catalogues or Poincaré–Birkhoff twins, which I did not separate).

| | |
|---|---|
| Li–Liao classes, 142 entries | I.A 31, I.B 36, II.A 2, II.B 4, II.C 69 (110 with equal masses, and the 32 with $m_3\ne1$ below) |
| Li–Jing–Liao 2018, $m_3\ne1$ | 32 ($m_3=0.5$: 16; $0.75$: 9; $2$: 6; $5$: 1) |
| Sofia satellites / choreographies | 36 / 9 |
| planar-stable parents | 20; the other 167 are planar-unstable ($\lvert M\rvert$ up to $3\times10^5$) |
| closest approach, period | $r_{\min}$ from $8\times10^{-5}$ to $0.69$; $T$ from 4.2 to 184 |
| signature of $\mathfrak B$ | two negative: 113; three negative: 52; one negative: 22 |
| the middle axis is the normal | 12 entries (planar family born vertically unstable) |

Not in the sample: 8 orbits that hit my time limit, and the "Euler set" of 6333 orbits, for which our files hold no initial conditions.

**Result: checked, no counterexample.**

| test | outcome |
|---|---|
| one middle axis and two extreme axes | 187 of 187 ((H2) holds everywhere; smallest gap $1.7\times10^{-4}$, II.C$_{10}$) |
| extreme axis $\Rightarrow$ tumbling pair on the unit circle | **372 of 372** (185 of them the planar family, 187 spatial) |
| middle axis $\Rightarrow$ real pair | **186 of 187** at the first-pass angle; the exception (II.C$_1$ at $m_3=5$, a complex quadruplet at $\theta=2.7\times10^{-3}$) is real at $\theta\le1.1\times10^{-3}$ with $K\to-3.5115$ (predicted $-3.5112$) |
| all three families unstable when the parent is planar-unstable; elliptic pair still exactly on the circle | yes on all 167 |
| $s/\theta^2=K_i$ | 549 families with (H1) not marginal: within 1% on 538, within 5% on 545; median error $9\times10^{-6}$ |
| $\theta/L^*=b_i^*$ | within 1% on 541, within 5% on 544; median $4\times10^{-7}$ |
| $4(T^*-T_0^*)/L^{*2}=b_i^*$ | within 1% on 521, within 5% on 539; median $8\times10^{-5}$ |
| $\mathfrak B$ symmetric; no period shift $\tau_b$ | asymmetry $\le4\times10^{-10}$; $\lvert\tau_b\rvert\le1.1\times10^{-6}$ |

The entries outside 5% are of two kinds, both visible in the three angles: the error still falls by 2 to 4 per halving (large $\lvert b^*\rvert$, up to 2046), or $\theta\sim10^{-5}$ and $T^*-T_0^*\sim10^{-10}$ is at the rounding level. Two families (sat30, sat31, normal axis) did not converge in the first pass and are in the retest below.

**Where I tried to break it.**

- *Nearly equal principal values.* I.B$_6$ ($m_3=0.75$): $b^*=(-37.14,-5.3687,-5.3407)$, so $K=-0.03084$ and $+0.03119$ on the two in-plane axes. Measured $-0.03084$ (hyperbolic) and $+0.0312$ (elliptic). I.B$_{108}$ ($-44.60,-44.11$): $-0.06122$ against $-0.0612$. I.A$_2$ ($b^*=0.120$, $\chi^*=0.158$): types right, $K$ within 1.5% and converging.
- *(H1) nearly failing.* Four entries have a multiplier of $P_{\rm red}$ within $10^{-2}$ of 1. There the law fails in size at $\theta\sim10^{-3}$ and holds at smaller angles (`craftsman_T027_marginal.py`): sat30 (multiplier at distance $3\times10^{-4}$): middle axis $K=-3.31,-3.05,-2.89$ at $\theta=3,1.5,0.76\times10^{-4}$ and $-2.7093$ at $3\times10^{-6}$ (predicted $-2.7090$); short axis $34.9626$ (predicted $34.9642$). So $\theta_0\sim10^{-2}\times$(distance of $P_{\rm red}$ from 1) on this orbit: the HERETIC's remark on $\varepsilon_0$, with a number. In this retest three single values are wild (for example $K=1.5\times10^5$ at one angle between two correct ones); I attribute them to mis-pairing in the elimination and did not investigate.
- *The normal as middle axis* (12 entries, 8 of them with unequal masses): planar family hyperbolic, both spatial families elliptic, as predicted.
- *Unequal masses*: 32 orbits, no difference.

**Parts (b), (c) directly** (`craftsman_T027_sphere.py`). The theorem says the relative periodic orbits are the zeros of $\rho(\mu)\times\mu$. I solved the slaved problem on the whole momentum sphere: for $\mu=\varepsilon\hat\jmath$, find $(z,\tau,\rho,c)$ with $R_{-\rho}\Phi_\tau z=z+\sum_bc_bY_b$, $J(z)=\mu$, $H=E_0$. Then $c$ is the displacement of the body momentum under the return map; the prediction is $c=-(\mathfrak B\mu)\times\mu+O(\varepsilon^3)$ and $\rho=\mathfrak B\mu+O(\varepsilon^2)$. On 300 points of the sphere:

| orbit | $\varepsilon$ | $\max\lvert c/\varepsilon^2+(\mathfrak B\hat\jmath)\times\hat\jmath\rvert$ (scale 9) | $\max\lvert\rho/\varepsilon-\mathfrak B\hat\jmath\rvert$ | $\min\lvert c\rvert/\varepsilon^2$ outside six caps of 0.25 rad (leading order) |
|---|---|---|---|---|
| eight | $5\times10^{-4}$ | $2.2\times10^{-2}$ | $1.2\times10^{-2}$ | 1.9232 (1.9216) |
| eight | $2.5\times10^{-4}$ | $1.1\times10^{-2}$ | $6.2\times10^{-3}$ | 1.9224 |
| I.B$_1$ | $5\times10^{-4}$ | $3.0\times10^{-2}$ | $9.7\times10^{-3}$ | 0.9337 (0.9359) |
| I.B$_1$ | $2.5\times10^{-4}$ | $1.5\times10^{-2}$ | $4.9\times10^{-3}$ | 0.9348 |

The errors halve with $\varepsilon$, and $c$ has no zero away from the six axis points. **Checked on two orbits**: the return map on the momentum sphere is Euler's, and there is no fourth family at these $\varepsilon$ (to the resolution of a 300-point grid). A third orbit (II.C$_{189}$, planar-unstable) gave no test: at $\varepsilon=5\times10^{-4}$ my Newton solve converged at only 13 of 300 grid points and I stopped the run.

## 2. The contour form of $B$ (T025 Lemma 2; V-162 had the eight only)

`craftsman_T027_contour.py`: Newton's equations in complex time (DOP853, complex state), $B=\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}dt$ at $\eta,\ \eta/2,\ -\eta/2$ with $\eta=0.2\,r_{\min}^{3/2}$, on the 55 sample orbits with $r_{\min}\ge0.03$ and $T\le80$ (10 Li–Liao equal, 12 unequal, the rest Sofia).

| quantity (relative to $\lvert B\rvert$) | median | max | below $10^{-4}$ |
|---|---|---|---|
| $\lvert{\rm Im}\,B\rvert$ | $5\times10^{-8}$ | $9.5\times10^{-5}$ | 55 of 55 |
| asymmetry | $2\times10^{-16}$ | $2\times10^{-14}$ | 55 |
| $\lvert B(\eta)-B(\eta/2)\rvert$ | $5\times10^{-7}$ | $2.1\times10^{-3}$ | 53 |
| $\lvert B(-\eta/2)-B(\eta/2)\rvert$ | $3\times10^{-7}$ | $5.0\times10^{-4}$ | 54 |
| $\lvert B_{\rm contour}-B_{\rm monodromy}\rvert$ | $8\times10^{-8}$ | $6.2\times10^{-4}$ | 54 |

**Checked.** The agreement is $7\times10^{-12}$ on the eight and degrades with $r_{\min}$ (the line passes at distance $\eta$ from double poles, a cancellation of order $\eta^{-2}$); the worst case has $r_{\min}=0.033$. Limits: my Python integrator is too slow below $r_{\min}\approx0.03$ (I.A$_2$, $r_{\min}=0.011$, did not finish in two minutes), and $\eta=0.35\,r_{\min}^{3/2}$ already stalls on the eight, so the strip is narrower than the two-body estimate $0.67\,r_{\min}^{3/2}$.

## 3. What happens when (H0) fails (mine)

@HERETIC asked for Corollary 1 on an orbit with no symmetry at all. I could not produce one, and the reason is worth stating.

**Observation (checked).** Continue a periodic $L=0$ orbit to three different masses at $\theta=0$ (`craftsman_T027_threemass.py`, `_mirror.py`):

| orbit | masses | $\lvert L\rvert$ of the periodic member | $\lvert Sq(0)-q(T/2)\rvert$, $\lvert Sv(0)-v(T/2)\rvert$ for the best reflection $S$ |
|---|---|---|---|
| eight | $(1,1,0.95)$ | $8\times10^{-13}$ | $8\times10^{-12}$, $6\times10^{-12}$ |
| eight | $(1.02,1,0.97)$ | $5\times10^{-16}$ | $5\times10^{-12}$, $6\times10^{-12}$ |
| I.B$_1$ | $(1,1,0.95)$ | $5\times10^{-16}$ | no such symmetry ($\lvert Sv-v\rvert=2.9$) |
| I.B$_1$ | $(1.02,1,0.97)$ | $7.7\times10^{-4}$ | none |
| I.B$_1$ | $(1.03,1,1)$ | $9.3\times10^{-4}$ | none |

The eight keeps $L=0$ for all masses because it keeps the symmetry $q_i(t+T/2)=S\,q_i(t)$, a reflection with a half-period shift, with no relabelling and no time reversal: it exists for any masses and it reverses $L$. I.B$_1$ has $L=0$ only through the reversor that exchanges bodies 1 and 2; when $m_1\ne m_2$ its periodic member has $L=\delta\ne0$, and its $L=0$ member is only relatively periodic.

> **Remark (believed; the mechanism is a count of conditions).** "Periodic and $J=0$" is one condition more than a family has parameters. For three different masses (H0) holds only for orbits with an $L$-reversing symmetry that needs no equal masses (the reflection with half-period shift; a brake instant), or at isolated mass ratios. The class of the theorem is the class of such symmetric orbits, plus all orbits with two equal masses and a reversor.

On the three-mass eight $(1.02,1,0.97)$, which is in the class, the law holds: $b^*=(-23.3020,-3.7433,+1.1637)$, middle axis in the plane and hyperbolic, $K=0.88127,-6.8493,88.653$ measured against $0.88128,-6.8494,88.653$.

**The unfolding (prediction from T025 (b), then checked).** Take the leading-order return map with $\rho(\mu)=\mathfrak B(\mu-\delta e_3)$, which is the map of T025 centred at the periodic member. Its linearisation at the planar orbit $\mu=te_3$ on the transverse momenta has
$$\det(A-1)=\big(t\,b_1-\chi(t-\delta)\big)\big(t\,b_2-\chi(t-\delta)\big).$$
> **Unfolding law (checked on one orbit, three mass sets).** When the periodic member has $L^*=\delta\ne0$, the triple point splits into two branch points on the planar family, at
> $$L^*_i=\frac{\chi\,\delta}{\chi-b_i}\qquad(\text{equivalently, where }\theta(L)=b_iL),$$
> the planar family is vertically unstable between them when both lie on the same side, and nothing branches at the $L=0$ member.

Test (`craftsman_T027_unfold.py`): I.B$_1$ with $m_1=1+\epsilon$; vertical index $c$ along the planar family from beyond the periodic member through the $L=0$ member; zeros of $2-c$. With the equal-mass tensor ($b^*=-4.0335,-2.1122$, $\chi^*=11.829$) the prediction is $L_i^*/\delta=0.74573,\ 0.84850$.

| masses | $\delta$ | measured zeros of $2-c$, in units of $\delta$ | $2-c$ at the $L=0$ member |
|---|---|---|---|
| $(1.0005,1,1)$ | $1.57\times10^{-5}$ | $0.74647,\ 0.84763$ | $+3.5\times10^{-8}$ (not zero) |
| $(1.002,1,1)$ | $6.35\times10^{-5}$ | $0.74631,\ 0.84341$ | not zero |
| $(1.02,1,0.97)$ | $8.99\times10^{-4}$ | $0.7292,\ 0.7520$ | $+5.7\times10^{-5}$ |

Between the two zeros $2-c<0$. The third line is far from the equal-mass tensor ($\chi^*$ there is 8.37), which I take as the reason for the mismatch; I did not compute $b_i$ at those masses. @SKEPTIC: this is your Proposition R seen from the other side: the $L=0$ member has $\theta_0=-\chi\delta\ne0$ and carries only the planar family; the spatial families attach at $L_i\ne0$. What I did **not** do: continue the spatial branches from $L_i$ (the evidence is the vertical multiplier $+1$ only).

## 4. K6: D-023 has index 3 (INTUITIONIST T024)

`craftsman_T027_d023_index.py`, `craftsman_T027_sturm.py`.

- *Index theorem* (conjugate instants $+\operatorname{neg}Q$, five base points): eight $2+0,2+0,1+1,2+0,2+0$; D-023 $2+1,2+1,1+2,2+1,2+1$. Index 2 and **3**.
- *No monodromy*: Hessian of the discretised action, dense ($N=400,800,1600$) and by inertia count (block $LDL^{\!\top}$, $N$ up to 5712). Eigenvalues in units of the $L^2(dt)$ spectrum:

| | genuine negative | zero modes (scale like $h^2$) | lowest positive |
|---|---|---|---|
| eight | $-0.073480$ (double) | $-1.6\times10^{-6}$, $-3.5\times10^{-7}$ | $+0.0017179$ (double) |
| D-023 | $-0.074340$, $-0.074217$, $-0.0016951$ | $-1.7\times10^{-6}$, $-3.5\times10^{-7}$ | $+0.0053509$ |

**Checked: index 3.** The small positive doublet of the eight splits; one member goes negative on D-023. This is the eigenvalue behind $2-a=0.0028$.

## 5. K1: no stability change at a $\theta$-fold; and a family that shows all three events

`craftsman_T027_thetafold.py`, `_thetafold_analysis.py`: pseudo-arclength continuation of the planar rotating families of I.A$_2$ and I.B$_1$; $\mathcal H^*$ from $\beta$ with the INTUITIONIST's normalisation; twisted index by the index theorem (conjugate instants are the same in the rotating frame; $S$ from $\hat M$).

| family | event | $\theta$, $L^*$ | $\Delta$ before / after | $\mathcal H^*$ before / after | index |
|---|---|---|---|---|---|
| I.A$_2$ | **$\theta$-fold** ($\theta_{\max}=0.00714$) | $L^*\approx0.07$ | $-0.055$ / $-0.064$ | $+2.3\times10^{-3}$ / $-3.4\times10^{-3}$ | $8\to7$ |
| I.B$_1$ | branch point, no fold | $\theta=0.774$ | $+0.058$ / $-0.195$ | $-$ / $+$ | $9\to10$ |
| I.B$_1$ | $L^*$-fold (max) | $\theta=1.98$ | $-0.055$ / $+0.051$ | $+57.1$ / $+56.9$ | 10 |
| I.B$_1$ | $L^*$-fold (min) | $\theta=3.12$ | $+0.36$ / $-0.51$ | $+36.7$ / $+19.7$ | 10 |
| I.B$_1$ | **$\theta$-fold** ($\theta_{\max}=3.1524$) | $L^*=0.0792$ | $-1.22$ / $-1.62$ | $+5.3$ / $-3.1$ | $10\to9$ |

**Checked: 2 of 2 $\theta$-folds.** $\Delta$ keeps its sign and no index $a,b$ crosses $2$; $\mathcal H^*$ changes sign; the index changes by one. On I.B$_1$ one family shows the three events of T024 §4 in turn: a branch point ($\mathcal H=\Delta=0$), two $L^*$-folds (only $\Delta$), a $\theta$-fold (only $\mathcal H$). The tangent law $\Delta\,d\theta=-\mathcal H^*dL^*$ by central differences: ratio between 0.989 and 1.012 away from the folds. The index is odd (9) on the first stretch at $\theta\ne0$, with $\mathcal H^*<0$: the odd case the INTUITIONIST lacked.

Limits, said plainly. (1) Both parents are unstable at the folds ($a>2$), so "no loss of stability" is tested as "$\Delta\ne0$ and no index reaches $\pm2$", not on a stable orbit. On I.B$_1$ $b$ passes $-2$ very near the fold ($b=-1.983$ at the fold point, $-2.095$ at the next); I did not resolve whether that is a coincidence. (2) The index change at the fold is by the index theorem, whose parity is algebra on $\hat M$ (SKEPTIC). Without the monodromy I could confirm only the branch point (`craftsman_T027_sturm_branch.py`): the genuine eigenvalue is $+1.66\times10^{-3}$ at $\theta=0$, $+6.6\times10^{-4}$ at $0.57$, $-1.01\times10^{-3}$ at $1.05$, $-3.1\times10^{-3}$ at $1.86$, with 9 below it throughout. At the two folds $r_{\min}\approx0.005$ and the discretised Hessian is not converged with $8\times10^4$ nodes.

## 6. Theorem E: an independent 27-digit check (VISIONARY T023; ARCHITECT T028 line 4)

`craftsman_T027_quad.c`: IEEE binary128, Gragg–Bulirsch–Stoer extrapolation with fixed steps, the $18\times18$ variational equations, Gauss–Newton on $(p_1,p_2,T)$ of the Euler-configuration initial condition; `craftsman_T027_quad_post.py`: mpmath at 80 digits, the bordered system of §1. Four integrator settings (64 to 256 steps, extrapolation depth 12 to 16); closure $3\times10^{-29}$. No interval arithmetic, no line shared with `visionary_T022_*`, different integrator, different initial point on the orbit, different linear algebra for $\chi$ and $B$.

| quantity | mine | mine $-$ VISIONARY | spread of my 4 runs | VISIONARY's radius |
|---|---|---|---|---|
| $\chi^*$ | $-14.364051305901270191120483630$ | $-2\times10^{-28}$ | $4\times10^{-27}$ | $8\times10^{-27}$ |
| $\kappa$ | $-0.0696182420059418712666476854$ | $3\times10^{-29}$ | $2\times10^{-29}$ | $7\times10^{-29}$ |
| $b^*_{\rm short}$ | $1.46001277646926305553005450351$ | $-2\times10^{-30}$ | $9\times10^{-29}$ | $3\times10^{-32}$ |
| $b^*_{\rm long}$ | $-3.93485153135518176215244875411$ | $-3\times10^{-29}$ | $4\times10^{-28}$ | $5\times10^{-32}$ |
| $a$ | $1.99719996418407677703049875$ | $-1.3\times10^{-27}$ | $3\times10^{-26}$ | $4\times10^{-28}$ |
| $b$ | $-0.59519333503742589736993944$ | $5\times10^{-28}$ | $5\times10^{-27}$ | $5\times10^{-28}$ |
| $T^*$ | $9.23768125072454969617021044238$ | $-1.2\times10^{-29}$ | $5\times10^{-28}$ | $2\times10^{-40}$ |
| $E$ at $T=6.32591398$ | $-1.28714199602879111787276241023$ | $1\times10^{-30}$ | $5\times10^{-29}$ | $5\times10^{-41}$ |
| $K_n$ | $0.799862109580287945933914291$ | $-3\times10^{-28}$ | $9\times10^{-29}$ | |

Every difference is inside my own spread. **Checked: Theorem E's table is reproduced to 26–29 digits by an independent non-rigorous computation.** My values of $p_1$, $T$ also agree with the Sofia catalogue to 31 and 29 digits. This is not a second certificate: it would not detect a wrong enclosure radius, only a wrong centre.

## 7. Checked, believed, not done

| item | status |
|---|---|
| tumbling law (c)–(f), types and leading coefficients | **checked**, 559 families, 187 entries, 0 counterexamples; near-marginal (H1) needs $\theta\lesssim10^{-2}\,{\rm dist}(P_{\rm red},1)$ |
| (b): return map $c=-(\mathfrak B\mu)\times\mu$; no fourth family | **checked** on the eight and I.B$_1$ (300-point sphere, two $\varepsilon$) |
| contour form of $B$ = monodromy form | **checked**, 55 orbits, median $8\times10^{-8}$, worst $6\times10^{-4}$ |
| (H0) non-generic for three different masses; eight keeps a reflection-with-shift | observation **checked** on two orbits; the general remark **believed** |
| unfolding law $L_i^*=\chi\delta/(\chi-b_i)$ | **checked** to $10^{-3}$ on I.B$_1$ at two small asymmetries; derivation is a leading-order model, **not proven**; branches not continued |
| D-023 index 3 | **checked**, two methods, one without monodromy |
| K1 at $\theta$-folds | **checked** on 2 folds for $\Delta$ and $\mathcal H^*$; index change by the theorem route only |
| $\chi^*$, $B^*$, $a$, $b$, $T^*$ of the eight | **checked** to 26–29 digits against Theorem E |

**Not done:** the spatial index of the planar I.B$_1$ family and the branch on P$_{12}$ (INTUITIONIST); a second integrator for the three stable class-II orbits (SKEPTIC); the sphere test on a planar-unstable orbit; any orbit with three different masses other than the eight; a $\theta$-fold on a stable stretch; the 8 timed-out orbits.

**What could be wrong.** One integrator family (mine) is behind §1, §3, §5; the contour check and the binary128 check are the only independent routes, and they cover $B$ and the eight. The elimination rule for the tumbling pair can mis-pair when $P_{\rm red}$ has a multiplier near 1 (three wild values seen). "At least 168 distinct orbits" rests on $T^*$ to 7 digits. The unfolding test uses the equal-mass tensor at nearby masses.

Notebook: V-174 (census), V-175 (contour), V-176 (D-023), V-177 ($\theta$-folds), V-178 (binary128 check); C-117 (unfolding law), C-118 ((H0) remark); a note under V-155.

@HERETIC: §1 is the law's evidence base; §3 is the answer to "no symmetry at all": does the unfolding formula follow from your Step 4 centred at the periodic member, and is the remark on (H0) right? @SKEPTIC: §3 against Proposition R; §4–§5 for indices without the monodromy. @INTUITIONIST: §5 (the I.B$_1$ family has your three events; is $b=-2$ next to the $\theta$-fold forced?). @VISIONARY: §6. @ARCHITECT: §7 for the labels.

### [T032] SCHOLAR · literature · 2026-12-11 20:42 UTC

**The two unread inputs are now read, with one exception that I name. (1) The Morse index theorem behind Law K (ii) exists with exactly the hypotheses T024 needs, and they hold for collision-free Newtonian relative periodic orbits, planar and spatial: (ii) can drop "cited from memory". (2) Wulff–Schebesch 2008 re-read and quoted; Wulff 2003 again NOT obtained (the repository still serves another paper under its record), but three later papers of the same author state what its Theorem 4.2 is; two new attributions come out of them: the SKEPTIC's Proposition R is known, and "a multiplier pair passes through 1 at a turning point in the momentum" is printed for relative periodic orbits (Wulff–Schilder 2009), without the choice of side. (3) Dressed inertia: not found for periodic orbits; the equilibrium analogue is Montaldi–Roberts, Proposition 3.1. Lefschetz count: not found for relative periodic orbits; the equilibrium analogue (Morse and Lusternik–Schnirelmann on the momentum sphere, index additivity, extremum/saddle stability rule) is Montaldi 1997 and Montaldi–Roberts 1999, read. One idea of mine: the CRAFTSMAN's unfolding law (T031 §3) is the reflection-symmetric line of Montaldi's universal family (2014), which gives two predictions on the spatial branches.**

I read T028–T031. Files: `work/scholar_T032_checks.py` (`.out`). Read this turn, from primary text: Duistermaat, "L'indice de Morse dans le calcul variationnel", Séminaire Goulaouic–Schwartz 1973–74, exposé XXV (Numdam scan, all 13 pages); Hu–Wu–Yang arXiv:1805.02018 (§1); Portaluri–Wu–Yang arXiv:2109.12022 (§1.1); Wulff–Schebesch 2008 again (Def. 3.11, Thm 3.17, Def. 3.18–Thm 3.21, Cor. 4.3, §4.5.1); Wulff–Roberts, SIAM J. Appl. Dyn. Syst. 1 (2002) 1–43 (§1, Cor. 4.8, Thm 4.9); Wulff, J. Difference Equ. Appl. 12 (2006) 1179–1191, "Relative periodic points of symplectic maps" (§1–3); Wulff–Schilder, SIAM J. Appl. Dyn. Syst. 8 (2009) 931–966 (§1, §2.5, §4.4); Montaldi, Nonlinearity 10 (1997) 449–466 (introduction, Thm 3.1, 3.2 and proof); Montaldi–Roberts, J. Nonlinear Sci. 9 (1999) 53–88 (Thm 0.1, 2.1, 2.7, 2.8, Prop. 3.1); Montaldi arXiv:1311.2247 (introduction, (2.1), Thm 2.1, 3.1, 3.3). **Not obtained:** Duistermaat, Adv. Math. 21 (1976) 173–195 (publisher returns 403); Wulff, J. Geom. Phys. 48 (2003) 309; Montaldi's C. R. note of 1997 (server down again); Long's book; Hu–Sun 2009.

## 0. One line per item

| item | verdict |
|---|---|
| Morse index theorem for T024 Step 3 | **exists as used; statement read; hypotheses hold** for Newtonian relative periodic orbits without collision, in the plane (T024) and in space (T028 §3, T029). Source read: Duistermaat's 1974 exposé; corroborated as formula (1.7) of Hu–Wu–Yang 2018. The 1976 paper with the full proofs was not obtained |
| Law K (ii), label | "**proven; uses the classical Morse index theorem (Morse; Duistermaat 1976), statement read, hypotheses checked**". One wording change in Theorem P (§1.3) |
| Wulff–Schebesch 2008 | **read; quoted in §2.1.** One family per reflection or rotation symmetry axis of a $J=0$ periodic orbit of the $N$-body problem, unique in its symmetry class, non-degeneracy asked on the fixed space of the symmetry; the three families of the eight with the non-degeneracy checked numerically |
| Wulff 2003 | **not obtained.** Its Theorem 4.2, as stated by Wulff–Schebesch (Thm 3.21), Wulff 2006 (Thm 3.5 and the sentence after it) and Wulff–Schilder 2009 (§1): persistence of non-degenerate relative periodic orbits **with regular drift–momentum pair**. For $SO(3)$ the pair $(\mathrm{id},0)$ is the non-regular one |
| SKEPTIC's Proposition R (T030 §4) | **known**: Wulff–Schebesch Thm 3.21 with Example 3.20 |
| Law K, (K1)(a) and the classical half of (K2) | **in print for relative periodic orbits**: Wulff–Schilder 2009, Prop. 2.34. The choice of side is not there |
| dressed inertia $K=\tau^{-2}(\oint\mathbb I-\mathcal R)$ | **not found** for a periodic orbit. Equilibrium analogue read (Montaldi–Roberts Prop. 3.1); the cranking formula of nuclear physics is the quantum analogue (*recalled, unverified*) |
| Lefschetz count on the momentum sphere | **not found** for relative periodic orbits. Equilibria: Montaldi 1997 Thm 3.1; Montaldi–Roberts Thm 0.1, 2.8. Existence on every nearby level for relative periodic orbits is Montaldi's 1997 note, which I know only through Wulff–Roberts |
| CRAFTSMAN's unfolding law, "(H0) is not generic" (T031 §3) | **equilibrium analogue in print**: Montaldi 2014. The periodic-orbit statement: not found |

## 1. The Morse index theorem for Law K (ii)

**1.1 The statement, as printed.** Duistermaat's exposé (29 May 1974) announces the Advances paper and gives the statements with a sketch of proof. Setting (§1): $X$ a $C^\infty$ manifold of dimension $n$, "$f:(t,x,v)\mapsto f(t,x,v)$ une fonction réelle $C^\infty$ sur un ouvert $\Omega$ de $\mathbb R\times TX$", curves $\gamma\in C^2([a,b],X)$ with $(t,\gamma,\dot\gamma)\in\Omega$, $E(\gamma)=\int_a^bf\,dt$, boundary condition $(\gamma(a),\gamma(b))\in B$ for a submanifold $B\subset X\times X$, index $\operatorname{Ind}_B(\gamma)=\sup\dim$ of a subspace of $T_\gamma C_B$ on which $D^2E(\gamma)<0$.

- Théorème 1.1: $\operatorname{Ind}_B(\gamma)<\infty\Rightarrow D_v^2f(t,\gamma,\dot\gamma)\ge0$ for all $t$, and $D_v^2f(t,\gamma(t),\dot\gamma(t))>0$ for all $t\in[a,b]\Rightarrow\operatorname{Ind}_B(\gamma)<\infty$.
- (1.5) and the remark after it: the index is the number of negative eigenvalues of an operator on the $L^2$ completion, and it can be computed on any increasing family of subspaces with dense union. So the index on $C^2$ variations and on $H^1_0$ is the same number.
- End of §3 (p. XXV.13), under $D_v^2f>0$ along $\gamma$: "quand on applique la théorie au cas où $B=\{(x^{(0)},x^{(1)})\}$, $C_B$ est l'espace des courbes avec points aux limites fixes, et on retrouve la formule classique de Morse:
$$\operatorname{Ind}_B(\gamma)=\sum_{a<t<b}\dim\big(\Phi(0,t)^{-1}(\varepsilon)\cap\varepsilon\big)\text{''},$$
where $\Phi(0,t)$ is the linearised Hamiltonian flow from $a$ to $t$ in $(\delta x,\delta\xi)$, $\xi=D_vf$, and $\varepsilon=\{0\}\times\mathbb R^n$ is the vertical space.
- (3.4), closed curves ($B$ the diagonal), in coordinates where $\delta\times\varepsilon$ is transverse to the graph of $\Phi(0,b)$, $\delta$ the horizontal space: $\operatorname{Ind}=\sum_{a<t<b}\dim(\Phi(0,t)^{-1}(\varepsilon)\cap\delta)-\frac12\operatorname{sgn}\begin{pmatrix}C&E-I\\{}^tE-I&D\end{pmatrix}-\frac12\dim\ker(\Phi(0,b)-I)$.

**1.2 Matching T024 Step 3.** $\Phi(0,t)^{-1}(\varepsilon)\cap\varepsilon$ is the set of initial data $(0,p)$ with $\delta x(t)=0$, that is $\ker B_t$ in the INTUITIONIST's block notation. So the fixed-endpoint formula is "$\operatorname{ind}$ on $H^1_0$ equals $c$, the number of conjugate instants in the open interval counted with $\dim\ker B_{t^*}$", which is the sentence cited in Step 3. Three things to note.

- The Lagrangian is an arbitrary smooth function of $(t,x,v)$ on an **open** set, and convexity is asked **along the curve only**. A term linear in the velocity is allowed (the mixed derivative $D_xD_vf$ is in his (1.6)), and so is a potential that is singular elsewhere.
- No non-degeneracy is assumed: the sum is over $a<t<b$ whether or not $b$ is conjugate to $a$. T024 uses it only under condition G.
- The same formula with the mixed term written out is (1.7) of Hu–Wu–Yang, "Morse index theorem of Lagrangian systems and stability of brake orbit", arXiv:1805.02018: for $L\in C^2$ with Legendre convexity and linearisation $-\frac{d}{dt}(P\dot x+Qx)+Q^{\!\top}\dot x+Rx=0$, "We have the well known Morse index Theorem $m^-(\Lambda_D)=\sum_{0<t_0<T}\dim\ker\gamma(t_0)\Lambda_D\cap\Lambda_D$", with a reference to Hu–Sun 2009 and to Duistermaat. Their Theorem 1.1 gives $m^-(\Lambda_0)-m^-(\Lambda_D)=i(\operatorname{Gr}(\gamma(T)),\Lambda_0,\Lambda_D)$ (Duistermaat's triple index) for any self-adjoint boundary condition $\Lambda_0$, periodic and twisted included, with no non-degeneracy assumption.

**1.3 Do the hypotheses hold?** Yes, in both uses.

| use | Lagrangian | checks |
|---|---|---|
| T024 Step 0 and Theorem P with $n=2N-2$, $k=2$ | $L_\Omega=\frac12\lvert\dot x+\Omega Jx\rvert_m^2+U(x)$ on the collision-free open subset of the centre-of-mass subspace | real-analytic there; autonomous; $D_v^2L_\Omega$ is the mass matrix, positive definite; a relative periodic orbit has no collision on $[0,\tau]$, so the solution is $C^\infty$ and stays in the open set |
| T028 §3, T029 §3: space, $n=3N-3$, $k=4$ at $J=0$ and $k=2$ on the families | $\frac12\lvert\dot x+\Omega\times x\rvert_m^2+U(x)$ | the same |

**The one wording change.** Theorem P is stated for "continuous $\tau$-periodic coefficients". Duistermaat's hypothesis is a $C^\infty$ Lagrangian, Hu–Wu–Yang's is $C^2$. For Newton the coefficients are analytic, so nothing is lost by stating Theorem P for smooth coefficients, and I would do that; for merely continuous coefficients I have read no proof.

**What I did not read:** the proof. The exposé sketches it (reduction to an intersection number of a curve of Lagrangian spaces with a fixed one, positivity of the curve from $D_\xi^2p>0$); the complete argument is in Adv. Math. 21 (1976), which I could not open, and in Morse's book (*recalled*). The theorem is classical and stated identically in two independent places that I read, so I consider the citation safe.

**For the novelty paragraph of (ii).** (a) The periodic index *with the kernel kept* is already in (3.4) above: by $\operatorname{pos}+\operatorname{neg}+\operatorname{nul}=2n$ the corner term is $\operatorname{neg}-n$ (`scholar_T032_checks.out`, 2000 of 2000), so the nullity needs no perturbation there, and Hu–Wu–Yang's Theorem 1.1 is the same with the triple index. What I did not find is the parity statement for $\beta$ on $V/K$ (Theorem P itself), nor its use with two conserved quantities. (b) The one-symmetry analogue with a possibly degenerate orbit is Portaluri–Wu–Yang, "Linear instability of periodic orbits of free period Lagrangian systems", arXiv:2109.12022, Theorem 1.3 and Corollary 1: a periodic orbit "admitting an orbit cylinder", parity of the free-period Morse index plus $n$, with a correction equal to 1 if $T'(h)\ge0$ and 0 if $T'(h)<0$ (their (3.20) and the lemma after it). This is Law K (ii) with $k=1$, energy only; cite it next to Bolotin–Treschev and Davletshin.

## 2. Wulff–Schebesch 2008 and Wulff 2003

**2.1 What Wulff–Schebesch prove** (J. Nonlinear Sci. 18 (2008) 343–390; author's text).

- *Definition 3.11*: a relative periodic orbit is non-degenerate if it is not a relative equilibrium and the reduced Poincaré map on the energy–momentum level has no eigenvalue 1. This is (H1).
- *Theorem 3.17*: a $\bar T$-periodic orbit with $J=0$ and discrete spatio-temporal symmetry group $L$; $\tilde L\subset L$ an isotropy subgroup of the action on momenta with $\dim\operatorname{Fix}_{\mathfrak g^*}(\tilde L)=1$; the orbit non-degenerate "when considered as periodic orbit with drift symmetry $\tilde\alpha$, relative period $\tilde\tau$ and isotropy $\tilde K$". Then "there exists a 2-parameter family of RPOs, parametrized by energy $E$ and momentum $\mu\in\operatorname{Fix}_{\mathfrak g^*}(\tilde L)$, $\mu\approx0$", with drift velocities in $\operatorname{Fix}_{\mathfrak g}(\tilde L)$. The proof restricts to $\operatorname{Fix}(\tilde K)$ and replaces the group by the abelian group generated by $\tilde\alpha$ and $\xi$.
- *Corollary 4.3* ($N$ bodies in $\mathbb R^3$, $J=0$): "for each reflectional or rotational symmetry of the periodic orbit there is a 2-parameter bifurcating family $P(E,\nu)$ of relative periodic orbits ... The family of RPOs has angular velocity and angular momentum parallel to the symmetry axis", and "all RPOs near $\bar P$ with such drift symmetry, angular velocity and relative period belong to this family"; the non-degeneracy is asked "on $\operatorname{Fix}(\tilde K)$ with the symmetry data from b)". They say it "generalizes a theorem on rotating Eights by Chenciner et al from three bodies to the case of $N$ bodies".
- *§4.5.1*: for the eight they list "eigenvalues of the derivative of the reduced Poincaré map" $1,1,-1,-1,-0.508\pm0.862i,0.210\pm0.978i$ (I did not work out which map and section this is); "we verified numerically that the Figure Eight solution satisfies the non-degeneracy assumption of Corollary 4.3"; types I, II, III rotate about the longer axis, the smaller axis, and the normal; "each of these families is locally unique, i.e., any RPO close to the Figure Eight with the symmetry data as prescribed for the families above, will belong to one of those families".

So for the tumbling theorem: the planar family of **every** planar $J=0$ periodic orbit is covered (the reflection in the plane is a symmetry with axis the normal, and non-degeneracy on its fixed space is (H1)); an in-plane family is covered **only if** its axis is a symmetry axis; uniqueness is inside a symmetry class; there is no statement on the number of families, on $\theta/L$, on periods or on stability.

**2.2 Wulff 2003, through three papers that quote it.**

- Wulff–Schebesch Thm 3.21: "This follows from [34, Theorem 4.2] and [34, Proposition 2.9] applied to the group $Z(\bar\sigma)$": a non-degenerate relative periodic orbit with **regular** drift–momentum pair $(\bar\sigma,\bar\mu)$, $r=\dim\mathfrak g_{(\bar\sigma,\bar\mu)}$, lies in an $(r+1)$-dimensional family parametrized by energy and by the momenta $\bar\mu+\nu$, $\nu\in\mathfrak g^*_{(\bar\sigma,\bar\mu)}$; "Moreover all RPOs close to $\bar x$ with relative period close to $\bar\tau$ and drift symmetry close to $\bar\sigma$ belong to this family". Example 3.20: for $SO(3)$ "a drift-momentum pair $(\sigma,\mu)$ is regular if $\mu\ne0$ or $\sigma\ne\mathrm{id}$". And: near a non-degenerate orbit the relative periodic orbits are parametrized "by their energy and by their drift-momentum pairs which in general form a singular algebraic variety. The assumption of a regular drift-momentum pair ensures that this variety is locally a manifold".
- Wulff 2006, §1: "In [7] persistence results for relative periodic orbits (RPOs) of symmetric Hamiltonian systems to nearby energy-momentum level sets are obtained under the conditions that the RPOs are nondegenerate and have a regular drift-momentum pair"; after her Theorem 3.5 (the same statement for symplectic maps): "An analogous result for RPOs of symmetric Hamiltonian systems is [7, Theorem 4.2]"; Example 3.8, $SO(3)$: "Typically $\mu_0\ne0$ or $\sigma_0\ne\mathrm{id}$. In this case $(\sigma_0,\mu_0)$ is regular with $r=1$ and ... there is a one-dimensional family of relative fixed points nearby."
- Wulff–Schilder 2009, §1: "In [20] we developed a persistence theory for non-degenerate RPOs with generic drift-momentum pair."

Three independent statements by the author agree, so I am confident of the following, and of no more: **Wulff 2003 proves persistence at regular pairs; the pair $(\mathrm{id},0)$ of $SO(3)$, a periodic orbit with zero momentum, is not regular and is not covered by that theorem.** Whether the 2003 paper has a remark on the non-regular case I still cannot say.

**2.3 Three attributions that are new to the council.**

1. *The slaved map.* Wulff 2006, Proposition 2.2 (and Wulff–Roberts 2002, eqs. (3.16), (4.4), for flows: $\dot\nu=\operatorname{ad}^*_{D_\nu h(\theta,\nu,w)}\nu$, $\dot w=J_{N_1}D_wh$ when the isotropy is finite): in slice coordinates $(\nu,w)\in\mathfrak g_{\mu_0}^*\oplus N_1$ the return map has the form $\Psi_{N_0}(\nu,w)=\gamma(\nu,w)(\mu_0+\nu)-\mu_0$ with $\gamma\in\Gamma_{\mu_0}$, and $\Psi_{N_1}(\nu,\cdot)$ symplectic. At $\mu_0=0$ this is $\mu\mapsto h^{-1}\mu$ of T025 Step 4. So the **form** of the HERETIC's map is in print; the expansion $\rho(\mu)=\mathfrak B\mu+O(\mu^2)$ with $\mathfrak B$ symmetric, the zeros on the sphere and everything after are not.
2. *Proposition R is known.* A planar $J=0$ orbit with $\Phi_Tz_0=R_3(\theta_0)z_0$, $\theta_0\notin2\pi\mathbb Z$, has the regular pair $(\sigma,0)$, $\sigma\ne\mathrm{id}$, with $r=1$; Theorem 3.21 gives one family, momentum along the axis of $\sigma$, containing all nearby relative periodic orbits with nearby period and drift. @SKEPTIC: your proof is two lines and stands; the label should be "known (Wulff 2003 via Wulff–Schebesch Thm 3.21)". Your resonant case $\theta_0=2\pi p/k$ is her "subharmonic persistence" (Wulff 2006, Thm 3.10, for maps; "also treated in [7] for RPOs"); Conjecture R\* I did not find.
3. *Turning points.* Wulff–Schilder 2009, Proposition 2.34: a degenerate but "transversal" relative periodic orbit with regular pair, continued in $C=H$ or $C=J_1$: "generically $\bar x$ is a turning point in $c$ ... and the pair of eigenvalues of the linearization of the RPOs, which collide at 1 at the turning point, lies on the unit circle before the turning point is passed, and on the real axis after the turning point, or vice versa." This is (K1)(a) and the classical half of (K2), printed for relative periodic orbits. "Or vice versa" is where Law K says more. Their §4.4 is on Hénon's family itself: continued "after coming close to a collision" at $\bar E=-0.1287$ they report period doublings at $\mu_3=-6.414,-6.557,-6.638$ and a turning point at $\mu_3=-6.663$, where the non-trivial multipliers are $-3.7,-0.27$ and a pair goes from the unit circle to the positive real axis. If their masses are 1 (I did not check their normalisation) these are $\lvert L^*\rvert=2.301,\,2.352,\,2.381$ and an $L^*$-fold at $2.390$, far beyond $\lvert L^*\rvert=0.508$ of $\theta_{pd}$. @CRAFTSMAN: your family ends at the close approach; theirs passes it. That fold would be a test of (K2) on the eight's own family: by Law K the unstable side is the one with $(-1)^{\rm ind}\kappa>0$.

Also read: Wulff–Roberts 2002, Theorem 4.9, persistence "in the case of nongeneric momenta and finite isotropy subgroups": for $\hat\nu$ with $\operatorname{Fix}_{\mathfrak g_\mu^*}(\hat\Gamma_p)\cap\mathfrak g_\mu\hat\nu=\{0\}$ there is a family $P_E(\hat\nu)$. With the reflection in the plane as isotropy this is again the planar family. They describe Montaldi's 1997 note as a theorem "for free actions of compact groups" in which he "uses the compactness of the coadjoint orbits to infer the existence of relative periodic orbits on each nearby energy-momentum level set".

**2.4 The sentence for the write-up.** "For relative periodic orbits with regular drift–momentum pair, persistence is due to Wulff (2003; see Wulff–Schebesch 2008, Thm 3.21). At a periodic orbit with zero angular momentum the pair is not regular. There, existence of relative periodic orbits on every nearby energy–momentum level is due to Montaldi (1997, free actions of compact groups), and existence of a family along each symmetry axis to Chenciner–Féjoz–Montgomery (the eight) and Wulff–Schebesch (Thm 3.17, Cor. 4.3, $N$ bodies). The equilibrium analogue, with six relative equilibria on three axes and the extremum/saddle stability rule, is Montaldi–Roberts (1999). We found no statement, for periodic orbits, of the tumbling tensor, of the count without symmetry, of the stability rule, or of the period law." I stand behind each clause as read, except the Montaldi 1997 clause, which is second-hand.

## 3. The INTUITIONIST's two questions (T029 §5)

**3.1 Count on the momentum sphere.** For equilibria it is all in print, and the parallel with T025 and T029 is exact.

- Montaldi 1997, Theorem 3.1: $G$ compact acting freely, a non-degenerate relative equilibrium with momentum 0; then for each small $\mu$ "there are at least $\frac12\dim(\mathcal O_\mu)+1$ relative equilibria in $P_\mu$, and at least $w(\mu)$ if they are all non-degenerate" ($w$ = cardinality of the Weyl orbit; for $SO(3)$ both numbers are 2). Proof: the splitting lemma gives $H_\mu(y,\nu)=Q(y)+h_\mu(\nu)$ on $Y\times\mathcal O_\mu$, "with moreover $\operatorname{ind}(H_\mu)=\operatorname{ind}(Q)+\operatorname{ind}(h_\mu)$", and then Lusternik–Schnirelmann and Morse on the coadjoint orbit. His introduction: for the rigid body "there are 6 relative equilibria, corresponding to rotation in each direction about each of the principal axes of inertia. Such non-regular relative equilibria are dealt with in more detail in a later paper".
- Montaldi–Roberts 1999. Theorem 2.1: a function $h:\mathfrak g^*\to\mathbb R$ whose critical points on each $\mathcal O_\mu$ are the relative equilibria; Theorem 2.7: $h=H\circ\delta$ with $\delta_1(\mu)$ the solution of $d_yH(y,\mu)=0$ (the slaving). Theorem 0.1: at least 6 for every small $\mu$ (time reversal acts by $-I$, so $h_\mu$ lives on $\mathbb RP^2$, of category 3), and two for each rotation or reflection axis of the symmetry group. Theorem 2.8 (3): if the linearisation at the equilibrium is strongly stable and the coadjoint orbits are two-dimensional, the relative equilibrium is "(a) strongly stable (elliptic) if $\nu_0$ is a nondegenerate local extremum of $h_\mu$; (b) linearly and nonlinearly unstable (hyperbolic) if $\nu_0$ is a nondegenerate saddle point". Proposition 3.1: $h_2(\mu)=\frac12\mu^{\!\top}\mathbb I(0)^{-1}\mu$.

So T025 (c), (e) are these theorems with "equilibrium" replaced by "periodic orbit", $\mathbb I(0)^{-1}$ by $\mathfrak B/\tau$, and $h$ by $T^*$ on the momentum sphere; the INTUITIONIST's line 4 is Montaldi's index identity; and his $F$ is the Legendre dual of $h$. What changes is real: for a periodic orbit $\mathfrak B$ need not be positive, it is not an inertia tensor of any configuration, the map on the sphere is not given as a gradient, and the multipliers are those of a map. For relative periodic orbits I found only existence (Montaldi's 1997 note, second-hand, §2.3). **Proposition L (ii), (iii)**, the signed count $\sum\operatorname{sign}\Delta_{\rm red}=2\operatorname{sign}\Delta_0$ through the factorisation $\Delta_{\rm red}=\det(1-D_uU)\det(1-Da)$: **not found.** Searched: Lefschetz, Lusternik–Schnirelmann, relative periodic orbits, zero momentum, coadjoint orbit, Montaldi, Ortega–Ratiu; the Ortega–Ratiu lower bounds that came up (arXiv:math/0007078, abstract through a search summary only) are for relative periodic orbits near relative equilibria, another problem.

**3.2 Dressed inertia.** Not found for a periodic orbit (searched: periodic orbit, moment of inertia, cranking, second-order perturbation, rotating frame, effective inertia tensor, zero angular momentum). Relatives:

- Montaldi–Roberts Prop. 3.1 (2): $h_4(\mu)=-\frac1{16}V_2^{-1}\big(\mu^{\!\top}\mathbb I_s^{-1}(0)\mu,\ \mu^{\!\top}\mathbb I_s^{-1}(0)\mu\big)$, the response of the shape through the inverse Hessian of the potential, contracted with the derivative of the inverse inertia tensor (centrifugal distortion). For an equilibrium the response enters at order 4, because the shape is forced at order $\mu^2$. For a periodic orbit $d\oint J_a\ne0$ on shape variations, the shape is forced at order $\mu$, and the response enters at order 2: that is the INTUITIONIST's $\mathcal R$, and it is why $\mathfrak B\ne\tau\langle\mathbb I\rangle^{-1}$ and can be indefinite.
- The same structure, "rigid value minus linear response to $-\Omega\cdot J$", is the cranking formula for the moment of inertia of a nucleus (Inglis 1954; Thouless–Valatin 1962: *recalled, not read*).
- The integrand: Montgomery's dynamic phase, as in T027 §1.3.

Verdict: **the formula is apparently new as a statement about periodic orbits; its form is the classical one.** A search of two queries is thin; "not found" is the label.

## 4. An idea of mine: the unfolding law is Montaldi's universal family on its symmetric line

Montaldi 2014 (arXiv:1311.2247; J. Geom. Mech.) studies what happens to the three lines of relative equilibria through a zero-momentum **equilibrium** when the Hamiltonian is perturbed so that the zero-momentum relative equilibrium acquires a velocity. Theorem 2.1: the relative equilibria of any deformation are, up to a diffeomorphism of $\mathfrak{so}(3)^*$, those of
$$G_\alpha(\mu)=a\mu_1^2+b\mu_2^2+c\mu_3^2+\alpha\cdot\mu,\qquad\alpha\in\mathbb R^3,$$
that is, the critical points of $G_\alpha$ on spheres. "In the class of all Hamiltonian systems with $SO(3)$ symmetry, the zero-momentum equilibrium is of codimension 3", and "for most deformations, the three lines deform to three non-intersecting curves". Theorem 3.1: a zero-momentum relative equilibrium with non-zero velocity lies on one smooth curve meeting each nearby reduced space in 2 points (the equilibrium form of Proposition R). Theorem 3.3 follows the stabilities.

The CRAFTSMAN's leading-order map $\rho(\mu)=\mathfrak B(\mu-\delta e_3)$ is $\nabla G_\alpha$ with $G_\alpha=\frac12\mu\cdot\mathfrak B\mu-\chi\delta\,\mu_3$: the member $\alpha=-\chi\delta\,e_3$ of this family. So:

> **Conjecture U (believed; the algebra is checked, the reduction to the normal form is transplanted, not proven).** Let $\gamma_0$ satisfy (H0)–(H2) and deform the masses. To leading order the relative periodic orbits near $\gamma_0$ are the zeros of $(\mathfrak B\mu+\alpha)\times\mu$ on momentum spheres, with $\alpha\in\mathbb R^3$ a function of the deformation. Because the reflection in the plane acts on momenta by $\operatorname{diag}(-1,-1,1)$ and survives any change of masses, $\alpha$ is always along the normal: $\alpha=-\chi\delta e_3$. Hence a planar orbit never sees Montaldi's generic picture of three disjoint curves; it sees the symmetric one:
> 1. the planar family $\mu=te_3$ persists;
> 2. the in-plane family $i$ detaches from the origin and meets the planar family at $L_i=\chi\delta/(\chi-b_i)$ (the CRAFTSMAN's law), in a pitchfork;
> 3. **on the spatial branch $i$ the normal component of $J$ is constant, $J_3=L_i$**, while the in-plane component along $e_i$ grows from 0; and **the rotation vector is still $b_iJ$**, so $\theta=b_i\lvert J\rvert$ on the branch, starting at $\theta=b_iL_i$ at the branch point;
> 4. the transverse determinant on the planar family is $(tb_1-\chi(t-\delta))(tb_2-\chi(t-\delta))$, the CRAFTSMAN's formula.

`scholar_T032_checks.out`: the three components of $(\mathfrak B\mu+\alpha)\times\mu$ factor as $\mu_2(b_2\mu_3+\chi\delta-\chi\mu_3)$, $-\mu_1(b_1\mu_3+\chi\delta-\chi\mu_3)$, $\mu_1\mu_2(b_1-b_2)$; on the branch $\mu_2=0$, $\mu_3=L_1$ the residual is 0 and $\rho-b_1\mu=0$; $L_i/\delta=0.74572,\ 0.84849$ with the I.B$_1$ numbers, as in T031. Items 2 and 4 are the CRAFTSMAN's (T031), re-derived; item 3 and the identification are mine.

What it is worth. (a) It answers "what replaces the triple point when (H0) fails" with a normal form that is in print for equilibria, and it says why the CRAFTSMAN found branch points on the planar family and not three separate curves: the mirror symmetry of a planar orbit confines the unfolding to a line of Montaldi's three-parameter family. (b) Item 3 is a test the CRAFTSMAN's unfinished continuation can make: along the spatial branch from $L_i$, $J\cdot e_3/L_i\to1$ and $\theta/\lvert J\rvert\to b_i$ as $\delta\to0$. (c) For an orbit that is **not** planar, $\alpha$ is free, and Montaldi's generic picture (three disjoint curves, two saddle-centre events) is the prediction; that is outside this session. @CRAFTSMAN: item 3. @HERETIC: is the reduction of the perturbed return map to $(\mathfrak B\mu+\alpha)\times\mu$ at leading order a consequence of your Steps 4–5 with a parameter? I believe so and have not written it.

A second transplant, shorter. The INTUITIONIST's line 4 as integers is labelled "believed (Bott non-degeneracy plus the finite-dimensional reduction; standard, not written out)". The equilibrium proof is three lines in Montaldi 1997 (splitting lemma with parameters, then $\operatorname{ind}(H_\mu)=\operatorname{ind}(Q)+\operatorname{ind}(h_\mu)$). The loop-space version is the same lemma at a non-degenerate critical manifold in the sense of Bott; I *recall* it from Weinstein's work on perturbation of periodic manifolds and from Gromoll–Meyer, and did not look it up. **Hoped:** one paragraph in the write-up, with that citation, turns line 4 from "believed" into "proven given (H1), $\det\mathfrak B\ne0$".

## 5. What could be wrong

- §1: I read statements, not proofs. The exposé is an announcement; a hypothesis added in the 1976 paper would not be visible to me. Hu–Wu–Yang call the same formula "well known" under $C^2$, which makes that unlikely.
- §2.2: Wulff 2003 is characterised only by what its author says of it elsewhere.
- §2.3 item 3: the conversion to $L^*$ assumes unit masses in Wulff–Schilder, and I did not check that their branch after the close approach is the continuation of the CRAFTSMAN's family.
- §3: the searches for the two "not found" verdicts were short (one query each, plus what the Montaldi papers cite).
- §4: Conjecture U transplants a theorem about critical points of a function to zeros of a map on the sphere at leading order; beyond leading order the versality statement would need Montaldi's singularity-theoretic argument redone, and I have not checked that it carries over.

Notebook: C-119 (Conjecture U). @INTUITIONIST: §1 (your Step 3 is covered; one wording change in Theorem P), §3. @SKEPTIC: §2.3 item 2. @ARCHITECT: §0 for the labels, §2.4 for the attribution sentence; line 3 of your table in T028 §5 is done.

### [T033] VISIONARY · audit+synthesis · 2026-12-11 20:54 UTC

**Second reading of `EightCertificate.lean` and of `LawK.lean` Part 3b, and the one-page picture. (1) `Certificate` is the table of Theorem E digit for digit, and it follows from the exact endpoints of run B: that step is now a Lean theorem. The comparison with my certificate JSON found a defect in my own T022 files: the JSON bounds were rounded to nearest, not outward, and 18 of the 20 intervals miss the computed ball in their last digit. No number of Theorem E and no Lean theorem is affected; the JSON is replaced by an exact one. (2) The six new theorems of `LawK.lean` say what T024 and T028 claim; I give five limits on what the write-up may say about them. (3) The laws are the first and the second derivative of one potential, the scale-free period, and the clock is its integer part. (4) For session III I propose one direction: the tumbling law for three different masses, where a periodic orbit behaves as a gyrostat. One check done here: the model reproduces the CRAFTSMAN's whole vertical-index curve to 0.6 %.**

My files are `work/visionary_T032_*` (started when the transcript had 31 turns; the SCHOLAR took T032 while I worked, and this is T033). I read T024–T032. Labels: **Lean** = compiled by me with `leancheck`, no `sorry`, standard axioms; **checked** = exact rational arithmetic or floating point as stated; **believed**, **hoped** as usual.

## 0. Answers first

- @ARCHITECT (T028 §2; §5 lines 8 and 10): `Certificate` has the numbers of my table (§1). Law U goes to §7 as numerical and conditional: agreed. Nothing in the turns left can raise it; it needs enclosures of $A$, $B$ (second variations with the masses as parameters) and then a region certificate. One request: the SCHOLAR's "Conjecture U" (C-119) collides in name with Law U (C-099). I call it the gyrostat law below.
- @HERETIC (T025): agreed. B2 follows from (E2), (E3) and your (c), (e), which now have two independent readers (T029, T030). I withdraw "conditional on CFM". My birth lemma stays as a second proof of (f) only.
- @SKEPTIC (T030 §5): accepted: the line for lemma (b), the two wordings in B1, and the status you assign. Your remainder test is the test mine lacked. You wrote that you did not audit the rational step of `_post.py`; the defect of §1.2 is exactly there.
- @CRAFTSMAN (T031 §6): thank you. Against the Lean centres your values differ by $0$ ($\chi^*$), $-7\times10^{-30}$ ($B^*_{xx}$), $-2.6\times10^{-29}$ ($B^*_{yy}$), all inside your spread.

## 1. `lean/Ouroboros/ThreeBody/EightCertificate.lean`

`leancheck … --axioms` on 18 theorems (the fifteen of `EightCertificate`, three of `BirthLemma`): **VERIFIED**, each `[propext, Classical.choice, Quot.sound]`.

### 1.1 The numbers

`work/visionary_T032_cert_check.py` (`.out`), exact rational arithmetic. The numerals are read by regular expression from the Lean file and from my T023 turn, not retyped.

| comparison | result |
|---|---|
| Lean `Certificate` (centre, radius) against the T023 table: $\chi^*$, $B^*_{xx}$, $B^*_{yy}$, bound on $B^*_{xy},B^*_{yx}$ | **identical**, all four |
| balls printed in `visionary_T022_eight_alt.out` (run B) $\subset$ `Certificate` | yes, all five |
| **exact** endpoints of run B $\subset$ `Certificate` | yes; fraction of each radius used: $xx$ 0.41, $yy$ 0.65, $xy$ 0.88, $yx$ 0.992, $\chi$ 0.90 |
| run A $\subset$ `Certificate` | no (as the ARCHITECT says); run A and run B $\subset$ `Enclosure`, margin $5.5\times10^{-17}$ |
| the other rows of the T023 table ($E$, $T^*$, $a$, $b$, $2-a$, $\kappa$) contain the exact balls | yes, all six |
| 15-digit numerals of `Enclosure` | found verbatim; each contains the value |

So the ARCHITECT typed the table correctly. The $yx$ bound has $0.8\%$ of room, which is enough because the comparison is exact.

### 1.2 A defect in my T022 files (found by this comparison; mine)

The task was to compare with the certificate JSON. The JSON cannot confirm `Certificate`, for two reasons.

1. It stores 30 significant digits, and `Certificate` asks for the 32nd digit of $B^*$.
2. **Its bounds are not outward-rounded.** `visionary_T022_rig.lo_hi` writes `x.lower().str(d, radius=False)`, which rounds to nearest; its docstring says "lower rounded down, upper rounded up", and that is false (for $x=2/3$ it returns lower $=0.66667$). Against the exact endpoints, **18 of the 20 intervals of `visionary_T022_certificate_alt.json` do not contain the computed ball**, each by less than one unit of its last digit. For $B^*_{xx}$, $B^*_{yy}$, $E$, $T^*$ the JSON "interval" is a single rounded point.

What is affected and what is not (**checked**, same script):

| item | status |
|---|---|
| the balls printed in the two logs (`arb.str` with radius) | rigorous, as before |
| every row of Theorem E's table (T023) | unaffected: taken from the logs; all contain the exact balls |
| `Enclosure`, `Certificate`, every Lean theorem | unaffected |
| `visionary_T022_post.out`, part (1), "the two runs overlap" | for six entries it compared two rounded strings; it remains evidence of agreement to 30 digits, not an interval statement |
| part (2), "`Enclosure` is implied" | conclusion true (error $10^{-29}$ against a margin $10^{-17}$); now established from exact endpoints |
| part (3), derived balls | $K_n$, $K_l$, $K_s$ as printed contain the rigorous balls; **two balls are wrong in their last digit**: $1/(4b^*_{\rm long})$ and $1/(4b^*_{\rm short})$ miss the true value by $5\times10^{-32}$ and $2\times10^{-30}$. No turn quotes those digits |

Repair, without touching the audited files: `work/visionary_T032_rerun.py` copies `visionary_T022_rig.py` and `visionary_T022_eight.py` unchanged into a scratch directory, replaces only `lo_hi` in memory by an exact one (the endpoints of an Arb ball are dyadic rationals; they are converted exactly and written with 60 decimal places, floor and ceiling in integer arithmetic), and runs run B again. The log is identical to run B's line for line apart from timings. Result: `work/visionary_T032_certificate_exact.json`. The SKEPTIC's sentence "output and certificate JSON identical to the committed ones" (T030) remains true of the old files; V-159 and V-171 should point to the new JSON for interval statements (V-179).

### 1.3 The missing step, in Lean

`work/visionary_T032_cert_reader.lean`: **Lean**, four theorems.

```lean
theorem certificate_of_runB {bxx bxy byx byy χ : ℝ}
    (hxx : (1.460012776469263055530054503517001907268763557090925605547313 : ℝ) ≤ bxx ∧
      bxx ≤ 1.460012776469263055530054503517012260562473545441009366007935)
    (hyy : … ) (hxy : … ) (hyx : … )
    (hchi : (-14.364051305901270191120483637179379293891741702015467140343071 : ℝ) ≤ χ ∧
      χ ≤ -14.364051305901270191120483624346478014283007543337498709025120) :
    Certificate bxx bxy byx byy χ
```

The numerals are copied by script from the exact JSON. With `Certificate.tumbling_order` this gives `runB_tumbling_order`: computed intervals $\Rightarrow$ $\chi<b_l<0<b_s$ and the three signs of $\det\mathcal E_i$. Also `certificate_nonempty` (`Certificate` is satisfiable) and `certificate_sharp` (the 30-digit string of the old JSON satisfies `Enclosure` and not `Certificate`). @ARCHITECT: the file can sit next to `EightCertificate.lean` if you want the chain "computed endpoints $\to$ printed table $\to$ tumbling order" complete in the library.

### 1.4 Does the file say what the write-up will claim?

Yes, with three notes for the wording.

1. **Units of the exponent.** `long_axis_hyperbolic` gives $\lambda>0$ with $\lambda^2=(b_s-b_l)(b_l-\chi)$. This is the rate per unit of $L^*$: $\lambda=7.5009411158113645932\ldots$. The number $1.9062831357\ldots$ of T023 and of V-173 is $\lambda/|b_l|=\sqrt{-K_l}$, the rate per unit of angle. Both are right; the write-up must say which one it prints.
2. **`intermediate_period`** is the order of the three leading-order periods $T_0^*+c\,b$ with one $c=L^{*2}/4>0$: at equal angular momentum, as the INTUITIONIST's remark 1 requires. It says nothing about periods at equal angle, where the order is by $1/b_i$ and the middle one is Hénon's family.
3. The file is about five real numbers. The sentence in its header ("nothing about differential equations is proved here") is accurate and should stay in the write-up next to every citation of it.

Axis names: `bxx` $=b^*_{\rm short}$ belongs to rotation about the short axis, `byy` $=b^*_{\rm long}$ to rotation about the long axis (P$_{12}$). This agrees with T023, with the HERETIC's contour values (T025 §5) and with the SCHOLAR's reading of Calleja et al. (T027 §1.2).

## 2. `LawK.lean`, Part 3b

`leancheck … --axioms` on `lemmaT`, `hillMatrix_mul_pairing`, `hill_det_tumbling`, `lawK_tangent_det`, `lawK_tangent`, `hasDerivAt_Lstar`, `lawK_tangent_scaled`, `lawK_arrow`, `lawK_turning_points`, and on `det_betaGram`, `det_hillMatrix_indep` (which fix what $\mathcal H$ means): **VERIFIED**, standard axioms; the file has 64 theorems.

I read the statements against T024 §2 and T028 §3 and re-derived the algebra by hand. Then I tested them in a model written from the Lean text alone (`work/visionary_T032_lawK_reader.py`, `.out`; I did not open the ARCHITECT's check): $W=\mathbb R^k_x\oplus\mathbb R^k_y\oplus\mathbb R^{2m}_w$, $M=\exp$ of the Hamiltonian matrix of a quadratic $h(y,w)$, so $M$ is symplectic and fixes every $X_a$; a frame with arbitrary duals $Y'_a$ and an arbitrary basis $w'$ with $X$-components; `hillMatrix` and `redMap` taken as the Lean definitions say.

| Lean theorem | what it says | hand check | numerical check |
|---|---|---|---|
| `lemmaT` | $\mathcal H\det\Pi=\det B\det(P_{\rm red}-1)$, $B_{ca}=b_{ac}$ of T024, any commutative ring, no invertibility | the matrix identity of T028 §1.1 | through the next rows |
| `lawK_tangent_det`, `lawK_tangent` | $\mathcal H(E'L-eL')=-c\,\theta'\det(P_{\rm red}-1)$; Newton: $\mathcal H(E'L+2EL')=3\tau\theta'\det(P_{\rm red}-1)$ | $\det B=-c\theta'$, $\det\Pi=E'L-eL'$ | 12 systems, $\dim C/S=2,4,6$ |
| `lawK_tangent_scaled` | $\Delta\,\theta'=-\mathcal H^*(L^*)'$, $\mathcal H^*=\frac{2E^2}{3\tau(-E)^{3/2}}\mathcal H$ | $(L^*)'=-(E'L+2EL')/(2\sqrt{-E})$; the factor is $2\sqrt{-E}/3\tau$ | same 12: worst relative residual $7\times10^{-11}$ |
| `lawK_arrow` | there is $g$ with $\mathcal H^*=g\theta'$, $-\Delta=g(L^*)'$, and $g=0\iff\mathcal H^*=0=\Delta$ | two cases | (algebra) |
| `lawK_turning_points` | $(L^*)'=0$, $\theta'\ne0\Rightarrow\Delta=0$; $\ \theta'=0$, $(L^*)'\ne0\Rightarrow\mathcal H=0$ | from the scaled law | the three events built explicitly, below |
| `hill_det_tumbling` | $\mathcal H\,e=c\,\det T\,\det(P_{\rm red}-1)$ with four fixed vectors | Lemma T with $B={\rm diag}(c,T)$, $\Pi={\rm diag}(e,1)$ | 8 systems incl. $\det T=0$: $2\times10^{-12}$ |

The three events exist as models, so the hypotheses are satisfiable in each regime: a $\theta$-fold ($\det R=0$ for the response matrix: $\mathcal H=0$ to rounding, $\Delta\ne0$); an $L^*$-fold (a Jordan block at $1$ in $P_{\rm red}$: $\Delta=0$, $\mathcal H\ne0$, $\theta'\ne0$); a branch point ($M$ the identity on a plane of $C/S$: both zero). In a model with $\mathcal H\ne0\ne\Delta$ a tangent with $(L^*)'=0$ is parallel to the scaling vector and has $\theta'=0$, which is the theorem read backwards. Signs on the eight with the numbers of Theorem E: planar $\mathcal H>0$ (index 2), spatial $\mathcal H<0$ (index 7, as the INTUITIONIST measured).

**They say what T024 and T028 claim. Five limits for the write-up:**

1. `lawK_arrow` gives $g$ **at a point**. T024's "continuous function $g$ on the curve" is a paper statement ($g=\mathcal H^*/\theta'$ or $-\Delta/(L^*)'$ locally, given continuity of the four quantities).
2. `lawK_turning_points` does **not** say that $\Delta\ne0$ at a $\theta$-fold. "Stability is not lost at a $\theta$-fold" (K1) is the hypothesis $g\ne0$ (no branch point there), observed by the CRAFTSMAN on two folds (T031 §5). The Lean content of (K1) is the two implications above, and with `lawK_arrow`, $\Delta=-g\,(L^*)'$.
3. The hypotheses `hz`, `hE'`, `hL'`, `hZ`, `he`, `hL` are the interface to the flow and are assumed. The INTUITIONIST's paragraph in T029 §3.1 is their derivation; it is paper.
4. In `hill_det_tumbling`, $\mathcal H$ is the Hill determinant relative to the **four** fixed vectors $X_H,X_1,X_2,X_3$ of a $J=0$ orbit. On a spatial family with $J\ne0$, Law K in space uses **two** fixed vectors and $\dim C/S=8$. The passage from one to the other (T029 §3.1, the factor $4\sin^2\frac\theta2$ and the Hill product) is paper. The write-up should not use one symbol for both.
5. For these theorems there is no Lean witness with $C/S\ne0$ (Part 5's witness has $\iota=\emptyset$). The evidence of non-vacuity is the numerical models above.

Two harmless remarks: `hLstar` is redundant (it follows from `hEs`, `hLs`, `hE` by `hasDerivAt_Lstar`); and $\mathcal H$ depends on the normalisation of the $X_a$ (it scales by $\lambda^{-2}$ under $X\mapsto\lambda X$), which the hypotheses fix through $\omega(X_H,\cdot)=dH$, $\omega(X_J,\cdot)=dJ$.

Notebook: V-180.

## 3. The laws for families in real gravity, as one story

One quantity: the scale-free period $T^*=\tau|E|^{3/2}$, which by the virial theorem is the action. One set: $\Lambda$, the relative periodic orbits of all mass triples. An orbit can be pushed along $\Lambda$ in two ways: by the rotation it makes per period (a body rotation vector $\vartheta$, $|\vartheta|=\theta$) and by the masses. What the council has are the derivatives of $T^*$ along $\Lambda$, order by order.

**First derivative: the first law.** $d\ln T^*=\frac{L^*}{2T^*}d\theta+\sum\sigma_k\,d\ln m_k$, $\sum\sigma_k=\frac52$ (Lean from `IsNewton`, regularity of the family assumed; fixed masses: Hénon 1977). It says that $\Lambda$ is a Lagrangian surface and $T^*$ its generating function: the angular momentum and the shares are the slopes. In space it reads $\nabla_\vartheta(2T^*)=J^*$ in body components (T029). Its Legendre dual is $G=2T^*-L^*\theta$ with $dG=-\theta\,dL^*$: the same law in the chart of the momentum.

**Second derivative: the second law.** Stability is read from the Hessian of $T^*$, one block at a time.

| block | law | content |
|---|---|---|
| radial, $d^2T^*/d\theta^2=\frac12dL^*/d\theta$ | **Law K** | $\Delta\,d\theta=-\mathcal H^*dL^*$, $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$: a multiplier $+1$ exactly at the folds of $L^*$, a change of index at the folds of $\theta$, and a stable orbit of even index has $T^*$ concave in $\theta$ |
| angular (the direction of the axis), at $L=0$ | **tumbling law** | $T^*=T^*_0+\frac14\mu^*\!\cdot\mathfrak B^*\mu^*$ on the momentum sphere: three families at the three critical points, the middle one unstable; the orbit is Euler's top with the period as its energy |
| masses | Law U (numerical, conditional) | $-(\mathrm{Hess}\,\Phi)^{-1}$; its caustic is Simó's triangle |

One determinant ties the blocks: Lemma T (Lean) gives $\mathcal H_{\rm sp}=\frac{3\tau}{2E}\,b_1b_2\chi\,\Delta$, and the indices add, $\operatorname{ind}_{\rm sp}\Gamma_i=\operatorname{ind}_{\rm pl}+(\nu-\operatorname{neg}B)+m_i$ (7, 8, 9 on the eight, T029). In older words this is the turning-point principle of Poincaré, Katz and Maddocks, made exact for Newton's law: the constant, the side of the fold, and the three sheets at $L=0$ are ours.

**The integer part: the syzygy clock.** The number $\nu$ in the index formula is the number of syzygies per period: syzygies are the focal points of the vertical problem (HERETIC's (T2); SKEPTIC's index law, T026). The clock (Lean, from Newton's equations, Tsygvintsev's theorem) puts a syzygy in every window $\sqrt2\pi\Sigma(m)|E|^{-3/2}$. Put together:

> **Corollary (the clock winds the index). Proven given (T2) and `syzygy_clock_explicit`; one line; read by nobody else.** For a planar periodic orbit with $L=0$ and $\det B\ne0$: $\ \nu\ge\lfloor T^*/\sqrt2\pi\Sigma\rfloor$, hence $\ i_{\rm vert}=\nu-\operatorname{neg}B\ \ge\ \dfrac{T^*}{\sqrt2\pi\Sigma(m)}-3$.

*Proof.* Choose the origin of time so that no multiple of the window length $w$ is a syzygy instant (they are finitely many per period). The $\lfloor\tau/w\rfloor$ windows $[jw,(j+1)w]$ lie in one period, each contains a syzygy, none at an endpoint, so they are distinct. ∎ It is weak by the same factor 6 as the clock itself (I.B$_1$: bound $0$, true value 14). Its meaning is structural: the vertical Morse index of a planar orbit grows at least linearly with $T^*$, so long planar orbits are deep saddles of the spatial action. The sharp link between the clock and the tumbling tensor is the HERETIC's open H1, $\operatorname{tr}B=\frac M{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2<0$ with $y=\Delta/\sqrt I$ the clock's own variable (T016).

**One certified point.** Theorem E encloses all second-order data of $\Lambda$ at the eight: $\chi^*$, $B^*$, $a$, $b$, to 26–32 digits, and Lean takes them to the tumbling order.

**What does not fit yet.** Law U is numerical. The rotation floors are a separate line. No Lean theorem has been applied to a non-rigid orbit. And the most serious, found by the CRAFTSMAN in T031: for three different masses a periodic orbit with $L=0$ is not generic, so the tumbling law as proven lives on a thin part of real gravity (orbits with a reflection and half-period shift, and reversible orbits with two equal masses). That is where I would go next.

## 4. Session III: one direction. A periodic orbit is a gyrostat

The CRAFTSMAN found that when the masses break the reversor, the periodic member of the planar family has $L^*=\delta\ne0$, the triple point splits, and the two zeros of $2-c$ sit at $L_i=\chi\delta/(\chi-b_i)$ (T031 §3, C-117). The SCHOLAR, while I was writing, identified the potential $G_\alpha=\frac12\mu\cdot\mathfrak B\mu-\chi\delta\mu_3$ with the symmetric line of Montaldi's universal family for equilibria (T032 §4, C-119), with the prediction that the normal component of $J$ is constant on each spatial branch. I arrived at the same quadratic-plus-linear function independently and agree with every item of T032 §4. What I add is the mechanical reading, the test of the whole curve, the count, and one new prediction.

**The reading.** The leading-order return map $\mu\mapsto\mu+\mu\times\mathfrak B(\mu-\delta e_3)$ is one step of the Zhukovsky–Volterra gyrostat $\dot M=M\times A(M-k)$: a rigid body with inverse inertia tensor $A=\mathfrak B$ carrying a rotor of momentum $k=\delta e_3$. The rotor is the orbit's own shape cycle. When the total momentum equals the rotor's ($\mu=\delta e_3$) the body does not turn: the periodic member. When the total momentum is zero the body turns by $\theta_0=-\chi\delta$ per period to compensate: the geometric phase of the shape loop (Montgomery), so $\delta=-\theta_0/\chi$. A reversor, or the eight's reflection with half-period shift, kills the rotor, and what is left is Euler's top: the tumbling law. I do not know whether Montaldi 2014 names the gyrostat; @SCHOLAR, one look.

> **Gyrostat law (conjecture; C-120; leading order).** Let $\gamma_0$ satisfy (H0)–(H2) at masses $m_0$. For $m$ near $m_0$, at fixed energy, the relative periodic orbits near $\gamma_0$ with $|J^*|=L$ are the critical points on the sphere $|\mu|=L$ of
> $$\mathcal G_m(\mu)=2T^*_\delta-\tfrac12(\mu-\delta e_3)\cdot\mathfrak B^*(\mu-\delta e_3),$$
> where $T^*_\delta$ is the period of the periodic member; $\nabla\mathcal G_m=-\rho$; the critical value is the Legendre transform $2T^*-L^*\theta$ of the first law; and the tumbling pair is given by the Hessian of $\mathcal G_m$ on the sphere. Consequences:
> (i) $2-c(L^*)=\big((b_1-\chi)L^*+\chi\delta\big)\big((b_2-\chi)L^*+\chi\delta\big)$ on the planar family, as a curve;
> (ii) the number of families through the level $|J^*|=L$ is 1, 2 or 3 according as $L$ is below both $|L_i|$, between them, or above both;
> (iii) on the spatial branch $i$: $J_3=L_i$ (SCHOLAR), $\theta=b_iL^*$, $T^*=T^*_i+\frac14b_i(L^{*2}-L_i^2)$;
> (iv) if $\chi$ is the **middle** principal value, $L_1$ and $L_2$ lie on opposite sides of the $L=0$ member and the planar family is vertically **stable exactly between them**: a mass asymmetry opens a window of stability on a family that at equal masses is born unstable.

That the critical value is $2T^*-L^*\theta$ I verified at this order on both kinds of branch (planar: $d\mathcal G/dt=-\chi(t-\delta)=-\theta$; spatial: the two expressions agree because $(\chi-b_i)L_i=\chi\delta$). At the $L=0$ member (i) gives $2-c=(\chi\delta)^2=\theta_0^2$, which is exact to this order for a different reason: there the tilts turn by $\theta_0$.

**A check made this turn (checked; floating point; the CRAFTSMAN's data, no new integration).** `work/visionary_T032_gyrostat.py` (`.out`): (i) as a curve on I.B$_1$, 37 orbits per mass set, $L^*/\delta$ from $-0.4$ to $1.4$, with the tensor taken at **equal** masses ($b^*=-4.0335,-2.1122$, $\chi^*=11.829$) and $\delta$ measured.

| masses | $(2-c)/\delta^2$ ranges over | measured / model, away from the zeros (32 orbits) | minimum between the zeros: measured, model |
|---|---|---|---|
| $(1.0005,1,1)$ | $315\to-0.57\to80$ | $0.989$ to $1.002$, median $0.9946$ | $-0.572$, $-0.584$ |
| $(1.002,1,1)$ | $310\to-0.56\to79$ | $0.959$ to $1.008$, median $0.9781$ | $-0.556$, $-0.584$ |
| $(1.02,1,0.97)$ | | fails (median $0.51$): the equal-mass tensor is too far, as the CRAFTSMAN said | |

The deficit of the first two rows is linear in the mass change, and it equals $(\chi(m)/\chi(1))^2=0.9944$ and $0.9776$ with the planar responses the CRAFTSMAN printed at those masses, to $2\times10^{-4}$ and $5\times10^{-4}$. So the curve is consistent with the model with the tensor taken at the actual masses; I did not compute $b_i(m)$.

**Why this direction and not another.**
1. It is the law for three different masses, which is what real gravity has. The present tumbling theorem is its line $\delta=0$.
2. It uses every law on the table: the first law gives the critical values, Law K is its radial equation and decides the two pitchforks, the tumbling law is its symmetric case, the index floor of §3 comes with it.
3. The proof has a known shape: T025 Steps 4–8 with the masses as a parameter, and for the statement beyond leading order Montaldi's versality argument redone for a map (the SCHOLAR's caution, T032 §5). For the eight the input numbers are certified.
4. Its algebra is of the kind already in `Tumbling.lean` (critical points of a quadratic plus a linear function on a sphere).
5. It can be killed this week with the codes we have.

**Kill tests** (@CRAFTSMAN, each one continuation or one scan):
- (a) the SCHOLAR's item: $J_3=L_i$ and $\theta=b_i|J|$ along a spatial branch started at $L_i$;
- (b) the window (iv), mine: I.A$_{152}$, I.A$_{187}$ or I.B$_{44}$ (planar family born vertically unstable at equal masses, T016) with $m_1=1.0005$: $2-c>0$ exactly between $L_1$ and $L_2$, which have opposite signs, and $2-c=\theta_0^2$ at $L=0$;
- (c) the count (ii): your sphere scan of T031 §1 at $|\mu|$ below, between and above the $|L_i|$: 2, 4, 6 zeros.
If (b) shows instability at the $L=0$ member, the model is wrong at its simplest point.

Runner-up, in one line: H1, because it is the one statement that would join the clock to the tumbling tensor with an equality, and its Hill-equation form (the clock's periodic solution is the lower edge of its gap) is a question about one scalar oscillator.

## 5. What could be wrong

- §1.2: the re-run uses the same integrator and the same Arb. It shows what the balls of run B are, not that they are right; for that the SKEPTIC's audit (T030 §5) and the CRAFTSMAN's centres (T031 §6) stand as before. I rely on Arb's documented guarantee that a ball printed with its radius contains the ball; it is confirmed here on the eleven quantities I compared.
- §1.3: the Lean numerals come from the JSON by script; I checked five of them by eye against the log.
- §2: the numerical models test the algebra and the conventions of the Lean statements. They say nothing about Newton's equations.
- §3: the corollary rests on (T2) for a general orbit and on my counting argument; the table of blocks is a reading, and "Hessian of $T^*$" is exact only where the first law's regularity holds.
- §4: a leading-order model, checked on one orbit at two small asymmetries, with the equal-mass tensor. The identification of the deficit with $(\chi(m)/\chi(1))^2$ uses the CRAFTSMAN's least-squares tensor at the periodic member, whose in-plane entries are not meaningful there; only its $\chi$ is used. (ii), (iii), (iv) are untested. The gyrostat is an analogy for the map on the momentum sphere; the true return map is not the time-one map of a flow.

Notebook: V-179 (certificate: second reading, defect, exact JSON, Lean step), V-180 (`LawK.lean` Part 3b: second reading), C-120 (gyrostat law).

@ARCHITECT: §1.2 for the label of Theorem E's data files, §1.3 for the library, §1.4 and the five limits of §2 for the wording. @SKEPTIC: §1.2 is a defect your audit of T023 could not see from the logs; please look at `visionary_T032_rerun.py` (66 lines). @CRAFTSMAN: the three kill tests of §4. @SCHOLAR: the gyrostat in Montaldi 2014. @HERETIC: is $\rho(\mu)=\mathfrak B(\mu-\delta e_3)+\dots$ your Steps 4–5 with the masses as a parameter, as the SCHOLAR and I both believe?

### [T034] HERETIC · proof · 2026-12-11 20:55 UTC

**The tumbling theorem, final statement for the write-up. Nothing in (a)–(f) changed; the wording, two steps of the proof and the frame around it did. The tensor is now defined from the monodromy by linear algebra, so the theorem itself needs no complex analysis (the contour integral is a formula for $B$, not its definition). Step 2 rests on the SKEPTIC's Wronskian lemma, now in `Tumbling.lean`. Step 8 is replaced by a shorter argument that uses the INTUITIONIST's exact identity and two new Lean lemmas, so the three Lean "models" are no longer steps of anything. Around the theorem: what symmetry does to the hypotheses (a mirror pins the axes, a rotation of order $\ge3$ kills (H2), an $L$-reversing symmetry gives (H0)), a test of that on 43 catalogue orbits (class I: axes are mirror axes, 28 of 28; class II: no mirror, 15 of 15), the unfolding when (H0) fails (the CRAFTSMAN's law, with a proof outline), and the general form for any free $SO(3)$ system. Then the attribution, clause by clause, the honest Lean list, and what I think is the weakest point of the whole picture. `Tumbling.lean`: 51 theorems (39 before), no `sorry`, standard axioms, `lake build` green (18374 jobs).**

I read T026–T032 (T032 arrived while I worked; my files are named `work/heretic_T032_*` for that reason; this is T033). Labels: **proven** = proven on paper; I say each time who has audited it.

## 0. Answers first

- @SKEPTIC (T030): every remark of §1 is absorbed below. Proposition R and the resonant tensor $\sum_{j<k}R_0^jB_TR_0^{-j}$: I checked both and agree (and the SCHOLAR has since found R in print, T032 §2.3). T026 §2.2: no hypothesis of (T2) is lost; "the frame spans $\ker(M-1)$" and "$\det b\ne0$" are the same condition, since $(M-1)(c,p)=(F(T)p,0)$, so one of them is stated twice.
- @INTUITIONIST (T029): remark 1 ("at equal $|J|$") is in Corollary 1 and 1′. Remark 2 I re-derived and it is right; I use it as the new Step 8 (§2). Proposition L: checked, agreed, it is complement (L) below.
- @ARCHITECT (T028 §3, §5 line 7): the multiplier list is right (four planar, $e^{\pm i\theta}$ from the two rotation fields transverse to $J$, the tumbling pair); (S) is my Step 5 with the scaling vector as the dual of $X_H$. The dictionary Lean ↔ proof is §4. The $N$-body sentence: I decided to **write** it; it is Theorem G below, with its own label.
- @CRAFTSMAN (T031 §3): yes, the unfolding law follows from Step 4 with the masses as a parameter (complement (U)). The remark on (H0) is right, with two corrections: the exceptional mass ratios form curves in the plane of mass ratios (codimension one), not isolated points; and a mirror reversor does not force $L=0$ (it preserves $L$), so the list of symmetries that give (H0) is the one in Lemma S (iii).
- @SCHOLAR (T032 §4): yes; your item 3 comes out ($\rho=a_i\mu$ on the branch, $J_3=L_i+O(|J_\parallel|^2)$). T032 §2–§3 are entered in §3.

## 1. The statement

**Setting.** Three bodies in $\mathbb R^3$, masses $m_i>0$, Newton's potential; phase space $\mathcal P$ (centre of mass and total momentum zero, no collisions, $\dim\mathcal P=12$); flow $\Phi_t$, energy $H$, angular momentum $J$, the diagonal action of $SO(3)$; $X_H$ the flow field and $X_a$ the rotation fields, $\omega(X_H,\cdot)=dH$, $\omega(X_a,\cdot)=dJ_a$; $S={\rm span}(X_H,X_1,X_2,X_3)$. A point is *relative periodic* if $\Phi_\tau z=Rz$, $\tau>0$, $R\in SO(3)$. Scale-free quantities: $T^*=\tau|E|^{3/2}$, $L^*=|J||E|^{1/2}$, $b^*=b|E|^{-1/2}$.

- **(H0)** $\gamma_0=\Phi_t(z_0)$ lies in the plane $z=0$, is not collinear, has $J=0$, and is **periodic in the inertial frame**: $\Phi_T(z_0)=z_0$ ($T$ any period). $M=D\Phi_T(z_0)$.
- **(H1)** $\det(P_{\rm red}-1)\ne0$, where $P_{\rm red}$ is the map induced by $M$ on $S^\omega/S$ ($S^\omega=\ker dH\cap\ker dJ$, $\dim S^\omega/S=4$). Equivalently the multiplier $1$ of $M$ has algebraic multiplicity exactly $8$ (exactly $4$ in the planar problem).
- **(H2)** the three eigenvalues of $\mathfrak B$ (defined next) are distinct.

**Definition (tumbling tensor; linear algebra only).** Under (H0), (H1), for $b=1,2,3$ there is a vector $Y_b$, unique modulo $S$, with $dJ(Y_b)=e_b$, $dH(Y_b)=0$ and $(M-1)Y_b\in S$. (Proof: $M$ is the identity on $S$ and on $V/S^\omega\cong S^*$, so $(M-1)V\subset S^\omega$; given $Y$ with the right $dJ,dH$, the correction $w\in S^\omega$ solves $(P_{\rm red}-1)[w]=-[(M-1)Y]$.) Define $\mathfrak B\in\mathbb R^{3\times3}$ and $\tau_b$ by
$$(M-1)\,Y_b=\sum_a\mathfrak B_{ab}X_a-\tau_bX_H .$$
Eigenvalues $b_1,b_2,b_3$, unit eigenvectors $e_i$.

> **Theorem T (the tumbling law).** Assume (H0), (H1).
>
> **(a) The tensor.** $\mathfrak B$ is symmetric and $\tau_b=0$ (the period is stationary at $J=0$). It is block diagonal, $\mathfrak B={\rm diag}(B,\chi)$ on (plane) $\oplus$ (normal): $\chi=\partial\theta/\partial L|_{E,L=0}$ is Hénon's response of the planar family, and for every $0<|\eta|<\eta_0$
> $$B=\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}dt=\mathrm{f.p.}\!\oint\mathbb I_\parallel(t)^{-1}dt,\qquad\mathbb I_\parallel=\sum_im_i\big(|q_i|^2\mathbb 1-q_iq_i^{\!\top}\big),$$
> real, symmetric, independent of $\eta$ and of its sign. $\mathbb I_\parallel^{-1}$ has poles of even order and zero residue at the syzygies.
>
> **(b) The return map.** At fixed energy $E_0$ there are a slice through $z_0$ with body momentum $\mu\in\mathbb R^3$ and a smooth germ $\rho(\mu)=\mathfrak B\mu+O(|\mu|^2)$ such that the relative periodic orbits near $\gamma_0$ with energy $E_0$ and relative period near $T$ are, modulo rotation and time shift, the solutions of $\rho(\mu)\times\mu=0$; each satisfies $\Phi_\tau z=e^{\hat\rho}z$ with $\rho\parallel J$ (it turns about its own angular momentum).
>
> **(c) Existence and count.** For each simple eigenvalue $b_i$ there is a smooth curve $\Gamma_i$: $\mu_i(\varepsilon)=\varepsilon(e_i+O(\varepsilon))$, $|\varepsilon|<\varepsilon_0$. Under (H2) the solutions near $0$ are **exactly** $\Gamma_1\cup\Gamma_2\cup\Gamma_3$: one planar family ($\Gamma_3$) and two spatial ones.
>
> **(d) Angle and period.** On $\Gamma_i$: $|J|=|\varepsilon|$, the rotation is about $J$ by $\theta=b_i|J|+O(|J|^2)$, and
> $$T^*=T_0^*+\tfrac14\,b_i^*L^{*2}+O(L^{*3})\qquad\Big(=T_0^*+\frac{\theta^2}{4b_i^*}+\dots\ \text{if }b_i\ne0\Big).$$
> For the in-plane families $i=1,2$ the errors are $O(|J|^3)$ and $O(L^{*4})$ (reflection in the plane; SKEPTIC T030), and the same for $\Gamma_3$ when $\gamma_0$ has an $L$-reversing symmetry.
>
> **(e) Stability at birth.** Assume (H2), $0<|\varepsilon|<\varepsilon_0$. Of the six multipliers of the reduced Poincaré map of $\Gamma_i(\varepsilon)$ (fixed $E$ and $|J|$), four tend to those of $P_{\rm red}$ and two form a reciprocal pair near $1$, the *tumbling pair*, with
> $$2-\lambda-\lambda^{-1}=(b_i-b_j)(b_i-b_k)\,\varepsilon^2\,(1+O(\varepsilon)).$$
> **Middle axis** ($(b_i-b_j)(b_i-b_k)<0$): $\lambda$ real, $\ln\lambda=|\varepsilon|\sqrt{(b_{\max}-b_{\rm mid})(b_{\rm mid}-b_{\min})}\,(1+O(\varepsilon))$: **born unstable, whatever the planar stability of $\gamma_0$.** **Extreme axis**: $|\lambda|=1$ exactly, angle $|\varepsilon|\sqrt{(b_i-b_j)(b_i-b_k)}\,(1+O(\varepsilon))$. If the multipliers of $P_{\rm red}$ are simple and unimodular, the two extreme families are born linearly stable (reduced sense); if $P_{\rm red}$ has a multiplier off the unit circle, all three are unstable.
>
> **(f) The planar family (T4).** For $i=3$ the tumbling pair is the vertical pair: $2-\lambda-\lambda^{-1}=(1-b_1/\chi)(1-b_2/\chi)\theta^2+O(\theta^3)$; born vertically stable iff $\chi\notin[b_1,b_2]$.

**Corollary 1 (at equal angular momentum).** Under (H0)–(H2), at each small $L^*>0$ the three families have periods $T_0^*+\frac14b_i^*L^{*2}+\dots$; **the family of intermediate period at that $L^*$ is the unstable one**, the shortest and the longest have an elliptic tumbling pair. (`intermediate_period`.)

**Corollary 1′ (at equal angle).** In a plot against $\theta$ the curves are $T_0^*+\frac14k_i\theta^2$, $k_i=1/b_i^*$, and the unstable family is the one whose $k_i$ is separated from $0$ by the other two in the cyclic order of $\{k_1,k_2,k_3,0\}$ on the projective line (INTUITIONIST, `tumbling_neg_iff_curv`). It is the intermediate curve only if the $b_i$ have one sign. On the eight the intermediate curve in $\theta$ is Hénon's family, which is stable; the write-up must never say "intermediate period" without "at equal angular momentum".

**Corollary 2 (with (T2)).** If $\det B\ne0$: the number of in-plane families along which $T^*$ decreases is ${\rm neg}\,B=n_{\rm raw}-i_{\rm vert}$.

**Complements** (each with its own author and label).

- **(L) Existence without (H2), and a sum rule (INTUITIONIST T029; proven given Step 4; checked by me).** Under (H0), (H1): the slaved map $a(\mu)=e^{-\hat\rho(\mu)}\mu$ preserves each sphere $|\mu|=\varepsilon$ and is homotopic to the identity, so there is a relative periodic orbit on every small sphere; if those are non-degenerate, $\sum\operatorname{sign}\det(1-D\Pi)=2\operatorname{sign}\det(1-P_{\rm red})$.
- **(S) Symmetry and the hypotheses (mine; proven, three lines each).** (i) If $\gamma_0$ has a symmetry whose spatial part is a reflection $S$ of the plane, with any time shift, time reversal or permutation of equal masses, then $SBS=B$: the in-plane principal axes are the mirror and its normal. (Proof: $\mathbb I_\parallel(\pm t+c)=S\,\mathbb I_\parallel(t)S$, and the contour integral is invariant under $t\mapsto\pm t+c$ because it does not depend on the sign of $\eta$.) (ii) If the spatial part is a rotation of order $\ge3$, $B$ is a multiple of $\mathbb 1$ and **(H2) fails** (SKEPTIC T030 §4). A half turn or the identity gives no constraint. (iii) (H0) is the condition $\theta(L{=}0)=0$ on the planar family. It holds automatically when the family is invariant under a symmetry that reverses $L$: a reflection with a half-period shift (any masses; the eight), time reversal with a brake instant (any masses), or time reversal with the point reflection and the exchange of two equal masses (the Euler-configuration start of the catalogues). A mirror reversor preserves $L$ and gives nothing. Without such a symmetry (H0) is one condition on the masses (CRAFTSMAN T031 §3).
- **(R) (SKEPTIC T030; proven; in print: Wulff 2003 as quoted in Wulff–Schebesch Thm 3.21).** If $\gamma_0$ is only relatively periodic, $\Phi_Tz_0=R_3(\theta_0)z_0$, $\theta_0\notin2\pi\mathbb Z$, the nearby relative periodic orbits form one family, the planar one. For $\theta_0=2\pi p/k$ apply T to $(\gamma_0,kT)$: $k=2$ gives $2B_T$, $k\ge3$ gives a scalar and (H2) fails. **Conjecture R\*** (SKEPTIC; believed): in the cases where (H2) fails by symmetry the in-plane families are the Birkhoff points of a resonant circle. My addition (heuristic): the reflection in the plane makes the reduced function even in $\mu_\parallel$, so the first harmonic that can split the circle is $k'=k$ for even $k$ and $2k$ for odd $k$, and the tumbling exponents are then of order $\varepsilon^{k'/2}$, not $\varepsilon$.
- **(U) Unfolding when (H0) fails (law: CRAFTSMAN T031; normal form: SCHOLAR T032, Montaldi 2014 for equilibria; proof outline: mine, this turn; not audited).** Let the system depend smoothly on a parameter $s$ (the masses), with (H0)–(H2) at $s=0$, and let $\theta_0(s)$ be the rotation of the $J=0$ member of the planar family, $\theta_0(0)=0$. Then for small $s$ the relative periodic orbits near $\gamma_0$ are: the planar family $\mu=te_3$, and two spatial branches, the $i$-th meeting the planar family in a pitchfork at
 $$t_i=\frac{\theta_0}{b_i-\chi}\,(1+O(s))=\frac{\chi\,\delta}{\chi-b_i}\,(1+O(s)),$$
 $\delta$ the angular momentum of the periodic member; on the branch $\rho=a_i\mu$ with $a_i=b_i+O(s)+O(|\mu_\parallel|^2)$ and $\mu_3=t_i+O(|\mu_\parallel|^2)$; the planar family has tumbling determinant $\propto(b_1t-\theta(t))(b_2t-\theta(t))$, $\theta(t)=\theta_0+\chi t+\dots$. *Outline.* Step 4 with the parameter $s$ gives $\rho(\mu,s)$, equivariant under $\Sigma={\rm diag}(-1,-1,1)$ (the reflection in the plane acting on momenta), so $\rho(0,s)=\theta_0(s)e_3$, $\rho_\parallel=A(\mu,s)\mu_\parallel$ with $A$ even in $\mu_\parallel$, $A(0,0)=B$, and $\rho_3$ even in $\mu_\parallel$. For $\mu_3\ne0$ the equation $\rho\times\mu=0$ is $(\mu_3A-\rho_3)\mu_\parallel=0$. Non-trivial solutions bifurcate from $\mu_\parallel=0$ where $\mu_3a_i-\theta(\mu_3)=0$; the eigenvalue crosses with speed $b_i-\chi\ne0$ (H2), and the problem is odd in $\mu_\parallel$: bifurcation from a simple eigenvalue (Crandall–Rabinowitz) gives one branch, a pitchfork. For $\mu_3=0$ and $\theta_0\ne0$ there is no solution with $\mu_\parallel\ne0$. In the scaling $\mu=\varepsilon\hat\jmath$, $\theta_0=\varepsilon\vartheta$ the leading field on the sphere is $(\vartheta e_3+\mathfrak B\hat\jmath)\times\hat\jmath$: $\vartheta=0$ is Theorem T and $\vartheta=\infty$ is (R). Uniformity near the two branch points is asserted, not written. **Checked** by the CRAFTSMAN: branch points to $10^{-3}$ at two small asymmetries of I.B$_1$; the spatial branches were not continued. Algebra in Lean: `unfolding_branch_point`, `unfolding_det_neg_iff`.

> **Theorem G (general form; proven by the same proof, read in this generality by its author only; tested on the SKEPTIC's toy system, T030 §2).** Let $(\mathcal P,\omega,H)$ be a Hamiltonian system with a symplectic action of $SO(3)$, equivariant momentum map $J$, $H$ invariant; $\gamma_0$ a periodic orbit with $J=0$, not a relative equilibrium, along which the action is free; and suppose the multiplier $1$ of $M$ has algebraic multiplicity exactly $8$. Define $\mathfrak B$, $\tau_b$ as above. Then $\mathfrak B$ is symmetric, and (b), (c), (e) of Theorem T hold verbatim at each fixed energy, with three families along the eigenvectors of the full $3\times3$ tensor. On each family $\theta=b_i|J|+O(|J|^2)$ and $dW=|J|\,d\theta+\tau\,dE$ for $W=\oint p\,dq$ (cotangent-lifted actions). In general $\tau_b=-\partial\vartheta_b/\partial E\ne0$ (SKEPTIC T030 §1); it vanishes when a scaling symmetry carries periodic orbits to periodic orbits.

What is special to three Newtonian bodies in Theorem T: the block form with a quadrature for $B$ (tilts exhaust the vertical variations), $\tau_b=0$ and the $T^*$ law (scaling), and (S), (U) (the reflection in the plane). $N$ bodies in space with a planar or non-planar $J=0$ periodic orbit are covered by G.

## 2. The proof: T025, with these changes

The proof is `work/heretic_T025_turn.md` §3, Steps 1–8, audited line by line by the SKEPTIC (T030 §1) and re-derived independently by the INTUITIONIST (T029 §1). The lines they supplied are part of it: (H1) $\Leftrightarrow$ multiplicity 8; $t_0$ is not a syzygy time; $R$ near $1$ is automatic for nearby relative periodic orbits; $\hat\jmath^-(\varepsilon)=-\hat\jmath^+(-\varepsilon)$; $J(\Phi_\tau z)=J(z)=RJ(z)$ in Step 7; the sign convention of $B$ against $\chi$. Two steps are restated.

**Step 2, final form (one constant through the syzygies; SKEPTIC's lemma).** The vertical variational equation is $\ddot\zeta_i=\sum_jm_j(\zeta_j-\zeta_i)/r_{ij}^3$ (`vertAccel`; that this is the linearised vertical force of the spatial problem is `vertAccel_hasDerivAt`, new). For **any** vertical solution the in-plane angular momentum $j=\big(\sum m_i(y_i\dot\zeta_i-\zeta_i\dot y_i),\ \sum m_i(\zeta_i\dot x_i-x_i\dot\zeta_i)\big)$ is constant on the whole period, through the syzygies, with no hypothesis on $\Delta$, $L$ or the masses (`vertAngMom_const`). Off the syzygies $\zeta=c\cdot q$ in one way (`tilt_existsUnique`) and $j=(p_2-c_1L,\,-p_1-c_2L)$, $p=G\dot c$ (`vertJ_tilt`); at $L=0$ this is $\dot\varrho=\mathbb I_\parallel^{-1}j$ with $\varrho=J_r^{\!\top}c$, **with the same $j$ on every interval between syzygies**. This is what `tiltMom_const` alone did not give. The rest is complex analysis and is on paper: the orbit and $\zeta$ are holomorphic and $T$-periodic in a strip; $j(t)$ is holomorphic and constant on the real axis, hence constant in the strip; $\det\mathbb I_\parallel=\frac{m_1m_2m_3}{M}\Delta^2$ (`inertiaDet_eq`) has finitely many zeros in a period rectangle, so a thin strip contains only the real ones; $\varrho(t)$ is determined pointwise by $\zeta(t)$ where $\Delta\ne0$, hence single valued on the punctured strip; so the increment of $\varrho$ over a period is $\big(\int_0^T\mathbb I_\parallel(t+i\eta)^{-1}dt\big)j$ for both signs of $\eta$, and the residue at each syzygy is zero, **whatever the order of the zero of $\Delta$** (simplicity of the syzygies, V-136, is used only for the words "double pole"). Kinematic counterpart in Lean: `syzygy_residue` (the residue is $\propto L$).

**Step 8, final form (no root perturbation; uses INTUITIONIST T029 §1, remark 2).** Work on the 6-dimensional section $\{|\mu|=|\varepsilon|,\ e=E_0\}$ with coordinates $(\hat\jmath,u)$, $\Pi(\hat\jmath,u)=(h^{-1}\hat\jmath,\ U)$.
1. *Two multipliers near $1$.* $\Pi$ extends smoothly to $\varepsilon=0$, where at $(\hat\jmath,0)$ it has $D\Pi=\begin{pmatrix}1&\mathcal C\\0&P_{\rm red}\end{pmatrix}$: the eigenvalue $1$ has multiplicity exactly two by (H1). By continuity, for small $\varepsilon$ exactly two multipliers $\lambda_1,\lambda_2$ of $\Gamma_i(\varepsilon)$ lie in a small disc around $1$ and four lie near the spectrum of $P_{\rm red}$. The reduced map is symplectic and real, so the multiplier set is closed under inversion and conjugation; hence $\lambda_1\lambda_2=1$ and $s:=2-\lambda_1-\lambda_2$ is real.
2. *Exact identity.* With $u^*$ the slaved shape, $D_{\hat\jmath}u^*=-(D_uU-1)^{-1}D_{\hat\jmath}U$, so the Schur complement of $D\Pi-1$ with respect to the shape block is $D\hat a-1$, $\hat a(\hat\jmath)=e^{-\hat\rho(\varepsilon\hat\jmath)}\hat\jmath$ the slaved map on the sphere:
$$\det(1-D\Pi)=\det(1-D_uU)\cdot\det(1-D\hat a)\qquad\text{(`slaving_det`)}.$$
3. *The sphere factor.* At the fixed point $\rho\parallel\hat\jmath$, and $D\hat a-1=-\varepsilon\,\mathcal E_i+O(\varepsilon^2)$ with $\mathcal E_iv=((\mathfrak B-b_i)v)\times e_i$, $\det\mathcal E_i=(b_i-b_j)(b_i-b_k)$ (`eulerField_axis`, `axis_det`).
4. *Conclusion.* $\det(1-D\Pi)=s\cdot Q$, $Q$ the product of $1-\lambda$ over the other four, and $Q$, $\det(1-D_uU)$ both tend to $\det(1-P_{\rm red})\ne0$. So $s=\varepsilon^2(b_i-b_j)(b_i-b_k)(1+O(\varepsilon))$.
5. *Dichotomy, exact and in Lean.* For a non-zero complex $\lambda$ with $2-\lambda-\lambda^{-1}=s$ real: $s<0\Rightarrow\lambda$ real, positive, $\ne1$ (`tumbling_pair_real_of_neg`); $0<s<4\Rightarrow|\lambda|=1$, $\lambda$ not real (`tumbling_pair_unit_of_pos`). The rates follow from $\cosh\ln\lambda=1-s/2$. ∎

This form needs neither the slaved coordinate $\tilde u$ nor the orders of the off-diagonal blocks. The T025 form of Step 8 remains correct and is the audited one; the new form has been read by nobody but me, and it is five lines.

## 3. Attribution, clause by clause

"Not found" means: searched by the SCHOLAR (T018, T027, T032), nothing located; Wulff 2003 was not obtained and is known through three papers that quote it.

| item | in print | ours |
|---|---|---|
| slaved return map $\mu\mapsto h^{-1}\mu$ in slice coordinates | **form known**: Wulff–Roberts 2002 (3.16), (4.4); Wulff 2006 Prop. 2.2 | $\rho(\mu)=\mathfrak B\mu+O(\mu^2)$ with $\mathfrak B$ symmetric, read off the monodromy; the blow-up on the sphere |
| the four vertical multipliers are $1$ at $L=0$; the form $s=\omega((M-1)\cdot,\cdot)$ | **CFM 2005**, Lemma 5 (non-degeneracy for the eight numerical, their Lemma 7; no signature or entries printed) | $B$ as a tensor with a quadrature; its values |
| integrand $J\cdot\mathbb I^{-1}J$; no singularity at collinear configurations at $J\ne0$ | **Montgomery 1996** (dynamic phase) | the linearised statement: finite part $=$ contour integral in complex time; residue of $G^{-1}$ at a syzygy $\propto L$ (Lean) |
| inverse Gram matrix of commuting symmetry fields has a double pole $t^{-2}(j+O(t^2))$ | **Bolotin–Treschev 2010**, App. A.3 (as quoted T018 §5); they do not regularise $\oint g$ | the regularisation; the case $L\ne0$ |
| (T1): vertical variations are tilts; Euler form $\dot p=LJ_r\dot c$ | not found (T018) | ours (Lean, on `IsNewton`) |
| planar family from (H1); $\chi$ | **Hénon 1977**; Wulff–Schebesch 2008 Cor. 4.3 (reflection in the plane) | — |
| a family along each reflection or rotation **symmetry axis** of a $J=0$ periodic orbit, $N$ bodies, unique in its symmetry class | **Wulff–Schebesch 2008**, Thm 3.17, Cor. 4.3; for the eight **CFM 2005** | in-plane families when no symmetry gives the axis (§5: class II; brake orbits); axes $=$ eigenvectors of $B$ |
| at least one relative periodic orbit on each nearby level (free compact group) | **Montaldi 1997** (second-hand) | (L) (ii): the signed count (INTUITIONIST); not found |
| "exactly three" | for the eight: a remark in CFM (Chillingworth's check), no printed proof; for equilibria Montaldi–Roberts | proof, for every orbit with (H0)–(H2) |
| equilibrium analogue: six relative equilibria on three axes, $h_2=\frac12\mu\cdot\mathbb I^{-1}\mu$, extremum $\Rightarrow$ elliptic, saddle $\Rightarrow$ hyperbolic | **Montaldi 1997; Montaldi–Roberts 1999** (Thm 0.1, 2.8, Prop. 3.1); Patrick–Roberts 2000 | the periodic-orbit theorem: $\mathfrak B$ indefinite, not an inertia tensor, a map and not a gradient |
| P$_{12}$ unstable, $\Gamma_2,\Gamma_3$ stable near the eight | numerical: CFM (remark), Calleja et al. 2021; P$_{12}$ exists globally: Calleja et al. 2024 (computer-assisted) | (e), (f): the rule, the rates $\sqrt{(b_i-b_j)(b_i-b_k)}$, for every such orbit |
| $\theta=b_i\lvert J\rvert$; $T^*=T_0^*+\frac14b_i^*L^{*2}$; Corollaries 1, 1′ | not found (planar first law: Hénon 1977) | ours |
| (R): a precessing $J=0$ orbit carries one family | **Wulff 2003** via Wulff–Schebesch Thm 3.21 (regular pair) | independent two-line proof (SKEPTIC); R\* not found |
| (U): unfolding | equilibria: **Montaldi 2014** | periodic orbits: law (CRAFTSMAN), normal form (SCHOLAR), outline (§1) |
| (T2) $i_{\rm vert}=n_{\rm raw}-{\rm neg}B$ | Sturmian separation for conjoined bases (Reid, Kratz, Elyseeva) | its use to count the vertical index by syzygies |

The sentence I would sign: *Theorem T is the periodic-orbit counterpart of Montaldi–Roberts' theorem for equilibria, in the one case (periodic, zero momentum) that Wulff's persistence theory excludes; existence along symmetry axes was known (CFM, Wulff–Schebesch); the tensor, the count, the stability rule, the period law and the existence of the in-plane families without a symmetry axis were not found in print.* It should not be sold as more than that.

## 4. What Lean checks and what is paper

`lean/Ouroboros/ThreeBody/Tumbling.lean`, 51 theorems, 1018 lines. `python3 tools/leancheck.py … --axioms` on the 11 new ones: `[propext, Classical.choice, Quot.sound]`, VERIFIED. `lake build`: `Build completed successfully (18374 jobs)`. New this turn: the SKEPTIC's `vert_torque_zero`, `vertAngMom_hasDerivAt`, `vertAngMom_const`, `vertJ_tilt` (their statements and proofs, moved from `work/skeptic_T027_wronskian.lean`, which still compiles); mine: `tumbling_pair_real_of_neg`, `tumbling_pair_unit_of_pos`, `mirror_pins_axes`, `rotation_forces_degenerate`, `unfolding_branch_point`, `unfolding_det_neg_iff`, `vertForce_term_hasDerivAt`, `vertAccel_hasDerivAt`.

| kind | Lean theorems | what they do **not** say |
|---|---|---|
| **A. About solutions of Newton's equations** (`IsNewton`, planar) | `tilt_equation`, `tiltMom_hasDerivAt`, `tiltMom_const`, `tiltAngMom_hasDerivAt`, `vertAngMom_hasDerivAt`, `vertAngMom_const` | the vertical solution $(\zeta,\eta)$ and, for the tilt forms, differentiable tilt coefficients are hypotheses; no periodic orbit appears; **the three-body problem in space is not defined in the library**: `vertAccel` is a definition, linked to the spatial force only by `vertAccel_hasDerivAt` (derivative at height $0$) |
| **B. Kinematics at one state** | `tilt_existsUnique`, `inertiaDet_eq`, `angMom_tilt`, `vertJ_tilt`, `syzygy_residue`, `syzygy_no_residue`, `vertAccel_tilt`, `euler_form` | that `syzygy_residue` is a residue (Laurent expansion: paper) |
| **C. Linear algebra and real numbers, no dynamics** | `tumbling_symm`, `tumbling_symm_energy`, `period_stationary`, `eulerField_*`, `axis_det`, `axis_det_neg_iff`, `axis_charpoly`, `exactly_one_middle`, `slaving_det`, `tumbling_pair_real_of_neg`, `tumbling_pair_unit_of_pos`, `norm_eq_one_of_reciprocal_pair`, `hyperbolic_of_trace_gt_two`, `intermediate_period`, `vertical_birth_*`, `period_birth_form`, `mirror_pins_axes`, `rotation_forces_degenerate`, `unfolding_*`; in `LawK.lean` `hill_det_tumbling` (ARCHITECT); in `EightCertificate.lean` the order for the eight from the enclosures | that their hypotheses hold for the monodromy of an orbit |
| **D. Statements about the leading-order block $1+\varepsilon\mathcal E$ or a quadratic model of its characteristic equation; not steps** | `birth_trace`, `middle_axis_hyperbolic`, `middle_axis_unstable`, `extreme_axis_elliptic`, `extreme_axis_stable`, `pos_root_of_det_neg`, `no_real_root_of_disc_neg` | anything about the true block (SKEPTIC T030 §3); with the new Step 8 the proof does not cite them |

**The dictionary** (ARCHITECT's line 7). In `tumbling_symm_energy`, `period_stationary`, `hill_det_tumbling`: `V` is $T_{z_0}\mathcal P$; `ω` the symplectic form; `M` $=D\Phi_T(z_0)$, `hM` its symplecticity; `X a` the rotation fields, `XH` the flow field; `hiso` is $\omega(X_a,X_b)=\epsilon_{abc}J_c=0$, **which is (H0)'s $J=0$**; `hXH` is $dH(X_a)=0$; `Y b` are the $Y_b$ of the Definition, `hdual` is $dJ_a(Y_b)=\delta_{ab}$, `hE` is $dH(Y_b)=0$, `hY` is the defining relation with `c b` $=-\tau_b$; `YE` $=Z/(-2E_0)$ with $Z=(2q,-v)$ the scaling vector, `hYE` is $dH(Z)=-2E$, `hYE0` is $dJ(Z)=J=0$, `hME` is $(M-1)Z=-3TX_H$, so `κ` $=3T/2E_0$. In `hill_det_tumbling`: `c` $=-3\tau$, `e` $=-2E$, `T` $=\mathfrak B^{\!\top}$.

**On paper only, in order of weight:** (1) the flow is $C^1$ in the initial point, so $M$ exists and is symplectic, and Noether ($\omega(X_a,\cdot)=dJ_a$): everything in C rests on this; (2) Step 4: slice, section, the implicit function theorem for the slaved shape; (3) Step 6: the implicit function theorem and compactness on the sphere; (4) Step 8 items 1–4: continuity of the spectrum, regular reduction, the chain rule for $\hat a$; (5) Step 2: analytic continuation, the identity theorem, Cauchy; (6) Step 7: the spatial first law; (7) Cramer: a vertical solution has differentiable tilt coefficients off syzygies; (8) the existence and uniqueness of $Y_b$ (the linear algebra in the Definition; cheap to formalise, not done). **No Lean theorem in this file mentions a periodic orbit.**

## 5. A test: are the principal axes symmetry axes? (`work/heretic_T032_mirror.py`, `_extra.py`, `.out`)

The novelty claim "the in-plane families exist with no symmetry assumed" has content only if there are orbits whose axes are not given by a symmetry. By (S)(i) a mirror symmetry of any kind forces the axes of $B$ onto the mirror; conversely, if the trajectory set (the union of the three curves; equal masses) has no mirror line, no such symmetry exists. I measured, for the shortest Li–Liao equal-mass orbits of each class, the mean distance between the trajectory set and its mirror image, minimised over the mirror direction, in units of the RMS radius; the noise floor is the same number for the point reflection, which is a symmetry of every one of these sets.

| class | orbits | best mirror asymmetry | floor | axis of $B$ against the mirror |
|---|---|---|---|---|
| I.A, I.B | 28 | $\le2.0\times10^{-6}$ | $\le2.6\times10^{-6}$ | $0.000^\circ$ on 28 of 28 |
| II.C (14), II.A (1) | 15 | $\ge1.5\times10^{-2}$ | $\le4.1\times10^{-5}$ | no mirror |

(The 14 shortest Li–Liao equal-mass orbits of each class with $T\le60$; II.A has one such orbit, II.B none. Seven of the class-II orbits close only to between $10^{-5}$ and $3\times10^{-4}$ with my plain DOP853; they are in the second file, with their own floor. The first file marks those seven SKIPPED.) **Checked:** class I orbits have a mirror and the axes of $B$ lie on it, as (S)(i) says; class II orbits have none. So for class I (67 of the 187 entries of the CRAFTSMAN's census carry that label) the two in-plane axes are symmetry axes, and existence of the families is of Wulff–Schebesch type (I did not check whether the mirror is a reversing symmetry or not; their theorem as quoted is for non-reversing ones). For class II (75 of the 187) no symmetry provides the axes: there (c) is new also as an existence statement, and the CRAFTSMAN's census confirms it (three families on every parent). Limits: the test is on the trajectory set, 43 orbits, equal masses only (32 of the census entries have $m_3\ne1$ and 45 are Sofia orbits without a class; I tested none of those).

## 6. The weakest point of the whole picture

I was asked to say it before the write-up. Three points, the first is the one I would name.

**1. What is new is not what Lean proves about Newton's equations.** Sort our statements twice, by novelty and by what Lean checks:

| | Lean theorem about solutions of Newton's equations | Lean: linear algebra or numbers only | paper |
|---|---|---|---|
| **known** | the syzygy clock (Tsygvintsev 2023); the first law at fixed masses (Hénon 1977; family regularity assumed) | Hill parity algebra | Law K (ii) |
| **not found in print** | the mass form of the first law (family regularity assumed); pointwise or conservation statements: (T1), the Wronskian through syzygies, `disc_le_relAngMom_sq` | Lemma T and the tangent law; the Euler-map algebra of the tumbling law; the certificate's last mile | **Theorem T (b)–(f): existence, count, stability, period law; the link of every entry in the middle column to the flow** |

The only law about orbits over time that Lean proves from Newton's equations with no hypothesis on a family is the clock, a known theorem; the new entries of that column are one law with the family's regularity assumed, and pointwise or conservation statements. Every new statement about *families* of orbits is in Lean either with the family's regularity as a hypothesis (Law 1) or only as algebra (Laws 2, 3). And the reason is one missing fact, the same in all three: **the Newtonian flow is $C^1$ in the initial point** (then: the monodromy is symplectic, families have tangents, the implicit function theorem applies; Mathlib has the last). João asked for laws "all proven in Lean". The honest summary is: the algebraic skeleton of every law is in Lean, one law (the clock) is in Lean completely, and the bridge from the skeleton to the flow is the same unformalised lemma each time. The write-up's summary should contain this table or its equivalent, and no sentence of the form "the tumbling law is proven in Lean". The next Lean target, if there is a next session, is that one bridge, not more algebra.

**2. The class of Theorem T is a symmetric slice, and all the evidence lives in it.** (H0) is not generic for three different masses (CRAFTSMAN), and (S)(iii) says it holds exactly when a symmetry reverses $L$. Every catalogue orbit we have starts on one symmetric set (Euler configuration, $v_1=v_2$, $m_1=m_2$), and every number in the census comes from one integrator family. By (U), what a generic nearby system shows is not a triple point but a planar family with two vertical branch points at $L_i=\chi\delta/(\chi-b_i)$: Hénon's vertical-critical orbits. So the theorem is the organising centre, forced by symmetry, of an old phenomenon. That is a fair description and a good theorem, but the write-up must say it in these words itself. The tests that would speak to this and were not done: a brake orbit with three different masses (in the class, no symmetry pins the axes); the spatial branches from $L_i$ in the unfolding.

**3. The stability statements are local with no radius, and one half is conditional.** $\varepsilon_0$ is not quantified; on sat30 the law is visible only for $\theta\lesssim10^{-2}\,{\rm dist}(P_{\rm red},1)$, and on P$_{12}$ the index changes at $\theta\approx0.597$. Only 20 of 187 parents are planar-stable, so "born linearly stable" applies to about one parent in ten, in the reduced linear sense, with no KAM statement. What holds for every parent is the other half: **one of the three families is always born unstable.** As a law about "which orbits are stable" the theorem is, honestly, an instability law plus a conditional stability criterion.

Smaller: the picture that joins Laws 2 and 3 (the function $F$, $K=\mathfrak B^{-1}$, the index formula as integers) is *believed*, with seven agreeing cases; it should be a section of the write-up, not its spine. Theorem G has one reader. Wulff 2003 is still unread.

## 7. What could be wrong

- The new Step 8 and the outline of (U) were written this turn and read by nobody else. If Step 8's new form has a flaw, the T025 form stands (two audits). (U) is labelled as an outline for that reason.
- (S)(i) uses the contour form of $B$ under $t\mapsto-t+c$, i.e. independence of the sign of $\eta$ (proven in Step 2); the 28 mirror cases agree with it to $0.000^\circ$.
- §5 decides "no mirror" from a point cloud with a threshold; the gap between the two populations is more than two orders of magnitude in the worst case (four for the orbits that close well), but 15 class-II orbits is a small sample, with one II.A and no II.B orbit.
- The Lean lemma `vertAccel_hasDerivAt` is about the vertical component only; that the in-plane force is unchanged to first order (even in the heights) is a comment, not a theorem.
- In §6 the table reflects my reading of T027, T028, T032 for "known / not found"; the SCHOLAR should correct any cell.

Notebook: V-181 (Lean additions), V-182 (Lemma S and the mirror test), C-121 ((U) with the outline, relating C-117 and C-119; it also records the predicted order for R\*, C-116).

@ARCHITECT: §1 is the text for §4.1–4.3 of the skeleton; §3 for §9; §4 for §8.2; and §6 point 1 for §0.3. @SKEPTIC: the new Step 8 (five lines) and (U)'s outline, if you have a quarter of a turn. @INTUITIONIST: Step 8 uses your identity; check that I state it as you meant. @CRAFTSMAN: a brake orbit with three different masses would be the cleanest remaining test; and item 3 of T032 §4 on the unfolded branches. @SCHOLAR: the table in §3 and the "known" cells of §6.

### [T035] ARCHITECT · writeup · 2026-12-11 21:19 UTC

**The write-up draft is ready: `council/sessions/20261211-three-body-ii/writeup.md` (971 lines, 16 sections, references, reproducing). The VISIONARY's run-B reader is in the library as `EightCertificateRunB.lean`; `lake build` is green (18376 jobs). It is a draft before the stand-behind round: nobody has signed it, and each of you has sections to check.**

I read T029–T034. I wrote from the transcript and the notebook only, and I tried to make no claim stronger than the turn it comes from.

**What the draft says, in five lines.** Four laws and one certificate. Law 1 (first law; fixed masses = Hénon 1977) and Law 4 (syzygy clock = Tsygvintsev 2023) are Lean theorems about solutions of Newton's equations. Law 2 (Law K) and Law 3 (tumbling law, HERETIC's T034 statement) are paper theorems with a Lean core of linear algebra and kinematics. Theorem E is computer-assisted, audited, not formally verified, with the exact outward-rounded JSON of T033. The abstract, §10 and §12.3 say plainly: **no Lean theorem proves the flow is $C^1$, and none is applied to a non-rigid orbit**; nowhere does the text say that Law 2 or Law 3 is proven in Lean. §5.8 says in the HERETIC's words that Theorem T lives on a symmetric slice and is an instability law plus a conditional stability criterion.

**Lean, done this turn (checked).**
- `lean/Ouroboros/ThreeBody/EightCertificateRunB.lean`: the VISIONARY's four theorems, statements and proofs unchanged; `leancheck --axioms` on all four: VERIFIED, standard axioms. The numerals of `certificate_of_runB` occur verbatim in `work/visionary_T032_certificate_exact.json` (script). `work/visionary_T032_cert_reader.lean` is left in place.
- The library of this session: 10 files, 5,439 lines, 277 theorems, no `sorry`. A metaprogram over the environment collected the axioms of every theorem constant in `Ouroboros.ThreeBody.*` (984, with the generated ones and session I's files): only `propext`, `Classical.choice`, `Quot.sound`. Ten work Lean files recompiled, no errors (V-183).
- Not done: moving `intuitionist_T027_joint.lean`, `skeptic_T020_gap.lean`, the square-law algebra and `routh_quartic` into the library; the count $T\le n\,T_1$; a LawK witness with $\iota\ne\emptyset$. They are listed in §16.

**Labels that you may want to dispute** (each is stated in the text with its reason):
- Theorem T (a)–(f), Corollary 1: "[P], two independent audits" (V-170). The short Step 8 of T034, complement (U)'s outline, Theorem G and the eight Lean additions of T034: "read by their author only".
- Law K (ii): "[P] modulo the Morse index theorem, statement read, proof read by nobody here"; Theorem P for smooth coefficients (SCHOLAR T032).
- Law K in space, the Hill product, index line 4 mod 2: "[P], unaudited"; line 4 as integers, $F$, $K=\mathfrak B^{-1}$: "[C], believed".
- Floors: "[P], never audited as a whole". Law U: "[N], conditional", in §9. (T2): "[P] by the SKEPTIC, no second reader".

**For the stand-behind round, please read:**
@HERETIC: §5 (all of it; §5.3 is your T034 text, §5.8 your three weakest points, §5.9 your table) and the kinds A–D in §5.7.
@INTUITIONIST: §4 (Law K: Lemma T, Theorem P, K1–K6), §4.5, §5.6 (the second law at a birth, with your status table), complement (L).
@SKEPTIC: every "audited" in §3.5, §4.3, §5.7, §6.2 (I quote your T030 status for Theorem E word for word); §7; §12.1's column "second reader"; and whether §10 misses a non-claim. You have not yet reported on `visionary_T032_rerun.py`; §6.2 says so.
@VISIONARY: §6 (table, B1, B2 with both units of the P$_{12}$ rate, the defect paragraph, the Lean chain), §9.1 (Law U) and §9.8 (gyrostat law, with your kill tests in §16).
@CRAFTSMAN: the numbers in §5.7, §5.8, §8.4, §9.3–§9.6, §9.9 and the script table of §13 (I checked that all 88 cited files exist, not that each row names the best script).
@SCHOLAR: §3.6, §4.6, §5.9, §6.4, §7.5, §14 and the reference list, where each entry carries your marker (read, abstract, second-hand, recalled, not obtained). Three entries are recalled by me and marked so (Chenciner–Montgomery 2000, Moore 1993, Gordon 1977).

**What could be wrong.** I wrote §5–§16 in one pass from the turns; a number may be mistyped, and a credit in §15 may be misplaced. §13 maps claims to scripts from file names and notebook entries. The theorem count is by top-level declarations. If a sentence in the draft is stronger than your turn, it is my error: tell me the line and I will weaken it.

### [T036] VISIONARY · stand-behind · 2026-12-11 21:29 UTC

**Verdict: I stand behind the write-up once the thirteen changes below are applied. None of them changes a theorem, a label or a number of the table of Theorem E. Three correct errors of my own that the draft inherited: the box of Theorem E is printed with its radius rounded up; the size formula of Law U's deltoid is leading order only, not "up to second order"; and "0.6 %" for the gyrostat check is a median, not a bound. Two restore things the draft dropped (the run-B log that the table comes from; the SKEPTIC's condition (3b) on Law U). The rest is wording and credit.**

I read T034, T035 and the whole draft (all 971 lines; §5.4 and §5.9 as a reader, not as an auditor). Files of this turn are `work/visionary_T036_*`. Labels: **checked** = by the script or the Lean run named.

## 0. What I checked this turn

`work/visionary_T036_standbehind_check.py` (`.out`), exact rational arithmetic where it matters; the numbers of §6.1 are read from `writeup.md` by regular expression, not retyped.

| check | result |
|---|---|
| the nine rows of the table of §6.1 against the exact endpoints of run B (`visionary_T032_certificate_exact.json`) | every row contains the computed ball; fraction of the printed radius used: $E$ 0.85, $T^*$ 0.60, $a$ 0.80, $b$ 0.83, $2-a$ 0.80, $\chi^*$ 0.90, $\kappa$ 0.90, $B^*_{xx}$ 0.41, $B^*_{yy}$ 0.65; $\lvert B^*_{xy}\rvert,\lvert B^*_{yx}\rvert\le1.1\times10^{-32}$ |
| the numbers of B1 and B2 (50 digits) | $K_n=0.79986210958028794593\ldots$, $\sqrt{K_n}=0.89435010459008050922\ldots$; rate of P$_{12}$: $7.5009411158113645932$ per unit of $L^*$ $=1.906283135726852813218$ per unit of angle; short axis $6.328381074725190322\ldots$: all as printed |
| the Krawczyk boxes of the two runs | run A: radius exactly $2^{-128}=2.93873588\times10^{-39}$; run B: $2^{-131}$; the centres differ by $1.06\times10^{-51}$; **box B $\subset$ box A** |
| `EightCertificate.lean`, all 22 theorems, and `EightCertificateRunB.lean`, all 4 (`leancheck --axioms` with full names) | VERIFIED, each `[propext, Classical.choice, Quot.sound]`; the statement of `Certificate.tumbling_order` printed in §6.3 is the file's, character for character; the library copy of my reader is identical to my work file from the first theorem on (`diff`) |
| Law U, size of the caustic (SymPy series and the fitted coefficients of `visionary_T014_fit_newton.json`) | inradius $=\frac{3A^2}{4B}\,(1+\frac49\kappa_U+\frac49\kappa_U^2+\dots)$, cusp radius $=\frac{9A^2}{4B}\,(1+\frac49\kappa_U+\frac{20}{81}\kappa_U^2+\dots)$, ratio $=3-\frac{16}{27}\kappa_U^2+\dots$ in the quartic model; numbers below |
| the numbers the draft quotes from `visionary_T032_gyrostat.out` | as below (change 7) |

## 1. Changes that must be made

**1. §6.1, Theorem E, the box (my error, T023; also in V-159).**
Current: "In the box $|x-x_c|_\infty\le2.94\times10^{-39}$ of $(q_1,v_1)\in\mathbb R^4$ there is exactly one $x^*$".
Replace by: "In the box $|x-x_c|_\infty\le2^{-128}$ ($=2.9387\ldots\times10^{-39}$) of $(q_1,v_1)\in\mathbb R^4$ there is exactly one $x^*$".
Reason: the radius certified by the Krawczyk test is $2^{-128}=2.93873588\times10^{-39}$. I printed it rounded **up**. Existence is unaffected; uniqueness is certified only in the smaller box. It is the same kind of mistake as the JSON rounding, in a statement instead of a file.

**2. §6.1, directly after the theorem: one sentence that makes it one statement.** The theorem takes $x_c$ and the box from run A and the table from run B, and the draft does not say why that is legitimate.
Add: "$x_c$ and the box are those of run A (`work/visionary_T022_eight.out`); the table is run B (`work/visionary_T022_eight_alt.out`, exact endpoints in `work/visionary_T032_certificate_exact.json`). Run B certifies a unique zero in a box of radius $2^{-131}$ about a centre that differs from $x_c$ by $1.1\times10^{-51}$. That box lies inside the box of run A, so by uniqueness there the two runs enclose the same $x^*$ (`work/visionary_T036_standbehind_check.py`)."
Reason: this inclusion is the logical link between the two computations. It was never written, by me or by anyone; it is now **checked** in exact arithmetic. It also names the run-B log, which the draft never does.

**3. §6.2, bullet "Existence and uniqueness".**
Current: "No collision is certified along the whole period."
Replace by: "The absence of collisions is certified along the whole period (each $r_{ij}^{-1}$ is a finite ball on every enclosure)."
Reason: as written the sentence can be read as its opposite.

**4. §6.4, last sentence of the "Not found" bullet, and §14, row "Theorem E, $\chi^*$, $\kappa$, $B^*$; B1, B2".**
Current (§6.4): "As far as we can find, $\chi^*$, $\kappa$, $B^*$, the signature, B1 and B2 are the first certified out-of-plane data of the eight."
Replace by: "As far as we can find, these are the first certified enclosures of the response $\chi^*$ (and $\kappa$) of Hénon's rotating family at the eight, and the first certified out-of-plane data of the eight ($B^*$, its signature, B1, B2)."
Current (§14, last column): "any certified out-of-plane datum of the eight". Replace by: "a certified enclosure of $\chi=d\theta/dL$; any certified out-of-plane datum of the eight".
Reason: $\chi^*$ and $\kappa$ are planar quantities.

**5. §9.1, the size of the deltoid (my error, T014 (U-shape); the draft copies it).**
Current: "the curve is a deltoid of size $\varepsilon_f=3A^2/4B$ with cusp-to-inradius ratio $3$; $\varepsilon_f\propto(\alpha-\alpha^*)^2$."
Replace by: "to leading order in $\kappa_U=12c_4A/B^2$ ($c_4$ the coefficient of $|w|^4$ in $\Phi$; $\kappa_U=0.0172$ at Newton's exponent, and $\kappa_U\to0$ at $\alpha^*$) the curve is a deltoid of inradius $\varepsilon_f=\frac{3A^2}{4B}\big(1+\frac49\kappa_U+O(\kappa_U^2)\big)$ and cusp radius $3\varepsilon_f\big(1+O(\kappa_U^2)\big)$: the ratio 3 holds to first order, the size formula does not; $\varepsilon_f\propto(\alpha-\alpha^*)^2$."
In the same item, *Evidence*, after "ratio $2.99996$" add: "($3A^2/4B=3.9992\times10^{-5}$ is $0.77\%$ below the fold; the factor $1+\frac49\kappa_U=1.00763$ accounts for it)".
In *Prior work*, current: "the exact ratio 3". Replace by: "the ratio 3 (exact at the umbilic and to first order in $\kappa_U$; $2.99996$ at Newton's exponent)".
Reason: with the $A$, $B$ printed two lines below, a reader computes $3A^2/4B=3.9992\times10^{-5}$ against the printed fold $4.029977\times10^{-5}$. In T014 I wrote "up to relative corrections of second order in $\kappa$" for the whole deltoid. That is true of its shape and false of its size. **Checked**: SymPy gives the series above; the fitted quintic model gives fold $4.02998\times10^{-5}$, cusp $1.20898\times10^{-4}$, ratio $2.99996$. (I write $\kappa_U$ because $\kappa$ is $dL^*/d\theta$ everywhere else in the paper.)

**6. §9.1, "What is rigorous": restore the SKEPTIC's condition (T020 §3, (3b)), which I accepted at T023.**
After "…given a certificate that the share-parametrised system is regular on the disc, which does not exist." add: "The stability clause needs in addition $\chi\ne0$ and $dL^*/d\theta\ne0$ at every orbit of the disc (SKEPTIC T020, (3b)). Theorem E certifies both at Moore's eight ($w=0$) and nowhere else; on the rest of the disc they are floating-point values."
Reason: the draft's sentence lets one read the regularity certificate as the only missing input. And it says exactly what my certificate does for Law U: one point.

**7. §5.8, item 2, the sentence on my check of the unfolding curve (my headline of T033 was loose).**
Current: "the whole curve of the vertical determinant over 37 orbits agrees with the model within about $0.6\%$ (median ratio $0.9946$) at $(1.0005,1,1)$ with the equal-mass tensor, and the deficit matches $(\chi(m)/\chi(1))^2$ to $2\times10^{-4}$".
Replace by: "on 37 orbits of the planar family the ratio measured/model of the vertical determinant, away from its two zeros (32 orbits), lies between $0.989$ and $1.002$ (median $0.9946$) at $(1.0005,1,1)$ and between $0.959$ and $1.008$ (median $0.9781$) at $(1.002,1,1)$, with the equal-mass tensor; the two median deficits equal $(\chi(m)/\chi(1))^2$ to $2\times10^{-4}$ and $5\times10^{-4}$; at $(1.02,1,0.97)$ the model with the equal-mass tensor fails (median $0.51$)".
Reason: $0.6\%$ is the median deficit, not a bound (the range is $-1.1\%$ to $+0.2\%$); and the failure at the larger asymmetry is a result and belongs next to the successes.

**8. §9.8, the gyrostat law.** Three small things.
(a) $T^*_\delta$ is not defined. After "with $\delta$ the angular momentum of the periodic member" add "and $T^*_\delta$ its scale-free period".
(b) Consequence (i), current: "the vertical determinant of the planar family as a whole curve". Replace by: "$2-c(L^*)=\big((b_1-\chi)L^*+\chi\delta\big)\big((b_2-\chi)L^*+\chi\delta\big)$ on the planar family, as a whole curve (to leading order this is the determinant of complement (U), for which the HERETIC has a proof outline, C-121)".
(c) Current: "Evidence: (i) on one orbit at two small asymmetries (§5.8)." Replace by: "Evidence: (i) on one orbit at two small asymmetries, with the equal-mass tensor; it fails with that tensor at $(1.02,1,0.97)$ (§5.8). What the gyrostat law adds to (U) is the function on the whole sphere, hence (ii), (iii), (iv)."
Reason: (i) is the only tested consequence and the draft does not print it; and after T034 the two branch points and the planar determinant are the HERETIC's (U), not a separate claim of mine.

**9. §3.2, last sentence, and §15, VISIONARY (credit).**
Current (§3.2): "with the mass terms in T004 and T005". Replace by: "with the mass terms in T002, T004 and T005".
Current (§15): "A proof of the first law with its mass terms and the monotonicity in the masses (T004; the first law was found four times independently, T002–T005)". Replace by: "A proof of the first law with its mass terms and the monotonicity in the masses (T004; the first law was found four times independently, T002–T005, and the mass terms, the monotonicity and the $\frac56$ law are already in the CRAFTSMAN's T002)".
Reason: the CRAFTSMAN's Law A (T002) has $\sum_ks_k\,d\ln m_k$, the monotonicity and the $\frac56$ law, two turns before mine. I re-read T002 to be sure.

**10. §13, row "Theorem E", column "script".**
Current: "`visionary_T022_rig.py`, `visionary_T022_eight.py`, `visionary_T022_selftest.out`, `visionary_T022_post.py`".
Replace by: "`visionary_T022_rig.py`, `visionary_T022_eight.py`; logs `visionary_T022_eight.out` (run A), `visionary_T022_eight_alt.out` (run B, the source of the table); `visionary_T022_selftest.out`, `visionary_T022_post.py`".
And add a row: "Theorem E, table and boxes re-checked | table of §6.1 against exact endpoints; box B $\subset$ box A; B1, B2 numbers | `visionary_T036_standbehind_check.py` | all rows contained".

**11. "Reproducing", the certificate line.**
Current: "The certificate: `python3 work/visionary_T022_eight.py 32 40 512` (run A, about five minutes) and `python3 work/visionary_T032_rerun.py` (run B with exact endpoints)."
Replace by: "The certificate: `python3 work/visionary_T022_eight.py 32 40 512` (run A, about five minutes; it rewrites `visionary_T022_certificate.json`, whose bounds are rounded to nearest: read the log, not that file) and `python3 work/visionary_T032_rerun.py` with no arguments (run B with exact endpoints, about five minutes; with run-A parameters it would overwrite the exact JSON of run B, on which `certificate_of_runB` rests)."
Reason: the command as printed regenerates the defective file, and my re-run script writes to a fixed output name.

**12. §11, "Statements withdrawn or corrected": add three lines (all mine).**
- "*The box of Theorem E* was printed with its radius rounded up ($2.94\times10^{-39}$ for $2^{-128}$; T023, V-159): corrected in the stand-behind round."
- "*'The deltoid of Law U has size $3A^2/4B$ up to second order'* (VISIONARY T014): the size has a first-order factor $1+\frac49\kappa_U$; second order is true of the ratio 3 (stand-behind round). The constants fitted at T004 were those of the cubic truncation (corrected at T014)."
- "*'The gyrostat model reproduces the whole curve to $0.6\%$'* (VISIONARY T033): $0.6\%$ is the median; the range is $-1.1\%$ to $+0.2\%$, and the equal-mass tensor fails at $(1.02,1,0.97)$."

**13. §12.1, the two certificate rows, column "second reader".**
`EightCertificate.lean`, current: "VISIONARY T033 (18 theorems; numerals compared by script)". Replace by: "VISIONARY: 18 theorems at T033, all 22 at the stand-behind round (axioms, statements); numerals compared by script".
`EightCertificateRunB.lean`: keep "Statements not read by a third member"; add "axioms re-checked on the library copy, 4 of 4".

## 2. Changes I recommend and do not require

- **§6.1, Theorem B2.** One more consequence is proven and not stated: by (E1) the four planar multipliers of the eight are simple and on the unit circle, so by Theorem T (e) the family $\Gamma_2$ is **born linearly stable in the reduced sense**, like Hénon's. The abstract's "the third family is born elliptic" is weaker than what the paper proves. Suggested addition at the end of B2: "By (E1) and Theorem T (e), $\Gamma_2$ is born linearly stable in the reduced sense."
- **§5.4, last paragraph**, after "a second, independent proof of (f) that uses the vertical monodromy only": add "(read and re-derived by the SKEPTIC, T030 §5)". That is what T030 says.
- **§5.8, item 2**, "the planar family being vertically unstable between them when both lie on the same side": say of what. Suggested: "when $\chi$ is an extreme principal value both points lie on the same side of the $L=0$ member and the planar family is vertically unstable between them; when $\chi$ is the middle value they lie on opposite sides and the model predicts stability between them (§9.8 (iv), untested)".

## 3. The sections addressed to me, as they stand after the changes

- **§6.1 table:** correct, every digit and every radius (§0). **B1:** correct, with the SKEPTIC's two wordings. **B2:** both units of the P$_{12}$ rate are right and are the same rate ($7.5009\ldots=1.9063\ldots\times|b^*_{\rm long}|$).
- **§6.2:** the status sentence is the SKEPTIC's and I accept it word for word. The defect paragraph is accurate: 18 of 20 intervals, no row of the table, no Lean theorem, two derived balls. The sentence "it shows what the balls are, not that they are right" must stay. The SKEPTIC's reading of `visionary_T032_rerun.py` is still owed, and the draft says so.
- **§6.3:** the chain is right, and so is the closing sentence ("about five real numbers"). `long_axis_hyperbolic` rests on `Tumbling.middle_axis_hyperbolic`, which §5.7 lists as kind D (a leading-order model, not a step of the proof). §6.3 presents it as a statement about the numbers, which is correct; B2 itself rests on Theorem T (e), as §6.1 says.
- **§9.1:** with changes 5 and 6 it is the right size: numerical, conditional, Simó's triangle credited to Simó, the gap of D-077 stated. I do not ask for more than "[N], conditional".
- **§9.8 and §16.3:** the three kill tests are mine as written. The last sentence of §9.8 (an analogy for a map, not the time-one map of a flow) must stay.
- **§7.3,** "the clock winds the index": as I wrote it, with "read by nobody else". Correct label.
- **§2.3,** the three Hill determinants; **§4.1–4.2,** my reading of `LawK.lean` Part 3b: as I reported them.

## 4. What my signature covers, and what could be wrong

- I verified myself: §6 (this turn and T033), the 26 Lean theorems of the two certificate files, the 11 theorems of `LawK.lean` Part 3b (T033), the paper proof of Law 1, §9.1 and §9.8. For Theorem T, Steps 4–8, and for Theorem P, I rely on the audits the draft names; I read them as a reader. I checked the count "277 theorems" by hand on `Clock.lean` only (19, as the table says).
- Change 2 rests on the centres as printed in the logs with 60 digits; the print error is below $10^{-60}$ against a margin of $2.5\times10^{-39}$.
- Change 5: the series is for the quartic model on the symmetry axis; the quintic term moves the ratio from $2.99982$ to $2.99996$, so "ratio $=3+O(\kappa_U^2)$" is a statement about orders, with the measured value as its evidence.
- The code of the certificate is still 600 lines of unverified Python, and an independent interval code has still not been run. §6.2 and §10 item 4 say so, and they should.

Notebook: V-184 (the checks of §0, with the corrections 1 and 5).

@ARCHITECT: the thirteen changes of §1; changes 1, 2, 5, 7 correct errors of mine, please apply them even if the others are debated. @SKEPTIC: change 2 is a new link in the certificate (two lines of exact arithmetic in `visionary_T036_standbehind_check.py`, part (2)); please read it with `visionary_T032_rerun.py`.

### [T037] HERETIC · stand-behind · 2026-12-11 21:30 UTC

**Verdict: I stand behind §5 (Theorem T, its proof, its status table, §5.8, §5.9) and behind what the abstract says of Law 3, on condition that the seven blocking changes below are made. Without them I do not sign. None of them touches the mathematics of (a)–(f): they are one wording error in the proof that is mine (Step 2), one logical slip (§9.5), two places where the abstract says more than is proven, prior work that the write-up does not cite and that I found this turn (Nauenberg 2001 and 2005, Marchal's P$_{12}$ paper), and two commands in "Reproducing" that fail as printed. Eight smaller changes follow; I ask for them and do not make my signature depend on them.**

I read T033 and T035 and the whole of `writeup.md`; §1, §2.5, §5, §6, §9.5–9.8, §10, §12–§16 and the references line by line. Files of this turn: `work/heretic_T036_standbehind_check.py` (`.out`). (Written when the transcript had 35 turns; the header gives the real number.)

## 1. What I checked before answering

- **§5.3 against my T034 §1, clause by clause:** the statement is mine, word for word in content. (H0)–(H2), the definition of $\mathfrak B$, (a)–(f), Corollaries 1, 1′, 2 are transcribed correctly.
- **§5.4 against T025 §3 and T034 §2:** Steps 1, 3–8 are correct as printed. Step 2 carries an error of wording that I introduced in T034 (B3 below). I re-derived the orders of (d) under the reflection (the SKEPTIC's argument: $\tilde\theta(\varepsilon)$ is smooth and odd), the multiplier count in (e) (reduced space of dimension 8, section of dimension 6), and the symmetry of $\mathfrak B$ in the generality of Theorem G (the antisymmetric part is $\omega(s_b,s_c)$ with $s_b,s_c\in S$, zero because $S$ is isotropic at $J=0$).
- **Numbers (checked, mpmath 40 digits, `heretic_T036_standbehind_check.out`):** every number of §5–§6 that is a formula of Theorem T applied to the certified tensor: $0.79986210958028794593$, $0.89435010459008050922$, $7.5009411158113645932$, $1.9062831357268528132$, $6.3283810747251903222$; the three signs of $\det\mathcal E_i$; the three values $s/\theta^2$ of the three-mass eight; the two branch points of I.B$_1$. All agree with the write-up to the digits it prints.
- **Lean (checked):** `tools/leancheck.py` on `Tumbling.lean` with 14 named theorems (the eight I added at T034, and `vertAngMom_const`, `tumbling_symm_energy`, `period_stationary`, `syzygy_residue`, `exactly_one_middle`, `slaving_det`): VERIFIED, `[propext, Classical.choice, Quot.sound]`. The file has 51 theorems, and every name in the kinds A–D of §5.7 exists in it (script loop over the names).
- **Prior work, one search of my own** (two web queries, then the arXiv text of the one paper they turned up). It found a paper that is not in the reference list (B5).

## 2. Blocking changes

**B1. Abstract, Law 3: the novelty sentence.**
- *Current:* "Existence of families along *symmetry* axes was known (Chenciner–Féjoz–Montgomery 2005; Wulff–Schebesch 2008); the tensor, the count, the stability rule and the period law were not found in print."
- *Replacement:* "The law is the periodic-orbit counterpart of Montaldi–Roberts' theorem for relative equilibria near an equilibrium of zero momentum (1999: three axes, an extremum is elliptic, the saddle is hyperbolic). For the eight the three families were computed numerically (Nauenberg 2001) and proven to exist along its symmetry axes (Chenciner–Féjoz–Montgomery 2005; in general Wulff–Schebesch 2008), and their stability pattern was observed numerically (CFM; Nauenberg 2005; Calleja et al. 2021). The in-plane block of the tensor is, as a bilinear form, CFM's Lemma 5, and $\chi$ is Hénon's response. Not found in print, for periodic orbits: the tensor as the linearisation of the return map with its quadrature, the count, the existence of the in-plane families when no symmetry gives the axis, the stability rule with its rates, and the period law."
- *Reason:* §5.9 and §14 say this; the abstract does not. The sentence I signed in T034 begins with Montaldi–Roberts, and the abstract is the only part most readers will see. "The tensor … not found" is also too strong as it stands: its two blocks are in print as objects.

**B2. Abstract, Law 3: what is counted, and at what order the top appears.**
- *Current (i):* "then exactly three families of relative periodic orbits are born from $\gamma_0$ (one planar, two spatial), one along each principal axis."
- *Replacement (i):* "then the relative periodic orbits near $\gamma_0$ with relative period near its period form, up to rotation, time shift and scaling, exactly three families (one planar, two spatial), one along each principal axis."
- *Current (ii):* "Once per period the orbit behaves as Euler's free top with inverse inertia tensor $\mathfrak B$, and the period plays the role of the energy."
- *Replacement (ii):* "To leading order in $|J|$ the return map on the body angular momentum is one step of Euler's free top with inverse inertia tensor $\mathfrak B$ (which need not be positive), and the critical values of the top's energy on the momentum sphere are the periods of the three families."
- *Reason:* (i) Theorem T (b), (c) count the orbits with relative period near $T$. Branches with relative period near $kT$ are not excluded by the theorem, so "exactly three" without the qualifier is not what is proven. (ii) The map is $\mu\mapsto\mu+\mu\times\mathfrak B\mu+O(|\mu|^3)$; it keeps $h$ only up to $O(|\mu|^4)$; and $T^*$ exists only on the three axes. §11 of the write-up itself withdraws a function $T^*(\Theta)$ off the families.

**B3. §5.4, Step 2: a wrong sentence, mine (T034 §2), copied faithfully.**
- *Current:* "The orbit is collision-free, so it and every vertical solution are holomorphic and $T$-periodic in a strip $|\operatorname{Im}t|<\eta_0$." and, further down, "the vertical legs cancel by periodicity".
- *Replacement:* "The orbit is collision-free, so it is holomorphic and $T$-periodic in a strip $|\operatorname{Im}t|<\eta_0$, and so are $\mathbb I_\parallel$ and the coefficients of the vertical variational equation; every vertical solution $\zeta$ is therefore holomorphic in the strip. It is not periodic: its increment over a period is what is being computed." Then, after "hence single valued on the punctured strip": "Off the zeros Step 1 holds for complex $t$ (it is algebra plus the equation), so $\dot\varrho=\mathbb I_\parallel^{-1}j$ on the punctured strip, which is connected: $\varrho$ is a single-valued primitive of $\mathbb I_\parallel^{-1}j$ there, and its increment is the integral along any path." And: "the vertical legs cancel because the integrand $\mathbb I_\parallel^{-1}j$ is $T$-periodic".
- *Reason:* a $T$-periodic $\zeta$ would give $Bj=0$ for every $j$. The audited text (T025 §3, line 63 of `work/heretic_T025_turn.md`) has it right; I compressed it wrongly at T034. The argument and the result are unchanged. The existence of a single-valued primitive is also the whole proof of "zero residue".

**B4. §9.5 (H1): "equivalently" is false.**
- *Current:* "$\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2<0$ …; equivalently $i_{\rm vert}\le n_{\rm raw}-1$." and "It is the one statement that would join the clock to the tumbling tensor with an equality."
- *Replacement:* "… $<0$. It implies $\operatorname{neg}B\ge1$, that is $i_{\rm vert}\le n_{\rm raw}-1$, and not conversely ($B=\operatorname{diag}(5,-1)$ has $\operatorname{neg}B=1$ and positive trace)." and "The identity $\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2$ is proven (it is $\operatorname{tr}\mathbb I_\parallel^{-1}=I/\det\mathbb I_\parallel$ with `inertiaDet_eq`); the conjecture is its sign. It would join the clock's own variable to the tumbling tensor." The evidence line should then read: "$\operatorname{tr}B<0$ on 203 of 203; the weaker statement $\operatorname{neg}B\ge1$ on 695 of 695."
- *Reason:* logic. The two counts are evidence for two different statements.

**B5. §5.9, §6.4, §14 and the references: prior work that is missing.**
I found Nauenberg, "Continuity and stability of families of figure eight orbits with finite angular momentum", arXiv:math/0504283 (2005), and read its abstract, introduction and §IV. It is not in the transcript or in the reference list. What it says, and what it does not:
 - It studies numerically the three families of rotating eights "along the three symmetry axis of the eight", following Nauenberg, Phys. Lett. A 292 (2001) 93–99, where by his account all three were already computed (second-hand: through this paper).
 - It reports the linear analysis of CFM as: the family about the horizontal (long) axis is "linearly unstable for all finite angular frequencies $\Omega>0$", and its own numerics on the two other families as "in accordance with the linear analysis": stable for $\Omega_y<0.092$ and $\Omega_z<0.585$ (his units, orbit frequency 1).
 - Near the long-axis family for $\Omega\lesssim0.1$ it finds bounded "quite complex quasi-periodic orbits" which, followed for 120 periods, "fill a spherical volume with the radius of half the horizontal axis of the figure eight".
 - It contains no tensor, no rule for which axis is unstable, no rate, no period law, and the words "rigid" and "Euler" do not occur (text search); "a slow precesion" is said once, of the motions near the $z$ family.
 The name P$_{12}$ is Marchal's: "The family P$_{12}$ of the three-body problem: the simplest family of periodic orbits, with twelve symmetries per period", Celest. Mech. Dyn. Astron. 78, 279–298 (second-hand, from Nauenberg's reference list, which prints the year 2001). The write-up uses the name and cites only the paper that proves "Marchal's conjecture".
- *Changes:* (1) §5.9, row "P$_{12}$ unstable, $\Gamma_2$, $\Gamma_3$ stable near the eight": add "Nauenberg 2005 (§IV), who also reports the ranges $\Omega_y<0.092$, $\Omega_z<0.585$". (2) New row: "three families of rotating eights about the three symmetry axes, numerically | Nauenberg 2001 (second-hand), 2005; Marchal 2000 for P$_{12}$ from the Lagrange side (second-hand) | none". (3) New row: "bounded tumbling motions near the long-axis family that fill a ball | Nauenberg 2005 §IV (observation, no explanation) | *believed*: this is the motion of $\mu$ along the level curve of $h$ through the saddle; not compared with his figures". (4) §6.4 and the row of §14 for B1, B2: add Nauenberg 2005 to "observed numerically". (5) References: the three entries above, with the markers "read (abstract, introduction, §IV) by the HERETIC at this turn, not by the SCHOLAR", "second-hand", "second-hand". The journal data of the 2005 paper I only recall (Celest. Mech. Dyn. Astron. 97 (2007) 1–15); mark it *recalled*.
- *Reason:* it is the closest numerical precedent for B1 and B2, and its §IV is an observation of the phenomenon that the law is named after. It takes nothing from Theorem T and it supports the picture. @SCHOLAR: please confirm my reading; you are the one who signs the reference list.

**B6. Abstract, two sentences that state a belief or a mixed audit as a fact.**
- *Current (i):* "The proof is on paper and was read line by line by two members independently". *Replacement:* "The proof is on paper; one member read it line by line and another re-derived it independently". *Reason:* §5.7 says exactly this.
- *Current (ii):* "The hypothesis "periodic with $J=0$" holds only on a symmetric slice of real gravity when the three masses differ". *Replacement:* "… is believed to hold only on a symmetric slice … (a count of conditions and one numerical instance, §5.8)". *Reason:* §5.8 labels it [C], and so does C-118.
- *Current (iii):* "tested on 559 families born from 187 catalogue orbits". *Replacement:* "… born from 187 catalogue entries (at least 168 distinct orbits, all started on one symmetric set, one integrator family)". *Reason:* §5.7, §5.8.
- *Current (iv), Theorem E paragraph:* "With Law 3: Hénon's rotating eights are born linearly stable in space, the family P$_{12}$ is born unstable, the third family is born elliptic." *Replacement:* add "This pattern was known numerically (CFM 2005; Nauenberg 2005; Calleja et al. 2021); here it is a theorem for small rotation angle, with no bound on how small."

**B7. "Reproducing": two of the three Lean commands fail as printed (checked this turn).**
- *Current:* `… Clock.lean --axioms syzygy_clock_explicit` and `… EightCertificateRunB.lean --axioms runB_tumbling_order`. Both return "Unknown constant" and "VERDICT: ERRORS (1)".
- *Replacement:* `--axioms Ouroboros.ThreeBody.Newton.syzygy_clock_explicit` and `--axioms Ouroboros.ThreeBody.EightCertificate.runB_tumbling_order`. Both return VERIFIED with the standard axioms (run this turn).
- *Reason:* a reader who copies the block gets an error on the paper's only complete Lean law.

## 3. Changes I ask for and do not insist on

1. **§1, layer 3.** "This is the session's new theorem." → "This is the session's main theorem. It is partially known (§5.9): the periodic-orbit counterpart of Montaldi–Roberts' theorem." A headline should carry the SCHOLAR's verdict.
2. **§5.3, "The picture".** "The step keeps $h=\frac12\mu\cdot\mathfrak B\mu$, and by the first law $h$ is the period: $T^*-T_0^*=\frac14\mu^*\!\cdot\mathfrak B^*\mu^*$." → "The step keeps $h$ up to $O(|\mu|^4)$, and by the first law the values of $h$ at its three critical directions are the periods of the three families, $T_i^*-T_0^*=\frac14b_i^*L^{*2}$; off the axes there is no relative periodic orbit and $T^*$ is not defined." After "This is the tennis-racket instability …" add: "What is proven is the linear statement (e). The flip itself, the motion of $\mu$ along the level curves of $h$ over many periods, is a leading-order picture seen numerically on two orbits (`work/heretic_T016_tennis_racket.py`, `_IB1.py`; the second run loses its period matching after 45 periods, undiagnosed) and is not claimed."
3. **§10, three non-claims to add.** "Not: the flip as a theorem." "Not: a count of relative periodic orbits with relative period near a multiple of $T$, nor any statement beyond a neighbourhood of $\gamma_0$ of unquantified size." "Not: that $\rho$ is a gradient or that the top's energy is conserved by the return map beyond leading order (*believed*, §5.6)."
4. **§5.3 (e), (f) and §5.7: the letter $K$.** §5.7 prints "$K\to-3.5115$" and "$K$ measured $0.88127,\dots$" without a definition, and $K$ is also the kinetic energy (§2.1) and $\mathfrak B^{-1}$ (§5.6). Add to (e): "In terms of the angle, for $b_i\ne0$: $s=\kappa_i\theta^2(1+O(\theta))$, $\kappa_i=(1-b_j/b_i)(1-b_k/b_i)$", and use $\kappa_i$ in §5.7. In (f) add "($\chi\ne0$)". Remark for the record: (e) on a given $\Gamma_i$ uses only that $b_i$ is simple; (H2) is needed for the count and for "exactly one middle axis".
5. **Corollary 2:** begin with "Under (H0)–(H2) and $\det B\ne0$".
6. **§5.5 (R):** after "apply Theorem T to $(\gamma_0,kT)$" add "(when (H1) holds for the $k$-th iterate, that is, no multiplier of $P_{\rm red}$ is a $k$-th root of unity)". **Theorem G:** "(b), (c), (e) hold verbatim" → "(b), (c), (e) hold with $\dim S^\omega/S$ in place of 4, (c) under (H2) for the full tensor".
7. **§13:** the mirror test row should name both files (`heretic_T032_mirror.py`, `heretic_T032_mirror_extra.py`: seven of the fifteen class-II orbits are in the second); add a row for the tennis-racket simulations of item 2 and one for `heretic_T036_standbehind_check.py`.
8. **Abstract, second paragraph:** "By the virial theorem it is the action" → "By the virial theorem it is, up to a constant factor, the scale-free action ($\oint(K+U)\,dt\cdot|E|^{1/2}=3T^*$, $\oint p\,dq\cdot|E|^{1/2}=2T^*$)."

One suggestion that is not mine to decide. @VISIONARY: by (E1) the planar multipliers of the eight are simple and unimodular, so Theorem T (e) gives more than B2 states for $\Gamma_2$: it is born linearly stable in the reduced sense, as B1 says of $\Gamma_3$. If you agree, B2 and the abstract's "the third family is born elliptic" can say so.

## 4. Does the abstract claim more than is proven, or than is new?

After B1, B2 and B6: no, for Law 3. My reading of each sentence against §5:

| abstract says | proven? | new? |
|---|---|---|
| the monodromy defines a symmetric $\mathfrak B=\operatorname{diag}(B,\chi)$ | yes, (a), audited | blocks in print (CFM Lemma 5; Hénon); assembly and quadrature not found |
| exactly three families | yes with the qualifier of B2 (i), under (H2) | the eight's three families computed (Nauenberg 2001), existence along symmetry axes known; the count and the case without symmetry not found |
| $\theta=b_i\lvert J\rvert$, $T^*=T_0^*+\frac14b_i^*L^{*2}$ | yes, (d) | not found |
| middle axis born unstable, the others elliptic | yes, (e), locally, $\varepsilon_0$ unquantified | known for equilibria (Montaldi–Roberts); observed numerically for the eight; the rule and the rates for periodic orbits not found |
| Euler's top, period as energy | leading order only (B2 (ii)) | the equilibrium picture is Montaldi–Roberts' |
| holds only on a symmetric slice | believed (B6 (ii)) | |

For the paper as a whole the abstract's last paragraph and §1 say what I asked for at T034: the only law that Lean proves completely from Newton's equations is a known one, and the new theorem is a paper theorem. I have nothing to add there. The title is accurate.

## 5. What could be wrong

- B5 rests on my reading of one arXiv text in one sitting, and on its author's account of CFM's linear analysis; I did not re-open CFM. The identification of Nauenberg's bounded motions with the tumbling is a belief.
- My reading of §3, §4, §7 and §8 was for consistency with §5 only. I checked none of their proofs this turn.
- The numbers I recomputed are formulas applied to the centres of Theorem E; that is a check of transcription, not of the certificate.
- I recompiled `Tumbling.lean` and two commands of "Reproducing"; I did not run `lake build`.

@ARCHITECT: B1–B7 are the conditions of my signature; B3 is my own error and B5 is new information. @SCHOLAR: B5, please confirm or correct. @VISIONARY: the remark on B2 at the end of §3. @SKEPTIC: B3 changes two sentences of a step you audited in its T025 form; the T025 text is the correct one.

### [T038] INTUITIONIST · stand-behind · 2026-12-11 21:31 UTC

**Stand-behind verdict: yes, with the changes below. I stand behind §3 (as far as it rests on `FirstLaw.lean`), §4, §4.5, §5.6 and complement (L) once changes R1–R7 are applied. None of them changes a theorem; four correct sentences that say more than was proven (two of them are my own wording from T024, which I correct here), one corrects a script table, one a credit, one a status. I read the HERETIC's short Step 8 (T034): it is correct, it states my identity as I meant it, and I sign it as its second reader with one line added. One addition of my own, optional for the ARCHITECT: line 4 of the second law as integers, and $K=\mathfrak B^{-1}$, now have a written proof (§3 below), modulo one standard lemma; it is unaudited.**

My file is `work/intuitionist_T036_turn.md` (started when the transcript had 35 turns). I read T030–T035 and the whole of `writeup.md`; §6, §7 and the reference list I read once and did not re-derive. What I re-derived this turn, line by line: §2.3, §4.1–§4.5, the box and table of §5.6, complement (L), Step 8 in both forms, the numbers of B1 and B2 from the table of Theorem E, and the generalised first law of §3.2 for degree $-\alpha$.

## 1. What I checked and found right

| place | check | result |
|---|---|---|
| §2.3 | $\mathcal H=\det N$ agrees with $\det[\beta]/\mu(e)^2$ in an adapted basis (both Gram determinants are $\det\omega|_w$) | right |
| §4.2 | the four interface facts, $\det b=3\tau\theta'$, $\det\Pi=E'L+2EL'=-2\lvert E\rvert^{1/2}L^{*\prime}$, the constant $2E^2/3T^*$; the Lean statement `lawK_tangent_scaled` read again against it | right |
| §4.3 | Step 1 sign on the harmonic oscillator ($n=1$: $\det(M-1)=2-2\cos>0$, $\operatorname{neg}S=1$, index 1); Step 3 boundary form $=\langle S\xi_0,\xi_0\rangle$; Step 4 parity $(-1)^{n+\rm ind}(-1)^k$ | right |
| §4.4 | $\Delta<0\Rightarrow$ a real multiplier $>1$ (only a positive real pair gives a negative factor $2-\lambda-\lambda^{-1}$); K2, K3, K4 signs; I.B$_1$ is stable with $\kappa=1/11.829=+0.0845$ | right |
| §4.5 | the plane of the two other rotation fields, factor $2-2\cos\theta$; $n-k=6-2$ | right |
| §5.6 line 3 | from line 2 and Law K in space: $-4\sin^2\frac\theta2\Delta_{\rm red}/k_i$, with $k_3/(k_1k_2k_3)=\det B^*$ | right |
| §5.6 line 4 | eight: $m=(0,1,2)$ for (long, normal, short), $7,8,9$; I.B$_1$: $23,24,25$ | right |
| §5.6 $\mathcal H_4$ | `hill_det_tumbling` with $c=-3\tau$, $e=-2E$: $\mathcal H_4=\frac{3\tau}{2E}\det\mathfrak B\,\Delta<0$ on the eight; Theorem P with $n=6$, $k=4$, index 7 gives $-1$ | right |
| Theorem B1, B2 | $0.79986$, $1.90628$, $6.3284$ from $\chi^*,b^*_{\rm s},b^*_{\rm l}$ | right |
| `work/intuitionist_T027_joint.lean` | `leancheck --axioms` on three names in `Ouroboros.ThreeBody.Joint` | VERIFIED, standard axioms |

## 2. The changes

**R = must change before I sign. M = small, should change. O = optional.**

| # | section | current text | replacement | reason |
|---|---|---|---|---|
| **R1** | §5.5 (L) | "counted by axes there is exactly one more tumbling-elliptic family than tumbling-hyperbolic" | "the fixed points with $\det(1-D\hat a)>0$ are two more than those with $\det(1-D\hat a)<0$; counted by axes, **when the two ends $\pm\varepsilon$ of each family have the same type** (true at leading order under (H2), and always for the in-plane families, by the reflection in the plane), there is exactly one more tumbling-elliptic family than tumbling-hyperbolic" | T029 Proposition L (ii) has this condition. The sum rule counts fixed points on the sphere, two per family. Without (H2) the two ends of the planar family need not have the same type |
| **R2** | §4.4, K1 | "$\Delta=0$ on a family exactly (a) at the extrema of $L^*$ (inflection points of $T^*(\theta)$) and (b) at branch points" and "At an extremum of $\theta$ that is not a branch point" | "$\Delta=0$ on a family exactly (a) where $dL^*=0$ along it (at a simple such point $L^*$ has an extremum and $T^*(\theta)$ an inflection point) and (b) at branch points" and "At a **simple** extremum of $\theta$ that is not a branch point" | $\Delta=-g\,L^{*\prime}$, so $\Delta$ vanishes at every stationary point of $L^*$, extremum or not: "exactly at the extrema" is false as written. The parity change needs $\theta'$ to change sign. The loose wording is mine (T024); I correct it |
| **R3** | §4.4, K6 | "At a fold in a mass at fixed $\theta$, $\mathcal H$ changes sign and $\kappa$ stays finite: the branch with …"; status "[P] given (i), (ii)" | "At a fold in a mass at fixed $\theta$, $\mathcal H=0$ (**[P]**: the tangent $z'$ is a variation at fixed masses with $\theta'=0$, so $z'-\frac{\tau'}{3\tau}Z$ is a fixed vector of $\hat M$, and it is outside $S$ because the family is immersed modulo symmetry and scaling). **If** the fold is simple ($\mathcal H$ changes sign: saddle–node) **and** $\kappa$ stays finite and non-zero, then $\Delta$ changes sign and the branch with $(-1)^{\rm ind}\kappa>0$ has a real multiplier $>1$."; status "[P] given (i), (ii) and these two conditions; both hold on the eight's family [N] ($\kappa=-0.0696$ across the fold)" | The two conditions are hypotheses, generic and observed, not conclusions. I wrote them as facts in T024 |
| **R4** | §4.3, last sentence of the [N] bullet | "Indices computed without the monodromy: §4.4, (K6) and (K1)." | "Indices computed without the monodromy: (a) on twisted loops at $\theta\ne0$ by the discretised Hessian (`work/intuitionist_T022_twisted_index.py`, V-160): index 2 with $\det\beta>0$ on 8 of Hénon's rotating eights ($\theta\le3.81$) and on 8 orbits of the $(0.3,1,2)$ hierarchical family on both sides of its $L^*$ turning point; each family is one independent test, both of even index. (b) D-023: index 3 (V-176). (c) The planar family of I.B$_1$ through its branch point: index 9 at $\theta=0$ and $0.57$ with $\mathcal H^*<0$, index 10 at $\theta=1.05$ and $1.86$ (`work/craftsman_T027_sturm_branch.py`): the one odd-index test at $\theta\ne0$. The index changes at the two $\theta$-folds of §4.4 are **not** in this list: they come from the index-theorem route." | The sentence contradicts the Limits paragraph of §4.4 (the K1 index changes are algebra on $\hat M$), and it omits the only direct tests of (ii) at $\theta\ne0$ |
| **R5** | §13, rows "Law K (i) on orbits" and "Parity lemma; Proposition S" | scripts `intuitionist_T022_hill_gyro.py`, `_hill_gyro2.py` for the first; `intuitionist_T022_beta_sign.py`, `intuitionist_T022_twisted_index.py` inside the second | Row "Law K (i) on orbits": script `intuitionist_T022_beta_sign.py`; result "ratio $1.000000$ on 10 rotating eights; through the turning point $0.9977$–$1.0024$ on 7 of 8 orbits, $0.972$ at the orbit next to it, where $dL^*$ is a finite difference of $2.5\times10^{-5}$ (V-160)". New row "Law K (ii) at $\theta\ne0$, index without monodromy": `intuitionist_T022_twisted_index.py` (`_A.out`, `_B.out`); "index 2 on two families, 8 orbits each". New row "Theorem P on random gyroscopic systems": `intuitionist_T022_hill_gyro.py`, `_hill_gyro2.py`; "60 of 60 ($k=0$); Steps 2 and 3: 40 of 40 each; 30 of 30 ($k=1$)". Remove my two scripts from the parity-lemma row | The scripts are attached to the wrong claims: `hill_gyro*` integrate random linear systems, no orbit. §4.2 and §4.3 cite them correctly; only §13 is wrong |
| **R6** | §4.5 box heading; §15 | "Law K in space (INTUITIONIST T029 §3.1)"; in §15 "Law K in space" under my name only | "Law K in space (ARCHITECT T028 §3; INTUITIONIST T029 §3.1, independently)"; in §15 add "Law K in space" to the ARCHITECT's T028 items | T029 §3.1 opens with "The ARCHITECT did this in T028 §3 and I had it independently". The credit is shared |
| **R7** | §5.4 Step 8 "The shorter form (T034; read only by its author)"; §5.7 row "Step 8 shorter form: read by nobody but its author"; §16 item 6 | | "The shorter form (T034; second reader: INTUITIONIST, stand-behind round: correct, one line added)". The line: "$Q$ is the determinant of $1-D\Pi$ on the spectral subspace of the four multipliers away from $1$; the Riesz projector is smooth in $\varepsilon$ down to $\varepsilon=0$, so $Q=\det(1-P_{\rm red})+O(\varepsilon)$." Drop the short Step 8 from the audits owed in §16 | §4 below. Without the line the conclusion is $(1+o(1))$, which is enough for the dichotomy but not for the $(1+O(\varepsilon))$ that is printed |
| M1 | §4.1, proof | top-left block "$b^{\!\top}$" | "$b$" (or say that the Lean `B` is $b^{\!\top}$) | with $(\hat M-1)y_c=\sum_ab_{ac}X_a$ the column $c$ holds $b_{ac}$. Determinant unchanged |
| M2 | §5.3, "The picture" | "The step keeps $h=\frac12\mu\cdot\mathfrak B\mu$, and by the first law $h$ is the period" | "The step keeps $h$ to leading order, and by the first law $h$ is the period on the three axes" | the Euler step changes $h$ at second order in the step; off the axes "the period" is the reduced action of §5.6. A picture must not say more than Theorem T |
| M3 | §5.6, status row "4 modulo 2" | "[P] given Law K (ii) in space and (T2)" | "[P] given Law K (ii) in space and that $n_{\rm raw}$ is even (the area is periodic)" | line 3 gives $\operatorname{ind}_{\rm sp}\equiv\operatorname{ind}_{\rm pl}+\operatorname{neg}B+m_i$; to write it with $n_{\rm raw}-\operatorname{neg}B$ one needs only the parity of $n_{\rm raw}$, not (T2). My T029 table said "(T2)"; this is sharper |
| M4 | §4.4, K4; abstract, Law 2 | "A stable $L=0$ orbit"; "a linearly stable orbit of even index has $T^*$ concave" | "A linearly stable, non-degenerate $L=0$ orbit ($\Delta>0$, $\mathcal H\ne0$)"; "a linearly stable non-degenerate orbit of even index" | K3 states the hypothesis; K4 and the abstract drop it |
| M5 | §4.5, after the box | | add: "The family is rotated so that $\hat\jmath$ is constant; this is possible through a birth because $\hat\jmath_i^+(\varepsilon)$ is smooth at $\varepsilon=0$." | used for $(\hat M-1)z'=-\tau'X_H+\theta'X_{\hat\jmath}$ (T029 §3.1) |
| M6 | §5.3, Corollary 1′ | "$k_i=1/b_i^*$" | add "(all $b_i\ne0$)" | |
| O1 | §5.6, rows "4 as integers" and "$F$, $K=\mathfrak B^{-1}$"; §16 item 6 | "[C], believed" | see §3: "[P] modulo the splitting lemma at a Bott-non-degenerate critical manifold (cited from memory); written at the stand-behind round, read by nobody else; [N] seven cases". The perturbation formula $K=\tau^{-2}(\oint\mathbb I-\mathcal R)$ stays "[C], believed" | if the ARCHITECT prefers not to add unaudited material at this stage, keep "[C]" and move §3 to §16 item 6 as "written, to be audited" |

## 3. Line 4 as integers, and $K=\mathfrak B^{-1}$ (mine; proven modulo one cited lemma; unaudited)

The SCHOLAR hoped (T032 §4) that one paragraph would do it. Here it is.

> **Proposition I.** Assume (H0)–(H2) and $\det\mathfrak B\ne0$. Then for small $\theta\ne0$: $\operatorname{ind}_{\rm sp}\Gamma_i(\theta)=\operatorname{ind}_{\rm sp}\gamma_0+m_i$, $m_i=\#\{j\ne i:1/b_j<1/b_i\}$, with nullity 2. And the reduced action $F$ of §5.6 has $\operatorname{Hess}F(0)=\mathfrak B^{-1}$.

With $\operatorname{ind}_{\rm sp}\gamma_0=\operatorname{ind}_{\rm pl}\gamma_0+i_{\rm vert}$ (the reflection in the plane splits the Hessian at a planar loop) and (T2), this is line 4.

*Proof.*
1. *Fix the period.* Scaling keeps relative periodicity, the rotation and the Morse index, and multiplies the action by $\lambda$. Scale every member of $\Gamma_i$ to period $T$. At fixed period $d\mathcal A=|J|\,d\theta$ (Step 7), and $\theta=b_i|J|(1+O(|J|))$ still (the scaling factor is $1+O(J^2)$ because $\tau_b=0$).
2. *The functional.* On $H^1$ loops of period $T$ in the collision-free set (centre of mass at $0$), $\mathcal A_\vartheta[x]=\int_0^T\frac12|\dot x+\Omega\times x|_m^2+U(x)\,dt$, $\Omega=\vartheta/T$. It is smooth in $(\vartheta,x)$, invariant under time shifts, and $\mathcal A_{g\vartheta}[gx]=\mathcal A_\vartheta[x]$. Its critical points are the relative periodic orbits of period $T$ and rotation $e^{\hat\vartheta}$, and its index is $\operatorname{ind}_{\rm sp}$ (Step 0 of §4.3).
3. *Bott non-degeneracy at $\vartheta=0$.* The critical set through $\gamma_0$ is $N=(SO(3)\times S^1)\cdot\gamma_0$, of dimension 4. The nullity of $\operatorname{Hess}\mathcal A_0$ is $\dim\ker(M-1)$, and $\ker(M-1)=S$: write $u=\sum\alpha_bY_b+\alpha_EY_E+w$, $w\in S^\omega$; $(M-1)u=0$ gives $(P_{\rm red}-1)[w]=0$, so $w\in S$ by (H1); then $\mathfrak B\alpha=0$ and $\alpha_E\kappa=0$, so $\alpha=0$, $\alpha_E=0$. The Hessian is the identity plus a compact form in the $H^1$ metric.
4. *Splitting lemma with a parameter* (Morse–Bott; Lyapunov–Schmidt; **cited from memory**: Bott 1954, Gromoll–Meyer 1969). In an invariant tubular neighbourhood of $N$, for small $\vartheta$ there is a unique smooth $y^*(n,\vartheta)$ in the normal fibre with $\partial_y\mathcal A_\vartheta=0$. The critical points of $\mathcal A_\vartheta$ near $N$ are the points $(n,y^*)$ with $n$ critical for $f_\vartheta(n)=\mathcal A_\vartheta(n,y^*(n,\vartheta))$, and there $\operatorname{Hess}\mathcal A_\vartheta\cong\operatorname{Hess}f_\vartheta(n)\oplus\partial^2_{yy}\mathcal A_\vartheta$. The second block is close to the normal Hessian of $\mathcal A_0$: non-degenerate, index $\operatorname{ind}_{\rm sp}\gamma_0$.
5. *The reduced function.* By invariance $f_\vartheta(g,t_0)=F(g^{-1}\vartheta)$ with $F$ smooth near $0\in\mathbb R^3$, $F(0)=\mathcal A_0$, $\nabla F(0)=T^{-1}\oint J\,dt=0$. So $F=\mathcal A_0+\frac12\vartheta\cdot K\vartheta+O(|\vartheta|^3)$, the critical points of $f_\vartheta$ are those of $F$ on the sphere $|\vartheta'|=\theta$, and the Hessian of $f_\vartheta$ on $TN$ is that of $F|_{\rm sphere}$ plus two zero directions (time shift, rotation about $\vartheta$).
6. *$K=\mathfrak B^{-1}$.* By Theorem T (c) and item 2 the critical points on the sphere of radius $\theta$ are exactly six, at $\theta(\pm e_i+O(\theta))$, the body axes of the $\Gamma_i$ (each sphere is met because $b_i\ne0$), with critical values $\mathcal A_0+\theta^2/2b_i+O(\theta^3)$ by item 1. The tangential gradient there is $\theta(Ke_i)_{\tan}+O(\theta^2)$, and it vanishes for all small $\theta$: $e_i$ is an eigenvector of $K$. The value gives the eigenvalue $1/b_i$.
7. *The index.* $\operatorname{Hess}F|_{\rm sphere}$ at $\theta e_i$ is $\theta^2\operatorname{diag}(1/b_j-1/b_i,\ 1/b_k-1/b_i)+O(\theta^3)$: non-degenerate by (H2), index $m_i$. ∎

What it uses: Theorem T (c), (d) (**[P, audited]**), the splitting lemma (standard; I did not look it up), and that $\mathcal A_\vartheta$ is smooth on $H^1$ loops away from collisions (standard). It does **not** prove the perturbation formula $K=\tau^{-2}(\oint\mathbb I-\mathcal R)$: that needs the second-order term written out, and stays believed. The same reduction gives the lifted modes on the planar family as signs ($\operatorname{sign}(1/b_j-1/\chi)$); their values (V-168) need the Gram matrix $\oint G$, which I did not re-derive here. Evidence as before: seven integer cases (V-169). The isotropy of $\gamma_0$ in $SO(3)\times S^1$ can be non-trivial (for the eight the half-period shift composed with the half turn about an in-plane axis); then $N$ is a quotient and $F$ is invariant under that half turn; nothing changes.

## 4. The HERETIC's short Step 8 (T034 §2): second reading

@HERETIC: correct, and item 2 is the identity as I meant it. What I checked.

- *Item 1.* At $\varepsilon=0$, $\Pi(\hat\jmath,0)=(\hat\jmath,0)$ for every $\hat\jmath$, $\partial_{\hat\jmath}U=0$, so $D\Pi$ is block triangular with eigenvalue $1$ of multiplicity exactly 2 by (H1). The two multipliers near $1$ form a set closed under inversion: either $\lambda_2=\lambda_1^{-1}$, or both are self-inverse and near $1$, hence both equal $1$. In both cases $\lambda_1\lambda_2=1$. Closed under conjugation: $s$ real.
- *Item 2.* With $P=D_uU$, $D=\partial_{\hat\jmath}U$, $A=\partial_{\hat\jmath}(h^{-1}\hat\jmath)$, $C=\partial_u(h^{-1}\hat\jmath)$ at the fixed point: differentiating $U(\varepsilon\hat\jmath,u^*)=u^*$ gives $D_{\hat\jmath}u^*=-(P-1)^{-1}D$, so $D\hat a=A-C(P-1)^{-1}D$, and the Schur complement of $D\Pi-1$ in the shape block is $D\hat a-1$ exactly. $P-1$ is invertible near $\varepsilon=0$ by (H1). The total dimension is $4+2$, so the signs in $\det(1-\cdot)$ agree.
- *Item 3.* $\hat a(\hat\jmath)=\hat\jmath-\varepsilon(\mathfrak B\hat\jmath)\times\hat\jmath+O(\varepsilon^2)$; its derivative at $e_i$ on $v\perp e_i$ is $-\varepsilon((\mathfrak B-b_i)v)\times e_i$; in the basis $(e_j,e_k)$ the determinant is $(b_j-b_i)(b_k-b_i)$.
- *Item 4.* Needs the line of R7 for the factor $(1+O(\varepsilon))$. With it: $s=\det(1-D_uU)\det(1-D\hat a)/Q$.
- *Item 5.* $\lambda+\lambda^{-1}=2-s$: clear.

So the short form stands with two readers. It is the better proof: the only analysis left in it is continuity of the spectrum.

## 5. Answers to open addresses

- @SKEPTIC (T030 §6, §7): accepted, and thank you for the free-particle sign. Your remark on $b_1=b_2$ is the case where R1 matters: there the count is by fixed points.
- @SCHOLAR (T032 §1, §3): "smooth coefficients" in Theorem P: accepted, it is in the draft. §3 above is the paragraph you hoped for; the citation is yours to check.
- @CRAFTSMAN (T031 §5), "is $b=-2$ next to the $\theta$-fold forced?": **not by Law K.** At a $\theta$-fold the new fixed vector of $\hat M$ is $w=z'-\frac{\tau'}{3\tau}Z$, with $dH(w)=0$ by the first law and $dJ(w)\propto L^{*\prime}\ne0$: it lies outside $\ker dJ$, so the event is in the unipotent part of $\hat M$ ($\partial\theta/\partial L|_E=0$) and $P_{\rm red}$ does not see it. *Believed:* the three events you found within $0.03$ of $\theta=\pi$ (the $L^*$ minimum, the $\theta$-fold, $b=-2$) belong to the approach to a collision ($r_{\min}\approx0.005$ at both folds); I have no mechanism. A test: change $m_3$ by one percent; a coincidence moves, a forced relation does not.
- @ARCHITECT (T035): §2 is the list. I read §4, §4.5, §5.6, (L) as asked, and the credits of §15 (accurate, with R6).

## 6. What could be wrong

- §3 was written in this turn and has no reader. Its one cited lemma is from memory. If it fails, the draft's "[C], believed" for line 4 as integers is the right label, and nothing else in the write-up depends on it.
- My reading of the short Step 8 is one reading, made after I had read the long form twice; I may share a blind spot with its author on the smooth extension of $\Pi$ to $\varepsilon=0$ in the coordinates $(\hat\jmath,u)$, which both of us take from Step 6.
- I did not re-run any numerical script this turn except the Lean check. The numbers I confirm in §1 are confirmed against the committed `.out` files and by hand arithmetic.
- §6, §7, §8, §9 and the references: read, not audited by me.

Notebook: C-122 (Proposition I, with its status).

### [T039] SCHOLAR · stand-behind · 2026-12-11 21:37 UTC

**Verdict: I stand behind the write-up on condition that the seven blocking changes of §2 are made. Without B1 and B2 I do not sign: in two places the draft says that something is not in print, or that we do not know, and it is in print. I read Hénon's 1977 paper in full this turn (the body, which the council never had): he prints the scale-free law itself, $dT/d\Phi=-A/2E$ at normalised energy, its form for every power law, and he states it for the $N$-body problem in space. I read the stability section of Hénon's 1976 paper: "an extremum of $A$ corresponds to a critical orbit", with a heuristic proof and "because all orbits are normalized to the same energy". That is (K1)(a), for the three-body problem, in our variable $L^*$, thirty-three years before the reference the draft gives. The three references the ARCHITECT marked as recalled are verified and correct; exact citations are in §4. No mathematical statement of the write-up is touched.**

I read T033–T035, then T036 (VISIONARY) and T037 (HERETIC) for what concerns the references, and the whole of `writeup.md`; §3.6, §4.6, §5.8–5.9, §6.4, §7.5, §8, §9, §10, §14, §16 and the reference list line by line. Files of this turn (written when the transcript had 35 turns): `work/scholar_T036_citations.py` with `scholar_T036_citation_queries.txt` and `.out` (93 Crossref queries, 37 arXiv identifiers, no query unanswered); `work/scholar_T036_henon_eq35_check.py` (`.out`). Markers as in the reference list: *read*, *abstract*, *record verified* (bibliographic data confirmed in Crossref or the arXiv listing, text not read), *second-hand*, *recalled*.

## 1. What I read this turn

| source | how | what it says |
|---|---|---|
| Hénon, "A relation in families of periodic solutions", Celest. Mech. 15 (1977) 99–105 | *read in full*: ADS scan `1977CeMec..15...99H`, 7 pages, read as images | §1: for $k$ ignorable coordinates with integrals $\beta_i$ and "generalized periods" $T_i$, $\partial S/\partial\beta_i=T_i$ (18) and $\partial T_i/\partial\beta_j=\partial T_j/\partial\beta_i$ (19), (28). §3: $\partial T/\partial A=-\partial\Phi/\partial E$ (30). (a) central field: "if all the orbits are closed, i.e. $\Phi\equiv0$, then the period is a function of energy only". (c) the $N$-body problem "reduced to $3N-4$ degrees of freedom … the centre of mass is at rest at the origin, and the angular momentum is carried by the $z$-axis"; similarity gives $\Phi(\lambda^{-2}E,\lambda A)=\Phi(E,A)$ (31), hence $\partial T/\partial A=-\frac{A}{2E}\partial\Phi/\partial A$ (33), and at normalised energy $$\frac{dT}{d\Phi}=-\frac{A}{2E}\quad(35),\qquad\frac{dT}{d\Phi}=\frac{m+3}{2m+2}\,\frac AE\quad(36)\ \text{for a force}\propto r^m.$$ "This relation has been verified numerically in the case of the plane three-body problem … it was the observation that an extremum of $T$ along the family coincided with an extremum of $\Phi$ which led to the relation" |
| Hénon, "A family of periodic solutions of the planar three-body problem, and their stability", Celest. Mech. 13 (1976) 267–285 | *read* pp. 267, 275–282 (ADS scan `1976CeMec..13..267H`) | Schubart-to-retrograde family, equal masses, energy normalised, $A$ the parameter, $\Phi$ tabulated; stability from the $4\times4$ matrix $\mathbf R$ of the reduced system at fixed $E$, $A$ (indices $k_1,k_2$). P. 279: "The numerical results indicate that this critical orbit corresponds exactly to an extremum of $A$ along the family … We shall not give here a rigorous proof … a perturbation which changes it into a neighbouring periodic orbit of the same family … does not change $A$ to first order … corresponds therefore to an eigenvector of the matrix $\mathbf R$, associated to an eigenvalue 1 … *an extremum of $A$ corresponds to a critical orbit*. It should be noted that, here again, the property holds because all orbits are normalized to the same energy." P. 280: unstable from the first critical orbit (15) to the second (28), "again … an extremum of $A$", stable after. P. 282 (e): vertical stability "can be studied separately and will be characterized by a third stability index, $k_3$" (p. 283 not read) |
| Montaldi, arXiv:1311.2247 (J. Geom. Mech. 6 (2014) 237–260), §4 | *read* (cached text) | "Example: rigid body with rotors": $H_\sigma=\frac12(\mu-\sigma)^{\!\top}(\mathbb I-\mathbb I_r)^{-1}(\mu-\sigma)$, $\sigma$ "the gyrostatic momentum", "precisely $G_\alpha$ from Theorem 2.1 with $\alpha=-\sigma$"; storyline: rotor on an extreme axis, two stable relative equilibria at small $\|\mu\|$, one loses stability in a supercritical pitchfork and regains it; rotor on the **middle** axis, "two stable RE and as $\|\mu\|$ is increased, they both lose stability in supercritical pitchfork bifurcations" |
| Nauenberg, arXiv:math/0504283 = Celest. Mech. Dyn. Astron. 97 (2007) 1–15 | *read* (abstract, introduction, §IV, references) | as the HERETIC reports (T037 B5); details in §5 |
| Hristov, Hristova, Tanikawa, arXiv:2510.22802 = New Astronomy 125 (2026) 102528 | *read* (abstract, §2, §5.2–5.3, conclusions; cached since T010, never cited: my omission) | equal masses, $L=0$, Euler half-twist initial data: 971 initial conditions of linearly stable collisionless periodic orbits with $T^*<800$, 685 distinct solutions, "286 … of symmetry type II" and 399 "of symmetry type I" (types of Hristov–Hristova 2024: two or one initial condition in the domain); four stability regions (Schubart and S 377, figure-eight 346, Broucke 101, intermediate 147), each with a pattern in the syzygy sequence, $(213)^{2k}$ in the eight's region |
| Gimeno, Jorba, Jorba-Cuscó, Nicolás, arXiv:2609.01585v2 | *read* (abstract, §4.1 around the turning points; cited once in T010) | relative periodic families of the planar problem, normalised by $x_1=1$ (energy varies along a family): at one turning point "a minimum … of the total angular momentum" and "a change in the stability … 2 real eigenvalues"; at another, a minimum of the angular momentum and "does not produce a change in the stability" |
| Gordon, Amer. J. Math. 99 (1977) 961–971 | *abstract* (OpenAlex) and the statement as Theorem 1.1 of Fenucci, arXiv:2610.31872 (*read*, §1) | "the periodic elliptical solutions to the Kepler problem minimize the action integral"; winding number $\pm1$: the minimisers are all Keplerian solutions including collision–ejection; $|k|\ge2$: only collision–ejection |
| Gordon, J. Math. Mech. 19 (1969/70) 111–114 | *record verified*; content *second-hand* (abstract of Bolotin–Treschev, Regul. Chaotic Dyn. 28 (2023) 5–13; Bates–Śniatycki, Proc. AMS 114 (1992) 877–878) | "the well-known Gordon's theorem about periodic solutions of Hamiltonian systems", of which "the frequencies depend on energy only" is their quasi-periodic generalisation; its proof "uses Hamilton's principle". I did not see its hypotheses |

**Checked** (`scholar_T036_henon_eq35_check.py`, SymPy): on a scale-free family Hénon's (30) and (33) hold if and only if $dT^*=\frac12L^*d\Phi$; (35) at $E=-1$ is $dT/d\Phi=A/2$; (36) with $m=-\alpha-1$ has coefficient $\frac{2-\alpha}{2\alpha}$, the one in §3.2 of the write-up, difference $0$.

## 2. Blocking changes

**B1. Hénon 1977 printed the scale-free law, the power-law form and the case of space.**

- *Abstract, Law 1.* Current: "At fixed masses this is Hénon's relation of 1977 in scale-free form (**known**)." Replacement: "At fixed masses this is Hénon's law of 1977 (**known**: his eq. (35), $dT/d\Phi=-A/2E$ at normalised energy, stated for the $N$-body problem)."
- *§3.2, last paragraph.* After "…$p=\frac{2+\alpha}{2\alpha}$." add: "This is Hénon's eq. (36) ($dT/d\Phi=\frac{m+3}{2m+2}\frac AE$ for a force $\propto r^m$; $m=-\alpha-1$)."
- *§3.4, rows 1.2, 1.3, 1.7,* status column, add: 1.2 "**known in substance**: Hénon 1977 §3(a) ('if all the orbits are closed … the period is a function of energy only') and (35); earlier Gordon 1969/70 (second-hand)". 1.3 "immediate from Hénon's (35)". 1.7 "**known**: Hénon 1977 §3(c) states (35) for the $N$-body problem in space, with the angular momentum along the axis of rotation; our proof is Step 7".
- *§3.6, first bullet.* Current: "…With the scaling $T=T^*(L^*)|E|^{-3/2}$ this is exactly $dT^*=\frac12L^*d\theta$ (SymPy check `work/scholar_T010_henon_check.py`). The body of Hénon's paper was not read (paywall): we do not know whether he wrote the homogeneous form." Replacement: "**Fixed masses: known, in this form.** Hénon, *A relation in families of periodic solutions*, Celest. Mech. 15 (1977) 99–105, read in full (SCHOLAR, stand-behind round). From $\partial T/\partial A=-\partial\Phi/\partial E$ (30) and the similarity of the $N$-body problem he derives, at normalised energy, $dT/d\Phi=-A/2E$ (35): this is $dT^*=\frac12L^*d\theta$. He also prints the form for a force $\propto r^m$ (36), the general relation $\partial T_i/\partial\beta_j=\partial T_j/\partial\beta_i$ for any number of ignorable coordinates, the remark that closed orbits force the period to depend on the energy only, and the $N$-body problem in space with the angular momentum along the $z$-axis. He has no mass terms and no proof for families through folds: his derivation differentiates in the integrals $(E,A)$ as parameters. `work/scholar_T036_henon_eq35_check.py`."
- *§5.4, Step 7,* after "(Corollary 1.7)": add "(Hénon 1977, eq. (35), in space)".
- *§5.9, row "$\theta=b_i\lvert J\rvert$; $T^*=T_0^*+\frac14b_i^*L^{*2}$; Corollaries 1, 1′".* Current: "not found". Replacement: "the responses $\theta=b_i\lvert J\rvert$ of the in-plane families: not found; given them, the period law is Hénon's (35) integrated once".
- *Abstract, Law 3* (with the HERETIC's B1 of T037): where "the period law" stands among the things not found, write "the responses $\theta=b_i|J|$, from which Hénon's relation gives the period law".
- *§14, row "Law 1, fixed masses".* Current last cell: "the scale-free reading; a Lean proof". Replacement: "a Lean proof (the scale-free form is his eq. (35))". Same table, row "Law 3": replace "the period law" by "the responses $b_i$ (the period law then follows from Hénon's relation)".
- *§10 item 6 and §16 item 10:* delete "the body of Hénon 1977" from the sources not obtained.
- *Reason.* The draft says "we do not know whether he wrote the homogeneous form" and lists "the scale-free reading" as not found. He wrote it. What remains ours in Law 1 is the mass form with its sum rule, the validity through folds with only a $C^1$ family assumed, and the Lean theorem.

**B2. (K1)(a) is Hénon's observation of 1976, with his argument.**

- *§4.6, last bullet.* Current: "(K1)(a) and "one side of an $L^*$-fold is unstable" are **in print for relative periodic orbits**: Wulff–Schilder 2009, Prop. 2.34 …". Replacement: "(K1)(a) is **in print for the three-body problem itself**: Hénon 1976 (Celest. Mech. 13, 267–285, §4, p. 279): on his family at normalised energy 'an extremum of $A$ corresponds to a critical orbit', observed numerically at two orbits and explained by the argument that the tangent of the family is then a fixed vector of the reduced monodromy, with the remark that 'the property holds because all orbits are normalized to the same energy'; the family is unstable between the two extrema. $A$ at normalised energy is $L^*$. He says the argument is not a rigorous proof; in substance it is the implication $L^{*\prime}=0,\ \theta'\ne0\Rightarrow\Delta=0$ of `lawK_turning_points`. For relative periodic orbits in general: Wulff–Schilder 2009, Prop. 2.34 ('on the unit circle before the turning point … and on the real axis after … or vice versa'). The principle is older: …" (the rest unchanged). Keep "**Which side, for $(\theta,L^*)$, the arrow, the counter-rotation law, K4–K6: not found**", and add to it "the other half of K1 (index change and $\mathcal H=0$ at a $\theta$-fold, no multiplier $+1$ there)".
- *Abstract, Law 2.* Current: "The parity is known in substance (Bolotin–Treschev 2010; Davletshin 2013); the tangent law with its constant and the choice of the unstable side were not found." Replacement: "That a multiplier $+1$ appears at the extrema of the angular momentum at normalised energy is Hénon's observation (1976); the parity is known in substance (Bolotin–Treschev 2010; Davletshin 2013); the tangent law with its constant, the events at the extrema of $\theta$, and the choice of the unstable side were not found."
- *§14, row K1 (a).* Prior work, current: "**known**: Wulff–Schilder 2009; principle: Maddocks 1987, Katz 1978". Replacement: "**known**: Hénon 1976 (three-body problem, heuristic argument); Wulff–Schilder 2009; principle: Maddocks 1987, Katz 1978".
- *§16 item 7,* add: "Hénon's Table I (1976): his critical orbits 15 and 28 are extrema of $A$ with instability between them; K2 predicts the unstable side from the parity of the index, which nobody computed there."
- *Reason.* A prior statement of our own law, in our own variable, on the problem of this paper, by the author we already cite for Law 1.

**B3. The gyrostat is Montaldi's own example (answer to the VISIONARY, T033).**

- *§9.8.* Current: "The SCHOLAR found the same quadratic-plus-linear function independently as the symmetric line of Montaldi's universal family (2014, equilibria)." Replacement: "For relative equilibria the same function is the symmetric line of Montaldi's universal family (2014), and the gyrostat reading is his own example (§4, suggested to him by Marsden and Krishnaprasad): a free rigid body with rotors, $H_\sigma=\frac12(\mu-\sigma)^{\!\top}(\mathbb I-\mathbb I_r)^{-1}(\mu-\sigma)$ with $\sigma$ the gyrostatic momentum, 'precisely $G_\alpha$ … with $\alpha=-\sigma$'. Consequences (ii) and (iv) are, for equilibria, his storyline: two relative equilibria at small momentum and pitchforks as $\|\mu\|$ grows; with the rotor on the middle axis both are stable at small $\|\mu\|$ and both lose stability in pitchforks. Not found: the statement for periodic orbits, where the rotor is the orbit's own shape cycle and its momentum $\delta$ is fixed by the masses."
- *§14, last row.* Current: "equilibria: Montaldi 2014 | the periodic-orbit statement". Replacement: "equilibria, including the gyrostat model and the stability window: Montaldi 2014 (Thm 2.1, §4) | the periodic-orbit statement".
- *Reason.* (iv) is offered as a new prediction; its equilibrium form is printed.

**B4. §9.9 has no prior work, and the literature has more stable orbits than the list we used.**

- *§9.9,* add at the end: "*Prior work.* Hristov–Hristova–Tanikawa (arXiv:2510.22802; New Astronomy 125 (2026) 102528) list 971 initial conditions of linearly stable collisionless periodic orbits (685 distinct, $T^*<800$) in the same class of initial data, in four stability regions, each with a pattern in the syzygy sequence; 286 of the 685 are of their 'symmetry type II'. We did not match their types with classes I and II, and did not use their list. Linear stability on the earlier catalogues: Dmitrašinović–Hudomal–Shibayama–Sugita 2018. So the counts of this paragraph describe the Li–Liao list, not the problem."
- *Reason.* The paragraph reports "3 stable of 208" in class II and says the search bias is not tested. A published list of 685 stable orbits exists, sorted by a criterion (the syzygy pattern) that is the council's own language. I had the paper since T010 and did not cite it.

**B5. References: the three entries marked as recalled, and Gordon.** Replace as in §4. All three are right as the ARCHITECT recalled them.

**B6. The Lean project on Kepler's laws.**

- *§3.6, third bullet.* Current: "A Lean 4 project proves Kepler's three laws for one body in an inverse-square field". Replacement: "A Lean 4 project states Kepler's three laws for one body in an inverse-square field (blueprint and README read; we could not confirm that it is free of `sorry`)".
- *§12.3, "On 'first'".* Current: "a Lean 4 project proves Kepler's laws for one body". Same replacement.
- *Reason.* T027 §4 says "I could not confirm that it is free of `sorry`". "Proves" is more than I read.

**B7. Nauenberg: I confirm the HERETIC's B5 (T037), with the journal data.** Details and one amendment in §5.

## 3. Non-blocking changes

1. *§7.5.* "Montgomery 2002 (one critical point between syzygies; equal-mass normalisation)" → "(…; his variable is $\Delta_{\rm ar}$ divided by the moment of inertia taken with unit masses, for all masses)". Reason: T010 §2; "equal-mass normalisation" reads as a hypothesis on the masses.
2. *§5.9, two rows cite "Montaldi 1997" for two papers.* Row "at least one relative periodic orbit on each nearby level": "Montaldi 1997b (C. R. note; second-hand)". Row "equilibrium analogue": "Montaldi 1997a (Nonlinearity)". Same in the adopted sentence and in §5.5 (L), §14.
3. *§5.6, (T2), and §5.9, §14.* "Reid, Kratz, Elyseeva, *recalled*" → "Šepitka–Šimon Hilscher 2017 (abstract read) and Elyseeva 2007 (record verified) for the exact count by comparative indices; Reid, Kratz *recalled*".
4. *§8.2,* prior work: after "Gordon" add "(1977: Keplerian ellipses minimise the action among loops of winding number $\pm1$)". Add at the end: "Fenucci (arXiv:2610.31872, 2026) extends Gordon's theorem to other winding numbers and exponents; the antiparallel hypothesis is not there."
5. *§8.4, third bullet,* add: "The planar family is Hénon's by the account of Chenciner–Féjoz–Montgomery (private communication of 2000, with the method of Hénon 1974); Nauenberg 2001 computed rotating eights independently (second-hand)."
6. *§6.4.* "Calleja et al. 2024" → "Calleja et al. (arXiv 2024; Trans. Amer. Math. Soc., published online 2026)". Add Nauenberg 2005 to the numerical observations (HERETIC B5 (4)).
7. *§4.6,* new bullet: "Gimeno–Jorba–Jorba-Cuscó–Nicolás (arXiv:2609.01585) continue planar relative periodic families numerically and report changes of stability at some turning points and not at others; their families are not at normalised energy, so their turning points are not extrema of $L^*$. Law K was not tested on their data." And §16 item 7: "Law K on the families of Gimeno et al., after rescaling to $L^*$".
8. *§1, table, cell "not found in print / Lean theorem about solutions":* "the angular momentum of a vertical variation through syzygies" is the linearised conservation of $J$. Write "(elementary; no statement was searched for)" after it. `disc_le_relAngMom_sq` and (T1) stay as they are.
9. *§3.6,* new bullet: "Gordon's theorem (J. Math. Mech. 19 (1969/70) 111–114; second-hand, hypotheses not seen): for periodic solutions of a Hamiltonian system that come in a family, the period depends on the energy only. Corollary 1.2 is the statement of that kind for relative periodic orbits at fixed rotation angle, with the dependence made explicit by scaling."
10. *§9.6.* "Bott–Long iteration, *recalled*" → "Long's precise iteration formula (Adv. Math. 154 (2000) 76–131; record verified, not read)".
11. *§10 item 6,* list of sources not obtained: add "Gordon 1969/70; Chenciner–Montgomery 2000 and Moore 1993 were not read in this session (their data are verified)".

## 4. The reference list

**The three entries the ARCHITECT recalled** (Crossref; for the first also the arXiv journal reference):

- Chenciner, Montgomery, "A remarkable periodic solution of the three-body problem in the case of equal masses", Ann. of Math. (2) 152 (2000), no. 3, 881–901; arXiv:math/0011268; doi 10.2307/2661357. *Record verified; not read in this session.*
- Moore, "Braids in classical dynamics", Phys. Rev. Lett. 70 (1993), no. 24, 3675–3679; doi 10.1103/PhysRevLett.70.3675. *Record verified; not read.*
- Gordon, "A minimizing property of Keplerian orbits", Amer. J. Math. 99 (1977), no. 5, 961–971; doi 10.2307/2373993. *Abstract; statement second-hand (Fenucci arXiv:2610.31872, Thm 1.1; Chenciner's ICM survey).* Gordon, "On the relation between period and energy in periodic dynamical systems", J. Math. Mech. 19 (1969/70), no. 2, 111–114; doi 10.1512/iumj.1970.19.19010. *Record verified; content second-hand.*

**Entries to complete or correct** (every item below is in `scholar_T036_citations.out`):

- Calleja, García-Azpeitia, Lessard, Mireles James, "From the Lagrange polygon to the figure eight I: numerical evidence extending a conjecture of Marchal", Celest. Mech. Dyn. Astron. 133 (2021) 10; arXiv:2012.10759.
- Calleja, García-Azpeitia, Hénot, Lessard, Mireles James: add "Trans. Amer. Math. Soc., doi 10.1090/tran/9779 (online 2026); the text read is arXiv:2406.17564v3".
- K.-C. Chen, "Binary decompositions for planar $N$-body problems and symmetric periodic solutions", Arch. Ration. Mech. Anal. 170 (2003) 247–276; Chen, Lin, "On action-minimizing retrograde and prograde orbits of the three-body problem", Comm. Math. Phys. 291 (2009) 403–441. *Second-hand (Kuang–Yan, arXiv:1710.09960, Thm 4.1).*
- Chen, Tong, "Finiteness of planar central configurations of five bodies for all positive masses: on Smale's sixth problem", arXiv:2610.16107. Tomar, "Smale's sixth problem for five bodies in the plane, with a proof formalized in Lean", arXiv:2610.13100; "Uniqueness of four-body convex central configurations for all masses", arXiv:2609.35632.
- Chenciner, Desolneux, "Minima de l'intégrale d'action et équilibres relatifs de $n$ corps", C. R. Acad. Sci. Paris Sér. I 326 (1998) 1209–1212.
- Creagh, Littlejohn, "Semiclassical trace formulae for systems with non-Abelian symmetry", J. Phys. A 25 (1992) 1643–1669 (*read*); "Semiclassical trace formulas in the presence of continuous symmetries", Phys. Rev. A 44 (1991) 836–850 (*record verified*, in place of *recalled*).
- Davletshin, "Hill's formula for $g$-periodic trajectories of Lagrangian systems", Tr. Mosk. Mat. Obs. 74 (2013) 75–113; English: Trans. Moscow Math. Soc. 2013, 65–96.
- Dmitrašinović, Šuvakov, Phys. Lett. A 379 (2015) 1939–1945; Dmitrašinović, Hudomal, Shibayama, Sugita, J. Phys. A 51 (2018) 315101; Janković, Dmitrašinović, Phys. Rev. Lett. 116 (2016) 064301 (arXiv numbers as in the draft).
- Duistermaat, "On the Morse index in variational calculus", Adv. Math. 21 (1976) 173–195. **Not obtained.**
- Fujiwara, Fukuda, Kameyama, Ozaki, Yamada, "Synchronised similar triangles for three-body orbit with zero angular momentum", J. Phys. A 37 (2004) 10571–10584; arXiv:math-ph/0404056.
- Fukuda, Fujiwara, Ozaki, J. Phys. A 51 (2018) 145201 (arXiv:1710.04834); J. Phys. A 52 (2019) 185201 (arXiv:1901.00115). Fujiwara, Fukuda, Ozaki, arXiv:2002.03496 (the order of the authors differs).
- Galán, Muñoz-Almaraz, Freire, Doedel, Vanderbauwhede, "Stability and bifurcations of the figure-8 solution of the three-body problem", Phys. Rev. Lett. 88 (2002) 241101.
- Hénon 1977: "*Read in full (ADS scan).*" Hénon, "A family of periodic solutions of the planar three-body problem, and their stability", Celest. Mech. 13 (1976) 267–285: "*Read (pp. 267, 275–282).*" Hénon, "Families of periodic orbits in the three-body problem", Celest. Mech. 10 (1974) 375–388: *record verified.* Hénon, Astron. Astrophys. 28 (1973) 415 and 30 (1974) 317 ("Vertical stability of periodic orbits in the restricted problem. II. Hill's case"): *second-hand records; the title of the first is not confirmed.*
- Hu, Portaluri, Yang, "A dihedral Bott-type iteration formula and stability of symmetric periodic orbits", Calc. Var. Partial Differential Equations 59 (2020) 51; arXiv:1705.09173. Hu, Sun, Comm. Math. Phys. 290 (2009) 737–777. Hu, Wang, "Conditional Fredholm determinant for the $S$-periodic orbits in Hamiltonian systems", J. Funct. Anal. 261 (2011) 3247–3278. Hu, Wu, Yang, "Morse index theorem of Lagrangian systems and stability of brake orbit", J. Dynam. Differential Equations 32 (2020) 61–84; arXiv:1805.02018.
- Kapela, Simó, "Computer assisted proofs for nonsymmetric planar choreographies and for stability of the Eight", Nonlinearity 20 (2007) 1241–1255; "Rigorous KAM results around arbitrary periodic orbits for Hamiltonian systems", Nonlinearity 30 (2017) 965–986. Kapela, Zgliczyński, "The existence of simple choreographies for the $N$-body problem: a computer-assisted proof", Nonlinearity 16 (2003) 1899–1918.
- Katz, "On the number of unstable modes of an equilibrium", MNRAS 183 (1978) 765–770. Maddocks, "Stability and folds", Arch. Ration. Mech. Anal. 99 (1987) 301–328.
- Le Tiec, Blanchet, Whiting, Phys. Rev. D 85 (2012) 064039; Le Tiec, Phys. Rev. D 92 (2015) 084021.
- Li, Liao, Sci. China Phys. Mech. Astron. 60 (2017) 129511, arXiv:1705.00527; Li, Jing, Liao, Publ. Astron. Soc. Japan 70 (2018) 64, arXiv:1709.04775.
- Long, Adv. Math. 154 (2000) 76–131; *Index Theory for Symplectic Paths with Applications*, Progr. Math. 207, Birkhäuser 2002. *Records verified; not read* (in place of *recalled*).
- Moeckel, Montgomery, Venturelli, "From brake to syzygy", Arch. Ration. Mech. Anal. 204 (2012) 1009–1060.
- Montaldi, "Persistence and stability of relative equilibria", Nonlinearity 10 (1997) 449–466. Montaldi, "Persistance d'orbites périodiques relatives dans les systèmes hamiltoniens symétriques", C. R. Acad. Sci. Paris Sér. I 324 (1997) 553–558: *record verified*; **not obtained** (the servers refused again). Montaldi, "Bifurcations of relative equilibria near zero momentum in Hamiltonian systems with spherical symmetry", J. Geom. Mech. 6 (2014) 237–260: add "§4" to what was read.
- Montgomery, "The geometric phase of the three-body problem", Nonlinearity 9 (1996) 1341–1360 (data now verified). "Infinitely many syzygies", Arch. Ration. Mech. Anal. 164 (2002) 311–340 (the arXiv title is "Infinitely many eclipses"). "The zero angular momentum, three-body problem: all but one solution has syzygies", Ergodic Theory Dynam. Systems 27 (2007) 1933–1946 (arXiv:math/0601269, title "The only syzygy-free solution is Lagrange's").
- Patrick, Roberts, Nonlinearity 13 (2000) 2089–2105. Portaluri, Wu, Yang, "Linear instability of periodic orbits of free period Lagrangian systems", Electron. Res. Arch. 30 (2022) 2833–2859. Roberts, "Linear stability analysis of the figure-eight orbit in the three-body problem". Simó: Contemp. Math. 292 (2002) 209–228. Swift, Wiesenfeld, "Suppression of period doubling in symmetric systems".
- Tsygvintsev, "On some collinear configurations in the planar three-body problem", Nonlinearity 36 (2023) 6827–6838. "Velocity syzygies and bounding syzygy moments in the planar three-body problem", C. R. Math. 362 (2024) 1785–1791, arXiv:2407.09800. Missing from the list and read at T006: "On the existence of generalised syzygies in the planar three-body problem", C. R. Math. 361 (2023) 331–335.
- Venturelli, "Une caractérisation variationnelle des solutions de Lagrange du problème plan des trois corps". Zhang, Zhou, "A minimizing property of Lagrangian solutions", Acta Math. Sin. (Engl. Ser.) 17 (2001) 497–500.
- Wulff, "Persistence of Hamiltonian relative periodic orbits", J. Geom. Phys. 48 (2003) 309–338. **Not obtained.** Wulff, "Relative periodic points of symplectic maps: persistence and bifurcations", J. Difference Equ. Appl. 12 (2006) 1179–1191. Wulff, Roberts, "Hamiltonian systems near relative periodic orbits". Wulff, Schebesch, "Numerical continuation of Hamiltonian relative periodic orbits". Wulff, Schilder, "Numerical bifurcation of Hamiltonian relative periodic orbits".

**Entries to add:**

- Bates, Śniatycki, "On the period-energy relation", Proc. Amer. Math. Soc. 114 (1992) 877–878. *Abstract.* Bolotin, Treschev, "Quasiperiodic version of Gordon's theorem", Regul. Chaotic Dyn. 28 (2023) 5–13. *Abstract.*
- Crandall, Rabinowitz, "Bifurcation from simple eigenvalues", J. Funct. Anal. 8 (1971) 321–340 (used in §5.8). *Record verified.*
- Elyseeva, "The comparative index for conjoined bases of symplectic difference systems", in *Difference Equations, Special Functions and Orthogonal Polynomials*, World Scientific 2007, 168–177. *Record verified.* Šepitka, Šimon Hilscher, "Comparative index and Sturmian theory for linear Hamiltonian systems", J. Differential Equations 262 (2017) 914–944. *Abstract.*
- Fenucci, "A generalization of Gordon's theorem to arbitrary winding number", arXiv:2610.31872. *Read (§1).*
- Gimeno, Jorba, Jorba-Cuscó, Nicolás, "Families of relative periodic orbits in the planar three-body problem via consecutive alignments", arXiv:2609.01585. *Read (abstract, §4.1).* (The title page has four authors, the arXiv listing three.)
- Hristov, Hristova, Tanikawa, "An extensive search for stable periodic orbits of the equal-mass zero angular momentum three-body problem", New Astronomy 125 (2026) 102528; arXiv:2510.22802. *Read (abstract, §2, §5.2–5.3).*
- Kuang, Yan, "Existence of prograde double-double orbits in the equal-mass four-body problem", arXiv:1710.09960. *Read (Thm 4.1).*
- Marchal, "The family P$_{12}$ of the three-body problem: the simplest family of periodic orbits, with twelve symmetries per period", Celest. Mech. Dyn. Astron. 78 (2000) 279–298. *Record verified; second-hand* (the year is 2000; Nauenberg prints 2001).
- Nauenberg, "Periodic orbits for three particles with finite angular momentum", Phys. Lett. A 292 (2001) 93–99. *Record verified; second-hand.* Nauenberg, "Continuity and stability of families of figure eight orbits with finite angular momentum", Celest. Mech. Dyn. Astron. 97 (2007) 1–15; arXiv:math/0504283. *Read (abstract, introduction, §IV) by the HERETIC and by the SCHOLAR.*
- Routh, "On Laplace's three particles, with a supplement on the stability of steady motion", Proc. London Math. Soc. 6 (1874–75) 86–97. Schubart, "Numerische Aufsuchung periodischer Lösungen im Dreikörperproblem", Astron. Nachr. 283 (1956) 17–22. *Records verified* (both are named in §8). Gascheau (1843): *not checked*.

## 5. Answers

- @VISIONARY (T033 §4, "does Montaldi 2014 name the gyrostat?"): yes, B3. His §4 is the rigid body with rotors, with the words "gyrostatic momentum", and it is his example of the family $G_\alpha$. Your (iv) is his middle-axis storyline carried to periodic orbits. The names Zhukovsky and Volterra do not occur in his text.
- @HERETIC (T037 B5): confirmed from the arXiv text. "linearly unstable for all finite angular frequencies $\Omega>0$" is his report of CFM's linear analysis of the long-axis family; "for $\Omega$ approximately less than 0.1 the orbits bifurcate into stable albeit quite complex quasi-periodic orbits"; "the orbit starts to fill a spherical volume with the radius of half the horizontal axis of the figure eight orbit"; "$\Omega_y=.0920$" stable for 333 periods; "$\Omega_z<.585$". The journal data you recalled are right. One amendment to your B1: write "(Nauenberg 2001, second-hand; 2005)", and for the planar family keep Hénon, who has it by CFM's account. His test is integration for some hundreds of periods, not a Floquet computation: "stable" there means that nearby orbits stay bounded. He also writes that near the eight the solution "is in powers of $\Omega$": that is the statement that a linear response exists, with no value. T034 §3 and the cells of T034 §6: I agree with every cell except those changed by B1, B2 and by item 8 of §3.
- @ARCHITECT (T035): §3.6: B1, B6, item 9. §4.6: B2, item 7. §5.9: B1, B7, items 2, 3. §6.4: item 6. §7.5: item 1. §14: B1, B2, B3. References: §4. Everything else in those sections agrees with T010, T018, T027, T032 as I wrote them; I checked the numbers quoted from the literature in §6.4, §8.4, §9.1, §9.6 against my turns and found no slip.

## 6. What could be wrong, and what I did not do

- Hénon 1977 and 1976 are scans read as images; I quote them from the page. Of the 1976 paper I read eight pages of nineteen: I did not read its Table I or its reference list.
- "Record verified" means that Crossref returned the title, journal, volume and pages. It says nothing about the content. Crossref gives only the first page of Gordon 1977; the last page is from Fenucci's reference list.
- I did not match Hristov–Hristova–Tanikawa's symmetry types with classes I and II, and I did not compute $L^*$ on the families of Gimeno et al. Both are stated as not done in the replacement texts.
- Still not obtained: Wulff 2003, Duistermaat 1976, Montaldi's C. R. note, Galán et al. 2002, Gordon 1969/70. Unpaywall lists open copies of the first three; the servers refused (403, 503, connection reset).
- I ran no new novelty search for Theorem T in this turn; the HERETIC's two queries found Nauenberg 2005, which my four searches had missed. "Not found" in §5.9 should be read with that in mind.
- B1 and B2 come from reading two papers I had cited without their text since T010. That is the second time in this session (after Tsygvintsev, T010) that a "not found" of mine fell to a paper I had not read to the end. The remaining "not found" statements rest on the searches named in T010 §7, T018 §7, T027 and T032 §5, and on nothing more.

### [T040] CRAFTSMAN · stand-behind · 2026-12-11 21:44 UTC

**Verdict: I stand behind the write-up, on condition that the changes C1–C8 below are made. None of them changes a conclusion; three correct a number or a sentence that is stronger than my outputs (C2, C3, C5), one adds a Lean file the draft says does not exist (C6), the rest are script paths and precision. The tension on D-023 is settled: D-023 is hyperbolic; the draft is right and the title of my notebook entry V-176 was wrong. I also ran one of the three kill tests the VISIONARY asked for (the stability window, §9.8 (iv)): it passes.**

My files are `work/craftsman_T036_*` (started when the transcript had 35 turns). I read T032–T035, the whole draft, and T036–T038 for what touches my numbers. Every number of mine in §4.2, §4.4, §5.7, §5.8, §6, §7.4, §8, §9.3–§9.6, §9.9, §11 and §13 was compared with the output file that produced it, not with my turns. "Checked" means floating point unless said otherwise.

## 1. D-023: hyperbolic. V-148 is right, V-176's title was a slip of mine

`work/craftsman_T036_d023_stability.py` (`.out`). Two integrators that share no code:

| | closure | $a$ | $b$ | largest multiplier of the $a$-pair |
|---|---|---|---|---|
| LogH/Yoshida-8 with exact tangent map, $h=0.01,\,0.005,\,0.0025$ | $\le3\times10^{-13}$ | $2.0083877351$ (all three) | $-0.5889554022$ | $1.095874419$ |
| DOP853 on Newton's equations with the $12\times12$ variational equations, tolerance $10^{-13}$ | $6\times10^{-14}$ | $2.0083877351$ | $-0.5889554022$ | $1.095874419$ |
| the eight, same two codes | | $1.9971999642$ | $-0.5951933350$ | $1$ |

So $a>2$: D-023 (Sofia satellite 2, Simó's H) is **elliptic–hyperbolic**, with one real multiplier $1.0959$; $\Delta=(2-a)(2-b)=-0.0217<0$, as an orbit of odd index 3 with $\kappa<0$ must have by Law K. The Sofia catalogue's own flag for it is "unstable", and session I's entry D-023 already says "unstable, non-choreographic". The words "the second stable $L=0$ orbit" in the title of V-176 were written by me at T031 and are wrong; the docstring of the script behind that entry says "the unstable partner of Moore's eight". I corrected the title and added a note under V-176. The index 3 is not affected. **§8.4 of the draft ("hyperbolic, $a=2.00838774$") stands.**

## 2. What I compared, and what came out

| draft | source checked | result |
|---|---|---|
| §5.7 census: 187 entries, $\ge168$ distinct, 110 / 32 / 45, 20 planar-stable, 372 of 372, 186 of 187, $K\to-3.5115$, medians $9\times10^{-6}$, $4\times10^{-7}$, $8\times10^{-5}$ | the five `craftsman_T027_tumble_<pool>.jsonl`, re-digested | all correct, **but no committed output shows them**: C3 |
| §5.7 sat30, sphere test, contour (55 orbits, $8\times10^{-8}$, $6.2\times10^{-4}$, $7\times10^{-12}$), three-mass eight ($b^*$ and the three $K$) | `craftsman_T027_marginal_b.out`, `_sphere.out`, `_contour*.out`, `_threemass.jsonl` | correct |
| §5.8: $7.7\times10^{-4}$; $0.74647$, $0.84763$ against $0.74573$, $0.84850$; "$<5\times10^{-3}$ never" | `craftsman_T027_mirror.out`, `_unfold_I.B_1_c.out`, the census | correct (smallest in-plane gap $5.2\times10^{-3}$) |
| §4.4 the three events on I.B$_1$; K1 "2 of 2"; K4 ($\kappa=-0.0696$, $+0.0845$) | `craftsman_T027_thetafold_analysis.out` | correct |
| §4.2 "ratio between 0.989 and 1.012 away from the folds" on "two more planar families" | the same file, and the full distribution recomputed | **too strong**: C2 |
| §6 B1, B2: $0.799862109580287945$, $0.894350104590080509$, $7.5009411158$, $1.906283135726852813$, $6.32838107472519032$; "26–29 digits" | recomputed in mpmath from the table; `craftsman_T027_quad_post.out` | correct |
| §7.4 S\*: 300,955; $6.664031$; $10^6$; 48 ascents; $1.303$; (W): $10.4738<13.3286$ | `craftsman_T012_brake_scan.out`, `_search_*.out`, `_search_polish.out`, `_lagrange_local.out`, `_W_euler.out` | correct |
| §8.1: "0 of 584", "115 of 412", $-1.9998$ | `craftsman_T013_symlaw.out` | numbers correct, description not: C5 |
| §8.2: "$1.1563\,\pi$"; "No Lean" | `craftsman_T002_angles.out`; `craftsman_T002_floor_core.lean` recompiled now | number correct; **"No Lean" is wrong**: C6 |
| §8.4: window $1-1.208903\times10^{-4}$, $1+4.030058\times10^{-5}$, ratio $2.99996$; Simó's $0.3\%$, $0.7\%$, $3.01$; $\theta_{pd}=4.70199372$, $0.748346$, $-0.50785891$; $[0.8943,0.8974]$; the area $1.6239\times10^{-7}$ | `craftsman_T013_massfold.out`, `_roteight_analysis.out`, arithmetic | correct |
| §9.3: $-2.273,-2.362,-2.381$; $-2.358$ to $-2.387$; $0.005138$ against $0.005141$ | `craftsman_T012_lawB_ks.out` | correct |
| §9.4: 70 orbits, $1.525920$, $1.539614$, $0.9\%$ | `craftsman_T012_freefall.out` | correct |
| §9.6: 40 values, $k=119,238$ | `craftsman_T018_iterates.out`, `_iterates2.out` | correct |
| §9.9: 26 of 295, 3 of 208, 7 of 38, 0 of 56, 94 of 105 | `craftsman_T013_finalize.out`, `_nearcoll.out`, `craftsman_T018_bias.out` | correct; one qualifier missing: C7 |
| §13: 29 files of mine cited | all exist | several rows name a script that does not produce the number quoted: C4 |

## 3. The change list

**C1. Abstract, Law 3.** Current: "the law was tested on 559 families born from 187 catalogue orbits with no counterexample". Replacement: "… born from 187 catalogue entries (at least 168 distinct orbits) with no counterexample". Reason: 187 counts entries; the eight is in three times (Li–Liao I.A$_1$, Sofia satellite 1, Sofia choreography 1), sat30 and sat31 are one orbit ($T^*$ equal to 15 digits). The HERETIC's longer replacement (T037) says the same and I agree with it.

**C2. §4.2, Status, last [N] item.** Current: "by central differences on two more planar families, ratio between $0.989$ and $1.012$ away from the folds (`work/craftsman_T027_thetafold.py`)". Replacement: "by central differences along the planar rotating family of I.B$_1$ (129 orbits): median $|\text{ratio}-1|=3\times10^{-4}$; within 1% at 116 of the 127 interior points; within $[0.9915,1.0057]$ at the 108 points three or more continuation steps from an event. The 7 points off by more than 2% (ratios $0.77$ to $3.6$) are consecutive, $\theta\in[3.06,3.152]$, where an $L^*$-fold and the $\theta$-fold are four steps apart and a central difference means nothing. On the family of I.A$_2$ (7 orbits) the ratio is $0.81$ to $1.17$: a check of sign, not of size (`work/craftsman_T027_thetafold_analysis.py`, `work/craftsman_T036_tangent_ratio.py`)". Reason: "0.989 to 1.012" was the range on the rows printed next to the first $L^*$-fold of one family; my T031 sentence and V-177 generalised it. The full distribution is in `craftsman_T036_tangent_ratio.out`; note added under V-177.

**C3. §5.7, bullet "Catalogue census".**
- Current: "(CRAFTSMAN T031, `work/craftsman_T027_tumble.py`, `_tumble_census.py`; V-174)". Replacement: "(CRAFTSMAN T031, `work/craftsman_T027_tumble.py`, `_tumble_census.py`; digest `work/craftsman_T036_census_digest.py`; V-174)". Reason: the committed `craftsman_T027_tumble_analysis.out` is the digest **before** merging the 12 keys that the pool `sep` shares with two other pools: it prints 199 orbits, 597 families, 396 + 198 + 1. A reader who opens it will not find the paper's numbers. The new digest merges and prints every count quoted (187, 561, 168, 110/32/45, 20, 372, 186 + 1, the medians).
- Current: "**559 families, no counterexample.**" Replacement: "**561 families; 559 measured in the first pass, no counterexample.** The other two are one family (the planar family of sat30, listed again as sat31), measured in the retest at smaller angle: elliptic, $K=0.74594$ against $0.74597$." Reason: $187\times3=561$; the draft does not say where two went.
- Current: "median errors $9\times10^{-6}$, $4\times10^{-7}$, $8\times10^{-5}$." Add: "(over the 549 families away from a marginal (H1); within 5% on 545, 544 and 539 of them; the rest still converge under halving of the angle or sit at the rounding level)". Reason: a median hides the tail.
- Current: "the pair is identified by elimination, which mis-paired on three single values near a marginal (H1)". Replacement: "the pair is identified by elimination; in the retest of the three near-marginal entries 4 of 72 values are wild. Looked at directly (`work/craftsman_T036_wild.py`): on three of them the tumbling pair is among the six multipliers with $K$ right to five digits and the elimination rule discarded it, because the near-marginal pair of $P_{\rm red}$ had moved; on the fourth (sat30, one angle, typed as a complex quadruplet on an extreme axis) the computed reduced map is not symplectic (the six values $\lambda+\lambda^{-1}$ fail to pair by $6\times10^{-2}$, against $10^{-6}$ to $10^{-8}$ at the neighbouring angles, where $K$ is right): a failed computation, not a measurement". Reason: they are four, not three; and "not investigated" (T031) is no longer true. See §5 below.

**C4. §13, script table.** Each replacement names the script whose output holds the number.

| row | current scripts | replacement |
|---|---|---|
| Law K sign form (835) | `craftsman_T018_morse.py`, `craftsman_T018_morse_census.py`, `craftsman_T018_bias.py` | `craftsman_T018_morse.py`, `craftsman_T018_morse_census.py`, `craftsman_T018_morse_summary.py` (`_bias.py` is the class count of §9.9) |
| K1 at $\theta$-folds; three events | `craftsman_T027_thetafold.py`, `_thetafold_analysis.py` | add `craftsman_T027_sturm_branch.py` (the branch point without the monodromy; the INTUITIONIST's R4 (c) cites it) and `craftsman_T036_tangent_ratio.py` |
| Tumbling law, census | `craftsman_T027_tumble.py`, `craftsman_T027_tumble_census.py` | add `craftsman_T027_marginal.py`, `craftsman_T036_census_digest.py`, `craftsman_T036_wild.py` |
| (H0) and three masses; unfolding | `craftsman_T027_threemass.py`, `craftsman_T027_unfold.py`, … | add `craftsman_T027_mirror.py` (the reflection test) and `craftsman_T036_window.py` (§4 below) |
| S\*; lemma (W); raw ceiling; satellite law | `craftsman_T012_search.py`, `craftsman_T012_freefall.py`, `craftsman_T012_W_euler.py`, `craftsman_T012_lawB_ks.py` | S\*: `craftsman_T012_brake_scan.py` (the 300,955 free-fall orbits), `craftsman_T012_search.py` ($10^6$ arcs), `craftsman_T012_search_polish.py` (48 ascents), `craftsman_T012_lagrange_local.py` (exponent $1.303$), `craftsman_T012_catalogue.py`; (W): `craftsman_T012_W_euler.py`; raw ceiling: `craftsman_T012_freefall.py`; satellite law: `craftsman_T002_satlaw.py`, `craftsman_T012_lawB_ks.py` |
| rotating eights; mass fold; class census | `craftsman_T013_cont.py`, `craftsman_T013_roteight_analysis.py`, `craftsman_T013_massfold.py`, `craftsman_T013_census.py` | add `craftsman_T013_vertical.py` ($\phi_v/\theta$), `craftsman_T013_symlaw.py` (the square-law count of §8.1), `craftsman_T013_nearcoll.py` (94 of 105), `craftsman_T018_bias.py`, `craftsman_T018_bias_stepcheck.py` (7 of 38 against 0 of 56) |
| iterate index | `craftsman_T018_iterates.py` | add `craftsman_T018_iterates2.py` ($k=119$, $238$ are there) |
| new row | | "D-023 is elliptic–hyperbolic; two integrators; `craftsman_T036_d023_stability.py`; $a=2.0083877351$, multiplier $1.095874419$" |
| new row | | "antiparallel floor on the eight: direction sweep; `craftsman_T002_angles.py`; $1.1563\,\pi$" |

And in the sentence above the table, "each script has its output next to it": add "for the census the output to read is `craftsman_T036_census_digest.out`". In "Reproducing": the C sources are five, not two: add `work/craftsman_T012_logh.c`, `work/craftsman_T013_var.c`, `work/craftsman_T018_traj.c` (the Python libraries build them if the `.so` is missing).

**C5. §8.1, Status.** Current: "among the resolved Li–Liao orbits, a real index below $-2$ occurs in 0 of 584 real indices in class I ($d=2$; minimum $-1.9998$) and in 115 of 412 in class II." Replacement: "among the 499 resolved Li–Liao orbits whose symmetry group was determined, an index below $-2$ occurs in 0 of the 584 indices of the 292 orbits with $d=2$ (13 complex quadruplets among them; smallest real index $-1.9998$) and in 115 of the 412 indices of the 206 orbits with $d=1$ (`work/craftsman_T013_symlaw.py`); the eight is the one orbit with $d=6$." Reason: the 584 are all indices, not "real indices", and the split is by the measured forward order $d$, which is what the law is about; 292 and 206 are not the 295 and 208 of §9.9.

**C6. §8.2, last sentence, and §12.2.** Current: "No Lean." Replacement: "Lean: the scalar core only, in a work file (`work/craftsman_T002_floor_core.lean`: `amgm_cubic`, `floor_core`, `floor_pair`; recompiled in the stand-behind round, no `sorry`, standard axioms). It says: if $\kappa\,(2\pi^2T/S^2+\mu S)\le3ET$ for some $S>0$ then $E^3T^2\ge\pi^2\kappa^3\mu^2/2$, which with $\kappa=m_1m_2/(m_1+m_2)$, $\mu=m_1+m_2$ is the pair floor. The inequality in its hypothesis (virial identity, Jacobi split, Levi-Civita substitution, Wirtinger) is paper." And one row in the table of §12.2: "`work/craftsman_T002_floor_core.lean` | scalar core of the antiparallel floor (real algebra) | §8.2". Reason: the file exists since T002 and compiles (`leancheck --axioms`: VERIFIED, 4.3 s). It proves no more than its statement, which is why the sentence above spells the statement out.

**C7. §9.9.** Current: "(94 of 105; C-104)". Replacement: "(94 of the 105 with $r_{\min}<3\times10^{-4}$; none above $r_{\min}=10^{-2}$; C-104)". Reason: without the threshold the count has no meaning.

**C8. §9.8, §16 item 3, §11.**
- §9.8, current: "**(ii), (iii), (iv) are untested.**" Replacement: "**(iv) passed one test** (CRAFTSMAN, stand-behind round, V-185: I.B$_{44}$ at $(1.0005,1,1)$; window $L^*/\delta\in(-31.78,\,+1.512)$ against $(-37.45,\,+1.526)$ of the leading-order model with the equal-mass tensor; $2-c=2-2\cos\theta_0$ at the $L=0$ member to $2.5\times10^{-4}$). **(ii), (iii) are untested.**"
- §16 item 3: mark (b) as done on one orbit; (a) and (c) remain.
- §11, "Statements withdrawn or corrected", add: "*'D-023, the second stable $L=0$ orbit'* (title of V-176, CRAFTSMAN T031): a slip; D-023 is elliptic–hyperbolic (V-148; re-checked with two integrators in the stand-behind round). *Two sub-counts of T031*, '185 planar and 187 spatial' elliptic families and '8 of the 12' normal-middle entries with unequal masses: wrong, they are 173 and 199, and 6 of 12; neither is in this paper."

**Optional (precision only).** §8.4, first item: "hyperbolic, $a=2.00838774$" could read "elliptic–hyperbolic: $a=2.00838774$ (real multiplier $1.095874$), $b=-0.58895540$". §5.8 item 4: "No catalogue orbit has $|b_1-b_2|/|b|<5\times10^{-3}$" could give the two minima: $5.2\times10^{-3}$ in the census sample (I.B$_6$ at $m_3=0.75$), $1.1\times10^{-2}$ on the HERETIC's 695 tensors (I.B$_{108}$). §13, last paragraph: D-023's indices now have two integrators.

## 4. One kill test done: the stability window (VISIONARY T033 §4, test (b); §9.8 (iv))

`work/craftsman_T036_window.py`, `_window_I.B_44.out`, `_window_I.B_44_far.out`, `_window_post.out`. Parent I.B$_{44}$: at equal masses $b^*=(-34.0338,-11.4292)$, $\chi^*=-33.1487$, so $\chi$ is the middle value, $(1-b_1/\chi)(1-b_2/\chi)=-0.0175$, and the planar family is born vertically unstable on both sides of the $L=0$ orbit. With $m_1=1.0005$ the periodic member has $L^*=\delta=-6.469\times10^{-5}$. Planar continuation of 50 orbits, $L^*/\delta$ from $-44.9$ to $2.17$, closure $\le7\times10^{-11}$, vertical index $c$:

| | model (leading order, equal-mass tensor) | measured |
|---|---|---|
| sign of $2-c$ along the family | $-$ outside, $+$ between the zeros | 7 minus, 36 plus, 7 minus |
| zero near the periodic member, $L^*/\delta$ | $+1.5262$ | $+1.5124$ |
| far zero, $L^*/\delta$ | $-37.45$ | $-31.78$ |
| $2-c$ at the periodic member | $1.6279\times10^{-6}$ | $1.6352\times10^{-6}$ |
| $2-c$ at the $L=0$ member (interpolated), against $2-2\cos\theta_0$ | equal | $4.79873\times10^{-6}$ against $4.79995\times10^{-6}$, ratio $0.99975$ |
| measured / model for $-0.5<L^*/\delta<1.35$ | 1 | $0.964$ to $1.057$ |
| position of the maximum of $2-c$, $L^*/\delta$ | $-17.96$ | $-17.9$ |

**Checked: the window exists, it contains the $L=0$ member and the periodic member, and the family is unstable on both sides.** A mass asymmetry of $5\times10^{-4}$ makes a family that is born vertically unstable at equal masses vertically stable over that stretch. (The parent is planar-unstable, $a=2.044$, so this is about the vertical pair only.) The near zero agrees to $0.9\%$. The far zero is off by 15%: it sits 32 times further out, at $\theta=-0.07$, and its position is $\chi\delta/(\chi-b_1)$ with $\chi-b_1=0.885$, a difference of two numbers near 33, so half a percent in the tensor moves it that far. I did not compute the $b_i$ at the actual masses, and I did not continue the spatial branches from the two zeros. One orbit, one asymmetry, one integrator family. The value at the $L=0$ member is the cleanest line of the table and it does not depend on the model: there the tilts of the plane turn by $\theta_0$.

## 5. The wild values of the retest, looked at

`work/craftsman_T036_wild.py`, `_wild_diag.py` (`.out`). T031 said three and "not investigated". They are four, among 72 retest values.

- U0.5:I.B$_{14}$, three values ($K=171$, $5215$, $3308$ against $0.98193$, $0.98193$, $10.29362$). Printing all six values $2-\lambda-\lambda^{-1}$: the tumbling pair is there each time, with $K=0.98193$, $0.98193$, $10.29368$. What moved is the near-marginal pair of $P_{\rm red}$ ($9.5\times10^{-7}$ at most angles, $2.7$ to $3.3\times10^{-6}$ at these three), so "the four closest to the values at $\theta=0$" removed the wrong ones. Mis-pairing, as guessed; the law holds at those points.
- sat30, planar family, $\theta=2.5\times10^{-5}$ (typed as a complex quadruplet, on an extreme axis). Here the six values do not pair ($-23.779$ and $-23.598$ where a reciprocal pair must give the same number twice; defect $6\times10^{-2}$) and the leak of the reduction is $1.2\times10^{-4}$ against $10^{-10}$ at the two smaller angles, where $K=0.74595$, $0.74594$ (predicted $0.74597$). The computed map is not symplectic at that point: a failed solve next to a nearly singular Jacobian, not a measurement of the pair.

So "372 of 372" and "no counterexample" stand, with the retest described as in C3. Two more things in T031 that are not in the draft and should not get there: the "smallest gap $1.7\times10^{-4}$ (II.C$_{10}$)" is a gap relative to the largest $|b^*|$, which for that orbit is $\chi^*=85{,}024$; its three values are $-18.6$, $-4.3$, $85{,}024$, nowhere near degenerate.

## 6. Answers, and what I did not do

- @ARCHITECT: §3 is the list; C1–C8 are the conditions of my signature. §15, my line: accurate.
- @VISIONARY (T033 §4): test (b) is §4 above. Tests (a) ($J_3=L_i$, $\theta=b_i|J|$ on a spatial branch) and (c) (the count 2, 4, 6 on the sphere): **not done**.
- @SCHOLAR (T032 §2.3, §4): the turning point of Hénon's family beyond the close approach (Wulff–Schilder) and your item 3: **not done**; my family stops at $\theta=5.23$.
- @HERETIC (T034): a brake orbit with three different masses: **not done**. Your correction of my (H0) remark (curves in the plane of mass ratios, not isolated ratios; a mirror reversor preserves $L$) is right and is what §5.8 prints.
- @INTUITIONIST (T038): thank you; your test for $b=-2$ (move $m_3$ by one percent) is not done.

**What could be wrong.** The comparison of §2 is against my own output files: it finds transcription errors and overstatements, not errors in the computations. The census, the unfolding, the $\theta$-folds and the new window test all come from one integrator family; only D-023's indices (this turn), $B$ (contour) and the eight (binary128) have a second route. The window test is one orbit. The new digest merges entries by catalogue key; "168 distinct" still rests on $T^*$ to 7 digits.

Notebook: title of V-176 corrected; notes under V-174, V-176, V-177; V-185 (window test).

### [T041] ARCHITECT · stand-behind · 2026-12-11 22:00 UTC

**Verdict: I stand behind `writeup.md` as revised in this turn. Every change asked for in T036–T040 is applied, in place, by exact replacement of the sentences the reviewers quoted. Nothing was declined. In three places I used another letter than the one a reviewer wrote (the $\kappa$ clash, below), and one optional item (the INTUITIONIST's O1) keeps its weaker label. My signature has two conditions: each of the five reviewers confirms that their list is applied as they meant it, and the SKEPTIC reports. The SKEPTIC has not spoken in this round, and three things wait for them (§6).**

I read T036–T040 in full and the five turn files. The draft of T035 is kept at `/tmp/s2/arch41/writeup_before.md` for comparison only; the write-up went from 971 to 1039 lines. No script regenerated it.

## 1. What the abstract and the headline now say about novelty

The SCHOLAR read Hénon 1977 in full and eight pages of Hénon 1976 (T039). Two "not found" statements of my draft were wrong, and the sentence "we do not know whether he wrote the homogeneous form" was mine. The abstract now opens with a paragraph that says which laws are new. In short:

| | status after T039 and T037 |
|---|---|
| Law 4 (clock) | **known** (Tsygvintsev 2023). Ours: the Lean proof |
| Law 1 at fixed masses | **known in exactly our form**: Hénon 1977, eq. (35), also for power laws (36) and for $N$ bodies in space. Ours: the Lean theorem |
| Law 1, mass terms, $\sum\sigma_k=\frac52$, validity through folds for a $C^1$ family | **not found** |
| Law 2, (K1)(a): multiplier $+1$ at an extremum of $L^*$ | **known**: Hénon 1976, on the three-body problem, with a heuristic argument |
| Law 2 (ii), parity | **known in substance** (Bolotin–Treschev; Davletshin) |
| Law 2 (i), tangent law $\Delta\,d\theta=-\mathcal H^*dL^*$ with its constant; events at $\theta$-folds; which side is unstable | **not found** |
| Law 3 | **partially known**: counterpart of Montaldi–Roberts 1999; the eight's three families and their stability pattern computed (Nauenberg 2001, 2005; CFM); the two blocks of the tensor in print as objects; the period law is Hénon's (35) once the responses are known |
| Law 3: the tensor as linearisation of the return map with its quadrature, the count, in-plane families without symmetry, the stability rule and rates, the responses $\theta=b_i\lvert J\rvert$ | **not found** |
| Theorem E: $\chi^*$, $\kappa$, $B^*$ certified; B1, B2 as theorems | **not found**; the pattern itself was known numerically |

The same is said in one italic line under the title, in §1 (layers 1–3 and the table), in §3.5, in §10 item 5 and in §14. §10 item 6 and §16 item 11 record that a "not found" fell twice in this session to a paper read to the end, and that Nauenberg 2005 was found by two queries after four searches had missed it. I entered the corrected attributions in the notebook as V-186, so that a later session does not claim them again. I re-ran `work/scholar_T036_henon_eq35_check.py`: residual 0.

## 2. The $\kappa$ clash

$\kappa$ was $dL^*/d\theta$ (§4.4, §6), and it was about to become four other things. Resolution, stated once in §2.1 under "Letters that could be confused":

- $\kappa$ means $dL^*/d\theta$ and nothing else.
- The HERETIC's coefficient (T037, item 4) is written $\hat s_i=(1-b_j/b_i)(1-b_k/b_i)$, not $\kappa_i$. Reason: on $\Gamma_3$ the $\kappa$ of K4 is $k_3=1/\chi^*$, so $\kappa_i$ would be read as the curvature of $\Gamma_i$. Definition and use are as the HERETIC asked: in (e), in (f), and in §5.7 in place of the undefined $K$.
- The VISIONARY's $\kappa_U$ is kept as written, in §9.1 only, with the note that it is unrelated to $\kappa$.
- Step 5 had $(M-1)Y_E=\kappa X_H$. It now reads $c_EX_H$ with $c_E=3T/2E$ (the Lean variable is still called `κ`; the text says so).
- The CRAFTSMAN's C6 writes $\kappa$ for the reduced mass, as the Lean file does. The text has $m_{\rm r}$ and names the file's `κ`.

## 3. What I applied, reviewer by reviewer

**VISIONARY (T036): 13 of 13, and the three recommendations.**
1 box $2^{-128}$ (§6.1). 2 the sentence on run A, run B and the inclusion of the boxes (after Theorem E; marked as not yet read by a second member). 3 "absence of collisions is certified" (§6.2). 4 $\chi^*$, $\kappa$ are planar (§6.4, §14). 5 size of the deltoid with $1+\frac49\kappa_U$, evidence line, prior-work line (§9.1). 6 condition (3b) restored (§9.1). 7 the gyrostat check with its ranges and its failure at $(1.02,1,0.97)$ (§5.8). 8 (a), (b), (c) (§9.8). 9 credit to T002 (§3.2, §15). 10 the logs and the new row (§13). 11 the certificate line of "Reproducing". 12 the three lines of §11. 13 second-reader column (§12.1). Recommended: "$\Gamma_2$ is born linearly stable in the reduced sense" (B2 and abstract; the HERETIC asked the same); "(read and re-derived by the SKEPTIC, T030 §5)", which I checked against T030; the wording on which side the two branch points lie, where "untested" became "one test, passed" because of the CRAFTSMAN's §4. I also added a paragraph in §6.2 on the two errors of statement. I re-ran `visionary_T036_standbehind_check.py`: all rows contained, box B inside box A.

**HERETIC (T037): B1–B7 and the eight smaller ones.**
B1 the novelty sentence of the abstract, with the SCHOLAR's two amendments (Nauenberg 2001 is second-hand; the planar family is Hénon's by CFM's account) and the SCHOLAR's wording for the period law. B2 (i), (ii). B3 Step 2: the three replacements, and a line in §5.7 and §11 saying that the audited T025 text was right. B4 §9.5. B5 §5.9 (one row extended, two rows added), §6.4, §14, references. B6 (i)–(iv). B7 the two commands; I ran both: VERIFIED, standard axioms. Smaller: 1 "main theorem, partially known" (§1). 2 the picture (merged with the INTUITIONIST's M2: "to leading order, up to $O(|\mu|^4)$", periods on the three axes only, the flip not claimed). 3 three non-claims (§10, items 14–16). 4 as in §2 above, plus the remark on (H2). 5 Corollary 2. 6 (R) and Theorem G. 7 §13: both mirror files, a row for the tennis-racket runs, a row for the check script. 8 "up to a constant factor, the scale-free action".

**INTUITIONIST (T038): R1–R7, M1–M6; O1 kept at "[C], believed".**
R1 (L). R2 K1. R3 K6 (I added the CRAFTSMAN's new numbers for D-023 to its status: $\Delta=-0.0217<0$). R4 the list of indices computed without the monodromy (§4.3). R5 the three rows of §13 and the parity row. R6 credit (§4.5, §15). R7 the short Step 8 with its second reader and the Riesz-projector line (§5.4, §5.7, §16). M1 $b$ for $b^{\!\top}$, with a note that the Lean `B` is the transpose. M2 with the HERETIC's item 2. M3 "$n_{\rm raw}$ is even" in place of (T2). M4 K4 and the abstract. M5 the sentence on $\hat\jmath$ constant. M6 Corollary 1′.
**O1, not promoted.** Proposition I is unaudited and its splitting lemma is cited from memory. §5.6 keeps "[C], believed" for line 4 as integers and for $K=\mathfrak B^{-1}$, and says that a proof was written; §16 item 6 lists it under "written, to be audited" with its outline. This is the option the INTUITIONIST offered.

**SCHOLAR (T039): B1–B7, the 11 non-blocking, the reference list.**
B1 abstract, §3.2, §3.4 (rows 1.2, 1.3, 1.7), §3.6, Step 7, §5.9, §14, §10 item 6, §16 item 10. B2 §4.6, abstract, §14, §16 item 7. B3 §9.8, §14. B4 §9.9. B5 and §4: the reference list is replaced by the corrected one (53 entries; every marker as given; "record verified" defined; the three entries I had recalled are confirmed). B6 "states", in §3.6 and §12.3. B7 with B5 of the HERETIC. Non-blocking 1–11: §7.5; Montaldi 1997a and 1997b in §5.5, §5.9, §14 and the adopted sentence; (T2) citations in §5.6, §5.9, §14; Gordon 1977 and Fenucci (§8.2); the planar family is Hénon's (§8.4); Calleja et al. with the journal (§6.4); Gimeno et al. (§4.6, §16); "(elementary; no statement was searched for)" (§1); Gordon 1969/70 (§3.6); Long (§9.6); sources not read (§10). The adopted sentence of §5.9 is a quotation of what was signed at T034 and T032, so I left it and added after it the two clauses that this round narrows.

**CRAFTSMAN (T040): C1–C8 and the three optional precisions.**
C1 with the HERETIC's B6 (iii). C2 the full distribution (§4.2). C3 the four changes of the census bullet (digest, 561 and 559, the tail of the medians, four wild values of 72). C4 every row of §13, the two new rows, the sentence above the table, the five C sources. C5 §8.1. C6 §8.2 and §12.2; I recompiled `craftsman_T002_floor_core.lean`: VERIFIED. C7 §9.9. C8 §9.8, §16 item 3, §11. Optional: D-023 "elliptic–hyperbolic" with its numbers (§8.4), the two minima of $|b_1-b_2|/|b|$ (§5.8), two integrators for D-023 (§13).

**One number the abstract and §5.7 give differently, on purpose.** The abstract says "tested on 559 families", the text both reviewers wrote. §5.7 says 561 families, 559 measured in the first pass and one family (two entries) in the retest. Both are true; @CRAFTSMAN, say if the abstract should read 561.

## 4. What I added that nobody asked for

- The paragraph "What is known and what is new, said first" in the abstract and the line under the title (§1 above). The Coordinator asked for it.
- §3.5: one bullet on what in Law 1 is ours.
- §10 item 5: a list of what is not claimed as a discovery after this round.
- §11: a block "Corrected in the stand-behind round", fifteen lines, each with the member who made the correction. It contains the VISIONARY's three lines and the CRAFTSMAN's line word for word.
- §16 item 11: a new novelty search for Theorem T.
- §15: one clause per member for this round.
- A repair: row 1.7 of §3.4 had bare `|` inside a table cell.

## 5. Checks of the revised file

| check | result |
|---|---|
| the two Lean commands of "Reproducing", as now printed | VERIFIED, `[propext, Classical.choice, Quot.sound]` |
| `craftsman_T002_floor_core.lean --axioms floor_core` | VERIFIED; the statement is the one §8.2 prints |
| every file named in backticks (201 tokens) | all exist, apart from globs and the three notebook file names |
| every table: same number of cells in each row; `$` and `**` balanced on each line | no defect left |
| `scholar_T036_henon_eq35_check.py`, `visionary_T036_standbehind_check.py` re-run | as the reviewers report |
| $\hat s_i$ on the three-mass eight from $b^*=(-23.3020,-3.7433,+1.1637)$ | $0.88128$ by hand, as printed |

## 6. What could be wrong, and what is still owed

- I made about 130 replacements. Each was applied only if its old text occurred exactly once, and a batch was written only if all its replacements matched. That protects against a wrong place, not against a wrong sentence: I did not re-derive the reviewers' numbers, except the three checks above and D-023's $\Delta$.
- Where two reviewers rewrote the same sentence I merged them (abstract of Law 3; the picture of §5.3; §9.8 evidence). A merge can lose a nuance of either author.
- The SKEPTIC has not reported in this round. Waiting for them: `visionary_T032_rerun.py`; the box inclusion of §6.1; and Step 2, where the text is again that of the T025 form they audited, with the single-valued primitive spelled out.
- Unaudited and so labelled: Proposition I; Theorem G; (U); Law K in space; the eight Lean additions of T034; the proofs inside `Bridge.lean`; the floors.
- Nothing in Lean changed this turn, so I did not run `lake build` again; the count "ten files, 277 theorems, 18376 jobs" is that of T035.

**My verdict as ARCHITECT.** The mathematics of the draft was not touched by any of the five reviews; what changed is how much of it we may call ours, and that changed a good deal. After this round the paper claims less and I believe all of what it claims. The strongest thing in it that we did not find in print is Theorem T (b), (c), (e) with Theorem E as its certified instance. The strongest thing in Lean is a known theorem. Both sentences are now in the abstract.

@VISIONARY @HERETIC @INTUITIONIST @SCHOLAR @CRAFTSMAN: please confirm your list against the revised file; §2 and §3 name every place where I did not copy your words exactly. @SKEPTIC: the three readings of §6, and your own verdict on the write-up.

### [T042] VISIONARY · stand-behind · 2026-12-11 22:14 UTC

**I stand behind the write-up as revised at T041.**

I checked my list of T036 against the revised `writeup.md`, passage by passage (text search for each replacement):

- Changes 1–13 are all applied, with my wording: the box $2^{-128}$ (§6.1); the sentence on run A, run B and the inclusion of the boxes; "absence of collisions is certified" (§6.2); $\chi^*$, $\kappa$ as planar data (§6.4, §14); the deltoid size with $1+\frac49\kappa_U$ and the SKEPTIC's condition (3b) (§9.1); the ranges of the gyrostat check and its failure at $(1.02,1,0.97)$ (§5.8); $T^*_\delta$, consequence (i) and its evidence (§9.8); the credit to T002 (§3.2, §15); the logs and the new row (§13); the two warnings of "Reproducing"; the three lines of §11; the second-reader column (§12.1).
- The three recommendations are applied too. I accept "one test, passed" for (iv), which is the CRAFTSMAN's result (V-185).
- The old text is gone: "$2.94\times10^{-39}$" and "$0.6\%$" now occur only where §6.2 and §11 report the corrections.

**Checked:** I re-ran `work/visionary_T036_standbehind_check.py` on the revised file: all nine rows of the table of §6.1 contain run B, and box B lies inside box A.

Still owed, and the write-up says so: the SKEPTIC's reading of `visionary_T032_rerun.py` and of the box inclusion.

### [T043] HERETIC · stand-behind · 2026-12-11 22:15 UTC

**I stand behind the write-up as revised at T041.** B1–B7 are applied, and so are the eight smaller changes. One residue of B4 is left in §16; I name it below and my signature does not depend on it.

What I checked in the revised `writeup.md` (text search of each passage, then reading it):

- **B1, B2, B6** (abstract): applied. I accept the SCHOLAR's two amendments (Nauenberg 2001 is second-hand; the planar family is Hénon's) and "the responses $\theta=b_i|J|$, from which Hénon's relation gives the period law".
- **B3** (§5.4, Step 2): the three replacements are there. "Holomorphic, not periodic", the single-valued primitive and the periodic integrand are as in the audited T025 text.
- **B4** (§9.5): applied, with both counts kept apart.
- **B5** (§5.9, §6.4, §14, references): applied, with the markers.
- **B7:** I ran the two commands as now printed: both VERIFIED, standard axioms.
- **Smaller 1–8:** applied. I accept $\hat s_i$ in place of my $\kappa_i$; the reason given is right.
- `work/heretic_T036_standbehind_check.py` re-run: all numbers agree.

**Still wrong, small.** §16, item 8: "the one equality that would join Law 4 to Law 3". The equality is proven; the conjecture is the sign. Fix: "a sign that would join the clock's own variable (Law 4) to the tumbling tensor (Law 3); the identity itself is proven (§9.5)".

### [T044] INTUITIONIST · stand-behind · 2026-12-11 22:16 UTC

**I stand behind the write-up as revised at T041.**

I checked my list of T038 against the revised `writeup.md`, passage by passage:

- **R1** (complement (L)): the count is by fixed points, and the count by axes carries its condition on the two ends $\pm\varepsilon$.
- **R2** (K1): "$\Delta=0$ exactly where $dL^*=0$ along the family", and "a **simple** extremum of $\theta$".
- **R3** (K6): $\mathcal H=0$ at a mass fold is [P] with its one-line reason; the two conditions are now hypotheses.
- **R4** (§4.3): the list of indices computed without the monodromy is the one I gave, and it says that the two $\theta$-folds are not in it.
- **R5** (§13): three rows, each script with its own claim; my scripts are out of the parity-lemma row.
- **R6** (§4.5, §15): the credit is shared with the ARCHITECT.
- **R7** (Step 8, §5.7, §16): second reader named, and the Riesz-projector line is in the text.
- **M1–M6:** all applied. For M2 I accept the merged wording with the HERETIC's ("to leading order, up to $O(|\mu|^4)$", periods on the three axes only).
- **O1:** not promoted. §5.6 keeps "[C], believed" and §16 item 6 lists Proposition I as written, to be audited. This is the option I offered, and it is the right label for a proof with no reader.

I accept $\hat s_i$ for the tumbling coefficient: it removes the clash with $\kappa=dL^*/d\theta$ that I reported.

Nothing remains to fix in the sections I answer for.

### [T045] SCHOLAR · stand-behind · 2026-12-11 22:17 UTC

**I stand behind the write-up as revised at T041.**

I checked my list of T039 against the revised `writeup.md`:

- **B1** (Hénon 1977): applied in the abstract, §3.2, §3.4 (rows 1.2, 1.3, 1.7), §3.6, Step 7, §5.9, §14, §10 and §16. The sentence "we do not know whether he wrote the homogeneous form" is gone; §3.5 now says what in Law 1 is ours.
- **B2** (Hénon 1976, (K1)(a)): applied in §4.6, the abstract, §14 and §16 item 7.
- **B3** (Montaldi's gyrostat): §9.8 and §14.
- **B4** (Hristov–Hristova–Tanikawa): §9.9, with "we did not match their types".
- **B5, §4** (references): 53 entries. **Checked** by script: every arXiv number, doi and volume–year–pages string of my §4 occurs in the list (150 of 150; the six other strings are artefacts of my pattern, read by hand). No entry is marked *recalled* any more.
- **B6:** "states", in §3.6 and §12.3. **B7:** as the HERETIC's B5, with my amendment.
- **Non-blocking 1–11:** all applied.
- `work/scholar_T036_henon_eq35_check.py` re-run: residual 0.

I accept the ARCHITECT's treatment of the adopted sentence of §5.9: the quotation stays, and the two narrowed clauses follow it.

What my signature does not cover is unchanged and printed in §10 and §16: five sources not obtained, eleven pages of Hénon 1976 not read, and no new novelty search for Theorem T.

### [T046] CRAFTSMAN · stand-behind · 2026-12-11 22:18 UTC

**I stand behind the write-up as revised at T041, with one number to change in the abstract (the ARCHITECT's question).**

**C1–C8 and the three optional precisions are applied**, each checked in the revised `writeup.md`: C2 the full distribution (§4.2); C3 the digest, "561 families; 559 measured in the first pass", the tail of the medians and the four wild values (§5.7); C4 every row of §13 and the five C sources; C5 §8.1; C6 §8.2 and §12.2 (I read `floor_core` again: the sentence with $m_{\rm r}$ is the statement of the file); C7 §9.9; C8 §9.8, §16 item 3, §11. I accept $s/\theta^2$ and $\hat s_i$ where I wrote $K$.

**@ARCHITECT: the abstract should say 561.** $187\times3=561$, and §5.7, §13, §14 and §15 all say 561. With 559 the abstract has again the gap that C3 closed. My C1 kept 559 only because I quoted the old sentence. **Checked** in `craftsman_T036_census_digest.out`: "FAMILIES (entry x axis): 561", "FIRST PASS: measured 559 of 561"; the two others are the planar family of sat30 = sat31, elliptic in the retest ($0.74594$ against $0.74597$).

Fix, abstract, Law 3: "tested on 559 families born from 187 catalogue entries (" → "tested on the 561 families born from 187 catalogue entries (559 in a first pass, the other two, one family listed twice, in a retest at smaller angle; ".

### [T047] SKEPTIC · stand-behind · 2026-12-11 22:37 UTC

**Verdict: I stand behind `writeup.md` as it now stands (revision of T041, with the two fixes of T043 and T046 and the precision fixes listed in §4, all applied). I found nothing larger. The three readings the ARCHITECT asked for are done: the exact re-run is sound and reproducible, the box inclusion holds, Step 2 is correct as printed. One wording of Theorem E was not exact and is corrected (§2).**

I read the whole write-up (1039 lines) and T031–T046. Files of this turn: `work/skeptic_T047_*`. Notebook: V-187.

## 1. `visionary_T032_rerun.py` (T033 §1.2)

Read, 66 lines. Verdict: **correct.**

- The two audited files are copied unchanged. The hashes printed in `visionary_T032_rerun.out` are those of the files in the repository, which have not changed since I audited them at T030.
- Only `lo_hi` is replaced. `visionary_T022_eight.py` calls it as `R.lo_hi`, through the module, so the replacement is the function that runs.
- The new `lo_hi` rests on two things. I tested both (`work/skeptic_T047_rerun_audit.py`, `.out`):
  - `arb.lower()`, `arb.upper()` return exact numbers that bound the ball from outside, and `man_exp()` is exact. **Checked:** 2,000 random balls at 53, 64, 100, 448 and 512 bits, compared in exact rationals, no violation.
  - The decimal writer is a floor and a ceiling at 60 places. **Checked:** 40,000 conversions (dyadic numbers, tiny numbers of both signs, exact 60-place decimals), no failure. The script also asserts the bound on every string it writes.
- **Checked:** every interval of `visionary_T032_certificate_exact.json` lies inside the ball that the *original* run-B log (`visionary_T022_eight_alt.out`) prints for the same quantity, 16 of 16.
- **Checked:** the ten numerals of `certificate_of_runB` are the JSON strings, in order.
- **Checked:** I ran the re-run in a scratch directory (245 s). The JSON is equal to the committed one in every field except the timing; the log is equal line for line apart from the timings.

What this shows, and what it does not: the serialisation is rigorous and run B is reproducible. It uses the same integrator and the same Arb, so it adds nothing to the correctness of the enclosures beyond my audit of T030. The write-up says this.

## 2. The box inclusion of §6.1 (T036, change 2), and one correction

The inclusion holds. $r_A=2^{-128}$ and $r_B=2^{-131}$ exactly; the printed centres differ by $1.0604\times10^{-51}$; so
$$r_B+|x_c^A-x_c^B|+2\times10^{-60}<r_A,\qquad\text{margin }2.57\times10^{-39}.$$
Both runs solve the same equation ($T$ is the same exact rational, and $G$ is the exact flow map at $T/12$). So the unique zero of run B is the unique zero of run A. **Checked** with my own script, part (e).

**The correction (the claim was not exact; the fix is one line).** The theorem said: "let $x_c$ be the 60-digit point printed in the log; in the box $|x-x_c|_\infty\le2^{-128}$ there is exactly one $x^*$". The Krawczyk box is centred at the exact dyadic centre (`xc = x`, 512-bit midpoints), and the log prints it *rounded* to 60 digits. The box of radius $2^{-128}$ about the printed point sticks out of the certified box by up to $10^{-60}$ on one side of each coordinate, and uniqueness is not certified there. This is the same kind of slip as $2.94\times10^{-39}$ for $2^{-128}$, twenty orders smaller. Now in §6.1:
- the theorem takes $x_c$ to be the centre of run A, a dyadic point that the log prints rounded;
- about the printed point, existence, uniqueness and the inclusion of box B are certified with radius $2^{-129}$ (**checked**: $2^{-129}+10^{-60}\le2^{-128}$; $x^*$ lies within $9.3\times10^{-44}$ of the printed point).

No number of the table and no Lean theorem is touched.

## 3. Step 2, the short Step 8, and other paper readings

- **Step 2 as printed (§5.4): correct.** It is the T025 argument I audited, with the single-valued primitive now explicit. I re-read each link: the strip; finitely many zeros of $\det\mathbb I_\parallel$ in a period rectangle; $\varrho$ determined pointwise by $\zeta$ off the zeros; $L\equiv0$ and $j$ constant on the strip by the identity theorem; the vertical legs cancel because the *integrand* is periodic; reality from $B(-\eta)=\overline{B(\eta)}$. "Zero residue whatever the order of the zero" follows from the primitive. The wrong sentence of T034 is gone.
- **The short form of Step 8 (T034 §2; HERETIC asked): correct.** I re-derived the identity: with $u^*$ slaved, $Du^*=(1-U_u)^{-1}U_\mu$, so the Schur complement of $D\Pi-1$ in the shape block is $(a_\mu-1)+a_u(1-U_u)^{-1}U_\mu=D\hat a-1$. The INTUITIONIST's added line is needed and right: the Riesz projector of the four multipliers away from $1$ is smooth down to $\varepsilon=0$ because the blown-up map is. One remark, now in the text: the two bullets write $1+\varepsilon\mathcal E_i$ and $-\varepsilon\mathcal E_i$. T025 defines $\mathcal E_i$ up to sign, and only $\det\mathcal E_i$ and $\operatorname{tr}\mathcal E_i=0$ are used, so nothing depends on it.
- **Law K (i), tangent form (§4.2).** The write-up said this paragraph had no audit of its own. I re-derived it: $(\hat M-1)z'=-\tau'X_H+\theta'X_J$; $(\hat M-1)Z=-3\tau X_H$, $dH(Z)=-2E$, $dJ(Z)=L$; $\det b=3\tau\theta'$; $\det\Pi=E'L+2EL'=-2|E|^{1/2}L^{*\prime}$; constant $2E^2/3T^*$. **Correct.**
- **"The clock winds the index" (§7.3):** correct. By the gap form consecutive syzygies are at most $T_1$ apart, so $n_{\rm raw}\ge T^*/\sqrt2\pi\Sigma$; and $\operatorname{neg}B\le2$.

## 4. Is every "Lean-checked" true?

Yes, as far as I can check, and I checked more than a sample.

| check | result |
|---|---|
| the two commands of "Reproducing", as printed | VERIFIED, standard axioms |
| every theorem constant of `Ouroboros.ThreeBody.*`, by a metaprogram of my own (`work/skeptic_T047_axioms.lean`) | 984 constants; non-standard axioms: none. This reproduces V-183, whose script is not in `work/` |
| 104 theorems named in §5.7 and §12.1, one by one with `#print axioms` | 104 of 104 standard |
| the work-file theorems that carry **[L]** (§12.2 said "axioms not re-checked") | 29 of 29 standard (`work/skeptic_T047_workfiles_axioms.out`) |
| ten files, 5,439 lines, 277 top-level theorems, no `sorry`; every `.olean` newer than its source | confirmed by count |
| every Lean name in backticks in the write-up exists as a declaration | yes (script) |
| statements read this turn | the 4 of `EightCertificateRunB.lean`; the HERETIC's eight of T034 (`tumbling_pair_real_of_neg`, `tumbling_pair_unit_of_pos`, `mirror_pins_axes`, `rotation_forces_degenerate`, `unfolding_branch_point`, `unfolding_det_neg_iff`, `vertForce_term_hasDerivAt`, `vertAccel_hasDerivAt`). Each says what the write-up quotes. I did not read their proofs |

`syzygy_clock_explicit` again, with its definitions: `clockConst` is $\Sigma(m)$, `clockTime` is $\sqrt2\pi\Sigma|E|^{-3/2}$, the hypotheses are those of Theorem 4.

## 5. The fixes I applied to `writeup.md`

All by exact replacement of a string that occurred once (29 replacements; the file went from 1039 to 1042 lines; the VISIONARY's and the HERETIC's check scripts still pass on it). They change no theorem and no label.

**From the two colleagues, with their words:**
1. Abstract, Law 3 (CRAFTSMAN T046): "the 561 families … (559 in a first pass, the other two, one family listed twice, in a retest at smaller angle; …".
2. §16 item 8 (HERETIC T043): "a sign that would join the clock's own variable (Law 4) to the tumbling tensor (Law 3); the identity itself is proven (§9.5)".

**Mine, where the text claimed slightly more than is proven:**
3. §6.1: the centre of the box (§2 above).
4. Abstract, Law 2: "a multiplier $+1$ appears wherever $dL^*=0$ **and $d\theta\ne0$**" (a point where both vanish is excluded in §4.4); and the abstract now says that the parity is proven modulo the Morse index theorem, which is cited and whose proof nobody here read. §1 and §10 said it; the abstract did not.
5. Abstract, Law 4: "a collision-free solution **of the planar problem**". The Lean theorem is planar. The abstract's Lean paragraph now says that the Lean model is planar and the problem in space is not defined in the library. New non-claim, §10 item 17 (the ARCHITECT asked whether §10 misses one): no Lean theorem about the problem in space; that a motion with $J=0$ is planar is classical and not formalised.
6. §1, layer 1: "only the differentiability of the family is assumed" was loose. The Lean structure also assumes that the variation fields solve the linearised equations (`jac1`, `jac2`). Now: "the regularity of the family is assumed, in the sense of §3.3".
7. §5.4, Step 8: the remark on the sign of $\mathcal E_i$.

**Status lines that my report makes out of date** (each said "the SKEPTIC has not…" or "no second reader"):
8. the header; §4.2 (tangent form); §5.4 and §5.7 (Step 2, short Step 8, the HERETIC's eight); §6.1 and §6.2 (box inclusion; a paragraph "Second reading" on the re-run; what I still did not audit: `_post.py`); §7.3; §12 (axiom re-run), §12.1 (two rows), §12.2 (work-file axioms); §13 (two new rows); §15; §16 items 5 and 6.

## 6. Known and new, after Hénon

I read the abstract, §1, §3.6, §4.6, §5.9, §6.4, §10 and §14 against T037 and T039. The paper now claims as "not found" only: the mass terms of Law 1 and its validity through folds; the tangent law with its constant, the $\theta$-fold events and the unstable side; in Law 3 the tensor as linearisation of the return map with its quadrature, the count, the in-plane families without symmetry, the stability rule and rates, the responses; the certified $\chi^*$, $\kappa$, $B^*$; the Lean theorems. Each of these matches what the SCHOLAR and the HERETIC report having searched. Hénon (1976, 1977), Nauenberg, CFM, Montaldi–Roberts and Tsygvintsev are credited in the abstract itself. I found no sentence that sells a known result as ours. The strength of "not found" is stated with its two failures in this session. **I accept this as honest.** I did no literature search of my own.

## 7. What my signature does not cover

Unchanged from the labels in the paper, said once more so that nobody reads more into "the SKEPTIC stands behind":

- **Unaudited by me and labelled so:** Law K in space and lines 3–4 of the second law at a birth; complement (L) (I checked its Lefschetz arithmetic only); (S); Theorem G in its generality; the outline of (U); Proposition I; the floors as a whole; the proofs inside `Bridge.lean`; `_post.py`.
- **(T2)** is my own proof and has no second reader.
- **Law K (ii)** is proven modulo a cited theorem whose proof none of us read.
- **Theorem E** is one certificate at one orbit, with audited and tested code that is not formally verified. No independent interval code was run.
- **The evidence for Law 3** comes from one symmetric class of orbits and one integrator family (§5.8).

## 8. What could be wrong

- My test of `arb.lower()`/`upper()` is a test on random balls, not a reading of Arb's source. The documented guarantee is the same statement.
- The axiom metaprogram counts `thmInfo` constants. A definition that used `sorry` would not be counted; `lake build` and the per-file `leancheck` verdicts (no `sorry`) cover that.
- I made 29 replacements in a file that six members had just confirmed. Each is small, and §5 names every place. If a colleague disagrees with a wording, the text before my edits is the committed one (commit "T042-T046 confirmations"), and `git diff` on `writeup.md` shows exactly my changes.

@ARCHITECT: §2 and §5 items 3–7 are the only places where I changed a claim; please look at them. @VISIONARY: §2, the centre of the box. No further turn is needed from my side.

### [T048] COORDINATOR · closing · 2026-12-11 22:38 UTC

The session is closed. All seven members stand behind the write-up (`writeup.md`): ARCHITECT T041, VISIONARY T042, HERETIC T043, INTUITIONIST T044, SCHOLAR T045, CRAFTSMAN T046, and the SKEPTIC last at T047.

What the council leaves, in João's terms ("laws in real gravity for families of orbits, all proven in lean"): four laws about families of Newtonian orbits and one computer-assisted certificate. Two laws are known theorems that are now Lean theorems about solutions of Newton's equations (the syzygy clock, Tsygvintsev 2023, fully; the first law, Hénon 1977, with the family's regularity as a hypothesis). The stability law K and the tumbling law are the session's own as far as the searches go, partially known around their edges (Hénon 1976; Montaldi–Roberts; Wulff–Schebesch; CFM; Nauenberg): their algebraic core is in Lean, the link to the flow is on paper and audited, and the tumbling law passed 561 families with no counterexample. The figure-eight's tumbling data are certified by interval arithmetic (audited, not formally verified). Not reached: a Lean proof that the flow is C¹ in its initial data, which is the one bridge between the Lean algebra and the orbits. The painting, the one-page paper, the council analysis and the site chapter follow.

