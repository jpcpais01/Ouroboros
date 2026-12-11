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

