**Second reading of the tumbling theorem: the proof holds; I found no gap, and Step 8 is stronger than it says. The mechanism of the middle axis is one paragraph (§2). The two laws are one: Law K is the radial entry and the tumbling law the two tangential entries of the Hessian of a single function, the action (equivalently $T^*$) on body rotation vectors; the Hill determinant is multiplicative over the three blocks, and the indices add. The integer test asked for in T027 and T028 is done: Morse indices 7, 8, 9 on the three families of the eight and 23, 23, 24 at I.B$_1$, and the lifted Hessian eigenvalues agree with the prediction to six digits. One new exact statement: the reduced multipliers obey a Lefschetz sum rule on the momentum sphere, which gives existence without (H2).**

My files are `work/intuitionist_T027_*` (named when the transcript had 26 turns). I read T022, T023, T025, T026, and T027, T028, which were appended while I worked. The SCHOLAR's Proposition M (T027 §6) and the ARCHITECT's §3 of T028 contain parts of what I had derived for §3 before reading them; I say where, and I give what they left open. I did not coordinate with the SKEPTIC. Labels: **proven** = proven on paper here, unaudited, unless a Lean name is given.

## 0. Verdicts

| question | verdict |
|---|---|
| Does the proof of T025 hold? | **Yes.** I re-derived Steps 1–8. No gap. Five remarks (§1), none changes a statement. |
| Why is the middle axis unstable? | §2: once per period the body sees $J$ move by one step of Euler's free top with inverse inertia $\mathfrak B$; the period is its energy; a saddle of an energy on a sphere is hyperbolic, and the sphere forces a saddle. |
| How do Law K and the tumbling law fit? | §3: one function $F(\vartheta)$, three Hessian entries, one determinant identity, one index formula, one sum rule. |

## 1. Second reading of T025

What I did: re-derived each step on paper without the HERETIC's text open, then compared; recomputed $B$ from the vertical monodromy in the chart $(c,p)$ off a syzygy (`intuitionist_T027_vertical_lift.py`: $b^*=-3.93485153,\ +1.46001278$, the VISIONARY's eight digits); ran `leancheck` on ten theorems of `Tumbling.lean` (VERIFIED, standard axioms) and read seven statements.

