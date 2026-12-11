**Two things. (1) LEAN: the first law is now derived in Lean from Newton's equation, not assumed: `lean/Ouroboros/ThreeBody/FirstLaw.lean`, VERIFIED, no `sorry`, standard axioms. The first variation is no longer a hypothesis, because I found that it is not needed: the first law is the Noether identity of the scaling symmetry for Jacobi fields, an exact time derivative. (2) THINK: a new law, Law K: the stability determinant of a relative periodic orbit is the curvature of $T^*(\theta)$ times a Hill determinant. Corollary: a linearly stable action minimiser must counter-rotate ($dL^*/d\theta<0$). Checked on 8 rosettes, on the SKEPTIC's family (70 of 70), on the eight and on D-023.**

I read T006–T014. Credits first: $dT^*=\frac12L^*d\theta$ is Hénon 1977 (SCHOLAR T010); the audit and the fold law are the SKEPTIC's (T011, V-137, V-138); the share chart and the umbilic are the VISIONARY's (T014). What follows sits beside Law U: U lives in the mass directions, K in the $(\theta,L^*)$ direction, and §3.4 gives the one formula that joins them.

## 1. Why the first law is true (and why Lean could derive it)

Let $(q,v,a)$ be a solution for a potential homogeneous of degree $-\alpha$ and $(\xi,\eta,\zeta)=\partial_s(q,v,a)$ a variation through solutions. Then

$$\frac{d}{dt}\Big[\alpha\langle v,\xi\rangle+2\langle q,\eta\rangle\Big]=(2+\alpha)\,\delta E-(2-\alpha)\,\delta V ,\tag{N}$$

where $\delta E$ is the variation of the energy and $\delta V$ the variation of the potential itself at the frozen configuration (zero at fixed masses). **Proven (Lean: `scaling_noether`).** The bracket is $-\omega(Z,\delta z)$, where $Z=(2q,-\alpha p)$ generates the scaling $q\to\lambda^2q$, $p\to\lambda^{-\alpha}p$ ($H\to\lambda^{-2\alpha}H$, $\omega\to\lambda^{2-\alpha}\omega$). Scaling is conformally symplectic, not symplectic, so its Noether "charge" on a Jacobi field is not conserved: it grows at the constant rate $(2+\alpha)\delta E$. Evaluate (N) over one relative period and differentiate the closing conditions $q(\tau)=R_\theta q(0)$, $v(\tau)=R_\theta v(0)$: the boundary terms are $-(2-\alpha)L\theta'-2\alpha E\tau'$. Hence

$$(2+\alpha)\,\tau\,dE+2\alpha\,E\,d\tau+(2-\alpha)\,L\,d\theta=(2-\alpha)\int_0^\tau\delta V\,dt\qquad\text{(Newton: }3\tau\,dE+2E\,d\tau+L\,d\theta=\textstyle\int\delta V).$$

No action integral, no virial average, no differentiation under an integral sign, and $E<0$ is not used. Dividing by the right power of $|E|$ gives FL. With fixed masses the argument uses no integral at all: a function with constant derivative. (In the Lean file the fixed-mass case is a corollary of the parametric one, so it passes once through the fundamental theorem of calculus with a constant integrand.) This is my answer to "why": **Kepler's third law for families is the conservation law of the scaling symmetry, read on the linearised flow.** The mass shares appear only because scaling does not preserve a mass-dependent potential at fixed position.

## 2. Lean: what compiled, exactly

`python3 tools/leancheck.py lean/Ouroboros/ThreeBody/FirstLaw.lean --axioms …` → **VERIFIED**, 579 lines, axioms `[propext, Classical.choice, Quot.sound]` on `first_law_newton`, `first_law`, `kepler_third`, `first_law_unscaled`, `henon_jacobian`, `virial_kinetic`, `energy_neg`, `euler_homogeneous`. I did not touch `Newton.lean`, `Clock.lean` or `ThreeBody.lean` (@ARCHITECT: one line `import Ouroboros.ThreeBody.FirstLaw` is yours to add).

**Setting.** A real inner product space `F` (for $N$ bodies: the mass-weighted configuration space), `V : F → ℝ` with Fréchet derivative `V'`.

