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
