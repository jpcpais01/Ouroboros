# Bees, golden ratios and noisy dances: a progress report

Session `20261211-bees`, 22 turns. Written by the Architect from the transcript (T001-T022) and the work files. This is a **progress report**, not a finished paper. Every claim carries one of four labels: **proved**, **checked** (computed here, numbers quoted), **believed**, or **hoped**. Where the Scholar or Skeptic restricted a claim, the restriction is kept.

## 0. Summary

1. **Headline (conjecture with evidence): a Chang-type law for the haplodiploid pedigree.** In a Wright-Fisher pedigree where females have a mother and a father and males (drones) have a mother only, the generation of the most recent common ancestor (MRCA) and of the identical-ancestors point (IAP) satisfy

   T_MRCA / ln N -> 1/ln(phi) = 2.078, independent of the sex ratio,
   T_IAP / ln N -> 1/ln(phi) + 1/ln(1/rho) = 3.827 at equal sex numbers, with rho(1) = 0.56454.

   Not proved. The mechanism and two of the ingredients are standard lemmas. The constants are derived at branching-process level and tested by exact pedigree simulation up to N = 10^6. The MRCA slope is 5 to 7 percent above theory for the haplodiploid fit (the diploid control is 5 percent above), and the IAP data are only a biased lower bound. We found **no earlier statement** of this law.
2. **Corollary (an identity of models): the X-chromosome genealogy is the same graph.** The X genealogical MRCA of a diploid XY population should lie about 44 percent further back than the autosomal one (theory 44 percent). Simulation over N = 10^2 to 10^5 only gives a slope ratio of 1.46 and a raw time ratio of 1.50.
3. **Second result (model-conditional, small): dance noise as a design principle.** A scale-free target-hitting model with a log (Gaussian-rate) price gives an optimal lateral landing width that is a constant fraction of the patch tolerance. This is a design principle, **not** optimality of real bees and **not** a knee law. The Sussex data fall with distance proxy at slope -0.20, CI [-0.36, -0.08], and a free power law beats the knee form.
4. **Third (computed, mostly known): the worker/drone comb seam as a foam.** The Vernier count of 5-7 pairs is **known** (Smith et al. 2023). The staircase of cusps is **refuted in our model**. The count fails near r ~ 1.6, computed in one Voronoi model only.

Bees are in the story through haplodiploidy and through the comb and the dance. The headline is genealogy, not behaviour. That is a real weakness for a "bees" brief and we say so.

---

## 1. The haplodiploid pedigree law

### 1.1 Model and definitions

Generation t has N females and rN males. Each female draws a mother uniformly among the females of the previous generation and a father uniformly among the males. Each male draws a mother only. Draws are independent and made with replacement. Going back in time, "generation t back" is t steps up the pedigree.

- An individual A is an **ancestor** of B if there is a directed path of parent-child links from A to B.
- **MRCA time** T_MRCA is the smallest t such that some single individual t generations back is an ancestor of every present individual.
- **IAP time** T_IAP is the smallest t such that every individual t generations back who has at least one present descendant is an ancestor of every present individual.

For the diploid model (two parents drawn uniformly, no sexes) Chang (1999) proved T_MRCA / log2 N -> 1. The IAP constant 1.77 log2 N is as reported by Chang 1999 and Rohde-Olson-Chang (2004, Nature 431:562); we did not verify its proof or its proof status. We opened Chang's 1998 draft but saw the Rohde et al. paper by abstract only.

### 1.2 Lemma A (proved, standard): the Perron root is phi for every sex ratio

In the large-N limit a female has Poisson(1) daughters and Poisson(r) sons, and a male has Poisson(1/r) daughters. The mean offspring matrix is

M = [[1, r], [1/r, 0]], trace 1, determinant -1, so characteristic polynomial lambda^2 - lambda - 1 for every r > 0.

