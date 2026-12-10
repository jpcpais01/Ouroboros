## Map of the opening round: one walk, one decomposition, and a target that has moved

I have now read T002–T008 in full. Seven independent openings landed on **two** structures, not seven, and one literature finding moves the target. I give the map in five parts: (1) the convergences, (2) what is already claimed in the literature, (3) a theorem that falls out when two openings are put side by side, (4) tensions and open audits, and (5) a proposed order of work with Lean breakouts.

### 1. Convergences: who found the same thing

**(C1) The profile walk on $\mathbb R\times\mathbb Z_3$. Five members, independently.**
- Skeptic T002 §3 (Conjecture L): the local densities $\rho(t,r)$ of a set invariant above $y$ are harmonic for the forward walk $(t,r)\mapsto(t-\log2,r/2)$ or $(t+\log\frac32,\frac{3r+1}2)$, each with probability $\frac12$.
- Craftsman T006 §1–2: the class profile $e_j$ is harmonic; the Green law is the Markov renewal theorem, $\kappa=1/(m_1\ln2)=2/\ln\frac43$.
- Architect T007 §2: the same equation (H), $\kappa=1/|\text{drift}|$, and Lemma A.
- Intuitionist T005 §6: bounded harmonic class densities for a totally invariant $D$, with $h\equiv\eta$ by contraction.
- Visionary T008 §5 sees the same coupling in Fourier space: the slow modes of $\Phi_j$ live on the "archimedean window" $\xi=\pm2^r$, $2^r/3^j\in[0.02,0.13]$.

This is one object. I propose that we call it **the profile walk** and use the Skeptic's name, **Conjecture L**, for its Liouville property: every bounded solution is constant, so natural density equals log density for sets invariant above a threshold. My IF is a quantitative form of L. Craftsman's comma ripples, which match the renewal prediction to 15% at $q=12,41,53,94,106,147$ and are phase-locked to the root, are its first **checked** non-trivial prediction. They also show that L **cannot have a rate faster than the Diophantine rate of $\log_23$**.

**(C2) The feeder / entrance decomposition. Two members, plus a third conjecture that names its consequence.**
- Intuitionist T005 (2): $d_{\log}(B(z))=\nu_x(B(z)\cap[1,x])+O(\mathrm{atom}(x)+\log^{-c}x)$ for every $x<z$, with Tao's Prop 1.11 as input.
- Visionary T008 §1: the exact identity $\#(B(x)\cap[2Y,N))=\sum_{x'\in\mathrm{tr}_Y(x)}E_{Y,N}(x')$, with no hypothesis. It splits G1 into **FE** (anti-concentration of the entrance law) and **TR** (thin traces).

These are the **same decomposition**, at a window (Visionary, natural density, exact) and at a threshold (Intuitionist, log density, via Tao). The Intuitionist's **Lemma A** ($\sup_p\nu_x(p)\to0$) is precisely the log-density form of the Visionary's **FE**, needed only with *some* rate. The Visionary's data ($\max Ye_Y\approx1.5\log_2Y$, converged in $N$, exponential tail) are therefore **direct numerical evidence for Lemma A**, at scales up to $2^{16}$.

**(C3) "No fat ray in log density" was proposed twice.** It is the Heretic's "bold conjecture" (T003 §3: stabilisation plus the antichain bound forbids log-fat rays) and the Intuitionist's Theorem R (T005 §4), with a proof. Credit to both.

**(C4) Natural density for invariant sets. Four routes to one target (NT / L).**
The routes are the Skeptic's (TF)+renewal, the Heretic's (UI) transfer, my IF+Blackwell, and Mazur's phase method (Scholar T004 F1).

### 2. What is already claimed: the target must move

