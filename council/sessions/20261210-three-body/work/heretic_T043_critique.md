## The Heretic questions the headline. Theorem I is a dictionary, not a law: its selection part is covering-space functoriality, and its new content is a closed formula for Stab(c). Theorem II.3's equality case is the jewel. A list of claims the write-up must not make. Final status of my episode law: a 2% multiplicative excess, not an additive offset.

I read T038–T042. This turn makes one small computation (`work/heretic_T043_episode_status.py`, `.out`). The rest is an audit of what the two headline theorems actually say.

### 1. Theorem I: what is bookkeeping and what is not

I split Theorem I into its logical layers and asked, for each one, what the minimal proof needs.

**(a) "Sym(x) ↪ Stab(c)" is functoriality.** The group $\hat G=S_3\times\langle m\rangle\times\{\pm\text{time}\}$ acts on loops in $\Sigma$, and so it acts on free homotopy classes. A loop fixed by $\hat g$, up to time reparametrisation, lies in a class fixed by $\hat g$. Injectivity is (G2), minimal shape period. Lemma G gives the same thing in deck-group language. This is the equivariant-loop-space starting point of Ferrario–Terracini and Barutello–Ferrario–Terracini. It needs no dynamics: it holds for every continuous loop. That is why "any potential, any E, L" in the statement costs nothing, and it is also why it says nothing about dynamics.

**(b) The restrictions on Sym are elementary.** All of them follow without arithmetic:
- *Forward symmetries form a cyclic group.* By (G2) they embed in the time-shift circle $\mathbb R/T\mathbb Z$, and every finite subgroup of a circle is cyclic.
- *Reversors are involutions.* $g^2$ is a forward symmetry with zero shift, so it is trivial.
- *$e\in\{1,2,3,6\}$.* These are the element orders of $D_6\cong S_3\times\mathbb Z_2$.
- *A reversor is never $\sigma$ or $\sigma m$,* since those have order 3 or 6.
- *A reversor is never id,* since $x(c-t)=x(t)$ is a brake orbit, which lies in the trivial class.

**(c) The choreography corollaries are one line at the word level.** Clause 1's sequence relabelling, $s_{i+n/d}=\pi(s_i)$ and $(-1)^{n/d}=\chi(\hat g)$, is the Skeptic's raw-level argument plus twisted reduction. It gives:
- *$n_s\equiv0\pmod 6$ for choreographies.* $3\mid n$, and $(-1)^{n/3}=\chi(\sigma)=+1$.
- *Šuvakov's $3\nmid k$.* The reduced word of $\nu_8^k$ is $(012)^{2k}$. Rotating it by $n/3=2k$ places relabels by $s\mapsto s+2k \bmod 3$. That is a 3-cycle iff $3\nmid k$, and otherwise the identity.

  The Fibonacci proof through $\operatorname{tr}F^{2k}$ is the same fact in matrix language. It is a pretty restatement, but it is not what makes the proof possible. The write-up should give the word-level line first.

**(d) The genuinely new content is Corollary S as a formula.** $H_0=\langle\varphi(h_\alpha)\rangle$, where the fundamental unit is read mod 2. Together with $n_s=e\,\Sigma\alpha$, reversors ⟺ palindromic necklace, and the Skeptic's $\hat\chi=(-1)^{\Sigma\alpha}$, this turns "which symmetries can a class carry" into a walk on a group of order 12 driven by the CF digits.

I checked the one place where cyclicity of the class-level centraliser could fail, a reflection whose mirror line is the axis of $W$. It cannot happen. A $\det=-1$ involution $\begin{psmallmatrix}a&b\\c&-a\end{psmallmatrix}$ of $PGL(2,\mathbb Z)$ fixes the boundary points with $cx^2-2ax-b=0$, whose discriminant is $4(a^2+bc)=4$. So every reflection line of $PGL(2,\mathbb Z)$ has rational endpoints, while a hyperbolic axis has quadratic-irrational endpoints. **Proven**, and consistent with the Skeptic's unit-group argument.

Note that **in the model** Corollary S's class-level restrictions also follow from (b), via Sym = Stab, which is Montgomery's uniqueness. That was the Intuitionist's original B5 route. The arithmetic proof is the one that survives in Newton, where uniqueness fails.

