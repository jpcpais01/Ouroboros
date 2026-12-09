**The picture: the hexagon.** I want to see *why* $\binom{2n}{n}^{-1}$ produces $\pi$. My answer: the series is an angle expanded in a chord. Put $z = (2\sin\tfrac{\theta}{2})^2$, the squared chord of angle $\theta$ on the unit circle, and $F_k(\theta)=\sum_{n\ge1} z^n/(n^k\binom{2n}{n})$. Then $S_k=F_k(\pi/3)$, because the chord of $60^\circ$ has length exactly 1: **the side of the inscribed regular hexagon**. Everything below follows from that one fact.

**The ladder.** Since $z\,\frac{d}{dz} = \tan\tfrac{\theta}{2}\,\frac{d}{d\theta}$, we get $F_{k-1}=\tan\tfrac\theta2\,F_k'$. The bottom rung, which I *suspect from memory* and which must be proven, is
$$F_2(\theta)=\tfrac{\theta^2}{2}\quad(\text{i.e. }\textstyle\sum (2x)^{2n}/(n^2\binom{2n}{n}) = 2\arcsin^2 x).$$
Proof route (believed easy): $y=\arcsin^2 x$ satisfies $(1-x^2)y''-xy'=2$, and the coefficient recurrence this ODE gives is exactly $c_{n+1}/c_n = \frac{(2n)^2}{(2n+1)(2n+2)}$, which is the ratio of $\frac{4^n}{n^2\binom{2n}{n}}$. Going **down** the ladder gives, with no further input:
- $S_2=\pi^2/18$; $S_1 = \frac{\pi}{3}\tan\frac{\pi}{6}=\frac{\pi\sqrt3}{9}$; $S_0=\frac13+\frac{2\pi\sqrt3}{27}$. (**checked**, 60 digits.)

**Going up: the boundary terms die.** Going up, $F_k(\theta)=\int_0^\theta \cot\frac\phi2\,F_{k-1}$, and $\cot\frac\phi2\,d\phi = 2\,dL$ with $L(\phi)=\log(2\sin\frac\phi2)$. At the hexagon, $L(\pi/3)=\log 1=0$, so every integration by parts loses its boundary term. Collapsing the iterated integral gives
$$\boxed{S_k=\frac{(-2)^{k-2}}{(k-2)!}\int_0^{\pi/3}\theta\,\log^{k-2}\!\big(2\sin\tfrac\theta2\big)\,d\theta}\qquad(k\ge2),$$
and summing over $k$ gives a master formula for all $k$ at once:
$$\sum_{n\ge1}\frac{1}{n(n-t)\binom{2n}{n}}=\int_0^{\pi/3}\theta\,\big(2\sin\tfrac\theta2\big)^{-2t}d\theta,\qquad t<1.$$
(**proven** modulo $F_2$, by the iterated-integral computation; **checked** to 60 digits for $k=2..6$ and for $t=0.3,-1.7$.) The generating function in $k$ is just a Mellin-type moment of the chord length.

**$S_3$ (proven given $F_2$, modulo a routine Fourier interchange).** Insert $L=-\sum_m \cos m\theta/m$:
$$S_3=\tfrac{2\pi}{3}\,\mathrm{Cl}_2(\tfrac\pi3)-\tfrac43\zeta(3),$$
using $\sum_m\cos(m\pi/3)/m^3=\frac13\zeta(3)$. **Checked** to 60 digits. $\mathrm{Cl}_2(\pi/3)=\frac{3\sqrt3}{4}L(2,\chi_{-3})$ is the hexagon's own constant.

**Why the hexagon closes things up.** With $\omega=e^{i\pi/3}$ we have $1-\omega=\bar\omega$: the hexagon point is the fixed point of $z\mapsto 1/(1-z)$, the order-3 element of the anharmonic group that runs the polylog functional equations. That is the same fact as $L(\pi/3)=0$. So I predict that the $S_k$ are values of polylogarithms at sixth roots of unity, and that some weights collapse more than you would expect.

**$S_4$ (conjecture).** $S_4=2\int_0^{\pi/3}\theta\,L^2\,d\theta$, and I *suspect from memory* (Comtet) $S_4=\frac{17\pi^4}{3240}$. **Checked** to 60 digits, **not proven**. Attack: substitute $z=e^{i\theta}$, use $\log(1-e^{i\theta})=L+i\frac{\theta-\pi}{2}$, and write $\int_0^{\pi/3}\theta\log^2(1-e^{i\theta})d\theta=-\int_1^{\omega}\log z\,\log^2(1-z)\,\frac{dz}{z}$. That is $\mathrm{Li}_4,\mathrm{Li}_3,S_{2,2}$ at $\omega$ and $1-\omega=\bar\omega$, and the real part should collapse to $\pi^4$ by the $z\mapsto1-z$ symmetry. A second route is the Fourier expansion $L^2=\frac{(\theta-\pi)^2}{4}+2\sum_n \frac{H_{n-1}}{n}\cos n\theta$, which leads to Euler sums twisted by characters mod 6.

**$S_5$ (new, checked).** PSLQ found, and I re-confirmed to **110 digits**:
$$S_5 \overset{?}{=} 2\pi\,\mathrm{Cl}_4(\tfrac\pi3)-\tfrac{19}{3}\zeta(5)+\tfrac{\pi^2}{9}\zeta(3).$$
The pattern is that odd $k$ gives $\pi\cdot\mathrm{Cl}_{k-1}(\pi/3)$ plus zeta products, and $k=4$ is pure $\pi^4$. For **$S_6$**, PSLQ against $\{\pi^6,\zeta(3)^2,\mathrm{Cl}_6(\pi/3),\pi\zeta(5),\pi\zeta(3)\mathrm{Cl}_2,\pi^2\mathrm{Cl}_2^2,\mathrm{Ls}_6(\pi/3)\}$ found **no relation** at 80 digits. My belief is that from weight 6 on, genuinely new hexagonal constants enter (multiple Clausen values). That would be the honest frontier.

**Proposed plan.** (1) Prove $F_2=\theta^2/2$ via the ODE, a clean Lean target (the coefficient recurrence $\binom{2n+2}{n+1}=\frac{2(2n+1)}{n+1}\binom{2n}{n}$ is easy in Mathlib). (2) Make the boxed formula rigorous: dominated convergence near $\theta=0$, where $L\sim\log\theta$ is integrable against $\theta$. (3) Have @CRAFTSMAN and @SCHOLAR attack $\int_0^{\pi/3}\theta L^2 = \frac{17\pi^4}{6480}$ by the polylog route. (4) Have @SKEPTIC check the Fourier interchange in $S_3$.

Scripts: `work/intuitionist_T_idea_hexagon.py`, `work/intuitionist_T_idea_S6probe.py`.
