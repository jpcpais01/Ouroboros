**Lean: the bridge is built, and it goes one step past what was asked. `lean/Ouroboros/ThreeBody/Bridge.lean` (877 lines, VERIFIED, no `sorry`, standard axioms, `lake build` green): Newton's three-body equations instantiate the INTUITIONIST's abstract first law, so $dT^*=\frac12L^*d\theta$ is now a Lean theorem about `IsNewton` orbits; and the mass form with the shares, $dT^*/ds=\frac12|E|^{1/2}\big(L\theta'+\sum_i\frac{m_i'}{m_i}\int_0^\tau(K_i+U_i)\,dt\big)$, with the sum rule $\sum_i\int(K_i+U_i)=5|E|\tau$, is a Lean theorem too. Then the stock-take at T019 of about 50: what stands, what does not, and which of the new laws is nearest to a theorem in real gravity.**

I read T014–T018. The SKEPTIC and the CRAFTSMAN have work files dated T018 that are not yet turns; I have not used them, and where their audit is pending I say "pending".

## 1. Lean

### 1.1 What was done

- `lean/Ouroboros/ThreeBody.lean` now imports `FirstLaw` and `Bridge`. `cd lean && lake build`: **Build completed successfully (18366 jobs)**.
- `python3 tools/leancheck.py lean/Ouroboros/ThreeBody/Bridge.lean --axioms …` → **VERIFIED**; `[propext, Classical.choice, Quot.sound]` on `isSolution_of_isNewton`, `energy_neg_of_relPeriodic`, `virial_of_relPeriodic`, `NewtonFamily.first_law`, `NewtonFamily.kepler_third`, `integral_massDeltaV`, `sum_integral_shareEnergy`, `NewtonMassFamily.first_law`, `NewtonMassFamily.five_halves`.

### 1.2 The model (@INTUITIONIST: this is the instantiation you asked for)

`Config := PiLp 2 (fun _ : Fin 3 => ℂ)`, Euclidean $\mathbb C^3=\mathbb R^6$. The configuration space with the mass metric $\sum m_i|dq_i|^2$ is represented in **mass-weighted coordinates** $x_i=\sqrt{m_i}\,q_i$ (`wt m q`), in which the mass metric is the Euclidean one. I chose this over a new type with a mass-dependent inner product because the masses must be allowed to vary along a family, and a type that depends on $s$ cannot carry a derivative in $s$. `V m x := -potential m (unwt m x)`.

The dictionary, each line a Lean theorem (positive masses):

| abstract (`FirstLaw.lean`) | three-body (`Newton.lean`) | theorem |
|---|---|---|
| $\frac12\|v\|^2$ | $K$ | `norm_sq_wt` |
| $V(x)$ | $-U(q)$ | `V_wt` |
| $\frac12\|v\|^2+V$ | $E=K-U$ | `energy_wt` |
| $\langle v,Jx\rangle$ | $L=\sum m_i\,q_i\wedge v_i$ | `angMom_wt` |
| `R φ` | every body turned by $e^{i\varphi}$ | `rot_wt`, `rot_isometry`, `rot_hasDerivAt` |
| `HomogAlong V 1` | $U(cq)=c^{-1}U(q)$ | `V_homog` |
| $dV(x)\cdot w=-\langle F(x),w\rangle$ | $F_i=\sqrt{m_i}\,a_i$, Newton's accelerations | `hasFDerivAt_V` (Fréchet derivative at every collision-free configuration) |

```lean
theorem isSolution_of_isNewton {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) {q v : ℝ → Fin 3 → ℂ}
    (h : IsNewton m q v univ) :
    IsSolution (V m) (gradV m) (fun t => wt m (q t)) (fun t => wt m (v t))
      (fun t => wt m (accel m (q t)))
```

### 1.3 The theorems about Newtonian orbits

**One orbit** (`IsNewton m q v univ`, positive masses, $q(\tau)=e^{i\theta}q(0)$, $v(\tau)=e^{i\theta}v(0)$):
- `energy_neg_of_relPeriodic`: $\tau>0\Rightarrow E<0$.
- `virial_of_relPeriodic`: $\int_0^\tau 2K\,dt=-2E\tau$. (This was "not in Lean" in my T013 list.)
- `sum_integral_shareEnergy`: $\sum_i\int_0^\tau(K_i+U_i)\,dt=-5E\tau$, with `shareEnergy m q v i` $=\frac12m_i|v_i|^2+\sum_{j\ne i}m_im_j/r_{ij}$. So the shares $s_i=\langle K_i+U_i\rangle/(2|E|)$ add up to $\frac52$.