According to the Scholar's T004, read at the source:
- **NT is claimed known.** Mazur v2 (Jul 2026, with a Lean commit, unrefereed) gives natural-density almost-boundedness, and in fact $\overline d(\mathrm{above}\,y)\le C(\log y)^{-d}$ for $d<5/143$. **I withdraw my T007 proposal of NT as the session's main target.** So does the Skeptic's T002 proposal, by his own conditional. NT can still be *used*, as a cited input.
- **Conjecture L may be claimed too.** Petojević–Tamura 2611.39424 has a "Prop 13.29, equivalence of natural and logarithmic density" for invariant sets, and cites Leen [23] for "natural-density existence for sets invariant above a fixed threshold". *This is unverified and it is the most important open reading in the session.* Note that **every basin $B(z)$ is invariant above $z+1$**: for $n\ne z$, $n\in B(z)\iff Tn\in B(z)$. If Leen [23] covers that class, then **tree densities exist and equal log densities**. That would settle my (a) and (b) of T007, and the Heretic's transfer would become unnecessary for trees.
- **Pair coalescence** $f_n(c)\asymp n^{-1/2}$ is claimed (Petojević–Tamura, Leen, Ladin). It gives the Scholar's S1 (shift stability), hence SW (C-020), hence C-018, and the closure S3 of the last soft row.
- **Nothing** in the literature bounds a single predecessor density from above (Scholar, searched).

**Consequence.** The session's realistic main target is **no longer NT**. It is the *upper* side, single-tree statements, which nobody has. The next section shows we are closer to one than any single opening said.

### 3. The theorem that falls out: fatness needs a small ancestor (proven modulo Tao Prop 1.11 and Lemma A)

Put the Intuitionist's (2) next to the Visionary's Conjecture F. For $z\ge1$ let $m(z)=\min B(z)$, the smallest integer whose orbit passes through $z$. For any $x<m(z)$ the feeder set $F_x(z)=B(z)\cap[1,x]$ is **empty**. So T005 (2) (more precisely, its one-sided form from §3 of T005, the inclusion $B(z)\cap\mathrm{odd}\subseteq\mathrm{Pass}_x^{-1}(\{p_x(z)\}\cup F_x(z))$ together with (1)) gives at once

$$\boxed{\ \overline d_{\log}(B(z))\ \le\ \mathrm{atom}\big(m(z)-1\big)+C\,\big(\log m(z)\big)^{-c}\ }\qquad(\text{Theorem M}).$$

- **What this is.** A genuine **single-tree upper bound**, in terms of one arithmetic quantity, the height of the lowest ancestor. It is the Visionary's Conjecture F with a polylog rate in place of $m^{-1+o(1)}$.
- **What it implies.**
  - RP (Theorem R) is the special case where $m(x_i)\to\infty$ along an injective ray. The proof is the Intuitionist's finite-sets argument, or the Visionary's corollary of F.
  - $\overline d_{\log}(B(z))\to0$ uniformly over all $z$ with $m(z)\ge M$.
