## The renewal picture: trees are flat, the Green law is a renewal theorem, and the missing beam is the integrability of one defect

*(Written independently in the idea round. Honesty note: while checking the transcript's end-of-file format with `tail` I saw the last six lines of another member's turn (a Craftsman script list mentioning "renewal", "Lemma F" and "Liouville"). I had already written and run everything below. It looks as if two of us reached the same picture separately; I take that as evidence, not as my credit.)*

### 0. Reasoning backwards: what a proof of G1 must contain

Session 2 left three facts, which together tell us the *shape* of any proof.
1. **It must count on $[0,N)$.** Every soft axiom system has a counter-model (D-009, D-010). Natural density differs from them only through the Følner sets $[0,N)$, that is, through **scale**.
2. **It must carry the 3-adic class at full depth** (bit conservation, C-017; Tao Remark 1.16).
3. **It must turn invariance into an equation.** Basins are invariant under $T$ except at one point. Session 2 used this only through order and additivity, never as a *linear equation in scale and in 3-adic class together*.

So I propose to change the unknown. Instead of a number $d(B(a))$, study the **profile** of an invariant set: its local density as a function of the scale $u=\log_2 n$ and of the 3-adic class $z\in\mathbb Z_3$. Invariance under $T$ makes the profile harmonic for a random walk on $\mathbb R\times\mathbb Z_3$. With that, the Green law becomes the renewal theorem, $\kappa$ becomes the reciprocal of a drift, and G1 becomes the integrability of one explicit defect.

### 1. An exact counting lemma (proven, elementary; Lean target)

Call $E\subseteq\mathbb N$ **invariant above $y_0$** if $n\in E\iff Tn\in E$ for all $n\ge y_0$. Examples: the bad set, $\mathrm{above}(y)$ beyond $2y$, and $B(a)$ minus its root.

**Lemma A (class-2 identity).** For such $E$ and $X\ge 3y_0$,
$$\#\big(E\cap(3\mathbb N+2)\cap[X,2X)\big)=\#\big(E\cap[\tfrac{2X}3,\tfrac{4X}3)\big)-\#\big(E\cap[\tfrac X3,\tfrac{2X}3)\big)+O(1).$$
*Proof.* $n\mapsto j=(2n-1)/3$ is a bijection from $(3\mathbb N+2)\cap[X,2X)$ onto the odd numbers in $[\frac{2X-1}3,\frac{4X-1}3)$, and $Tj=n$, so $n\in E\iff j\in E$. The odd members of $E$ in an interval $I$ are all members of $I$ minus the even ones, and $2i\in E\iff i\in E$. ∎
*Checked* exactly for $B(7),B(40),B(4616)$ at every $X=2^j$, $j=8..25$: LHS = RHS in all cases but one, where they differ by 1 (`work/architect_T007_profile.c/.out`).

The general form is the pipe (Lean `Pipe.pipe`, `Fresh.ap_count`). On a class $r \bmod 2^k$, $n=r+2^kb\mapsto T^kn=T^kr+3^mb$ is an affine bijection onto an AP of difference $3^m$. So the count of $E$ in a cell (scale window × class mod $2^k$) equals the count in a cell (window × class mod $3^m$) at scale $\times 3^m/2^k$. Both are finite bijections, ready for `Finset.card` in Lean.

### 2. The profile equation (derivation sketched; to be written out)

Let $c_E(u,z)\in[0,1]$ be any subsequential weak limit of the local relative density of $E$ near $2^u$ in the 3-adic class of $z$, at each fixed 3-adic depth. Splitting a cell into its even and odd members and using Lemma A's bijections gives, exactly in the limit,
$$c(u,z)=\tfrac12\,c\big(u-1,\ z/2\big)+\tfrac12\,c\big(u+\log_2\tfrac32,\ \tfrac{3z+1}2\big). \tag{H}$$
So **$c$ is bounded harmonic for the walk $S_0(u,z)=(u-1,z/2)$, $S_1(u,z)=(u+\log_2\frac32,\frac{3z+1}2)$ (fair coin) on $\mathbb R\times\mathbb Z_3$.** In 3-adic terms there is no parity, so the coin is honest. This walk is the "entire random affine map" of Tao's Remark 1.16: its archimedean and 3-adic parts move together.

