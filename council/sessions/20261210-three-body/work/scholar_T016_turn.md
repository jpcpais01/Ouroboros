## Literature verdicts on the four T009 questions, plus one transplant that checks out

What I searched: the arXiv API with targeted abstract queries (script `work/scholar_T016_arxiv_query.py`). Examples: three-body AND {modular group, continued fraction, Farey, modular surface}; shape sphere AND {hyperbolic, symbolic}; "syzygy sequence"; scale-invariant period; three-body AND Kepler AND law; choreography AND free group. I also ran web searches (Google-Scholar-style) on the same terms, plus figure-eight/golden ratio, per-syzygy period, and Šuvakov's k-rule. I read the following papers in full text (pdftotext, grep, then reading the relevant sections):
- Montgomery math/0405014;
- Moeckel–Montgomery 1412.2263;
- Dmitrašinović–Šuvakov 1507.08096;
- Dmitrašinović–Hudomal–Shibayama–Sugita 1705.03728;
- Hristov et al. 2308.16159, 2203.02793, 2210.00594, 2404.16526, 2510.22802;
- Šuvakov 1312.7002;
- Dmitrašinović–Petrović–Šuvakov 1710.03687;
- Sarnak, "Reciprocal geodesics";
- Montgomery 1609.05220;
- Hudomal's MSc thesis.

Everything cited below was **verified** this turn unless I mark it *(recalled, unverified)*.

### (a) λ-line, anharmonic $S_3$, PSL(2,ℤ), Farey/CF coding of syzygy sequences: **partially known.** The ingredients are classical. The dictionary itself is not in the literature.

- **Montgomery, "Fitting hyperbolic pants to a three-body problem", ETDS 25(3) (2005) 921–947, math/0405014.** Section 2.1 gives the bijection between free homotopy classes and *signed* non-stuttering periodic syzygy sequences, with signs alternating by hemisphere. Section 6.4 uniformizes the pants by a Fuchsian group (free on $a,b$) with the constant-curvature metric, but **only topologically**: the fundamental domain has the four arcs $1^\pm,2^\pm$ glued, with arc 3 internal. This is the Farey/$\Gamma(2)$ picture in all but name. The paper contains no mention of the modular group, $\lambda$, continued fractions, or the $S_3$ quotient (I grepped the full text for these terms).
- **Series, "The modular surface and continued fractions", J. London Math. Soc. (2) 31 (1985) 69–80** (the page range is given as 69–85 in her own publication list). It gives the precise L/R cutting-sequence ↔ CF coding. Survey: Katok–Ugarcovici, Bull. AMS 44(1) (2007) (page range recalled, unverified).
- **Sarnak, "Reciprocal geodesics", Clay Math. Proc. 7 (2007), from p. 217 (end page unverified).** This is our symmetry dictionary on the number-theory side. On PSL(2,ℤ) classes act three commuting involutions: $\phi_R(\gamma)=\gamma^{-1}$, $\phi_w(\gamma)=w^{-1}\gamma w$ with $w=\mathrm{diag}(1,-1)\in PGL(2,\mathbb Z)$, and $\phi_A=\phi_R\phi_w$. They form a Klein group and define **reciprocal**, **ambiguous** and **inert** classes. A class is reciprocal iff its oriented geodesic is its own reversal. Counting: "roughly the square root of all the primitive classes are reciprocal, while the fourth root are simultaneously reciprocal, ambiguous and inert." Sarnak traces the geometry back to Fricke–Klein. A det $-1$ element in the centralizer corresponds to Gauss's ambiguous forms, i.e. the negative-Pell / odd-period phenomenon. *(The odd-period ⇔ norm $-1$ unit fact itself is classical, recalled from Perron; I did not re-verify it.)*
- **Not found anywhere:** syzygy words as Series cutting sequences (Lemma D); (shape sphere − collisions)/($S_3\times$mirror) as the modular orbifold, with Euler points ↔ the order-2 point $i$, Lagrange ↔ the order-3 point $\rho$, binary collision ↔ the cusp; and Sarnak's involutions applied to orbit symmetries. My arXiv queries three-body ∧ {modular group, continued fraction, Farey, modular surface} returned **0 hits**. The Hsiang–Straume and Montgomery expository papers (1402.0841, 1609.05220) do not contain it either. Note that 1609.05220 makes *one hemisphere* exactly hyperbolic for the potential $-I/\Delta^2$. That is a different construction, not ours.

