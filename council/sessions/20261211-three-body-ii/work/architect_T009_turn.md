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