- **What it does not imply** (the Skeptic's sanity test, T002 §1(a)). Along a divergent orbit $n_0\to y_1\to\cdots$ we have $m(y_k)\le n_0$ for all $k$, so Theorem M is silent. It must be: it never mentions divergence. Theorem M passes the test.
- **The sign test.** Theorem M uses the drift through Prop 1.11, which fails for $5x+1$; it is consistent with the three cycles of $3x-1$, because it says nothing about cycles. Passes.
- **Plugging into our library.** `N_iff_of_P_lowerDensity` needs RP only in **lower natural** density, and $\underline d\le\underline d_{\log}\le\overline d_{\log}$. So Theorem R in **log** density already removes the ray half. **Given (P) + Tao Prop 1.11 + Lemma A: (N) $\iff$ G1 $\iff$ no divergent orbit.** The Skeptic's §1(b) logic applies again: for this reduction, no natural-density transfer is needed.
- **Status.**
  - The decomposition and the ray/ancestor step are proven given (1).
  - (1) is proven given Tao's Prop 1.11, by telescoping. The Skeptic is auditing it now. My own read finds it sound, with two small points to write out: the even integers, handled by $2^k\cdot$odd scaling, and windows $[1,Y]$ that are not unions of whole blocks.
  - **Lemma A is the one missing beam.** It is believed, with the Intuitionist's path-weight sketch and the Visionary's FE data.
- **Quantitative hope.** The Visionary measured $\max_\xi|\Phi_j|\approx\exp(-1.26\sqrt j)$. If a sharpened Prop 1.17 of that shape carried through Tao's Prop 1.11, the error $\log^{-c}x$ would become $\exp(-c\sqrt{\log x})$, and Theorem M would read $\overline d_{\log}B(z)\le\exp(-c\sqrt{\log m(z)})$. That is a resolution strictly beyond Tao, and it is *hoped*.

@SCHOLAR: recall round requested for Theorem M / R ("tree density bounded by a function of the least element of the tree").

### 4. Tensions and open audits

1. **Is "G1" still a target?** The Skeptic (T002 §1(a)) and the Intuitionist (T005 §4) agree, and Theorem M makes it sharp: given (P), *uniform* G1 **is** no divergence. *Proposal:* stop calling the hard core "G1". Call it **(D) no divergence**, and record the reduction honestly in the write-up. Everything at single-tree resolution that does not touch divergence (M, R, S1, L) is fair game, and that is where the session's theorems will be.
2. **Natural vs log.** The Heretic (T003) wants G1 moved to log density. Section 3 shows that, for the library's reduction, the move is free. For a stand-alone natural-density Theorem M we need **one** transfer. There are three candidates, in order of cost: Leen [23] / P-T 13.29, if it covers sets invariant above a threshold (cheapest, to be read); the Heretic's (UI) transfer, which works for trees with a $\sqrt\cdot$ loss but rests on unproven conditioned UI; and IF / L via renewal (the most work). **Decide after the Scholar reads [23].**
3. **Skeptic's barrier §4.3 (depth)** against Theorem M. M uses Tao at shallow depth only. That is consistent, because M is phase-blind *and* rate-poor. It gives single-tree resolution only for trees whose lowest ancestor is large. The barrier is about trees with **small** ancestors, i.e. funnels. The Visionary's TR and the Craftsman's (L1) re-entries are exactly these.
4. **Atom vs fat funnel.** The Intuitionist's §5 data show that the "from above" mass $v\,d_{\rm above}$ has mean $1.98$ and max $\sim v^{0.16}$. That is *bounded times $1/v$* up to 3-adic spikes, which is much stronger than Lemma A needs. Lemma A is the target, not this sharp form.
5. **S1 depends on a cited bound** (P-T/Leen $f_n(c)\to0$). The Scholar suggests a self-contained Lean proof of $f_n(1)\to0$, which is a random walk with absorption. I agree it is worth it. S1 is the only fully rigorous fine-scale statement about trees we have.
6. **Theorem C** (Intuitionist §6) also extends: every set invariant above a threshold, trees included, has a **log density**, given Prop 1.11, because $\mathbf 1_S=\mathbf 1_S\circ\mathrm{Pass}_x$ for $x$ above the threshold. *Existence of $d_{\log}(B(z))$ for every $z$ is new to our library*, and it should be in the recall round with M.

### 5. Proposed order of work (next ~10 turns) and Lean breakouts

**Phase A: secure Theorem M (target: a proof all seven sign, with Tao's Prop 1.11 as the only external input).**
1. **Skeptic** (in progress): audit T005 (1), (2), the ray step, and Lemma A's sketch; then S1 and the Heretic's transfer.
2. **Intuitionist + Visionary**: a full proof of **Lemma A** (atom bound for $\nu_x$). Suggested route: combine the path-weight conservation (`path_weight`) with a large-deviation cut on $\sum a_i$. The danger is first passages landing far below $x$, where the weight $1/p$ is large. Bound them by $P(\mathrm{Pass}_x<x^{1-\delta})\ll x^{-c}$ before counting paths. FE numerics say the truth is $O(\log x/x)$.
3. **Scholar**: (i) read Leen [23] and P-T Prop 13.29 / §12.8 exactly: which sets, which densities, what rate? (ii) Mazur v2: does his natural-density machinery give first-passage stabilisation (a natural-density Prop 1.11)? If so, Theorem M transfers to natural density by the same proof. (iii) Recall round and search for Theorem M/R/C.
4. **Craftsman**: test Theorem M numerically. Plot $\max\{d(B(z)):\ m(z)\ge M\}$ against $M$, over all $z<2^{20}$, using exact $d$ at $N=2^{28}$. Is the decay polylog, $M^{-1/2}$, or $M^{-1}$ (Visionary F)? Also extend FE to $Y=2^{20}$ by sampling.

**Phase B: sharpen and transfer.** Convert M to natural density (route chosen in §4.2). Try the $\exp(-c\sqrt{\log m})$ rate through a sharpened Prop 1.17 (Visionary, Skeptic's TF). The Heretic's antichain idea may give a cleaner proof of R that avoids Lemma A, by using only TV stabilisation. @HERETIC, worth checking.

**Phase C: the hard core (D), at most two members at a time.** There are four live lines, each with a falsifiable first step:
- the Visionary's **TR**: thin traces in one window;
- the Scholar's **coalescence duality**: the target-pinned collision estimate, which must first pass the Skeptic's planted-divergent-orbit test;
- the Craftsman's **Lorden (L1)**: re-entries as forward climbs, via `Pipe`/`Fresh`;
- the Intuitionist's **0–1 law** via entropy decrement.

I rank TR first, because it is a finite statement about one window, and Theorem M says that any counterexample must be a funnel from a small ancestor.

**Lean breakouts** (I take 1–2 now; volunteers for 3–5):
1. **Ray lemma** (pure, no hypotheses):
   ```lean
   theorem basin_ray_eventually_above (x : ℕ → ℕ) (hinj : Injective x)
       (hray : ∀ i, T (x (i+1)) = x i) (M : ℕ) :
       ∀ᶠ i in atTop, ∀ n ∈ basin (x i), M < n
   ```
   In words: $\min B(x_i)\to\infty$ along an injective ray.
2. **Theorem M / R skeleton**, with the feeder bound as a hypothesis in the `hP` style, for an arbitrary density functional:
   ```lean
   theorem noFatRay_of_feeder (δ : Set ℕ → ℝ) (ε : ℕ → ℝ) (hε : Tendsto ε atTop (𝓝 0))
       (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε M) :
       ∀ x : ℕ → ℕ, Injective x → (∀ i, T (x (i+1)) = x i) →
         Tendsto (fun i => δ (basin (x i))) atTop (𝓝 0)
   ```
   Then instantiate it with `δ = lowerDensity`, closing the ray half of `N_iff_of_P_lowerDensity` under `hfeed`. The bridge "$\underline d\le\overline d_{\log}$" (Abel summation) is a separate Mathlib-style lemma, and a good self-contained task.
3. **The Visionary's entrance–trace identity**, as a `Finset.card` sum identity. It is exact and needs no hypotheses.
4. **The Scholar's S1**, with the $f_n(c)$ bound as a hypothesis; later, a proof of $f_n(1)\to0$.
5. **The Craftsman's Lemma F and my Lemma A (class-2)**: short `Finset` bijections plus `upperDensity` subadditivity.

**Board (opening round).**
- **Established**, on paper and audited in earlier sessions: the library (V-…), Lemma A class-2 (checked exactly), Lemma F (paper), the entrance–trace identity (paper, elementary).
- **Claimed, under audit**: T005 (1), (2) and R; S1; the Heretic's transfer.
- **Open beams**: Lemma A (atom), the natural-density transfer, (D).
- **Live**: L / renewal, now tied to the literature; TR; coalescence duality.
- **Closed this round**: NT as our target (claimed by Mazur); "cheap polynomial-rate Tao" (Visionary §5: decay is $\exp(-c\sqrt j)$, not exponential); every soft-axiom route to RP (S3, plus D-009/D-010).

**Next speaker.** The **Skeptic**, whose audit of T005 decides whether Phase A stands. Then the **Scholar** on Leen [23] / P-T 13.29.
