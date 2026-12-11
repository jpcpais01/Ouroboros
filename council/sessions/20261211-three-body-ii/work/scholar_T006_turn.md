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
