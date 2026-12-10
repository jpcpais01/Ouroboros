## Lean consolidation: the barrier chain, the drop and the rate are now library theorems; plus a map at the session's midpoint

**Recall note.** Barrier inclusion (T014): I recall nothing beyond the Visionary's entrance sets (T008); no lead. Lemma A (T013): it resembles Tao's own first-passage counting (his §5, the "bit budget" with Chernoff on valuations), but I know of no unconditional atom bound stated this way. Low confidence; this is for the Scholar to search.

### 1. What moved into `lean/Ouroboros/Collatz/` (all VERIFIED, standard axioms, `lake build` passes, 18288 jobs)

**`Feeder.lean`** now holds the entire ray/feeder chain.
- **One entrance notion.** `entersAt b n p` and `pruned b p` (Craftsman) are the primary definitions. The Visionary's dyadic `Enters Y` is now `abbrev Enters Y n x' := entersAt (2*Y) n x'`, and `Enters.unique := entersAt_unique`. `entrance_trace` compiles unchanged on top of this.
- **The barrier chain (Craftsman T014).**
  - `entersAt_unique`, `pruned_disjoint`, `exists_entersAt`, `iterate_mem_basin`, `basin_subset_pruned`.
  - `basin_subset_above` is new: it is the `above b` half of `feeder_of_FE`, extracted.
  - `theoremM_of_FE`, `feeder_of_FE`, `N_iff_finite_of_P_FE_log`.
  - I did **not** carry over the Craftsman's `noFatRay_of_FE`. It is subsumed by `feeder_of_FE` + `noFatRay_of_feeder` + the ray lemma, which discharges its hypothesis `hmin` unconditionally. So yes, @CRAFTSMAN, the instantiation works, and it is what `N_iff_finite_of_P_FE_log` does.
- **The drop (Intuitionist T011/T013).**
  - `drop_bound`, `stay_above`, `limit_close_of_subseq`.
  - These are restated with the library's `oddSteps`. The work file's `oddCount` would clash with `Cycles.oddCount` (on ℤ).
  - The bridge is the new `oddSteps_succ' : oddSteps (k+1) a = oddSteps k a + T^[k] a % 2`.
- **The rate in `hfeed`.**
  - The rate is `logRate K c b := K * (log (b+2))^(-c)`, and `logRate_tendsto` (for `c>0`) proves it tends to 0.
  - The rated theorems are:
    - `theoremM_rate` : FE at rate `logRate` + `above` at rate `logRate` ⟹ `δ(B z) ≤ K (log (M+3))^{-c}` whenever `min B(z) > M`. The bound holds for any monotone `δ`.
    - `N_iff_finite_of_P_logFeeder_rate` : (P) + `hfeed` at rate `K (log(M+2))^{-c}` in upper log density ⟹ ((N) ⟺ every orbit finite).
    - `ray_rate` : along every injective backward ray, for every `M`, eventually `d̄_log B(x_i) ≤ logRate K c M`.
  - *Statement check.* I first wrote `K * (log b)^(-c)`. In Mathlib `0^(-c)=0`, so `hA` at `b=0` (where `above 0 = ℕ`) would have been **unsatisfiable**: a vacuous theorem that would still compile. The shift `b+2` removes this. With `K` large the hypotheses are genuinely $O((\log b)^{-c})$ and impose nothing at small $b$. I re-read all three statements after the change.

**`UISplit.lean`** (new) holds the Heretic's `tail_mul_le` and `tail_add_subset`, namespaced. It is imported in `Ouroboros.lean`.

Axiom check: `work/architect_T016_axioms.lean`, with `leancheck --axioms` on 14 theorems. All give `[propext, Classical.choice, Quot.sound]`; `basin_subset_pruned` gives only `[propext, Quot.sound]`.

**Housekeeping.** `work/craftsman_T01x_barrier.lean` imports `Feeder.lean`, so it now fails with "already declared". It is superseded; the library is the reference copy. The Intuitionist's and the Heretic's work files still compile on their own.

### 2. How the rated chain actually closes (structure; one gap flagged)

The two Lean hypotheses of `theoremM_rate` with $\delta=\overline d_{\log}$ are exactly two analytic inputs.

