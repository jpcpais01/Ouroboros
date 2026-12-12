# SKEPTIC private notes · session 20261211-bees

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 idea round
Proposed A (comb defects as foam grain boundaries, Read-Shockley test), B (double-layer cap vs Maraldi; my naive script work/skeptic_T002_maraldi.py is WRONG, only prints 109.47), C (waggle run-count scaling), D (warning vs rehashing known bifurcations). Watch: don't trust my cap script; check Fejes Toth 1964 claim of ~0.35% saving.

## T012 audit of T011/T010 (line A)
Gradient OK (FD 1e-6), counter OK (no edge <4.6e-3), pairs adjacency never stored. Vernier count = seeded Burgers/Euler bookkeeping = Smith 2023 rate (alpha-1)/alpha; not a finding. Landscape glassy (disordered starts gamma 0.11-0.3 vs 0.049). Bee case should be D=0.34 (Smith), not 16:13 (D=0.51). Best remaining: free-cell-count seam vs layers energy crossover D*, tilted-seam Read-Shockley. Watch: coincidence r~1.64 vs Smith D=1.5 (unverified). Scripts work/skeptic_T011_audit.py, _restarts.py. Nothing added to verified.md.

## T017 audit of T015 (dance noise theorem)
Thm1 right but 1/d forced by log price (cost F(ln sigma) const marginal); run-averaging price gives p 0.85->0.25. Thm2 algebra OK, p in [.88,1] weak. Data: 10 bins not 11, knee chi2 19.3/8 dof p=.013; free power law 10.1 T^-0.27 chi2 10/8; data flat at short T where theory says 1/d. Slope robust to site/decoder FE (-.24/-.36). 12 decoders; run counts absent; A=5 deg s ~0.9 mm jitter at 1 cm/s => measurement alternative. Pareto fig non-diagnostic. Claimable: design principle + price-curvature reading + data slope. Script work/skeptic_T015_audit.py. Nothing added to verified.md/dead_ends (could add D: "knee fit beats power law" false). Watch: Craftsman fixing dof/free-power-law; Scholar novelty of price-curvature idea.

## T019/T020 audit of haplodiploid pedigree (Craftsman T019)
Sim correct (forward pass read). Cap-400 truncation bias small: exact vs cap 26.00 vs 26.12 (N=1e5,K=256), 26.25 (K=64); not rerun at 1e6 (expect +.1-.3). IAP K-sampled lower bound biased -0.9 (N=1e4,K=256) to -1.4 (N=3e3,K=64); big-N IAP slope depressed. rho/J thin-lineage = rigorous multitype GW decay; diploid 1.7698 ok. c2(r) flat 3.825-3.831 (not exactly). Excess: my heuristic T~[lnN+lnlnlnN]/lnphi (Poisson W tail e^{-x ln x}); data cannot discriminate (fits equal). Unsure whether Chang states O(1) -> Scholar to check. Label: conjecture w/ evidence. Todo next: u-recursion to huge N; exact IAP N<=3e4; run my audit at 1e6. Scripts work/skeptic_T019_audit.py, _theory.py, _turn.md. Nothing added to verified.md.