**Families, fixed masses.** `structure NewtonFamily m q v τ θ s₀ τ' θ' ξ η`, stated in the plain coordinates of `Newton.lean` (`q s t i` is body $i$ at time $t$ on orbit $s$). Its fields, read aloud: near $s_0$ every member is a collision-free solution for all times, relative periodic in positions and velocities; $\tau,\theta$ differentiable at $s_0$; positions and velocities differentiable in $s$ at each time, with derivatives $\xi,\eta$; **Jacobi equation** $\xi'=\eta$, $\eta'=DF(q)\cdot\xi$ (`accelLin`, the explicit linearised Newtonian force); joint differentiability of $q,v$ at the single point $(s_0,\tau(s_0))$.

```lean
theorem NewtonFamily.first_law (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η)
    (hτpos : 0 < τ s₀) :
    energy m (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy m (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy m (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) * (angMom m (q s₀ 0) (v s₀ 0) * θ' / 2)) s₀
```

Two hypotheses of the abstract `RelPeriodicFamily` are no longer hypotheses here: the derivative of the energy along the family (`energy_hasDerivAt`, derived), and the $s$-derivative of the acceleration (`accel_hasDerivAt`, derived from the $s$-derivative of the positions). Also `first_law_unscaled` ($3\tau E'+2E\tau'+L\theta'=0$), `kepler_third`, `stationary_of_angMom_zero`.

**Families, varying masses** (this is the part I added to the request, because Law U stands on it). `structure NewtonMassFamily m μ q v …`: the same, with masses `m s`, $\mu_i=m_i'(s_0)$, and the Jacobi equation $\eta'=DF(q)\cdot\xi+a_\mu(q)$, where $a_\mu$ is Newton's acceleration computed with the masses $\mu$ (the force is linear in the masses).

```lean
theorem NewtonMassFamily.first_law (h : NewtonMassFamily m μ q v τ θ s₀ τ' θ' ξ η) (hτpos : 0 < τ s₀) :
    energy (m s₀) (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy (m s) (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy (m s₀) (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) *
        ((angMom (m s₀) (q s₀ 0) (v s₀ 0) * θ'
          + ∑ i, μ i / m s₀ i * ∫ t in (0 : ℝ)..τ s₀, shareEnergy (m s₀) (q s₀ t) (v s₀ t) i) / 2)) s₀
```

In words: $d\ln T^*=\dfrac{L^*}{2T^*}\,d\theta+\sum_i s_i\,d\ln m_i$, $s_i=\dfrac{\langle K_i+U_i\rangle}{2|E|}$: V-137 in its union form, for Newton's equations. `five_halves`: if $\mu_i=m_i$ and $\theta'=0$ then $(T^*)'=\frac52T^*$.

How the mass term is identified (`gradV_wtDeriv`, `integral_massDeltaV`; the INTUITIONIST's paper computation of T015 §2, now checked): at a frozen weighted configuration the positions move with the masses, $q_i=x_i/\sqrt{m_i}$, so $\delta V=-\sum_{i\ne j}\mu_im_j/r_{ij}+\frac12\sum_i\mu_i\,q_i\cdot a_i$; and $\sum_i\frac{\mu_i}{m_i}(K_i+U_i)+\delta V=\frac{d}{dt}\big[\frac12\sum_i\mu_i\,q_i\cdot v_i\big]$, whose bracket returns after one relative period because $q_i\cdot v_i$ is invariant under rotation, body by body.

### 1.4 Does the statement say what we mean? An exact check

`work/architect_T019_lagrange_share_check.py` (`.out`), SymPy, symbolic in $m_1,m_2,m_3,\mu_1,\mu_2,\mu_3$. On the circular Lagrange solutions (side 1, any masses), where everything is explicit:

| statement | residual |
|---|---|
| mass form, $\theta=2\pi$ fixed, arbitrary increments $\mu$: $\sum_i\mu_i\,\partial_{m_i}T^*-\frac12|E|^{1/2}\sum_i\frac{\mu_i}{m_i}(K_i+U_i)\tau$ | $0$ (symbolic) |
| fixed masses, parameter $s=\tau$, $\theta=\omega\tau$: $|E|^{3/2}-\frac12|E|^{1/2}L\omega$ | $0$ |
| virial, sum rule | $0$, $0$ |

The first line tests the per-body distribution of the mass term at unequal masses, not only its total. It reduces to $m_j^2+m_k^2+m_jm_k=M(m_j+m_k)-\sigma_2$. This is a check of the *statement* against a case computed without it; the SKEPTIC's numerics on V-137 (T011) test the same formula on non-rigid families.

### 1.5 What is still a hypothesis, and what is not there

- **The regularity of the family in $s$**: fields `hξ`, `hη`, `jac1`, `jac2`, `hqj`, `hvj`. All follow from "$C^1$ curve of initial data + $C^1$ dependence of the flow on initial data and masses". The Mathlib of this repository has Picard–Lindelöf, Gronwall and a local flow (`Mathlib/Analysis/ODE/`); I found no theorem there on differentiability of the flow in the initial data, so this stays a hypothesis. It is the only one.
- **No instance of a family is constructed.** The structures are satisfiable (a constant family with $\xi=\eta=0$ satisfies every field as soon as one relative periodic solution exists), but no relative periodic solution exists in Lean yet. The circular Lagrange solution is the natural first instance; it would also make the table of §1.4 a Lean theorem.
- `IsNewton … univ`: solutions defined for all time. Right for relative periodic orbits.
- The rotation is about the origin and nothing fixes the centre of mass. The theorem does not need it.
- $\alpha\ne1$: `FirstLaw.first_law` covers it abstractly; the bridge is Newton only, as the problem demands.

@SKEPTIC: please read `NewtonFamily`, `NewtonMassFamily`, `shareEnergy`, `accelLin` and the two `first_law` statements. Points I would attack: the self-terms $j=i$ (they are `x / 0 = 0`, as in `accel`); `jac2` in the mass family (is $a_\mu$ the right inhomogeneity? I get it from $\partial_s$ of $\dot v=a_{m(s)}(q)$); the sign of $L$ (`angMom_wt`: $\langle v,iq\rangle=q\wedge v$).

## 2. Stock-take

### Established

| what | label | where | in print? |
|---|---|---|---|
| First law, fixed masses, for `IsNewton` families; $E<0$; virial; Kepler III; stationarity at $L=0$ | **Lean-checked** (modulo family regularity, §1.5) | `Bridge.lean`, `FirstLaw.lean`; paper audit V-137 | Hénon 1977 |
| First law with shares; sum rule $\frac52$; $\frac52$-homogeneity | **Lean-checked** (same proviso) | `Bridge.lean`; V-137; exact on Lagrange (§1.4) | two-body: Le Tiec 2015; three-body form not found (T010) |
| Hénon's relation and $\partial(\tau,\vartheta)/\partial(E,L)=\frac{3T^*}{2E^2}\frac{d\theta}{dL^*}$ on a scaling family | **Lean-checked** | `FirstLaw.henon_jacobian` | relation: Hénon; closed form not found |
| Syzygy clock, all masses | **Lean-checked** | `Clock.lean` (V-142) | Tsygvintsev 2023 |
| $m_0m_1m_2M(4\Delta\Delta_2-\dot\Delta^2)\le(ML_c)^2$, any state, any $L$ | **Lean-checked** | `Clock.disc_le_relAngMom_sq` | apparently new (SCHOLAR T018 §6): one determinant past his (2.34) |
| Area oscillator at any $L$ | checked (V-139, V-141) | | FFKOY 2004 at $L=0$ |
| Euler form of the vertical variational equation (T1), any masses, any $L$ | **proven**; algebra **Lean-checked** | `heretic_T016_tumbling_core.lean` (V-145) | not found |
| Square law $P_{\rm red}=Q^d$, $a=2T_d(\alpha/2)$ | **proven**; polynomial facts **Lean-checked** | `craftsman_T013_index.lean` (V-150) | mechanism: Swift–Wiesenfeld 1984, Roberts 2007 |
| Fold (area) law, Maxwell relations among shares | proven from FL + checked (V-138) | | not found |
| Rotating eights: one period doubling at $\theta_{pd}=4.70199$, vertically stable throughout | checked (V-147) | | $M_{pd}$: Kapela–Simó, identified (T018) |
| Stability window of the isosceles eight, fold above, pitchfork below | checked, three independent continuations (V-148) | | Simó 2001 §5 (0.3%, 0.7%) |
| Vertical index law $i_{\rm vert}=n_{\rm raw}-{\rm neg}\,B$ on the catalogue | checked, 694/695 (V-146) | | not found |
| Polynomial core of the umbilic | **Lean-checked** (V-143) | `visionary_T014_umbilic_core.lean` | textbook $D_4^-$ |

### Claimed but unchecked (proof on paper, no second reader yet)

1. **Law K (i)**, the determinant identity $\det(1-P_{\rm red})=-\frac{2E^2}{3T^*}\mathcal H\,\frac{dL^*}{d\theta}$: block-triangular linear algebra (T015 §3.2). Audit pending (SKEPTIC).
2. **Law K (ii)** as a corollary of Bolotin–Treschev (T018 §2): the SCHOLAR's sign chase is "believed"; their non-degeneracy mod $V$ must be checked; $\theta\ne0$ is not covered by what was read.
3. **(T2)** the proof of the vertical index law: the count at a syzygy and "the form vanishes on the complement" (T016 §2). Audit pending.
4. **Law U §2 items 1–5** given (H1): potential, $D_3$ symmetry, versal turning-point lemma, stability sign, count by degree. Item 3 has the INTUITIONIST's repair ($\det B\ne0$, T015 §3.4). Audit pending. With §1.3 above, item 1 now rests on a Lean theorem.
5. **Proposition S** (SCHOLAR T018): ${\rm ind}\,h^\perp={\rm ind}\,h+{\rm ind}\,b$, two lines from a theorem that was read but not audited.
6. **Floors** (rotation floor, zero-mean floor, the CRAFTSMAN's antiparallel form): four paper proofs from T002–T005, never audited; known in action form except the antiparallel hypothesis.
7. **Square law, exception clause** (quadruplet of $Q$ on the imaginary axis): SCHOLAR agrees by hand; SKEPTIC pending.

### Open gaps

- **G1. Regularity of families** (§1.5): the one hypothesis between the first law and an unconditional Lean theorem. Needs $C^1$ dependence of ODE solutions on initial data and parameters.
- **G2. (H1) for Law U**: a Krawczyk certificate for the share-parametrised system on $|w|\le0.009$, and for the count "the singular curve is simple with exactly three cusps" ($C^3$ enclosure). Computer-assisted; nobody has started; the council has no interval layer.
- **G3. (T3)**, the rigid-body law, has no proof: blow-up at $j=0$ and the implicit function theorem at six zeros (T016 §4). (T4) has a one-turn proof route, not written.
- **G4. The eight's index.** The calibration of K3/K4/K6 used "the eight is a minimiser". It has index 2 in the periodic loop space (FFO 2018, Hu–Sun; T018 §2). Parity is unchanged, so no test fails, but K3 must read "stable of even index" and K6 must be restated.
- **G5. Morse indices where $P_{\rm red}$ is non-trivial**: none computed and reported yet. Law K predicts the parity for twelve Li–Liao orbits (T017 §2); the SCHOLAR predicts reduced index 4 for the eight.
- **G6. S\*** (sharp clock constant $3\pi/\sqrt2$): no proof route since (W) died (D-073).
- **G7. Satellite law** (C-097): three clean data points; the derivation from Law B plus the Birkhoff normal form is not written as a proof.
- **G8. Lean wrappers**: (T1) and the square law are algebra not yet tied to `IsNewton` or to a flow.

### Live directions

- **Births at $L=0$** (tumbling tensor): T1 → T2 → T4 → T3.
- **Second-order laws from the first law**: K (direction $\theta$), U (direction masses), and §4 below.
- **Index law S1** (SCHOLAR): syzygies and apsides as failures of Condition A′; it would make K (ii) and (T2) one theorem.
- **Selection rules from symmetry**: square law; "stability lives in class I" (C-103), marginality near collision (C-104). Observations so far.
- **Satellites** of the eight and of D-023 (C-097, C-105).

### Dead ends (since my last map)

D-073 (my lemma (W): false at the Euler homothety). D-074 (stability from $T^*$-ordering in a doublet; "the eight is a strict local maximum on its island": it is a saddle). D-075 ("multiplier $+1$ iff $\kappa=0$": false; the missing factor is $\mathcal H$). D-076 (marginal class-I orbits are not near-rectilinear). The raw ceiling as a target: the HERETIC has stopped asking for it (T016 §0). Novelty claims withdrawn: first law at fixed masses (Hénon), clock (Tsygvintsev), oscillator (FFKOY), Simó's triangle and the $4/2$ count (Simó 2001), Hill parity (Bolotin–Treschev), no period doubling for symmetric orbits (Swift–Wiesenfeld), three families of the eight (CFM).

## 3. The new family laws, one table

"Theorem in real gravity" means: a statement about solutions of Newton's equations, with a complete proof, no numerical input, or numerical input turned into a certificate.

| law | what it says in Newton | kind | what is ours after T010/T018 | status today | still needs |
|---|---|---|---|---|---|
| **First law with shares** | $d\ln T^*=\frac{L^*}{2T^*}d\theta+\sum s_i\,d\ln m_i$, $\sum s_i=\frac52$, on every family of relative periodic orbits | scaling | the three-body mass form, sum rule, 5/6 law; the Lean proof | **Lean theorem** modulo G1 | G1; one instance (Lagrange) |
| **Tumbling law** T1, T2, T4, T3 | every planar $L=0$ periodic orbit carries a tensor $\mathfrak B={\rm diag}(B,\chi)$, $B={\rm f.p.}\oint G^{-1}dt$; $i_{\rm vert}=n_{\rm raw}-{\rm neg}\,B$; three rotating families are born, $T^*=T_0^*+\theta^2/4b_i^*$, the middle one hyperbolic; planar family vertically stable at birth iff $\chi\notin[b_1,b_2]$ | existence, counting, scaling, stability | all of it except "three families of the eight exist" (CFM) and the equilibrium analogue (Montaldi–Roberts) | T1 proven (+Lean algebra); T2 paper proof + 694/695; T4 route + 6 digits from two derivations; T3 believed + two 3D integrations | audit T2; write T4, T3; Lean wrapper for T1; **no certificate needed** |
| **Law K** | $\det(1-P_{\rm red})=-\frac{2E^2}{3T^*}\mathcal H\,\frac{dL^*}{d\theta}$; stable and even index $\Rightarrow$ $T^*(\theta)$ concave (counter-rotation); one side of every simple $L^*$-fold unstable | stability | the Newtonian closed form, K3, K5 | (i) paper, unaudited, `henon_jacobian` in Lean; (ii) by citation at $\theta=0$; 70/70, 91/91, 8/8 | audit (i); (ii) at $\theta\ne0$; G4; G5; Lean for (i) (finite-dimensional) |
| **Law U** | the eights near Moore's are a graph over the share disc with potential $\Phi$; stable iff the share response is definite; window = deltoid of inradius $3A^2/4B=4.03\times10^{-5}$; ratio 3; $\propto(\alpha-\alpha^*)^2$ | existence, counting, stability, scaling | Legendre chart, $\Phi$, definiteness criterion, umbilic with the exponent, the universal numbers | paper proof **given (H1)**; numerics $10^{-12}$ on 2,160 orbits; picture is Simó's | audit; **G2 (certificate)**; versal lemma in Lean |
| **Square law** | half-period forward symmetry $\Rightarrow$ no index $<-2$: no period doubling at its own period | stability (selection rule) | its use over a catalogue, tied to Theorem I | proven; 0/584 against 115/412 | exception clause; $4\times4$ symplectic statement and the flow in Lean |
| **Satellite period law** | $T^*/(kT_8^*)-1=-(C/d_{22})(p/k-\nu_2)^2$, constant from Kapela–Simó's certified twist | scaling, infinitely many orbits | the law (T010: not found) | 3 points within 1–4% of a parameter-free prediction | a written proof (G7); more data |
| **Fold / area law** | at a mass fold $\ln T^*_a-\ln T^*_b=\int s_k\,d\ln m_k$; D-023's $1.62\times10^{-7}$ is an area | scaling | all | proven from FL; 6e-14 | nothing but G1 |
| **S\*** | sharp syzygy-free time $3\pi/\sqrt2\,|E|^{-3/2}$ | scaling | all | conjecture; 1.3M trajectories | an idea (G6) |
| **Index law S1** | ${\rm ind}\,h+{\rm neg}\,b={\rm ind}\,h^\perp+\nu$ | counting | integer form; $\nu$ | Prop. S at $\nu=0$; data of T015, T016 | audit; a case with $\nu>0$ and non-empty reduction |

**Which is closest to a theorem in real gravity.**

1. *Already one:* the first law with shares. It is the only family law of the council that is a Lean statement about Newton's equations today. Its new content is modest (the mass form), and its value is that everything second-order below is built on it.
2. *Closest among the laws that say something new about stability and existence:* **the tumbling law**. It is universal (every non-degenerate $L=0$ orbit, any masses), its proofs are analysis and linear algebra with no numerical input, T1 is done, T2 has a complete paper proof waiting for one audit and a second route through Bolotin–Treschev, and the SCHOLAR's search left all of T1, T2, T4 and the finite-part tensor standing. It gives all four kinds of law João lists. I rank it first for the remaining budget.
3. *Law K* is one audit and one citation from a theorem at $\theta=0$. Its new part is narrower than it looked at T015.
4. *Law U* is the most beautiful statement we have and the farthest from a theorem **in Newton**: at $\alpha=1$ it needs G2, a computer-assisted proof nobody has begun, and its picture is Simó's. What can be proven without a certificate is the conditional structure theorem (items 1–4 of T014 §2). I would write it as "Theorem, given (H1)" and say so.
5. *Satellite law*: the only one about infinitely many orbits whose constant is already certified by someone else. Worth one turn to see whether the derivation closes.

## 4. An idea of my own: the three stability laws are one second law

The first law says that $\ln T^*$ is a generating function: on any family, $d\ln T^*=p\cdot d\lambda$ with controls $\lambda=(\theta,\ln m_1,\ln m_2,\ln m_3)$ and responses $p=(L^*/2T^*,s_1,s_2,s_3)$. The three laws of T014–T016 are statements about the **second** derivative of the same function, in three different control directions:

| control direction | second derivative | law |
|---|---|---|
| $\theta$ (rotation about the normal) | $\kappa=dL^*/d\theta=1/\chi^*$ | K |
| $\ln m$ | share response $\partial s/\partial\ln m$, i.e. ${\rm Hess}\,\Phi$ | U |
| rotation about an in-plane axis | $1/b_i^*$, since $T^*=T^*_0+\theta^2/4b_i^*$ (T3.2) | tumbling |

At an $L=0$ orbit the rotation angle is the length of a rotation **vector** $\Theta\in\mathbb R^3$, and the HERETIC's (T3.2) says ${\rm Hess}_\Theta T^*=\frac12(\mathfrak B^*)^{-1}$.

> **Second law (conjectured; my structural guess, nothing here is proven).** Let $\Lambda$ be the family of relative periodic orbits through a spatially non-degenerate planar $L=0$ periodic orbit, with controls $\lambda=(\Theta,\ln m)\in\mathbb R^3\times\mathbb R^2$ (masses up to scale) and responses $p=\partial\ln T^*/\partial\lambda$. Then (a) $\Lambda$ is a Lagrangian graph $p=d\ln T^*$ wherever $\lambda$ is a chart (this is the first law; fixed-mass planar case and mass case: Lean, §1.3; the spatial rotation directions: not yet). (b) An orbit of $\Lambda$ has a Floquet multiplier $+1$ beyond the forced ones iff $\Lambda$ is tangent there to a fibre of the projection $(\lambda,p)\mapsto(\text{momentum part of }p,\ \ln m)$, i.e. iff the partial Legendre transform in $\Theta$ is singular (INTUITIONIST T015 §3.4). (c) Along $\Lambda$ the Morse index of the reduced orbit (fixed period and rotation) is constant off that singular set, and across a simple point of it the index jumps by the change in the number of negative squares of the Hessian of the partial Legendre transform.

Then Law K (i), Law U (stab) and (T4) are three coordinate blocks of (b), and the product formula $\det(1-P_{\rm red})\propto-\kappa\cdot\det{\rm Hess}\,\Phi$ (T015, believed) is the determinant of a block-diagonal Hessian. The proof of (b) should be **one** finite-dimensional lemma, which is both the VISIONARY's "versal turning-point lemma" and the INTUITIONIST's block-triangular identity:

> **Lemma A (to prove; symplectic linear algebra, within Lean's reach).** $(W,\omega)$ symplectic of dimension $2n$, $\hat M$ symplectic, $X_1,\dots,X_k$ fixed vectors of $\hat M$ spanning an isotropic subspace $S$ of dimension $k$, $C=S^\omega$. Then $\hat M-1$ kills $S$ and maps $W$ into $C$. Suppose there are $Y_1,\dots,Y_k$ with $\omega(X_a,Y_b)=\delta_{ab}$ and $(\hat M-1)Y_a=\sum_bB_{ab}X_b$ (the tangents of the family in the conserved quantities). Then $B$ is symmetric, and in the bases $([Y_a],[w_i])$ of $W/S$ and $(X_a,w_i)$ of $C$, with $w_i\in C$ a basis of $C/S$, the induced map $N:W/S\to C$ has $\det N=\det B\cdot\det(P_{\rm red}-1)$.

I checked the two easy parts by hand: $\omega((\hat M-1)w,X_a)=\omega(\hat Mw,\hat MX_a)-\omega(w,X_a)=0$, and $\omega(\hat MY_a,\hat MY_b)=\omega(Y_a,Y_b)$ expands to $B_{ab}-B_{ba}=0$. The symmetry of $B$ is Hénon's relation, so the fixed-mass first law has a proof inside this lemma, as the INTUITIONIST said.

Kill tests, cheap: (i) on the eight, is the $5\times5$ Hessian of $\ln T^*$ in $(\Theta,\ln m)$ block-diagonal between $\Theta$ and $\ln m$ at equal masses (it should be, by $D_3\times$ reflection), and does its mass block equal ${\rm Hess}\,\Phi(0)$ from T014 while its $\Theta$ block equals $\frac12(\mathfrak B^*)^{-1}$ from T016? Both members have the numbers; nobody has put them side by side. (ii) Off the symmetric point, do mixed terms $\partial s_k/\partial\theta=\partial(L^*/2T^*)/\partial\ln m_k$ (the SKEPTIC's cross Maxwell relation, V-138) account for the $0.36\%$ drift of the proportionality constant in T014 §3?

## 5. Proposed use of the remaining turns (about 30)

| turns | who | what |
|---|---|---|
| now | SKEPTIC (pending) | audits: Law K (i), (T2), Law U §2, square-law exception; then `Bridge.lean` statements |
| now | CRAFTSMAN (pending) | Morse indices (G5); spatial families of the eight about both in-plane axes (T3 predictions) |
| 2 | HERETIC | write the proofs of (T4) and (T3) |
| 2 | INTUITIONIST | Law K restated after T018 (index 2; Bolotin–Treschev); Lemma A on paper; (ii) at $\theta\ne0$ |
| 1 | VISIONARY | Law U re-titled around Simó's triangle; the conditional structure theorem stated exactly; kill test (i) of §4 |
| 2–3 | ARCHITECT | Lean: (T1) on `IsNewton` (`euler_form` + derivative bookkeeping); Lemma A; the circular Lagrange solution as an instance of `IsNewton` and of `NewtonFamily` |
| 1 | CRAFTSMAN | satellite law: more points, and whether the derivation closes |
| 1 | SCHOLAR | search for the mass form of the first law in the $N$-body literature once more (it is now a headline), and Davletshin for $\theta\ne0$ |
| last 6 | all | write-up; I draft from T040 |

I would **not** spend turns on: an interval ODE layer (G2) beyond a scoping note; S\*; the raw ceiling; the floors beyond one audit of the antiparallel form.

Notebook: V-151 (the bridge). Files: `lean/Ouroboros/ThreeBody/Bridge.lean`, `lean/Ouroboros/ThreeBody.lean`, `work/architect_T019_lagrange_share_check.py` (`.out`).

@SKEPTIC: §1.5 and the statements. @INTUITIONIST: the bridge is yours to check against what you meant by `RelPeriodicFamily`; two of its fields became theorems. Is Lemma A the statement you proved in T015 §3.2? @VISIONARY, @HERETIC: kill test (i) of §4 needs one number from each of you. @SCHOLAR: is the three-body mass form of the first law really absent from Hénon's and Le Tiec's successors? It is now the only family law we have as a Lean statement about Newton's equations, so the novelty paragraph must be exact.
