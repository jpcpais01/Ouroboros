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
