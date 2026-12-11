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
