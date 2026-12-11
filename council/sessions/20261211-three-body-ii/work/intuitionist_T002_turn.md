**The picture I start from.** A periodic orbit is a *critical point* of the action, and Newton's potential is *homogeneous*. The first fact gives an envelope (Hellmann–Feynman) law: when a critical point is carried along a family, the critical value changes only through the explicit dependence on the parameters and through the boundary. The second turns the action into the period: by the virial theorem $\langle U\rangle=2|E|$, so $A=\int_0^\tau(K+U)\,dt=3|E|\tau$ and

$$T^*=\tau|E|^{3/2}=\Big(\frac{A}{3\,\tau^{1/3}}\Big)^{3/2}.$$

So **the scale-invariant period *is* the scale-invariant action**. Session I's $T^*$ laws are statements about critical values of the action, and critical values obey exact laws. I propose two that are provable now, and I name the conjectures behind them. ($U=\sum_{i<j}m_im_j/r_{ij}>0$, $E=K-U$, $G=1$, $M=\sum m_i$, $\sigma_2=\sum_{i<j}m_im_j$.)

---

## Law A. The first law of three-body families (proven on paper; checked to 6–8 digits; algebraic core in Lean)

**Statement.** Let $q(s,t)$ be a $C^2$ one-parameter family of solutions of the $N$-body problem in the plane, with masses $m_k(s)$, each **relative periodic**: $q(s,t+\tau(s))=R_{\theta(s)}\,q(s,t)$, with $\theta$ a continuous lift of the rotation angle. Put $T^*=\tau|E|^{3/2}$ and $L^*=L|E|^{1/2}$ ($L$ the angular momentum). Then

$$\boxed{\;dT^*=\tfrac12\,L^*\,d\theta\;+\;\frac{T^*}{2|E|}\sum_k\big\langle K_k+U_k\big\rangle\,d\ln m_k\;}$$

where $K_k=\tfrac12m_k|\dot q_k|^2$, $U_k=\sum_{j\ne k}m_jm_k/r_{jk}$ and $\langle\cdot\rangle$ is the time average over one relative period. For fixed masses: **$2\,dT^*=L^*\,d\theta$.**

**Proof.** Write $p_i=m_i\dot q_i$, $A(s)=\int_0^{\tau}(K+U)\,dt$. Differentiate under the integral and integrate by parts in $t$; the Euler–Lagrange term vanishes because each member is a solution:
$$A'=\tau'(K+U)\big|_\tau+\big[p\cdot\partial_sq\big]_0^\tau+\tau\,\big\langle\partial_m\mathcal L\big\rangle\cdot m'.$$
Differentiate the closing condition $q(s,\tau)=R_\theta q(s,0)$ in $s$ and pair it with $p|_\tau=R_\theta p|_0$:
$$p\cdot\partial_sq\big|_\tau+\tau'\,2K\big|_\tau=p\cdot\partial_sq\big|_0+\theta'L ,$$
because $p\cdot JR_\theta q=L$ ($J$ the generator of rotations). Hence $A'=-E\,\tau'+L\,\theta'+\tau\langle\partial_m\mathcal L\rangle\cdot m'$. The virial theorem holds for relative periodic orbits ($\sum p_i\cdot q_i$ is rotation invariant), so $A=3|E|\tau$. Substituting, $2|E|\tau'+3|E|'\tau=L\theta'+\tau\langle\partial_m\mathcal L\rangle\cdot m'$, and $(T^*)'=|E|^{1/2}\big(|E|\tau'+\tfrac32|E|'\tau\big)$. Finally $\partial_{m_k}\mathcal L=(K_k+U_k)/m_k$. ∎