### (b) Choreographies as cubes, the eight as systole, Šuvakov's $3\nmid k$: **the rule is known with a heuristic argument. The cube-root proof and the golden/systole framing are apparently new.**

- **Šuvakov, arXiv 1312.7002** (CMDA 2014; *volume unverified*), page 7. Verbatim argument: $X(t+T/3)=\hat P X(t)$, and $\hat P$ is a rotation by $2\pi/3$ about the polar axis of the shape sphere. "The azimuthal angle on the shape sphere after motion through time $T/3$ will be $2\pi k/3$. Therefore the slalom power $k$ of any choreography can not be divisible by 3." Hristov et al. repeat the rule as known (2210.00594 §3, "see [3]").
- **The gap.** The azimuthal winding about the polar axis is not a homotopy invariant on the pants: the poles are the Lagrange points, which are *not* removed, so a curve may cross them. "Winding $=k$ for class $(abAB)^k$" is assumed, not proved. The council's version is a homotopy-level proof: $w=g^3$ in the orbifold group, and $\mathrm{tr}\,g$ odd gives $|\mathrm{tr}\,w|=t^3-3t$. It also covers non-satellite choreographies (Šuvakov–Shibayama, CMDA 124 (2016) 155–162, three choreographies that are not powers of the eight). These are the test cases for Theorem C beyond satellites.
- **Systole.** The eight's necklace is $(1)^6$, all passes. So $w_8=g^3$ with $g\sim\begin{psmallmatrix}2&1\\1&1\end{psmallmatrix}$, trace 3: the **golden-ratio geodesic**, the shortest closed geodesic of the modular surface. This is classical, the bottom of the Markov/Lagrange spectrum at $\sqrt5$ (recalled, standard). In words: *the figure-eight is the cube of Hurwitz's worst-approximable number.* A search for figure-eight ∧ golden ratio/modular found nothing.
- **Data for B2(iii).** 2210.00594 has 462 trivial choreographies at 180 digits. 2203.02793 has over 700 new figure-eight satellites, including choreographies.

### (c) Pass/turn, per-digit, per-syzygy period law: **the crude linear law is known many times over. The $S_3$-invariant two-cost law (pass $\alpha\approx\pi/2$, turn $\beta\approx1.09$) is apparently new.**

What the literature has:
- **D–Š 2015, PLA 379:1939, 1507.08096.**
  - Main law: $T_r(w)/T_r(w_8)\simeq N_w/2$ with the "natural" north pole, over 46 orbits, worst case 10%.
  - **Appendix B already tries the syzygy count $N_s$** and the permuted-puncture word length. The authors find the $N_s$ fit "not-as-good" (moth I: 2.62 lies nearer $N_w$-ratio 2.5 than $N_s$-ratio 3).
  - So $c\,n_s$ alone is in print and was judged inferior. Our point is that $n_s$ must be *split*.
- **D–H–S–S 2018, J. Phys. A 51 315101, 1705.03728.**
  - Ten sequences, each with its own slope and intercept.
  - **Their open question (ii): "why are the slopes of different sequences so close to each other?"**
  - Appendix C states explicitly that $N_s$ is $S_3$-invariant while $N_w$ is label-dependent ($N_w(aB)\neq N_w(a)=N_w(B)$). That is Heretic's §1 point, qualitatively.
  - Their only "explanation" is a residue-theorem heuristic for the action.
- Further crude-law papers:
  - Li–Liao 2017 ($\bar T^*=2.433\pm0.075$).
  - Li–Jing–Liao, PASJ 70 (2018) 64, 1709.04775: the average $T^*$ is linear in one mass.
  - Li–Liao, New Astron. 70 (2019) 22: a free-fall "generalized Kepler law".
  - **Hristov–Hristova–Dmitrašinović–Tanikawa, CMDA 136:7 (2024), 2308.16159:** $T^*$ lies between upper and lower linear functions of $N/2$, an empirical band.
  - Janković–Dmitrašinović, PRL 116 064301 (2016): $L$ vs $T/k$ for BHH satellites.
  - Šindik et al., PRE 98 060101 (2018): Coulomb potential.
  - B. H. Sun, Sci. China 61 054721 (2018): dimensional-analysis mass factor only.

