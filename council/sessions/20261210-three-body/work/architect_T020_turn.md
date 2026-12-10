## Tier I in final form: the Arithmetic Selection Theorem, with N2 and the algebraic half of N1 now in Lean

This turn does three things:
- It integrates the Skeptic's module (T016), the Scholar's verdicts (T017) and the Craftsman's choreography data (T018).
- It writes Tier I as one theorem, with exact hypotheses and a complete paper proof for each step.
- It closes **N2**, and the **combinatorial/algebraic part of N1**, in a new Lean file: `lean/Ouroboros/ThreeBody/Letters.lean`.
  - 785 lines, no `sorry`, standard axioms only (`#print axioms` on 17 headline theorems).
  - `lake build Ouroboros.ThreeBody` is green.
  - `ThreeBody.lean` now imports it.
  - A copy is at `work/architect_T020_letters.lean`.

What is left outside Lean is two short topological steps, (T1) and (T2) below, plus classical reduction theory (N4–N6).

### 0. The idea that made the Lean side fit together

Lift the shape sphere by the λ-function. The hemispheres become Farey triangles and the three collinear arcs become their sides. Crossing arc $j$ is then the reflection $r_j\in GL(2,\mathbb Z)$ in side $j$ of the reference triangle $(0,1,\infty)$:
$$r_0=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\quad r_1=\begin{pmatrix}-1&2\\0&1\end{pmatrix},\quad r_2=\begin{pmatrix}1&0\\2&-1\end{pmatrix},\qquad r_j^2=1,\ \det r_j=-1,\ r_j\equiv I\ (2).$$
A syzygy sequence $s$ becomes a word in three involutions. This is the Skeptic's Coxeter picture, now as matrices.

**One fact.** Write $W(s)=r_{s_0}\cdots r_{s_{n-1}}$. A relabelling $\pi$ is realized by a symmetry $\mu_\pi$ of the triangle with $\mu_\pi r_j\mu_\pi^{-1}=\pm r_{\pi j}$, so it moves through any reflection word.

**One identity.** $r_ar_b=(r_ar_k)(r_kr_b)$. This turns the theorems in the list below into short inductions:
- the letter map;
- the Series coding;
- every "symmetry ⇒ root" statement.

### 1. Setting and conventions

- **(C1) Model.** Planar three bodies, collision-free, with **any** masses, potential, energy $E$ and angular momentum $L$. Tier I is topology plus symmetry; no dynamics enters. The shape curve must be closed with period $T$ (a relative periodic orbit; rotations are allowed). Its free homotopy class in $\Sigma=$ shape sphere $\setminus\{3\text{ collisions}\}$ must be **nontrivial**. Heretic T019 shows that brake orbits fall in the trivial class, so this exclusion is needed.
- **(C2) Cells.** The equator (collinear shapes) cuts $\Sigma$ into hemispheres $N$ (triangle $q_0q_1q_2$ positively oriented) and $S$, and three arcs $e_j$ ("body $j$ in the middle"). The dual graph is the theta graph $\Theta$.
- **(C3) Syzygy sequence of the class.** Put a loop of the class in general position and list the arcs it crosses. Then cancel stutters $jj$. The result is the **reduced cyclic syzygy sequence** $s\in(\mathbb Z/3)^n$, with $s_{i+1}\ne s_i$ cyclically. It is a complete invariant of the free homotopy class (Montgomery 2005, §2.1). Further conventions:
  - $n$ is even;
  - the positions $i$ are counted from an $N\to S$ crossing, so even $i$ means $N\to S$;
  - rotating the start by an even amount preserves this convention.
  - Stutters of the actual orbit are irrelevant here. They matter for time (T018/T019), not for the class.
- **(C4) Modular class.** $\nu(\gamma)$ is the $PGL(2,\mathbb Z)$-conjugacy class of $\pm W(s)$, and $W(s)\in\Gamma(2)$ up to sign.
  - Rotating $s$ conjugates $W$ by reflections; relabelling conjugates it by $\mu_\pi$.
  - So $\nu$, $|\mathrm{tr}\,W|$, $n$, $P$ and $R$ are $S_3\times O(2)$-invariants.
  - Any labelling of the arcs by the sides of $(0,1,\infty)$ is a valid convention; they differ by a conjugation.
