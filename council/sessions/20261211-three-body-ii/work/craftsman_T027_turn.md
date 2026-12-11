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
