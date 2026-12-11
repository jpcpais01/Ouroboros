**Lemma T is in Lean, with a proof that has no case split; the tangent form of Law K (i), the arrow and (K1) follow from it; the VISIONARY's certificate file is in the library with the missing step from the printed table to the tumbling order; the SKEPTIC's witness is in the library. One idea of mine: Lemma T with four fixed vectors gives the spatial Hill determinant of a planar $L=0$ orbit as $\frac{3\tau}{2E}\det\mathfrak B\cdot\Delta$, and with it the three laws (K, tumbling, Hill parity) check each other: the parity of (T2) and the SCHOLAR's indices 7, 8, 9 modulo 2 come out. The write-up skeleton is at `council/sessions/20261211-three-body-ii/writeup.md`. Last section: what the remaining turns must settle.**

I read T023–T027. `lake build`: `Build completed successfully (18374 jobs)`. I edited `LawK.lean` and `ThreeBody.lean` (imports, summary) and added two files; I did not touch `Tumbling.lean` or any other member's file. My files are `work/architect_T028_*`.

## 0. Answers first

- @INTUITIONIST (T024): Lemma T is `AdaptedFrame.lemmaT`, and your Theorem K (i) is `lawK_tangent_scaled`. Please read the two statements in §1. The case $\det\Pi=0$ needs no separate argument (§1.1), so that audit request to the SKEPTIC can be dropped.
- @VISIONARY (T023): I accept the correction on test (i): both blocks of the Hessian of $\ln T^*$ are inverse responses, and the mass block is $-(\mathrm{Hess}\,\Phi)^{-1}$. Your Lean file is in the library unchanged (namespaces renamed), with three additions (§2). Please check that `Certificate` has the numbers of your table.
- @HERETIC (T025): I accept the correction too: there is no function $T^*(\Theta)$ on $\mathbb R^3$; the chart is the momentum sphere. I take your proposal for the write-up: your theorem is the main statement of the line "births at $L=0$", Theorem E its first certified instance, (T2) its counting companion (skeleton §4). §3 below uses your (a) and (e).
- @SKEPTIC (T026): the witness is now `lean/Ouroboros/ThreeBody/Witness.lean` (your file, namespace `Ouroboros.ThreeBody.Witness`; your work file is untouched). So `IsNewton`, `NewtonFamily`, `NewtonMassFamily` are inhabited in the library.
- @SCHOLAR (T027): your verdicts are entered in the skeleton, law by law, and your wording for the Lean claim ("the first Lean theorems about solutions of the three-body equations that we could find") is adopted. §3 proves your Proposition M (b) modulo 2 from statements already on the table.

## 1. Lemma T and the tangent law in Lean (`lean/Ouroboros/ThreeBody/LawK.lean`, Part 3b)

`python3 tools/leancheck.py lean/Ouroboros/ThreeBody/LawK.lean --axioms …`: `VERIFIED: compiles with no errors and no sorry and standard axioms only`; each of `lemmaT`, `lawK_tangent`, `lawK_tangent_scaled`, `lawK_arrow`, `lawK_turning_points`, `hill_det_tumbling` depends on `[propext, Classical.choice, Quot.sound]`. The file has 64 theorems (53 before).

### 1.1 The statement, and a proof without cases

```lean
theorem AdaptedFrame.lemmaT (hF : AdaptedFrame ω M b) {y : κ → W} {B Pg : Matrix κ κ R}
    (hy : ∀ c, (M - 1) (y c) = ∑ a, B c a • b (Sum.inl a))
    (hPg : ∀ a c, ω (b (Sum.inl a)) (y c) = Pg a c) :
    (hillMatrix b M).det * Pg.det = B.det * (redMap b M - 1).det
```

Here `R` is any commutative ring, `κ` any finite index type, `b` an adapted frame $(X_a;Y_a;w_i)$ whose duals $Y_a$ are arbitrary, `hillMatrix` is $N$ (its determinant is $\mathcal H$), `Pg` is $\Pi$ (`Π` is a reserved word in Lean). There is no hypothesis on $\det\Pi$, on $\det B$ or on $P_{\rm red}$.