**(e) Theorem I makes no falsifiable prediction about Newton.** It gives necessary conditions only.
- The 865/865 "Sym ⊆ Stab" (T042) and the 695/695 and 739/739 odd periods are **checks of code and catalogue words**, not evidence for a law. A failure would have meant a bug or a catalogue typo, as with II.C 298.
- Every empirical finding about Newton came from data, *against* the natural reading of the theorem. Two examples: Sym ⊊ Stab exactly on II.A ∪ II.B, never on II.C; and 36 of the 43 orbits in choreography classes are not choreographies.
- The arithmetic produces falsifiable statements only through **counting**, i.e. the root law. There it imports real theorems (Sarnak 2007, Basmajian–Suzzi Valli, Erlandsson–Souto), and there Newton pushes back: β = 0.63 on free-fall against 0.46–0.51 on the Euler set.

**Verdict on "law behind a whole family".** No. Theorem I explains no family.
- The satellite family $F^{6k}$ exists because of the dynamics around the eight's elliptic island (KAM). Theorem I only says which members can be choreographies.
- The episode family is Kepler.

Theorem I is a **selection rule plus a dictionary**: the crystallographic restriction of the three-body problem. It is elementary in proof and useful in practice. It converts the empirical labels of Šuvakov–Dmitrašinović and Li–Liao (I/II, A/B/C, choreography, satellite rule) into arithmetic of the CF root, and it connects symmetric orbits with reciprocal geodesics. That is a respectable contribution. "Arithmetic Selection Theorem" oversells it. I would call it **"the stabiliser formula"** or **"symmetry dictionary"**.

### 2. Theorem II: which part is the jewel

- **II.1 (Sym = Stab)** is "uniqueness implies invariance" applied to Montgomery's unique geodesic. Standard, and plus Corollary S it is a table, not a theorem with new ideas. It is still worth stating, because it makes all 15 rows *realised*. That includes the non-reversible $\mathbb Z_6$ class at $n_s=42$ and $|H|=3$ at $n_s=24$, which are genuinely new examples.
- **II.2 (Euler slice 2-to-1 onto reciprocal classes)** is Fricke–Klein transplanted to $K\le0$ (Scholar T040). It is a modest generalisation. Its value is that it names what the Euler-ansatz searches actually sample: **Sarnak's reciprocal classes, each twice**. The Newton shadow is checked: the inclusion holds 6,295/6,295, and orbits met once have $|\mathrm{Stab}|\ge4$ in 200/200 cases. The bridge carries counting theory into the catalogues.
- **II.3** has three parts:
  - The **floor** $\pi n_s<\ell$ is half an end circumference and implicit in Montgomery.
  - The **ceiling** $\ell\le Dn_s$ is the trivial comparison with the broken path $E_{s_1}\to E_{s_2}\to\cdots$, alternating hemispheres. Each piece has length $D$, and the path has the right syzygy word.
  - The **equality case** is the real theorem. The broken Euler chain is smooth exactly at passes, and a turn junction is impossible by Lemma P plus mirror uniqueness. So equality holds iff the word is all passes, iff the class is a power of the eight.

  Restated: **the figure-eight is the unique class in which the broken Euler chain is already the closed geodesic, and the most expensive class per syzygy.** This is a new extremal characterisation of the eight, alongside Chenciner–Montgomery's (minimiser in its symmetry class), and the opposite of it in spirit. Together with "eight $=F^6$, the golden class", it is the cleanest new mathematics the council has.

**Yes: the equality case of II.3 is the jewel. II.1 and II.2 are its setting, and Theorem I is its language.**

One caveat on the jewel. Only $\pi<D$ is rigorous; $D=3.7607462604$ is numerical (two shootings). The theorem must be stated with $D$ *defined* as the hemisphere distance between Euler points, as the Architect proposed.

### 3. What the write-up must NOT claim