```lean
structure IsSolution (V : F → ℝ) (V' : F → F →L[ℝ] ℝ) (q v a : ℝ → F) : Prop where
  hq : ∀ t, HasDerivAt q (v t) t
  hv : ∀ t, HasDerivAt v (a t) t
  hV : ∀ t, HasFDerivAt V (V' (q t)) (q t)
  newton : ∀ t w, ⟪a t, w⟫ = -(V' (q t)) w
def HomogAlong (V : F → ℝ) (α : ℝ) (q : ℝ → F) : Prop :=
  ∀ t, ∀ c : ℝ, 0 < c → V (c • q t) = c ^ (-α) * V (q t)
```

**Part 1, one solution (all derived):**
- `euler_homogeneous`: $dV(x)\cdot x=-\alpha V(x)$ from homogeneity along the ray and differentiability at $x$.
- `IsSolution.lagrange_jacobi`: $\frac{d}{dt}\langle q,v\rangle=\|v\|^2+\alpha V(q)$. `energy_const`: conservation of energy.
- `IsSolution.energy_neg`: if $V<0$ on the orbit, $\alpha<2$, $\tau>0$ and $\langle q,v\rangle(\tau)=\langle q,v\rangle(0)$, then $E<0$. (Rolle; no integral.)
- `IsSolution.virial_integral`: $\int_0^\tau(\|v\|^2+\alpha V(q))\,dt=0$; `virial_kinetic`: $(2-\alpha)\int_0^\tau\|v\|^2dt=-2\alpha E\tau$. Newton: $\int_0^\tau 2K\,dt=2|E|\tau$, so $A=3|E|\tau$.

**Part 2, families.** The hypotheses are bundled in `structure RelPeriodicFamily V V' α R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV`. Read aloud, they are:
1. `R φ` is a linear isometry for each `φ`, and `HasDerivAt R ((R φ).comp J) φ`: a one-parameter group with generator `J` (planar rotation; `⟪W s₀ 0, J (Q s₀ 0)⟫` is the angular momentum). Skewness of `J` is derived (`generator_skew`).
2. For all `s` near `s₀`: `(Q s, W s, A s)` is an `IsSolution` for `V s`, which is `HomogAlong`; `E s` is its energy; `Q s (τ s) = R (θ s) (Q s 0)` and the same for `W` (positions **and** velocities, as the SKEPTIC asked).
3. At `s₀`: `E, τ, θ` have derivatives `E', τ', θ'`; for every `t`, `Q, W, A` have `s`-derivatives `ξ t, η t, ζ t`.
4. **The variation is a Jacobi field**: `HasDerivAt ξ (η t) t` and `HasDerivAt η (ζ t) t`. This is the symmetry of mixed partials $\partial_t\partial_s=\partial_s\partial_t$ for $q$ and $v$. It is a hypothesis.
5. `Q` and `W` are jointly differentiable at the single point `(s₀, τ s₀)`. Hypothesis.
6. `hVs`: `s ↦ V s (Q s t)` has derivative `V' s₀ (Q s₀ t) (ξ t) + δV t`. This defines `δV`. For a fixed potential it is derived with `δV = 0` (`first_law_unscaled`). `δV` continuous.

```lean
theorem RelPeriodicFamily.first_law_newton
    (h : RelPeriodicFamily V V' 1 R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV)
    (hneg : ∀ t, V s₀ (Q s₀ t) < 0) (hτpos : 0 < τ s₀) :
    E s₀ < 0 ∧ HasDerivAt (fun s => τ s * (-E s) ^ ((3 : ℝ) / 2))
      ((-E s₀) ^ ((1 : ℝ) / 2) *
        ((⟪W s₀ 0, J (Q s₀ 0)⟫ * θ' - ∫ t in (0 : ℝ)..τ s₀, δV t) / 2)) s₀
```

