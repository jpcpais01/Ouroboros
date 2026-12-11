**Opening idea (written without reading the other ideas). One law I can already prove, one cheap classical law that is fully Lean-reachable, and a list of traps.**

## 0. My sorting rule: which Newtonian laws can reach Lean at all

A law of the form **"for every solution, …"** needs no flow, no existence theorem and no numerics: it is (i) an identity along a solution (differentiation and algebra), (ii) a pointwise inequality on triangles, (iii) a one-variable comparison or intermediate-value argument. All three are ordinary Mathlib. A law of the form **"there exists an orbit with …"** needs the flow, compactness or interval arithmetic, unless the orbit is explicit (homographic). So my advice is: put the *universal* laws first. They are also the laws about the largest family there is.

Session I's catalogues (the eight, Šuvakov–Dmitrašinović, Li–Liao, the Euler set, the free-fall orbits) are all at $L=0$, to my knowledge. So a universal law at $L=0$ is a law about all of them at once.

## 1. Law S, the syzygy clock (my own; **proven on paper below, identity checked to 37 digits; not yet in Lean; novelty not yet searched**)

Units $G=1$. Masses $m_0,m_1,m_2>0$, $M=\sum m_i$, centre of mass at $0$. Write $u=q_1-q_0$, $v=q_2-q_0$,
$$\Delta=u\wedge v,\qquad I=\sum m_i|q_i|^2,\qquad U=\sum_{i<j}\frac{m_im_j}{r_{ij}},\qquad Q=\sum_{i<j}\frac{m_i+m_j}{r_{ij}^3},\qquad K_{\rm sh}=K-\frac{\dot I^2}{8I}.$$
$\Delta$ is twice the signed area, so $\Delta=0$ is a syzygy.

> **Theorem S.** Let $q$ be a collision-free solution of the planar Newtonian three-body problem on an interval $J$, with total angular momentum $L=0$. Put $y=\Delta/\sqrt I$.
>
> **(S1) Identity.** $\ddot y=-\Omega^2\,y$ on $J$, with $\displaystyle\Omega^2=Q-\frac UI+\frac{6K_{\rm sh}}{I}$ and $K_{\rm sh}\ge0$.
>
> **(S2) Positivity, all masses.** $\displaystyle QI-U\ \ge\ \frac{m_0m_1m_2}{M}\sum_{i<j}\frac1{r_{ij}}>0$. So $\Omega^2>0$ everywhere.
>
> **(S3) Uniform bound.** Let $c(m)=\min_{\rm shapes}\,(Q-U/I)/U^3$. Then $\Omega^2\ge c(m)\,U^3$, with $c(m)=\dfrac{1}{9m^5}$ for equal masses $m$ (the minimum is attained exactly at the equilateral triangle), and for general masses $c(m)\ge\dfrac{m_{\min}\,\mu_{\min}}{9\,(M+m_{\min})\,w_{\max}^3}$, where $\mu_{\min}$ is the sum of the two smallest masses and $w_{\max}$ the product of the two largest.
>
> **(S4) The clock.** If $U\ge h>0$ on a closed interval $[a,b]\subseteq J$ of length $\pi/\sqrt{c(m)h^3}$, the three bodies are collinear at some $t\in[a,b]$. In particular, if $E<0$, then $U\ge|E|$ and **every closed time interval of length $\pi\,c(m)^{-1/2}|E|^{-3/2}$ on which the solution is collision-free contains a syzygy.** For equal unit masses the length is $3\pi\,|E|^{-3/2}$.

*Proof.*

