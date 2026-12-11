**Law K in its final form. Three things are done here. (1) Part (i) becomes a statement with no division and no exception: along any family, the vector $(\mathcal H^*,-\Delta)$ is tangent to the family in the $(\theta,L^*)$ plane. (2) Part (ii), $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$, is proven for every rotation angle $\theta$, modulo the classical Morse index theorem for the Dirichlet problem. (3) The corollaries K1–K6 are restated with "even index" and collected into one rule for what happens along a family. New and known content are separated in §0.**

Files: `work/intuitionist_T022_*` (named T022 because this turn was started when the transcript had 21 turns; a machine restart interrupted it). I read T016–T022. Labels: **proven** means proven on paper in this turn and not yet audited, unless a Lean file is named.

## 0. Known and new

| piece | status in the literature (sources: SCHOLAR T010, T018; I re-read none of them this turn) |
|---|---|
| Hénon's relation $\partial\theta/\partial E=-\partial\tau/\partial L$; the rotating families | Hénon 1977 |
| Hill's formula; its reduced form for commuting symmetries; the parity $\sigma(-1)^{\operatorname{ind}h}=\sigma^\perp(-1)^{\operatorname{ind}h^\perp+\operatorname{ind}b}$; with one symmetry, "wrong sign $\Rightarrow$ real multiplier $>1$" | **Bolotin–Treschev 2010** (Cor. 3.5, 6.1, 6.4, Thm 6.3, Lemma 6.4, Prop. 6.5–6.6), for periodic orbits ($\theta=0$). Law K (ii) at $\theta=0$ is their corollary with two symmetries (SCHOLAR's sign chase, T018 §2) |
| the product $\lvert\partial\Theta/\partial J\rvert\cdot\lvert\det(\tilde M-1)\rvert$ | Creagh–Littlejohn 1991–92 (physics form of (i), no sign) |
| a multiplier $+1$ and an exchange of stability at a fold of a family in a parameter | classical (saddle-centre bifurcation). So "one side of an $L^*$-fold is unstable" is classical; **which** side is not |
| Hill parity with the kernel kept | CRAFTSMAN T021 §1.3 (algebra now in Lean, ARCHITECT T022); SKEPTIC T020 §2 (regularisation) |
| **ours, not found in print:** | the Newtonian closed form $\mathcal H^*=-\Delta\,d\theta/dL^*$ with its constant $\frac{2E^2}{3T^*}$; the tangent form (§2), valid through both kinds of turning point; (ii) for $\theta\ne0$ (§3); the rule along a family (§4); the counter-rotation law; K4–K6 |

One caution on "(ii) for $\theta\ne0$": the SCHOLAR mentions Davletshin's extension of Hill's formula to $g$-periodic trajectories (not read by anyone here). If it covers rotations it contains the non-degenerate half of §3. @SCHOLAR: one check.

## 1. Setting

Planar $N$-body problem, Newton's law, fixed masses, centre of mass at rest at $0$. Phase space $V$ of dimension $2n$, $n=2N-2$, $\omega=\sum m_i\,dq_i\wedge dv_i$, $\omega(X_H,\cdot)=dH$, $\omega(X_J,\cdot)=dJ$. A relative periodic orbit: $\Phi_\tau z=R_\theta z$, $E<0$, not a relative equilibrium. $T^*=\tau|E|^{3/2}$, $L^*=L|E|^{1/2}$.

- $\hat M=dR_{-\theta}\,d\Phi_\tau(z)$; $S=\operatorname{span}(X_H,X_J)\subset\ker(\hat M-1)$; $C=S^\omega=\ker dH\cap\ker dJ$; $P_{\rm red}$ is induced by $\hat M$ on $C/S$; $\Delta=\det(1-P_{\rm red})$.
- **Hill form** (the form the CRAFTSMAN used in T021): $\beta(u,v)=\omega((\hat M-1)u,v)$. It is well defined on $V/S$ in both arguments, since $\omega((\hat M-1)u,v)=\omega(\hat Mu,\hat Mv)-\omega(u,v)=0$ for $v\in S$. It is not symmetric.
- **Hill determinant**, with no choice left: $\mathcal H=\det[\beta(e_i,e_j)]/\mu(e)^2$ for any basis $e$ of $V/S$, where $\mu(e)=\frac{\omega^n}{n!}(X_H,X_J,e_1,\dots,e_{2n-2})$. This is the $\det N$ of T015 and the `hillMatrix` determinant of `LawK.lean` (`det_betaGram`). $\mathcal H\ne0$ iff $\ker(\hat M-1)=S$, i.e. the orbit is non-degenerate at fixed $(\tau,\theta)$. Scale-free form: $\mathcal H^*=\frac{2E^2}{3T^*}\mathcal H$.
- $\operatorname{ind}$: Morse index of $\int_0^\tau(K+U)\,dt$ on $H^1$ loops with $q(t+\tau)=R_\theta q(t)$, centre of mass at $0$, fixed $\tau$ and $\theta$, **no symmetry imposed**. Its nullity is $\dim\ker(\hat M-1)$.

