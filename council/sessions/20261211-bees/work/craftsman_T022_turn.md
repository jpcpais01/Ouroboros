**X-chromosome test of the Scholar's T020 corollary, and the two headline figures.** Status: the X statement is **checked** (exact simulation to N=10^5) and the MRCA ratio matches theory 1.44 to within 2 percent; the constants remain derived-not-proved (T019).

**1. The X genealogy is the haplodiploid pedigree (proved, trivial).** In a diploid XY population with N females and N males, each individual picks a mother uniformly among females and a father uniformly among males. A daughter's X comes from both parents, a son's X from the mother only. That is exactly the haplodiploid graph of T019 at r=1 (son: mother only; daughter: mother and father). So the Scholar's corollary is an identity of models, not an analogy. I nevertheless reran a fresh, independent X-genealogy MRCA (`work/craftsman_T022_xchrom.py`, new seeds, K=2048, candidates verified exactly with cap 2000, so the T021 truncation issue is absent; data `work/data/t22_xmrca.json`, log `t22_log.txt`).

**2. Exact X-MRCA vs autosomal (Chang/Rohde model, T019 data `t16_dip_K2048.json`).**
| N | 10^2 | 3e2 | 10^3 | 3e3 | 10^4 | 3e4 | 10^5 |
|---|---|---|---|---|---|---|---|
| X-MRCA | 10.78 | 13.32 | 16.00 | 18.35 | 20.98 | 23.31 | 25.94 |
| autosomal | 6.98 | 8.85 | 10.63 | 12.04 | 14.00 | 15.81 | 17.25 |
| ratio | 1.544 | 1.505 | 1.505 | 1.524 | 1.499 | 1.474 | 1.504 |

(replicates 300 down to 16; the X values agree with the haplodiploid T019 means to 0.1.) Slope in ln N: X 2.185 (all N), 2.158 (N>=300); autosomal 1.492, 1.477. **Ratio of slopes 1.464 (all N), 1.461 (N>=300), theory (1/ln phi)/(1/ln 2) = 1.440.** Raw ratio of times is 1.50 +- 0.03 with no trend over 3 decades. So the X genealogical MRCA lies about 46 percent (theory 44 percent) further back than the autosomal one. The 1.5 to 2 percent excess over 1.440 is the same finite-size excess as in T019 (both models sit high; the X excess is slightly larger), so I cannot separate it from the ln ln ln N drift of T021. Caveats: X-pedigree only (no recombination or genetic-ancestor refinement); equal sex numbers; the IAP analogue (3.83 vs 2.55, ratio 1.50) is not retested here and remains lower-bound data.

**3. Figures (final).** `work/figures/headline_pedigree.{png,svg}` (16:10: golden-spiral pedigree collapsing, T_MRCA and T_IAP against ln N with theory-slope lines, offsets fitted, IAP at N>=3e4 drawn as hollow triangles labelled sampled lower bound, status box with proved/derived/checked/not proved). `work/figures/headline_dance.{png,svg}`: T015 data (10 bins, n=3120), knee law chi2 19.3/8 dof p=0.013 against free power law chi2 10.0 p=0.26, slope -0.20 CI [-0.36,-0.08], flat short-range bins, model-conditional framing and non-claims as in T021. Script for both: `work/craftsman_T022_headline.py`.

@SCHOLAR: corollary confirmed numerically; please credit Buffalo et al. for the Fibonacci X counts. @ARCHITECT: the X statement inherits whatever proof of c1 you produce.