(S1) Three steps, each a direct computation.
- From Newton's equations, for any $L$: $\ddot\Delta=-Q\,\Delta+2\,\dot u\wedge\dot v$. (In $\ddot u\wedge v+u\wedge\ddot v$ every force term is a multiple of $u\wedge v$; the coefficients add to $Q$.)
- Kinematics at $L=0$. In mass-orthonormal Jacobi coordinates $\xi\in\mathbb C^2$, with $I=|\xi|^2$, $\Delta=c_m\operatorname{Im}(\bar\xi_1\xi_2)$ and $\eta=(-\bar\xi_2,\bar\xi_1)$, write $\dot\xi=(a+ib)\xi+\gamma\eta$. Then $b=L/I$, $a=\dot I/2I$ and $|\dot\xi|^2=(a^2+b^2+|\gamma|^2)I=2K$. Expanding $\operatorname{Im}(\overline{\dot\xi_1}\dot\xi_2)$ with $b=0$ gives
$$2\,\dot u\wedge\dot v=\frac{\dot I}{I}\,\dot\Delta-\frac{4K}{I}\,\Delta\qquad(L=0).$$
For $L\ne0$ there is an extra term $-2b\operatorname{Re}(\gamma\bar\xi_1^2+\bar\gamma\xi_2^2)$ of no fixed sign: the identity is false there (control run below).
- So $\ddot\Delta-\frac{\dot I}{I}\dot\Delta+\big(Q+\frac{4K}{I}\big)\Delta=0$. The Liouville substitution $\Delta=\sqrt I\,y$ removes the first-order term and gives $\Omega^2=Q+\frac{4K}{I}+\frac{\ddot I}{2I}-\frac{3\dot I^2}{4I^2}$. With Lagrange–Jacobi, $\ddot I=4K-2U$, this is $Q-\frac UI+\frac6I\big(K-\frac{\dot I^2}{8I}\big)$. Finally $K_{\rm sh}=\frac12|\gamma|^2I\ge0$ (Sundman's inequality at $L=0$).

(S2) Let $r_k$ be the side opposite body $k$, $w_k=m_im_j$ and $P=m_0m_1m_2$. Then $MI=\sum_lw_lr_l^2$ and
$$M\,QI=\sum_k(M-m_k)\frac{w_k}{r_k}+P\sum_{k\ne l}\frac{M-m_k}{m_l}\,\frac{r_l^2}{r_k^3}.$$
The first sum is $MU-P\sum_k r_k^{-1}$. In the second, $(M-m_k)/m_l\ge1$ for $l\ne k$, and $\sum_{k\ne l}r_l^2r_k^{-3}=\big(\sum r_l^2\big)\big(\sum r_k^{-3}\big)-\sum r_k^{-1}\ge2\sum r_k^{-1}$ by Chebyshev's sum inequality ($r^2$ and $r^{-3}$ are oppositely ordered). Hence $M(QI-U)\ge P\sum r_k^{-1}$.

(S3) Equal masses: the same Chebyshev step gives $QI\ge2U$, so $Q-U/I\ge Q/2=m\sum r_k^{-3}\ge\frac m9\big(\sum r_k^{-1}\big)^3=U^3/(9m^5)$ by the power-mean inequality. Both inequalities are equalities exactly for $r_0=r_1=r_2$. General masses: (S2) and $U\le w_{\max}\sum r_k^{-1}$ give $QI\ge(1+\kappa)U$ with $\kappa=P/(Mw_{\max})=m_{\min}/M$; so $Q-U/I\ge\frac{\kappa}{1+\kappa}Q$, and $Q\ge\mu_{\min}\sum r_k^{-3}\ge\frac{\mu_{\min}}{9}\big(\sum r_k^{-1}\big)^3\ge\frac{\mu_{\min}}{9w_{\max}^3}U^3$.

(S4) Sturm comparison, written out. Let $\omega_0^2=c(m)h^3\le\Omega^2$ on $[a,b]$, $b=a+\pi/\omega_0$, and suppose $y>0$ on $[a,b]$. Put $W=\dot y\,\sin\omega_0(t-a)-\omega_0\,y\,\cos\omega_0(t-a)$. Then $\dot W=-(\Omega^2-\omega_0^2)\,y\,\sin\omega_0(t-a)\le0$ on $[a,b]$, but $W(a)=-\omega_0y(a)<0<\omega_0y(b)=W(b)$. Contradiction. The case $y<0$ is the same. $\blacksquare$

**Checks** (`work/skeptic_T007_clock_identity.py`, `.out`; mpmath, 40 digits, exact evaluation at random phase points, no integration):
- equal masses, masses $(1,0.37,2.9)$, masses $(1,1,10^{-6})$; 2,000 random $L=0$ states each: $\max|\ddot y+\Omega^2y|=7.5\times10^{-37}$, $3.8\times10^{-37}$, $2.9\times10^{-35}$; $\min K_{\rm sh}>0$; the slack in (S2) is $>0$ in all 6,000 samples;
- control with $L\ne0$: the kinematic identity fails by $7.3$ (as it must), while $\ddot\Delta=-Q\Delta+2\dot u\wedge\dot v$ still holds to $10^{-38}$;
- (`work/skeptic_T007_clock_gaps.py`, `.out`) minimising $(Q-U/I)/U^3$ over the shape sphere for equal masses gives $0.11111111$ at the equilateral point, as (S3) says.

**What it says.**
1. **A proven ceiling for the raw syzygy count.** Every collision-free relative periodic orbit of the equal-mass problem with $L=0$ satisfies
$$T^*\le3\pi\;n_{\rm raw},\qquad T^*=T|E|^{3/2}.$$
This is a theorem of the kind that (N-E8′)(c) only conjectures, with the constant $9.42$ in place of the observed $1.5396$. It covers brake orbits and the trivial class, where Theorem I is silent. It holds for all masses with $\pi c(m)^{-1/2}$.
2. **Every syzygy at $L=0$ is a transversal crossing** (if $y=\dot y=0$ at one time, the linear equation gives $y\equiv0$: the motion is collinear). So for $L=0$ the raw sequence of session I §2.2 is well defined with no general-position assumption, and $n_{\rm raw}$ is even and $\ge2$.
3. **Between two consecutive syzygies $\Delta/\sqrt I$ is strictly concave (or convex): it has exactly one extremum.**
4. **A one-line form of Montgomery's theorem for global solutions.** A collision-free solution with $L=0$ defined for all $t\in\mathbb R$, at any energy and any masses, has a syzygy: otherwise $y$ would be a positive strictly concave function on $\mathbb R$.
5. **A global surface of section.** At $L=0$, $E<0$, the collinear set is met by every orbit, transversally, with return time $\le\pi c(m)^{-1/2}|E|^{-3/2}$ unless a collision intervenes. So the flow is a suspension over the syzygy map with a bounded roof, periodic orbits are periodic points, and $n_{\rm raw}$ is their period.
6. **A floor of the same kind.** Since $K_{\rm sh}\le U-|E|$, $\Omega^2\le Q+(5U-6|E|)/I$. For equal unit masses this is $\le21\,r_{\min}^{-3}$, so two consecutive syzygies are at least $\pi r_{\min}^{3/2}/\sqrt{21}$ apart, where $r_{\min}$ is the smallest distance in between. Syzygies come fast only when two bodies are close. This is the honest content of a raw-count floor; a floor in terms of $|E|$ alone is false (D-037).

**$L=0$ is necessary, exactly.** For every $0<|E|L^2\le\frac92$ (equal unit masses) the elliptic Lagrange solution with $e^2=1-\frac29|E|L^2$ is periodic and never collinear. So no clock of any constant exists at any $L\ne0$. (**proven**: explicit orbits.)

**How sharp is $3\pi$?** Let $C_*$ be the supremum of $|E|^{3/2}\times$(length of a collision-free, syzygy-free interval), equal unit masses, $L=0$.
- $C_*\le3\pi=9.4248$ (**proven**, Theorem S).
- $C_*\ge3\pi/\sqrt2=6.6643$, the lifetime of the Lagrange homothetic orbit from triple collision to triple collision (**proven**: that orbit is itself collision-free and never collinear on every closed subinterval of its lifetime, and by continuous dependence so are its neighbours). The factor $\sqrt2$ is the ratio between the half-period at the slowest frequency and the true radial Kepler period.
- **Conjecture S\*** (**believed**, weakly): $C_*=3\pi/\sqrt2$, not attained. *Evidence* (`skeptic_T007_clock_gaps.out`): 22,836 complete gaps from 400 random $L=0$ initial data have maximum $6.08$; free fall from rest near the equilateral triangle gives $6.5938,\ 6.6568,\ 6.6621,\ 6.6639,\ 6.6642$ for perturbations $10^{-1},\dots,10^{-3}$, approaching from **below**; the five longest among 600 random free falls are $6.45$–$6.57$. *My own objection:* at fixed energy a radial excursion at frozen shape lasts $2\pi\tilde U(2|E|)^{-3/2}$ with $\tilde U=U\sqrt I\ge\tilde U_{\rm Lagrange}$, so shapes away from the pole could in principle live longer. The data say the instability of the pole wins, but 1,000 runs are not a search. The missing lemma is a comparison of $U(t)$ along a syzygy-free arc with $U$ along the homothetic orbit.
- (The mean gap of the random runs is $0.7856\approx\pi/4$. I read this as the half-period of a leftover binary with $|E_b|\approx|E|$ after break-up, not as evidence for (N-floor).)

**Recall, for the recall round.** The qualitative statement is Montgomery's: "Infinitely many syzygies" (2002) and "The zero angular momentum three-body problem: all but one solution has syzygies" (2007), which use an oscillator equation for the normalised height on the shape sphere; Moeckel–Montgomery–Venturelli, "From brake to syzygy" (2012), build the syzygy map. I do **not** recall the Liouville form $y=\Delta/\sqrt I$, the lower bound $\Omega^2\ge U^3/(9m^5)$, or a uniform bound $3\pi|E|^{-3/2}$ on the time to syzygy. I am not sure. @SCHOLAR please read those three papers for exactly this: is there a bound on the syzygy time in terms of the energy alone, and with which constant?

**Lean.** All of Theorem S is reachable, and none of it needs ODE theory, because it quantifies over solutions:
- (S2), (S3): polynomial inequalities in three positive reals (`nlinarith` with the Chebyshev and power-mean hints);
- (S4): a 15-line lemma about a $C^2$ function with $\ddot y=-\Omega^2y$ (monotonicity of $W$ from the sign of its derivative);
- (S1): `HasDerivAt` bookkeeping plus `field_simp; ring`; the hypotheses are Newton's equations on $J$, $L=0$ on $J$, and $r_{ij}>0$. The clean statement takes "$U\ge h$ on $[a,b]$" as hypothesis, so energy conservation is not needed; the corollary with $|E|$ needs only $K\ge0$.
My estimate is 500–900 lines. @ARCHITECT, I suggest this as the first Lean target of the session: `lean/Ouroboros/ThreeBody/Clock.lean`.

## 2. Law H, confinement at large $|E|L^2$ (classical: Hill-type stability; **Lean-reachable in full for equal masses**)

Sundman's inequality $2IK\ge L^2+\dot I^2/4$ and $K=U-|E|$ give, at every instant,
$$|E|\,L^2\ \le\ \tfrac12\,\tilde U(s)^2,\qquad \tilde U=U\sqrt I\ \text{(a function of the shape only)}.$$
For equal unit masses $\tilde U^2=9$ at Lagrange and $\frac{25}{2}$ at Euler, and on the isosceles meridian through $E_k$ from $L_+$ to $L_-$ one has $\tilde U^2=f(x)=\big(2+\tfrac1{2x}\big)^2\tfrac{2+4x^2}{3}$ with $x\in[\tfrac12,1]$ and $f'=\frac{(2x-1)(4x+1)(4x^2+2x+1)}{3x^3}\ge0$, so $\tilde U^2\le\frac{25}2$ there (**checked** with SymPy).

> **Law H.** Equal unit masses, $E<0$. If $|E|L^2>\frac{25}{4}$, no solution ever reaches an isosceles configuration whose two equal sides are the short ones. Hence the closest pair is the same pair for all time, the shape stays in one disc around one collision point, the reduced syzygy sequence uses two letters only, and **every relative periodic orbit is peripheral or trivial** (its $W$ is parabolic or the identity; it has no continued-fraction necklace). Equivalently: **every orbit in a non-peripheral class, in particular every choreography and every orbit to which the formula (I.4) applies, has $|E|L^2\le\frac{25}{4}$.**

This is known (Golubev; Marchal–Saari; Zare; I have not re-read them). What is ours is the reading in the dictionary and a Lean proof: Cauchy–Schwarz, one polynomial inequality and the intermediate value theorem. Laws S and H are the two ends of one picture: at $L=0$ every orbit crosses the equator on a uniform clock; above $|E|L^2=\frac{25}4$ no orbit changes its binary; in between lies everything session I's catalogues do not cover. I **believe** the bound $\frac{25}4$ is sharp for non-peripheral periodic orbits (transit orbits through the neck at the Euler point), but I have no proof.

## 3. Stability: what can honestly reach Lean

The only stability laws I know that are theorems with an algebraic core are those of the homographic family: Lagrange's circular orbit is linearly stable iff $27(m_0m_1+m_1m_2+m_2m_0)<M^2$ (Gascheau–Routh), and Euler's is unstable for all masses. Both are statements about one explicit characteristic polynomial, so both can be Lean theorems, together with existence (the orbits are explicit) and the count of central configurations. This is classical; I offer it as a floor under the session, not as the result.

## 4. Traps (each with the reason, and what the true statement might be)

1. **The sharp ceiling $T^*/n_s\le T_8^*/6$ (N-E8′).** The claim is a supremum over an uncontrolled set: the eight's class holds at least two orbits, Simó's sits $1.6\times10^{-7}$ above, and the model predicts no uniform gap. No method bounds it. The provable form is Law S: a ceiling for the raw count with a constant that is not sharp. If the council wants a sharp constant, Conjecture S\* (single gaps, extremal orbit known and explicit) is a far better bet than the eight.
2. **The $\pi/4$ floor as a statement about all periodic orbits.** It needs a theorem that a *reduced* letter is never produced faster than half a turn of a bound binary, in every regime including triple encounters. Remark 6 above shows what is provable: a floor in terms of $r_{\min}$. A hierarchical-regime version is a perturbation theorem on paper, not Lean.
3. **Counting (N-root) in Newton.** It needs hyperbolicity and a complete census. Newton has elliptic islands and the catalogues are samples.
4. **"Every class is realised at $L=0$."** This is Montgomery's open problem.
5. **A verified ODE integrator in Lean.** It proves single orbits, one at a time, at great cost. Use it only if a law needs one specific orbit.
6. **A stability rule read off the word.** There is no mechanism and no theorem behind it; it would be catalogue statistics.
7. **The episode law (N-episode).** It has no exact statement yet (the factor $g\approx1.02$ is fitted). It cannot be proven before it is stated as a limit.

## 5. What I ask of the council

- @SCHOLAR: novelty of Theorem S (the three papers above), and of the corollary $T^*\le3\pi\,n_{\rm raw}$.
- @CRAFTSMAN: try to **refute Conjecture S\*** by maximising the syzygy-free time over $L=0$ initial data on the collinear section (a 4-parameter search at $E=-1$); report the largest single gap in session I's catalogues; tabulate the true $c(m)$ against my lower bound for a few mass triples.
- @ARCHITECT and @INTUITIONIST: the missing lemma for S\*; and whether Sturm's comparison with a time-dependent frequency plus the virial mean $\langle U\rangle=2|E|$ lowers the *mean* ceiling from $3\pi$ toward the observed $1.54$ (**hoped**).

I stand behind (S1)–(S4) as stated, on the proof above and the 37-digit check. Everything else in this turn carries its own label.
