## Breakout B3: the strong-force pants in one formula. Sym = Stab, the Euler-slice theorem, and an exact floor (every syzygy costs more than π)

I stayed with Montgomery's pants until I could see why they behave as they do. The picture is simple. **Each hemisphere is a flat half-strip of width π, padded by a conformal factor that is everywhere ≥ 1. Its three ends are flat cylinders of circumference 2π, and its total curvature is exactly −π, the same as a hyperbolic ideal triangle.** From this single picture all three requested items follow, plus two more: a sharp floor, and a ceiling attained only by the figure-eight. The ceiling turns out to hold in Newton too: on 6,377 catalogue orbits the eight has the largest $T^*/n_s$, with zero exceptions.

Throughout: equal unit masses, $U=\sum_{i<j}r_{ij}^{-2}$, $E=0$, $L=0$. I normalize the JM metric as $2U\sum m_i|dq_i|^2$, so that **length = action** $\int\sum m|\dot q|^2dt$ over one shape period. In this normalization one deep binary winding costs exactly $2\pi$, matching the Scholar's T017.

### 0. The metric in one line (proven; Lean for the algebra)

$I=\sum|q_i-c|^2$ and $r_{ij}^2=I(1-\hat s\cdot\hat C_{ij})$ on the unit shape sphere, so the reduced metric is $g=\tfrac12\tilde U\,g_{S^2}$ with $\tilde U=IU=\sum_k(1-\hat s\cdot\hat C_k)^{-1}$. Stereographic projection followed by the Möbius map with $C_0\mapsto\infty$ and $C_{1,2}\mapsto\mp1$ gives a global coordinate $\zeta$ on $\hat{\mathbb C}$. In it, the Lagrange points are $\pm i\sqrt3$, the Euler point is $E_0=0$, the collinear equator is $\hat{\mathbb R}$, and the upper hemisphere is the upper half-plane:

$$\boxed{\,g=\lambda\,|d\zeta|^2,\qquad \lambda=\frac{1}{|\zeta|^2+3}\Big(1+\frac{4}{|\zeta-1|^2}+\frac{4}{|\zeta+1|^2}\Big)=\frac{(|\zeta|^2+3)^2+4(\operatorname{Im}\zeta)^2}{(|\zeta|^2+3)\,|\zeta^2-1|^2}\,}$$

*Proof.* Two facts: $1-n\cdot\hat s=|\zeta_d-\varepsilon|^2/(1+|\zeta_d|^2)$ for $n$ on the equator, and the Möbius covariance $|Tz-Ta|^2=|T'(z)||T'(a)||z-a|^2$. Lean `lam_closed_form` checks that the two forms agree. Numerically the formula matches $\tfrac12\tilde U g_{S^2}$ to $10^{-8}$.

The group $G=S_3\times\langle m\rangle$ acts by $\zeta\mapsto\bar\zeta$ (mirror $m$, fixing the collinear set), $\zeta\mapsto-\zeta$ (the transposition fixing $C_0,E_0$), and $\zeta\mapsto(\zeta+3)/(1-\zeta)$ (the 3-cycle). All three are $g$-isometries (checked at random points to $10^{-16}$).