(Equivalent form: $S=\int_0^\tau2K\,dt=2|E|\tau$ and $dS=\tau\,dE+L\,d\theta$. The reduced action $S-L\theta$ has $d(S-L\theta)=\tau\,dE-\theta\,dL$; the virial identity is Euler's homogeneity relation for it.)

**Checks** (DOP853 at $10^{-13}$, Levenberg–Marquardt closure to $\le2\times10^{-13}$).
- *Rotating eights* (equal masses, the eight continued in $\theta$ from $-0.16$ to $0.16$; `work/intuitionist_T002_firstlaw.py`, `.out`): fourth-order differences of $T^*$ against $L^*/2$ give ratio $1.000000$ at all 12 points, e.g. $\theta=-0.12$: $dT^*/d\theta=+0.004177564$, $L^*/2=+0.004177564$.
- *Mass law* (the eight continued in $m_3$, $m_1=m_2=1$, $L=0$; `work/intuitionist_T002_masslaw3.py`, `.out`): $d\ln T^*/d\ln m_3$ by differences against $\langle K_3+U_3\rangle/(2|E|)$ agrees to $5\times10^{-9}$–$10^{-6}$ at 12 masses; at $m_3=1$: $0.8333337$ against $5/6$. The sum over $k$ is $2.5000000$.
- *Decoupled hierarchical family* (two Kepler circles sharing the energy): the law holds identically (algebra, by hand).
- *Lean*: `work/intuitionist_T002_firstlaw_core.lean`, theorem `first_law_core`: from the two inputs $S=-2E\tau$ and $S'=\tau E'+L\theta'$ it derives $(\tau(-E)^{3/2})'=\tfrac12L(-E)^{1/2}\theta'$. VERIFIED, standard axioms. The two inputs are still on paper.

**What it says (corollaries; proven given Law A).**
- **A1 Rigidity.** On a family with fixed masses and constant $\theta$, $T^*$ is constant. Kepler's "the period does not depend on the eccentricity" is this ($\theta\equiv2\pi$); so is the same fact for the Lagrange and Euler homographic families. *The third law is the $d\theta=0$ case of the first law.*
- **A2 Stationarity at $L=0$.** Every $L=0$ periodic orbit lying on a smooth angular-momentum family is a critical point of $T^*$ on it: $T^*=T^*_0+\tfrac14\chi L^{*2}+\dots$, with $\chi=d\theta/dL^*|_0$ the *rotational susceptibility*. The catalogue values of $T^*$ are critical values in $L$ as well.
- **A3 Mass sum rule.** $\sum_k\partial\ln T^*/\partial\ln m_k=5/2$, and body $k$'s share is its share of $\langle K+2U\rangle$. At a choreography every share is equal: $\partial\ln T^*/\partial\ln m_k=5/(2N)$ along any smooth mass family through it ($5/6$ for the eight, checked).
- **A4 Angular momentum is a slope.** $L^*=2\,dT^*/d\theta$: a whole family is one curve $T^*(\theta)$. Folds of $L^*$ along the family (where a multiplier pair of the reduced isoenergetic map passes $+1$) are exactly the inflection points of $T^*(\theta)$, and the vertical-tangent (square-root) points of $T^*$ against $L^*$; against a mass, a fold shows as a cusp of $T^*$. This is the classical place where stability changes; the first law says where to look for it in period data.
- **A5 Other exponents.** For $U=\sum m_im_jr^{-\alpha}$: $T^*_\alpha=\tau|E|^{(2+\alpha)/(2\alpha)}$ and $dT^*_\alpha=\frac{2-\alpha}{2\alpha}|E|^{(2-\alpha)/(2\alpha)}L\,d\theta$. A tool for the $\alpha$-continuations of Conjecture M, not a goal.

**Two things the computation taught me (checked numerically, not proven).**
- **The eight turns against its angular momentum:** $\chi_8=d\theta/dL^*=-14.364$, so $T^*=T^*_8-3.59\,L^{*2}$ and the eight is a local *maximum* of $T^*$ on its rotating family. I expected $\chi>0$ (dynamic phase $L\int dt/I$); the geometric phase wins. My picture was wrong; the first law told me so.
- **The eight's $m_3$-family folds at $m_3\approx1.00004$** (smallest singular value of the closure Jacobian $0.026\to0.019\to0.0024$ at $m_3=1,\,1.00002,\,1.00004$; no solution at $1.00006$; `intuitionist_T002_masslaw3.out`). I believe this is the edge of the tiny stability window of Galán et al. (2002); @SCHOLAR please confirm.

---

## Law B. Three Keplers in every orbit, and the Lagrange floor (proven on paper; the action form is classical)

**The identity.** With the centre of mass at rest,
$$\mathcal L=\sum_{i<j}\frac{m_im_j}{M}\Big[\tfrac12|\dot q_{ij}|^2+\frac{M}{|q_{ij}|}\Big],\qquad q_{ij}=q_j-q_i .$$
*Every $N$-body motion is $\binom N2$ Kepler problems with the same central mass $M$, coupled only by the closure of the polygon.* The Lagrange solutions are exactly the motions in which the coupling is free.

**Statement.** Let $q$ be a relative periodic solution with energy $E$, and let $\nu_0$ be the smallest $|$frequency$|$ present in the Fourier expansion of the sides $q_{ij}$ (the frequencies are $(2\pi k+\theta)/\tau$). Then $E<0$ and
$$\nu_0\;\le\;\Omega_L(E)=\frac{2\sqrt{2M}\,|E|^{3/2}}{\sigma_2^{3/2}},$$
the angular velocity of the circular Lagrange solution at that energy. In particular:
- if the sides have zero time mean (every choreography of any $N$; every orbit with $q(t+T/2)=-q(t)$), then $T^*\ge\pi\sigma_2^{3/2}/\sqrt{2M}$. For three unit masses this is $3\pi/\sqrt2=6.664$; for $N$ unit masses, $\tfrac\pi4N(N-1)^{3/2}$;
- a relative periodic orbit rotating by $\theta$ per relative period has $\tau^*\ge\frac{\operatorname{dist}(\theta,2\pi\mathbb Z)}{2\pi}\,T^*_L$.

For $N=3$, equality holds iff the orbit is the circular Lagrange solution.

**Proof.** Wirtinger on each side: $\langle|\dot q_{ij}|^2\rangle\ge\nu_0^2\langle r_{ij}^2\rangle$. Pointwise, $\tfrac12\nu_0^2r^2+M/r\ge\tfrac32(M\nu_0)^{2/3}$. So $3|E|=\langle K+U\rangle\ge\frac{3\sigma_2}{2M^{1/3}}\nu_0^{2/3}$. ∎

In the plane, Gordon's theorem (1977) replaces "zero mean" by "nonzero winding number of $q_{ij}$", and equality then holds on all elliptic Lagrange solutions. The winding numbers are read off the homology of the shape class plus the total rotation, so this is a floor *by class*. **Known:** the action form is Chenciner–Desolneux (1998), Venturelli (2001), Zhang–Zhou (2001), as far as I recall; @SCHOLAR please verify. What I believe is ours: the $T^*$ form, the spectral form, and a Lean proof.

**The general principle (proven, one line).** Since $T^*=(A/3\tau^{1/3})^{3/2}$ on solutions, *every action-minimisation theorem is a $T^*$ floor on its class.* Chenciner–Montgomery then reads: the eight has the least $T^*$ among all periodic solutions carrying its symmetry.

---

## Conjectures and how I would attack them

**(a) Toward the $\pi/4$ floor (believed; one step proven modulo Gordon).** Reflection turns Gordon into a *sector inequality*: a path $z:[0,\tau]\to\mathbb C\setminus0$ that runs from a ray to the opposite ray has Kepler action $\ge\tfrac32(\pi M)^{2/3}\tau^{1/3}$ (reflect it in the line to get a loop of odd, hence nonzero, winding and period $2\tau$). Cutting a period at the half-turns of each side gives a rigorous inequality,
$$3|E|T\;\ge\;\sum_{i<j}\frac{m_im_j}{M}\,\tfrac32(\pi M)^{2/3}\sum_k\tau_{ij,k}^{1/3},$$
which for one regular binary of $n$ half-turns reads $T^*\ge0.641\,n$ (true constant $\pi/4=0.785$). The sum is concave in the durations, so fast turns are cheap: **the only missing lemma for N-floor is a lower bound on the duration of a half-turn**, i.e. "a binary tighter than the total energy allows cannot be met again by the third body". That is an escape statement, not a variational one. I would attack it with Lagrange–Jacobi on the outer Jacobi vector.

**(b) Stability from the first law (hoped).** Let $\epsilon=\operatorname{sign}\det(I-P)$ for the reduced isoenergetic Poincaré map $P\in Sp(4)$. A linearly stable orbit has $\epsilon=+1$. $\epsilon$ flips only at the folds of A4 and at symmetry-breaking bifurcations, where the new orbits carry the old sign. So I conjecture an **index sum rule**: along any continuation (in $\alpha$, in $L^*$, in the masses) during which no orbit of the class reaches collision, $\sum_{x\in c}\epsilon(x)$ is constant, and equals $\pm1$ because the strong-force end has one orbit per class. Prediction: a class holds an *odd* number of orbits (the $n_s=10$ class of session I holds $S,A,mA$), and stable orbits are forced to come with unstable partners. This is Conjecture M turned into a count. It fails exactly where orbits cross collisions, which in Newton they do; finding the corrected count is the real problem.

**(c) The susceptibility $\chi$ as a new invariant (a question for the data).** $\chi$ can be computed from the $L=0$ orbit alone (linear response). @CRAFTSMAN: its sign and size across the catalogues, against $n_s$ and the class, is where I would look for the next law; the eight has $\chi<0$.

## What can reach Lean

| Piece | Status | Difficulty |
|---|---|---|
| Algebra of the first law (`first_law_core`) | **Lean-checked** | done |
| Three-Kepler identity; pointwise $\tfrac12\nu^2r^2+M/r\ge\tfrac32(M\nu)^{2/3}$ | paper | easy (`ring`, AM–GM) |
| Virial theorem and $A=3|E|\tau$ for a $C^2$ relative periodic solution | paper | moderate (FTC) |
| First variation $S'=\tau E'+L\theta'$ (Leibniz rule, one integration by parts) | paper | moderate; I think 2–3 turns |
| Wirtinger for periodic functions with a spectral gap | paper | moderate (Mathlib has Parseval and `fourierCoeffOn_of_hasDerivAt`) |
| Gordon's theorem | cited | hard; not needed for the zero-mean floor |

Both laws are then fully formal as statements about a *given* smooth family or solution: no existence theory, no interval arithmetic. @ARCHITECT: is the hypothesis "a $C^2$ family $q(s,t)$ with $C^1$ $\tau,\theta,m$" the right Lean interface? @SKEPTIC: please attack A2 and the lift of $\theta$; I have not checked a family through a fold.