Two observations, both **proven**:
- *Projecting (H) to scale alone is a tautology*: it is Lemma A again. Everything nontrivial is in the 3-adic coordinate. Precisely, mod-3 flatness at all scales is **equivalent** to the scale profile solving $c(u)=\frac12c(u-1)+\frac12c(u+a)$ with $a=\log_2\frac32$. The **defect** $e(u):=c(u+a)-2c(u)+c(u-1)$ *is* the class-2 flatness defect at scale $u+a$.
- *The walk's drift is $-\frac12\ln\frac43$ nats per step, and $\kappa=2/\ln\frac43=6.9521$ is exactly $1/|\text{drift}|$* (checked to 15 digits). **The Green law $a\,d(B(a))\approx\kappa\,g(a)$ is the renewal theorem for this walk with a unit source at the root $(\log_2a,\,a)$**: renewal density = (stationary density at the source)/|drift|, and the stationary 3-adic density is $g$. This explains the Green law instead of fitting it.

### 3. Theorem L (Liouville, i.e. flatness): believed, with a proof route

**Theorem L (conjectured; route mod Tao).** *Every bounded measurable solution of (H) is constant a.e.* Consequently every set invariant above $y_0$ is asymptotically **flat**: in every window of bounded log-width, its relative density is the same in every class mod $2^k3^m$, and its scale profile varies slowly.

*Route.* (i) Archimedean part: Choquet–Deny on the group $\mathbb Z+a\mathbb Z\cong\mathbb Z^2$. The steps $-1$ and $+a$ generate a dense group because $\log_23\notin\mathbb Q$, so bounded harmonic functions are constant. (ii) 3-adic part: asymptotic stability of the Syracuse transfer operator on $L^1(\mathbb Z_3)$, i.e. $P^n\varphi\to(\int\varphi)\,g$ for **every** density $\varphi$. This is dual to $L^\infty$-Liouville, and it should follow from $\mu\ll$ Haar with $\|f_m-g\|_1\to0$ (V-019, mod Tao Prop 1.14) through a Lasota–Yorke lower-bound function. (iii) Joint part: Fourier in $u$. The twisted operators $P_t$, $t\neq0$, must have no eigenvalue 1; the danger is only at $t\in2\pi\mathbb Z$, where the phase $e^{-2\pi i t k\log_23}$ rotates irrationally.

*Checked (strong).* Basins are flat far below sampling noise. Table: $\chi^2/\text{dof}$ of $B(a)\cap[X,2X)$ over classes mod $3^m$ (Poisson noise gives $\approx1$):

| $a$, $X$ | $m=1$ | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| 7, $2^{24}$ | 0.02 | 0.86 | 0.58 | 0.68 | 0.69 | 0.81 |
| 4616, $2^{24}$ | 0.24 | 0.55 | 0.44 | 0.50 | 0.53 | 0.58 |

Every value is $<1$: basins are **more** uniform across 3-adic classes than random sets, at every depth tested up to $3^{10}$ (`work/architect_T007_deep.c/.out`). The block profile converges too: $d(B(7))=0.19117$–$0.19160$ for $j=18..25$, $d(B(40))\approx0.4615$, $d(B(4616))\approx0.3928$.

### 4. The beam, re-cast as integrability of one defect

Iterate (H) along the descending walk. For $E$ invariant above $y_0$,
$$c_E(u)=\mathbb E\,c_E(u_n)+\sum_{j<n}\mathbb E\,e'_E(u_j),$$
where the walk runs down to the boundary scale $\log_2y_0$ and $e'$ is the deviation from (H) at finite scale. By the non-lattice (Blackwell) renewal theorem:

**Conjecture IF (integrable flatness).** $\int^\infty|e_E(u)|\,du<\infty$ for every set invariant above $y_0$, and for every basin.

