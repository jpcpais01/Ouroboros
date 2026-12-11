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