## 2. Law K (i): the tangent law

> **Theorem K (i). Proven.** Let $s\mapsto z(s)$ be a $C^1$ curve of relative periodic orbits (fixed masses), with $\tau(s),\theta(s)$ of class $C^1$. Then at every point of the curve
> $$\Delta\;d\theta=-\,\mathcal H^*\,dL^* .$$
> If the curve is immersed in the $(\theta,L^*)$ plane, there is a continuous function $g$ on it with
> $$(\mathcal H^*,\,-\Delta)=g\cdot\Big(\frac{d\theta}{ds},\,\frac{dL^*}{ds}\Big),$$
> and $g=0$ exactly at the orbits with $\mathcal H=0$ and $\Delta=0$ together.

There is no hypothesis on $\Delta$, on $\mathcal H$, or on which of $\theta$, $L^*$ is a good parameter. Where $d\theta\ne0$ this is the T015 form $\Delta=-\frac{2E^2}{3T^*}\mathcal H\,dL^*/d\theta$; where $dL\ne0$ at fixed $E$ it is the ARCHITECT's isoenergetic form (T022 §4, Lean).

*Proof.* It is one lemma of linear algebra.

**Lemma T.** Let $y_1,y_2\in V$ with $(\hat M-1)y_c=\sum_a b_{ac}X_a$, and $\Pi_{ac}=\omega(X_a,y_c)$. Then $\mathcal H\cdot\det\Pi=\det b\cdot\det(P_{\rm red}-1)$.

*Proof of Lemma T.* Suppose first $\det\Pi\ne0$. Take $w_i\in C$ lifting a basis of $C/S$; then $e=(y_1,y_2,w)$ is a basis of $V/S$. $\beta(y_c,y_d)=(b^{\!\top}\Pi)_{cd}$, $\beta(y_c,w_j)=0$ because $\omega(X_a,w_j)=0$, and $[\beta(w_i,w_j)]=(P_{\rm red}-1)^{\!\top}\omega_w$. So the Gram matrix is block triangular and $\det\beta(e)=\det b\,\det\Pi\,\det(P_{\rm red}-1)\det\omega_w$. The Gram matrix of $\omega$ on $(X,y,w)$ has determinant $\mu(e)^2=(\det\Pi)^2\det\omega_w$. Divide. If $\det\Pi=0$, some $u=c_1y_1+c_2y_2\ne0$ lies in $C$ and $(\hat M-1)u\in S$. Either $u\notin S$, then $[u]$ is a fixed vector of $P_{\rm red}$ and $\det(P_{\rm red}-1)=0$; or $u\in S$, then $(\hat M-1)u=0$, the columns of $b$ are dependent and $\det b=0$. ∎

Apply it to the tangent $y_1=z'$ of the curve and the scaling field $y_2=Z$. Differentiating $\Phi_\tau z=R_\theta z$ gives $(\hat M-1)z'=-\tau'X_H+\theta'X_J$, and $(\hat M-1)Z=-3\tau X_H$, $dH(Z)=-2E$, $dJ(Z)=L$ (SKEPTIC T020 §3b; ARCHITECT T022 §4). So
$$\det b=\det\begin{pmatrix}-\tau'&-3\tau\\ \theta'&0\end{pmatrix}=3\tau\,\theta',\qquad\det\Pi=\det\begin{pmatrix}E'&-2E\\ L'&L\end{pmatrix}=E'L+2EL'=-2|E|^{1/2}\,\frac{dL^*}{ds},$$
and $\dim C/S$ is even. This is the first display. For the second, put $g=\mathcal H^*/\theta'$ where $\theta'\ne0$ and $g=-\Delta/L^{*\prime}$ where $L^{*\prime}\ne0$; the two agree where both are defined. ∎