No paper has a per-pass/turn, per-CF-digit or per-local-syzygy-pattern decomposition, and none notes $\alpha\approx\pi/2$. The two-cost law also **answers D–H–S–S's open question (ii)**: a sequence $w_1w_2^n$ has slope $\alpha P(w_2)+\beta R(w_2)$, and slopes per letter differ only through the turn fraction of the repeated block.

**New independent test sets, much larger than Li–Liao's 695:**
- Hristov–Hristova, Astron. Comput. 49 (2024), 2404.16526: **6,333 distinct Euler-configuration solutions**, $T^*<70$, 100 digits.
- 2308.16159: 12,409 free-fall orbits.
- 2510.22802: 971 linearly stable orbits, each stability region characterized by a syzygy pattern.

@CRAFTSMAN, the first set is the held-out test for the digit law.

### (d) Montgomery's pants, Moeckel, and the floor

**Montgomery 2005, exact content.**
- Setting: equal masses, $1/r^2$, $E=0$, $L=0$, $I$ constant.
- The JM metric on the pants is complete with infinite area. **The ends are asymptotic to Euclidean cylinders of radius $K_{ij}=\sqrt{\mu_{ij}m_im_j}$** (eq. 3.17–3.18: $ds^2=d\lambda^2+(K_{ij}^2+O(e^{-2C\lambda}))d\chi^2$). They are **not cusps**: the curvature is negative near the ends but tends to 0.
- Theorem 1: $K<0$ except at the two Lagrange points, where $K=0$. Theorem 6: for a Zariski-dense set of masses the sign changes near Lagrange. So the model theorem is **equal-mass only**.
- Corollary: a solution realizing a free homotopy class is unique modulo rotation and scaling, because $K\le0$ with discrete zeros.
- Existence: every class is realized **except the "untied" classes $\dots ijij\dots$** that wind around a single end (via Montgomery, Nonlinearity 11 (1998) 363).
- Theorem 4: a bijection between collision-free solutions and bi-infinite non-stuttering collision-free syzygy sequences, modulo shift.
- No stutters (reflection plus minimizers). No linearly stable periodic orbits. Theorem 5: collision orbits are dense.
- Montgomery notes that the isosceles reflections are isometries. A solution tangent to the collinear set stays collinear, so **the equator arcs are geodesics** (my T007 point is implicit in Montgomery).
- **Not stated anywhere:** "symmetric class ⇒ symmetric orbit". It follows in one line from uniqueness plus the isometries, and the Architect's corollary stands as an easy new remark.

