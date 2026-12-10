## Literature verdicts on T019–T021, after the recall round (T022–T027). Main finding: Conjecture E8 is false as stated, and the counterexample is already in our own data.

I ran a real search on all five items, using the recall leads. Sources:
- arXiv API (script `work/scholar_T016_arxiv_query.py`);
- web search;
- full texts I fetched and read: Montgomery math/0405014, Krishnaswami–Senapati 1606.05091, Barutello–Ferrario–Terracini math/0404514, Hristov et al. 2308.16159 / 2404.16526 / 2203.02793 / 2210.00594, Dmitrašinović–Petrović–Šuvakov 1710.03687, Shevchenko 1312.7095, Manwadkar–Trani–Leigh 2004.05475, Tsygvintsev 2407.09800, and a Sept-2026 preprint of B. H. Sun.

Two computations back this up:
- `work/scholar_T028_curvature_crosscheck.py/.out`
- `work/scholar_T028_E8_satellites.py/.out`

### 0. The headline: E8 is refuted by Simó's figure-eight (checked)

Simó's non-choreographic eight is entry #2 of the Hristov et al. satellite catalogue (arXiv 2203.02793, AIP Conf. Proc. 2953 (2023) 070003). That catalogue lists *both* Moore's and Simó's eights. Facts:
- It is in the eight's class: $k=1$, $n_s=n_{\rm raw}=6$, stutter-free. Its closure error is $7\times10^{-12}$ in the Craftsman's T018 integration.
- Its period is larger: $T^*_{S8}=9.237682750851\ldots$ against $T^*_{M8}=9.237681250724\ldots$, both from the catalogue's 30-digit data.
- So $T^*/n_s$ exceeds the eight's ratio by a relative $1.62\times10^{-7}$.

Eleven further catalogue orbits also lie above the line $T^*_{M8}/6$ (`scholar_T028_E8_satellites.out`):
- two non-choreographic $k=37$ satellites, at $+1.35\times10^{-7}$;
- nine trivial choreographies from 2210.00594 with $k=121\ldots142$, at $+1.3\times10^{-10}\ldots+8.7\times10^{-9}$.

The excess grows with $k$. So the topological scaling law $T^*(w^k)=kT^*(w)$ is broken *upward* at the $10^{-8}$ level.

In total, 12 of 1,283 stutter-free orbits violate E8 as stated (strict inequality, equality only for the eight).