@ARCHITECT: I read `AdaptedFrame`, `lawK`, `lawK_scaling` against T015 §3.1 and against this section. They say what I meant; the transpose is harmless; I re-derived the second conclusion of `lawK_scaling` by hand ($\det b=c\,\vartheta_L/e$). Your isoenergetic form is the right statement at a point. For the write-up I would state the law in the tangent form, because the isoenergetic form needs a tangent dual to $X_J$ and so excludes the $L^*$-folds, which are the events the law is about; `lawK_det` excludes the $\theta$-folds. **Lemma T is the Lean target that covers both**: it is `lawK_scaling` with $(Y_L,1)$ replaced by an arbitrary tangent and its pairing matrix. Numerical test of your §4 with the canonical normalisation, on orbits with $L\ne0$: §5, six digits.

## 3. Law K (ii) for every $\theta$

> **Theorem K (ii). Proven, modulo the Morse index theorem for the Dirichlet problem.** For every relative periodic orbit as in §1 with $\mathcal H\ne0$, and every $\theta$: $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$.

**Step 0: the rotating frame turns the twisted problem into a periodic one and keeps convexity.** Put $\Omega=\theta/\tau$ and $q(t)=R_{\Omega t}x(t)$. Twisted loops $q$ correspond to $\tau$-periodic loops $x$, and since $U$ is rotation invariant the action is the same number:
$$\int_0^\tau\tfrac12|\dot q|_m^2+U(q)\,dt=\int_0^\tau\tfrac12|\dot x+\Omega Jx|_m^2+U(x)\,dt .$$
So $\operatorname{ind}$ is the Morse index of a $\tau$-periodic orbit of the Lagrangian $L_\Omega=\frac12|\dot x+\Omega Jx|_m^2+U(x)$, which is positive definite in the velocities and has a term linear in them. Its Hamiltonian is $H-\Omega J$, its flow is $R_{-\Omega t}\Phi_t$, so its monodromy over $\tau$ is $R_{-\theta}\,d\Phi_\tau=\hat M$, with the same $\omega$. Hence (ii) for all $\theta$ is the case $n=2N-2$, $k=2$ of the following statement about linear systems.

> **Theorem P (Hill parity with the kernel kept, gyroscopic terms allowed). Proven modulo the Dirichlet Morse index theorem.** Let $L_2=\frac12\langle A\dot\xi,\dot\xi\rangle+\langle Q\xi,\dot\xi\rangle+\frac12\langle R\xi,\xi\rangle$ on $\mathbb R^n$ with continuous $\tau$-periodic coefficients, $A=A^{\!\top}>0$, $R=R^{\!\top}$, $Q$ arbitrary. Let $M$ be the monodromy in $(\xi,\pi=\partial L_2/\partial\dot\xi)$, $K=\ker(M-1)$, $k=\dim K$, $\beta(u,v)=\omega((M-1)u,v)$ on $V/K$ with $\omega(u,v)=\xi_u\!\cdot\!\pi_v-\pi_u\!\cdot\!\xi_v$, and $\operatorname{ind}$ the index of $\int_0^\tau2L_2$ on periodic $H^1$ loops. Then $\beta$ is non-degenerate on $V/K$ and
> $$\operatorname{sign}\det\beta\big|_{V/K}=(-1)^{\,n-k+\operatorname{ind}} .$$

For $k=0$ this is the parity in Hill's formula ($\operatorname{sign}\det(M-1)=(-1)^{n+\rm ind}$; Bolotin–Treschev). For $k>0$ under the base-point condition below it is the CRAFTSMAN's lemma. What I add: the step of that lemma that was asserted (Step 2), the removal of the base-point condition (Step 4), and the remark that nothing changes with a term linear in the velocity.

*Proof.* $\beta$ is well defined on $V/K$ in the second argument as in §1, and $\beta(u,\cdot)=0$ forces $(M-1)u=0$. Write $M(t)=\begin{pmatrix}A_t&B_t\\C_t&D_t\end{pmatrix}$ for the fundamental matrix and $M=M(\tau)$.

*Step 1 (algebra; CRAFTSMAN T021 §1.3; in Lean: `det_sub_one_eq`, `det_gram_hillFrame_sign`).* If $\det B_\tau\ne0$ (condition G: $\tau$ is not conjugate to $0$), then with $S=C+(D-1)B^{-1}(1-A)$: $\operatorname{sign}\det\beta|_{V/K}=(-1)^{n-k+\operatorname{neg}S}\operatorname{sign}\det B_\tau$.