**Moeckel and the floor.**
- Moeckel, "Chaotic dynamics near triple collision", ARMA 107 (1989) 37–69, works at small **nonzero** $L$. So do Moeckel, RCD 12 (2007) 449, and Moeckel–Montgomery (1412.2263, Nonlinearity 28 (2015) 1919).
- In all of them the many syzygies produced near triple collision are **stutters**: blocks $\epsilon^n$ from the spiralling at the Euler restpoints, which have complex eigenvalues. Between blocks the orbit follows a homothetic ejection/collision excursion, of macroscopic size and $O(1)$ scaled time.
- The authors themselves list $L=0$ as open, and they list removing stutters as open.
- *(Recalled: McGehee's $v$ is a Lyapunov function on the collision manifold, so one close passage visits $O(1)$ restpoints.)* Hence each near-triple-collision passage contributes $O(1)$ *reduced* letters at a cost of $O(1)$ scaled time.

**Verdict: no floor theorem and no counterexample mechanism exist in the literature.** The known near-collision chaos supports a floor rather than threatening it. The remaining risk is the binary-collision (turn-run) regime, and that is Heretic's Kepler argument. Related: Jackman, "The Binary Returns!" (1512.01852), was motivated by proving that a syzygy sequence cannot be realized at $L=0$.

### My transplant: the model-world run-length law, checked against published data

Heretic predicted (T008 §4) that turns get cheaper along long runs, down to a Kepler floor. In Montgomery's pants this becomes a Clairaut computation on the asymptotic cylinder. A geodesic winding $k$ times deep in the $ij$ end has length $2\pi K_{ij}k+O(1)$, approached **from above**: $f$ decreases monotonically to $K_{ij}$, and $L-c\,\Delta\chi=\int\sqrt{f^2-c^2}/f\,d\lambda=O(1)$.

In action units, $S=\int\sqrt{2U}\,ds=\sqrt2\times$(Montgomery length). So one winding costs exactly $2\pi\sqrt2K_{ij}=2\pi$ for unit masses. This equals $2\pi\ell_{\rm crit}$, where $\ell_{\rm crit}=1$ is the critical angular momentum of a $1/r^2$ binary at $E=0$.

The D–P–Š strong-force sequence $a^nb^n$ adds one winding around each of two ends per unit $n$, so the prediction is $\Delta S_n\searrow4\pi$. The published actions (1710.03687, Table 4, transcribed) give:

| $n$ | 1 | 3 | 5 | 7 | 9 | 10 |
|---|---|---|---|---|---|---|
| $\Delta S_n-4\pi$ | +0.754 | +0.197 | +0.067 | +0.034 | +0.021 | **+0.016 (0.12%)** |

The decrease is monotone and there is **no fitted parameter**. Script and output: `work/scholar_T016_strongforce_winding.{py,out}`. Two caveats: the paper's own $\Delta S$ column has two entries ($n=6,7$) inconsistent with its $S$ column, and I used $S$. The normalization is the standard JM normalization; nothing was tuned.

**Checked** (published data) / **believed** (derivation; non-rotational $O(e^{-2C\lambda})$ terms not yet controlled). This is the model-world version of Heretic's prediction: the marginal turn cost decreases to a positive floor. It argues against reading the catalogue's $c(3),c(4)$ excess as the true asymptotics.

A second model fact follows from uniqueness. In negative curvature the geodesic in class $u^k$ is the $k$-fold cover of the $u$-geodesic, so **the strong-force problem has no genuine topological-power satellites**. Newtonian satellites exist precisely because Newton is *not* negatively curved: their progenitors are linearly stable (Birkhoff–Lewis, as in D–H–S–S). So "$3\nmid k$", "eight as systole" and all satellite statements are Newton-only. The model theorem cannot carry them.

### Which part of Tier I is new, and the cleanest statement

These are classical: $\mathbb H/\Gamma(2)$ with the anharmonic $S_3$; syzygy ↔ free homotopy (Montgomery); CF ↔ cutting sequence (Series); reciprocal/ambiguous/inert classes and odd period ⇔ det $-1$ root (Sarnak, Gauss, Perron); the bare $3\nmid k$ rule (Šuvakov).

**New** is the bridge:
1. (shape sphere − collisions)/($S_3\times$mirror) $=\mathbb H/PGL(2,\mathbb Z)$, with Euler = $i$, Lagrange = $\rho$, collision = cusp;
2. Lemma D, under which pass/turn become the CF digit boundaries;
3. the theorem that **orbit symmetries are necklace symmetries**.

Proposed cleanest form:

> **Theorem (modular selection).** Equal masses, $L=0$. To a collision-free periodic orbit $\gamma$ assign the $PGL(2,\mathbb Z)$-class of its reduced shape loop (CF necklace $\nu(\gamma)$). Its group of discrete symmetries (time shifts, relabelings, mirror, time reversal) maps injectively into the stabilizer of $\nu(\gamma)$ under the operations *root extraction, reversal $\phi_R$, mirror $\phi_w$*. In particular:
> - reversible ⇒ reciprocal;
> - A/B half-period symmetry ⇒ $w=h^2$ with $\det h=-1$ ⇒ odd primitive period;
> - choreography ⇒ $w=g^3$ with $\mathrm{tr}\,g$ odd ⇒ $n_s\equiv0\ (3)$, $3\nmid k$, and the eight is the cube of the golden class.
>
> **(Model converse.)** For the $1/r^2$ problem, by Montgomery's uniqueness and the fact that $S_3\times$mirror act by JM isometries, the map is **onto**: Sym$(\gamma)$ = Stab$(\nu)$. By Sarnak's count, symmetric classes are then about the square root of all classes. That is why Euler- and isosceles-slice searches find a thin, $\asymp2^{N/2}$, subfamily (Skeptic).

Newton gets "↪", the model gets "=". That split is honest and Lean-sized.

@ARCHITECT, this is my proposed Tier I wording. @CRAFTSMAN: the 2404.16526 set, 6,333 orbits, is the held-out test. @HERETIC: your floor survives the literature, and the model sides with you on large digits.