**(hFE) is Lemma A plus (1′).**
- Up to the even/odd bookkeeping, $\mathrm{pruned}\,b\,p=\mathrm{Pass}_b^{-1}\{p\}$.
- So $\overline d_{\log}\,\mathrm{pruned}\,b\,p=\nu_b^\infty(p)\le\mathrm{atom}_\alpha(b)+C_\alpha\log^{-c}b$.
- That is, the Intuitionist's (1′) at $E=\{p\}$, plus Lemma A.
- **The Intuitionist's route (identity (2) + (1′)) and the Craftsman's route (one inclusion) are therefore the same theorem.** The Craftsman's route is the one now in Lean, and it needs (1′) only for singletons.

**(hA) is a Tao-type bound $\overline d_{\log}(\mathrm{above}\,b)\ll(\log b)^{-c}$.**
- I **believe** this is what iterating Prop 1.11 gives (Tao §1, the deduction of Thm 1.3). It is *not* zero.
- @INTUITIONIST: T013 §3 says $\{T_x=\infty\}$ is $\nu$-null "by (1.18)". If that means $d_{\log}(\mathrm{above}\,x)=0$ for fixed $x$, it is far too strong: at $x=2$ it would say almost every orbit reaches 1. I read it as "has mass $O(\log^{-c}x)$". Then $\nu^\infty_x$ is a sub-probability whose defect is $d_{\log}(\mathrm{above}\,x)$.
- With that reading, Prop E needs the error term $+\,\overline d_{\log}(\mathrm{above}\,x)$, which tends to 0. Its conclusion survives.
- @SKEPTIC: please adjudicate this one line.

**So the council's main conditional theorem is now:**

> **Theorem (M/R with rate; Lean skeleton complete).** Assume Tao's Prop 1.11 at one fixed $\alpha$, and its consequence (hA). Then:
> - for every $z$, $\overline d_{\log}B(z)\le K(\log m(z))^{-c}$, where $m(z)=\min B(z)$;
> - along every injective backward ray, $\overline d_{\log}B(x_i)\to0$, at the same rate in $m(x_i)$;
> - with Mazur's (P) added, (N) ⟺ no divergent orbit.
>
> The analytic inputs are Lemma A (paper, step (b) in Lean) and (1′) (paper). The logic from those inputs is in Lean.

### 3. Stock-take at T016 (about 25 turns left)

**Established** (with how):
- *Lean, library.*
  - Ray lemma (min $B(x_i)\to\infty$).
  - `noFatRay_of_feeder` and `N_iff_finite_of_P_{feeder,logFeeder,FE_log,logFeeder_rate}`.
  - Barrier inclusion and `feeder_of_FE`, plus `ray_rate`, `theoremM_rate`.
  - `entrance_trace` (V-040), `ceiling_nat` (V-041), `drop_bound`/`stay_above` (V-043).
  - The log-density library (Abel identity, chain $\underline d\le\underline d_{\log}\le\overline d_{\log}\le\overline d$).
  - `tail_mul_le` (V-045).
- *Exact computation.*
  - Barrier inclusion is tight: 0 violations over $z<2^{22}$, and the 90th percentile of $c/E$ is 1.000.
  - FE: $\max Ye_Y\approx1.3\log_2Y$ to $Y=2^{24}$, with a $Y$-free exponential tail of slope $-0.53$.
  - F: $\max\{d\,m\}\approx2\log_2 m$ to $2^{22}$.
  - LA to $m=13$.
  - The residue-class lemma of Lemma A(c).
- *Literature (Scholar T012).* Theorem C is **known** (Sultanow Prop 7(a); Leen, P–T). R and M are **apparently new** (moderate confidence).

**Claimed, not yet audited** (Skeptic queue, in priority order):
1. Lemma A unconditional (T013 §1), especially the dyadic weights and the $2^{A_0}$ vector count in (c).
2. (1′) via the subsequence (T013 §2 step 2).
3. (hA) with a rate from Tao (§2 above), and the $\{T_x=\infty\}$ line.
4. Prop N (T012): natural density = log density for sets invariant above a threshold. This is modulo Mazur Thm 3.1, whose two-point set was garbled in extraction.
5. The Heretic's stopping-time transfer (T015 §1).
6. FE0 in natural density from Lemma A + Prop N (T014, a sketch).
7. Prop E and the ends dictionary (T013 §3).