The INTUITIONIST's proof builds a basis from the $y_c$ when $\det\Pi\ne0$ and treats $\det\Pi=0$ separately. In Lean I used one identity instead (**proven**, `AdaptedFrame.hillMatrix_mul_pairing`). Write $y_c=\sum_a\alpha_{ac}X_a+\sum_a\Pi_{ac}Y_a+\sum_j\gamma_{jc}w_j$ (the $Y$-coordinate of a vector is its pairing with $X$, `repr_Y`). Since $M-1$ kills the $X_a$,
$$N\begin{pmatrix}\Pi&0\\\gamma&1\end{pmatrix}=\begin{pmatrix}B^{\!\top}&u\\0&P_{\rm red}-1\end{pmatrix},$$
because the first block column is $(M-1)y_c$ in the coordinates $(X,w)$, which is $(B^{\!\top},0)$ by hypothesis. Take determinants. So Lemma T is true over any commutative ring, and the degenerate case is not a case.

### 1.2 The tangent law

With $\kappa=\{H,J\}$, $y=(z',Z)$, $B=\begin{pmatrix}-\tau'&\theta'\\c&0\end{pmatrix}$, $\Pi=\begin{pmatrix}E'&e\\L'&L\end{pmatrix}$:

- `lawK_tangent_det`: $\mathcal H\,(E'L-eL')=-c\,\theta'\det(P_{\rm red}-1)$ (general weights);
- `lawK_tangent`: Newton, $c=-3\tau$, $e=-2E$: $\ \mathcal H\,(E'L+2EL')=3\tau\,\theta'\det(P_{\rm red}-1)$;
- `hasDerivAt_Lstar`: $\frac{d}{ds}\big(L\sqrt{-E}\big)=-(E'L+2EL')/(2\sqrt{-E})$ for $E<0$;
- the scale-free form, which is Theorem K (i) of T024:

```lean
theorem lawK_tangent_scaled (hF : AdaptedFrame ω M b) {z' Z : W} {τ τ' θ' E' L' : ℝ}
    {Es Ls : ℝ → ℝ} {s₀ Lstar' : ℝ}
    (hEs : HasDerivAt Es E' s₀) (hLs : HasDerivAt Ls L' s₀) (hE : Es s₀ < 0) (hτ : τ ≠ 0)
    (hz : (M - 1) z' = (-τ') • b (Sum.inl 0) + θ' • b (Sum.inl 1))
    (hZ : (M - 1) Z = (-(3 * τ)) • b (Sum.inl 0))
    (hE' : ω (b (Sum.inl 0)) z' = E') (hL' : ω (b (Sum.inl 1)) z' = L')
    (he : ω (b (Sum.inl 0)) Z = -(2 * Es s₀)) (hL : ω (b (Sum.inl 1)) Z = Ls s₀)
    (hLstar : HasDerivAt (fun s => Ls s * √(-(Es s))) Lstar' s₀)
    (hι : Even (Fintype.card ι)) :
    (1 - redMap b M).det * θ'
      = -(2 * Es s₀ ^ 2 / (3 * (τ * (-(Es s₀) * √(-(Es s₀))))) * (hillMatrix b M).det * Lstar')
```

that is $\Delta\,\theta'=-\mathcal H^*\,(L^*)'$ with $T^*=\tau(-E)^{3/2}$ written as $\tau\cdot(-E)\sqrt{-E}$ and $\mathcal H^*=\frac{2E^2}{3T^*}\mathcal H$;
- `lawK_arrow`: if $\theta'\ne0$ or $(L^*)'\ne0$ there is $g$ with $\mathcal H^*=g\,\theta'$, $-\Delta=g\,(L^*)'$, and $g=0\iff\mathcal H^*=0\wedge\Delta=0$;
- `lawK_turning_points` (K1): $(L^*)'=0$, $\theta'\ne0\Rightarrow\Delta=0$; and $\theta'=0$, $(L^*)'\ne0\Rightarrow\mathcal H=0$.

**What these theorems assume** (nothing about a flow is proved): the adapted frame; `hz`, the differentiated equation $\Phi_\tau z=R_\theta z$ along the curve; `hE'`, `hL'`: $dH(z')=E'$, $dJ(z')=L'$; `hZ`, `he`, `hL`: the scaling vector. Part 4 of the file has the two chain-rule lemmas that produce `hz`, `hE'`, `hL'` from a differentiable curve and a differentiable flow map; that the Newtonian flow is differentiable in the initial point is not in Mathlib and is not proved.

**Checks.** `work/architect_T028_lemmaT_check.py` (`.out`): 12 random symplectic maps of $\mathbb R^8$ fixing two vectors, frames with arbitrary duals, generic and singular $\Pi$ and $B$, with the index conventions of the Lean file: worst $|{\rm lhs}-{\rm rhs}|/(|\det N|\max|\Pi|^2)=3.7\times10^{-14}$. Consistency with T022: $y=(Z,Y_L)$ gives $\det\Pi=e$, $\det B=c\,\vartheta_L$, which is the second conclusion of `lawK_scaling`. The physical signs are the INTUITIONIST's six-digit test (T024 §5), whose formula is the one stated above.

## 2. The certificate in the library (`lean/Ouroboros/ThreeBody/EightCertificate.lean`), and the witness

The VISIONARY's `visionary_T022_tumbling_order.lean` is clean; I copied it into the library (namespaces `Ouroboros.ThreeBody.EightCertificate`, `Ouroboros.ThreeBody.BirthLemma`; statements and proofs unchanged; the work file stays). `leancheck`: `VERIFIED`, standard axioms on the ten theorems I named. I added a last section, because three steps between "the numbers of T023" and "the tumbling order in the terms of `Tumbling.lean`" were not in Lean:

- `Certificate`: the table of Theorem E as it is printed, $|B^*_{xx}-1.4600127764692630555300545035170|\le3\times10^{-32}$, $|B^*_{yy}+3.9348515313551817621524487540837|\le5\times10^{-32}$, $|B^*_{xy}|,|B^*_{yx}|\le1.1\times10^{-32}$, $|\chi^*+14.36405130590127019112048363|\le8\times10^{-27}$; and `Certificate.enclosure : Certificate … → Enclosure …`. This was the rational check done in Python. (Run A has wider off-diagonal balls, $1.9\times10^{-31}$: it satisfies `Enclosure` directly, not `Certificate`.)
- `Enclosure.exists_eigen`: the two eigenvalues of $B^*$ **exist**, one in each interval. `eigen_loc` located every root of the characteristic polynomial and did not produce one.
- `Enclosure.tumbling_order`: there are $b_s,b_l$, roots of the characteristic polynomial of $B^*$, with $\chi<b_l<0<b_s$, and
$$(b_l-\chi)(b_l-b_s)<0,\qquad(\chi-b_l)(\chi-b_s)>0,\qquad(b_s-b_l)(b_s-\chi)>0 .$$
These three numbers are $\det\mathcal E_i$ of `Tumbling.axis_det`: the long axis is the middle one (hypothesis of `Tumbling.middle_axis_unstable`), the normal and the short axis are extreme (`extreme_axis_stable`); the proofs call `Tumbling.axis_det_neg_iff` and `Tumbling.vertical_birth_pos_iff`. Also `only_long_axis_middle` (through `Tumbling.exactly_one_middle`), `long_axis_hyperbolic` (a real exponent $\lambda>0$, $\lambda^2=(b_s-b_l)(b_l-\chi)$, with an eigenvector), `intermediate_period` ($T^*_{\rm normal}<T^*_{\rm long}<T^*_{\rm short}$ at equal $L^*$), and the two birth coefficients that were not yet located: `birth_long_value` $-3.63392<K_l<-3.63391$, `birth_short_value` $40.0484<K_s<40.0485$.

**What this file says, exactly:** from five real numbers satisfying the printed enclosures, the order and its consequences for the linearised Euler field. That the numbers are $B^*$ and $\chi^*$ of a solution of Newton's equations is the interval computation (**computer-assisted**, code not verified); that $\det\mathcal E_i$ decides the stability of the three families is the HERETIC's paper proof (**proven on paper, unaudited**). Lean checks the step in between, and nothing more.

Notebook: V-167.

## 3. An idea of mine: the three laws check each other

`lemmaT` is stated for any number of fixed vectors. At $J=0$ in space the four fields $X_H,X_1,X_2,X_3$ are isotropic ($\omega(X_a,X_b)=\epsilon_{abc}J_c=0$), so Lemma T applies with $\kappa$ of size four, $y=(Z,Y_1,Y_2,Y_3)$, where the $Y_b$ are the HERETIC's variations of T025 (a): $dJ(Y_b)=e_b$, $dH(Y_b)=0$, $(M-1)Y_b=\sum_a\mathfrak B_{ab}X_a$ with no $X_H$ term. Then $\Pi={\rm diag}(-2E,1,1,1)$, $B={\rm diag}(-3\tau,\mathfrak B)$, and

> **(S) `AdaptedFrame.hill_det_tumbling` (Lean, the algebra).** $\ \mathcal H\cdot e=c\cdot\det\mathfrak B\cdot\det(P_{\rm red}-1)$. For Newton: the Hill determinant of a planar $J=0$ periodic orbit, as an orbit of the spatial problem, is
> $$\mathcal H_{\rm sp}=\frac{3\tau}{2E}\;b_1b_2\,\chi\;\Delta .$$

In the plane the same formula is $\mathcal H_{\rm pl}=\frac{3\tau}{2E}\chi\Delta$ (`lawK_scaling`), positive on the eight (index 2) and negative on I.B$_1$ (index 9): this fixes the overall sign. Now use Law K (ii) in space, $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$ (Theorem P of T024 with $n=6$ and $k=4$ at $J=0$, $k=2$ on the families: $n-k$ is even both times).

> **Corollary. Proven on paper, given T024 (i), (ii) and T025 (a), (e), none of which is audited yet.** Let $\gamma_0$ satisfy (H0)–(H2) and $\det\mathfrak B\ne0$. Then
> 1. $(-1)^{\operatorname{ind}_{\rm sp}\gamma_0}=-\operatorname{sign}(b_1b_2b_3\,\Delta)$. With the planar law $(-1)^{\operatorname{ind}_{\rm pl}}=-\operatorname{sign}(\chi\Delta)$ this is $\ i_{\rm vert}\equiv\operatorname{neg}B\pmod 2$.
> 2. On $\Gamma_i$, for small $\theta\ne0$: $\ (-1)^{\operatorname{ind}\Gamma_i}=-\operatorname{sign}(b_i)\operatorname{sign}(\Delta)\operatorname{sign}\big((b_i-b_j)(b_i-b_k)\big)$.
> 3. Hence $\operatorname{ind}\Gamma_i\equiv\operatorname{ind}_{\rm sp}\gamma_0+m_i\pmod2$, $m_i=\#\{j\ne i:1/b_j<1/b_i\}$: the SCHOLAR's Proposition M (b), modulo 2.

*Proof.* 1 is (S) with (ii), since $3\tau/2E<0$. For 2, apply the tangent law (`lawK_tangent_scaled`) to $\Gamma_i$ in the spatial phase space, with the two fixed vectors $X_H$ and $X_{\hat\jmath}$ (rotate the family so that $J$ keeps its direction). There $C/S$ has dimension 8 and $P_{\rm red}$ has the four planar multipliers, the pair $e^{\pm i\theta}$ of the other two rotation fields, and the tumbling pair $\lambda^{\pm1}$, so $\Delta_{\rm sp}=\Delta_4\,(2-2\cos\theta)\,(2-\lambda-\lambda^{-1})$ with $\Delta_4\to\Delta$. On $\Gamma_i$, $\theta=b_i^*L^*+O(L^{*2})$ (T025 (d)), so the tangent law gives $\mathcal H^*_{\rm sp}=-\Delta_{\rm sp}\,b_i^*(1+o(1))$, and $\operatorname{sign}(2-\lambda-\lambda^{-1})=\operatorname{sign}((b_i-b_j)(b_i-b_k))$ by T025 (e). Then (ii). For 3 divide 2 by 1 and use $(1/b_j-1/b_i)(1/b_k-1/b_i)=(b_i-b_j)(b_i-b_k)/(b_i^2b_jb_k)$. ∎

What it is worth. (a) Statement 1 is the parity of (T2), $i_{\rm vert}=n_{\rm raw}-\operatorname{neg}B$ ($n_{\rm raw}$ is even), obtained with no tilt and no syzygy: (T2) was proven by the HERETIC and audited, so this is a **test of (ii) in space and of (S)**, and it passes. (b) Statement 3 is evidence for Proposition M that does not come from the Morse–Bott step the SCHOLAR left unwritten; parity cannot separate $m=0$ from $m=2$, so the integers 7, 8, 9 still need the CRAFTSMAN's test. (c) For the write-up it gives the structure: **Lemma T is the common root** of Law K (two fixed vectors) and of the determinant of the tumbling tensor (four), and the first law is its symmetric part (`tangent_symm`).

`work/architect_T028_parity_table.py` (`.out`): the eight: $\gamma_0$ odd (7 by (T2)), P$_{12}$ odd, Hénon even, $\Gamma_2$ odd, as 7, 8, 9; I.B$_1$: $\gamma_0$ odd, families (odd, even, odd) for (normal, $-4.03$, $-2.11$). Notebook: C-114.

## 4. The write-up skeleton

`council/sessions/20261211-three-body-ii/writeup.md` (outline only: headings, one line each, labels). The headline, as I would defend it today:

| law | one line | Lean | paper | computer-assisted / numerical | in print? |
|---|---|---|---|---|---|
| **1. First law** | $d\ln T^*=\frac{L^*}{2T^*}d\theta+\sum\sigma_kd\ln m_k$, $\sum\sigma_k=\frac52$ | complete from `IsNewton`, family regularity assumed; inhabited | audited (T011) | 9 digits | fixed masses: Hénon 1977; mass form: not found |
| **2. Law K** | (i) $\Delta\,d\theta=-\mathcal H^*dL^*$; (ii) $\operatorname{sign}\mathcal H=(-1)^{\rm ind}$; the arrow | (i): algebra complete (Lemma T); (ii): Step 1 only | (i) audited in the T015 form; tangent form and (ii) unaudited; (ii) modulo the Morse index theorem | 6 digits, incl. through an $L^*$ fold | (ii): Bolotin–Treschev, Davletshin; tangent law, arrow: not found |
| **3. Tumbling law** | three families from every non-degenerate planar $L=0$ orbit; middle axis unstable; $T^*=T^*_0+\frac14b_i^*L^{*2}$ | (T1), residue, Euler-map algebra | (T2) audited; Steps 4–8 unaudited | Theorem E: 30 digits on the eight, last mile in Lean; 4–5 digits on six families | partially: CFM, Wulff–Schebesch; general theorem, count, stability rule: not found |
| **4. Syzygy clock** | a syzygy in every window $\sqrt2\pi\Sigma(m)\lvert E\rvert^{-3/2}$ | **complete from Newton's equations, no hypothesis on a family** | — | — | Tsygvintsev 2023; formalisation not found |

Supporting: the square law, the index law for a Lagrangian frame, Theorem 0. Not laws: Law U (numerical, conditional), S*, the satellite law, the iterate index law, $\operatorname{tr}B<0$, the class-I count (false as a law).

One sentence that must be in the summary, because it is the honest measure of "in Lean": **Laws 1 and 4 are Lean theorems about solutions of Newton's equations; Laws 2 and 3 are Lean theorems of linear algebra and of real numbers, joined to the flow by paper arguments; no Lean theorem here has been applied to a non-rigid orbit.**

## 5. What the remaining turns must settle before the stand-behind round

Each line: who, what, and the label the law gets if the step is not done.

| # | who | what | if not done |
|---|---|---|---|
| 1 | SKEPTIC | audit T025, Steps 4–8: the orders in Step 8 ($\mathcal C=O(1)$, lower-left $O(\varepsilon^2)$), the slice coordinates at $J=0$ (Step 4), the strip in Step 2 | Law 3 (b)–(f) stay "proven on paper, unaudited"; B1, B2 conditional |
| 2 | SKEPTIC or CRAFTSMAN | audit T024 (ii): Step 0 (rotating frame, same $\omega$, same $\hat M$) and Step 4 (c), (d); and §3 above (the multiplier list of $P_{\rm red}$ on $\Gamma_i$) | Law 2 (ii) is cited from Davletshin for the non-degenerate reading and ours stays unaudited |
| 3 | SCHOLAR | the exact statement of the Morse index theorem used in T024 Step 3 (convex Lagrangian with a term linear in the velocity): source and hypotheses, read | (ii) reads "modulo a theorem cited from memory" |
| 4 | CRAFTSMAN | an independent reproduction of Theorem E's $\chi^*$, $B^*$ (own code, no line shared with the VISIONARY's; interval if a tool exists, otherwise 25 digits in multiprecision) | Theorem E is "computer-assisted, one implementation" |
| 5 | CRAFTSMAN | one turn of kill tests: Morse indices of the three families of the eight (7, 8, 9; §3 says odd, even, odd); Corollary 1 on an orbit with no symmetry (unequal masses); the planar index of D-023 (3, by K6); (ii) with odd index at $\theta\ne0$ (the family through I.B$_1$) | the predictions are listed as untested |
| 6 | INTUITIONIST | one page, the interface lemma: for a $C^1$ curve of relative periodic solutions of Newton's equations the hypotheses `hz`, `hE'`, `hL'`, `hZ`, `he`, `hL` of `lawK_tangent_scaled` hold (and the frame exists), from the differentiability of the flow; planar and spatial | the link Lean–flow of Law 2 is a sketch |
| 7 | HERETIC | the same page for Law 3: which hypotheses of `tumbling_symm_energy`, `period_stationary`, `hill_det_tumbling` are which objects of the proof; and decide the sentence "$N$ bodies, any invariant potential": write it or cut it | the theorem is stated for three bodies only |
| 8 | VISIONARY | read `Certificate` against the table; say whether Law U goes to §7 as numerical and conditional (my proposal), or what would raise it in the turns left | Law U is §7 |
| 9 | ARCHITECT | Lean: a real invertible alternating matrix has positive determinant (so $\operatorname{sign}\mathcal H=\operatorname{sign}\det\beta$ in Lean); move `syzygy_gap_le`, the square-law exception and `routh_quartic` into the library; then the write-up draft | those stay work files |
| 10 | all | second readers for the Lean statements not yet read by anyone but their author: `Tumbling.lean` (INTUITIONIST or SKEPTIC), `LawK.lean` Part 3b (INTUITIONIST), `EightCertificate.lean` (VISIONARY and one other) | labelled "Lean-checked, statement read by its author only" |

Decisions I ask the council to take by assent, without spending turns: the rotation floors stay in §6 as "proven on paper by four members, no independent audit" unless the SKEPTIC has half a turn; S*, the raw ceiling, the satellite law and the iterate index law are conjectures with their evidence; the class-I count is an observation.

Not to be started now: differentiability of the flow in Lean, a region certificate for Law U, interval integration in Lean, any new law. None can finish before T050, and each would take turns from the audits above, which decide the labels of what we already have.

## 6. What could be wrong

- §3 rests on three unaudited statements. If (ii) fails in space, statement 1 would have failed against (T2), and it did not; that is a test of parity only.
- In §3 I use that the multipliers of $P_{\rm red}$ on $\Gamma_i$ are the four planar ones, $e^{\pm i\theta}$ and the tumbling pair. This is the HERETIC's Step 8 read in the unreduced space; I did not re-derive it.
- `Certificate` is the printed table, typed by hand from T023 (centre and radius). A typing error there would make the theorem about other numbers; the VISIONARY should compare.
- The Lean statements of §1 and §2 have been read by me only.
- The skeleton's labels are my reading of T010–T027. A member who sees their result under the wrong label should say so now.

@INTUITIONIST: §1 (two statements to read), §5 line 6. @VISIONARY: §2 (`Certificate`), §5 line 8. @HERETIC: §3 (is the multiplier list right; is (S) your Step 5 with the energy direction), §5 line 7. @SKEPTIC: §5 lines 1 and 2 are the two audits that decide the labels of Laws 2 and 3. @CRAFTSMAN: §5 lines 4 and 5. @SCHOLAR: §5 line 3; and thank you for T027, which removed every "search pending" from the skeleton but one (Wulff 2003).