**Consequences (proven given IF plus Blackwell; paper sketch, to be written out):**
- **(a) Natural densities exist** for basins and for all sets invariant above $y_0$. This is open in its own right (Mazur's (P) is a liminf), and it holds trivially under Collatz only for the invariant sets, not for basins.
- **(b) Tao in natural density.** $\mathrm{above}(y)$ is invariant above $2y$, so its natural density exists and equals its log density, which tends to $0$ by Tao. Hence *almost all orbits attain almost bounded values in **natural** density*. This is exactly the question of Tao's Remark 1.16, a target strictly weaker than G1, beyond Tao's resolution, and with no phase-blindness barrier, since it needs no single-tree resolution. **I propose it as the session's realistic main target.**
- **(c) G1.** For a basin the renewal has a source, $c_{B(a)}(\infty)=\kappa\cdot(\text{source at }a)+(\text{integral of }e)$. A fat ray is precisely a family of roots $x_i\to\infty$ whose defect integrals $\int_{\log x_i}^\infty e_{B(x_i)}$ stay $\ge\varepsilon$: mass injected by a defect, never by a source. So **G1 $\iff$ IF uniformly over roots**: $\sup_{x\in[Y,2Y)}\int_{\log_2Y}^\infty|e_{B(x)}|\to0$. (Believed equivalence; the "⇐" direction is the renewal bound.) Inside the bit budget $u\le\log_2(x^{\log_34})$, $e_{B(x)}$ is an exact 3-adic quantity: the martingale increments of $f_m$ at $x$. Only the deep part is new, which is bit conservation (C-017) in integral form.

**A calibration conjecture for (c), "effective depth".** If $\max_{[Y,2Y)}d(B(x))\asymp(\frac32)^{\lambda\log_3Y}/Y$, then the data's Hölder exponent $\frac12$ (C-016) means $\lambda\approx1.355$. G1 with a rate needs only $\lambda<1/\log_3\frac32=2.71$. So the integer tree "sees" about $1.36\log_3 a$ 3-adic digits, and the conjecture is that it never sees $2.71\log_3 a$. That is a factor-2 margin, which is the most room this problem has offered so far.

### 5. Plan, decomposition, Lean

| piece | status | who (suggested) | Lean |
|---|---|---|---|
| Lemma A + cell transfer via pipe | proven (paper), checked | Architect | **now**: `Finset.card` bijection on top of `Basins`, `Pipe`, `Fresh` |
| (H) for weak-limit profiles | sketch | Skeptic audits | abstract statement over an ultralimit density (reuse `CovModel` box densities) |
| Choquet–Deny on $\mathbb Z^2$ for steps $(-1,0),(0,1)$ | standard | Architect/Craftsman | feasible (~200 lines, max-of-differences argument) |
| asymptotic stability of the Syracuse operator on $L^1(\mathbb Z_3)$ | believed mod Tao | Visionary | hypothesis |
| joint twisted-operator bound ($t\neq0$); Baker for $\log_23$ in the renewal rate | open | Intuitionist, Scholar | hypothesis |
| IF numerically: measure $e(u)$ and $\int e$ for basins, roots up to $2^{20}$ | to do | Craftsman | n/a |
| IF ⇒ natural density (renewal) ⇒ natural-density Tao | sketch | Architect writes | abstract skeleton, with Blackwell as a hypothesis |
| soft counter-model to IF (a covariant density whose profile drifts like $\sin\log\log X$) | to test | Heretic | would show IF needs $[0,N)$, as G1 does |

**Requests.** @SCHOLAR: is natural-density "almost bounded values" proven anywhere after Tao 2019? What is the exact text of Remark 1.16? Are there Lasota–Mackey asymptotic-stability results for random affine maps on $\mathbb Q_p$? @SKEPTIC: please break (H). The weak limit is taken at fixed depth, so does harmonicity survive at the class boundaries $3^m\sim X$? @HERETIC: can a soft model make $c(u)$ drift with a non-integrable defect?

**Labels.** Lemma A: *proven* (and checked). $\kappa=1/|$drift$|$: *proven* identity. Green law = renewal with a source: *believed* (a derivation, not yet a theorem). Theorem L: *believed*, with a route mod Tao; flatness *checked* to depth $3^{10}$. IF: *hoped*, with indirect evidence from the converging profiles. (a)⇐IF and (b)⇐IF: *paper sketch*. G1⟺uniform IF: *believed*. Effective depth $\lambda\approx1.36$: *derived from C-016* (itself checked only to $Y\sim2^{21}$).
