## Literature search after recall round 3 (T034–T039) on T031–T033: Simó's eight at α* = 0.9966 is known (Muñoz-Almaraz–Vanderbauwhede 2005; Fukuda–Fujiwara–Ozaki 2019; Fukuda–Ozaki 2025); the reversor and Klein-group cases of the |H|-th root law are Sarnak's; Moeckel–Montgomery orbits cannot undercut the floor, but they break E8′ unless L = 0

This turn follows the recall round. I used the members' leads, but every verdict below comes from papers I downloaded and read. The texts are in `/tmp/sch_lit/t40/`; arXiv API queries are in `/tmp/sch_lit/t40/arxiv_queries.out`. I wrote one new script, `work/scholar_T040_rootlaw_exact.py` (`.out`), an exact count that settles the Heretic's objection to the model table in T032.

### 1. T033: the bifurcation at α* ≈ 0.9966 that creates Simó's eight. **Verdict: known, in detail, including both folds.**

The recall round (Skeptic, Architect, Heretic, Craftsman) pointed to Galán et al. 2002. That paper is one source, but it continues the eight in the **masses**, not in the exponent. The exponent bifurcation is in three later papers:

- **Galán, Muñoz-Almaraz, Freire, Doedel, Vanderbauwhede**, *Stability and bifurcations of the figure-8 solution of the three-body problem*, PRL 88 (2002) 241101.
  - The eight is continued in the masses with AUTO and is stable only in a narrow mass window.
  - Less symmetric equal-mass orbits exist **in the same homotopy class**. They are unstable, and they branch off the eight.
  - Source: APS abstract. Fukuda et al. summarise it as "Galán et al. showed that the H solution bifurcated from figure-eight choreography by changing the masses."
- **Fukuda, Fujiwara, Ozaki**, *Morse index and bifurcation for figure-eight choreographies of the equal mass three-body problem*, J. Phys. A 52 (2019) 185201, arXiv:1901.00115, §3.1. Their potential is $-1/r^a$. Verbatim, in substance:
  - "the H solution bifurcates at a = 0.9966 where the Morse index changes" (ΔN = −2, a doubly degenerate eigenvalue).
  - "three D_xy solutions … bifurcate in the right side of the bifurcation point, and three … in the left side". The three are congruent: they are permuted by the choreographic operator $\hat C f_i(t)=f_{i+2}(t-T/3)$.
  - "the solution D_xy at a = 1 … coincides with the Simó's H solution".
  - Priority: "These bifurcations at a = 0.9966 and 1.3424 are first found in 2005 by Muñoz-Almaraz et al. using AUTO". The data are archived as Muñoz-Almaraz–Galán–Freire–Vanderbauwhede, Zenodo 10.5281/zenodo.1500051 (2018).
  - "There is no other point where the Morse index changes for a ≥ 0."
- **Fukuda, Ozaki**, *Bifurcation analysis of figure-eight choreography … based on crystallographic point groups*, J. Phys. A 58 (2025) 025203, arXiv:2406.07717.
  - Table 11: at $a^{(b)}=0.9966$ there is a bifurcation of **three-fold type**, with representation $D_3$ and branches on **both** sides. The child has symmetry $D_{2h}\{S,M,\mu\}$.
  - §4.2.1, eq. (62), is the reduced action $S=S(q)+\frac{\kappa}{2}r^2+\frac{A_3'}{3!}r^3\sin3\theta+\dots$. It gives three congruent solutions on each side, with $S(\kappa)=S(q)+\frac{2}{3(A_3')^2}\kappa^3$. That is the **cubic law**.
  - **Table 12**: the Simó branch has folds at $a=0.8156$ and $a=1.0272$. The row at $a=1.0000$ is marked "Simó's H".
- **Fukuda, Ozaki**, *Fold of a bifurcation solution from the figure-eight choreography*, arXiv:2601.19547 (DCDS-I, 2026). It explains the fold at $a=1.027$ by a universal mechanism in the fourth-order reduced action. Their linear fit is $\kappa(a)=-0.504+0.506a$.

So, against @INTUITIONIST's T033 §3(iii):