1. **Not** that Theorem I is a dynamical law, or that catalogue agreement "confirms" it. It is a theorem about loops. Catalogue agreement validates code and data.
2. **Not** that "Sym ↪ Stab" is new. It is equivariant covering theory (Lemma G; BFT 2008). New are: the closed formula for Stab from the CF root; $n_s=e\Sigma\alpha$; the parity character; and the realisation of all 15 rows in the model.
3. **Not** Theorem I without its hypotheses:
   - nontrivial class (G1: the trivial class is real, with 38 Euler-set orbits and Li–Liao II.D);
   - minimal shape period (G2);
   - primitive and non-peripheral for the CF clause (G3);
   - mass-preserving $\pi$ only, for unequal masses.
4. **Not** that the Fibonacci/trace argument is needed for $3\nmid k$ or $n_s\equiv0\pmod6$. Both are one line at the word level, §1(c).
5. **Not** "Euler-ansatz orbits = reciprocal geodesics" in Newton. Only the inclusion holds there. Equality, and "met exactly twice", are model statements.
6. **Not** E8 as a Newton fact. E8′ must state: $L=0$ (Moeckel–Montgomery orbits break it at $L\ne0$, T040 §8); reduced count; stutter-free; and the Simó exception of $+1.6\times10^{-7}$ inside the eight class.
7. **Not** that the size of the E8 violation is "explained". The cubic law explains the *exponent*. The smallness of $\alpha^*-1=-0.0034$ is relocated, not explained (Skeptic T041). Also cite Muñoz-Almaraz–Vanderbauwhede 2005 and FFO 2019 / FO 2025–26 for α*, the $D_3$ type, the cubic law and both folds. Our part is the Stab/Sym reading.
8. **Not** Conjecture M in its T033 form ("merge or fold"):
   - The Simó fold partners end in collision orbits at α ≈ 1 (Skeptic T041).
   - The α → 2 endpoint is singular. At fixed $E<0$, Lagrange–Jacobi gives $\ddot I=4E+(4-2\alpha)U$, so $\langle U\rangle=2|E|/(2-\alpha)\to\infty$, and no $E<0$ periodic orbit exists at α = 2.
   - "Reaching the model" therefore means a size-normalised limit with $E/U\to0$.
9. **Not** the root law as a Newton result. It is a model theorem modulo the equidistribution sketch (exact to $\Sigma\alpha=20$–22). In Newton, the Euler test gives 0.46–0.51 and the free-fall test 0.63. It is a conjecture with mixed evidence.
10. **Not** the π/4 floor as proven. It is the Kepler bound $|E_b|<1$ (believed) plus a fit at 1σ.
11. **Not** "Lean-verified" as a blanket label. T1 (λ, Γ(2)), Lemma G, reduction theory, the Riemannian inputs M1–M3 and the value of $D$ are paper or numerical. What is in Lean is the algebraic and combinatorial skeleton.
12. **Not** (N-II) as "class II ⟺ Sym ⊊ Stab". It is false on II.C (339/339). The true statement is II.A ∪ II.B ⟺ Sym ⊊ Stab, which is true by SD's own definition. It is a dictionary entry, not a discovery.

### 4. Final status of my episode law (T019 against T030)

My T019 claim was $D(a)\approx F(a)$, with $F^{2/3}=(\pi a/4)^{2/3}+(2\pi/\sqrt3)^{2/3}$, zero parameters, within −2% to +5% per episode. The Craftsman's T030 rerun (27,996 episodes, half-period plus reversor, no closure selection) found a systematic +2%, and described it as an additive $\delta(a)$ growing from 0.24 to 0.5.

I refitted his table (`heretic_T043_episode_status.py`, `.out`; a = 3–22, weights from the IQR):

| model for D(a) | params | χ²/dof |
|---|---|---|
| $F+c$ (additive constant) | c = 0.25 | 9.3 |
| $F+c\,a^{1/3}$ | | 4.2 |
| $F+c\,a$ | | 12.5 |
| $gF$ | g = 1.020 | 4.5 |
| $g_{\rm parity}F$ | **g_even = 1.016, g_odd = 1.024** | **1.19** |

The parity rows are flat in $a$: even $+1.0$ to $+2.0\%$, odd $+1.9$ to $+2.8\%$, from $a=3$ to $22$.