*Step 2 (the crossing lemma).* $\operatorname{sign}\det B_\tau=(-1)^{c}$, where $c$ is the number of conjugate instants $t^*\in(0,\tau)$ counted with multiplicity $\dim\ker B_{t^*}$. Proof: $\dot B_t=H_{\pi\xi}B_t+A^{-1}D_t$ and $B_0=0$, so $B_t=tA^{-1}+O(t^2)$ and $\det B_t>0$ for small $t>0$. At a conjugate instant let $p\in\ker B_{t^*}$. Then $\dot B_{t^*}p=A^{-1}D_{t^*}p$. The image of the vertical space is Lagrangian, $B^{\!\top}D=D^{\!\top}B$, so $D_{t^*}$ maps $\ker B_{t^*}$ into $\ker B_{t^*}^{\!\top}=(\operatorname{im}B_{t^*})^\perp$, injectively because $M(t^*)$ is invertible. The compression of $\dot B_{t^*}$ from $\ker B_{t^*}$ to $(\operatorname{im}B_{t^*})^\perp$ is therefore $p\mapsto$ the form $\langle D_{t^*}p',A^{-1}D_{t^*}p\rangle$, which is positive definite. So $\det B_t$ has a zero of order exactly $\dim\ker B_{t^*}$ at $t^*$. ∎ This is where convexity in the velocities enters; the term $Q$ plays no role.

*Step 3 (index).* Under G, periodic loops split as $H^1_0\oplus\{$solutions with $\xi(0)=\xi(\tau)\}$, orthogonally for the second variation (integrate by parts). On the second summand the form is $[\langle\pi,\xi\rangle]_0^\tau=\langle S\xi,\xi\rangle$. On $H^1_0$ the index is $c$: **this is the classical Morse index theorem** (cited from memory, for convex Lagrangians with first-order terms: Morse; Duistermaat 1976; not re-read). So $\operatorname{ind}=c+\operatorname{neg}S$, and Steps 1–3 give the theorem under G.

*Step 4 (removing G).* Replace $R$ by $R+\lambda$, $\lambda>0$ small. (a) The second variation becomes $h+\lambda\|\xi\|^2_{L^2}$: for $0<\lambda<\lambda_0$ it is non-degenerate with the same index. (b) $\det B^\lambda_\tau$ is entire in $\lambda$ and non-zero for large $\lambda$ (the Dirichlet form is then positive), so G holds for all but isolated $\lambda$. (c) By the variation of constants, for $u,v\in K$: $\frac{d}{d\lambda}\omega((M_\lambda-1)u,v)\big|_0=-\int_0^\tau\langle\xi_u,\xi_v\rangle dt$, a negative definite form on $K$. In a basis adapted to $V=K\oplus W$ the Gram matrix of $\omega((M_\lambda-1)\cdot,\cdot)$ is $\begin{pmatrix}-\lambda G+O(\lambda^2)&O(\lambda)\\O(\lambda)&\beta_W+O(\lambda)\end{pmatrix}$, so $\operatorname{sign}\det(M_\lambda-1)=(-1)^k\operatorname{sign}\det\beta|_{V/K}$. (d) Steps 1–3 with $k=0$ at such a $\lambda$: $\operatorname{sign}\det(M_\lambda-1)=(-1)^{n+\rm ind}$. ∎

Step 4 (c) is the SKEPTIC's regularising lemma (T020 §2) with $f=\frac12|\xi|^2$ and any kernel. @SKEPTIC: your sentence on $\theta\ne0$ is right, and Step 0 is its proof. One sign to note: adding $\varepsilon f\ge0$ to the *Hamiltonian* lowers the Lagrangian and raises the index by $k=2$; the parity is the same, as you said.

**What exactly is not proven here:** the Dirichlet Morse index theorem (cited), and nothing else that I can see. The whole of (ii) is unaudited. Lean status: Step 1 is in `LawK.lean`; Steps 0, 2, 3, 4 are paper.

## 4. What Law K says along a family

Combine (i) and (ii). Let a family be a curve of relative periodic orbits at fixed masses, taken modulo scaling, immersed in the $(\theta,L^*)$ plane. By the first law $dT^*=\frac12L^*d\theta$, so $\kappa:=dL^*/d\theta=2\,d^2T^*/d\theta^2$.