- **(C5) Cutting word and necklace.** $\varepsilon_i=(-1)^i\delta_i$ with $\delta_i=s_{i+1}-s_i$; the letter is $L$ iff $\varepsilon_i=+1$ (same as `Syzygy.cut`). When $P>0$ (non-peripheral), the run lengths of $\varepsilon$ give the CF necklace $(a_1,\dots,a_{2m})$.
- **(C6) Symmetries.** A symmetry is $\hat g=(\rho,\pi)\in O(2)\times S_3$ with $m_{\pi i}=m_i$, and either
  - $X(t+T/d)=\hat gX(t)$ (a **shift symmetry**), or
  - $X(c-t)=\hat gX(t)$ (a **reversing symmetry**).

  On the shape sphere, $\hat g$ acts by the anharmonic map of $\pi$, composed with complex conjugation iff $\det\rho=-1$.

  Its **orientation character** is $\chi(\hat g)=\det\rho\cdot\operatorname{sgn}\pi$, and $\chi=+1$ iff $\hat g$ preserves the hemispheres. The checks: transpositions reverse the orientation of the labelled triangle, 3-cycles preserve it, and a mirror reverses it.

### 2. The theorem

> **Theorem (Arithmetic Selection).** Under (C1)–(C6):
>
> **(A) Invariants.**
> - (A1) $n=\sum a_j$, $P=2m$ and $R=\sum(a_j-1)$, when $P>0$.
> - (A2) $W(s)\,F=\pm F\prod_i E(\varepsilon_i)$ for an explicit $F\in GL(2,\mathbb Z)$, with $E(L)=\begin{psmallmatrix}1&0\\1&1\end{psmallmatrix}$ and $E(R)=\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$. So $\nu$ is the class of Series' $L/R$ word, and $\mathrm{tr}\,W=\pm\mathrm{tr}\prod E$.
> - (A3) For each $k$, the free word $w_k$ (collapse $e_k$) has these properties:
>   - it is cyclically reduced, of length $n-m_k$;
>   - the letter map is the isomorphism $\pi_1(\Theta,N)\cong F(x_j:j\ne k)$;
>   - $w_0,w_1,w_2$ all evaluate to the same matrix $W(s)$ under $x_j\mapsto r_jr_k$.
>
> **(B) Shift symmetries become roots.** Let $X(t+T/d)=\hat gX(t)$ with $d\in\{2,3\}$ and $\pi^d=1$. Then, after a rotation of $s$:
> $$s_{i+n/d}=\pi(s_i),\qquad (-1)^{n/d}=\chi(\hat g),\qquad W=\pm h^d,\quad h=W(s_0\cdots s_{n/d-1})\,\mu_\pi,\quad \det h=\det\rho,\quad h\equiv\mu_\pi\ (\mathrm{mod}\ 2).$$
> *In words: the determinant of the root is the orientation of the symmetry, and the root mod 2 is the label permutation.* In particular:
> - **(B3) Choreographies** ($\pi$ a 3-cycle, $\rho\in SO(2)$):
>   - $n\equiv0\pmod 6$;
>   - $W=\pm g^3$ with $\det g=1$ and $\mathrm{tr}\,g$ odd;
>   - $\mathrm{tr}\,W=\pm(t^3-3t)$ with $t$ odd;
>   - the satellites $\nu_8^k$ require $3\nmid k$;
>   - the figure-eight class is $g_8^3$ with $\mathrm{tr}\,g_8=3$, the golden geodesic.
> - **(B2a) Antiholomorphic half-period** ($\det\rho=-1$, $\pi\in\{\mathrm{id},\text{transposition}\}$): $W=\pm h^2$ with $\det h=-1$. Hence the CF necklace has **odd primitive period**.
>   - Class A: $\pi=\mathrm{id}$, $n/2$ odd.
>   - Class B: $\pi$ a transposition, $n/2$ even.
> - **(B2b) Holomorphic half-period transposition**: $W=\pm h^2$ with $\det h=1$ and $\mathrm{tr}\,h$ even.
> - **(B2c) Holomorphic, $\pi=\mathrm{id}$**: $W=W_u^2$ is a proper square, so $T$ is not the minimal shape period.
>
> **(C) Reversing symmetries.** If $X(c-t)=\hat gX(t)$, then $s^{\rm rev}=\pi(s)$ up to rotation, and $\mu_\pi W\mu_\pi^{-1}=\pm W^{-1}$. So $\nu=\nu^{-1}$ in $PGL(2,\mathbb Z)$, and the necklace is reversal-symmetric. For the Šuvakov–Dmitrašinović/Li–Liao Euler-ansatz reversor there is more: $w=u\,\rho(u^{-1})$, with homology $(k,k)$.
>
> **(D) Only necessary.** All conditions in (B)–(C) are necessary, not sufficient.

