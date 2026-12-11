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