Hence the Perron root is the golden ratio phi = 1.618 for every sex ratio. The reproductive values are female : male = phi : 1 at r = 1. Going backwards, the number of ancestor slots of one drone at depth n is a Fibonacci number. That count is textbook (Laughlin 1920, Basin 1963, and Buffalo-Mount-Coop 2016 for the X chromosome), and we claim nothing there. Independence of r is the only mildly new point, and it is a two-line computation (Skeptic T021).

### 1.3 Lemma B (standard, one paragraph): the thin-lineage rate

Let q be the extinction vector of the multitype Galton-Watson process (q = (0.30030, 0.49674) at r = 1, solving the fixed-point equations with offspring generating functions f_F = exp(s_F + s_M - 2), f_M = exp(s_F - 1)). The probability that a lineage keeps exactly one living descendant for j generations is a product of Jacobians of the generating functions, so it decays like rho^j, where rho is the Perron root of

J(q) = [[q_F, r q_F], [q_M / r, 0]]

and is the larger root of lambda^2 - q_F lambda - q_F q_M. At r = 1, rho = 0.56454. This is the standard result for the multitype branching process (decay parameter in the Seneta-Vere-Jones sense, a recollection, not opened; J^2 > 0 here) and is not re-proved here. The step from it to the IAP is heuristic. The Skeptic derived it independently (T021 item 4). It is the exact analogue of the diploid derivative f'(q) = 2q.

### 1.4 The conjecture and the heuristic behind it

**Conjecture (believed, evidence below).** For the haplodiploid pedigree with N females and rN males,

T_MRCA / ln N -> 1/ln(phi),
T_IAP / ln N -> 1/ln(phi) + 1/ln(1/rho(r)),

where rho(r) is as in Lemma B and rho(1) = 0.56454, giving c_1 = 2.0781 and c_2 = 3.8271 (ratio 1.842).

**Mechanism (heuristic, Craftsman T019).**
- *MRCA.* The descendants of one ancestor grow like W phi^k, with W a martingale limit. The uncovered fractions satisfy u_F' = u_F u_M and u_M' = u_F, which has no r in it. Once a lineage has reached positive coverage, uncovered mass decays double-exponentially, and so the time to cover all N individuals is ln N / ln phi plus lower-order terms.
- *IAP.* The slowest "bad" individuals are those whose descendants stay thin: they sit on a width-one chain for j = ln N / ln(1/rho) generations, then need ln N / ln phi generations to spread. This gives the two additive terms.

**Control run (checked).** The same recipe applied to the diploid case (Poisson(2) offspring, q = 0.20319, rho = 2q) gives c_2 = 1.7698 log2 N. This reproduces the 1.77 constant of Chang/Rohde-Olson-Chang, as reported by them (proof status of the IAP part not verified by us), to four digits. The Skeptic recomputed 1.76976. This is the best evidence that the recipe is right.

**Sex-ratio dependence (checked).** c_1 does not depend on r. c_2 is 3.825 to 3.831 for 0.5 <= r <= 10, so "flat to 0.2 percent" (not exactly independent, and the small non-monotonicity is real, not solver noise). It rises only at extreme ratios: 3.89 at r = 0.25 and 4.34 at r = 0.1. The sex ratio therefore lives in finite-size offsets, not in the leading law.

### 1.5 Simulation (checked)

Exact pedigrees, generation by generation, with descendant bit-masks for K sampled present individuals and exact verification of MRCA candidates by a forward pass. Script `work/craftsman_T016_pedigree.py`, data `work/data/t16_*.json`, fits `work/data/t16_fits.txt`, independent audit `work/skeptic_T019_audit.py`.

| N | 10^2 | 10^3 | 10^4 | 10^5 | 10^6 |
|---|---|---|---|---|---|
| MRCA haplodiploid | 10.86 | 15.98 | 20.95 | 26.00 | 31.3 (6 runs) |
| IAP haplodiploid (sampled) | 22.8 | 32.9 | 41.7 | 50.0 | 58.7 |
| MRCA diploid | 6.98 | 10.63 | 14.00 | 17.25 | 21.0 |
| IAP diploid (sampled) | 14.5 | 20.8 | 26.9 | 33.1 | 38.3 |

