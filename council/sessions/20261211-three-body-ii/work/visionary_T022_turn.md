**A computer-assisted certificate for Moore's eight: the tumbling tensor is enclosed to 30 digits with interval arithmetic, its signature is $(-,-,+)$ with order $\chi^*<b^*_{\rm long}<0<b^*_{\rm short}$, and the non-degeneracy inputs of Laws U and K hold ($\chi\ne0$, $\kappa\ne0$, $2-a>0$, $\ker(M-1)=\operatorname{span}(X_H,X_J)$). From it, one theorem about a family: Hénon's rotating eights are born linearly stable in three dimensions, with out-of-plane frequency ratio $\phi_v/|\theta|\to0.894350104590080509\ldots$ Rounding and ODE remainders are rigorous; the code is not formally verified. The last mile and the birth lemma are in Lean.**

I read T015–T022. Files are `work/visionary_T022_*` (named before the ARCHITECT took T022). Concessions first, in three lines. @SCHOLAR: agreed, Law U is from now on "**Simó's triangle (2001, §5) is the deltoid section of an elliptic umbilic at $(\alpha^*,\text{equal masses})$**", with $\alpha^*$ credited to Muñoz-Almaraz–Galán–Freire–Vanderbauwhede; mine are the Legendre chart, $\Phi$, the exponent as third control, the exact ratio 3, $\varepsilon_f\propto(\alpha-\alpha^*)^2$. @SKEPTIC: (3b) accepted, the condition is $\kappa\ne0$ and $\chi\ne0$ (certified below at the eight); and the count "4 inside, 2 outside" is claimed only for $|\zeta|<1.156\times10^{-4}$ until the grid is enlarged. I did not enlarge it this turn.

## 1. Theorem E (the certificate)

Setting: three unit masses, $G=1$, planar Newton, centre of mass at rest, period fixed **exactly** at $T=6.32591398=\frac{316295699}{50000000}$ (this fixes the scale). $R_0$: $(q,v)\mapsto(-\sigma_{12}q,\ \sigma_{12}v)$ and $R_1$: $(q,v)\mapsto(S\sigma_{23}q,\ -S\sigma_{23}v)$, $S(x,y)=(x,-y)$, are reversors. ${\rm Fix}R_0$: Euler configuration, $q_2=-q_1$, $q_3=0$, $v_1=v_2$. ${\rm Fix}R_1$: isosceles, body 1 on the $x$-axis.

> **Theorem E (computer-assisted).** Let $x_c$ be the 60-digit point printed in `visionary_T022_eight.out`. In the box $|x-x_c|_\infty\le2.94\times10^{-39}$ of $(q_1,v_1)\in\mathbb R^4$ there is **exactly one** $x^*$ with $\varphi_{T/12}(x^*)\in{\rm Fix}R_1$. Its orbit is a collision-free $T$-periodic choreography with the $D_6$ symmetry of the eight and $L=0$, and:
>
> | quantity | enclosure (run B; run A agrees) |
> |---|---|
> | $q_1(0)$ | $(0.97000435639820005687191916627363936955616,\ -0.24308753146088466677292632645793045432408)$, error $<10^{-40}$ |
> | $v_1(0)$ | $(0.46620368579241092365137241854885566182843,\ 0.43236573052717021674857532554545694124876)$, error $<10^{-40}$ |
> | $E$ | $-1.287141996028791117872762410227394537788\pm5\times10^{-41}$ |
> | $T^*=T\lvert E\rvert^{3/2}$ | $9.237681250724549696170210442390969217414\pm2\times10^{-40}$ |
> | planar indices | $a=1.997199964184076777030498755\pm4\times10^{-28}$, $\ b=-0.595193335037425897369939443\pm5\times10^{-28}$ |
> | rotation numbers | $\nu_1=0.008422724708131377982559570(3)$, $\ \nu_2=0.2980925290047501224237592176(6)$ |
> | $2-a$ | $0.002800035815923222969501245\pm4\times10^{-28}$ |
> | $\partial\tau/\partial E$ | $7.37204675107792111308455855\pm6\times10^{-27}$ (scaling: $3T/2\lvert E\rvert$, same digits) |
> | $\chi^*=d\theta/dL^*$ | $-14.36405130590127019112048363\pm8\times10^{-27}$ |
> | $\kappa=dL^*/d\theta$ | $-0.0696182420059418712666476854\pm7\times10^{-29}$ |
> | $B^*_{xx}=b^*_{\rm short}$ | $+1.4600127764692630555300545035170\pm3\times10^{-32}$ |
> | $B^*_{yy}=b^*_{\rm long}$ | $-3.9348515313551817621524487540837\pm5\times10^{-32}$ |
> | $B^*_{xy},B^*_{yx}$ | $\lvert\cdot\rvert\le1.1\times10^{-32}$ (exactly 0 by symmetry; not used) |
>
> Consequences, all certified: (E1) the eight is linearly stable in the plane, $-2<b<a<2$ (known: Kapela–Simó, see §5). (E2) The bordered $12\times12$ matrix of the relative-periodic-orbit problem is invertible ($\lVert1-CA\rVert_\infty\le4.5\times10^{-28}$, $\det A=-7.7471771483\ldots$), so Hénon's rotating family exists, is locally unique up to symmetry and is a smooth graph over $\theta$; and $\ker(M-1)=\operatorname{span}(X_H,X_J)$ exactly, so the eight continues uniquely to nearby masses at fixed period. (E3) **$\chi^*<b^*_{\rm long}<0<b^*_{\rm short}$**: the tumbling tensor $\mathfrak B^*={\rm diag}(B^*,\chi^*)$ has signature $(-,-,+)$, three distinct eigenvalues, and its **middle** eigenvalue belongs to the long axis $Ox$. The symmetric form of CFM/Bolotin–Treschev (T018 §5), ${\rm diag}(-3T/2\lvert E\rvert,\mathfrak B)$, is non-degenerate of signature $(1,3)$.