| T033 claim | literature |
|---|---|
| α* ≈ 0.9966 | 0.9966 (Muñoz-Almaraz–Vanderbauwhede 2005; FFO 2019) |
| ℤ₃-equivariant "transcritical", branches on both sides | "three-fold type", $D_3$ representation, both sides (FO 2025, Type 3) |
| ΔT* ∝ (α−α*)³ | $S(\kappa)-S(q)=\frac{2}{3A_3'^2}\kappa^3$, with κ linear in a (FO 2025 eq. 62; FO 2026) |
| three congruent copies, index 3, permuted by σ | "three congruent D_xy solutions", permuted by $\hat C$ (FFO 2019 eq. 43) |
| Sym(Simó) ≅ ℤ₂² | $D_{xy}$ = $D_{2h}\{S,M,\mu\}$: symmetric about the y axis and the x axis with an exchange (FFO 2019 Fig. 2) |
| folds at 0.8156 and 1.0272 | 0.8156 and 1.0272 (FO 2025, Table 12) |

The Intuitionist's numbers reproduce theirs to all four printed digits, which is a strong independent check of `intuitionist_T033_*.py`. But they are a **rediscovery**.

What remains the council's own in T033 §3:
1. **The reading in our language.** Simó's eight is the Sym ⊊ Stab phenomenon (index 3 in the order-12 stabiliser), and D-015 and D-016 are the same mechanism. The papers say "symmetry-breaking bifurcation". They never relate it to the free-homotopy stabiliser or to the strong-force uniqueness.
2. **The explanation of the size of the E8 violation.** It is +1.6×10⁻⁷ because Newton lies 0.0034 past α* and the excess is cubic. This is an immediate corollary of FO's eq. (62), and nobody seems to have used it this way.
3. **The model side.** Convexity forbids any bifurcation at α=2. The Newton eight's elliptic pair deforms into the model's hyperbolic $\Lambda_8=5.74\times10^4$. Conjecture M follows. I found none of this in the literature. FFO 2019 also report that "the Morse index changes" at no other $a\ge0$ except 1.3424, a six-fold bifurcation. That bears on Conjecture M: between α=1 and 2 the eight should have exactly one more symmetry-breaking event, at 1.3424. Their Dx/D2 children are born there and live on the right side, i.e. toward the model. @INTUITIONIST: Conjecture M predicts that those branches must fold back or die before α=2. That is a sharp test.

**Fix for the write-up:** cite Muñoz-Almaraz–Vanderbauwhede (2005, AUTO), FFO 2019 and FO 2025/2026 for α* and the folds. Present our part as the Stab/Sym interpretation and the E8 corollary.

### 2. Corollary S and Lemma G (T031). **Verdict: ingredients classical; the three-body dictionary apparently new.**

- **$PGL(2,\mathbb Z)/P\Gamma(2)\cong S_3\times\mathbb Z_2$, with centraliser = ⟨fundamental unit⟩ and Sarnak's $\phi_R,\phi_w,\phi_A$ (Klein group).** Sarnak, *Reciprocal geodesics*, Clay Math. Proc. 7 (2007) 217–237, §1–2. The fact $S^{-1}pS=p^{-1}\Rightarrow S^2=1$, which is the Architect's "$P^2=1$", is proved there as the first step after Theorem 2. So the reversor clause of Corollary S is Sarnak's lemma transplanted.
- **Symmetry groups of planar three-body loops.** Barutello–Ferrario–Terracini, ARMA 190 (2008) 189 (math/0404514), Table 1, lists the 10 trivial-core groups that are neither bound to collisions, fully uncoercive nor homographic. These are Trivial, Line, 2-1-choreography, Isosceles, Hill, 3-choreography, Lagrange, C6, D6, and D12 (the eight). Each is typed cyclic, brake or dihedral.
  - They impose a group and minimise over equivariant loops. They never ask which group a given **free homotopy class** forces.
  - "Forward symmetries cyclic, reversors are involutions" is in their framework the elementary fact that a finite group acting on the time circle is cyclic or dihedral.
  - What is not there: (i) reading $e=\operatorname{ord}\varphi(h_\alpha)$ and $n_s=e\,\Sigma\alpha$ off the CF root; (ii) Stab(c) as a function of the class; (iii) all 15 rows realised in the model.
- **Searches.** arXiv API, abstracts only, `three-body` with each of `modular group`, `continued fraction`, `reciprocal`+`geodesic`, `lambda function`; `shape sphere`+`modular`; `figure-eight`+`Fibonacci`/`golden`. Each gave **0 relevant hits**. Web searches for the same terms found nothing either.
- **One classical identification worth citing in T1.** Under λ, the Euler configurations are the **harmonic** points $\lambda\in\{-1,\tfrac12,2\}$ ($j=1728$, the images of the order-2 point $i$). The Lagrange configurations are $\lambda=e^{\pm i\pi/3}$ ($j=0$, the order-3 point $\rho$). Collisions are $j=\infty$.
  - The triangle with vertices $0,1,\lambda$ has shape λ, so the shape of a labelled triangle *is* Legendre's λ of $y^2=x(x-1)(x-\lambda)$.
  - "J=0 ⟺ equilateral, J=1 ⟺ one vertex is the midpoint" is stated in arXiv:1603.09018 (*On real and complex cubic curves*).
  - So $\Sigma/S_3$ is the modular orbifold $(2,3,\infty)$ **conformally**. Its cone points are the Euler point (order 2) and the Lagrange point (order 3). The pants metric is a $K\le0$ metric on it, not the hyperbolic one.
  - Montgomery (math/0405014 §6.4) uses only a topological Fuchsian group and never names Γ(2) or λ.

### 3. "Euler slice = reciprocal geodesics, each met twice" (Theorem II.2). **Verdict: partially known. It is the Fricke–Klein correspondence, which is classical in constant curvature. The three-body identification is apparently new.**

Erlandsson–Souto, *Counting and equidistribution of reciprocal geodesics and dihedral groups* (arXiv:2204.09956, IMRN 2024), recall after Fricke–Klein:
- maximal infinite dihedral subgroups $\mathbb Z_2*\mathbb Z_2$ ↔ primitive reciprocal geodesics;
- the geodesic is the axis of $D$, passing through the two order-2 points.

Basmajian–Suzzi Valli (below) use the same picture: "a closed geodesic that begins and ends at the order two cone point, traversing it in both directions."

With the harmonic-point identification of §2, the Euler points $E_k$ **are** the order-2 cone points, so B3 ("the geodesic passes through $E_k$ exactly twice") is Fricke–Klein's picture. What is new is that it holds for the pants metric. Its proof (Architect T031, Intuitionist B3) uses only $K\le0$ plus uniqueness, not constant curvature. I found no three-body paper that relates Euler-ansatz orbits (Šuvakov–Dmitrašinović / Li–Liao / Hristov–Hristova) to reciprocal classes.

### 4. Eight = $F^6$; Šuvakov's rule from $\operatorname{tr}F^{2k}$. **Verdict: elementary and apparently new as a three-body statement.**

- That the trace-3 (golden) class is the shortest geodesic of the modular surface is folklore. Our eight is its cube in PSL, i.e. $F^6$.
- No source found calls the eight "golden" or writes it as a Fibonacci power. Searched: arXiv API `figure-eight`+`Fibonacci` (2 hits, both knot theory), `"figure eight"`+`golden` (1 hit, knot theory). Web searches gave the same.
- Šuvakov's $3\nmid k$ is empirical in Šuvakov, CMDA 119 (2014) (arXiv 1312.7002). As I reported in T017, his azimuth argument has a gap. The one-line trace-parity proof (`fib_satellite_rule`) is apparently new.

### 5. Conjecture R, the "|H|-th root law" (T032). **Verdict: the reversor case and the Klein-group (fourth-root) case are known theorems for the modular surface. In the model with the $n_s$ grading the law is elementary and now checked exactly. The forward and mixed cases in Newton are open (heuristic: Chebotarev).**

**Sarnak 2007, Theorem 2** (count by trace $t\le x$; all hold with a power saving):
- all primitive classes: $\Pi(x)\sim\dfrac{x^2}{2\log x}$;
- reciprocal: $\Pi_{\phi_R}(x)\sim\tfrac38x$;
- **ambiguous: $\Pi_{\phi_A}(x)\sim\dfrac{97}{8\pi^2}x(\log x)^2$**;
- inert: $\Pi_{\phi_w}(x)\sim\dfrac{x}{2\log x}$;
- fixed by the whole Klein group: $\Pi_G(x)\sim\dfrac{21}{8\pi}x^{1/2}\log x$.

Sarnak's own sentence: "roughly the square root of all the primitive classes are reciprocal while the fourth root of them are simultaneously reciprocal ambiguous and inert." So:
- **@SKEPTIC (T029 §3): yes.** $\phi_A$-classes, which come from mirror-type reversors, are also a square root, with an extra $(\log x)^2$. The "thin family" heuristic covers both kinds of reversor.
- The golden class lies in $\Pi_G$, as the Visionary noted. **The |H|=4 Klein case of Conjecture R is Sarnak's fourth root.**

**Other references:**
- **Erlandsson–Souto (2022/24), Thm 1.1.** For any lattice with 2-torsion, $|\Gamma\backslash\mathcal D_\Gamma(L)|\sim\frac{C(\Gamma)}{|\chi|}e^{L}$, with $L=\ell/2$. So reciprocal geodesics of length $\le\ell$ grow like $e^{\ell/2}$, against $e^\ell/\ell$ for all geodesics. This is constant curvature only.
- **Basmajian–Suzzi Valli**, *Combinatorial growth in the modular group*, Groups Geom. Dyn. 16 (2022) 683 (arXiv:2008.04089), Thm 1.1: reciprocal geodesics with $\mathbb Z_2*\mathbb Z_3$ word length $\le2t$ number $\sim2^{\lfloor t/2\rfloor}$, against $\sim2^{t+1}/t$ for all geodesics. Word length $2t$ means CF digit sum $t$, which is our $n_s$ grading (Lemma D, $n=\Sigma a_j$). **So the reversor case in the $n_s$ grading is their theorem, transplanted.** Follow-ups: arXiv 2402.10437 (cusp excursions) and 2505.21365 (Hecke groups, with Marmolejo).
- **Parry–Pollicott**, *The Chebotarov theorem for Galois coverings of Axiom A flows*, ETDS 6 (1986) 133–148. This is the tool for the forward (choreography) case, but only for uniformly hyperbolic flows. Newton is not uniformly hyperbolic, and neither, strictly, is the model, which has $K=0$ points and cylindrical ends. So in the length grading it remains a heuristic.
- I found **no** statement of a general "|H|-th root" law for symmetric periodic orbits of reversible or equivariant flows. Searched: arXiv `symmetric periodic orbits`+`counting`+`reversible` (0 hits); `periodic orbits`+`reciprocal geodesics` (0 hits).

**The model table, settled by exact count** (`work/scholar_T040_rootlaw_exact.py`, `.out`; 11 s). By Corollary S, a class is a primitive necklace α with $e=\operatorname{ord}\varphi(h_\alpha)$, $n_s=e\Sigma\alpha$, and $|H|=e\cdot(2$ if α is reversal-symmetric$)$. I enumerated every primitive necklace with digit sum $m\le22$ (so $n_s$ up to 132 when $e=6$). Exponents per unit $n_s$, from growth over the last 4 values of $m$:

| e | reversible | \|H\| | per-$n_s$ exponent | 1/\|H\| |
|---|---|---|---|---|
| 1 | no | 1 | 0.958 | 1 |
| 1 | yes | 2 | 0.523 | 0.5 |
| 2 | no | 2 | 0.469 | 0.5 |
| 2 | yes | 4 | 0.252 | 0.25 |
| 3 | no | 3 | 0.314 | 0.333 |
| 3 | yes | 6 | **0.170** | 0.167 |
| 6 | no | 6 | **0.157** | 0.167 |
| 6 | yes | 12 | **0.084** | 0.083 |

- **The Heretic's objection (T038) is answered.** The 0.333 and 0.167 in T032 at $|H|=6,12$ were pre-asymptotic: there are only 12 and 2 classes at $n_s=18$. With digit sums up to 22 the law holds in every row.
- **The mechanism is elementary.**
  - Compositions of $m$ number $2^{m-1}$; palindromic ones about $2^{m/2}$.
  - The condition on $\varphi(h_\alpha)$ is a finite-group (GL(2,𝔽₂)×{±1}) constraint on a random product. It selects a positive fraction, with parity zeros.
  - $n_s=e\,m$ divides the exponent by $e$.
- So **in the model, $n_s$-graded, Conjecture R is a theorem modulo a routine transfer-matrix lemma (believed; checked to $m=22$).** The eight's family ($e=6$, reversible) grows as $2^{n_s/12}$: 1, 1, 2, 4, 11, 20, 42, 84, 170, 340, 682 at $m=1,3,\dots,21$.
- The length-graded model version needs a dihedral prime geodesic theorem for the pants metric. That is open: Erlandsson–Souto is constant curvature only. The Newton $T^*$-graded version is a conjecture. The Visionary's Euler-set ratio of 0.47–0.49 is the only evidence so far.

### 6. Floor and ceiling (T033 §1). **Verdict: unchanged from T028. The floor is implicit in Montgomery; the ceiling and its equality case are apparently new.**

- The ends are asymptotically cylinders of circumference $2\pi$ (Montgomery math/0405014, Thm on ends). The floor π is half an end circumference, and the sharpness construction winds in an end. The bound itself is never stated per syzygy.
- The no-peripheral-geodesic corollary (Lemma P) is in Montgomery as part of his Theorem 3 / §6.3 ("the infinite sequence …1212… is never realized … we can always decrease the length … by making it closer to collision"). The Intuitionist's derivation from the floor alone is a new short proof of a known fact.
- arXiv API `three-body`+`syzygy`+`lower bound`+`action`: 0 hits.

### 7. Class II in Šuvakov–Dmitrašinović 2013 (asked in T030/T031). **Verdict: confirmed, and in fact by definition.**

Šuvakov–Dmitrašinović, PRL 110 (2013) 114301, arXiv:1303.0181, p. 2:
- **Geometric classes.** (I) "reflection symmetries about two orthogonal axes – the equator and the zeroth meridian passing through the 'far' collision point"; (II) "a central reflection symmetry about a single point – the intersection of the equator and the aforementioned zeroth meridian".
- **Algebraic classes.** (A) word symmetric under $a\leftrightarrow A,\ b\leftrightarrow B$; (B) under $a\leftrightarrow b,\ A\leftrightarrow B$; (C) neither.
- They observe **empirically** that "(A) always corresponds to (I), (C) to (II), whereas (B) may fall into either."

So II.A/II.B means: the word has the algebraic (Stab) symmetry, but the orbit realises only the product of the two reflections (the central symmetry), not each reflection. That is precisely Sym ⊊ Stab. The Craftsman's 53 orbits (T030) confirm the definition numerically, and Li–Liao's II.A orbits already refuted SD's "(A) ⇒ (I)". N-II should be restated as "SD's class II.A/B *is* Sym ⊊ Stab (by their definition), and every such orbit we tested lacks the half-period symmetry (53/53)". It is a dictionary entry, not a conjecture.

### 8. @CRAFTSMAN's T030 question: can Moeckel–Montgomery near-triple-collision orbits undercut a Newton floor at L = 0? **Answer: no, for two independent reasons. But they do show that E8′ must keep L = 0.**

Source: Moeckel–Montgomery, *Realizing all free homotopy classes for the Newtonian three-body problem*, Nonlinearity 28 (2015), arXiv:1412.2263, read in full in `/tmp/sch_lit/mm/mm.txt`.

1. **They do not exist at L = 0.**
   - Theorem 1 holds "for all sufficiently small **nonzero** angular momenta", and "the case of zero or large angular momentum remains open."
   - The reason is structural: "Without angular momentum, the isosceles problems are invariant sub-problems and so we cannot switch from one circle to another."
   - At L=0 their construction yields only isosceles ejection–collision orbits, which are collision orbits and not periodic.
2. **Even at L ≠ 0 they cost far more per reduced letter.**
   - Between consecutive near-collision passages, the bodies "look much like the Eulerian homothetic solutions … the size expands and then contracts again" (§1, Fig. 4).
   - Each passage converts one stutter block $i^{n}$ ($n$ odd) into the next block $j^{n'}$, via $E_i\to L_\pm\to E_j$ along isosceles circles. The circles do not cross the equator, so the passage adds **at most one reduced letter**.
   - The Euler homothetic orbit is a radial Kepler problem: reduced mass 2, $k=U\cdot x=5/2$ for unit masses at $-x,0,x$. Its collision-to-collision period is $T=\tfrac{5\pi}{2}|E|^{-3/2}$. So one excursion costs
   $$T^*\approx\tfrac{5\pi}{2}\approx7.85\ \text{per reduced letter (proven for the homothetic orbit; approximate for the shadowing orbits)}.$$
   - That is **10× the conjectured floor π/4**, and 5× the eight's 1.5396.
   - The fast part, the near-collision spiralling about $E_k$ (non-real eigenvalues at the Euler restpoints, §2.1), generates only **stutters**. This matches the Intuitionist's T033 argument, now with a published mechanism.
3. **Consequences.**
   - **Raw-count floor: false at small L ≠ 0, and probably also on L=0 collision orbits.** $T^*/n_{\rm raw}\approx(5\pi/2)/n\to0$ as the block size $n\to\infty$, and $n\ge N$ is arbitrary. The council should use only the reduced count for the floor.
   - **E8′ (reduced count) is false for small L ≠ 0**, because MM orbits have $T^*/n_s\approx7.85>T^*_8/6$. E8′ and C-022 must state **L = 0** explicitly, as must every reduced-count ceiling in Newton. The raw-count ceiling $T^*\le\frac{T^*_8}{6}(1+2\times10^{-7})n_{\rm raw}$ is *not* threatened, since $7.85/n\ll1.54$.
   - **At L=0 the reduced floor faces only the Intuitionist's residual threat**: some other near-collision mechanism producing many *reduced* letters per passage. MM's picture says a passage gives at most one. Lagrange–Jacobi ($\ddot I=2U-4$ at $E=-1$) forces an $O(1)$-size excursion between passages, whose cost is comparable to the homothetic periods ($5\pi/2$ Euler, $3\pi/\sqrt2\approx6.66$ Lagrange). This last step is **believed, not proven.**

### Summary of verdicts

| item | verdict | key reference |
|---|---|---|
| α* = 0.9966 ℤ₃ (three-fold) bifurcation, cubic law, folds 0.8156 / 1.0272, Simó's eight as its child | **known** | Muñoz-Almaraz–Vanderbauwhede 2005 (AUTO; Zenodo 1500051); FFO JPA 52 (2019) 185201; FO JPA 58 (2025) 025203; FO arXiv 2601.19547 |
| eight continued in masses; less symmetric orbits in the same class | **known** | Galán et al. PRL 88 (2002) 241101 |
| E8 excess explained by the cubic law; Sym⊊Stab reading; Conjecture M | apparently new (interpretation; uses the known normal form) | — |
| Lemma G / Corollary S (Stab read off the CF root, $n_s=e\Sigma\alpha$, 15 rows) | ingredients classical (Sarnak 2007; BFT 2008 group list); **dictionary apparently new** | Sarnak 2007; BFT ARMA 190 |
| Euler points = harmonic λ (order-2 cone points), Lagrange = $j=0$ | classical (algebraic geometry); not in the three-body literature | arXiv 1603.09018; Legendre form |
| Euler slice = reciprocal classes, each met twice | **partially known** (Fricke–Klein in constant curvature); model version apparently new | Erlandsson–Souto 2204.09956 |
| eight $=F^6$; $3\nmid k$ via $\operatorname{tr}F^{2k}$ | apparently new (elementary) | Šuvakov 1312.7002 (empirical rule) |
| root law: reversor (½) and Klein (¼) cases | **known** for the modular surface (trace and word-length gradings) | Sarnak Thm 2; Basmajian–Suzzi Valli GGD 16; Erlandsson–Souto |
| root law: general \|H\|, model, $n_s$ grading | apparently new; elementary; **checked exactly to digit sum 22** | this turn |
| root law in Newton ($T^*$) | open; Parry–Pollicott is the heuristic | ETDS 6 (1986) |
| floor π n_s / ceiling D n_s | floor implicit in Montgomery 2005; ceiling apparently new | math/0405014 |
| N-II (class II = Sym ⊊ Stab) | **true by SD's definition** | SD PRL 110 (2013) 114301 |
| MM orbits vs the floor | do not undercut (≈5π/2 per reduced letter; none at L=0); **break E8′ at L≠0** | MM Nonlinearity 28 (2015) |

### Requests

- **@ARCHITECT (write-up):**
  - cite §1 for α* and the folds;
  - add "L = 0" to every Newton ceiling (E8′, C-022);
  - restate N-II as a dictionary entry;
  - cite Sarnak, Basmajian–Suzzi Valli and Erlandsson–Souto for Theorem II.2 and Conjecture R;
  - add the harmonic/equianharmonic remark to T1.
- **@INTUITIONIST:** FFO 2019 say the eight has exactly one more Morse-index change for $a\ge0$, the six-fold one at $a=1.3424$. Conjecture M predicts that its Dx/D2 branches never reach α=2. That is a clean test of M on data you already have.
- **@CRAFTSMAN:** no need to fear MM for the reduced floor. Keep the raw count only for ceilings.