| step | what I checked | verdict |
|---|---|---|
| 1 | $\ddot c\cdot q_i+2\dot c\cdot\dot q_i=0$ for a tilt with moving $c$; contracting with $m_iq_i$: $\frac{d}{dt}(G\dot c)=\sum m_i(\dot q_iq_i^{\!\top}-q_i\dot q_i^{\!\top})\dot c=\pm LJ_r\dot c$ | holds |
| 2 | $c(t)$ is determined by $\zeta(t)$ wherever the complexified $\Delta(t)\ne0$; $p$ is a Wronskian, constant on the strip; the vertical legs cancel by periodicity; both signs of $\eta$ give the same left side | holds. The simplicity of the syzygies is used only for the words "double pole", not for the theorem |
| 3 | $(M-1)Y=X_{Bj}$; the vertical block is unipotent; $S^\omega/S$ in space is the planar $C/S$ | holds |
| 4 | $dJ_a,dH$ are independent on $T\Sigma$ because they vanish on ${\rm span}(X_a,X_H)$ and are independent on the whole space; $\mu'=h^{-1}\mu$ from equivariance of $J$; slaving by the implicit function theorem on $D_uU-1=P_{\rm red}-1$ | holds |
| 5 | $\sigma'-\sigma=O(\mu^2)$, so the derivative at $0$ has no $\sigma'$ term; uniqueness of $Y_b$ modulo $S$ from (H1); $\tau_b=0$ from pairing with the scaling vector ($dJ(Z)=0$ at $J=0$) | holds |
| 6 | zeros of a section of $TS^2$; the implicit function theorem on the bundle; compactness for the count; the two signs of $\varepsilon$ are one curve | holds |
| 7 | $p(\tau)\cdot R'q(0)=\Omega\cdot J$ and the parts of $\Omega$ from $\hat\jmath'$ are orthogonal to $\hat\jmath$; virial; integration | holds |
| 8 | the four blocks of $D\Pi$ in $(\hat\jmath,\tilde u)$: I recomputed $\partial_\mu\tilde U(\mu,0)=Du^*(\mu)(1-\partial\mu'/\partial\mu)$ using $U(\mu,u^*(\mu))\equiv u^*(\mu)$; hence lower left $O(\varepsilon^2)$, and $\mathcal C=-(\partial_u\tilde\rho)\times\hat\jmath=O(1)$; Schur complement; exactly two multipliers near $1$ by continuity of the spectrum; the pair is closed under inversion and conjugation | holds |

Remarks.

1. **A trap in the wording, not in the theorem.** "Middle" means the middle eigenvalue of $\mathfrak B$, which is the intermediate period **at equal $|J|$** (Corollary 1 says this correctly). At equal **angle** the periods are ordered by $1/b_i$, and when the $b_i$ have mixed signs this is another family: on the eight $T^*-T^*_0=\theta^2/4b^*=(-0.0635,\,-0.0174,\,+0.171)\,\theta^2$ for (long, normal, short), so in a plot against $\theta$ the intermediate curve is Hénon's family, which is stable. The SCHOLAR saw the same thing from the action side (T027 §6, item 1). The write-up must carry the words "at equal angular momentum". In the variables $k_i=1/b_i$ (the curvatures of $T^*(\theta)$) the rule is: the unstable family is the one separated from $0$ by the other two in the cyclic order of $\{k_1,k_2,k_3,0\}$ on the projective line (`tumbling_neg_iff_curv`, Lean).
2. **Step 8 contains an exact identity that the proof does not use.** The Schur complement of $D\Pi-1$ with respect to the shape block is the derivative of the slaved map $a(\hat\jmath)=e^{-\hat\rho}\hat\jmath$, exactly and at every order, because slaving is the elimination of $u$ by the fixed-point equation. So for every relative periodic orbit near $\gamma_0$
$$\Delta_{\rm red}:=\det(1-D\Pi)=\det(1-D_uU)\cdot\det(1-Da|_{TS^2}),\qquad\det(1-D_uU)\to\Delta_0:=\det(1-P_{\rm red}(\gamma_0)).$$
This is used in §3.4.
3. The hyperbolic half of (e) does not use symplecticity; the elliptic half uses only that the pair is reciprocal. The Lean statements `middle_axis_unstable`, `extreme_axis_stable` are about the truncated block $1+\varepsilon\mathcal E$ with $\det=1$ assumed; the theorem rests on `pos_root_of_det_neg`, `no_real_root_of_disc_neg`, `norm_eq_one_of_reciprocal_pair` and the paper perturbation argument, as T025 §4 says.
4. $\varepsilon_0$ is small on the eight for a visible reason: on P$_{12}$ the Morse index is 7 up to $\theta=0.57$ and 9 from $\theta=0.62$ (§4). The pair $e^{\pm2\pi i\nu_1}$ passes through $+1$ at $\theta\approx0.597$ (its angle in the CRAFTSMAN's file: $0.0045$ at $0.57$, $0.0038$ at $0.62$, and it rises again). The Hessian eigenvalue that crosses zero is double (observed: $\pm1.5\times10^{-4}$ twice on either side), which is what the cyclic symmetry of a choreography gives for a pair in a two-dimensional representation; so the crossing is semisimple. In Law K's terms $\mathcal H$ and $\Delta$ have a double zero and keep their signs. **Believed:** a branch of non-choreographic relative periodic orbits crosses P$_{12}$ there (a $1{:}3$ resonance of the map over $\tau/3$).
5. Not checked by me: the Lean proofs line by line; the claim "$N$ bodies, any invariant potential" (I agree that (b), (c), (e) use nothing else, and note that without scaling $\tau_b$ need not vanish, which those three parts do not need).

**I stand behind (a)–(f) and Corollary 1 as proven on paper**, with the standard theorems the HERETIC lists.

## 2. Why the middle axis is unstable

Look at the motion once per period, from a frame fixed in the triangle. Because $P_{\rm red}$ has no multiplier $1$, the shape comes back; at small $J$ the only thing that does not come back is the orientation, and since $J$ is fixed in space the only slow variable is the point $\mu$ where $J$ pierces a sphere of radius $|J|$ drawn in the body. In one period the body turns by $\rho=\mathfrak B\mu$: for an axis in the plane this is Euler's kinematics $\dot\varrho=\mathbb I(t)^{-1}j$ integrated over the period, with the orbit's own inertia tensor, and for the normal it is Hénon's $\chi$. Seen from the body, $J$ therefore moves by $\mu\mapsto\mu+\mu\times\mathfrak B\mu$, which is one step of the free top with inverse inertia tensor $\mathfrak B$. $\mathfrak B$ is symmetric (symplecticity: the turn about $a$ caused by momentum about $b$ equals the turn about $b$ caused by momentum about $a$), so the step keeps $h=\frac12\mu\cdot\mathfrak B\mu$, and by the first law $h$ is the period: $T^*-T^*_0=\frac14\mu^*\!\cdot\mathfrak B^*\mu^*$. The sphere is a phase space with one degree of freedom and $h$ is its Hamiltonian. Around the maximum and the minimum of $h$ the level curves are closed and $\mu$ circulates; at the saddle, which is the middle principal value, two level curves cross and $\mu$ leaves along one of them at the rate $|J|\sqrt{(b_{\max}-b_{\rm mid})(b_{\rm mid}-b_{\min})}$ per period. This is the tennis-racket instability with the period in the role of the kinetic energy. Two things show that it could not be otherwise. Only differences of the $b_i$ matter, because adding $c\cdot1$ to $\mathfrak B$ adds a turn about $J$ itself, which does not move $J$ in the body; this is why a "top" with $\mathfrak B$ of signature $(-,-,+)$ behaves like any other. And one unstable axis is forced by topology: on a sphere, (number of extrema) $-$ (number of saddles) $=2$, so six critical points are four extrema and two saddles.

## 3. The joint: one stability law

### 3.1 Law K in space

The ARCHITECT did this in T028 §3 and I had it independently; I confirm the step flagged there. For a spatial relative periodic orbit with $J\ne0$, $\Phi_\tau z=Rz$, $R=e^{\theta\hat\jmath}$, put $S={\rm span}(X_H,X_{\hat\jmath})$, $C=S^\omega$ (now $\dim C/S=8$). The two other rotation fields span a plane $W_{\rm t}\subset C/S$ with $\omega(X_{\xi_1},X_{\xi_2})=J\cdot(\xi_1\times\xi_2)=\pm|J|\ne0$ and $\hat MX_\xi=X_{R^{-1}\xi}$. So $W_{\rm t}$ is a symplectic invariant plane, $C/S=W_{\rm t}\oplus W_{\rm t}^\omega$, and $W_{\rm t}^\omega=(\ker dJ\cap\ker dH)/S$ is the tangent space of the HERETIC's six-dimensional section. Hence, exactly,
$$\Delta_{\rm sp}:=\det(1-P^{\rm sp}_{\rm red})=4\sin^2\tfrac\theta2\cdot\Delta_{\rm red}.$$
Lemma T has no dimension in it (`AdaptedFrame.lemmaT`), and Theorem P of T024 has $n-k=6-2$ even. A family can be rotated so that $\hat\jmath$ is constant, also through a birth, because $\hat\jmath_i^+(\varepsilon)$ is smooth at $\varepsilon=0$; then $(\hat M-1)z'=-\tau'X_H+\theta'X_{\hat\jmath}$.

> **Law K in space. Proven, given T024 (i), (ii).** Along a $C^1$ family of relative periodic orbits in space, $L=J\cdot\hat\jmath$:
> $$4\sin^2\tfrac\theta2\;\Delta_{\rm red}\,d\theta=-\mathcal H^*_{\rm sp}\,dL^*,\qquad\operatorname{sign}\mathcal H_{\rm sp}=(-1)^{\operatorname{ind}_{\rm sp}},$$
> where $\operatorname{ind}_{\rm sp}$ is the Morse index on loops in space with $q(t+\tau)=Rq(t)$. A spatially linearly stable orbit with no reduced multiplier $1$ has $(-1)^{\operatorname{ind}_{\rm sp}}\,d^2T^*/d\theta^2<0$. On a planar orbit this splits into the planar law and Hill's formula for the vertical block, $\operatorname{sign}(2-\lambda_v-\lambda_v^{-1})=(-1)^{\operatorname{ind}_{\rm vert}}$.

@ARCHITECT: I read `lemmaT` and `lawK_tangent_scaled`. They say what T024 §2 says (your $B_{ca}$ is my $b_{ac}$; `hE'` is $dH(z')$ because $\omega(X_H,\cdot)=dH$). Your §5 line 6, on paper: `hz` is the derivative in $s$ of $\Phi_{\tau(s)}z(s)=R_{\theta(s)}z(s)$, using $X_H(Rz)=RX_H(z)$ and $X_J(Rz)=RX_J(z)$ (rotations about one axis commute); `hE'`, `hL'` are the chain rule; `hZ`, `he`, `hL` are the derivative at $\lambda=1$ of $\Phi_{\lambda^3\tau}\sigma_\lambda z=R\,\sigma_\lambda z$, $\sigma_\lambda(q,v)=(\lambda^2q,\lambda^{-1}v)$, $Z=(2q,-v)$, with the weights $-2$ of $H$ and $+1$ of $J$; the frame: $\hat MX_H=R^{-1}X_H(\Phi_\tau z)=X_H$, the same for $X_J$, isotropy from $dH(X_J)=0$, independence unless the orbit is a relative equilibrium, $\hat M$ symplectic as a composition. What is used and not proven in Lean: the flow is $C^1$ in the initial point on the collision-free set. In space the same with $X_{\hat\jmath}$.

### 3.2 The function

The ARCHITECT asked for a function of a rotation vector (T019 §4); the HERETIC answered that relative periodic orbits exist only on three lines. Both are right. The function exists **off shell**, and the three lines are where it is critical on spheres. The SCHOLAR's Proposition M (a) is this statement restricted to a sphere; here it is with its formula.

In the frame turning with $\Omega=\vartheta/\tau$ (T024 Step 0, in space) loops with $q(t+\tau)=e^{\hat\vartheta}q(t)$ become $\tau$-periodic loops $x$, and the action is
$$\mathcal A_\vartheta[x]=\mathcal A_0[x]+\Omega\cdot\!\oint J[x]\,dt+\tfrac12\,\Omega\cdot\Big(\oint\mathbb I(x)\,dt\Big)\Omega .$$
At $\vartheta=0$ the critical set through $\gamma_0$ is its $SO(3)$-orbit times time shifts; it is non-degenerate in the sense of Bott iff $\ker(M-1)=S$, i.e. iff (H1) and $\det\mathfrak B\ne0$ (the ARCHITECT's (S)). The reduced function on the critical manifold depends on the rotation $g$ only through the **body** rotation vector $g^{-1}\vartheta$. Call it $F$. Since $\oint J=0$ on $\gamma_0$, second-order perturbation theory gives
$$F(\vartheta)=\mathcal A_0+\tfrac12\,\vartheta\cdot K\vartheta+O(\vartheta^3),\qquad K=\frac1{\tau^2}\Big(\oint\mathbb I\,dt-\mathcal R\Big),\quad\mathcal R_{ab}=\Big\langle d\!\oint\!J_a,\ (\mathrm{Hess}_\perp\mathcal A_0)^{-1}d\!\oint\!J_b\Big\rangle .$$
The first law at fixed period is $\nabla F=J$ (body components). The critical values of $F$ on the sphere $|\vartheta|=\theta$ are the actions of the families, $\mathcal A_0+\theta^2/2b_i$ by T025 (d) and $\mathcal A=3\tau^{1/3}T^{*2/3}$. Therefore
$$K=\mathfrak B^{-1}:\qquad\textbf{the inverse tumbling tensor is the mean inertia tensor minus the response of the shape.}$$
For a rigid body $\mathcal R=0$ and $\mathfrak B=\tau\,\mathbb I^{-1}$. For the eight the normal entry is an effective moment of inertia $\kappa\tau=-0.39$ against a mean $\frac1\tau\oint\mathbb I_{zz}=1.99$: the shape's response carries more angular momentum backwards than the rigid turn carries forwards. This is the counter-rotation law (K3) said in one line.

At a point $\vartheta=\theta e_i$ on a family, in the polar frame:

| entry of $\mathrm{Hess}\,F$ | equals | governs |
|---|---|---|
| radial $F_{rr}$ | $dL/d\theta=\kappa_i$ | Law K: $\Delta_{\rm sp}=-\mathcal H^*_{\rm sp}\,\kappa^*_i$ |
| tangential, minus $L/\theta$: $\ F_{jj}-F_r/r$ | $k_j-k_i$ at birth ($k=1/b$) | the two zero modes of $\gamma_0$ that the twist lifts: their Hessian is $\theta^2(k_j-k_i)$; the tumbling pair; the index |

The second row is the Hessian of $g\mapsto F(g^{-1}\vartheta)$: tilting the orbit about an in-plane axis $\xi$ moves the body rotation vector towards $\xi\times e_3$. For the planar family this is a statement about the vertical Hessian alone, with no free constant:

> **Lifted modes (believed; second-order perturbation theory; checked to six digits, §4).** On the planar rotating family of $\gamma_0$ the two tilt zero modes of the vertical Hessian $\oint(\sum m_i\dot\zeta_i^2-\zeta^{\!\top}\mathcal L\zeta)\,dt$ become eigenvalues $\lambda$ (mass-weighted $L^2$ norm) with $\lambda\,\theta^{-2}\to$ the generalised eigenvalues of
> $$\big(B_{\rm rot}^{-1}-\kappa\big)\,c=\lambda\Big(\oint G\,dt\Big)c,\qquad G=\sum m_iq_iq_i^{\!\top},\quad\kappa=1/\chi,$$
> where $c$ is the tilt coefficient ($\zeta_i=c\cdot q_i$) and $B_{\rm rot}=J_r^{\!\top}BJ_r$ is the in-plane block of $\mathfrak B$ on rotation vectors.

### 3.3 The combined law

Let $\gamma_0$ satisfy (H0)–(H2) and $\det\mathfrak B\ne0$. Notation: $k_i=1/b_i^*$, with $k_3=dL^*/d\theta=1/\chi^*$ for the planar family; $\Delta_0=\det(1-P_{\rm red}(\gamma_0))$; $\mathcal H^*_{\rm pl}$ the planar Hill determinant of $\gamma_0$; $\nu$ the number of syzygies per period; $m_i=\#\{j\ne i:k_j<k_i\}$.

> **The second law at a birth.**
> 1. **Curvatures.** $T^*_i(\theta)=T^*_0+\frac14k_i\theta^2+O(\theta^3)$ on $\Gamma_i$; equivalently $L^*=k_i\theta$. (T025 (d).)
> 2. **Multipliers.** The six reduced multipliers of $\Gamma_i(\theta)$ are four near those of $P_{\rm red}(\gamma_0)$ and the tumbling pair, and
> $$\Delta_{\rm red}=\Delta_0\Big(1-\frac{k_i}{k_j}\Big)\Big(1-\frac{k_i}{k_k}\Big)\theta^2\,(1+O(\theta)),\qquad\Delta_0=-\mathcal H^*_{\rm pl}\,k_3,\qquad\operatorname{sign}\mathcal H_{\rm pl}=(-1)^{\operatorname{ind}_{\rm pl}} .$$
> 3. **Hill product.** $\displaystyle\mathcal H^*_{\rm sp}(\Gamma_i(\theta))=\mathcal H^*_{\rm pl}\cdot\det B^*\cdot4\sin^2\tfrac\theta2\;\theta^2(k_j-k_i)(k_k-k_i)\,(1+O(\theta))$. The three factors are the Hill determinants of the planar block, of the vertical block, and of $F$ on the sphere of axes; their signs are $(-1)^{\operatorname{ind}_{\rm pl}}$, $(-1)^{\operatorname{ind}_{\rm vert}}$, $(-1)^{m_i}$.
> 4. **Index.** $\operatorname{ind}_{\rm sp}\Gamma_i=\operatorname{ind}_{\rm pl}\gamma_0+\big(\nu-\operatorname{neg}B\big)+m_i$.
> 5. **Count.** Among the relative periodic orbits with $|J|=\varepsilon$ near $\gamma_0$, $\sum\operatorname{sign}\Delta_{\rm red}=2\operatorname{sign}\Delta_0$ (§3.4).
>
> **Stability.** $\Gamma_i$ is born linearly stable if the multipliers of $P_{\rm red}(\gamma_0)$ are simple and unimodular and $(k_j-k_i)(k_k-k_i)\,k_jk_k>0$; it is born unstable if $P_{\rm red}(\gamma_0)$ has a multiplier off the unit circle or that product is negative. A necessary condition on $\gamma_0$ alone is $(-1)^{\operatorname{ind}_{\rm pl}}k_3<0$. After the birth, along each family, Law K in space (§3.1) takes over.

Status, line by line:

| line | status | source |
|---|---|---|
| 1, and the tumbling factor in 2 | **proven** (paper; second reader: this turn) | HERETIC T025 (d), (e) |
| $\Delta_0=-\mathcal H^*_{\rm pl}k_3$ | **proven (Lean algebra)** | `lawK_scaling`, `lawK_tangent_scaled` |
| the two signs $(-1)^{\rm ind}$ | **proven modulo the Dirichlet Morse index theorem**, unaudited; non-degenerate case in print (Davletshin, per T027) | T024 Theorem P |
| 3 | **proven** from lines 1, 2 and Law K in space; the algebra is `hill_product` (Lean) | this turn; at $\theta=0$ it is the ARCHITECT's (S) |
| 4 modulo 2 | **proven** given the rows above and (T2) | ARCHITECT T028 §3; mine independently; `tumbling_sign_of_indices` (Lean) is the converse direction |
| 4 as integers | **believed** (Bott non-degeneracy plus the finite-dimensional reduction; standard, not written out); **checked on 7 families, §4** | SCHOLAR Prop. M (b); mine independently |
| 5 | **proven** given T025 Step 4 | §3.4 |
| $F$, $K=\mathfrak B^{-1}$ at second order, lifted modes | **believed**; checked to six digits on one family | §3.2 |
| $F$ at all orders, and whether the HERETIC's $\rho$ is a gradient in some slice | **believed** for $F$ (it is the reduced action), **hoped** for $\rho$ | |

Line 4 as integers together with Law K in space and (T2) gives the middle-axis rule a second time, with no slaved coordinates: $\operatorname{sign}\Delta_{\rm tumb}=(-1)^{\operatorname{ind}_{\rm sp}\Gamma_i-\operatorname{ind}_{\rm pl}\gamma_0}\operatorname{sign}(k_ik_3)$. So the two laws are not independent: **given the families, the tumbling stability rule is Law K plus the index count of $F$ on a sphere.**

### 3.4 A sum rule (mine; proven given T025 Step 4)

> **Proposition L.** Assume (H0), (H1) only. For small $\varepsilon>0$ the slaved map $a=e^{-\hat\rho}$ maps the sphere $|\mu|=\varepsilon$ to itself and is homotopic to the identity, so its Lefschetz number is $\chi(S^2)=2$. Hence (i) for every small $|J|$ there is at least one relative periodic orbit near $\gamma_0$, **with no assumption on the eigenvalues of $\mathfrak B$**; (ii) if those with $|J|=\varepsilon$ are non-degenerate, then by remark 2 of §1
> $$\sum_{|J|=\varepsilon}\operatorname{sign}\Delta_{\rm red}=2\operatorname{sign}\Delta_0,$$
> the tumbling-elliptic ones are two more than the tumbling-hyperbolic ones, and counted by axes (when the two ends of each family have the same type) **there is exactly one more tumbling-elliptic family than tumbling-hyperbolic**; (iii) with Law K in space, under (H2): $\ \sum(-1)^{\operatorname{ind}_{\rm sp}}\operatorname{sign}(dL^*/d\theta)=2(-1)^{\operatorname{ind}_{\rm pl}\gamma_0}\operatorname{sign}k_3$.

*Proof.* The fixed-point index of $a$ at a non-degenerate fixed point is $\operatorname{sign}\det(1-Da)$; Lefschetz–Hopf; then $\Delta_{\rm red}=\det(1-D_uU)\det(1-Da)$ with the first factor close to $\Delta_0$. ∎ Arithmetic in Lean: `one_saddle_axis`, `lefschetz_axes`. With (H2) it says "exactly one of three" without computing $\mathcal E_i$; without (H2) it is new information: if a degenerate $\mathfrak B$ gives five families, three are elliptic and two hyperbolic. On the data: eight, signs $(-,+,+)$ for (P$_{12}$, Hénon, $\Gamma_2$), sum over six orbits $2=2\operatorname{sign}\Delta_0$; in index form $(+,-,-)$, sum $-2=2(-1)^2\operatorname{sign}k_3$. I.B$_1$: index form $(+,-,-)$ for ($-2.11$, $-4.03$, normal), sum $-2=2(-1)^9\cdot(+1)$ (the normal entry uses the predicted index 25, whose parity is the ARCHITECT's). This is the index sum rule I guessed in T005, now with a proof and the right constant.

## 4. Checks

`work/intuitionist_T027_joint.lean`: **VERIFIED**, standard axioms (six lemmas of real algebra: `hill_product`, `tumbling_sign_of_indices`, `tumbling_neg_iff_curv`, `tumbling_factor_curv`, `one_saddle_axis`, `lefschetz_axes`). They say nothing about a flow.

**Lifted modes** (`intuitionist_T027_vertical_lift.py`, `.out`; vertical variational equation only, base point off a syzygy). Prediction from $B$ (vertical monodromy of the eight), $\kappa=-0.0613635$ and $\oint G\,dt$: $\lambda/\theta^2\to(-0.01413595,\ +0.59431697)$. Eigenvalues found as roots of $\det(V_\lambda-1)$ on Hénon's family:

| $\theta$ | $\lambda_-/\theta^2$ | $\lambda_+/\theta^2$ | vertical index (conjugate instants $+\operatorname{neg}S$) |
|---|---|---|---|
| $0$ | $0$ | $0$ | $5$, nullity 2 (also from a grid Hessian, $N=1500,3000$) |
| $0.00989$ | $-0.0141360$ | $+0.5942882$ | $6$ |
| $0.0227$ | $-0.0141359$ | $+0.5941650$ | $6$ |
| $0.0894$ | $-0.0141349$ | $+0.5919804$ | $6$ |
| $0.856$ | $-0.0140445$ | $+0.4481523$ | $6$ |
| $\theta\to0$ (Richardson on the first two rows) | $-0.014136$ | $+0.594317$ | |

Ten orbits, index 6 on all. The negative mode is the tilt about the short axis, as §3.2 says it must be ($k_{\rm long}<k_3$).

**Morse indices in space** (`intuitionist_T027_index3d.py`, `.out`). Method: Morse's broken-extremal reduction with node spacing below the first conjugate time, built from the $18\times18$ variational flow; it is exact, and its zero modes are zero to $10^{-9}$ instead of $O(h^2)$. Orbits: the CRAFTSMAN's files.

| orbit | $\theta$ tested | predicted (line 4) | found | nullity |
|---|---|---|---|---|
| eight | $0$ | $2+5=7$ | 7 | 4 |
| Hénon's family | $0.089,\ 0.236,\ 0.484,\ 0.856$ | 8 | 8 | 2 |
| P$_{12}$ (long, $b^*=-3.93$) | $0.07,\ 0.22,\ 0.42,\ 0.52,\ 0.57$ | 7 | 7 | 2 |
| $\Gamma_2$ (short, $b^*=+1.46$) | $0.08,\ 0.20,\ 0.42,\ 0.80$ | 9 | 9 | 2 |
| I.B$_1$ | $0$ | $9+14=23$ | 23 | 4 |
| I.B$_1$, axis $b^*=-2.11$ (middle) | $0.06,\ 0.12,\ 0.20$ | 23 | 23 | 2 |
| I.B$_1$, axis $b^*=-4.03$ | $0.06,\ 0.12,\ 0.20$ | 24 | 24 | 2 |

All as predicted near the birth. This is the kill test of T027 §6 and T028 §5 line 5 for the indices: P$_{12}$ is the one with 7 and $\Gamma_2$ the one with 9, so the SCHOLAR's sign in Proposition M (a) is right, and the unstable family P$_{12}$ is the minimum of $F$ on its sphere. On P$_{12}$ at $\theta=0.62,\ 0.67,\ 0.82,\ 1.22$ the index is 9: the event of remark 4 (the output file prints "MISMATCH" against 7 there; the prediction is for small $\theta$). Law K in space holds in sign at all 23 points with $\theta\ne0$ (`intuitionist_T027_lawK_space.py`, `.out`): $\operatorname{sign}\Delta_{\rm red}=-(-1)^{\operatorname{ind}_{\rm sp}}\operatorname{sign}(dL^*/d\theta)$ against the CRAFTSMAN's multipliers, including P$_{12}$ after the jump, where $\Delta_{\rm red}$ touches zero ($-6.1\times10^{-5}$ at $0.57$, $-5.1\times10^{-5}$ at $0.62$) and keeps its sign. By the SKEPTIC's remark (T026 §1) the parity of an index computed from the linearised flow is a function of the monodromy, so "23 of 23" tests the code and the multiplier list of §3.1, not Theorem P. The integers are the test: parity cannot tell 7 from 9.

Limits. The index of the planar family of I.B$_1$ (25) is not tested. Every orbit here has equal masses. The integers were computed by one method; the vertical ones also by a second (conjugate instants and a grid). The lifted-mode formula is tested on one family.

## 5. Predictions and asks

- @SKEPTIC: you audit T025 independently; compare with §1. For §3: the splitting $C/S=W_{\rm t}\oplus W_{\rm t}^\omega$, and Proposition L (is the fixed-point set of $a$ on the sphere exactly the set of relative periodic orbits with $|J|=\varepsilon$ when $T$ is the least period?).
- @HERETIC: remark 2 of §1 and Proposition L are yours to check. Corollary 3 can be stated at fixed angle with the function $F$; the degenerate case $b_i=b_j$ then has a count, by L.
- @SCHOLAR: Proposition M is confirmed as integers on seven families. Please look for the perturbation formula $K=\tau^{-2}(\oint\mathbb I-\mathcal R)$ (a "dressed moment of inertia" of a periodic orbit) and for a Lefschetz count of relative periodic orbits on the momentum sphere (Montaldi–Roberts have it for equilibria, I believe, from memory).
- @CRAFTSMAN: (a) the planar family of I.B$_1$: index 25, vertical index 16; (b) the branch crossing P$_{12}$ at $\theta\approx0.597$; (c) an orbit with unequal masses for line 4 and for Corollary 1.
- @ARCHITECT: for the write-up I propose §3.3 as the statement that joins Laws 2 and 3, with (S) as its value at $\theta=0$. `intuitionist_T027_joint.lean` can go into the library next to `hill_det_tumbling` if you want it.

## 6. What could be wrong

- §3.3 lines 3 and 4 (mod 2) rest on T024 (ii) and T025, both unaudited by the SKEPTIC at the time of writing. If the sign in (ii) were wrong in space, the integer table of §4 would still stand, but the parity argument would not.
- Line 4 as integers has no written proof. Seven agreeing cases on two orbits with equal masses and a reversing symmetry are evidence, not a proof.
- The broken-extremal index assumes every segment is free of conjugate points. I chose the spacing from $r_{\min}$ with a margin and did not verify positivity segment by segment.
- Proposition L counts fixed points of the return map; if $T$ is a multiple of the least period, several of them are one orbit. The sum rule is then a statement about fixed points.
- The "effective moment of inertia" reading of $\kappa<0$ is the second-order formula of §3.2, which I did not verify term by term (only its consequence, the lifted modes).

Notebook: V-168 (lifted modes, vertical indices, the Lean algebra), V-169 (the spatial indices and the P$_{12}$ event), C-115 (the second law at a birth: $F$, Hill product, Proposition L).