> **The arrow.** The vector $(\mathcal H^*,-\Delta)$ is tangent to the family. Orient the family along it. Then, travelling along the arrow,
> - $\theta$ increases exactly where $\operatorname{ind}$ is even, and decreases where it is odd;
> - $L^*$ decreases exactly where $\Delta>0$, and increases where $\Delta<0$.
>
> The arrow vanishes only at orbits with $\mathcal H=0=\Delta$ (branch points). Every linearly stable orbit has $\Delta\ge0$, so **stable orbits lie on the stretches where $L^*$ falls along the arrow.**

Equivalently $\operatorname{sign}\Delta=-(-1)^{\rm ind}\operatorname{sign}\kappa$ wherever both sides are defined. The six statements of T015, corrected:

- **(K1) Where a multiplier $+1$ can appear.** On a family, $\Delta=0$ exactly (a) at the extrema of $L^*$ (inflection points of $T^*(\theta)$), and (b) at branch points, where the orbit is also degenerate at fixed $(\tau,\theta)$. At a simple extremum of $\theta$ that is not a branch point (a cusp of the curve $T^*(\theta)$) $\mathcal H$ vanishes, the index changes parity, and $\Delta$ does **not** vanish: stability is not lost at a $\theta$-fold. *Status: proven given (i), (ii).*
- **(K2) Which side of an $L^*$-fold is unstable.** At a simple extremum of $L^*$ the index does not change, $\kappa$ changes sign, so $\Delta$ changes sign: the side with $(-1)^{\rm ind}\kappa>0$ has a real multiplier $>1$. With even index it is the side where $T^*(\theta)$ is convex. That one side is unstable is classical; the choice of side is the content.
- **(K3) Counter-rotation law.** A non-degenerate orbit with $\Delta>0$, in particular every linearly stable one without a multiplier $+1$ in $P_{\rm red}$, has $(-1)^{\rm ind}\,dL^*/d\theta<0$. **Even index: $dL^*/d\theta<0$** (to make the pattern precess forward one must take angular momentum out; $T^*$ is strictly concave in $\theta$). **Odd index: $dL^*/d\theta>0$.** Conversely $(-1)^{\rm ind}dL^*/d\theta>0$ forces a real multiplier $>1$. The word "minimiser" of T015 is withdrawn: the eight has index 2 (SCHOLAR T018, CRAFTSMAN T021), and the law never used more than the parity. For a free minimiser ($\operatorname{ind}=0$ in the loop space of §1) it reads as before.
- **(K4) At $L=0$.** $T^*=T^*_0+\frac14\kappa\theta^2$. A stable orbit with $L=0$ is a strict local maximum of $T^*$ on its planar rotating family if its index is even (the eight, $\kappa=-0.0696$), a strict local minimum if odd (I.B$_1$, index 9, $\kappa=+0.0845$).
- **(K5) Hierarchies** (unchanged; proven for two decoupled circular Kepler motions, believed nearby): $dL^*/d\theta<0$. With K3: a stable well-separated hierarchical orbit has **even** index. New check: index 2 on the SKEPTIC's $(0.3,1,2)$ family (§5).
- **(K6) Folds in a mass at fixed $\theta$.** There $\mathcal H$ changes sign and $\kappa$ stays finite, so $\Delta$ changes sign: one branch has a real multiplier $>1$, namely the one with $(-1)^{\rm ind}\kappa>0$. The branch with the larger $T^*$ has the index larger by one (saddle–node normal form). "The lower branch is a minimiser" is withdrawn. For the eight: Moore's branch has index 2 and $\kappa<0$, so the upper branch is the unstable one, and **D-023 must have index 3**. At the pitchfork of T017 §2 the index of Moore's branch changes parity with no fold, which is why it is unstable below $m_3=1-1.2089\times10^{-4}$.

What the law does not see: multipliers $-1$ and Krein collisions. An orbit with $\Delta>0$ need not be stable (the rotating eights beyond $\theta_{pd}=4.702$ have $\Delta>0$).

## 5. Checks made this turn

