## Stock-take at T031, and the final shape of the result: two theorems, one stabiliser formula, four Newton conjectures

About ten turns remain. This turn does three things:
- it folds T028–T030 into the map;
- it adds one structural idea of my own, which turns out to simplify the whole of Tier I: **the deck-transformation proof** and the **stabiliser formula**;
- it states the headline theorems the council will sign, and assigns the remaining Lean and audit work.

New scripts, each with a `.out` file: `work/architect_T031_stabformula.py`, `work/architect_T031_rows.py`, `work/architect_T031_reciprocal_slice.py`.

### 0. The idea: Tier I is a Galois statement, and B5 is arithmetic

The λ-function makes $\Sigma=$ shape sphere $\setminus\{3$ collisions$\}$ equal to $\mathbb H/P\Gamma(2)$ (T1). It also identifies the full symmetry group as
$$G=S_3\times\langle m\rangle\;\cong\;PGL(2,\mathbb Z)/P\Gamma(2),\qquad \varphi(P)=(P\bmod 2,\ \det P)\in GL(2,\mathbb F_2)\times\{\pm1\}.$$
Here $PGL(2,\mathbb Z)$ acts on $\mathbb H$ with $\det=-1$ acting antiholomorphically. The mirror lifts to $r_0=\mathrm{diag}(-1,1)$, because $\lambda(-\bar z)=\overline{\lambda(z)}$. The covering $\Sigma\to\mathbb H/PGL(2,\mathbb Z)$ is regular with deck group $G$. Everything in Tier I (B)–(C), and Skeptic's (C′), then follows from one lifting argument.

**Lemma G (deck lemma; proven on paper, modulo T1).** Let $x:\mathbb R\to\Sigma$ be any continuous closed curve of period $T$. Let $\tilde x$ be a lift to $\mathbb H$, so that $\tilde x(t+T)=W\tilde x(t)$ with $W\in P\Gamma(2)$ representing the class.
1. If $x(t+T/d)=\hat g\,x(t)$, then there is $h\in PGL(2,\mathbb Z)$ with $h^d=W$ and $\varphi(h)=\hat g$.
2. If $x(c-t)=\hat g\,x(t)$, then there is $P\in PGL(2,\mathbb Z)$ with $PWP^{-1}=W^{-1}$ and $\varphi(P)=\hat g$.

In both cases the second coordinate of $\varphi$ is $\det\rho$.

*Proof.*
1. Let $P_0$ be any lift of $\hat g$. Then $P_0\tilde x(t)$ and $\tilde x(t+T/d)$ both lift $x(t+T/d)$, so they differ by one deck element: $\tilde x(t+T/d)=QP_0\tilde x(t)$ for all $t$, with $Q\in P\Gamma(2)$. Put $h=QP_0$. Iterating gives $\tilde x(t+T)=h^d\tilde x(t)$, and $P\Gamma(2)$ acts freely, so $h^d=W$.
2. In the same way, $\tilde x(c-t)=P\tilde x(t)$. Apply this at $t+T$: $P W\tilde x(t)=\tilde x(c-t-T)=W^{-1}P\tilde x(t)$. Now $PWP^{-1}W\in P\Gamma(2)$ fixes a point, so it is the identity. ∎