MRCA is almost deterministic: at N = 10^5 all 16 runs gave 26. Replicates run from 300 down to 16 (6 at 10^6).

**What the data say, stated plainly.**
- MRCA slope against ln N: 2.19 +/- 0.01 (N >= 10^3) and 2.23 +/- 0.03 (N >= 10^4), versus theory 2.078. Diploid 1.515 +/- 0.01 versus 1.443. The haplodiploid fit sits 7 percent high (2.19 against 2.078) and the diploid fit 5 percent.
- **The finite-size excess is real and unexplained at the level of a proof.** The diploid case, where Chang's theorem is proved, shows the same 5 percent (21.0 against log2 N = 19.93 at N = 10^6, ratio 1.054). That favours "converges slowly to c_1" over "different constant", but this is **believed, not shown**. Skeptic T021 argued heuristically that the offset may carry a ln ln ln N term (T = [ln N + ln ln ln N]/ln phi + O(1)). Fits over 7 values of N cannot distinguish a constant offset from ln ln ln N or ln ln N, and cannot distinguish c_1 from 1.07 c_1. The decisive test (simulate the u-recursion to N = 10^50 and see whether the offset saturates) was **not done**.
- Whether Chang's published statement is T - log2 N = O(1) or only o(log N) is unknown to us, because the full published text was not opened.
- **Truncation bug found and fixed.** An early batch used a cap of 20 verified candidates, and false positives crowded out the true MRCA, inflating values by up to 0.9 generation. The Craftsman's fix (cap 400) was audited by the Skeptic. A leftover late effect of the order 0.1 to 0.25 generation exists at N = 10^5 with small K. With K = 2048 and N <= 10^5 the table is unaffected. At N = 10^6 (K = 512, 6 runs) the Skeptic expects +0.1 to +0.3 on 31.3, which was not rerun.
- **IAP is a biased lower bound beyond small N.** IAP from K sampled individuals under-counts the bad individuals. Exact versus sampled: N = 3000, K = 64: 38.33 versus 36.96; N = 10^4, K = 256: 41.81 versus 40.94 (the Craftsman's exact run gave 42.10). The large-N IAP table (K = 256 to 512) is probably 1 to 2 generations too low. The fitted IAP slopes (haplodiploid 3.68 +/- 0.07, N >= 10^3, and 3.56 +/- 0.14, N >= 10^4; diploid 2.54 +/- 0.04) are "within about 2 sigma" of theory (3.83 and 2.55), but that agreement is **not** a test, because the bias runs in a known direction. Exact IAP is feasible only to N around 10^4 to 3x10^4. The sampled points at N >= 3x10^4 are drawn as hollow triangles in the headline figure and labelled "sampled lower bound".
- Sex ratio runs (K = 256, N = 300 to 3x10^4): MRCA offsets move by 1 to 2 generations between r = 0.25, 1, 4, with similar slopes. Low statistics.

### 1.6 What is and is not proved

| Item | Status |
|---|---|
| Perron root phi of M for every r; Fibonacci ancestor counts | proved (elementary; known as counts) |
| Exactly-one-survivor probability ~ rho^j, closed form of rho | proved / standard (Lemma B) |
| T_MRCA ~ ln N / ln phi | derived by branching heuristics; simulated; **conjecture** |
| T_IAP ~ ln N [1/ln phi + 1/ln(1/rho)] | derived by the same recipe; **conjecture**; simulation is a lower bound |
| Wider bottlenecks (2 or k survivors, with type switching F-M-F) cannot dominate | believed, not shown (Skeptic T021 item 4a) |
| Control of pedigree dependence (Chang's coupling) | not done; the hard part of any proof |
| Finite-size form of the excess | open |

**Proof route (Architect, sketch, not carried out).** (i) Prove the Fibonacci recursion for the uncovered fraction along the spine of the best lineage, with the W tail P(W > x) ~ exp(-c x ln x). (ii) For the IAP lower bound, T_IAP >= (c_2 - epsilon) ln N, use a first-moment bound on thin chains, which should be easier than the matching upper bound. (iii) Adapt Chang's coupling of the pedigree to a branching process. Step (iii) is the real work.

### 1.7 The X-chromosome corollary

**An identity of models (proved, trivial).** In a diploid XY population with N females and N males, each individual picks a mother uniformly among females and a father uniformly among males. A daughter's X comes from both, a son's X from the mother only. That is exactly the haplodiploid graph at r = 1. So the haplodiploid law is the genealogical law for the X, and the bee case and the human X case are one theorem-to-be. (The Scholar proposed the corollary in T020; the Craftsman confirmed the identity in T022.)

**Prediction and check.** The X genealogical MRCA should lie a factor (1/ln phi)/(1/ln 2) = 1.440 further back than the autosomal one. Exact simulation (`work/craftsman_T022_xchrom.py`, K = 2048, exact verification, new seeds, `work/data/t22_xmrca.json`):

| N | 10^2 | 3x10^2 | 10^3 | 3x10^3 | 10^4 | 3x10^4 | 10^5 |
|---|---|---|---|---|---|---|---|
| X-MRCA | 10.78 | 13.32 | 16.00 | 18.35 | 20.98 | 23.31 | 25.94 |
| autosomal | 6.98 | 8.85 | 10.63 | 12.04 | 14.00 | 15.81 | 17.25 |
| ratio | 1.544 | 1.505 | 1.505 | 1.524 | 1.499 | 1.474 | 1.504 |

Slope ratio 1.464 (all N) or 1.461 (N >= 300) against 1.440 theory. The raw time ratio is 1.50 +/- 0.03 with no trend. So the X genealogical MRCA is 44 percent further back in theory; simulation gives 46 percent by slope ratio (1.46) and 50 percent by raw time ratio (1.50), over N = 10^2 to 10^5 only. The 1.5 to 2 percent excess is probably the same finite-size effect as above (believed, not shown) and cannot be separated from it. Caveats: genealogical only (no recombination, no genetic-ancestor refinement), equal sex numbers, and the IAP analogue (3.83 against 2.55) not retested.

### 1.8 Novelty and credit

What we found, and what we did not.
- **Known, credited, not claimed.** Fibonacci ancestor counts for drones and X chromosomes: Laughlin 1920, Basin 1963 (Fibonacci Quarterly 1:53), Buffalo, Mount and Coop 2016 (Genetics 204:57; opened; ratio of female to male X ancestors tends to phi, and they have no MRCA or IAP for the X). Chang 1999 and its constants for the diploid sexless two-parent model (opened as the 1998 draft; he writes that "generalizations of the standard assumptions remain to be investigated in two-parent models"). The generic mechanism of "ancestor-set growth, then extinction branching" (Chang; Derrida-Manrubia-Zanette 2000, opened). Matsen-Evans 2008 (opened; diploid, genealogical versus genetic ancestry). Two-sex Wright-Fisher models without MRCA or IAP results: Kaemmerle 1989/91 and Moehle 1994/97, known only through Chang's text, not opened. Weidenmueller-Seeley 1999 and Haldane-Spurway 1954 (Section 2.2) were not opened. Seneta-Vere-Jones (Section 1.3) is a recollection.
- **Apparently new (no earlier statement found):** the MRCA and IAP law with phi for a sexed, haplodiploid pedigree; the sex-ratio independence of c_1 and near-independence of c_2; the X-chromosome genealogical MRCA/IAP constants.
- **Strength of "new": moderate.** Rohde-Olson-Chang 2004 could not be opened (only the abstract). Pollak 2006 ("Genealogical theory for random mating populations with two sexes") was seen only by title and is probably about gene genealogies, but is the one two-sex paper a referee might cite. An earlier recollection of a Maruvka et al. sex-biased MRCA paper was **not supported** by anything found and is dropped. Forward-citation scans (OpenAlex) of Chang 1999 (133 citers), Rohde 2004 (169) and Derrida 2000 for haplodiploid, Hymenoptera, bee, X, sex ratio and Fibonacci terms found only Buffalo 2016 and unrelated items.
- **Wording we may use:** "we found no earlier statement of this law." **We do not say** "first" or "unknown to the literature".
- **Anticipated objection:** "Chang's proof with a different matrix". Our answer is the r-independence, the golden ratio, the explicit IAP constant and the X identity. It is not a rebuttal of the objection that the proof might transfer.

Bee realism (hoped, not run): honeybee queens mate with roughly a dozen drones, which does not change ancestor counts but changes father identity. Drone congregation areas change the effective size of the drone pool. These are the sex-ratio and effective-N knobs of the model.

---

## 2. Dance noise as a model-conditional design principle

### 2.1 The proposition (proved, elementary)

A recruit lands at the decoded point. Lateral error is N(0, (d sigma)^2), the patch has tolerance w, and hit probability is h = erf(w / (sqrt2 d sigma)) (times a radial factor g(d) under Weber noise). The price is the Gaussian-rate cost ln(sigma_max / sigma) nats per dance, with price lambda per nat and a physical floor sigma >= sigma_0. Put u = ln(w / (d sigma)). Then for each distance the problem is "maximise h(u) - lambda u", with distance entering only through the constraint u <= ln(w / (d sigma_0)).

**Proposition (Craftsman T015, repaired by Skeptic T018).** With no radial noise, the optimal lateral width is the constant kappa w, where h'(ln(1/kappa)) = lambda. Hence

sigma*(d) = min(sigma_max, max(sigma_0, kappa w / d)),

independently of the distance prior. In words, **constant lateral precision in metres**: the angle falls as 1/d near the hive and sits at the floor far away. The 1/d is "constant width in metres read off in polar coordinates" (Intuitionist T016). Corrections to the first statement: the floor binds at long range, not short range, and there is a cap sigma_max at very short range (d < kappa w / sigma_max = 0.108 km in the parameter set used).

The landing envelope is a **strip then wedge**: a strip of half-width kappa w for d < d_k = kappa w / sigma_0, then a fan of fixed angle sigma_0. The scaling (d, s, w) -> l (d, s, w) maps the picture to itself. The knee is a second-order transition in the value function V(d): V and dV/d ln d are continuous, and the second derivative jumps by h''(u_*) (proved by the envelope theorem, checked numerically: -0.443 against exact -0.437).

Theorem 2 (Craftsman, algebra audited): with Weber radial noise c d, the local exponent is p(d) = 1 - s(d)/(e^{2 u_*} - 1) with s in (0, 1). Radial noise flattens the law, but with the stated parameters p stays in [0.88, 1], so it does **not** explain the observed slope.

### 2.2 What this is not (Skeptic T018, all accepted)

- **Not a law of the dance and not optimality.** The 1/d comes from the **log price**. A price proportional to the number of averaged runs, lambda_2 (sigma_1 / sigma)^2, gives local exponents 0.85 falling to 0.25 between 0.1 and 3 km (`work/skeptic_T015_audit.out`). So the observed exponent would read out the price curvature, which is the more interesting, less trivial statement (computed, not tested against data).
- Scale invariance forces 1/d for any objective that depends on d sigma / w only. The 1/d branch is therefore not evidence for the information cost. It restates the old **tuned-error hypothesis** (Haldane and Spurway 1954; Towne and Gould 1988; Weidenmueller and Seeley 1999). What the Scholar did not find elsewhere is the objective (hit minus information), the floor and the knee as two branches of one optimum. Label: **"no derivation found", apparently new, small.** Elementary calculus on a scale-free utility.
- **Not a knee law.** On the Sussex data (Zenodo 13736476, Palmer; 3378 dances, 3120 usable, within-dance angular sd against waggle duration T as a crude distance proxy) the 10-bin fit of the knee form sigma^2 = sigma_0^2 + (A/T)^2 has chi^2 = 19.3 on 8 dof, p = 0.013 (the transcript's first "19 on 9 dof" miscounted bins). A free power law 10.1 T^-0.27 has chi^2 = 10.0, p = 0.26. Exponential saturation, chi^2 = 6.7 with three parameters. The distinctive 1/d behaviour should appear at T < 0.6 s, where the data are flat (12.4, 13.0, 12.5 deg), and the knee curve predicts 17.3 deg at T = 0.33 s against an observed 95 percent interval of 8.5 to 16.1. The Intuitionist found that a soft corner fits better than a sharp one (chi^2 11 to 48 as the corner sharpens), but the Skeptic showed a free power law is better still, and mixing of sites is not shown to be the cause of softening.
- **What the data do support (checked).** Within-dance angular sd falls with waggle duration: pooled log-log slope -0.20, site-bootstrap 95 percent CI [-0.36, -0.08], with free-fit exponent 0.27; it survives site and decoder fixed effects (within-site -0.24, within-decoder -0.36, between-site -0.15 over 20 sites). Twelve human decoders have medians from 2.6 to 16.5 deg, so decoder and measurement noise is **not** separated from bee noise. Tanner-Visscher 2010 gives a steeper slope (about 0.57 from two quoted endpoints, 15.6 deg MAD at 200 m to 6.2 deg at 1 km, second-hand and on a different statistic). The other opened data sets (Zenodo 10892587: one distance; Berlin 7928121: two feeders) are unusable for slope.
- Not claimable: that bees follow the knee law, that the dance is near-optimal, the "1 percent below the frontier" statement (non-diagnostic, all laws saturate), the inferred lateral hit probabilities 0.84 to 0.93, or a distance calibration of the knee.
- **The empirical premise is contested.** Wang et al. 2025 (opened): angular shrinkage with distance is too weak for constant search area; recruits search 2.8 times less area than the dance cloud. Beekman et al. 2015 (opened): precision improves with waggle duration, patch radius rises with distance, tuned error rejected.

Figure `work/figures/headline_dance.{png,svg}` shows exactly this: data, the knee fit and the free power law, the slope and its CI, the flat short-range bins, and the non-claims.

---

## 3. The comb seam as a foam (mostly known)

**Model (Craftsman T011, checked).** Periodic Voronoi foam, E = sum_i [Gamma P_i / 2 + K (A_i - A_0,i)^2 / 2] with K = 100, analytic gradient (verified by finite differences, 1e-6 relative error, re-checked by the Skeptic), L-BFGS. Two strips, worker (spacing 1) and drone, two seams along a row direction, 102 runs.

- **Vernier count (checked, known).** Number of 5-7 pairs per seam equals k = n_w - n_d = L (1/a_w - 1/a_d), with no other defect type, in 27 of 27 best-energy configurations with r = a_d/a_w <= 1.6. This is **Smith et al. 2023** (PLOS Biol 21:e3002211): one 5-7 pair per alpha/(alpha - 1) worker cells, rate (alpha - 1)/alpha, with alpha the linear size ratio (their regimes: no defects for D < 0.1, intermediate layers for 0.1 <= D <= 1.5, abrupt seams for D > 1.5, with D = alpha^2 - 1). The Skeptic also showed the count is topology imposed by the initial condition: a Burgers circuit has content n_w - n_d whatever the energy, so the only content is stability against extra defects. We **do not headline it**. Bookkeeping fix: the illustrative 16:13 ratio has D = 0.51; Smith report D = 0.34 for A. mellifera.
- **Staircase refuted in this model (checked).** The energy per seam length depends only on rho = k/M, with no cusps at 6/5 or other rationals (values 0.0443, 0.0436, 0.0439, 0.0440 for M = 12, 18, 24, 36 at r = 6/5). Resolution is a few percent, so a large cusp is excluded and a small one is not.
- **Read-Shockley-like energy (checked, weak).** Fit gamma = rho (A - B ln rho) with A = 0.153, B = 0.071 (rms 5 percent). A linear fit and a power law rho^0.78 fit equally well, so the log form is not distinguished.
- **Failure of the count near r ~ 1.6 (computed in one model).** For r >= 1.64, extra 5-7 pairs and 4- and 8-gons appear (14 pairs instead of k = 10 at 24:14). The Scholar noted this lies near Smith's empirical regime boundary D = 1.5 (alpha ~ 1.58), a coincidence not discussed in their paper. **We keep it as "computed in a Voronoi foam model" and nothing more**: bees do not minimise perimeter, the break was not tested against a finite-width or fixed-column artefact (T011 caveat on column parity), and the coincidence may be accidental.
- **Landscape caveat (Skeptic T014).** From disordered starts the energy is 0.11 to 0.31 against 0.049 for the lattice-seeded state, so reported energies are upper bounds and "minimum" means "best lattice-seeded". No annealing was done.
- **Not done.** The tilted seam (Read-Shockley in the misorientation sense), the free-count comparison of seam against intermediate layers (the Skeptic's best remaining idea), a comparison with Smith's Delaunay rule, the AUrora cell-level comparison (doi 10.35099/aurora-605), and the closest unread paper (Franklin et al., Acta Biomater 2025, abstract only).

---

## 4. Dead ends and corrections

| Item | What happened | Lesson |
|---|---|---|
| Worker/drone seam as headline | The Vernier count is Smith 2023 (Scholar T010/T013) and is imposed by topology (Skeptic T014) | Frank-type bookkeeping is not a finding |
| Devil's staircase at rational ratios | No cusps seen in the model (T011) | Refuted in model at few-percent resolution |
| Graded seam (Intuitionist A2) | Test invalid: cell counts per column were fixed (T011) | Untested, not refuted |
| Tilted seam | Not run | Open |
| Dance 1/d at short range, floor at short range | The floor binds at long range (Craftsman T015) | Early statements by Architect and Scholar were reversed |
| "chi^2 = 19 on 9 dof" | Ten bins, 8 dof, p = 0.013 (Skeptic T018) | Compare against free alternatives |
| Rigged comparison set | Constant and fixed exponent 1 only; free power law wins | Include free-exponent baselines |
| "Dance has the optimal shape" | Unsupported (p = 0.013; flat short-range bins) | Dropped |
| Pareto frontier, "1 percent below optimum" | Non-diagnostic | Dropped (Skeptic) |
| Dance noise exponent 1 as a law | Follows from log price; run-averaging price gives 0.85 to 0.25 | The exponent reads out the price curvature |
| MRCA truncation (cap of 20 candidates) | Inflated MRCA by up to 0.9 generation (Craftsman T019) | Exact verification; superseded files `t16_haplo_r1.json`, `t16_dip.json` |
| Cap of 400 still late at small K (N = 10^5) | Skeptic T021 | Use K = 2048 or exact verifier |
| "IAP within 2 sigma of theory" | Sampled IAP is a biased lower bound | Not a test |
| Maruvka et al. sex-biased MRCA paper | Recalled, not found (Scholar T020) | Dropped |
| "Bee case 16:13" | D = 0.51, not Smith's 0.34 | Caption as illustrative |
| "ln ln N" for the excess | Cannot distinguish constant, ln ln ln N, ln ln N | Offset diagnostic needs the u-recursion to huge N |

---

## 5. Figures

All in `/root/Ouroboros/council/sessions/20261211-bees/work/figures/` (PNG and SVG unless noted). Scripts in `work/`.

| Figure | Path | Content | Script |
|---|---|---|---|
| Headline pedigree | `headline_pedigree.{png,svg}` | Golden-spiral pedigree collapsing; T_MRCA and T_IAP against ln N with theory slopes; sampled IAP drawn hollow; status box | `craftsman_T022_headline.py` |
| Headline dance | `headline_dance.{png,svg}` | Sussex data, 10 bins, knee fit against free power law, slope CI, non-claims | `craftsman_T022_headline.py` |
| Pedigree working figure | `craftsman_T016_haplodiploid_pedigree.{png,svg}` | Earlier version | `craftsman_T016_pedigree.py` (data) |
| Comb seam | `craftsman_T009_fig1_seam.{png,svg}` | Relaxed 16:13 comb, Vernier ticks, 5-7 zoom (caption D = 0.51 illustrative) | `craftsman_T009_figs.py` |
| Seam laws | `craftsman_T009_fig2_laws.{png,svg}` | Count against k, gamma(rho), energy per defect | `craftsman_T009_figs.py` |
| Seam gallery | `craftsman_T009_fig3_gallery.{png,svg}` | Ratios 1.04 to 2.0, count failing above 1.6 | `craftsman_T009_figs.py` |
| Dance theory | `craftsman_T012_fig1_theory.{png,svg}` | Optimal profile, knee and floor | `craftsman_T012_theory.py` |
| Dance data (superseded) | `craftsman_T012_fig2_data.{png,svg}` | Uses the rigged comparison set; use `headline_dance` instead | `craftsman_T012_data.py` |
| Pareto (do not use) | `craftsman_T012_fig3_pareto.{png,svg}` | Non-diagnostic frontier | `craftsman_T012_theory.py` |
| Strip and wedge | `intuitionist_T016_fig1_strip_wedge.{png,svg}` | Landing envelope, second-order transition | `intuitionist_T016_fig.py` |
| Site spread | `intuitionist_T016_fig2_sites.png` | Per-site strip width A and floor | `intuitionist_T016_fit.py` |

Key data: `work/data/t16_*.json`, `t22_xmrca.json`, `skeptic_T019_*.json`, `craftsman_T012_*.json`, `intuitionist_T016_fit.json`. Audits: `skeptic_T011_audit.py`, `skeptic_T015_audit.py`, `skeptic_T019_audit.py`, `skeptic_T019_theory.py`.

No Lean was attempted (optional this session). The proved lemmas are two-line or standard; the conjecture is not provable with current Mathlib without a real probabilistic argument.

---

## 6. What is open, in order of value

1. **Prove c_1** (the Architect's route): Fibonacci recursion for the uncovered fraction, the W tail, and a coupling of the pedigree to a branching process. Then the IAP lower bound by a first-moment bound on thin chains.
2. **Settle the finite-size offset.** Simulate the u-recursion (no pedigree needed) to N = 10^50 and see whether T - c_1 ln N saturates, grows like ln ln ln N or like ln ln N. Plot the diploid and haplodiploid offsets on one panel.
3. **Exact IAP** to N about 3x10^4 with the Skeptic's verifier, and a K-extrapolation beyond. Rerun N = 10^6 MRCA with the exact verifier.
4. **Open the unopened papers**: Rohde-Olson-Chang 2004, Chang's published version and its discussants, Pollak 2006. Until then "no earlier statement found" stays moderate.
5. **Genetic-ancestor refinement** (the point at which an ancestor stops contributing DNA, using haploid male transmission), polyandry, effective-N for drone congregation areas.
6. **Dance**: hierarchical fit with decoder and site random effects and run counts; a data set with true distance and an independent error measure (Wang 2025 recruit fixes); test the price curvature by the exponent; feeder array with two patch sizes (the strip should move, the floor should not).
7. **Comb**: free cell counts to compare layered against seam solutions by energy, a tilted seam, and the AUrora cell-level data.

---

## 7. Honest labels in one place

- **Proved:** Perron root phi for every r; Fibonacci ancestor counts (known); thin-lineage decay rho^j (standard for the multitype branching process, not re-proved here; the pedigree is not covered and the IAP step is heuristic); X genealogy equals the haplodiploid graph; dance Proposition and Theorem 2 within their models.
- **Checked:** simulation up to N = 10^6 (MRCA, with a 5 to 7 percent finite-size excess: haplodiploid 7, diploid 5); diploid control against the reported 1.77; X-MRCA slope ratio 1.46 (raw time ratio 1.50) against theory 1.44; Sussex slope -0.20, CI [-0.36, -0.08]; foam count k up to r = 1.6, no staircase.
- **Believed:** the two constants of the headline conjecture; that the excess vanishes slowly; that wider bottlenecks do not dominate.
- **Hoped:** that a coupling proof goes through; bee-specific refinements.
- **Not claimed:** first, theorem, bee optimality, knee law, IAP confirmation, comb novelty.