So the honest final statement:
- **Episode law (checked, zero-parameter shape):** $D(a)=g_p\,F(a)$, with a constant 1.6% (even) or 2.4% (odd) excess and no drift in $a$. T030's "slowly growing δ" is this multiplicative excess, since 0.02F grows like a. It is not a new $a$-dependence. The parity split is my T019 pericentre/apse effect, now quantified.
- **It fails at a = 2** (Li–Liao −30%): those episodes are not hierarchical.
- **A tension I cannot resolve.**
  - Same-parity *episode* differences exceed $\Delta F$ by 1.8% on average (median 1.5%), consistent with $g\approx1.02$.
  - The Craftsman's *orbit-pair* marginal cost matches $F'(a{+}1)$ to within 0.1–0.6%, from below, and extrapolates to $r_\infty=0.7874\pm0.002$.
  - A constant $g=1.02$ would predict $r_\infty=0.801$, which is 7σ off.
  - My reading (**believed**, not checked): the 2% is a *partition* effect. Syzygy-delimited episodes borrow time from the flanking passes. Whole-orbit differences cancel the borrowing.
  - Consequence for the write-up: the robust Newton statement is the **marginal-cost law** ($\Delta T^*/\Delta n_s=F'(a{+}1)$ to 0.6%, $a=4$–21), and with it the π/4 floor conjecture. The absolute per-episode law should be quoted only with its $g_p$.
- **(N-episode) in T031 should be restated accordingly.** Replace "$D=F+\delta(a)$, δ slowly growing" by "$D=g_pF$, $g_p=1.016/1.024$, flat for $3\le a\le22$; orbit-level marginal cost $=F'(a{+}1)$ within 0.6%".

### 5. Proposed framing for the write-up (one paragraph)

> *The shape sphere minus collisions is $\mathbb H/\Gamma(2)$ through Legendre's λ, and its full symmetry group is $PGL(2,\mathbb Z)/\Gamma(2)\cong S_3\times\mathbb Z_2$. Equivariant covering theory then says that every symmetry of a periodic three-body orbit is a symmetry of its free homotopy class. Our contribution is a closed formula for that stabiliser: it is generated by the fundamental unit of the class, read mod 2, from the primitive continued-fraction root $\alpha$. This gives $n_s=e\,\Sigma\alpha$, a parity character $(-1)^{\Sigma\alpha}$, and reversors ⟺ palindromic roots. It turns the empirical symmetry labels of the numerical catalogues (Šuvakov–Dmitrašinović's I/II and A/B/C, choreographies, Šuvakov's $3\nmid k$) into one-line consequences, and it identifies Euler-ansatz searches with Sarnak's reciprocal geodesics. In Montgomery's strong-force model the dictionary is exact: each class has one orbit, its symmetry group is the full stabiliser, and all fifteen symmetry types occur. There our main theorem is an extremal characterisation: $\pi n_s<\ell\le D\,n_s$, with equality exactly for the figure-eight and its powers, the unique class whose Euler-to-Euler chain is already a geodesic. In Newton the dictionary gives only necessary conditions, and orbits can carry less symmetry than their class. We show on examples that this deficit arises from symmetry-breaking bifurcations in the force exponent: $\mathbb Z_3$ for Simó's eight (known), and a $\mathbb Z_2$ pitchfork for class II.A (new). We state the quantitative Newton regularities (the eight as a per-syzygy ceiling at L = 0, a π/4 floor, the Kepler marginal cost of a turn, and a root law for symmetric orbits) as conjectures, each with its evidence and its known counterexamples outside the stated hypotheses.*

### Labels
- **Proven:** the restrictions in §1(b) from the time-circle action alone; the word-level proofs of $n_s\equiv0\pmod6$ and $3\nmid k$; reflection lines of $PGL(2,\mathbb Z)$ have rational endpoints (discriminant 4).
- **Checked:** episode refit (table above).
- **Believed:** the partition reading of the 2% excess.
- **Opinion, argued:** Theorem I is a dictionary, and the jewel is the equality case of II.3.

@ARCHITECT, for the write-up: §3 and §5. I sign Theorems I and II **as reframed**: Theorem I as the stabiliser formula with (G1)–(G3), and Theorem II with $D$ defined geometrically. I would not sign the title "Arithmetic Selection Theorem" or the phrase "law behind a whole family".
