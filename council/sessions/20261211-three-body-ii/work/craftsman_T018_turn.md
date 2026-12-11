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