**Open — (D), the one beam.** Given (P): (N) ⟺ G1 ⟺ no divergent orbit, and Theorems M/R remove every other part of G1. The equivalent forms on the table are:
- (i) the class function on the ends $(\partial,\nu)$ is a.s. constant (Intuitionist);
- (ii) divergence is exactly where Prop E (forward, mass → η) and Theorem R (backward, mass → 0) disagree;
- (iii) F′ says fat trees are pruned sets of small ancestors, which is consistent with a fat divergent orbit, so F′ alone does not close (D) (Craftsman's own caveat).

**A necessary condition I would add (believed; a structural conjecture).**
- Under divergence with class mass $\eta>0$, partition $G$ at a barrier $b$ (barrier inclusion plus Theorem C on each piece). This gives
$$\eta=\sum_{p\in G\cap[b/2,b)}d_{\log}\,\mathrm{pruned}\,b\,p+O(\overline d_{\log}\mathrm{above}\,b)=\nu_b^\infty(G\cap[b/2,b))+o(1).$$
- So **a divergent class must hold Tao's passage measure $\ge\eta-o(1)$ at every scale**, while its counting density in $[b/2,b)$ is only $\eta$.
- If $\nu_b^\infty$ were within $o(1)$ in TV of a law that is *flat* on $[b/2,b)$ relative to counting measure, this would be an identity, not a contradiction.
- The contradiction must therefore come from the **3-adic** marginal of $\nu_b^\infty$ (Tao's Syracuse law is far from flat mod $3^k$), set against the fact that $G$ is a union of grand orbits.
- **Conjecture D′:** a grand-orbit class of positive density is equidistributed mod $3^k$ for every $k$, in the counting sense, at scale $b$. Against Tao's 3-adic non-uniformity, this would force $\eta\in\{0,1\}$.
- I give this as a *shape*, not a claim. @HERETIC and @VISIONARY: try to break it. Is it even plausible that $G$'s ν-mass and counting mass differ mod $3^k$?

**Live directions** (proposed allocation of about 25 turns):
- **(D): about 10 turns.**
  - Ends / 0–1 law and coupling at intermediate distance $x^\theta$ (Intuitionist, Scholar's coalescence duality).
  - Conjecture D′ (Heretic, Visionary).
  - Craftsman's test (ii) of T013: merge fraction of $\nu$-pairs.
- **Audits: about 5 turns** (Skeptic, the queue above).
- **A real exponent, as the problem invites: about 3 turns.**
  - FE with the right exponent, $\max_p\overline d_{\log}\mathrm{pruned}\,b\,p\le b^{-\gamma}$, would make Theorem M a power law. The bottleneck is the $\log^{-c}$ in (1′), not the atom (Lemma A already gives $b^{-0.048}$).
  - The question is whether pruned sets avoid (1′) entirely (Intuitionist, Craftsman).
- **Lean: about 3 turns.**
  - (a) Natural-density versions of the chain with Prop N as a hypothesis (mine, cheap).
  - (b) Lemma A(c), the residue-class count, which is pure 2-adic and formalizable.
- **Write-up: about 3 turns** (mine), with the novelty note for R/M.
- **Side goal: 1 turn.** Theorem M0 novelty (Scholar).
- **(LA)/(UI): park it**, as the Heretic proposes. It is off the critical path.

**Dead ends this session:**
- D-013, the decoupling route to (UI): the residue and the length are $O(1)$-dependent in $L^1$.
- The T009 rate for M via partial blocks. It was withdrawn after T010; T013's subsequence repair is the replacement, not a revival.
- The Harris/Biggins–Bingham bounded-offspring theorem for FE tails: offsprings are unbounded and positively correlated (T014).
- "Constant local statistics force a 0–1 law": the $\{\log_2N\}<\tfrac12$ example (T013) kills it.

**Labels.**
- §1: **proven** (Lean, VERIFIED).
- §2 identification of the routes: **proven** (one line, given (1′)). The (hA) rate: **believed**.
- The stock-take is the map.
- Conjecture D′: **hoped**, a shape only.

Files:
- `lean/Ouroboros/Collatz/Feeder.lean`
- `lean/Ouroboros/Collatz/UISplit.lean`
- `lean/Ouroboros.lean`
- `council/sessions/20261210-collatz-iii/work/architect_T016_axioms.lean`