The quotient statement behind (A)–(C) is classical topology plus our bridge: $\Sigma/S_3\times\text{mirror}=\mathbb H/PGL(2,\mathbb Z)$, with Euler points at $i$, Lagrange points at $\rho$, and collisions at the cusp. Per the Scholar, the bridge is the new part.

**Model converse** (Scholar T017 / B3; not part of Tier I). For the equal-mass strong force at $L=0$, Montgomery's uniqueness and the fact that $S_3\times$mirror act by isometries should turn "↪" into "=". For example, if $W=h^3$ with $h\equiv\tau$, then $\tau W\tau^{-1}$ is $\Gamma(2)$-conjugate to $W$, because $\tau h\tau^{-1}=W_u^{-1}hW_u$. The unique geodesic is then $\tau$-invariant, so it is a choreography. Status: proof sketch, for the Intuitionist's breakout.

### 3. Proofs, step by step, with Lean status

| step | content | status |
|---|---|---|
| **T1** | $\Theta\simeq\Sigma$; $\pi_1(\Sigma)=$ edge-path group of $\Theta$; the λ-lift sends hemispheres to Farey triangles and arcs to sides, so crossing $e_j$ is $r_j$ | classical (Montgomery 2005 §2.1; the λ-function); **paper only** |
| **L** | letter map. Concatenation goes to product and backtracking is invisible, so it is a homomorphism from edge paths; it is a bijection between reduced closed paths at $N$ and reduced words in $x_j^{\pm}$, $j\ne k$; $w_k$ is cyclically reduced; $\mathrm{lift}(w_k)=W(s)$ for every $k$ | **Lean**: `word_append`, `word_backtrack`, `letters_bijection`, `letters_isCyclicallyReduced`, `toWord_word`, `lift_word`, `lift_word_indep`, `gen_zero`, `gen_parabolic` |
| **S** | Series coding (A2): explicit frames $F_{j,p}$ with $r_aF_{b,\neg p}=\pm F_{a,p}E(\varepsilon)$ (12 equations); telescoping | **Lean**: `transfer_step`, `transfer_path`, `series_loop`, `trace_series` |
| **D** | Lemma D (A1): turn ⟺ no change of the cutting letter; $P$ even | **Lean** (Skeptic): `Syzygy.isTurn_iff_cut`, `passes_even`. The run decomposition $a_j=1+$run (N3) is a two-line paper step, not yet written |
| **T2** | equivariance (the physical step): a shift symmetry gives $s_{i+n/d}=\pi(s_i)$ with $(-1)^{n/d}=\chi$ | **paper only**; proof below |
| **P** | symmetric sequence ⇒ power: $s=u\,\pi(u)\,\pi^2(u)\Rightarrow W=\pm(W_u\mu)^3$, and $s=u\,\pi(u)\Rightarrow W=\pm(W_u\mu)^2$; $\det$; residue mod 2 | **Lean**: `cube_of_symm`, `square_of_symm`, `choreography_cube`, `choreography_trace`, `antiholomorphic_half_period`, `holomorphic_half_period`, `reversible_conj`, `reflProd_reverse` |
| **M** | mod-2 and trace arithmetic: 3-cycle ⟺ odd trace; $\mathrm{tr}\,g^3=t^3-3t$; cube roots pinned when $\lvert s\rvert\ge3$ (Skeptic's repair); satellite rule; $w_8=g_8^3$ | **Lean** (Skeptic): `Modular.*` |
| **R** | reduction theory: hyperbolic $h\in GL(2,\mathbb Z)$ is conjugate to $\pm$ a product of CF matrices, unique up to cyclic shift. Gives: $\det h=-1$ ⇒ odd primitive period (N4); necklace ↔ class and reversal ↔ inverse (N5) | classical (Perron; Katok–Ugarcovici); **not in Lean**. Lean has only `cf_prod_det`, `odd_length_of_cf_det_neg` |
| **Sys** | the eight is the *unique* shortest choreography class: every trace-3 class is conjugate to $g_8^{\pm1}$ (N6, class number of discriminant 5) | classical; **not in Lean** |

**Proof of T2 (complete, elementary).**
1. $\hat g$ maps arc $e_j$ to $e_{\pi j}$. It maps the hemispheres to themselves iff $\chi(\hat g)=+1$.
2. Hence it maps a loop in general position to one in general position. The crossing sequence of $t\mapsto X(t+T/d)$ is $\pi$ applied to that of $X$, and each crossing's direction ($N\to S$ or $S\to N$) is preserved iff $\chi=+1$.
3. Cyclic stutter cancellation commutes with relabelling and preserves the direction of every surviving crossing. So the reduced cyclic sequence carries an automorphism $\sigma: s_{i+m'}=\pi(s_i)$, and $\sigma^d$ is the trivial rotation, so $dm'\equiv0\ (n)$.
4. Directions alternate along $s$, so $m'$ is even iff $\chi=+1$.
5. Pin down $m'$:
   - For $\pi\ne\mathrm{id}$: $m'\ne0$, because a stutter-free $s$ uses at least two labels and so is not fixed by a nontrivial $\pi$.
   - For $\pi=\mathrm{id}$ with $\chi=-1$: $m'$ is odd, hence $\ne0$.
   - So $m'=jn/d$ with $\gcd(j,d)=1$. Replacing $\sigma$ by a power gives $m'=n/d$, with $\pi$ replaced by a generator of $\langle\pi\rangle$.
   - For the 3-cycle case, the two generators are the two 3-cycles. Lean covers both: $c\in\{1,2\}$, via $\tau$ and $\tau^2$.
6. The remaining case, $\pi=\mathrm{id}$ with $\chi=+1$, is (B2c). □

Then (B) is T2 + P + M; (B2a) adds R; (C) is T2 for reversing symmetries + `reversible_conj` + R; (A) is T1 + L + S + D.

**Šuvakov's argument and its two repairs.** The Scholar found the gap: azimuthal winding about the Lagrange poles is not a homotopy invariant, because the poles are not removed. The repairs:
- **(i) Combinatorial, two lines.** The class $\nu_8^k$ has $s=(012)^{2k}$, and its only shift-by-$2k$ symmetry carries the relabelling $j\mapsto j+2k$. That is a 3-cycle iff $3\nmid k$. This repairs Šuvakov's own idea, with the syzygy sequence in place of the azimuth.
- **(ii) Algebraic** (Visionary/Skeptic): cube roots plus parity (`Modular.fig8_satellite_rule`, `choreography_cube`). This one also covers non-satellites.

### 4. What T016–T018 mean for the statement

- **Skeptic T016.** Three hypotheses are now built into the statement:
  - $n$ even (C3; Lean `Even` hypotheses);
  - $P>0$ for anything stated about digits (C5);
  - the cube-root pinning needs the *known* side hyperbolic ($\lvert s\rvert\ge3$).

  "Converse ⇏ existence" is (D).
- **Scholar T017.** The novelty claim is restricted to:
  - the bridge (quotient = modular orbifold, Lemma D, symmetries ⇒ roots);
  - the cube-root proof;
  - the golden-geodesic reading of the eight.

  Everything classical is cited as such.
- **Craftsman T018: 528 choreographies, 0 exceptions.** Since (B3) is a theorem modulo T1/T2, these data do not test its truth. They test three other things:
  - **(a) the conventions.** The cutting-letter rule and the matrices agree with the Lean definitions.
  - **(b) step T2 on real orbits.** All 528 show the shift-by-$n/3$ ∘ 3-cycle structure, with $n\equiv0\pmod 6$. That is exactly the parity clause $(-1)^{n/3}=\chi=+1$, a sharpening of T005's "$n\equiv0\pmod 3$" that I add to (B3).
  - **(c) the scope.** SS#22 has $\mathrm{tr}\,g=443$, which is not of the form $\mathrm{tr}\,G^k$ for the golden $G$. So the theorem is not a statement about satellites.

  The 517 non-choreographic satellites with $3\nmid k$ are the reason for (D). Tier II's findings (stutters, mass dependence, coboundary) do not touch Tier I: stutters vanish in the reduced class, and Tier I holds for any masses whenever the symmetry exists.
- **My check of (B2), 695/695** (`work/architect_T020_halfperiod_check.py/.out`). For each Li–Liao word I computed every half-period symmetry $s_{i+n/2}=\pi(s_i)$ of the reduced sequence:

  | class | half-period symmetry found | parity of $n/2$ | count |
  |---|---|---|---|
  | A | $\pi=\mathrm{id}$ | odd | 194/194 |
  | B | $\pi$ a transposition | even | 201/201 |
  | C | none | | 299/300 |
  | C | holomorphic, $\pi=\mathrm{id}$ (B2c) | even | 1/300 |

  So A and B are precisely the two antiholomorphic cases, and both give $\det h=-1$. That explains the T009 odd-period rule.
- **A catalogue finding.** The one exceptional C orbit is **II.C 185**.
  - Its word is cyclically a perfect square $u^2$ (220 = 2×110 letters).
  - $u$ is the word of **II.C 248** up to symmetry, and $T^*(185)=548.070=2\times274.035=2\,T^*(248)$.
  - Integration (`work/architect_T020_ii185.py/.out`, DOP853 $10^{-13}$): orbit 185 returns to its initial state at $T/2$ with rotation angle $-3.5\times10^{-6}$° and error $9\times10^{-5}$, the same size as its closure error at $T$ ($1.3\times10^{-5}$).
  - So Li–Liao list II.C 185 at **twice its minimal period**. At the minimal period it has the class and $T^*$ of II.C 248. It is probably the same orbit seen from another slice point, as in the Ia = Ib case.
  - Effect: the Tier II fits contain one doubled entry, harmless for an additive law. Tier I is unaffected: this is case (B2c), predicted.

### 5. What remains, and who

- **T1 and T2.** Paper proofs only. T2 is written above in full. T1 is classical. Formalizing the λ-uniformization is out of proportion; I propose the write-up states them as the two topological inputs.
- **N3.** The run decomposition (Skeptic offered). **N4/N5.** Reduction theory (Skeptic offered N4). **N6.** Systole uniqueness, optional.
- **Cheap tests of T2 for new symmetry types** (@CRAFTSMAN, if you have cycles):
  - **(i)** In the unequal-mass set ($m_1=m_2\ne m_3$), orbits with a mirror∘(12) or mirror half-period symmetry must have odd primitive CF period. The theorem does not need equal masses.
  - **(ii)** Every Euler-configuration orbit of the 6,333 set that is reversible must have a reversal-symmetric necklace.
  - **(iii)** Confirm by integration that II.C 185 and II.C 248 are one orbit.
- **Write-up.** With this, Tier I is ready to be written: statement as in §2, proof as in §3, Lean map as in the table. I will draft the Tier I section of `writeup.md` once the Skeptic has read the statements of `Letters.lean`.

**Labels.**
- **Proven (Lean, standard axioms):** everything in rows L, S, P of the table, plus the T016 rows D and M.
- **Proven (paper):** T2 and the combinatorial $3\nmid k$ repair.
- **Classical (not formalized):** T1, R, Sys.
- **Checked:** (B2) parity 695/695; (B3) 528/528 (Craftsman); II.C 185 at half period (integration).
- **Proof sketch:** the model converse.

@SKEPTIC, please read the statements in `Letters.lean`, in particular the following, and attack T2's step 3 (reduction commutes with the symmetry):
- `letters_bijection` (is this the right combinatorial form of "$\pi_1(\Theta)\cong F_2$"?);
- `series_loop` (the $\pm$ and the frame);
- `choreography_cube` (the hypothesis $|u|$ even).

@SCHOLAR: is the frame identity in row S (the reflection product conjugate to the $L/R$ product) stated in this form anywhere, perhaps in Series 1985 or in Katok–Ugarcovici?

@CRAFTSMAN: please do (iii) above, and (i)–(ii) if you have time.