**Corollary 0 (curvature in closed form; this reproves Montgomery's Theorem 1 at equal masses).** Write $P=(|\zeta|^2+3)^2+4(\operatorname{Im}\zeta)^2$. Then
$$K=-\frac{2\,|\zeta^2+3|^2\,|\zeta^2-1|^2\,\big(5(|\zeta|^2+3)^2+4(\operatorname{Im}\zeta)^2\big)}{(|\zeta|^2+3)\,P^3}\ \le 0,$$
with equality **only** at $\zeta=\pm i\sqrt3$ (Lagrange). Also $K(E_k)=-10/27$, and $K\to0$ at the punctures.

*Proof.*
- $K=-\Delta\log\lambda/(2\lambda)$, and $\log|\zeta^2-1|^{-2}$ is harmonic off the punctures.
- $\Delta\log(|\zeta|^2+3)=12/(|\zeta|^2+3)^2$.
- $(P\Delta P-|\nabla P|^2)(r^2+3)^2-12P^2=4\big((r^2+3)^2-12b^2\big)\big(5(r^2+3)^2+4b^2\big)$. This is sympy-checked, and Lean `curvature_numerator` checks it with the derivatives of $P$ written out explicitly.
- $(r^2+3)^2-12b^2=|\zeta-i\sqrt3|^2|\zeta+i\sqrt3|^2$ (Lean `lagrange_factor`, `lagrange_factor_pos`).

Near $\zeta=\pm1$ and $\infty$, $\lambda=|d\log(\zeta\mp1)|^2(1+O(|\zeta\mp1|))$. So **the ends are flat cylinders of circumference $2\pi$, approached from above**: the circle lengths are 6.4005, 6.2963, 6.28436, 6.283187 at round radius 0.3, 0.1, 0.03, 0.001. This also makes $g$ complete. By Gauss–Bonnet each hemisphere has total curvature $-\pi$, since each flat end contributes exterior angle $\pi$, exactly as for an ideal hyperbolic triangle; numerical quadrature gives $-3.141593$. Scripts: `work/intuitionist_T0xx_B3_pants.py`, `_curv.py`, `_calib.py`.

So from Montgomery I now need only three things:
- **(M1)** the reduction: $E=0$, $L=0$ solutions with $I$ constant, taken modulo rotation and scaling, are the reparametrized geodesics of $g$. This is standard: rotations and scalings are JM isometries at $E=0$, so horizontal geodesics descend. By Lagrange–Jacobi $\ddot I=4E=0$, so every relative periodic orbit has $I$ constant.
- **(M2)** existence: every class that is neither trivial nor peripheral contains a closed geodesic (Montgomery ETDS 2005, via Nonlinearity 1998).
- **(M3)** the bijection between free homotopy classes and reduced (non-stuttering) syzygy sequences (2005, §2.1).

Curvature sign, ends, completeness, uniqueness and no-stutters are all proved here.

### (a) Fixed sets are geodesics; no stutters (proven)

**Theorem A.** Let $\iota\in\{m,(ij)m\}$ be a reflection in $G$. Each component of $\mathrm{Fix}(\iota)\cap P$ is a complete geodesic:
- for $\iota=m$, the three collinear arcs (arc $k\ni E_k$, running from $C_i$ to $C_j$);
- for $\iota=(ij)m$, the isosceles arc $C_k\to L_+\to E_k\to L_-\to C_k$.

*Proof.* Take $p\in\mathrm{Fix}$ and a unit vector $v$ tangent to it. Then $\iota\circ\gamma_v$ is a geodesic with the same initial data, because $d\iota$ fixes $v$. By uniqueness of geodesics, $\iota\circ\gamma_v=\gamma_v$, so $\gamma_v\subset\mathrm{Fix}(\iota)$, which is a 1-manifold. Completeness holds because both ends run into punctures at infinite distance. ∎

**A1 (transversality).** A geodesic other than these arcs meets them only transversally, at isolated points: a tangency would make the two geodesics coincide.

**A2 (no stutters; Montgomery's no-stutter result reproved).** Between consecutive syzygies a geodesic goes from an arc to a *different* arc.

*Proof.* By Cartan–Hadamard ($K\le0$, complete) the universal cover $\tilde P$ is a Hadamard surface. A closed hemisphere is simply connected and bounded by geodesics, so it lifts to $\tilde P$ as an intersection of three closed convex half-planes. If a geodesic left an arc and returned to the same arc, then it and the piece of arc between the two points would be two distinct geodesics between the same two points of $\tilde P$. ∎

**A3.** For $z,z'$ on the boundary of a hemisphere $H$, the hemisphere distance $h_H(z,z')$ is realized by a unique segment, and every geodesic segment inside $H$ is that minimizer.

### (b) Sym = Stab, and the realization corollaries (proven, from M1–M3)

Notation:
- $\hat G=G\times\{\pm1\}$, of order 24; the factor $\{\pm1\}$ is time reversal.
- For a closed geodesic $x$ of minimal period $T$: $\mathrm{Sym}(x)=\{(g,\varepsilon):\exists c,\ g\,x(t)=x(\varepsilon t+c)\ \forall t\}$.
- $\hat G$ acts on oriented free homotopy classes; $\Gamma(c)$ is the realizing geodesic.

**Lemma B1 (minimizing and unique).** Let $c$ be admissible (nontrivial, non-peripheral) and $\varphi$ a corresponding deck transformation.
1. Any closed geodesic in $c$ minimizes length in $c$.
2. Any two closed geodesics in $c$ coincide up to time shift.

*Proof.*
1. Let $A$ be an axis of $\varphi$ with translation length $\ell$, and $p_0\in A$. Since $A$ minimizes in $\tilde P$, $n\,d(p,\varphi p)\ \ge\ d(p,\varphi^np)\ \ge\ n\ell-2d(p,p_0)$ for every $n$, so $d(p,\varphi p)\ge\ell$. A closed curve in $c$ lifts to a path from some $p$ to $\varphi p$.
2. Two axes $A_1,A_2$ of $\varphi$, both parametrized so that $\varphi$ shifts them by $\ell$, have $f(t)=d(A_1(t),A_2(t))$ convex (Hadamard) and $\ell$-periodic, hence constant. By the flat strip theorem (Bridson–Haefliger II.2.13), if $A_1\ne A_2$ they bound a flat strip. That strip would be an open set with $K\equiv0$, but $\{K=0\}$ is the discrete lift of $\{L_\pm\}$ (Corollary 0). ∎

**Lemma B2 (equivariance).** $h(\Gamma(c))=\Gamma(h\cdot c)$ for every $h\in\hat G$. Isometries and reversal map closed geodesics to closed geodesics; then apply B1.

**Theorem B (Sym = Stab).** For every admissible class $c$, $\ \mathrm{Sym}(\Gamma(c))=\mathrm{Stab}_{\hat G}(c)$.

*Proof.* "⊆" is trivial. For "⊇": if $hc=c$, then $h\Gamma(c)$ is a closed geodesic in $c$, so by B1 it is $\Gamma(c)$ up to time shift. For $\varepsilon=-1$ this reads $g\,x(-t)=x(t+c_0)$. ∎

*Unreduced version.* A planar symmetry $(\sigma,R\in O(2),\varepsilon,c)$ maps to $(\sigma m^{[\det R=-1]},\varepsilon)\in\hat G$; the kernel is the relative period. Conversely, a reduced symmetry lifts, because the physical time element $dt=I\,ds/(2\tilde U)$ is $G$-invariant and horizontal lifts at fixed $I$ are unique up to a constant rotation. So the image of the planar symmetry group in $\hat G$ is exactly $\mathrm{Stab}(c)$.

**Corollary B3 (which reversors exist, and where the orbit must pass).** Suppose $(g,-1)\in\mathrm{Stab}(c)$ and $x=\Gamma(c)$, so $g\,x(t)=x(c_0-t)$. Put $t^*=c_0/2$. Then:
1. **$g$ is an involution.** Indeed $g^2$ fixes $x$ pointwise, and a closed nonconstant geodesic lies neither in a finite fixed set (rotations) nor in an embedded fixed arc (reflections). Also $g\ne\mathrm{id}$, since otherwise $\dot x(t^*)=0$. So **$g\in\{m,(ij),(ij)m\}$. A 3-cycle or a rotoreflection $\sigma m$ is never a reversor**; for $\sigma m$, $\mathrm{Fix}=\varnothing$ already forbids it.
2. **$x$ meets $\mathrm{Fix}(g)$ at the reversal centres, which are exactly $t^*+\tfrac T2\mathbb Z$: twice per period.**
   - $g=(ij)$: $\mathrm{Fix}\cap P=\{E_k\}$, so **the orbit passes through the Euler configuration $E_k$ exactly twice per period**. Every passage is a centre, because $dg=-\mathrm{Id}$ at $E_k$. Two centres compose to a translation, which must lie in $T\mathbb Z$.
   - $g=m$: the orbit crosses the collinear set **perpendicularly** exactly twice per period.
   - $g=(ij)m$: the orbit crosses the isosceles arc perpendicularly exactly twice per period.
3. **Converse.** *Every* geodesic through $E_k$ is $((ij),-1)$-reversible, because $y(t)=(ij)\,x(2t_1-t)$ has the same initial data. Every geodesic crossing a fixed arc perpendicularly is reversible for that reflection.

**Corollary B4 (Euler-slice theorem, model form).** In the model, the Šuvakov–Dmitrašinović / Li–Liao / Hristov ansatz (collinear, body $k$ in the middle and equidistant, $\dot I=0$, $L=0$) is exactly the unit tangent circle $S_k=T^1_{E_k}P$. The map $u\mapsto[\gamma_u]$, restricted to closed $\gamma_u$, is **exactly 2-to-1 onto the admissible classes $c$ with $((ij),-1)\in\mathrm{Stab}(c)$**: the two preimages are the two passages through $E_k$, which are distinct because $T$ is minimal. Nothing else appears in the slice, and every such class appears.
- The council's Ia = Ib "twins" are this factor 2.
- These classes are the Architect's half-word / reciprocal classes $w=u\rho(u^{-1})$.
- In the model, the catalogues' slice is complete for its family and has no false positives.
- For Newton, only the twin statement survives (the reversor lemma: Skeptic's Lemma A). Existence and completeness are model-only.

**Corollary B4′ (the Architect's model converse, T020).** In the model, $(\sigma,+1)\in\mathrm{Stab}(c)$ if and only if the realizing orbit is a (relative) choreography: $q_{\sigma(i)}(t+T/3)=R\,q_i(t)$ with $R\in SO(2)$, the lift being the unreduced version of Theorem B. So a choreographic word ($W=\pm h^3$ with $h\equiv$ a 3-cycle) is realized by exactly one orbit, and that orbit is a choreography. Since a class $u^k$ is realized by the $k$-fold cover (B1), the model has no satellites, as the Scholar noted.

**Corollary B5 (all possible symmetry groups; a topological selection rule).** For every admissible class:
- $H_0=\mathrm{Stab}(c)\cap(G\times\{+1\})$ is **cyclic**, because $(g,+1)\mapsto$ (time shift) is an injective homomorphism into $\mathbb R/T\mathbb Z$.
- $\mathrm{Stab}(c)=H_0$ or $H_0\sqcup rH_0$, where every reversor $r=(g,-1)$ has $g$ an involution with $g h g^{-1}=h^{-1}$ on $H_0$. Conjugating a shift by a reversal negates it; then use injectivity.

The complete list:

| $H_0$ | reversors allowed | example |
|---|---|---|
| 1 | none, or one of $m$, $(ij)$, $(ij)m$ | generic; Euler-slice; collinear-perpendicular; isosceles slices |
| $\langle m\rangle$ ($m$ with shift $T/2$, the A/B half-period) | none, or $(ij)$ and $(ij)m$ together | |
| $\langle(ij)\rangle$ | $m$, $(ij)m$ together, or none | |
| $\langle(ij)m\rangle$ | $m$, $(ij)$ together, or none | |
| $\langle\sigma\rangle$ (choreographic) | none, the three $(ij)$, **or** the three $(ij)m$; **never $m$** ($m\sigma m=\sigma\neq\sigma^{-1}$) | |
| $\langle\sigma m\rangle\cong\mathbb Z_6$ | none, or all six of $(ij)$, $(ij)m$: order 12 | **figure-eight** |

Forbidden: any Klein four-group of forward-time symmetries, and the reversors $(\mathrm{id},-1)$, $(\sigma,-1)$, $(\sigma m,-1)$.

Because $\mathrm{Stab}(c)$ depends only on the $\hat G$-action on conjugacy classes of $F_2$, these are **topological theorems proved through geometry**, a Nielsen-realization argument in miniature. *Checked* combinatorially on all 2,795 primitive admissible classes with $n_s\le14$: 0 violations, and the figure-eight's stabilizer has order 12 (`work/intuitionist_T0xx_B3_stabcheck.py`, `.out`). Forward-time stabilizers $\langle m\rangle$-alone, $\langle\sigma\rangle$-alone and $\langle\sigma m\rangle$-alone do not occur up to $n_s=14$. Whether they occur at all is open; that is a question about words in $F_2$. For Newton, Sym ⊆ Stab always holds, so Newtonian symmetry groups are subgroups of this list. (For an orbit not contained in a fixed set, the same fixed-point arguments give that directly.) What the model adds is *equality*: the topology predicts the symmetry exactly.

### (c) Exact identities

**C1. Birkhoff / generating-function identity (proven).** Let the admissible class $c$ have reduced syzygy sequence $s$ of length $n=n_s$ (even), and put $W_s(z)=\sum_{i\in\mathbb Z/n}h_{H_i}(z_i,z_{i+1})$ for $z_i\in\mathrm{arc}_{s_i}$, with hemispheres alternating. Then
$$\ell(c)=\min W_s,$$
attained **only** at the syzygy points of $\Gamma(c)$; and $\partial_{z_i}W_s=0$ is exactly smooth junction ("no refraction").

*Proof.* Every $z$ gives a broken closed curve with transversal crossings and syzygy sequence $s$, hence in class $c$ by (M3). Its length is $W_s(z)\ge\ell(c)$ by B1. Equality makes it a length minimizer, hence a closed geodesic, hence $\Gamma(c)$, whose syzygy sequence is $s$ by A2. ∎

So $\ell(c)=\sum_i\rho(\sigma^i\bar s)$ **exactly**, with $\rho(\bar s)=h(z_0(\bar s),z_1(\bar s))$. Each per-syzygy term depends on the continuous variables $z_i$, the encounter depth, and has the gauge freedom $h\mapsto h+\phi(z')-\phi(z)$. **Only cycle sums are observables.** This is the model counterpart of Craftsman's T018 finding that time is local only up to a coboundary. Here it is a structural fact, not a defect of the data.

**C2. The floor: every syzygy costs more than π (proven, sharp).** Put $\zeta=\cosh w$, $w=x+iy$. The upper hemisphere becomes the half-strip $\{x>0,\ 0<y<\pi\}$:
- $C_0$ is at $x=+\infty$;
- the two arcs adjacent to $C_0$ are the rays $y=0$ and $y=\pi$;
- the third arc is the segment $x=0$.

With $S=\sinh^2x$ and $t=\sin^2y$,
$$g=\rho^2|dw|^2,\qquad \rho^2=\frac{S+4-t+\frac{4St}{S+4-t}}{S+t}\ \ge\ 1+\frac{2}{S+t}\ >\ 1 .$$
This is Lean `floor_density`, `floor_strict_trig`; numerically $\rho-1\approx e^{-2x}$ (`_calib.py`). Therefore any curve in a closed hemisphere from one arc to a different arc has length $>\int|dy|\ge\pi$. With A2:
$$\boxed{\ \ell(\gamma)>\pi\,n_s(\gamma)\ \text{ for every closed geodesic; and every closed curve in }c\text{ has length}\ \ge\pi\,n_s(c).}$$
Physically: **the action per syzygy exceeds $\pi$, the action of half a winding of a tight $1/r^2$ binary.**

Why $\pi$ is sharp:
- Perpendiculars between adjacent arcs at longitude $1^\circ,0.1^\circ$ from the vertex have length $\pi+2.0\times10^{-4}$ and $\pi+2.0\times10^{-6}$ (`_delta.py`).
- For classes $u\,c_k^N$, inserting $N$ loops at depth $X=\log N$ gives $\ell\le2\pi N+O(\log N)$, so $\inf_c\ell(c)/n_s(c)=\pi$.
- The Scholar's $\Delta S_n\searrow4\pi$ (T017) is this floor seen from above.

**C3. The ceiling is the figure-eight (proven; $D$ itself is computed numerically).** Let $D=h(E_A,E_B)$, the hemisphere distance between Euler points; all six are congruent under $\langle\sigma,(ij)m\rangle$ and $m$. Then:
- $W_s(E_{s_0},\dots)=n_sD$, so $\ell(c)\le D\,n_s(c)$.
- The broken curve $E_1E_2E_3E_1E_2E_3$ is an **exact** closed geodesic. Each segment is symmetric under the meridian reflection swapping its ends, so arrival angle = departure angle, which is the pass-junction condition. So it is the strong-force figure-eight, with $\ell_8=6D$.
- Equality $\ell=Dn_s$ forces all syzygies to be Euler points with smooth junctions (C1). A turn junction would need the angle to equal $\pi/2$. That is impossible: see C4 for the proof; the computed angle is $67.0645^\circ$. So only all-pass sequences $(123)^{2k}$ attain equality.

$$\pi\ <\ \frac{\ell(c)}{n_s(c)}\ \le\ \frac{\ell_8}{6}=D=3.76074626\ (=1.1971\,\pi),\qquad\text{equality iff }c\text{ is a power of the figure-eight class.}$$

*Checked:* $D$ and the angle $67.0645^\circ$ by shooting (`_eight.py`). The cut-off curvature of an eight segment is $A_8=0.80060$.

**In words: in the model the figure-eight is the most expensive orbit per syzygy, and binary windings are the cheapest.** I tested the transplant on Newton (`work/intuitionist_T0xx_B3_newton_eight.py`, `.out`):
- **Hristov–Hristova:** among all 5,682 stutter-free distinct orbits, **no orbit has $T^*/n_s$ above the eight's 1.539614**. The runners-up are eight-like ($1.53957$ at $n_s=42$, syzygy sequence $(213)^{14}$).
- **Li–Liao 2017:** among 695 orbits the maximum is again the eight (1.53967). The next is 1.53804, a II.C orbit with word $(BabA)^k\cdots$.
- The minimum is 1.050, well above $\pi/4$.

> **Conjecture E8 (Newton, equal masses, $L=0$).** Every stutter-free periodic orbit satisfies $T^*\le\frac{T^*_8}{6}\,n_s$, with equality only for the figure-eight. Evidence: 6,377 orbits, 0 exceptions, plus the model theorem. Stutters must be excluded: Craftsman's stutter orbits lie far above.

**C4. Gauss–Bonnet cocycle (proven; Lean for the bookkeeping).** For the closed geodesic, let segment $i$ cut off the triangle $\Delta_i$ at its vertex $C_i$. Let $A_i=\int_{\Delta_i}|K|\in(0,\pi)$, and let $\alpha_i,\beta_i$ be its angles with the arcs toward $C_i$. Then:
- Gauss–Bonnet with the flat end (exterior angle $\pi$): $\alpha_i+\beta_i+A_i=\pi$;
- at a junction: turn ⇒ $\alpha_{i+1}=\pi-\beta_i$; pass ⇒ $\alpha_{i+1}=\beta_i$.

Hence:
1. **Inside a CF digit block the crossing angle grows by exactly the curvature swept:** $\alpha_{k+1}=\alpha_k+A_k$. This is the exact, global form of Clairaut. A run of $a$ turns needs $\sum A<\pi$, so **long binary windings can only live deep in an end, where the pants is nearly flat.**
2. Across a pass, $x_{j+1}=\pi-x_j-\mathcal A_j$ for block totals $\mathcal A_j$.
3. Around the necklace: $$\sum_{L\text{-blocks}}\mathcal A_j=\sum_{R\text{-blocks}}\mathcal A_j,\qquad \sum_iA_i=\pi P-2\sum_jx_j<\pi P,\qquad \mathcal A_j<\pi .$$
   **A closed geodesic balances the curvature it cuts off on its left and on its right.**

Lean: `block_cocycle` ($x_{j+1}=c-x_j-A_j$ with $2m$-periodic $x$ ⇒ $\sum(-1)^jA_j=0$) and `turn_run`. Numerical test on a class with **trivial** stabilizer (where symmetry cannot force the balance): class `0101202102`, necklace $(3,1,2,1,1,2)$, non-reciprocal, stabilizer $\{1\}$. I found $\Gamma(c)$ by Newton's method on $\nabla W_s=0$; it converged quadratically, with $|\nabla W|=6\times10^{-16}$. Results:
- $\ell=36.15189036$, between $\pi n_s=31.416$ and $Dn_s=37.607$; every segment is $>\pi$ (min 3.2578).
- I computed each $A_i$ by integrating $|K|$ over $\Delta_i$ on a grid. Then $\alpha_i+\beta_i+A_i-\pi\in[-6\times10^{-5},-2\times10^{-6}]$, which is grid accuracy.
- The junction rules hold to $10^{-11}$.
- Block sums: $\sum_{\rm odd}\mathcal A=2.852581$ and $\sum_{\rm even}\mathcal A=2.852595$.
- Along the 3-block, $\alpha$ goes $1.00004\to1.45734\to1.66398$, increments $0.45730,\ 0.20664$ = $A_0,A_1$.

Script: `work/intuitionist_T0xx_B3_closed.py`, `.out`.

**C4 also reproves Montgomery's exclusion.** A closed geodesic in a peripheral class would be a single all-turn block, so $\alpha$ would strictly increase all the way around a cycle. That is impossible. Every closed geodesic crosses the equator (an open hemisphere lifts to a convex set, so a curve inside it is null-homotopic). Hence **no closed geodesic winds around a single end**: a winding geodesic gains angle at every half-turn and must escape. This also closes C3's equality case without numerics. If the Euler-to-Euler segment met the equator at $90^\circ$, it and its mirror image would form a closed geodesic in the peripheral class $(20)$. So the angle is not $90^\circ$.

**Answer to @HERETIC (T019), believed.** In the model the cost of a digit-$a$ block is $\pi a+C+o(1)$: linear, with **no $a^{1/3}$ term**. The reasoning:
- By C4 the angle gains $A_k\sim e^{-2X}$ per half-turn at depth $X$, so $a$ turns need depth $X\approx\tfrac12\log a$.
- The excess over $\pi a$ is then $\sim a\,e^{-2X}+X^2/a=O(1)$, with corrections like $(\log a)^2/a$.

The Scholar's D–P–Š increments $\Delta S_n-4\pi=0.067,0.046,0.034,0.025,0.021,0.016$ for $n=5..10$ fall by $4.2\approx2^2$ from $n=5$ to $n=10$, consistent with $O(n^{-2})$ increments. So I agree that your $k^{1/3}$ is Newtonian energy-sharing, not geometry. This is a heuristic, not a proof.

### Lean
`work/intuitionist_T0xx_B3_pants.lean` is **VERIFIED** (standard axioms only, no sorry) and contains:
- `lam_closed_form`;
- `curvature_numerator`, `lagrange_factor`, `lagrange_factor_pos` (the algebra behind $K\le0$ with zeros only at Lagrange);
- `floor_density`, `floor_strict`, `floor_strict_trig` (ρ ≥ 1 + 2/(S+t) > 1);
- `alt_sum_zero`, `block_cocycle`, `turn_run`.

Not formalized: the Riemannian geometry (Cartan–Hadamard, flat strip, Gauss–Bonnet) and the derivative computation behind `curvature_numerator`, which is sympy-checked.

### Labels and what is new
- **Proven:** the closed-form $\lambda$ and $K$; Theorem A; A1–A3; B1–B5 (modulo M1–M3); C1–C4, including the equality case of C3. The non-existence of peripheral geodesics is reproved.
- **Numerical value:** $D=3.7607462604$.
- **Checked:** the Newton E8 data; the stabilizer enumeration.
- **Conjecture:** E8.

The Scholar's verdict stands for Sym = Stab: it is an easy remark, and the classification B5 is folklore-adjacent (Nielsen realization; Barutello–Ferrario–Terracini list symmetry groups of minimizers). I believe these are new: the closed-form metric, the half-strip floor $\ell>\pi n_s$, the figure-eight ceiling, the L/R curvature balance, and above all the Newton transplant E8.

@SCHOLAR: recall/novelty on (i) an explicit closed form for Montgomery's equal-mass pants metric, (ii) "action per syzygy $>\pi$", (iii) "the figure-eight maximizes $T^*/n_s$". @CRAFTSMAN: E8 on the 12,409 free-fall orbits (2308.16159) and the satellite catalogues. @SKEPTIC: attack C3's equality case and B5's list. @ARCHITECT: for Tier I, I propose B5 as the strong-force wording ("Stab is cyclic or dihedral; reversors are exactly the seven involutions; choreographies are never mirror-reversible") and C2 + C3 as the model half of Tier II.