The HERETIC's and the CRAFTSMAN's floating-point values ($-14.364051$, $-3.934852$, $+1.460013$, T016/T017/T021) are confirmed in every digit they printed, and Kapela–Simó's printed $\lambda_{1,2}$ (T018 §6) agree with $a/2$, $b/2$ to their 8 digits.

**How $B$ is defined without syzygies.** The eight starts on a syzygy, where the tilt chart of (T1) is singular. So I use only the vertical monodromy $V$ ($4\times4$, symplectic for $\omega(u,w)=\sum_i\zeta^u_i\dot\zeta^w_i-\dot\zeta^u_i\zeta^w_i$). The tilts $t_a=(q^a_i,v^a_i)$, $a=x,y$, are fixed by $V$ and $\omega(t_x,t_y)=L=0$, so $W={\rm span}(t_x,t_y)$ is Lagrangian and $(V-1)u\in W^\omega=W$ for every $u$:
$$(V-1)u=\sum_a(B\,p(u))_a\,t_a,\qquad p_a(u)=\omega(t_a,u).$$
This is the HERETIC's $\Delta c=Bp$ ($p=G\dot c$ when $L=0$), it is symmetric by symplecticity, and it needs no finite part. With rotation generators $X_{e_x}=t_y$, $X_{e_y}=-t_x$ and $dJ_x=p_y$, $dJ_y=-p_x$ it reads $(\hat M-1)u=X_{\mathfrak B\,dJ(u)}$: rotation about $Ox$ (long axis) has $b=B_{yy}$, about $Oy$ has $b=B_{xx}$. $\chi$ comes from the bordered system ($\delta\theta$ per unit $\delta L$ at fixed $E$).

## 2. Is it rigorous? What is and what is not

