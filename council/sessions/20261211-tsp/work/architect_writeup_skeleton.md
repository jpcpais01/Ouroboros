# Write-up skeleton, session 20261211-tsp (ARCHITECT, T038; not the write-up itself)

**Form of the document: an honest progress report.** No ratio below $\frac32$ is proven for general metrics, for
half-integral points, or for any class not already in the literature at $\frac43$. Title proposed: *Metric TSP below
$\frac32$: the compactified core, the rooted form, and where Christofides–Wolsey loses.* Deliverables of `problem.md`
served: 4 (structure), 5 (certified computation), 6 (Lean backbone pieces), and a class statement towards 2.

## A. Section list

0. **Verdict and summary.** What is proven, what Lean checked, what is certified by computation, what is conjectured, what was refuted. One table.
1. **Setting and conventions.** Subtour point; tours = connected even spanning multigraphs inside $\mathrm{supp}(x)$; $\rho_{CV}$ (edge form), $\rho_T$ (cut form), their order $\rho_N\le\rho_T\le\rho_{CV}$; cores, chains, $x^{(\ell)}$; $E(a,b,c)$, ladders $L_r$, $C+2M$ and square cores; root data $(u,d)$; hierarchical tours; label conventions (proven / audited / Lean / certified exact / float / known).
2. **The classical backbone, in the form used.** Crossing form (Prop. X); Wolsey and its $s$–$t$ form (Theorem 2P, 2P′); R(2), spread R($\rho$), HT($\frac32$).
3. **Compactification.** Subdivision Lemma and $\rho_\infty$; monotonicity; Odd-Cut Lemma and the Parity Theorem; the even-subgraph law; Theorem M with its two sufficient conditions (matching cuts; Theorem K as the case $N\subseteq F$); Theorem E (known); certified tables; Conjecture 3P and the ladder and necklace laws.
4. **The rooted form and the hierarchy.** R($\rho$) and its rebate form; chain roots (Prop. CR, Lemma CP, Cor. PL); hierarchical tours, Gluing Lemma, hierarchy $\ge$ compactification, hierarchical odd-cut lemma; the cycle-cut normal form (N1–N3, Lemma AF, Theorem HC, Theorem HC₀, Lemma Fr); rigid-cut gluing; HT-R evidence.
5. **Where $\frac32$ is lost (deliverable 4).** Lemma U and the Chain Law; Lemma J, Lemma MG; Lemma TEJ, the parity budget, Lemma S; no-free-lunch; Lemma D and Prop. LE; Lemma N, the NB reduction and its ceiling (Theorem T); "independence gives exactly $\frac32$".
6. **Refuted statements.** Each with its counterexample and the lesson (list C below).
7. **Open conjectures, with evidence** (list D below).
8. **Lean.** File-by-file table: statement, what it says, what it does not say (labels of T029).
9. **Computation.** Scripts, certificate files, independent verifiers, what is exact and what is float.
10. **Literature and novelty** (the Scholar's table: read / recalled; known / partially known / apparently new).
11. **Where the next attack should go.**

## B. Statement list (final names; session names in brackets)

Status codes: **P** proven on paper; **A(n)** audited by the named member in turn n; **L** Lean (no `sorry`, standard axioms); **Cx** certified exactly (rational certificates); **Cf** checked in float; **K** known. Novelty as reported by the Scholar (T010, T020, T028 and the final table of T036), copied, not re-judged by me.

| # | final name [session name, turn] | statement in one line | status | proved by | audited by | Lean | novelty |
|---|---|---|---|---|---|---|---|
| 1 | **Proposition X** (crossing form) [Proposition A, T003 = T008; laminar form "Lemma 1", T005] | $\mathrm{gap}(x)\le\rho$ iff for all tight-cut weights a law on tours has $\mathbb E|F\cap\delta(S)|\le2\rho$ on charged cuts; laminar form equivalent | P, A | VISIONARY, INTUITIONIST, CRAFTSMAN | SKEPTIC T013, T029 (needs parsimonious property for metric costs) | accounting lemma only: `Crossing.lean` (`crossing_exists_lp`) | **known** (Klein–Taziki Lemma 3.5; Goemans 1995; Carr–Vempala) |
| 2 | **Theorem 2P** (two-parity lemma) [Theorem 1, T031] | $z$ is $s$–$t$ feasible iff $z\in D(W)+D(W\triangle\{s,t\})$ for every even $W$; $s=t$ is Wolsey | P; Cf 161,280 pairs | HERETIC | not yet audited on paper; "only if" compiled | `TwoParity.lean` (`two_parity`), Edmonds–Johnson for $G^+$ as hypothesis; converse not in Lean | apparently new, moderate (sharpens An–Kleinberg–Shmoys Lemmas 15–16; Traub–Vygen book not opened) |
| 3 | **Theorem 2P′** [Theorem 2, T031] | one MST, Christofides join and Hoogeveen join: $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ | P; Cf 2,880 instances | HERETIC | not yet audited | accounting: `TwoParity.lean` (`path_plus_tour_le`); tree-polytope fact and tourhood are hypotheses / not formalized | apparently new, moderate, small |
| 4 | **R(2)**, **spread R($\rho$)**, $\rho\ge\frac32$, **R$_E$(2)**, **HT($\frac32$)** [T015, T021, T030 §0] | rooted tree doubling; Wolsey with a spread refund; Wolsey's tours are hierarchical | P (given tree and $T$-join polytope theorems) | VISIONARY | SKEPTIC T018, T029 | no | R(2) **known** (1-tree argument, Boyd–Sebő); the rest apparently new formulation |
| 5 | **Subdivision Lemma**, definition of $\rho_\infty$ [T017] | $\rho_{CV}(x^{(\ell)})$ = core LP with rows $\mathbb E\,\mathrm{mult}_e+2(1-\frac1{\ell_e})\Pr[\mathrm{mult}_e=0]\le\rho$ | P, A | ARCHITECT | SKEPTIC T024 | no | apparently new, moderate (nearest: Haddadan–Newman Open Problem 1) |
| 6 | **Proposition Mono** [Proposition 1, T032] | $\rho_{CV}=\rho_1\le\rho_\ell\le\rho_\infty$; on a subdivision-closed class $\sup\rho_\infty=\sup\rho_{CV}$ | P, A | INTUITIONIST | SKEPTIC T035 | no | new in language only |
| 7 | **Odd-Cut Lemma** [SKEPTIC T024; "Lemma P", CRAFTSMAN T026] | a cut of $k$ chains, $k$ odd, forces $\rho_\infty\ge1+\frac1k$ (parity only) | P, A, L | SKEPTIC, CRAFTSMAN (independently) | each other; HERETIC T034 | `Tours.lean` (`odd_cut_usage`, `odd_cut_bound`) | partially known: Goemans 1995 Thm 6; Haddadan–Newman §6 ($k=3$) |
| 8 | **Hierarchical Odd-Cut Lemma** [T033 §1] | $k$ odd tight bundles across $\delta(S)$ force $\rho_H\ge1+\frac1k$ | P | CRAFTSMAN | not yet audited | no (same counting as #7) | apparently new, weak-moderate |
| 9 | **Parity Theorem** [T033 §3] | without connectivity the compactified value is exactly $1+\frac1k$ ($1$ if no odd chain cut) | P; Cx 60/60 | CRAFTSMAN | HERETIC T034 (second read, one wording repair) | lower bound only (#7) | partially known (SWvZ Thm 3.2 gives $\frac43$; Goemans the lower bound; the pointwise value not found) |
| 10 | **Proposition ES** [Proposition 2, T032] | bridgeless $\Gamma$ has a law on even subgraphs with every edge at $\ge\frac23$ | P, A | INTUITIONIST | SKEPTIC T035 | no | **known** / folklore (Naddef–Pulleyblank via SWvZ Lemma 3.1) |
| 11 | **Theorem M** (matching law) [T027; inequality form T035] | cubic core $H=F+M$: $F_N$ is a tour iff $H-(N\cap F)$ connected; a law on good $N$ with $\Pr\le\rho-1$ on $M$, $\ge1-\frac\rho2$ on $F$ gives $\rho_\infty\le\rho$ on all subdivisions; with marginals $\frac13$: exactly $\frac43x$; sufficient: no matching cut inside $F$ | P, A, L (i)–(ii) | ARCHITECT; inequality form SKEPTIC | SKEPTIC T035 (278 cores exact) | `Tours.lean` (`matchTour_deg`, `matchTour_isTour_iff`, `matchTour_marginal`, `theoremM`); existence of the law is a hypothesis | (i)–(ii) **known** (SWvZ Thm 3.2 and §5); (iii) and the class apparently new, moderate |
| 12 | **Theorem K** and **Corollary K′** [T032] | square core without necklace 2-cut: Hamiltonian cycle through all 1-edges of cost $\le c(M)+\frac13\sum\min+\frac23\sum\max$, so $\rho_\infty\le\frac43$; no 2- or 3-necklace: Hamiltonian hull; a square vertex has a 2- or 3-necklace | P, A | INTUITIONIST | SKEPTIC T035 (non-vacuous from 36 vertices; no vertex known in the class) | no | apparently new, moderate (Boyd–Sebő have the cycle, the switch, a greedy optimum, no $\frac43$ statement; their tight examples are necklaces) |
| 13 | **Truncation law** [T024] | triangle cores: $\frac43$ by the matching law | P, K | SKEPTIC | ARCHITECT (case of #11) | covered by #11 | known (Boyd–Carr 2011 via SWvZ) |
| 14 | **Theorem E** [T017] | $\rho_T=\rho_{CV}=1+\frac1{3+2H}$ on $E(\ell_1,\ell_2,\ell_3)$, with explicit law and dual | P, A, K | ARCHITECT | SKEPTIC T024 | marginal identity only: `Envelope.lean` (`marginal`) | **known**: Zhong 2102.04765 Lemma 6.2; Benoit–Boyd; explicit dual ours |
| 15 | **R($\rho$)** rooted form and rebate form [T015, T018] | $\rho(x-d)$ dominates tours $\iff$ $\mathrm{OPT}(c)\le\rho(c\cdot x-c\cdot d)$ | definition + duality P | VISIONARY, SKEPTIC | SKEPTIC T018 | no | apparently new formulation |
| 16 | **Proposition CR** (chain root) [Proposition A, T025] | at a root inside a 1-chain: R($\rho$) $\iff(2-\rho)P+(\rho-1)C\le\rho z$ | P, A | HERETIC | SKEPTIC T029 | no | apparently new |
| 17 | **Lemma CP** [Lemma B, T025] | $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ for metric costs | P, A (two-loss case added) | HERETIC | SKEPTIC T029 | no | apparently new (weak-to-moderate search) |
| 18 | **Corollary PL** [Corollary C, T025] | R($\rho$) $\Rightarrow$ gap $\le\rho$ and path-LP ratio $\le\frac1{2-\rho}$ (beats Traub–Vygen 1.5284 iff $\rho<1.3457$) | P, A | HERETIC | SKEPTIC T029 | no | apparently new |
| 19 | **Gluing Lemma** for hierarchical tours [T021] | hierarchical tours of $x/S$ and $x/\bar S$ with equal boundary multisets glue; needs $F\subseteq\mathrm{supp}(x)$ | P, A | VISIONARY | SKEPTIC T029 | no | partially known (KKO, JKW; Haddadan–Newman over 3-cuts) |
| 20 | **Hierarchy $\ge$ compactification** [T029] | HT-R($\rho$) $\Rightarrow\rho_\infty\le\rho$ on every core | P | SKEPTIC | not yet audited | no | new in the council's language |
| 21 | **Normal form N1–N3, Lemma AF** [T030] | cyclic hierarchy: tour $\iff$ meets every class; one parity bit per tight set; chain coupling keeps marginals | P, A | VISIONARY | SKEPTIC T035 | no | apparently new, moderate; the $2\times2$ type is JKW's (known) |
| 22 | **Theorem HC** [Theorem U′, T030] | cyclic hierarchy in which every non-singleton set has a singleton child $\Rightarrow$ $x$ is a convex combination of Hamiltonian cycles | P, A; Cf 300 points | VISIONARY | SKEPTIC T035 ("there is a hierarchy") | no | apparently new, moderate (not a corollary of Fonlupt–Naddef: 7-vertex example, T036) |
| 23 | **Theorem HC₀** and **Lemma Fr** [Theorem U, Lemma F, T030; iff form T035] | half-integral, hierarchy with (Max): Hamiltonian hull $\iff$ holonomy $h_S=0$ at every vertex-free cycle; $h_S=1$ forces HT-value $\ge1+\frac1{k+2}$ | P with (Max), A | VISIONARY; (Max) and iff SKEPTIC | SKEPTIC T035 | no | theorem apparently new; holonomy bit **known** (JKW straight/twisted); Lemma Fr partially known |
| 24 | **Rigid-cut gluing** [T033 §4] | at a 3-chain cut, free junctions on both sides glue to $\rho_\infty\le\frac43$ | P (conditional); hypothesis Cx 30/30 | CRAFTSMAN | VISIONARY T037 (sound; hypothesis can be weakened) | no | apparently new in this form; ancestor Cornuéjols–Naddef–Pulleyblank 1985 (recalled) |
| 25 | **Lemma U** (unbiased cotree join) [T012] | half of $Z(K)$ contains a non-bridge; $\mathbb E|F\cap D|=\frac12(|D|+t_D+\beta_D)$; 4-cut hit probability | P, A, L | INTUITIONIST | SKEPTIC T013, T029 | `LemmaU.lean` | elementary; not found stated |
| 26 | **Chain Law** [T014] | removal laws on a doubled chain: $\Pr[X]\ge2p-\frac{2(1-2p)}L$ | P, A; counting L | HERETIC | SKEPTIC T018, T029 | counting step: `ChainLaw.lean` | apparently new |
| 27 | **Lemma J** [T016], **Lemma MG** [T020] | blockwise nonzero cycle-space law; maximum-genus counting (given Xuong) | P, A | SCHOLAR | SKEPTIC T024, T029 | no | elementary / given Xuong |
| 28 | **Lemma TEJ** [Lemma P, T023], **parity budget**, **Lemma S** | tour = tree + endpoints + join; budget per cut; static schemes are rigid ($\tau+y=w$) | P, A | INTUITIONIST | SKEPTIC T029 | no | dictionary standard (AKS); budget and Lemma S apparently new |
| 29 | **No-free-lunch Lemma** [T025] | an $x$-only law that is good against OPT on tight-cut costs is good against the LP | P, A (needs $y\ge0$ on singletons) | HERETIC | SKEPTIC T029 | no | apparently new |
| 30 | **Lemma D**, **Proposition LE** [Proposition E, T025] | blossoms on half-integral points; ladder envelopes keep $\to\frac43$ under all 2-matching inequalities | P, A (all $L\ge2$) | HERETIC | SKEPTIC T029 | no | apparently new; gap(subtour $\cap$ combs) $\ge\frac65$ known (Goemans) |
| 31 | **Lemma N**, **NB reduction** [T031 §2], **Theorem T** [T034] | per-tree $\frac23$ law on cotree non-bridges; NB($\pi$) $\Rightarrow$ ratio $2-\frac43\pi$; $\inf\pi^*\le\frac49$ (ceiling $\frac{38}{27}$) | P | HERETIC | not yet audited | no | Lemma N **known** / folklore; NB reduction apparently new, weak; Theorem T not searched |
| 33 | **Theorem D**, **three-pairings lemma** [T037] | exact interface at a 3-chain cut (which chain is doubled, is the junction split); max-over-pieces at every $\rho\ge\frac43$; an interface blind to the inside costs exactly $\frac43$ | P (as posted; I have read only the summary) | VISIONARY | not yet audited | no | not searched |
| 32 | **Lemma TC** [Lemma B, T008] | cut count of the max-entropy tree on a tight set $=1+$ Poisson-binomial | P modulo standard strongly-Rayleigh facts | INTUITIONIST | not audited | no | standard (KKO) |

Not in the list on purpose: Lemma $\Lambda$ ["Lemma 1", T004] ($x/\lambda_T$ is a feasible join point): true, but the scheme it serves is dominated; it goes to §6 as part of the dead end.

## C. Refuted (section 6), each with witness

Unrooted $\Phi$ (Hamiltonian cycle: $\frac32$); pointwise "$2x$ loses nothing" (D-058); ECR2′ (D-059); Q ($n=27$, D-060); SK-2($p>\frac12$) ($E(1,1,2)$, D-061); symmetric PFP (withdrawn); R($\frac32$) at extreme $d$ by tree-independent joins (D-062); CNP = "connected Naddef–Pulleyblank" (Wagner core, T027/T028); "no doubled $\frac12$-edge in the limit" (Wagner: $\frac54$ vs $\frac76$, D-064); $\rho^*=1+\frac1k$ as a general formula ($k=7$, $N=14$, D-065/068); PB second half as worded (D-066); "refund free above $\rho_H$" (CHP 8 #9, D-067); NB edge form with $\pi\ge\frac12$ (D-069); the first version of rigid-cut gluing (pendant blob); "gap carried exactly by frustrated cycles" (over-claim, T035: proven only at $\rho=1$).

## D. Conjectures with evidence (section 7)

| name | statement | evidence | label |
|---|---|---|---|
| **R($\frac43$)**, **R($\frac32$)** at extreme $d$ (C-076) | rooted form at every root and datum | about 145,000 certified root data; compactified R on all subdivisions of the 60 cubic cores $N\le10$ (4,544 data; root-row lift not yet audited) | certified on instances; conjecture |
| **HT-R($\frac43$)**, **HT-R($\frac32$)** | same with hierarchical tours | **52,068 pairs $(u,d)$**, all 531 CHP classes $n=8,9,10$ + named + strict $N=12$, exact certificates, independent verifier (52,256 lines pass) | certified on instances; conjecture |
| **Hierarchical four-thirds** (C-087) | $\rho_H\le\frac43$; $=1+\frac1k$ (smallest odd bundle cut) on half-integral points | values in $\{1,\frac98,\frac87,\frac{20}{17},\frac65,\frac54,\frac43\}$; root-independent on 529/531 classes | conjecture |
| **Conjecture 3P** [Law 2 = SK-4, C-080/084] | $\rho_\infty\le\frac43$, equality iff a cut of three chains | 3,493 cores exact (75 reproduced by SKEPTIC); all 60 cubic cores $N\le10$; $n=11$: 2,000 of 4,973 | conjecture; its "$\le$" half **is** half-integral four-thirds in CV form (#6) |
| **Ladder law** [Law 1], **Necklace law** (C-086) | $\max\rho_\infty=\frac{4N-20}{3N-14}$ on $C+2M$; $1+\frac1{3+2/(r-2)}$ at an $r$-necklace | $N\le14$ exhaustive; $r=3,4$ | conjecture (fitted) |
| **FKS (i)** / rigid cores are matching cores | CNP holds at every core with $\rho_\infty=\frac43$ | 136/136 (INTUITIONIST) | believed |
| **Z0** [PB restated] | some law with tree marginals exactly $z^0$ has the joins | 654/654 float | conjecture |
| **NB($\pi$)** for a universal $\pi>0$ | tree law making every edge a cotree non-bridge w.p. $\ge\pi$ | pointwise only; ceiling $\frac49$ (Theorem T) | believed |
| **SK-3**, **SJ($\frac23$)**, **R$_n$**, **M⁺ with $h$ in the hypothesis**, **CL** | as recorded (C-077..C-082) | small exact checks; CL not run | conjectures |
| **Conjecture VK** [VISIONARY's "Conjecture K"; renamed, Theorem K is #12] | an emission-closed interface rule at some $\rho<\frac32$ | none at frustrated cycles | hoped |

## E. Lean table (section 8)

| file | main statements | what it does not say |
|---|---|---|
| `LemmaU.lean` | `isBridge_iff_forall_cycleSpace`, `lemmaU_edge`, `lemmaU_kept`, `lemmaU_hit` | that $F=E\setminus R$ is a tour |
| `ChainLaw.lean` | `chain_law`, `chain_law_card` | the state classification (hypotheses) |
| `Envelope.lean` | `marginal`, `sum_prob`, `even_inner`, `even_corner` | **marginal identity of Zhong's Lemma 6.2 only**; no vertices, connectivity, lower bound or dual |
| `Crossing.lean` | `crossing_exists_lp`, `two_mul_dual_le_lp` | **accounting lemma only**; $y\ge0$ on all charged cuts (parsimonious property on paper) |
| `Tours.lean` (new) | `even_cut`, `odd_cut_usage`, `odd_cut_bound`, `matchTour_deg`, `matchTour_isTour_iff`, `not_connected_iff_cut_in_matching`, `matchTour_marginal`, `theoremM` | existence of the $\frac13$-law (Edmonds + connectivity); `Connected` is the cut form |
| `TwoParity.lean` (new) | `ext_cut_ge`, `two_parity`, `min_join_le`, `path_plus_tour_le` | Edmonds–Johnson (hypothesis `EdmondsJohnsonAt` for $G^+$); converse; tree-polytope fact; tourhood of $T+J$; shortcutting |

## F. Open items before the write-up is written

1. Audits still missing: #2, #3 (paper proof and the Lean statements), #8, #20, #31, #33, the root-row lift of compactified R, `htr_verify.py`.
2. Still second-hand in the Scholar's table (T036): Boyd–Carr 2011, Benoit–Boyd 2008, the Traub–Vygen book; the write-up says so next to #13, #14, #2.
3. Decide with the council: is #12 stated separately or as the second sufficient condition of #11 (the SKEPTIC's proposal, T035)? My proposal: one theorem (M) with two corollaries (matching-cut-free cubic cores; (H3) square cores), Theorem K keeping its name for the Kotzig–Nash-Williams–Tutte proof.