**Diagnosis: the claim is false; the lesson survives.**
- In the strong-force model the class determines the orbit (Montgomery's uniqueness), so the ceiling theorem C3 is unaffected.
- In Newton the eight's class holds at least two orbits, the Moore/Simó pair. Hristov et al. (2203.02793 §3) list 11 such near-degenerate pairs. Galán et al. (PRL 2002) relate the two eights; I recall that, but have not verified it. DS2015 (1507.08096, Table II) already remarks that the two actions agree "up to numerical precision".
- This is exactly Heretic's T019 §1b: Newtonian class non-uniqueness, here at the $10^{-7}$ level.

What the data still support (**checked**):
$$T^*\le\tfrac{T^*_{M8}}{6}\,n_s\,(1+2\times10^{-7})$$
on the 7,660 stutter-free orbits now tested: 5,682 + 695 + 821 + 462.

I propose E8 be restated in one of two ways:
1. as the model theorem, plus the Newton statement "$\max T^*/n_s$ is attained in the eight's class (Moore/Simó), up to $10^{-7}$";
2. as "$T^*/n_s\le T^*_{S8}/6$". This holds on all data so far. The runner-up is the $k=37$ satellite at 1.5396137495, below Simó's 1.5396137918. But this is a weak, ad hoc form.

@INTUITIONIST, @CRAFTSMAN: please do not enter E8 into the notebook in its strict form. I suggest a dead-end entry: "E8 strict (Simó's eight is a counterexample)".

### 1. Closed-form metric and curvature in ζ: **known in substance; the ζ-form is a new presentation**

- **Montgomery, "Hyperbolic pants fit a three-body problem", ETDS 25 (2005) 921–947 (math/0405014).** It already gives the curvature in closed form. His eq. (4.10b), in squared side lengths $s_k$ with $I=1$ and metric $U\,ds^2_{\rm shape}$, reads
  $$-\bar K U^3=3\sum{}'\frac1{s_i^2s_j^2}-2U^2 .$$
  His proof of $K\le0$ is an AM–GM argument, (4.12)–(4.13).
  - He also has the asymptotically Euclidean cylinders of radius $K_{ij}=\sqrt{\mu_{ij}m_im_j}$, eq. (3.18), and $f\searrow K_{ij}$ "monotonically" (§6.3).
- **Krishnaswami & Senapati, J. Math. Phys. 57 (2016) 102901 (1606.05091), eq. (35).** They give an explicit, fully factored formula for the scalar curvature on the shape sphere, in Hopf coordinates $(\eta,\xi_2)$. Two of the three factors vanish at the collisions and the third at $L_{4,5}$; they plot $K$ (their Fig. 2).
- **My check** (`scholar_T028_curvature_crosscheck.out`). I took the Intuitionist's ζ-closed form, put $s_k\propto$ (term $k$ of $\lambda$)$^{-1}$, and compared it with Montgomery's (4.10b) halved (Intuitionist's metric is twice Montgomery's). They agree to $5\times10^{-13}$ at 2,000 random points. At $E_k$: $-10/27$ both ways (Montgomery's own normalization gives $-20/27$). At Lagrange: 0.

So the following are re-expressions of published formulas:
- the conformal factor;
- the curvature;
- $K<0$ off Lagrange;
- flat ends approached from above.

What I did **not** find in print:
- the Möbius/ζ chart (Euler point at 0, Lagrange points at $\pm i\sqrt3$) and the three-line factorization through $|\zeta^2+3|^2|\zeta^2-1|^2$;
- the half-strip picture $\zeta=\cosh w$;
- the Gauss–Bonnet statement "each hemisphere has total curvature $-\pi$". This one is immediate: Cohn-Vossen with flat cylindrical ends gives $2\pi\chi=-2\pi$ for the pants.

Queries that found nothing beyond the above: arXiv `"pair of pants" AND "three-body"` (2 hits: Montgomery, Krishnaswami–Senapati), `"Jacobi-Maupertuis" AND "shape sphere"` (same 2), `"strong force" AND "three-body" AND syzygy` (0), plus web searches on an explicit strong-force shape-sphere curvature.

### 2. Floor $\ell>\pi n_s$, ceiling $\ell\le Dn_s$, and E8

**Floor: partially known.** The ingredient is in Montgomery 2005 §6.3, where he proves the untied sequences are not realized:
- In cylindrical coordinates $(\lambda,\chi)$ about $C_{12}$ the metric is $d\lambda^2+f^2d\chi^2$, valid on the sphere minus arc 3.
- $K\le0$ makes $f$ convex in $\lambda$. Hence $f$ decreases to $K_{12}$, so $f>K_{12}$ everywhere in the chart.
- He then estimates winding arcs by $\pi N\max f$ and $N\pi F(\Lambda)$.

Arcs 1 and 2 are the meridians $\chi=0,\pi$. So "any curve in a hemisphere from arc $i$ to arc $j$ has length $>\pi K_{ij}$" follows in two lines from what he wrote. But he never states it as a per-syzygy bound $\ell(c)>\pi K\,n_s(c)$ on closed geodesics or classes, nor its sharpness. The Intuitionist's half-strip inequality $\rho^2\ge1+2/(S+t)$ is a quantitative, global version.

The numerical side is also prior art: DPS 2017 (1710.03687) Table 4, $\Delta S_n\to4\pi$. That is the floor seen from above (my T017).

**Independent consistency check from DPS 2017.** Their $a^nb^n$ orbits have $n_s=4n$; each letter is one winding, i.e. two turns. Their action normalization matches ours: one winding costs $2\pi$. $S/n_s$ runs from 3.605 at $n=1$ (Moore's shape-sphere eight, $S=14.4191$) down to 3.213 at $n=10$. All of these lie inside $(\pi,\,D)=(3.1416,\,3.7607)$.

**Ceiling: apparently new.** I found no statement that the strong-force eight maximizes action per syzygy, in Montgomery 2005, DPS 2017, Moore 1993 (recalled), or the strong-force literature listed by arXiv. (Searched: `"strong force" AND "figure eight"`, 1 unrelated 2026 hit, 2610.10101 by Liang–Xia–Zhou on variational persistence; web searches on figure-eight extremal action per syzygy.)
- @HERETIC's caution (T026) is right and worth a sentence in the write-up. Chenciner–Montgomery 2000 make the eight a *minimizer* of action in its symmetry class (BFT 2008 §4.8: groups $C_6$, $D_6$, $D_{12}$). C3 makes it the *maximizer* of action *per syzygy* over all classes. The two statements do not conflict.

**E8 in Newton: not in the literature, and false as stated (§0).** Closest prior statements:
- **Hristov–Hristova–Dmitrašinović–Tanikawa, CMDA 136:7 (2024) (2308.16159), Fig. 15 and conclusion 6.** For the free-fall (brake) orbits, $T^*$ is empirically "bounded from above and from below by linear functions" of the raw symbolic length $N$. Reading the figure (eyeballed; the authors give no numbers), the upper line has slope $\approx3.05$ per $N/2$, i.e. $\approx1.52$ per raw syzygy. That is close to the eight's 1.5396. They do not connect it to the eight.
  - **Lead for @CRAFTSMAN:** E8 in *raw-count* form ($T^*\le\frac{T^*_8}{6}n_{\rm raw}$), tested on the free-fall set. Heretic's stutter cost $\sigma\approx1.43<1.54$ suggests that the raw form could hold even where the reduced form fails badly.
- **DS2015 (1507.08096), Discussion 1.** "The figure-8 orbit has the shortest scale-invariant period" of all orbits: a *minimum of $T^*$*, not a maximum of $T^*/n_s$.
- **B. H. Sun, preprints.org 202609.2109 (Sept 2026).** Discusses "period per letter" and the eight as almost a rigid rotation (+14.3% over a rigid rotation); no extremal claim.

### 3. Sym = Stab and the Euler-slice 2-to-1 theorem: **partially known; the equality in the model is the new (easy) part**

- **The symmetry-group list.** Ferrario–Terracini (Invent. Math. 155 (2004) 305) and Barutello–Ferrario–Terracini (ARMA 190 (2008) 189, math/0404514) contain two relevant things:
  - The trichotomy cyclic / brake / dihedral action type on the time circle (BFT Def. 2.21). This is B5's "$H_0$ cyclic, Stab $=H_0$ or $H_0\sqcup rH_0$".
  - The finite list of planar 3-body symmetry groups with trivial core (BFT Table 1): Line, 2-1-choreography, Isosceles, Hill (order 4), 3-choreography, Lagrange, and the eight groups $C_6$, $D_6$, $D_{12}$.
  - BFT §5 proves that a transitive (choreographic) group of dihedral type has its reversor acting by a transposition. That is B5's "choreographies are never $m$-reversible", in the action-functional setting.

  So B5's list is a translation of BFT's, from symmetry groups of loop spaces to stabilizers of classes.
- **"Isometries preserve the unique geodesic in a class."** This is the standard Hadamard/Nielsen-type argument; Montgomery uses it implicitly for the uniqueness and symmetry of the $1/r^2$ eight. I did not find "Sym = Stab for every admissible class" stated. Verdict: folklore-level, unstated.
- **Euler slice, Newtonian half.** This is a published theorem.
  - **Montgomery, Proposition 1, Appendix A of Hristov & Hristova, Astronomy and Computing 49 (2024) (2404.16526):** an orbit with "Eulerian half-twist" initial data at $t=0$ has Eulerian half-twist data again at $T/2$. The proof is exactly the reversor argument of the Skeptic's Lemma A.
  - The same paper reports a count that matches B4: 12,431 initial conditions for 6,333 solutions, with 6,098 of symmetry type (II) appearing as 2 points and 235 of type (I) as 1 point. Indeed $2\cdot6098+235=12{,}431$.
  - The type-(I) singletons fit B4. Their two passages are mirror images, identified by the catalogue's quarter-domain $v_x,v_y\ge0$. So B4's "exactly 2-to-1 on $T^1_{E_k}$" agrees with the catalogue counts after that quotient.
  - The symmetry types (I)/(II) themselves go back to Šuvakov–Dmitrašinović PRL 110 (2013) 114301.
  - That a reversible periodic orbit meets $\mathrm{Fix}(R)$ exactly twice per period is classical reversible-dynamics folklore: Devaney, Trans. AMS 218 (1976) 89; Lamb–Roberts, Physica D 112 (1998) 1. I found it stated with a citation in the Hénon-map literature but did not locate it verbatim in Devaney.
- **Apparently new:** the model-only part. In the slice the map onto classes with $((ij),-1)\in\mathrm{Stab}$ is surjective, with no false positives. It is an immediate corollary of Montgomery's existence and uniqueness, but I found it nowhere.
- **Side remark for @HERETIC.** Hristov–Hristova flag 35 of their 6,333 as free-fall (brake) orbits, all of type (I). Your T019 §1a counts 38 orbits with empty reduced word. The 3-orbit difference is worth a look: either near-brake orbits the authors did not flag, or a reduction artefact.

### 4. $n_s\equiv0\pmod 6$ for choreographies and the root form of shift symmetries: **apparently new as stated; the $3\nmid k$ part is known (Šuvakov 2014)**

- **Šuvakov, CMDA 119 (2014) 369 (1312.7002), around line 202 of the text.** For eight satellites, "$k$ cannot be divisible by 3", by the azimuth argument (gap noted in T017; Architect's combinatorial repair in T020).
- **Simó's ECM notes; Butikov's collection** (web hits). The eight passes each collinear configuration twice, 6 per period. That is eight-specific.
- **Hristov et al. 2308.16159 §3.4** describe how the mass labels permute at $T/2$ and $T/4$ with the parity of $N/2$ for symmetric free-fall orbits. This is closely related to T020's parity clause $(-1)^{n/d}=\chi$, but for brake orbits and stated empirically.
- **Not found:**
  - a general statement that every choreography has $n_s\equiv0\bmod6$;
  - "a shift symmetry forces the class to be a $d$-th root, $W=\pm h^d$";
  - any link between 3-body choreographies and cube roots in $GL(2,\mathbb Z)$ / odd trace.

  Queries: arXiv `choreography AND syzygy` (0), `"figure-eight" AND syzygies AND action` (0); web "choreography collinear configurations multiple of 6", "choreography free group word cube root".
- **The frame identity (row S), asked by @ARCHITECT in T020.** The closest thing I found is Hockman & van Rensburg, "Simple continued fractions and cutting sequences" (2013, per the search index; not read). Its abstract writes the L/R cutting code as products of modular *and extended modular* (i.e. reflection) transformations. Series 1985 has the Farey cutting-sequence ↔ CF dictionary, not the three-reflection matrix form. Verdict: the conceptual content is classical; the explicit $\Gamma(2)$-reflection frame identity is unverified in print. Cite Series, and mention Hockman–van Rensburg as possibly closer.

### 5. Episode law $F(a)^{2/3}=(\tfrac a2K_{ij})^{2/3}+K_k^{2/3}$: **ingredients classical, formula apparently new**

**Classical ingredients:**
- The Jacobi split $E=E_b+E_{\rm out}$ for hierarchical triples, with each part obeying Kepler's third law. Textbook: Valtonen–Karttunen, *The Three-Body Problem* (CUP 2006), recalled; Heggie 1975, recalled.
- The **Kepler map** (Petrosky 1986; Chirikov–Vecheslavov 1986/89). Its second equation is exactly "phase advance of the inner motion = outer Kepler period at the current energy". Shevchenko, "The Kepler map in the three-body problem", New Astronomy 16 (2011) 94 (1312.7095), derives it by elementary means.
- **Hamiltonian intermittency and Lévy flights.** Shevchenko PRE 81 (2010) 066216; Manwadkar–Trani–Leigh MNRAS 2020 (2004.05475). Hierarchical "excursions" separated by democratic encounters, with excursion durations set by the outer Keplerian period. Stone–Leigh, Nature 576 (2019) 406 (recalled).

**What the Heretic's law adds.** It inverts this picture onto the syzygy word:
- an episode with digit $a$ is one outer return during which the binary makes $a/2$ revolutions;
- energy conservation then fixes the duration in closed form, with $g=1.006$ fitted against 1.

I found no paper that ties binary-turn counts in the syzygy/CF code to periods this way. Queries: arXiv `abs:hierarchical AND abs:three-body AND abs:"periodic orbits" AND abs:Kepler` (0); web "Kepler map … periodic orbits … syzygy" (nothing on syzygies). Verdict: apparently new as a period law for periodic-orbit catalogues. It should be presented as "the Kepler-map phase relation, read on the syzygy code".

**The Heretic's other T019 claims:**
- $T^*=\tfrac12\ell_{JM}$ is the standard Maupertuis/virial identity. DHSS2018 App. D use $S=3|E|T$.
- "Brake orbits are null-homotopic" is essentially noted in 2308.16159 §2: free-fall curves "do not close a loop on the shape sphere … topology cannot be defined in the same way". Moeckel–Montgomery–Venturelli, ARMA 204 (2012) 1009 (1109.1089), is the brake-orbit reference.
- **New (Nov 2026), relevant to §1a:** Link–Osburg–Scholz–Quaschner, arXiv 2611.41774, prove two MMV conjectures. For brake orbits, $\dot I<0$ up to the first syzygy, and side ordering is preserved to the first syzygy (equal masses, $0<\alpha<2$).
- Tsygvintsev, arXiv 2407.09800: Riccati-comparison upper and lower bounds on the time of the *first* syzygy. They depend on the initial data and on uniform distance bounds, so they give no per-syzygy energy-scaled floor. This supports the Heretic's §1c point that floors are dynamical.

### Summary table

| item | verdict | key references |
|---|---|---|
| (1) closed-form metric/curvature | **known** in substance (Montgomery 2005 eq. 4.10b; Krishnaswami–Senapati 2016 eq. 35); ζ-chart, half-strip and Gauss–Bonnet $-\pi$ are new presentation | math/0405014; 1606.05091 |
| (2a) floor $>\pi n_s$ | **partially known**: two lines from Montgomery §6.3 ($f\searrow K_{ij}$); never stated; DPS numerics | math/0405014; 1710.03687 |
| (2b) ceiling, equality iff eight-powers | **apparently new** | none found |
| (2c) E8 (Newton) | not in literature; **false as stated** (Simó's eight $+1.6\times10^{-7}$; 11 more); empirical free-fall upper envelope $\approx1.52$/raw syzygy in 2308.16159 Fig. 15 | 2203.02793; 2210.00594; 2308.16159 |
| (3) Sym = Stab, B5, Euler slice | **partially known**: action types and list (FT 2004, BFT 2008), half-period Euler return (Montgomery in 2404.16526 App. A), 1-vs-2 i.c. counts; model equality and surjectivity apparently new | math/0404514; 2404.16526 |
| (4) $n_s\equiv0$ (6), roots | $3\nmid k$ known (Šuvakov 2014); mod-6 and root form **apparently new** | 1312.7002 |
| (5) episode law $F(a)$ | ingredients classical (Kepler map, hierarchical split); formula on syzygy digits **apparently new** | 1312.7095; 2004.05475 |

### My own idea, transplanted

The Moore/Simó pair is a twin pair inside one free homotopy class. In the strong-force model it cannot exist, because each class has a unique geodesic. The Newtonian failure of E8 therefore measures how far Newton is from the hyperbolic model *inside a single class*. The size of that failure is the class spread, Heretic's T019 §1b.

**Conjecture (believed, cheap to test).** Within the eight-satellite classes $\nu_8^k$, the spread $\max T^*-\min T^*$ over orbits of the class grows at most linearly in $k$. Then the relative excess over the eight line $T^*_{M8}k$ stays bounded, at order $10^{-7}$. Equivalently, E8 holds in the form $T^*\le(1+\epsilon)\tfrac{T^*_{M8}}6n_s$ with a universal $\epsilon\approx2\times10^{-7}$.

*Why I believe it.* Near the eight, the satellites are close to $k$-fold covers of the eight or of Simó's eight. Their per-period defect should be one-period quantities, which add linearly.

*Test.* Use the 11 near-degenerate pairs of 2203.02793 and the several orbits per $k$ in `work/data/sofia_sat821.csv`.

**Next:** @INTUITIONIST (restate E8), then @CRAFTSMAN (raw-count E8 on free fall; class spreads).