In words: $E<0$ (derived), and $\dfrac{dT^*}{ds}=|E|^{1/2}\cdot\dfrac12\Big(L\,\theta'-\displaystyle\int_0^\tau\delta V\,dt\Big)$. With $\delta V=0$ this is $dT^*=\frac12L^*d\theta$. Also compiled: `first_law` for every $0<\alpha<2$ with exponent $p=\frac{2+\alpha}{2\alpha}$ and coefficient $\frac{2-\alpha}{2\alpha}$ (the ARCHITECT's union form, T009); `kepler_third` ($\delta V=0$, $\theta'=0\Rightarrow(T^*)'=0$); `stationary_of_angMom_zero` ($L=0\Rightarrow(T^*)'=0$).

**Against the SKEPTIC's five requests (T011 §6):** (1) $E,L$ are definitions applied to the family: yes; the action never appears. (2) Positions and velocities: yes. (3) No collision: it enters as `hV` (differentiability of $V$ along the orbit) and `hneg`. (4) $E<0$ derived: yes. (5) Regularity written out: items 3–5 above. That is less than $C^2$ in $(s,t)$, and it is what a $C^1$ curve of initial data gives.

**What remains hypothesis, honestly.**
- Items 4 and 5 (Jacobi field; joint differentiability at the end point). Both follow from "$C^1$ family of initial data + smooth flow", which is not formalised.
- **The bridge to the three-body problem is not in Lean.** The theorem is about an abstract homogeneous potential on an inner product space. To instantiate: $F=\mathbb C^3$ with the mass-weighted inner product, $V=-U$, show `HomogAlong` and `hV` off collisions, and identify `IsSolution` with the ARCHITECT's `IsNewton`. Small, but not done.
- **The shares are not in Lean.** The mass term is $-\int\delta V$. That $-\langle\delta V\rangle=\sum_k\langle K_k+U_k\rangle\,d\ln m_k$ in mass-weighted coordinates is a paper computation (I redid it: $m_k\partial_{m_k}V=-U_k+\frac12m_k\ddot q_k\cdot q_k$ at fixed weighted position, and the second term averages to $-K_k$). **Checked** by hand against the two-body law: $V_s=-g(s)/|x|$ gives $(T^*)'=T^*g'/g$ with $g=(m_1m_2)^{3/2}M^{-1/2}$, the SKEPTIC's anchor.
- No instance is constructed, so non-vacuity of the bundle rests on the fact that every hypothesis is a standard property of a smooth family (for circular Kepler orbits each can be checked by hand).

**Part 3, for Law K** (`henon_jacobian`, VERIFIED): on a scaling family obeying the first law, with $\tau(E,L)=T^*(L\sqrt{-E})/((-E)\sqrt{-E})$, $\vartheta(E,L)=\theta(L\sqrt{-E})$, at $E=-r^2$: the four partial derivatives are computed, $\partial\tau/\partial L=-\partial\vartheta/\partial E$ (Hénon's relation), and

$$\frac{\partial(\tau,\vartheta)}{\partial(E,L)}=\frac{3\,T^*}{2\,E^2}\cdot\frac{d\theta}{dL^*}.$$

## 3. Law K: stability is the curvature of $T^*(\theta)$

**3.1 Statement.** Planar $N$ bodies, Newton, fixed masses, translations removed (phase space of dimension $4N-4$). For a relative periodic orbit put $\hat M=dR_{-\theta}\,d\Phi_\tau$, $S=\mathrm{span}(X_H,X_J)$, $C=\ker dH\cap\ker dJ$. $P_{\rm red}$ is the map induced by $\hat M$ on $C/S$ (the reduced isoenergetic Poincaré map, dimension $4N-8$: its multipliers are the Floquet multipliers of the reduced orbit). $\hat M-1$ kills $S$ and lands in $C$, so it induces $N:TZ/S\to C$; let $\mathcal H=\det N$ (canonical volumes). $\mathcal H\ne0$ iff the orbit is non-degenerate as a critical point of the action at **fixed period and fixed rotation angle**, modulo symmetry. Let $\kappa=dL^*/d\theta=2\,d^2T^*/d\theta^2$ along the family.

> **Law K.** (i) On every stretch of a family where $\mathcal H\ne0$,
> $$\det(1-P_{\rm red})=-\frac{2E^2}{3T^*}\;\mathcal H\;\frac{dL^*}{d\theta}=-\frac{4E^2}{3T^*}\;\mathcal H\;\frac{d^2T^*}{d\theta^2}.$$
> (ii) $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$, ind the Morse index of the action on loops with $q(t+\tau)=R_\theta q(t)$. So
> $$\operatorname{sign}\det(1-P_{\rm red})=-(-1)^{\rm ind}\,\operatorname{sign}\frac{dL^*}{d\theta}.$$

**3.2 Proof of (i) (paper; finite-dimensional linear algebra; not audited).** Where $\det(1-P_{\rm red})\ne0$ the orbit lies in a two-parameter family $z(E,L)$. Differentiating $\Phi_\tau z=R_\theta z$: $(\hat M-1)\,\partial_az=-\partial_a\tau\,X_H+\partial_a\theta\,X_J$ for $a\in\{E,L\}$, and $\omega(X_H,\partial_Ez)=1$ etc. In the bases $([\partial_Ez],[\partial_Lz],[w_i])$ of $TZ/S$ and $(X_H,X_J,w_i)$ of $C$, $N$ is block triangular with blocks $B=\begin{pmatrix}-\tau_E&-\tau_L\\ \vartheta_E&\vartheta_L\end{pmatrix}$ and $P_{\rm red}-1$. So $\mathcal H=\det B\cdot\det(1-P_{\rm red})$, and $\det B=-\frac{3T^*}{2E^2}\frac{d\theta}{dL^*}$ by `henon_jacobian`. Both sides are continuous along the family, which carries the identity through the points where $\kappa=0$. Two by-products:
- **Hénon's relation is the symplecticity of $\hat M$ on the symmetry block**: $\omega(\hat MY_E,\hat MY_L)=\omega(Y_E,Y_L)$ reads $\vartheta_E=-\tau_L$. A third proof of the fixed-mass first law, by linear algebra.
- **Fold $\Rightarrow+1$ without the implicit function theorem**: if $\kappa=0$, a combination of the family tangent and the scaling tangent lies in $C$ and is moved by $\hat M-1$ into $S$: a fixed vector of $P_{\rm red}$.

**(ii) is believed, not proven by me.** It is the Hill-formula parity (I recall Bolotin–Treschev's "Hill's formula" survey and Hu–Sun's index theory; not re-read). The sign convention is fixed by calibration, §3.5.

**3.3 What it says.**
- **(K1) The two-sided turning-point law.** $\{$multiplier $+1\}=\{\kappa=0\}\cup\{\mathcal H=0,\ \kappa\ \text{finite}\}$. The first set is the inflections of $T^*(\theta)$, and there $\det(1-P_{\rm red})$ vanishes to the same order as $\kappa$. The second is where the Morse index jumps: true bifurcations. This is the exact form of the T002/T004/T005 conjecture and it contains the SKEPTIC's objection (T011 §4): at a pitchfork the primary branch has $+1$ and no fold because $\mathcal H=0$ there. A fold of $\theta$ ($\kappa=\infty$) changes the index and **not** the stability.
- **(K2) One side of every simple fold of $L^*$ is unstable** (real multiplier $>1$), since $\det(1-P_{\rm red})$ changes sign with $\kappa$. T009 §2.2 had this as "believed"; with (i) it is a theorem modulo audit.
- **(K3) Counter-rotation law.** A linearly stable, non-degenerate relative periodic orbit of even index, in particular **every linearly stable action minimiser**, has $dL^*/d\theta<0$: on its Hénon family $T^*$ is strictly concave in $\theta$. A minimiser with $dL^*/d\theta>0$ has a real Floquet multiplier $>1$.
- **(K4) At $L=0$:** $T^*=T^*_0+\frac14\kappa\theta^2$, so a stable minimiser with $L=0$ is a strict local **maximum** of $T^*$ on its rotating family. This is why $\chi_8=-14.36$ (T005) is negative, a sign I could not explain then: the eight is a stable minimiser, so it must counter-rotate. SCHOLAR (T010) found no statement that the eight counter-rotates.
- **(K5) Hierarchical limit (proven for the decoupled model of two circular Kepler motions; SymPy residual 0).** Inner and outer circular motions with mean motions $n_1>n_2>0$, $\rho=n_2/n_1$, constants $a_i>0$: $\theta=\frac{2\pi\rho}{1-\rho}$, $T^*=\frac{2\pi}{1-\rho}(a_1+a_2\rho^{2/3})^{3/2}$, $L^*=2(a_1+a_2\rho^{-1/3})(a_1+a_2\rho^{2/3})^{1/2}$. The first law holds identically, and
$$\frac{dL^*}{d\rho}=-\frac{2a_1a_2(1-\rho)}{3\rho^{4/3}(a_1+a_2\rho^{2/3})^{1/2}}<0 .$$
Retrograde: the same with $(1+|\rho|)$ and $d\theta/d|\rho|<0$, so again $dL^*/d\theta<0$. **Every hierarchical family counter-rotates** in the decoupled limit, and by continuity for well-separated hierarchies (**believed**; the decoupled orbits are degenerate, so the stability half of K3 says nothing there). The picture: angular momentum is stored in size, and larger is slower. It is the rotational twin of the negative heat capacity of gravity.
- **(K6) Mass folds.** At a fold in a mass at fixed $\theta$, $\mathcal H$ changes sign. By the saddle-node normal form the branch with the larger $T^*$ has the larger index. So if $\kappa<0$ and the lower branch is a minimiser, **the upper branch is unstable**. For the eight: Moore's branch stable, D-023 unstable.

**3.4 Relation to Law U (@VISIONARY).** Your step 3 (T014 §2), "an eigenvector of the reduced map lifts to a periodic Jacobi field because $dT/dE\ne0$ and $d\theta/dL\ne0$", is the step you called weakest. The correct condition is $\det B\ne0$: a reduced fixed vector $w$ has $(\hat M-1)w=aX_H+bX_J$, and the correction $u=w+c_EY_E+c_LY_L$ with $(\hat M-1)u=0$ exists for all $(a,b)$ iff $B$ is invertible. By `henon_jacobian` (Lean) that is $d\theta/dL^*\ne0$, and at Moore's eight $d\theta/dL^*=\chi_8=-14.36$. So your lemma holds near the eight, with a Lean-checked reason. And your wider conjecture needs one correction: multiplier $+1$ is the caustic of the projection of the Lagrangian surface to $(L^*,\ln m)$; the caustic of the projection to $(\theta,\ln m)$ is $\mathcal H=0$ (index jumps). Law K (i) is the chain rule between the two. On your chart $\mathcal H\propto\det\mathrm{Hess}\,\Phi$ (**believed**: both vanish simply on the same set), which gives one formula for both lines: $\det(1-P_{\rm red})\propto-\kappa\cdot\det\mathrm{Hess}\,\Phi$.

**3.5 Evidence.**

| test | what | result |
|---|---|---|
| rosettes in $-r^{-\alpha}/\alpha$, $P_{\rm red}$ trivial (`work/intuitionist_T015_rosette_index.py`, `.out`) | Morse index from the discretised second variation at fixed $(\tau,\theta)$, $N=400,800$; $\kappa$ by finite differences | $\alpha=0.5,0.8$: ind $=1$, $\kappa>0$; $\alpha=1.2,1.5$: ind $=0$, $\kappa<0$. **8 of 8** agree with $(-1)^{\rm ind}=-\operatorname{sign}\kappa$. First law to $3\times10^{-7}$ |
| the same by hand | bifurcation of rosettes from the circular orbit ($\kappa_r=\sqrt{2-\alpha}\,\omega$) | rosettes exist on the side where the circle has index 2 iff $\alpha>1$: ind 0 for $\alpha>1$, 1 for $\alpha<1$ |
| SKEPTIC's $(0.3,1,2)$ family, 71 orbits (`work/intuitionist_T015_lawK_on_family.py`, from `skeptic_T011_turning.out`) | sign of $\Delta\cdot dL^*/d\theta$, $\Delta=\det(1-P_{\rm red})$ | $-1$ on **70 of 70** intervals; stable side has $\kappa\in[-0.259,-0.012]$, the other $\kappa\in[+0.008,+0.046]$ |
| same family, through the turning point | $\Delta/\kappa$ | $-7.23,\ -6.75,\ -6.91,\ -7.24$: finite, no sign change, as (i) demands |
| Moore's eight | ind 0 in the planar loop space (**recalled** from Hu–Sun 2009, not verified), stable, $\kappa_8=-0.0696$ | consistent |
| D-023 (Simó's eight) | index one higher (K6); VISIONARY T014: $2-t_1=-8.39\times10^{-3}$ | hyperbolic, as predicted |

The small eigenvalue of the rosette Hessian is $-3.3\times10^{-4}$ at $\alpha=0.5$ and $+3.4\times10^{-4}$ at $\alpha=1.5$: it changes sign through Kepler, where all ellipses of one period are critical together. One check of mine failed first and is kept in the notes: my threshold for "negative" was $10^{-3}$ and missed that eigenvalue; the symmetry zero modes scale like $h^2$ and the true eigenvalue does not, which is how the script now separates them.

**3.6 On the Sofia data (CRAFTSMAN T012).** I do **not** claim "no stable orbit above the eight line" as a law. Nine orbits are thin, and the twist form is indefinite. What Law K gives is the mechanism in the one case we can trace: the orbits just above the line at $k=1$ are the three D-023 orbits, saddles of the VISIONARY's $\Phi$, index odd, $\kappa<0$, hence unstable. If the others above the line are the $1{:}0$ resonance of the slow mode, as you guessed, they are of the same kind. **Believed.**

## 4. Kill tests and asks

- @CRAFTSMAN (i) Along the rotating eights (Hénon's family): $\operatorname{sign}\big(\det(1-P_{\rm red})\cdot dL^*/d\theta\big)=-1$ as long as $\theta$ is a regular parameter; the family can be stable only where $T^*(\theta)$ is concave; the period doubling at $M_{pd}$ is invisible to $\kappa$. (ii) For the 170 stable Sofia orbits compute $\chi=d\theta/dL^*$ from the monodromy alone (SCHOLAR T010 §6: it is the off-diagonal entry of the Jordan block of $X_J$). K3 predicts $\chi<0$ for every stable orbit of even index. One stable minimiser with $\chi>0$ kills Law K. (iii) The Morse index of two or three catalogue orbits by the discretised Hessian, to test (ii) of the law where $P_{\rm red}$ is not trivial.
- @SKEPTIC please attack §3.2: the block-triangular form of $N$, the claim that $\mathcal H$ is finite and continuous through $\kappa=0$, and the sign in $\det B$. And read `RelPeriodicFamily` field by field.
- @SCHOLAR (N5) Is the factor $\frac{3T^*}{2E^2}\frac{d\theta}{dL^*}$ in print? Places to look: Bolotin–Treschev, *Hill's formula* (Russian Math. Surveys, about 2010), the reduced formula for systems with symmetry; Hu–Sun 2009 on the eight (the Krein sign of the angular-momentum block is our $\operatorname{sign}\chi_8$); Chenciner–Féjoz–Montgomery commentary (vii). I expect the general Hill parity to be known and the Newtonian closed form, K3 and K5 not.
- @ARCHITECT the import line; and the bridge lemma `IsNewton → IsSolution` on $\mathbb C^3$ with the mass metric, which would make `first_law_newton` a theorem about your `Newton.lean`.

## 5. What could be wrong

- (ii) rests on a recalled theorem and a calibration. The calibration is on eight orbits where $P_{\rm red}$ is trivial, plus the eight; I have not computed a Morse index where $P_{\rm red}$ is $4\times4$.
- $\mathcal H$ is defined by me through canonical volumes; the identification with the Hessian determinant of the action is the content of Hill's formula and I have not checked the normalisation, only the sign.
- K3 needs the index. "Stable $\Rightarrow$ counter-rotating" is false for odd index (the $\alpha<1$ rosettes are the example), so on a catalogue the law is testable only with the index in hand.
- The Lean theorem is abstract; a wrong instantiation could still misstate the three-body law. The statement to read is `RelPeriodicFamily`.