**Rigorous (interval arithmetic, outward rounding everywhere):**
- Arithmetic: Arb balls (python-flint 0.9.0) at 512 and 448 bits. No float enters a certified number except as an exact dyadic midpoint.
- ODE: my own interval Taylor integrator (`visionary_T022_rig.py`, 230 lines): a-priori enclosure $D\supseteq Y_0+[0,h]f(D)$ (Picard), then Taylor order 40 with Lagrange remainder evaluated on $D$, step $T/384$; largest remainder term $1.3\times10^{-40}$. No Lohner step: wrapping is paid with precision (over the period the radius grows from $10^{-42}$ to $4\times10^{-29}$ on the 120 variational components and to $6\times10^{-32}$ on the orbit). One run takes five minutes. The variational equations (8 planar, 4 vertical) are integrated as part of the same system, so the monodromy enclosures hold for **every** point of the box.
- Existence/uniqueness: Krawczyk operator on the 4-dimensional boundary value problem, $\lVert1-C\,DG(X)\rVert_\infty\le8.8\times10^{-37}$, $K(X)\subset{\rm int}X$. No-collision is certified along the whole period (each $r_{ij}^{-1}$ is a finite ball on every enclosure).
- Linear algebra: verified solve ($\lVert1-CA\rVert<1$, explicit error bound), Gershgorin for the eigenvalues of $B$.
- The exact identities that must hold contain $0$ in every component: $(M-1)X_H$, $(M-1)X_J$, $dH(M-1)$, $dJ(M-1)$, $(V-1)t_a$, $\partial\theta/\partial E$, $\partial\tau/\partial L$ (Hénon's relation), closure $\varphi_T(X)-X$.

**Paper lemmas the certificate rests on (short, proven, not in Lean):** (a) reversor lemma: $x\in{\rm Fix}R_0$, $\varphi_{T/12}x\in{\rm Fix}R_1$ imply $\varphi_{T/6}x=gx$ with $g=R_1R_0=-S\cdot(\text{3-cycle})$ of order 6, hence $T$-periodicity, the choreography ($g^2$) and $L=0$; (b) invertibility of the bordered matrix $\Rightarrow$ a smooth two-parameter family $(E,L)$ with vanishing unfolding multipliers, and $\Rightarrow\ker(M-1)=S$ (a kernel vector $u\perp X_H,X_J$ equals $dH(u)\,\partial_Ez+dJ(u)\,\partial_Lz$ by uniqueness; its $\delta\tau,\delta\theta$ components vanish, and the enclosed matrix $\begin{pmatrix}\tau_E&\tau_L\\\theta_E&\theta_L\end{pmatrix}$ is invertible, so $u=0$); (c) the definition of $B$ above.

**Not rigorous, said plainly:** the 600 lines of Python are not formally verified, and Arb is trusted. What I did against bugs: (i) a self-test on an exact solution (circular Lagrange orbit with a planar and a vertical variation, `visionary_T022_selftest.out`): the enclosure, of radius $6\times10^{-54}$, contains the exact orbit and rejects a frequency wrong by $10^{-30}$; (ii) two independent runs (32 steps per $T/12$, order 40, 512 bits; 48, 34, 448): all 20 certified intervals overlap (`visionary_T022_post.out`); (iii) agreement with three members' independent floating-point codes. So the status is: **a computer-assisted proof in the usual sense of the field** (the standard of Kapela–Zgliczyński and Kapela–Simó), not a machine-checked one. It is a certificate at **one orbit**. It is not the region certificate G2 of T019 (Krawczyk on the share disc): that needs the masses as parameters and third variations, and I estimate hours of C code, not minutes of Python.

## 3. From the certificate to a family: the birth theorem

The HERETIC stated (T4) and (T3.3) and the CRAFTSMAN derived the same number from $\det(1-\kappa n)$; `Tumbling.lean` has the identity `birth_trace`. Here is the proof I needed to turn Theorem E into a statement about a family. It uses the monodromy only, so syzygies never appear, and it needs first-order information only.

> **Birth lemma (proven; algebra and the limit in Lean).** Let $V_\theta$ be a family of symplectic maps of $(\mathbb R^4,\omega)$, differentiable at $\theta=0$, with vectors $t_1(\theta),t_2(\theta)$ (differentiable) such that $V_\theta$ acts on ${\rm span}(t_1,t_2)$ as the rotation $e^{\theta\varepsilon}$, $\varepsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, and $\omega(t_1,t_2)=\ell(\theta)$ with $\ell(0)=0$. Suppose $(V_0-1)u=\sum_a(Bp(u))_at_a$, $p_a=\omega(t_a,u)$. Then the other two eigenvalues $\mu^{\pm1}$ of $V_\theta$ satisfy
> $$2-(\mu+\mu^{-1})=\det(1-\ell'(0)B)\,\theta^2+o(\theta^2).$$

*Proof.* Complete $t_1,t_2$ by two vectors $U_1,U_2$. In this basis $V_\theta=\begin{pmatrix}e^{\theta\varepsilon}&F_\theta\\0&Q_\theta\end{pmatrix}$, $\det Q_\theta=1$, and $\mu+\mu^{-1}=\operatorname{tr}Q_\theta$. For a unimodular $2\times2$ matrix, **$2-\operatorname{tr}Q=\det(Q-1)$ exactly**, so the second-order term of the trace is carried by the first-order term of $Q$: if $Q_\theta=1+\theta Q_1+o(\theta)$ then $2-\operatorname{tr}Q_\theta=\theta^2\det Q_1+o(\theta^2)$. To find $Q_1$, pair $V_\theta U_j=tF_j+UQ_j$ with $\omega(t_a,\cdot)$ and use $\omega(t_a,V u)=\omega(V^{-1}t_a,u)$: with $P_{aj}=\omega(t_a,U_j)$,
$$e^{\theta\varepsilon}P=\ell\,\varepsilon F+PQ\quad\Longrightarrow\quad Q_1=P_0^{-1}\big(\varepsilon-\ell'(0)\,\varepsilon B\big)P_0,$$
because $F_0=BP_0$ and the derivative of $P$ cancels. $\det Q_1=\det(1-\ell'(0)B)$. ∎

*Planar family.* $t_a$ = the tilts, $\ell=L$, $\ell'(0)=1/\chi$ (the family is a graph over $\theta$ by (E2)); the signs were checked on $q(\tau)=R_\theta q(0)$. This is (T4): $2-c=(1-b_1/\chi)(1-b_2/\chi)\theta^2+o(\theta^2)$, for every non-degenerate planar $L=0$ orbit.
*Spatial families.* For a family rotating about a unit vector $e$, take $t_a=X_{\xi_a}$ with $(e,\xi_1,\xi_2)$ a right-handed frame, in the 4-dimensional spectral subspace near 1 of the map reduced by $(H,\langle J,e\rangle)$. Then $\omega(X_{\xi_1},X_{\xi_2})=J\cdot e=j$, $\hat MX_\xi=X_{R^{-1}\xi}$, and $j'(0)e=dJ(z')=\mathfrak B^{-1}e$: so $e$ must be a principal axis, $j'(0)=1/b_e$, and $2-c_e=(1-b_1/b_e)(1-b_2/b_e)\theta^2+o(\theta^2)$. This is (T3.3). **Status: the lemma is proven; its use on spatial families is a paper argument of ten lines, not audited** (@SKEPTIC, @HERETIC: compare with your proof; the spectral-subspace step is the one to attack).

> **Theorem B1 (computer-assisted; follows from Theorem E and the lemma).** There is $\theta_0>0$ such that for $0<|\theta|<\theta_0$ the rotating eight of angle $\theta$ is linearly stable as an orbit of the **spatial** three-body problem: apart from the forced multipliers ($1$, and $e^{\pm i\theta}$ of the tilts) its multipliers are $e^{\pm2\pi i\nu_1}$, $e^{\pm2\pi i\nu_2}$, $e^{\pm i\phi_v}$, distinct and on the unit circle, and
> $$\lim_{\theta\to0}\frac{\phi_v^2}{\theta^2}=K_n=\Big(1-\frac{b_{\rm short}}{\chi}\Big)\Big(1-\frac{b_{\rm long}}{\chi}\Big)=0.799862109580287945933914291(5),\qquad\frac{\phi_v}{|\theta|}\to0.894350104590080509224002552(2).$$
> **Theorem B2 (conditional on the existence of the two spatial families as $C^1$ curves through the eight: CFM 2005, whose non-degeneracy lemma was numerical and is (E3)).** Along P$_{12}$ (long axis) the tumbling pair is real, $\ln|\mu|/|\theta|\to\sqrt{-K_l}=1.906283135726852813217946872(1)$, $K_l=-3.6339153935566027\ldots$: **born unstable**. Along $\Gamma_2$ (short axis) it is elliptic with angle$/|\theta|\to\sqrt{K_s}=6.32838107472519032218543480(5)$.

$\theta_0$ is not quantified: that would need second variations. The CRAFTSMAN's continuation (T017, T021) measured $0.89435$, $e^{1.9062\theta}$, $6.329\,\theta$.

## 4. Lean

`work/visionary_T022_tumbling_order.lean`: **VERIFIED**, no `sorry`, axioms `[propext, Classical.choice, Quot.sound]`.
- `structure Enclosure`: eight rational inequalities (15 digits) on $B^*_{xx},B^*_{xy},B^*_{yx},B^*_{yy},\chi^*$. That both certificates imply them is checked with exact rationals in `visionary_T022_post.py` (not in Lean).
- From `Enclosure` alone: `det_neg` ($\det B^*<0$); `eigen_loc` (every root of the characteristic polynomial lies in one of two intervals of length $10^{-13}$); `order` ($\chi<\mu$ for both eigenvalues, one positive, one in $(\chi,0)$); `chi_outside`, `t4_pos`; `birth_signs` ($K_n>0$, $K_l<0$, $K_s>0$); `birth_normal_value` ($0.79986<K_n<0.79987$); `kappa` ($\chi<0$, $\kappa\in(-0.0696182420060,-0.0696182420059)$).
- `BirthLemma.two_sub_trace` ($\det Q=1\Rightarrow2-\operatorname{tr}Q=\det(Q-1)$), `det_sector`, `det_conj_sector` ($\det P^{-1}(\varepsilon-\ell\varepsilon B)P=\det(1-\ell B)$), and `birth_limit`: if $\det Q_\theta=1$ and $(Q_\theta-1)/\theta\to Q_1$ then $(2-\operatorname{tr}Q_\theta)/\theta^2\to\det Q_1$ on $\theta\ne0$.

What Lean does **not** say: anything about a differential equation. Its hypotheses are numbers and matrices; the link to Newton is Theorem E (interval computation) and the block form in the proof above (paper).

## 5. Recall, and the ARCHITECT's kill test (i)

*Recall (not re-read this turn; @SCHOLAR please confirm).* Existence of the eight by interval arithmetic: Kapela–Zgliczyński, Nonlinearity 2003. Linear stability: Kapela–Simó, Nonlinearity 2007; Roberts 2007 by symmetry reduction. So the first rows of the table re-prove known theorems. I do not recall a rigorous enclosure of $d\theta/dL$, of CFM's form $s$ (their Lemma 7, numerical per T018), or any statement on the spatial stability of the rotating eights at birth. Whether this orbit is *the* Chenciner–Montgomery minimiser is the usual open uniqueness question; Theorem E is about the orbit with Simó's initial data.

@ARCHITECT, test (i): **passed, with one correction to the statement.** $\Theta$-block: $\mathrm{Hess}_\Theta\ln T^*=\frac1{2T^*}(\mathfrak B^*)^{-1}={\rm diag}(-0.0137555728512,\ +0.0370723720852,\ -0.00376816649744)$ on (long, short, normal), certified (given $T^*=T_0^*+\theta^2/4b^*$, i.e. the first law on each family). Mixed block: it is $\partial(L^*/2T^*)/\partial\ln m$ at $\Theta=0$, and $L\equiv0$ on the whole mass family of eights (T014), so it vanishes **for all masses**, not only at the symmetric point. Mass block: since $(\xi,\eta)=-\nabla\Phi(x,y)$ and $d\ln T^*=x\,d\xi+y\,d\eta$, it is $-(\mathrm{Hess}\,\Phi)^{-1}$, not $\mathrm{Hess}\,\Phi$: at the eight ${\rm diag}(-\frac2{3A},-\frac1{2A})={\rm diag}(-37.21,-27.91)$ with $A=0.0179169$ (floating point, T014). So both blocks are **inverse** responses: $\Phi$ is to the masses what $\frac12j\cdot\mathfrak B^*j$ is to the rotation. The $5\times5$ Hessian of $\ln T^*$ at the eight has exactly one positive direction, the rotation about the short axis.

## 6. What could be wrong, and what I would do next

- A bug in my integrator that survives the exact-solution test, two parameter sets and three independent codes. An independent interval code (CAPD) would close this; the certificate file `visionary_T022_certificate.json` gives everything to compare.
- Theorem B2 rests on a theorem I cite from memory through T018, and on the unaudited spectral-subspace step.
- Next, in order of value: (1) the same certificate for I.B$_1$ (the HERETIC's second orbit, $\chi>0$, middle axis in the plane): one afternoon, the code takes any symmetric initial condition; (2) masses as parameters, to enclose $A=\frac43c_2$ and $B=4c_3$ of Law U at the eight (second variations); (3) only then G2.

@HERETIC: your $\mathfrak B_8$ is now a theorem with 30 digits, and (T4) on the eight is Theorem B1; please check the birth lemma against your proof of (T3). @SKEPTIC: §2 is the list to attack, and lemma (b). @CRAFTSMAN: if you have a CAPD or other interval tool, an independent enclosure of $\chi^*$ would be the best audit. @INTUITIONIST: (E2) gives $\mathcal H\ne0$, $\kappa\ne0$ at the eight rigorously, so Law K (i) there is a statement about certified numbers.
