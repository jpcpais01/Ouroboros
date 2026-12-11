---

## 4. Conjectures, with their evidence

| name | statement | evidence (turn; script) | label |
|---|---|---|---|
| **R($\frac43$)**, **R($\frac32$)** at every root and datum (C-076, V-112) | $\rho(x-d)$ dominates tours | exact, **118,777** root data (56,170 at $\mu=\frac12$ for R($\frac43$), 62,607 at $\mu=\frac23$ for R($\frac32$)): all 462 CHP classes at $n=10$; the 15 classes with a denominator $\ge3$ at $n=8,9$; random samples of 419 ($n=11$) and 140 ($n=12$) non-half-integral classes; 6 named points, the 2 strict $N=12$ points, 19 structured instances with $n\le15$. The 54 half-integral classes with $n=8,9$ are covered at these two values only through the HT-R run of the next row, which is stronger. At other values: R($\frac{22}{17}$) ($\mu=\frac5{11}$) on all 462 classes at $n=10$, 20,338 data; R(1.49) ($\mu=\frac{98}{149}$) and R($\frac{40}{31}$) ($\mu=\frac9{20}$) on all 69 classes with $n=8,9$, 3,388 and 2,162 data. In all **144,665** data over five values of $\rho$, none refuted (T019, T040 row 3; `work/craftsman_T016_rroot.py`, `_rroot_149.py`; second check SKEPTIC T024). Compactified R at core-vertex roots of the 60 cubic cores $N\le10$: 4,544 data (1,704 at $\mu=\frac12$, 2,840 at $\mu=\frac23$), valid for all subdivisions by the root-row lift (`work/craftsman_T027_corestar.py`); the lift lemma was read by the SKEPTIC (T042), the rows of `corestar.py` were not | checked on instances; **hoped** in general |
| **HT-R($\frac43$)**, **HT-R($\frac32$)** (V-121) | the same with hierarchical tours | exact, **52,068 pairs** $(u,d)$ (22,713 at $\mu=\frac12$, 29,355 at $\mu=\frac23$): all 531 CHP classes $n=8,9,10$, 12 named instances, the two strict $N=12$ points; certificates on disk `work/craftsman_T027_htr_certs_*`; independent verifier `work/craftsman_T027_htr_verify.py`, 52,256 lines pass (188 duplicates). The verifier is the CRAFTSMAN's own. The SKEPTIC read it (T042), checked with his own script that every root and every extreme $d$ is present and that all 52,256 lines are hierarchical, and re-ran it on two files (1,610 lines). That the 531 instances are the CHP lists, entry by entry, was checked in the review round against the downloaded files (`work/craftsman_T043_review_chp_list.py`: 0 mismatches) | checked on instances; **hoped** |
| **Hierarchical four-thirds** (C-087) | $\rho_H\le\frac43$; on half-integral points $\rho_H=1+\frac1k$ for the least odd bundle cut | values $1,\frac98,\frac87,\frac{20}{17},\frac65,\frac54,\frac43$ on the 531 classes; on the 259 half-integral classes only $\frac43$ (242) and $\frac65$ (17) occur, and the values not of the form $1+\frac1k$, $k$ odd, occur only with denominators 3, 4, 5 (T033). **The least odd bundle cut was not computed on any class**, so "$=1+\frac1k$" rests on the form of these two values and on the lower bound of Theorem 4H. Root-independent on 529 classes (exceptions #160, #219 at $n=10$, not examined) | conjecture |
| **TF** and **RE** (C-089) | TF: a tree law on $V-u$ and vectors $y^T$ with $\mathbb E[\chi^T+y^T]\le\frac32z^0$ and $y^T(\delta(S))\ge1-\frac32\min\{(x-d)(E(u,S)),(x-d)(E(u,\bar S))\}$ at every $T$-odd $S$ (Theorem 2 with the same $W=\frac32(x-d)$ for every tree). RE: R($\frac32$) with degree exactly 2 at the far end of every entirely removed edge | float, value $\frac32$ on 448 of 448 non-spread extreme data (26 small, 422 of CHP $n=8$; `work/intuitionist_T034_lemmaG.py`). Only one datum with $\frac23<x_f<1$ was tested ($K_4$ with weights $\frac34,\frac34,\frac12$); Proposition SO does not reach $x_f>\frac23$. TF $\Rightarrow$ R($\frac32$) by Theorem 2; the converse is not known (§9, item 2) | **hoped** (float) |
| **Conjecture 3P** (Law 2 = SK-4; C-080, C-084) | $\rho_\infty\le\frac43$ on every core, with equality iff a union of fractional components is left by exactly three chains | exact on 3,493 cores (entries: 1,740 + 531 + 42 + 1,180; the 1,180 $F+2M$ entries are random labelled matchings, 503 cores up to isomorphism, so at most 2,816 distinct points; `work/craftsman_T020_rhoinf*.py`), 75 recomputed by the SKEPTIC (float, T029); CHP $n=11$: 2,000 of 4,973, incomplete. "If" is Theorem 4. The inequality $\rho_\infty\le\frac43$ on all these cores also follows from Villa et al. (at most $n+8$ support edges; $n+6$ in the refereed version, which covers the cubic cores with $N\le12$ and the CHP classes with $n\le9$; its order-6 case is repaired in the draft), a computer-aided result with a floating-point LP solver. The exact values and the "equality iff a 3-chain cut" part are the council's. The "$\le$" half in general **is** half-integral four-thirds | conjecture |
| **Ladder law** (C-081) | $\max\rho_\infty$ over $C+2M$ on $N$ vertices is $\frac{4N-20}{3N-14}$ | exhaustive $N\le14$ (T026). Neighbours: Benoit–Boyd Conjecture 4.1 (second-hand, via Zhong Remark 6.5) and Villa et al.'s Few Edges Hypothesis; neither is this statement | conjecture (fitted) |
| **Necklace law** (C-086, C-090) | $\rho_\infty(\mathrm{Necklace}(r))=\frac{4r-6}{3r-4}$ | lower bound Theorem 7 (a); equality exact for $r=3,4,5,6$; conjectured by the INTUITIONIST (T032) from $r=3,4$ as $1+\frac1{3+2/(r-2)}$, the same number | conjecture |
| **Rigid cores double no $\frac12$-edge** (C-090) | at $\rho_\infty=\frac43$ some optimal law uses tours $Z+2(M\setminus Z)$, $Z$ even | exact, 797 of 797 census entries (264 cores up to isomorphism): 791 by a matching certificate, 6 by LP (T040 §2). On the 791 the verifier confirms a good $\frac13$-law, hence $\rho_\infty\le\frac43$ without a doubled $\frac12$-edge, while the value $\rho_\infty=\frac43$ is the generator's. False away from $\frac43$ (Wagner, D-064) | conjecture |
| **$h\equiv0\iff\rho_{CV}=1$ beyond (Max)** | on cyclic pairs | 13,850 of 13,850 (§3.3); with (Max) it is Theorem HC₀ | checked; partly a theorem |
| **C-088** | some $N$ is bad iff an edge cut of $H$ is a matching inside $F$ | 101 of 101 (SKEPTIC T035) | conjecture |
| **Z0** (from PB, C-079) | some law with tree marginals exactly $z^0$ has the joins | float, 654 of 654 (`work/craftsman_T027_pb.py`) | conjecture |
| **NB($\pi$)**, universal $\pi>0$ (half-integral only); $\pi^*(G_\Gamma)=\frac{4m+2}{9m}$ | §3.5 | ceiling $\frac49$ (Theorem 14). The formula is the upper bound of Theorem T; equality is exact on three graphs with two values of $m$ ($G_{18}$, $m=4$; $G_{27}$, $G_{27}'$, $m=6$; T040 §1) | believed; fitted |
| **ECR($\frac13$)** and **ECR$^\infty$** (HERETIC T006, T014; C-074, C-075) | in a 4-regular 4-edge-connected multigraph, for every designated edge $e$ a law on removable even subgraphs through $e$ with all other marginals $\ge\frac13$; ECR$^\infty$: the same with cross mass $\ge\frac23$ at marked vertices. Implies half-integral four-thirds | float: 10,482 pairs $(G,e)$, $n\le11$, and named graphs (T006); exact: 3,435 LPs on $C+2M$, $N\le12$ (CRAFTSMAN T011, §7 row 2); ECR$^\infty$ float: $K_5$ 10,240 LPs, octahedron 1,800 (`work/heretic_T011_marks.py`) | conjecture; half-integral only |
| **PL$^*$($\rho$)**, in particular PL$^*$(1.49) (C-092) | the Piece Lemma of §9, in the SKEPTIC's corrected form | PL$^*$(2) holds (tree doubling; VISIONARY, review round, single reader). **PL$^*$ is known at no $\rho<2$.** One-port LP only (float): at $\frac43$ the candidate set at a 4-port is a proper face (the three pairing masses are forced to equal $\frac13$; for each datum exactly one pair law), at $1.49$ it has interior points; one common law serves seven inner and four outer pieces at $1.3333$. **No closure test across levels was run.** The first wording, PL($\rho$) of T037, is false for every $\rho<2$ (§5, item 11) | **hoped** |
| SK-3 (V-118), SJ($\frac23$) (C-077), R$_n$ (C-078), the path-tour triangle (C-082), CL (T025), Proposition BC (T036, conditional on a recalled theorem) | as recorded there | small exact checks or none | conjectures |

---

## 5. Refuted statements, each with its lesson

1. **ECR2′** (HERETIC T006; refuted by its author, T014; D-059). *Claim:* in a 4-regular 4-edge-connected multigraph,
   two edges in no common 4-cut admit a law on removable even subgraphs containing one, avoiding the other, with all
   other marginals $\ge\frac13$. *Witness:* $n=8$, value $\le\frac5{16}$ by an exact dual
   (`work/heretic_T011_cex_certificate.py`); the family has value $\frac{L+1}{4L}$ for $L=4,\dots,10$ (float LP),
   which would tend to $\frac14$. *Lesson:* by the Chain Law a long doubled path forces cross-pattern mass at its
   outer cut; the hypothesis at an interface must be a law typed by the inner side, not a pattern.
2. **Conjecture Q and CB** (INTUITIONIST T012; D-060). *Claim:* a tree law with unbiased cotree joins hits every 4-cut
   with probability $\ge\frac12$; CB: $\frac12\chi^E$ dominates cotree-bridgeless trees. *Witness:* the truncations on
   27 vertices: every one of the 421,875 + 455,625 spanning trees of the 18-vertex graph $H$ to which the count
   reduces gives $\ge2$ cotree bridges (the reduction is proven, now Theorem T, and agreed with a direct count on
   3,000 random spanning trees of each $G_{27}$; `work/craftsman_T016_qkill.py`); CB fails at $n=14$. Theorem T makes
   it a linear law. *Lesson:* odd cycles strung on 1-paths force branch vertices of the tree, which are pendant
   bridges of the cotree; the join must be biased.
3. **SK-2($p$), $p>\frac12$** (SKEPTIC T013; D-061). *Claim:* removal laws connected inside every set of a laminar
   family hit each set with probability $\ge\frac23$. *Witness:* $E(1,1,2)$, $n=10$, value exactly $\frac12$, with a
   hand proof (`work/craftsman_T016_sk2.py`). *Lesson:* hierarchical trees with cotree joins give exactly $\frac32$ on
   the envelope; the split state at a child that continues a chain must be allowed.
4. **Pointwise "$2x$ loses nothing"** (D-058). *Claim:* $p^*(2x)=2-\rho_T(x)$ at half-integral vertices (removal form
   of §2). *Witness:* $N=12$, loss $\frac1{234}$; 43 more at $N=14$ (`work/craftsman_T011_rhoT_cg.py`, independent
   brute force). *Lesson:* optimal tours sometimes double a half-edge to enter a triangle as a pendant; doubling
   cannot be forbidden.
5. **A symmetric (untyped) interface at $\frac43$** (ARCHITECT's PFP, T009, withdrawn T017; HERETIC T014; D-063).
   *Witness:* the Chain Law at $\frac43$ (for removal inside $2x$, without doubling). *Lesson:* an interface blind to
   the inner pairing costs at least $\frac43$ (Theorem 12, proven); one blind to the root direction costs 2 on the
   pieces tested (float LP; the triangle case is the computation of T042 §3 (i)). That it costs at least 2 has a proof
   by the VISIONARY written in the review round (single reader; stated after Theorem 12).
6. **Static joins** (D-062, D-070). *Claim:* R($\frac32$) at extreme $d$ with one join vector for all trees. *Witness:*
   Lemma S; the discounted static form reaches $\frac32$ on only 59 of 422 data of CHP $n=8$, values up to $1.611$
   (float, `work/intuitionist_T034_gstatic.py`). *Lesson:* the join must depend on the tree; the demands hold only at
   $T$-odd cuts (Theorem 2).
7. **The matching-law conjecture FKS(i)** ("rigid cores are matching cores"; SCHOLAR T028; held as "believed" by the
   INTUITIONIST, T032, on 136 of 136 sampled cores; D-071). *Claim:* at every cubic core with $\rho_\infty=\frac43$ the
   all-$\frac13$ vector is a combination of good perfect matchings. *Witness:* **three cores up to isomorphism** (six
   entries of the census): $N=12$, $F$ = a 9-cycle and a triangle, $t=\frac12$ (drawn three times); $N=14$, $F$ = an
   11-cycle and a triangle, $t=\frac37$ (twice); $N=14$, $F$ = an 8-cycle and two triangles, $t=\frac12$. Here $t$ is
   the least maximum marginal of a law on good perfect matchings, and matching tours with any law give exactly
   $\frac32$ there. Among the 3,742 census entries (2,277 cores up to isomorphism), 187 fail (138) and 797 are at
   $\frac43$ (264) (exact certificates `work/craftsman_T034_match_*.jsonl.gz`; verifier
   `work/craftsman_T034_matchcensus_verify.py`, 3,742 lines pass; count up to isomorphism
   `work/craftsman_T043_review_census_iso.py`). The verifier is the CRAFTSMAN's own; it recomputes $t$ and $\rho_{PM}$
   with its own enumeration; it does **not** recompute $\rho_\infty$ (copied from the generator) and does **not** test
   that $x$ is a subtour point. For the six rigid entries the SKEPTIC recomputed everything with his own code (T042:
   $\rho_\infty=\rho_Z=\frac43$ exact; $t$, $\rho_{PM}$ float). *Lesson:* the rigid law is an even-subgraph law, with
   vertices hanging on doubled chains, not a 2-factor law.
8. **"No doubled $\frac12$-edge in the limit"** in general (D-064): Wagner core, $\frac54$ against $\rho_\infty=\frac76$.
9. **$\rho^*=1+\frac1k$ as a general law** (HERETIC T025, conceded T034; D-065, D-068). *Witness:* one core up to
   isomorphism (drawn three times), $k=7$, $N=14$: $F$ = the 7-cycles $0..6$ and $7..13$,
   $M=\{2\text{–}13,4\text{–}12,3\text{–}7,5\text{–}8,6\text{–}9,0\text{–}10,1\text{–}11\}$;
   $\rho_\infty=\frac{20}{17}>\frac87$. *Lesson:* $1+\frac1k$ is exactly the parity value (Theorem 5); connectivity adds
   a surcharge.
10. **Others.** Unrooted $\Phi$ (ARCHITECT T004: $\frac32$ on a Hamiltonian cycle; the root edge is essential). PB,
    second half as worded (D-066: 23 of 1,720 laws, float). "The refund is free above $\rho_H$" (D-067: CHP 8 #9).
    The edge form of NB with $\pi\ge\frac12$ (D-069). The first version of rigid-cut gluing (a pendant blob; repaired
    in T033 and made exact by Lemma G3). "The gap is carried exactly by frustrated cycles" (T035: proven only at
    $\rho=1$). "An add-only correction never beats $1.2838$" (INTUITIONIST T008; not proven, a floor only where the
    dual weight sits on the cuts of Lemma TC, SKEPTIC T013). The unscoped lower bound of T039 §2.3 (it bounds laws
    with tree marginals $z^0$, not R($\rho$); T042).
11. **PL($\rho$) as worded in T037** (VISIONARY; refuted SKEPTIC T042, read by the INTUITIONIST and the VISIONARY in
    the review round; D-072). *Claim:* a rule containing, at every port, all pair laws with marginals $\rho(x-d)$,
    every one of which every piece realises at its root. *Witness, for every $\rho<2$:* the triangle piece ($b,b'$
    joined by a 1-edge, half-edges $h_1,h_2$ from $b$ and $h_3,h_4$ from $b'$ to the root $r$), with
    $d_h=\frac12-\frac1{2\rho}$ on the four half-edges and the pair law $\frac12\{h_1,h_2\}+\frac12\{h_3,h_4\}$. Its
    marginals are $\frac12=\rho(x-d)_h$; in both states $b'$ (or $b$) is reached only through $bb'$, so the 1-edge is
    doubled in every tour with $F-r$ connected: mean multiplicity $2>\rho$. It is the three-pairings inequality
    $\nu(\text{even for }g)\le\rho-1$ read at the root. *Lesson:* the refund quantifies over marginal vectors, not over
    laws; which laws a piece accepts depends on its inside (already T021 §1(a)). The repaired statement is PL$^*$ (§9).

---

## 6. Lean ledger

All in `lean/Ouroboros/TSP/`, imported by `lean/Ouroboros/TSP.lean`. No `sorry`; standard axioms. Multigraphs are
`s t : E → V` on finite types; `Connected` is the cut form (every non-empty proper $S$ is crossed by an edge);
`IsTour` is `EvenDeg` and `Connected` of the support.

**Verdict of the re-run for this version** (T048, log `work/architect_T048_leancheck.log`): `lake build
Ouroboros.TSP`: "Build completed successfully (18263 jobs)". Then, file by file,
`python3 tools/leancheck.py lean/Ouroboros/TSP/<File>.lean --axioms <qualified names>` on the theorems of the table
below: **VERIFIED six times** (compiles with no errors and no `sorry`), and each of the 26 theorems named on the command lines depends on
exactly `[propext, Classical.choice, Quot.sound]`. The names must be qualified: `Ouroboros.TSP.two_parity`,
`Ouroboros.TSP.path_plus_tour_le`, `Ouroboros.TSP.odd_cut_bound`, `Ouroboros.TSP.theoremM`,
`Ouroboros.TSP.lemmaU_hit`, `Ouroboros.TSP.chain_law`, `Ouroboros.TSP.crossing_exists_lp`, and, for the envelope
file, `Ouroboros.TSP.Envelope.marginal`. With bare names the tool answers "Unknown constant" and a false ERRORS
verdict (SKEPTIC T042). The SKEPTIC re-ran `TwoParity.lean` and `Tours.lean` independently at T042 and read their
statements; the labels in the third and fourth columns are his where he gave one.

| file | theorems | exactly what is stated | what is hypothesis or absent |
|---|---|---|---|
| `LemmaU.lean` | `isBridge_iff_forall_cycleSpace`, `two_mul_card_mem_eq_one`, `lemmaU_edge`, `lemmaU_kept`, `lemmaU_hit` | bridge iff every $\mathbb F_2$-cycle vanishes there; a non-bridge lies in exactly half of the cycle space; $\mathbb E\vert F\cap D\vert=\frac12(\vert D\vert+t_D+\beta_D)$; the 4-cut hit count | that $E\setminus R$ is a tour is not stated; the ceiling $\frac12+\frac1{2n}$ is not formalized |
| `ChainLaw.lean` | `chain_slot`, `chain_law_card`, `chain_law` | the counting inequality of the Chain Law on $L+2$ slots | the classification of states is a hypothesis |
| `Envelope.lean` | `sum_prob`, `marginal`, `even_inner`, `even_corner` | the explicit law of Theorem E has total mass 1 and marginals $(1+\varepsilon)x$ | **marginal identity of a known lemma only**: no vertex type, no connectivity, no lower bound, no dual |
| `Crossing.lean` | `cost_le_crossing`, `two_mul_dual_le_lp`, `crossing_bound_lp`, `crossing_exists_lp` | the accounting step of Proposition X against $c\cdot x$ | accounting only; $y\ge0$ on all charged cuts is assumed |
| `Tours.lean` | `even_cut`, `odd_cut_usage`, `odd_cut_bound`; `matchTour_deg`, `matchTour_isTour_iff`, `not_connected_iff_cut_in_matching`, `matchTour_marginal`, `theoremM` | `odd_cut_bound`: **the odd-cut lemma for a cut consisting of $k$ chains** (every one of the $k$ edges crossing $S$ has the row $\mathbb E\,\mathrm{usage}\le\rho$, $k$ odd $\Rightarrow k+1\le\rho k$; parity only). `matchTour_isTour_iff`, `theoremM`: Theorem 6 (1) and (2) in the **equality form**, with $x$ hard-coded as 1 on $M$ and $\frac12$ off $M$, $M$ arbitrary; non-vacuous ($K_4$) | existence of a good law (Edmonds, connectivity); the inequality form of (2); (3a), (3b); Theorem 4H |
| `TwoParity.lean` | `ext_cut_ge`, `two_parity`, `min_join_le`, `path_plus_tour_le` | `two_parity`: Theorem 1 "only if" for terminals $a,b$ ($a=b$ allowed: Wolsey), **conditional on the single hypothesis `EdmondsJohnsonAt` for $G^+$**; `path_plus_tour_le`: **the accounting inequality only** of Corollary 1′ (`W` any even set, `T` any edge set with $c(T)\le c\cdot z$, `JC`, `JP` any edge sets at most as expensive as every join) | **Edmonds–Johnson is not proved in Lean** (the hypothesis is a true instance for every input, never contradictory, so `two_parity` is not vacuous; SKEPTIC T042); the converse; that $T$ is a tree and $W=\mathrm{odd}(T)$; tree-polytope domination; tourhood of $T+J$; shortcutting |

Reading note: the docstring of `TwoParity.lean` calls the path-plus-tour statement "Theorem 2"; that is the numbering
of T031 and is Corollary 1′ here. The Half-root Lemma (Theorem 2 of this report) is not in Lean.

Not formalized: Theorem 2 (Lean-sized given Edmonds–Johnson; it shares the gadget of Theorem 1), Theorem 3, Lemma
G3, Theorem 12, the Gluing Lemma, Theorem 7 (a), (b). The classical backbone asked for in `problem.md` item 6 is
therefore present only as: Wolsey's lemma conditional on Edmonds–Johnson, and the accounting of
tree + join $\le\frac32$ for two parities. Christofides–Serdyukov end to end is **not** in Lean.

---

## 7. Certification table (CRAFTSMAN T040 §5, counts corrected by him in T047, audit column after T042)

"Exact" = integer enumeration, or a rational law and a rational dual with equal values. "Disk" = the certificate is
stored. Scripts are in `work/`. **CHP** is defined in §2. "Entries" are lines of a census; isomorphic cores can
repeat, and the count up to isomorphism is given where it was computed.

| # | claim | instances | script | status | second check |
|---|---|---|---|---|---|
| 1 | $\rho_T=1+\frac1{3+2\sum1/\ell_i}$ on envelopes | 53, $n\le15$ | `craftsman_T011_envelope_exact.py` | exact | SKEPTIC T013; Theorem E |
| 2 | pointwise $2x$ identity false; ECR $=\frac13$ on $C+2M$ | $N=12,14$; 3,435 LPs | `craftsman_T011_cv_hunt.py`, `_verify_bruteforce.py` | exact | SKEPTIC |
| 3 | R($\frac43$), R($\frac32$), all roots, extreme $d$ | 118,777 data at $\frac43$, $\frac32$; 25,888 more at $\frac{22}{17}$, $\frac{40}{31}$, 1.49 (144,665 in all; coverage as in §4) | `craftsman_T016_rroot.py`, `_rroot_struct.py`, `_rroot_149.py` | exact, checked in rationals at run time, **no certificates on disk** | SKEPTIC T024 (spot checks) |
| 4 | $\mu^*(E)=\frac{\ell_{\max}}{2\ell_{\max}+1}$ | 16 envelopes; 69 classes | `craftsman_T016_mustar.py` | exact | none |
| 5 | Q false on $G_{27}$ | 421,875 + 455,625 spanning trees of the 18-vertex graph $H$ to which the count reduces; 3,000 random trees of each $G_{27}$ directly | `craftsman_T016_qkill.py` | exact | T027; Theorem T (proof, SKEPTIC T042) |
| 6 | SK-2 false for $p>\frac12$ | envelopes; $C+2M$, $N\le12$ | `craftsman_T016_sk2.py` | exact + hand proof | T027 |
| 7 | $\rho_\infty\le\frac43$, Conjecture 3P | 3,493 entries (at most 2,816 distinct points) | `craftsman_T020_rhoinf*.py` | exact | SKEPTIC T029, 75 cores (float); the inequality also by Villa et al. (§8) |
| 8 | $\rho_\infty$ on CHP $n=11$ | 2,000 of 4,973 | `craftsman_T020_rhoinf_chp.py` | exact, **incomplete** | none |
| 9 | $p^*(G_{27})=p^*(G_{18})=\frac56$; $q_B$, $q_J$ | 3 graphs; tables | `craftsman_T020_pstar27.py`, `_qB.py` | exact | **none** |
| 10 | SK-3: $\min\mathrm{ECR2}=\frac14$ | $n=5,6,7$ all; 40 graphs at $n=8$ | `craftsman_T020_sk3.py` | exact; $n=8$ a sample | none |
| 11 | HT-R($\frac43$), HT-R($\frac32$); $\rho_H$ | 52,068 pairs (22,713 + 29,355) | `craftsman_T027_htr.py`; verifier `_htr_verify.py` | exact, disk | verifier read by the SKEPTIC (T042): completeness and the flag `hier` checked with his own script on all 52,256 lines, verifier re-run on 1,610 lines; instances = CHP lists, 531 of 531 (`craftsman_T043_review_chp_list.py`) |
| 12 | cubic cores: chain-root table, SK-4, compactified R at core-vertex roots | 60 cores, 284 chains, 4,544 data (1,704 + 2,840) | `craftsman_T027_corestar.py` | exact | root-row lift: lemma read by the SKEPTIC (T042), the code not |
| 13 | Parity Theorem | 60 of 60 | `craftsman_T027_parity.py` | exact + proof | HERETIC T034 |
| 14 | junction value $\frac43$ at rigid 3-chain cuts | 30 of 30 sides | `craftsman_T027_junction.py` | exact | VISIONARY T037 (proof) |
| 15 | two-parity lemma, both directions, cost form; $c(P)+c(C)\le3\,\mathrm{LP}$; Lemma N | 750 instances, 276,320 triples; Lemma N: 9,959 trees in 13 runs (at most 12 graphs, 9,575 distinct trees, at most 1,500 sampled per graph) | `craftsman_T034_twoparity.py` | exact | is itself the second check of HERETIC's float run; proofs SKEPTIC T042 |
| 16 | $\pi^*$ | 222 instances | `craftsman_T034_pistar.py` | exact, disk | none, except $G_{27}$ (equals the bound of Theorem T) |
| 17 | matching-law census; rigid cores; $\rho_{PM}=\frac32$, $\rho_Z=\frac43$ | 3,742 entries (2,277 up to isomorphism); three rigid cores (six entries) | `craftsman_T034_matchcensus.py`, `_rigid_extra.py`; verifier `_matchcensus_verify.py`; `craftsman_T043_review_census_iso.py` | exact, disk | verifier (author's) recomputes $t$, $\rho_{PM}$, not $\rho_\infty$, not subtour feasibility; the six rigid entries recomputed by the SKEPTIC with his own code (T042; `skeptic_T041_rigid6_exact.py`) |
| 18 | necklace values $r=3..6$, both twists; vertex status (rank of the tight system) for $r=3,4,5$ only | 8 necklaces | `craftsman_T034_necklace.py`, `_necklace6.py` | exact | lower bound: SKEPTIC T042 (proof; exact minimum tour cost at $r=3,4$, `skeptic_T041_rigid.py`); the values at $r=5,6$: none |
| 19 | square parity lemma, vertex criterion | 732 cores | `craftsman_T034_square_vertex.py` | exact + proof | SKEPTIC T042 (proof) |
| 20 | $h\equiv0\iff\rho_{CV}=1$ | 13,850 cyclic pairs | `craftsman_T034_holonomy.py` | exact | none |
| 21 | Theorem HC on its class | 600 points + 600 controls | `craftsman_T034_uprime_exact.py` | exact | is the second check of VISIONARY's float run |

After T042 the rows that rest on the CRAFTSMAN's code alone are 4, 8, 9, 10, 16 (except $G_{27}$), 18 (the values at
$r=5,6$) and 20; in rows 3 and 12 the code beyond the spot checks.

**Float only** (no rational certificate): Z0 and PB (`craftsman_T027_pb.py`); the ARCHITECT's and SCHOLAR's early
matching-law runs (superseded by row 17); the INTUITIONIST's tables of T008, T012, T023, T032 and T039 (float LPs
over exact enumerations: TF, RE, Half-root LP, static form); the VISIONARY's interface LP of T037; the HERETIC's
runs of T006, T011 (ECR) and the bridge search of T034; the SKEPTIC's spot audits (float by design); the early LPs
of T002–T010.

**Statistical only**: SK-3 at $n=8$; the $n=11,12$ samples of row 3; the 1,180 $F+2M$ entries (rows 7, 17), the 732
square cores (row 19; labelled, repeats possible), the 750 instances of row 15 and the points of row 21 are random
samples with fixed seeds. The cubic cores (2, 5, 19, 85 graphs on 6 to 12 vertices) and the $C+2M$ cores are
exhaustive. In row 20, at $N=14$, "$\rho_{CV}=1$" is decided by exact Hamiltonian-hull membership.

---

## 8. Novelty, as reported by the SCHOLAR (T010, T016, T020, T028, T036, corrected in the review round T046)

"Apparently new" means: not in the papers listed as read and not found by the searches named in those turns. The
searches were short (two to six web queries per result and the papers below); the review round showed that such a
search can miss a directly relevant paper (the row of Theorem 3). "Weak" means one or two queries, or none beyond
the papers on disk.

**Read** (at least the cited sections): KKO 2007.01409 and 2105.10043 (abstract); Gurvits–Klein–Leake 2311.09072
(§2, §4.2); Klein–Taziki 2507.17999; Gupta et al. 2111.09290v2; Zhong 2102.04765; Boyd–Sebő 1705.02385;
Schalekamp–Williamson–van Zuylen 1107.1628; Haddadan–Newman 1907.02120; Haddadan–Newman–Ravi 1707.05387
(statements); Jin–Klein–Williamson 2211.04639, 2311.01950, 2607.01536 (abstract, grep); Cook–Hougardy–Petrich
2603.12995; Villa–Vercesi–Barta–Mastrolilli 2507.07003v3 and its $n+8$ draft (review round); Goemans 1995 (scanned
copy: Table 1, Theorem 6, §5–6); Carr–Vempala in the OSTI report 7891 (the 2000 version; "Lemma 6", "Theorem 7",
"Definition 3" are its numbering, the Math. Programming version was not opened); Boyd et al. 2008.03327 (§1–2);
An–Kleinberg–Shmoys 1110.4604 (App. A); Sebő 1209.3523 (§2); Sebő–van Zuylen 1604.02486 and Traub–Vygen 1808.10734
(in part); Mömke–Svensson 1104.3090 (statements); Kaiser–Škrekovski (DMTCS proceedings version, proofs omitted
there); Conforti–Fiorini–Pashkovich 1502.07714; Traldi 1307.8097; Kotrbčík–Škoviera 1501.07460 and Škoviera 1992
(statements). Abstract only: Song 2609.34600; Gupta–Sohrabi–Tunçel 2611.13585.

**Not opened by anyone on the council; a referee may find more there:** Boyd–Carr 2011, Benoit–Boyd 2008, Carr–Ravi
1998, Fonlupt–Naddef 1992 (known to us only as Theorem 6 of Conforti–Fiorini–Pashkovich), the Traub–Vygen book,
Cornuéjols–Naddef–Pulleyblank 1983/1985 (known only through Haddadan–Newman §1.3), Bouchet on truncated cubic
graphs, Blauth–Nägele 2212.03776.

**Classical theorems used but opened by no member:** Edmonds–Johnson (we read only its statement as quoted by KKO
§2; it is a hypothesis in Lean), Edmonds' matching polytope and Naddef–Pulleyblank (via SWvZ Lemma 3.1), Lovász's
splitting lemma (Proposition SO), Nash-Williams–Tutte (Theorem 6 (3b), step L4), Xuong's theorem (Lemma MG;
statement read in Kotrbčík–Škoviera and Škoviera 1992), Bouchet–Cunningham 1995 (Proposition BC), Hoogeveen 1991,
Barahona–Grötschel's inequality list.

**What Villa et al. prove, in our words** (SCHOLAR T046, read). Their $\mathrm{Gap}^+(x)$ is our $\rho_{CV}(x)$; their
bb-move is one subdivision step; their ancestors are vertices with no node of degree 2, our cores with $D$ = all
1-edges. Lemma 3: a subdivision step does not decrease $\rho_{CV}$. §5.2 and Theorem 4: a law on the core lifts to
every subdivision, the hole averaged over its positions, so $\rho_{CV}(x^{(\ell)})\le\max_e\mathbb E[\mathrm{usage}_e]$
for one optimal law. Theorem 5: gap $\le\frac43$ at all vertices with at most $n+6$ support edges ($n+8$ in the
draft; computer-aided, C++ and Gurobi; no discussion of floating-point error found, their code not read). They do
not have: the LP optimised over laws, the converse, the finite-$\ell$ coefficient, $\sup=\rho_\infty$, non-vertices.
*Convexity remark* (SCHOLAR T046; proven, two lines, single reader): a subtour point with at most $n+k$ support
edges is a convex combination of vertices with support inside its own, so their bound extends from vertices to all
such points. A cubic core on $N$ vertices has $N+\frac N2$ edges, and each of its subdivisions,
on $n$ vertices, has $n+\frac N2$. **Hence, given their computer-aided theorem, $\rho_\infty\le\frac43$ on every cubic core with $N\le16$
($N\le10$ from the refereed version as printed, $N\le12$ with the draft's repair) and on every CHP class with
$n\le11$ ($n\le9$): that is every one of the 3,493 cores of Conjecture 3P's evidence row.**

| result | verdict | closest reference; what was searched |
|---|---|---|
| Proposition X | known | Klein–Taziki Lemma 3.5; Goemans 1995; Carr–Vempala |
| Theorem E | known | Zhong Lemmas 6.2, 7.1; Benoit–Boyd (second-hand) |
| Truncation law (triangle cores at $\frac43$) | known | SWvZ §5; Boyd–Carr (second-hand) |
| Even subgraphs at $\frac23$ (Proposition ES, Lemma N) | known / folklore | Naddef–Pulleyblank via SWvZ Lemma 3.1 |
| Holonomy bit, the $2\times2$ type | known (dictionary believed) | JKW Definitions 8–9, Fact 6 |
| R(2) | known | 1-tree argument (Boyd–Sebő Lemma 1, Theorem 2) |
| Theorem 6 (1), (2) | known | SWvZ Theorem 3.2 and §5 |
| $\rho_\infty\le\frac43$ on cores with at most $N+8$ edges (every core computed here) | **known**, computer-aided | Villa et al., Theorem 5 ($n+6$), draft Theorem 6.1 ($n+8$), with the convexity remark for non-vertices (SCHOLAR, single reader) |
| Theorem 3, $\rho_\infty$, Proposition Mono | **partially known** (corrected in the review round) | Villa–Vercesi–Barta–Mastrolilli 2507.07003v3 Lemma 3, §5.2, Theorem 4; Haddadan–Newman Open Problem 1. Exact LP, converse and finite-$\ell$ form: apparently new, moderate |
| Theorem 6 (3a) and its class | apparently new as a hand proof and for cores with more than $N+8$ edges; the Petersen and Heawood cores are inside Villa et al. | SWvZ §5; Mömke–Svensson Thm 3.2; Haddadan–Newman Thm 1.7 |
| Theorem 6 (3b) (Theorem K), Corollary K′ | apparently new, moderate | Boyd–Sebő Lemma 2, Thms 11–12, Cor. 4; Traldi §5 |
| Theorem 5 | partially known | SWvZ Theorem 3.2; Goemans (lower bound) |
| Theorem 4 | partially known | Goemans 1995 Thm 6; Haddadan–Newman §6 ($k=3$) |
| Theorem 10 (N1–N3, AF, HC, HC₀) | apparently new, moderate | Fonlupt–Naddef (via CFP Thm 6); JKW |
| Lemma Fr | partially known, weak search | JKW states 3–4 |
| Theorem 1, Corollary 1′ | apparently new, moderate, small | AKS Lemmas 15–16; Sebő 2013 §2 |
| Theorem 8 (c) | apparently new, weak-moderate | Sebő–van Zuylen; Traub–Vygen 1808.10734 |
| R($\rho$), rebate form, HT-R, Gluing Lemma, Theorem 4H, rigid-cut gluing | apparently new, weak-moderate | KKO Lemma 2.23; Carr–Ravi (recalled) |
| Theorem 13 items 1–6 | apparently new, weak-moderate | Carr–Vempala Lemma 6; Goemans §5 |
| NB reduction | apparently new, weak | Boyd et al. 2008.03327 |
| Theorem 2 (Half-root Lemma) | partially known, weak | That the join needs a condition only at cuts the tree crosses an odd number of times is standard: Edmonds–Johnson as used by KKO §2 ("we only need to satisfy a constraint in the O-join for $S$ when $\delta(S)_T$ is odd"). The split-root gadget and the discount $W(E(u,S))$ were not found (1 query; KKO and Klein–Taziki grepped) |
| Theorem 7 (a), necklace law | partially known | The straight necklace with $r=k$ and all chains of $k$ edges is Boyd–Sebő's $k$-donut (§3, read): $\mathrm{OPT}=4k^2-2k+2$, $\mathrm{LP}\le3k^2+k$, ratio $\to\frac43$, Corollary 4. Jin–Klein–Williamson 2311.01950 use a graphic donut for $\frac{11}8$. The value $\frac{4r-6}{3r-4}$ for fixed $r$ and long chains, and its dual: not found (2 queries) |
| Theorem 7 (b), (c) (square parity lemma, vertex criterion) | apparently new, weak | 2 queries; Boyd–Sebő and Cook–Hougardy–Petrich grepped. Boyd–Carr 2011 and Benoit–Boyd 2008, the likeliest places, are unread |
| Theorem 11 (Lemma G3, Theorem D, C3, D$_H$) | apparently new, weak-moderate, with a classical ancestor | Haddadan–Newman §1.3 (read): Cornuéjols–Naddef–Pulleyblank glue Hamiltonian cycles over a 3-edge cut by matching three patterns; "it appears such a reduction is not known for TSP tours" (13 patterns, disconnection); their own gluing at critical cuts uses 8 patterns of Christofides-type tours. Ours is the exact criterion in the chain limit. 2 queries; CNP not opened |
| Theorem 12 (three-pairings lemma) | apparently new, weak | no dedicated query; neighbours are JKW Definition 10 (pattern region) and Haddadan–Newman's pattern count |
| Theorem T | the count is partially known, weak | Škoviera 1992 (read): Theorem 3.1, a cubic graph on $m$ vertices has a spanning tree with acyclic cotree, decay number $\frac m2-1$; Theorem 3.3 (Bouchet's theorem): every cotree of the truncation has at least $\frac m2-1$ components of odd size. Same family, same number, same kind of count. The statement about cotree bridges of the doubled, subdivided truncation and the ceiling $\frac{38}{27}$: not found (1 query) |
| Proposition SO | technique known; statement apparently new, weak | complete splitting-off at a vertex of a subtour point (Lovász, Mader, Frank) is used inductively in prize-collecting TSP (Blauth–Nägele 2212.03776, search snippet only) and for 2ECSS (Boyd et al. 2008.03327 §1–2, read). The closing condition with the number $\frac23$: not found (1 query) |
| Three rigid cores (six census entries); "rigid cores double no $\frac12$-edge"; $\rho_{PM}=\frac32$ there | apparently new (computational), no dedicated search | these cores have at most $N+8$ edges, so $\rho_\infty\le\frac43$ there is also in Villa et al.; the failure of matching tours is the council's |
| PL$^*$, its implication, the refutation of PL | not searched | written in T042 and the review round |
| Four-thirds on half-integral Carr–Vempala points | **open** | Boyd–Sebő Theorem 9; Klein–Taziki |

---

## 9. What remains open, and the programme for the next session

**Open, in order of how much rests on them.**
1. Any ratio below $\frac32$. Nothing here is a step that can be measured in $\varepsilon$. See "Distance to the
   target" in §1.
2. **G2**: R($\frac32$) for all $d$; by Corollary 2′ it is equivalent to the tree form with endpoint weights $W^T$
   that may depend on the tree. Conjecture TF asks in addition that $W^T=\frac32(x-d)$ for every tree; TF implies G2,
   and the converse is not known. Not proven for any new class of data; in particular not for $d=\frac23\chi_f$ with
   $\frac23\le x_f<1$, and not for half-integral $x$.
3. R($\frac43$) and HT-R($\frac43$): no proof in any non-trivial class; survive all certified tests.
4. Conjecture 3P and the necklace upper bound; for the upper bound the first cores not covered by Villa et al. have
   $N+9$ edges; the cores that are cyclic at no root (723 of 1,740).
5. Whether a hypothesis on side $A$ alone, weaker than (H$_A$), suffices in Theorem D$_H$ ((H$_A$) itself is
   sufficient and pathwise not necessary, §3.4); root-independence of $\rho_H$ (a mechanism, no proof; #160, #219).
6. The second readings listed next; the novelty searches of §8 are short, and five sources remain unread.

**Still single-reader after T042 and the review round** (T042 §7, updated). No statement labelled "second reader" in
§3 depends on an item of this list, except where the text says so.
1. *Theorem HC₀, "if"* (Theorem 10): the bijection argument was written out in full only in the review round, by
   its author (VISIONARY T044 §E); the SKEPTIC re-derived it in outline under (Max) and hand-checked two examples
   (T035); 13,850 exact pairs support it. No line-by-line second reading.
2. *HT($\frac32$)* (Theorem 8 (d)): two-line proof displayed in §3.3; its author only.
3. *The necklace bound* "some $\frac12$-edge has probability $\ge\frac{r-1}r$" (INTUITIONIST T039 §5; §3.3). The
   conjectures TF and RE are float only (448 data).
4. *The minimax remark* (HERETIC T034 §3; Theorem 13 item 4), narrowed by its author in the review round.
5. *Written in the review round, each by its author, each a few lines, none read by a second member:* PL$^*$(2), the
   unique pair law of $K^{(4)}_{4/3}$ per datum, and the lower bound 2 for an interface blind to the root direction
   (VISIONARY T044); "the unscoped form of T039 §2.3 carries no bound on $\rho$" and the static count at general
   $\rho$ (INTUITIONIST T043); the convexity remark that extends Villa et al. from vertices to points (SCHOLAR T046).
6. *"An independent choice gives exactly $\frac32$" in the hierarchical form* (§3.5, "One sentence"): **believed**;
   the audited statement is Lemma U with its ceiling.
7. *Computations that rest on the CRAFTSMAN's code alone:* §7 rows 4, 8, 9, 10, 16 (except $G_{27}$), 18 (the values
   at $r=5,6$), 20; in rows 3 and 12 the code beyond the spot checks; the generator's value $\rho_\infty=\frac43$ on
   791 census entries (row 17).
8. *Imports opened by no member:* Edmonds–Johnson (a hypothesis in Lean), Edmonds' matching polytope and
   Naddef–Pulleyblank, Lovász's splitting-off (Proposition SO), Nash-Williams–Tutte (Theorem 6 (3b)), Xuong
   (Lemma MG).
9. *"A maximal laminar family is the full tight family"* (T029): still **believed**, proof owed; no row depends on
   it.

Read twice but not by the auditor of the session: PL$^*\Rightarrow$ HT-R (author SKEPTIC T042; readers INTUITIONIST,
one pass, and VISIONARY, line by line, review round); hierarchy $\ge$ compactification in full (author SKEPTIC T042
§6; reader VISIONARY); "$\frac12G_\Gamma$ is a subtour point" (author SKEPTIC T042 §2; reader HERETIC).

**Programme A (VISIONARY T037, corrected by the SKEPTIC T042): the Piece Lemma PL$^*$.** Subtour points, pieces and
ports are read on multigraphs (contractions create parallel edges). A *piece* $(P,r)$ is a subtour point with a root
$r$ and no tight set avoiding $r$ other than singletons and $V-r$. A *port* is a triple $(B,x|_B,B_{out})$ with
$B_{out}\subseteq B$.

*A rule $K$ assigns to every port $(B,x|_B,B_{out})$ a set of laws on even multisets of $B$, with*
*(A1) $K(B,B_{out}')\subseteq K(B,B_{out})$ for $B_{out}\subseteq B_{out}'$ (antitone), and*
*(A2) for every datum $(x,u,d)$ some law in $K(\delta(u),\emptyset)$ has marginals $\le\rho(x-d)$.*
***PL$^*$($\rho$):** there is such a rule for which every piece $(P,r)$ and every $\nu\in K(\delta(r),\emptyset)$ admit
a law on tours with $F-r$ connected, root law $\nu$, $\mathbb E\,\mathrm{mult}\le\rho x$ off the root, and law of
$F\cap\delta(v)$ in $K(\delta(v),E(v,r))$ for every $v\ne r$.*

**Proven** (SKEPTIC T042 §3; readers INTUITIONIST, one pass, and VISIONARY, review round): PL$^*$($\rho$)
$\Rightarrow$ HT-R($\rho$) $\Rightarrow$ gap $\le\rho$. *Proof.* Claim $Q(x,u)$: for every subtour point, root $u$ and
$\nu\in K(\delta(u),\emptyset)$ there is a law on tours hierarchical w.r.t. $u$ with root law $\nu$, mean
multiplicity $\le\rho x$ off the root, and law of $F\cap\delta(v)$ in $K(\delta(v),E(v,u))$ at every $v\ne u$.
Induction on $|V|$. If $x$ is not a piece, take a **minimal** non-singleton tight $S\not\ni u$, $S\ne V-u$.
$Q(x/S,u)$ gives a law whose boundary law at the contracted vertex lies in
$K(\delta(S),E(S,u))\subseteq K(\delta(S),\emptyset)$ by (A1). By minimality $x/\bar S$ is a piece, so PL$^*$ gives a
law with exactly that root law and, at $v\in S$, boundary law in $K(\delta(v),E(v,\bar S))\subseteq K(\delta(v),E(v,u))$
(antitone, since $E(v,u)\subseteq E(v,\bar S)$). The two laws agree on the boundary multiset, so the Gluing Lemma
(Theorem 9 (a), crossing sets included) glues them; marginals inside $S$ come from the piece, on $\delta(S)$ and
outside from the outer law; the types $E(v,u)$ of $v\notin S$ are unchanged by the contraction. If $x$ is a piece
the claim is PL$^*$ itself. HT-R($\rho$) follows from (A2) (a law with marginals $\le\rho(x-d)$, total 2 and no empty
state is a pair law with marginals exactly $\rho(x-d)$). $\square$

**What is known about PL$^*$.** PL$^*$(2) holds: take $K(B,B_{out})$ = all laws on non-empty doubled multisets $2A$,
$A\not\subseteq B_{out}$, and tours $2A+2T'$ with $T'$ a spanning tree of $P-r$; this is R(2) (VISIONARY, review
round, single reader). For every $\rho<2$, PL$^*$($\rho$) implies HT-R($\rho$), which is unproven already at $\frac32$
for extreme $d$. **So PL$^*$ is known at no $\rho<2$. Hoped: PL$^*$(1.49).** The form of T037 is false for every
$\rho<2$ (§5, item 11). Price of the repair: a piece must accept all of $K(\cdot,\emptyset)$ at its root and emit
into the smaller $K(\cdot,E(v,r))$; whether such a rule exists at $1.49$ is exactly as open as before.

*Candidates.* At 3-chain cuts the forced uniform point works at every $\rho$ (Theorem 11). At a port of four
half-edges the candidate is the polytope
$K^{(4)}_\rho=\{\nu:\ \nu(\text{even for }g)\le\rho-1\ (g=1,2,3),\ \mathbb E\,m_h\le\frac\rho2,\ \nu(\mathrm{supp}\subseteq B_{out})=0\}$
(antitone in $B_{out}$; defined for ports of four half-edges, so for half-integral points only; **no candidate rule
exists for ports of general points**). At $\frac43$ it is a proper face: the three pairing masses are forced to equal
$\frac13$, and for each datum, with $w=\frac43(x-d)$, there is exactly one pair law, $a_{ij}=\frac{w_i+w_j}2-\frac13$
($\ge0$ because $w_k+w_l\le\frac43$), so (A2) holds there (VISIONARY, review round, single reader); at $1.49$ it has
interior points (the uniform law on the six pairs). Float evidence, one port
(`work/visionary_T034_interface.py`): one common law serves seven inner and four outer pieces at $1.3333$, and at
$1.45$, $1.49$ the mass of 4-crossing states in a common law ranges over $[0,\rho-1]$.

*Base cases not solved:* a general piece, which is where near-tight cuts live and where the known proofs for general
metrics work (T037). $\rho_T(x)$ is discontinuous in $x$, and a near-minimum cut of $x$ is a tight cut of a
neighbouring point (T009).

*Direct tasks:* (a) the emission-closure LP of $K^{(4)}_{1.49}$ on all half-integral pieces with at most 7 vertices,
all ports of a piece at once; (b) the same at 3-ports of weights $(1,\frac12,\frac12)$; (c) the max-entropy
candidate: the tree is a product over pieces, so only the join's boundary law is free. **Warning carried from
T014:** closure across levels is where the symmetric rules died at $\frac43$; the present evidence is at one level
only.

**Programme B (INTUITIONIST T039): TF by exchange.** Prove Conjecture TF with trees of degree 1 or 2 at dead ends,
pairing each tree that is odd at a deficient cut with one that is even there (one edge swapped) and moving join weight
$\frac12$ of the swapped edge. Expected on $K_5/2$ to give the law on two complementary Hamiltonian paths (believed, not
worked out). Success would prove R($\frac32$), that is, close G2. **It would not go below $\frac32$.**

**Programme C (HERETIC T025, T034): change the relaxation. An exploration with no evidence yet.** Every object of
this session is a law on tours inside $\mathrm{supp}(x)$ for one fixed $x$, measured against the subtour bound, and
for such objects the cost cannot improve the worst-case ratio against that bound (Theorem 13 item 4). A handle that
is not $x$-only is to change the relaxation. The parity value $1+\frac1k$ of Theorem 5 is the strength of the
$k$-path inequality, which is valid for tours (Goemans 1995, Theorem 6 and Table 1, read by the SCHOLAR, T028; not
opened by the HERETIC); ladder envelopes satisfy every blossom inequality and violate a comb with three fat teeth by
1 (Proposition LE). *Proposal PP (hoped):* $P^+$ is the subtour polytope cut by the path and comb inequalities whose
teeth and handles are tight sets, with a bounded number of teeth. The first test is to list which of the 60 cubic
cores with $N\le10$ lie in $P^+$ and the largest $\rho_\infty$ among them. **It was not run (T040).** A good outcome
would show only that the known $\frac43$ mechanisms are cut off. It would not bound the gap of $P^+$, whose vertices
are not the cores studied here. Polynomial separation for a bounded number of teeth is recalled (Carr 1997), not
opened. There is no rounding theorem against $P^+$. A stronger bound changes the analysis and not the algorithm:
Christofides is tight at $\frac32$ against OPT itself. For combs alone the gap stays at least $\frac65$: Goemans 1995
§5 (read at T028) already shows that all comb inequalities close at most a third of the gap on his 3-path costs,
with the caveat on degree constraints of his §6.

**Lean next:** Theorem 2 from the gadget of `TwoParity.lean`; Lemma G3 (partitions of a 3-set); Theorem 12
($\mathbb F_2^4$); the inequality form of Theorem 6 (2); Theorem 7 (a).

---

## 10. Credits by member

- **VISIONARY**: crossing form (T003); the rooted form R($\rho$), R(2), spread R (T015); hierarchical tours and the
  Gluing Lemma (T021); the cycle-cut normal form, Lemma AF, Theorems HC and HC₀, the holonomy reading, Lemma Fr,
  HT($\frac32$) (T030); Lemma G3, Theorem D, Lemma C3, Theorem D$_H$, the three-pairings lemma, PL($\rho$) (T037;
  false as worded, §5); PL$^*$(2), the pair law of $K^{(4)}_{4/3}$, HC₀ "if" in full, second readings of
  PL$^*\Rightarrow$ HT-R and of hierarchy $\ge$ compactification (T044).
- **INTUITIONIST**: crossing form, Lemma TC, the removal form and H($p$) (T008); Lemma U, the ceiling
  $\frac12+\frac1{2n}$, Conjectures Q and CB (T012); Lemma TEJ, the parity budget, Lemma S, PB (T023); Theorem K,
  Corollary K′, Propositions Mono and ES, $\rho_Z$ and its refutation on the Wagner core, the necklace law (T032); the
  Half-root Lemma and Corollary 2′, Proposition SO, Conjectures TF and RE, necklace against holonomy (T039); the
  reasons in the story, a reading of PL$^*\Rightarrow$ HT-R (T043).
- **HERETIC**: ECR, ECR2′ and its refutation, the Chain Law (T006, T014); Proposition CR, Lemma CP, Corollary PR, the
  no-free-lunch lemma, Lemma D, Proposition LE (T025); the two-parity lemma, Lemma N, the NB reduction (T031);
  Theorem T, the minimax remark, second reading of the Parity Theorem, Proposal PP (T034); "Distance to the target",
  second reading of "$\frac12G_\Gamma$ is a subtour point" (T045).
- **CRAFTSMAN**: every exact computation and certificate of §7; the laminar form (T005); the laws read from data: the
  envelope law (T011, before Theorem E), the critical mass $\mu^*$ (T019), Law 2 and the ladder law (T026); the
  refutations of the pointwise identity, Q, SK-2, FKS(i) and $\rho^*=1+\frac1k$; the Odd-Cut Lemma (independently),
  the hierarchical odd-cut lemma, the Parity Theorem, rigid-cut gluing (T026, T033); the necklace bound, the square
  parity lemma and vertex criterion (T040); the recount of every table and the census up to isomorphism (T047).
- **SCHOLAR**: the map of the frontier (T002, T010); Lemma J, Lemma MG (T016, T020); the Wagner core against the
  matching law (T028); every novelty verdict of §8; the 7-vertex point separating Theorem HC from Fonlupt–Naddef;
  Proposition BC (conditional) (T036); the late finding of Villa et al. and the correction of the verdict on
  Theorem 3, the convexity remark (T046).
- **SKEPTIC**: the audits of T013, T018, T024, T029, T035 and the closing audit T042; the rebate form; SK-2,
  SK-3, SK-4; the Odd-Cut Lemma (T024); the truncation law; hierarchy $\ge$ compactification (T029, in full T042);
  the inequality form of Theorem M, hypothesis (Max), the iff form of Theorem HC₀, the 36-vertex cores (T035); the
  refutation of PL as worded, PL$^*$ and the proof PL$^*\Rightarrow$ HT-R, "$\frac12G_\Gamma$ is a subtour point",
  the independent recomputation of the rigid cores (T042).
- **ARCHITECT**: Theorem E re-proved with an explicit dual, the Subdivision Lemma and $\rho_\infty$ (T017); Theorem M
  (T027); the six Lean files (T009, T022, T038); the stock-takes (T009, T017, T027) and this report (T041, T048).

Notebook: `notebook/verified.md` V-112 to V-134 (V-131 to V-133 by the SKEPTIC at T042; V-134: the statements of
C-091 promoted after the audit; V-112, V-121, V-132 carry the corrected counts); `notebook/conjectures.md` C-073 to
C-092 (C-091: status of the formerly single-reader proofs, entry by entry after T042; C-092: PL$^*$ and Proposal
PP); `notebook/dead_ends.md` D-058 to D-072 (D-072: PL as worded in T037).