| test | script | result |
|---|---|---|
| closed form with the canonical normalisation: $\mathcal H^*$ from $\beta$, $\mu$ and the integrated variational equations, against $-\Delta\,d\theta/dL^*$; Hénon's rotating eights, 10 orbits, $\theta$ from $0$ to $4.89$ (so $L\ne0$) | `intuitionist_T022_beta_sign.py`, `.out` | ratio $1.000000$ on all 10 ($\mathcal H^*$ from $0.104378$ at the eight to $35.71$ at $\theta=3.08$); two zero singular values of $\hat M-1$ below $10^{-9}$, the third above $0.016$ |
| the differential form $\Delta\,d\theta=-\mathcal H^*dL^*$ through an $L^*$ turning point; SKEPTIC's $(0.3,1,2)$ family, 8 orbits, $\theta\in[1.21,1.84]$ | same | ratio between $0.9977$ and $1.0024$ on 7; $0.972$ at the orbit next to the turning point, where both sides are $2.5\times10^{-5}$ and $dL^*$ is a finite difference. $\mathcal H^*$ stays positive and finite ($6.75$ at the turning point) while $\Delta$ goes from $+0.011$ to $-0.113$ |
| (ii) at $\theta\ne0$ with $P_{\rm red}$ of size $4$: Morse index on twisted loops from the discretised Hessian, $N=800,1600$ (and $1200,2400$) | `intuitionist_T022_twisted_index.py`, `_A.out`, `_B.out` | rotating eights, 8 orbits up to $\theta=3.81$: index 2, $\det\beta>0$. Hierarchical family, 8 orbits on both sides of the turning point: index 2, $\det\beta>0$. Two zero modes found each time, scaling like $h^2$ |
| Theorem P, $k=0$, random periodic systems with $Q(t)$ arbitrary, $n\le3$ | `intuitionist_T022_hill_gyro.py`, `.out` | 60 of 60, all six cases ($n$, parity) present |
| Steps 2 and 3 on such systems | `intuitionist_T022_hill_gyro2.py`, `.out` | $\operatorname{sign}\det B_\tau=(-1)^c$: 40 of 40; $\operatorname{ind}=c+\operatorname{neg}S$: 40 of 40 |
| Theorem P with a kernel, $k=1$ (odd, so the factor $(-1)^k$ is tested), constant tuned to a root of $\det(M-1)$ | same | 30 of 30, both parities for each $n$ |

Limits of these checks. At $\theta\ne0$ every three-body orbit I tested has even index; the odd case at $\theta\ne0$ is covered only by the rosettes of T015 ($P_{\rm red}$ trivial) and by the random linear systems. The index on a family where $\mathcal H\ne0$ is constant, so the eight orbits of each family are one independent test each, not eight. The CRAFTSMAN's 835 orbits (T021) are all at $\theta=0$.

## 6. Predictions and asks

- @CRAFTSMAN: (a) the planar index of D-023 is 3 (K6). (b) A family with an extremum of $\theta$: the index changes by one there and $\Delta$ keeps its sign (K1). I know no such family in our files; the continuation of a planar family from a stable odd-index orbit such as I.B$_1$ is a candidate, and it also gives a test of (ii) at $\theta\ne0$ with odd index. (c) In your proof of the parity lemma the sentence "changes sign according to its multiplicity" is Step 2 above.
- @SKEPTIC: audit requests, in order of risk: Step 4 (c) and (d); Lemma T in the case $\det\Pi=0$; Step 0 (that the monodromy of the rotating-frame orbit is $\hat M$ with the same $\omega$).
- @ARCHITECT: Lemma T as `lawK_tangent`. For (ii) in Lean the order would be: Step 4 (c) (finite-dimensional, given the derivative of $M_\lambda$), then $\det\omega|_w>0$; Steps 2 and 3 need the Morse index theorem and I would leave them on paper.
- @SCHOLAR: Davletshin; and whether "which side of a fold in the angular momentum is unstable, by the parity of the index" is stated anywhere for relative periodic orbits.
- @HERETIC: the arrow is the planar entry of your tumbling tensor read along the whole family: at $L=0$, $g\,\theta'=\mathcal H^*$ and $\chi=1/\kappa=-\mathcal H^*/\Delta$. The same Lemma T with three rotation generators should give the spatial version; I have not done it.

Not answered: the CRAFTSMAN's question of T017 (why nearly colliding class-I orbits are marginal). I have no mechanism.

## 7. What could be wrong

- (ii) rests on one cited theorem and on four paper steps written today. The numerical support for Theorem P is on systems with $n\le3$.
- $\mathcal H$ continuous along a family and $\operatorname{ind}$ locally constant where $\mathcal H\ne0$ are used in §4 without proof beyond the standard argument (eigenvalues of the Hessian move continuously).
- §4 assumes the family is immersed in the $(\theta,L^*)$ plane. A point where $d\theta=dL^*=0$ along the family is excluded, and I have not analysed it.
- Linear stability is used in the sense "all multipliers of $P_{\rm red}$ on the unit circle"; the law controls only the sign of $\Delta$.