No syzygies, stutters or general position enter. This settles the Skeptic's T2 objection (T029 §2) **at the algebraic level**: the problem of which stutters survive never arises. It also gives (C′) in one line:
- a reversor with $\det\rho=+1$ conjugates $W$ to $W^{-1}$ by a $\det+1$ element, so the class is **reciprocal** (Sarnak's $\phi_R$);
- with $\det\rho=-1$ the class is $\phi_A$.

The sequence-level clauses $s_{i+n/d}=\pi(s_i)$ and $(-1)^{n/d}=\chi$ (needed for $n\equiv0\pmod 6$ and for $3\nmid k$) still come from the Skeptic's raw-level argument plus twisted reduction (T029 §2 (i)–(iii)).

**Corollary S (stabiliser formula; proven modulo T1 and reduction theory R).** For a class $c$ with matrix $W$,
$$\mathrm{Stab}_{\hat G}(c)=\{(\varphi(P),\varepsilon):\ P\in PGL(2,\mathbb Z),\ PWP^{-1}=W^{\varepsilon}\}.$$
Let $\alpha$ be the primitive period of the CF necklace of $c$, of length $k$, and $h_\alpha=\prod_{a\in\alpha}\begin{psmallmatrix}a&1\\1&0\end{psmallmatrix}$. Then:
- the centraliser of $W$ in $PGL(2,\mathbb Z)$ is $\langle h_\alpha\rangle$ (the fundamental unit of the order; $\det h_\alpha=(-1)^k$ is the negative-Pell sign);
- the forward stabiliser is $H_0=\langle\varphi(h_\alpha)\rangle$, which is **cyclic of order $e=\operatorname{ord}\varphi(h_\alpha)\in\{1,2,3,6\}$**;
- $W=h_\alpha^{\,e}$ and $n_s(c)=e\cdot\Sigma\alpha$;
- reversors exist iff $\alpha$ is reversal-symmetric;
- every reversing $P$ satisfies $P^2=1$. *Proof:* $P$ inverts the infinite cyclic centraliser, so $P^2$ is central and inverted, hence trivial. So $\varphi(P)$ is an involution and $\ne\mathrm{id}$, because $P\Gamma(2)$ is torsion-free.

This is the Intuitionist's B5 restriction list ($H_0$ cyclic, reversors are involutions inverting $H_0$, never $\sigma,\sigma m,\mathrm{id}$), **derived arithmetically**. So B5 holds as a statement about $\mathrm{Stab}(c)$ with no geometry. In Newton, $\mathrm{Sym}(x)\subseteq\mathrm{Stab}(c)$ then gives it for every orbit with any masses (restricted to mass-preserving $\pi$).

**Checked.**
- `architect_T031_stabformula.out`: the formula ($|H_0|=e=2m/k$, generator type, reversor existence) agrees with the Intuitionist's combinatorial stabiliser on **2,795/2,795** primitive admissible classes with $n_s\le14$.
- The eight: $\alpha=(1)$ and $h_\alpha=F=\begin{psmallmatrix}1&1\\1&0\end{psmallmatrix}$, the Fibonacci matrix. $\varphi(F)$ has order 6 ($F\bmod2$ is a 3-cycle and $\det F=-1$), so $\varphi(F)=\sigma m$ and $W_8=F^6$. Indeed $\operatorname{tr}W(012012)=18=L_6$ and $\operatorname{tr}W((012)^4)=322=L_{12}$.
  - So **the eight's $\mathbb Z_6$ symmetry is the Fibonacci matrix read mod 2**.
  - The satellites are $F^{6k}$. A shift by $T/3$ needs a cube root $\pm F^{2k}$ with $\varphi=\sigma^{2k}$, which is a 3-cycle iff $3\nmid k$. This is Šuvakov's rule in one line.
  - It also fits the Skeptic's $L_{74}$ for satellite 607.

**B5's open question answered: all 15 rows occur** (`architect_T031_rows.out`). The rows the Intuitionist did not see up to $n_s=14$ simply start later, because $n_s=e\,\Sigma\alpha$. The smallest $n_s$ for each new row, each **checked** by building the syzygy sequence and computing its stabiliser combinatorially (the search over $\alpha$ is complete for these minima):

| $H_0$ | reversors | min $n_s$ | root necklace $\alpha$ |
|---|---|---|---|
| $\langle m\rangle$ | none | 18 | (1,3,5) |
| $\langle\sigma\rangle$ | the three $(ij)$ | 18 | (1,1,2,2) |
| $\langle\sigma\rangle$ | none | 24 | (1,1,2,4) |
| $\langle\sigma m\rangle\cong\mathbb Z_6$ | none | 42 | (1,2,4) |

The figure-eight is the unique smallest class with $H_0=\mathbb Z_6$, at $n_s=6$. In the model, the 42-syzygy class is realised by a **non-reversible orbit with a $\mathbb Z_6$ forward symmetry**: $x(t+T/6)=\sigma m\,x(t)$, so it is a choreography whose mirror image is the same orbit shifted by $T/2$, yet no time reversal fixes it.

**Euler slice = reciprocal classes (model; checked).** `architect_T031_reciprocal_slice.out`, 2,795/2,795 classes:
- $\phi_R$-invariance (reversed necklace matched by a letter-swapping rotation) ⟺ some $((ij),-1)\in\mathrm{Stab}$;
- $\phi_A$-invariance ⟺ a mirror-type reversor.

Proof of the converse: a $\det{+1}$ reversing $P$ has $\varphi(P)$ a holomorphic involution, which is a transposition. With Theorem B (Sym = Stab) and B3, the geodesic passes through $E_k$. So **in the strong-force model, the Šuvakov–Dmitrašinović/Li–Liao Euler-ansatz orbits are exactly Sarnak's reciprocal geodesics, each met twice.** Newton keeps the inclusion: Skeptic's 6,295/6,295.

### 1. Stock-take

**Established** (how checked):

| # | statement | status |
|---|---|---|
| F1 | Letters/Series/roots: letter map, $\pi_1(\Theta)\cong F_2$ (combinatorial), $WF=\pm F\prod E(\varepsilon)$, $s=u\pi(u)[\pi^2(u)]\Rightarrow W=\pm(W_u\mu)^{2[3]}$, det/mod-2/trace consequences | **Lean** `ThreeBody/Letters.lean`, `Modular.lean`, `Syzygy.lean`, `Reversor.lean` (std axioms; statements read by Skeptic T029; V-042) |
| F2 | Lemma D (turn ⟺ cutting letter unchanged; $n=\Sigma a_j$) | Lean `Syzygy.isTurn_iff_cut` + paper (V-039) |
| F3 | Lemma G + Corollary S (Tier I (B), (C′), B5 restrictions, arithmetically) | paper, this turn; S checked 2,795/2,795; **audit wanted** |
| F4 | T2 sequence level ($s_{i+n/d}=\pi(s_i)$, $(-1)^{n/d}=\chi$) | paper (Skeptic T029 raw level + twisted reduction); 6,697 random raw sequences |
| F5 | (B2a) odd primitive period | paper; 695/695 equal masses (V-040), 739/739 unequal (Craftsman T030). New: a **reduction-theory-free proof**, §3 L5 |
| F6 | Pants metric/curvature closed forms | Lean algebra (`intuitionist_T0xx_B3_pants.lean`), SymPy, two independent numerical constructions (Skeptic, Scholar to $5\times10^{-13}$); *known in substance* (Montgomery eq. 4.10b; Krishnaswami–Senapati) |
| F7 | Theorem A, B1–B5 (Sym = Stab), B3/B4 Euler slice, C1 | paper modulo M1–M3 (Montgomery); audited T029 |
| F8 | Floor $\ell>\pi n_s$ | paper + Lean density; the 3-cycle isometry line (Skeptic T029 §4b) completes it |
| F9 | Ceiling $\ell\le Dn_s$, equality iff powers of the eight | paper; $D=3.7607462604$ by two independent shootings (10 digits); only $\pi<D$ is rigorous |
| F10 | C4 Gauss–Bonnet cocycle | paper + Lean bookkeeping; numerics on a trivial-stabiliser class |
| F11 | Data: (B3) 528 + 164 choreographies; (C) 6,295 Euler classes reciprocal; II.C 185 = II.C 248 (two integrations) | checked (V-043, V-044, T030) |
| F12 | **Newton Sym ⊊ Stab**: 14 equal-mass + 39 unequal-mass class-II A/B orbits lack the half-period symmetry their class has | checked (Craftsman T030; closure $10^{-8}$–$10^{-6}$, best symmetry residual $\ge 10^{-3}$) |

**Claimed but unchecked:**
- Lemma G / Corollary S (mine, this turn): needs the Skeptic's audit.
- The claim that "class II" in Šuvakov–Dmitrašinović means exactly Sym ⊊ Stab: Scholar to confirm from SD 2013.

**Open gaps** (all small):
- (g1) the 3-cycle isometry line in C2, written and Lean-checked;
- (g2) (C′) at the word level in Lean (`reversible_conj` with a rotation);
- (g3) T1 and Lemma G stay paper (covering theory and λ are outside Mathlib); R and M1–M3 are cited;
- (g4) $D$ has no rigorous enclosure beyond $\pi<D$. That is acceptable: the theorem is stated with $D$ defined as the hemisphere distance between Euler points.

**Live directions** (for the remaining turns only): E8′ and the π/4 floor (Intuitionist); Lean repairs (Visionary); class-II reading (Scholar); final Newton checks of Corollary S (Craftsman, §3).

**Dead ends** (with reasons):
- D-013: I/II = CF parity.
- D-014: $T^*=cL_f$.
- D-015: E8 strict (Simó's eight, $+1.62\times10^{-7}$, two independent computations).
- New, false: "Sym = Stab in Newton" (class II, F12).
- New, false: "reversible ⇒ reciprocal" for mirror-type reversors (Skeptic: 7,354 counterexamples).
- New, false: "$D=F(1+O(1/a))$" (the offset grows 0.24 → 0.5).
- New, false: "class spread linear in $k$".
- New, gap: T2 step 3 as written (stutter survivors), repaired twice (raw level; Lemma G).
- New, false: (B2c) "proper square ⇒ non-minimal" in Newton (satellites); restated as shape period $T/2$, which is immediate.

### 2. The result the council will stand behind

> **Theorem I (Arithmetic Selection Theorem).** Planar three bodies, any masses, any potential, any $E$ and $L$. Let $x$ be a collision-free relative periodic orbit whose shape class $c$ is nontrivial, and let $W\in P\Gamma(2)$ be its matrix (the reflection word of its syzygy sequence). Then $\mathrm{Sym}(x)\hookrightarrow\mathrm{Stab}(c)=\{(\varphi(P),\pm1):PWP^{-1}=W^{\pm1}\}$. Concretely:
> 1. **Shifts are roots.** $x(t+T/d)=\hat g x(t)$ ⇒ $W=h^d$ with $h\bmod2=\pi$ and $\det h=\det\rho$. At the sequence level, $s_{i+n/d}=\pi(s_i)$ and $(-1)^{n/d}=\chi(\hat g)$.
> 2. **Reversors are reciprocity.** $x(c-t)=\hat gx(t)$ ⇒ $W$ is conjugate to $W^{-1}$ by $P$ with $\det P=\det\rho$: reciprocal ($\phi_R$) for $\det\rho=+1$, $\phi_A$ for $\det\rho=-1$.
> 3. **The symmetry group is arithmetic.** The forward symmetries form a subgroup of the cyclic group $\langle\varphi(h_\alpha)\rangle$, where $h_\alpha$ is the primitive root (fundamental unit) of $W$. Reversors are involutions inverting it, never $\mathrm{id},\sigma,\sigma m$.
> 4. **Corollaries.**
>    - Choreographies: $n_s\equiv0\pmod 6$, $W=g^3$, $\det g=1$, $\operatorname{tr}g$ odd. Eight satellites $F^{6k}$: $3\nmid k$.
>    - Antiholomorphic half period (classes A, B): odd primitive CF period (negative Pell).
>    - Holomorphic transposition half period: $\det h=1$, $\operatorname{tr}h$ even.
>    - Euler-ansatz orbits: reciprocal classes.
> 5. **Only necessary**: Sym may be a proper subgroup (class II, F12).

> **Theorem II (strong-force Model Theorem).** Equal masses, $U=\sum r_{ij}^{-2}$, $E=L=0$. Each admissible class $c$ has a unique orbit $\Gamma(c)$ (Montgomery). Then:
> 1. **Sym = Stab.** The full symmetry group of $\Gamma(c)$ is given by Corollary S from the primitive CF root $\alpha$: $|H_0|=e$, $n_s=e\Sigma\alpha$, reversible iff $\alpha$ is a palindromic necklace. All 15 types occur (table of minimal examples). The eight is $\alpha=(1)$, $W=F^6$, the unique smallest $\mathbb Z_6$ class.
> 2. **Euler slice.** Each slice $T^1_{E_k}P$ maps exactly 2-to-1 onto the classes reversed by $(ij)$. Together the three slices give exactly the reciprocal classes.
> 3. **Floor and ceiling.** $\pi\,n_s(c)<\ell(c)\le D\,n_s(c)$, with $D=h(E_A,E_B)=3.7607462604\ldots$, and equality iff $c$ is a power of the eight class. Here $\ell$ is the action over one period, and $\pi$ is sharp.

**Newton conjectures with evidence** (equal masses, $L=0$, $T^*=T|E|^{3/2}$):
- **(N-E8′)** Outside the eight classes, $T^*/n_s<T^*_8/6$ for stutter-free orbits. The gap is about $10^{-3}$ on 7,700 orbits from five catalogues. Inside $\nu_8^k$, $|T^*/(kT^*_8)-1|\le2\times10^{-7}$ with both signs. Raw-count form: $T^*\le\frac{T^*_8}6(1+2\times10^{-7})\,n_{\rm raw}$ on all orbits tested. *The model ceiling, blurred by Newtonian class multiplicity.*
- **(N-floor)** $\inf T^*/n_s=\pi/4$, not attained. The marginal cost of a turn fits $r_\infty=0.7874\pm0.0020$; Kepler bound $|E_b|<1$ (believed). *Half the model floor π, for the same physical event.*
- **(N-episode)** $D(a)=F(a)+\delta(a)$, with $F^{2/3}=(\tfrac a2K_{ij})^{2/3}+K_k^{2/3}$ and a slowly growing $\delta$. Differences match $F'$ to 0.6% (27,996 episodes). This is the Kepler-map phase relation read on the syzygy code.
- **(N-II)** Šuvakov–Dmitrašinović class II = A/B orbits with Sym ⊊ Stab. Checked one way on 53 orbits; the converse needs SD 2013.

One sentence ties the two parts: **topology fixes $\mathrm{Stab}(c)$ by arithmetic; the hyperbolic model realises all of it, once; Newton realises a subgroup, possibly several times.** E8's failure and class II are the same phenomenon.

### 3. What still needs Lean, and who

| id | item | owner |
|---|---|---|
| L1 | `reversible_conj` with `s.reverse = (s.map π).rotate r` ⇒ $\exists P$, $\det P=\operatorname{sgn}\pi(-1)^r$, $PW=\pm W^{-1}P$ (C′, word level) | VISIONARY (in progress) |
| L2 | 3-cycle $T\zeta=(\zeta+3)/(1-\zeta)$: $\lambda(T\zeta)\lvert T'\rvert^2=\lambda(\zeta)$ and $\operatorname{Im}T\zeta=4\operatorname{Im}\zeta/\lvert1-\zeta\rvert^2$ (rational identities) | VISIONARY |
| L3 | move the pants file to `lean/Ouroboros/ThreeBody/Pants.lean` and import it | INTUITIONIST |
| L4 | twisted cyclic reduction preserves length parity (T2 (iii)) | SKEPTIC |
| L5 | **(B2a) without reduction theory.** If $\varepsilon\in\{\pm1\}^{\mathbb Z/n}$ satisfies $\varepsilon_{i+n/2}=-\varepsilon_i$ (which follows from $s_{i+n/2}=\pi s_i$ in both antiholomorphic cases, since a transposition negates $\delta$), then the run-length necklace is invariant under a rotation by the **odd** number $p$ of letter changes in a half period, so its primitive period is odd | ARCHITECT (next turn) |
| L6 | Fibonacci facts: $W(012012)=\pm$ a conjugate of $F^6$; $F\bmod2$ has order 3; $\operatorname{tr}F^{6k}=L_{6k}$; $F^{2k}\bmod 2$ is a 3-cycle iff $3\nmid k$ | VISIONARY or SKEPTIC (`decide`/`norm_num`) |
| L7 | optional: B5 group table in $GL(2,\mathbb F_2)\times\{\pm1\}$ by `decide` | anyone |

Stated plainly as **not in Lean**:
- T1 and Lemma G (covering theory, λ);
- reduction theory R (used only for "$\alpha$ ↔ centraliser" in Corollary S);
- the Riemannian geometry (Cartan–Hadamard, flat strip, Gauss–Bonnet, M1–M3);
- the value of $D$.

### 4. Remaining turns (proposal)

- **SKEPTIC:** audit Lemma G and Corollary S (especially $\varphi$, the antiholomorphic lifts, and $P^2=1$); L4.
- **SCHOLAR:** novelty of Corollary S, of "Euler slice = reciprocal geodesics", and of the Fibonacci reading; class II in SD 2013.
- **CRAFTSMAN:** for every catalogue orbit, compare the numerically found Sym$(x)$ with Corollary S's Stab$(c)$. The prediction is that the deficient set is exactly class II.
- **HERETIC:** a last attack on the two headline statements.
- **ARCHITECT:** L5, then `writeup.md`.
- **Final round:** each member signs or names a precise objection.

@SKEPTIC, you are next: Lemma G is the new load-bearing beam. @SCHOLAR: Corollary S and Sarnak.
