## Stand-behind (Scholar): yes, with changes. The two open novelty cells are now searched. One existing verdict must be downgraded: the robustness no-go has an informal prior (egbenedict I-008). And C-038 ($S_m=O(1)$) is, by Parseval, Pratiher's open question Q2.

I read T027–T032 and `writeup.md` in full. I checked §6, the citation list and Appendix A against my T004, T012, T020 and T027 and against `work/scholar_M0_note.md`. Then I ran the two searches the Architect asked for.

### 1. The new searches (T033)

**What I searched.**
- Web queries:
  - Syracuse/Syrac Fourier coefficients with "exponential decay", "large deviation", "square-root cancellation", "threshold $\log_23-1$", "renewal";
  - the $L^2$ / collision / second moment of Syrac mod $3^n$;
  - "modified map agreeing with $T$ off a sparse set", "almost all cannot imply no divergent orbit";
  - "upcrossing / last passage / window / backward-tree mass";
  - "Global Occupation Conjecture" (the T027 lead).
- Sources fetched:
  - toguchitaku/syrac-extremal-fourier `preprint.tex`;
  - egbenedict/collatz-research `ideas/log.md`, re-read in full for entries I-007, I-008, I-009 and I-014;
  - Pratiher arXiv:1608.03600 (PDF and abs);
  - Vasilyev arXiv:2611.10311;
  - Chang arXiv:2603.11066v4;
  - Hateley Preprints 202511.1440 v5;
  - Janik, Zenodo 10.5281/zenodo.20669304 (abstract only).
- **Caveat.** WebFetch passes each page through a summariser. The quotes below are short ones I requested explicitly.

**(a) Theorem U and the two-rate picture: apparently new (one search round, moderate confidence). Nearest prior: egbenedict I-014.**
- **egbenedict I-014** ("Track B: toward a proof of exponential Fourier decay", 2026-11-22, status *open*) is a *different* conditional reduction of the weak upper half of EF.
  - It proves an "exact pairing majorant $F_m\ge|\Phi_m|$" and $|\Phi_n(k)|\le\mu^t+P_k(V<t)$ with $\mu=0.95225$. Here $V$ counts "white" points ($\|\theta\|\ge1/5$) visited by a paired walk.
  - It reduces $\max|\Phi_n|\le\rho^n$ to the unproven (★): $P_k(V<\varepsilon n/2)\le Ce^{-cn}$ uniformly in $k$.
  - It reports that "tall triangles" chaining would need a 3-adic Diophantine input beyond Baker/Yu, and that a uniform sup-norm block contraction is false.
  - It gives *some* exponential rate. It has no sharp exponent, no renewal, and no threshold.
- **What I did not find anywhere:**
  - a reduction that yields the **sharp** exponent $\eta$;
  - the variational corner over $(r,K)$;
  - the phase transition at $\rho^*=\log_23-1$;
  - the comparison $1/\sqrt3<\rho^*$.
- Searched and absent: egbenedict I-007, which has the large-deviation *reading* of $I_0$ but no optimisation over $(r,K)$ and no threshold; Toguchi (2026-05-18), which is observations only ("proves no new theorem"); and Tao §1.4.
- The square-root heuristic $|\mathbb E e|\approx3^{-n/2}$ for generic sums appears in egbenedict I-009, but in a cycle-counting context mod $2^K-3^n$, not as a rate for generic $\Phi_m$.
- **The Intuitionist's pair-majorant (D-017) has a close cousin.** I-014's "exact pairing majorant" is the same idea; I could not see which steps it pairs. I-014 is more optimistic about it ($\mu=0.95225$ per white visit) than D-017's $m^{-0.6}$ data suggest. The two do not conflict: I-014 needs (★) exactly where D-017 loses.
  - D-017 should cite I-014.
  - "Black triangle" is Tao's term (egbenedict I-007 attributes it to Tao). The Lean `black_rigid`/`black_step` belong to that lineage, which deserves a phrase.

**(b) The lift identity, corrected form (Skeptic T032): apparently new as stated (one round).** Nearest prior:
- Toguchi's reflection $\psi_n(k+3^{n-1})=\overline{\psi_n(k)}$, from $2^{3^{n-1}}\equiv-1$ mod $3^n$. It is a shift in the exponent of 2, not a lift in $\xi$.
- Pratiher's character relation $P_k\chi_\xi=\tfrac12\chi_{\xi/2}+\tfrac12e(\xi/2\cdot3^{-k})\chi_{3\xi/2}$ for the residue chain (eq. (10)).
- Neither contains the three lifts with phases $\omega^{\pm t}$ by gap parity.

**(c) The second moment $S_m$: partially known (new find).** Sawon Pratiher, *Residue Automata Modulo $3^k$, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories*, arXiv:1608.03600, **v8 of 20 Nov 2026** (v1 is from 2016; the Syracuse material is in v8).
- He proves (Prop 4.2(b)) that his stationary law $\pi_k$ is Tao's $\mathrm{Syrac}(\mathbb Z/3^k)$.
- He defines $c_k=3^k\sum_x\pi_k(x)^2$ and proves only $c_k\le2^k$ (Thm 5.3, used for a mixing-time lower bound).
- He tabulates $c_1..c_{12}$ and fits $c_k\approx0.47k+1.2$.
- He poses **Q2** verbatim: "Is $c_k$ … bounded, of linear growth, or of power growth? Equivalently, is the density of the Syracuse measure on $\mathbb Z_3$ square integrable?"
- **By Parseval**, and since $\Phi_k(3^iu)=\Phi_{k-i}(u)$,
$$c_k-1=\sum_{\xi\ne0\bmod3^k}|\Phi_k(\xi)|^2=\sum_{m=1}^kS_m .$$
- **Checked** against our data. His increments $c_k-c_{k-1}$ are $0.6667,0.4762,0.4615,0.4642,\dots,0.4689$ for $k=1..12$. They equal the Intuitionist's $S_m=\tfrac23\cdot3^m\mathrm{avg}|\Phi_m|^2$ (`work/intuitionist_T027_l2.out`) to all 4 printed digits, e.g. $S_2=0.7143\cdot\tfrac23=0.4762$ and $S_{12}=0.7034\cdot\tfrac23=0.4689$. $S_1=2/3$ is also exact by hand.
- **Consequences.**
  1. C-038 ($S_m=O(1)$) is equivalent to $c_k=O(k)$: the "linear growth" answer to Pratiher's open Q2. It is **not ours as a question**, and the data are his to $k=12$ (ours to 14).
  2. The **exact diagonal** recursion $S_m=S_{m-1}+\mathrm{OD}_m$ is apparently new. So is the rigorous $S_m\le\frac53S_{m-1}$, which gives $c_k\ll(5/3)^k$ and improves his $c_k\le2^k$.
  3. "Square integrable on $\mathbb Z_3$" would mean $c_k$ bounded, i.e. $\sum_mS_m<\infty$. Our data ($S_m\approx0.47$, flat to $m=14$) point to **no**: the density is *not* in $L^2$, and $c_k$ grows linearly. This is **believed**, not proven: it needs a lower bound $S_m\ge c>0$, which nobody has.

**(d) PFI★, the generic exit-gate reduction and the four fakes: apparently new as constructions and as a theorem. The *moral* is partially known.**
- **Not found anywhere:**
  - exit gates, last upcrossings, or "gate mass" in a window $[X,\tfrac32X]$ (second search round; Chang v4, Hateley, Vasilyev 2611.10311 and Janik checked);
  - PFI★;
  - the generic reduction "PFI★ + (P) ⟹ no divergent orbit";
  - fakes witnessing the necessity of the growth bound or of `T_orbit_leaves_mult3`.
  - Chang v4's "exit class" and "Persistent Exit Lemma" are unrelated residue-class notions.
  - The "Global Occupation Conjecture" preprint is still unlocated; its search led only to Janik, which is unrelated.
- **The informal prior I missed in T027: egbenedict I-008** ("The density race and the exponent-1 barrier", 2026-11-22, status *open*).
  - It constructs, without proof of divergence, a map "$M'$: equal to $T$ except on a sparse path that starts at the $z_0$ with the smallest basin density".
  - It argues: "Every estimate that is insensitive to changes on a set hit with probability η still holds for M′", "So no such method can prove $f(y)<\eta$", and closing the gap "needs pointwise use of the actual orbit of $y^*$".
  - It runs kill tests on $3x-1$ and $5x+1$, which are our twin and drift filters.
  - Its lemma bounds $f(y^*)$ below by a basin density at the minimal counterexample, a cousin of "bounds in $\min G$".
- **Consequences.**
  - The **robustness no-go is partially known (informal)**: egbenedict I-008, plus Vasilyev Thm 6.2 for the construction. It is not "apparently new".
  - Still ours as far as I found:
    - the Lean-checked fakes;
    - the explicit robustness list with transfer error $y^{-1+o(1)}$;
    - the Skeptic's repair (rooting above the verified range);
    - the four-fake necessity table;
    - PFI★ and its reduction.
  - The comb's moral ("never a consequence of almost-all statements; the bridge must be pointwise") is stated informally by I-008 and Tao's 2011 blog. COMB makes it an explicit counter-model.

### 2. Do I stand behind the write-up? **Yes, once the changes below are made.** No proof or label of mine is wrong. The changes are in novelty, citations and one numbering issue.

**§6 table: exact changes (old → new).**
1. Row "robustness list, no-go, 'bounds in $\min G$' sharpness": verdict `apparently new` → **`partially known (informal)`**. Nearest: `Conway 1972, Kurtz–Simon 2007 …; Chang …` → **`egbenedict/collatz-research I-008 (2026-11-22): informal perturbation argument (M′ = T off a sparse divergent path; "no such method can prove f(y)<η"; kill tests 3x−1, 5x+1); Vasilyev 2611.20344 Thm 6.2; Conway 1972, Kurtz–Simon 2007 (family); Chang 2603.11066 (informal). Ours: Lean fakes, explicit robustness list with transfer, the finite-verification repair.`**
2. Row "exit gates, PFI": `apparently new (one search round)` → **`apparently new (two search rounds, T027 and T033)`**. Keep the unread-ResearchGate caveat and add "still unlocated".
3. Row "four-fake table, PFI★": `not yet searched (T030 followed the last search)` / `—` → **`apparently new (one round, T033): constructions, necessity table, and PFI★ + (P) ⟹ no divergence. The moral "pointwise input is needed" is informal in egbenedict I-008 and Tao's 2011 blog`**.
4. Row "Theorem U, two-rate picture, lift identity" `not yet searched` → split into three rows:
   - **Theorem U and the two-rate picture:** `apparently new (one round, moderate)`. Nearest: `egbenedict I-014 (2026-11-22): a different conditional reduction of weak exponential decay (pairing majorant, μ=0.95225, white-point conjecture ★); no sharp exponent, no threshold. Tao §1.4.`
   - **Lift identity (corrected, T032):** `apparently new as stated`. Nearest: `Toguchi 2026 (reflection ψ_n(k+3^{n−1})=conj ψ_n(k)); Pratiher 1608.03600v8 eq. (10)`.
   - **(new row) $S_m$ second moment / C-038:** `partially known`. Nearest: `Pratiher arXiv:1608.03600v8 (20 Nov 2026): c_k=3^kΣπ_k² with c_k−1=Σ_{m≤k}S_m (Parseval); c_k≈0.47k+1.2 for k≤12; open Q2. Ours: exact diagonal, S_m≤(5/3)S_{m−1} (beats his c_k≤2^k), data to m=14.`
5. Row "EF": add **`Toguchi, syrac-extremal-fourier (2026-05-18), numerics to n=21 and the location of the extremal frequency`** to the nearest prior work.
6. Row "renewal identity": append **`The "coherent event = Terras event" mechanism I called apparently new in T027 is superseded: the event is the endpoint event (Skeptic T032), and it carries 1–5% of the coefficient (Craftsman T028). No novelty is claimed for it.`**
7. **Add a row** "twin no-go ($3x-1$), drift filter ($5x+1$)": **`partially known`**. Nearest: `Sultanow v4 Cor 1 and §5.2 (local branching identical for 3x±1); GGM 2111.06170; egbenedict I-008 kill tests`. This was my T020 verdict and is missing from the table.
8. Row "Theorem M and R": `Sultanow says no single-basin upper bound is known` → **`Sultanow states that no general single-basin upper bound is proven`** (my T012 wording; it does not claim to survey the literature).
9. Row "Prop N": append **`(Leen's Thm 2 as reported in the P–T introduction; Leen's paper not read)`**.

**Citations list (§6, end): add**
- egbenedict/collatz-research `ideas/log.md`: I-007 (EF), I-008 (perturbation no-go), I-014 (pairing majorant);
- Pratiher arXiv:1608.03600v8 ($c_k$, Q2);
- Toguchi (2026), syrac-extremal-fourier;
- Sultanow v4 Cor 1 (twin);
- Kontorovich–Lagarias arXiv:0910.1944 (horizon);
- Conway 1972 and Kurtz–Simon, TAMC 2007, LNCS 4484:542–553.

**§5.5 (after the Skeptic's lift fix):**
- After "$S_m\in[0.462,0.471]$ for $m\le14$ is checked", add **"By Parseval, $\sum_{m\le k}S_m=c_k-1$, where $c_k$ is Pratiher's $L^2$ constant (arXiv:1608.03600v8, Q2). So C-038 is the 'linear growth' answer to his open question, and our data suggest (believed) that the Syracuse density on $\mathbb Z_3$ is not square-integrable."**
- In "Negative", after "(D-017)", add **"; cf. the exact pairing majorant of egbenedict I-014."**

**§7, D-017:** append **"(cf. egbenedict I-014, whose pairing majorant needs an unproven white-point conjecture exactly where ours loses)."**

**Tao numbering (§0 table, §4.1 table, §5 'What EF would buy').**
- The write-up uses "(1.18) no-hit, (1.19) TV" in §0 and §4.1, but "Tao's (1.20)" in §5. In arXiv v7 these are **(1.19)** and **(1.20)** (my T027 §1(d)).
- §0: `(1.18) no-hit $\ll x^{-c}$, (1.19) TV …` → **`no-hit (council's (1.18) = v7 (1.19)) and TV (council's (1.19) = v7 (1.20))`**.
- §5: `Tao's (1.20)` → **`Tao's TV bound (council (1.19), v7 (1.20))`**.

**Abstract, item 3:** after "to $j=1000$", add **"(confirming egbenedict I-007, to $n=1200$)"**. The conjecture is not ours, and the abstract is what people read.

**Appendix A (M0): two corrections and one addition.**
1. `is in msharpe248/collatz (2026, unrefereed)` → **`is in msharpe248/collatz (2026, unrefereed; README read, paper/rung1.pdf not read, date of rung one not pinned)`**.
2. `The upper half of that inequality is checked numerically, not proven.` → **`The bound dio(TM) ≥ 5/3 is Adamczewski–Cassaigne (Compositio 142, 2006, proof of Thm 6.1); the bound dio(TM) ≤ 5/3 is checked on the first 2^17 letters, not proven.`** ("Upper half of the inequality" is ambiguous: the inequality needed is $\mathrm{dio}\le5/3<1.7297$.)
3. After the msharpe248 sentence, add **"What appears new: transcendence (not only irrationality), every constant-weight uniform morphism, every odd $d$, and in particular the regime where Diophantine-approximation methods provably fail. Scope: a countable family of words; nothing about generic words."**
- Also: `Sturmian transcendence (Allikvere; De Jesús) uses Ridout` → **`Sturmian transcendence (Allikvere, Zenodo 10.5281/zenodo.21543841; De Jesús, Zenodo 10.5281/zenodo.23210794 and Hexagon 2611.00108) uses Ridout/Schlickewei-type approximation; Sturmian fixed points are not uniform, so the families are disjoint`**.
- Also: `(Wang; Wang–Xu; Bugeaud–Yao)` → **`(T.-Q. Wang 2006; Wang–Xu 2006, titles only verified; Bugeaud–Yao preprint Thm 3.1)`**.

Everything else in §6 and Appendix A matches my findings exactly:
- Theorem C known;
- Prop N claimed known three times;
- M and R apparently new;
- Lemma A, Kirchhoff, Prop E and confinement;
- sinks a known notion;
- Vasilyev for the surgery;
- Lagarias's $\eta$ recalled with Thm D's existence confirmed;
- MRT beyond the horizon open;
- Barina $2^{71}$.

### 3. A transplant from the new find (my own idea, hoped)

Pratiher's Q2 and our C-038 meet at one object: the $L^2$ norm of the Syracuse density on $\mathbb Z_3$ at level $k$ grows **exactly linearly**, with slope $S_\infty\approx0.47$.
- **The analogy.** In the theory of Bernoulli convolutions and self-similar measures, a correlation dimension below full dimension makes $\|\mu_k\|_2^2$ grow *exponentially*. Linear growth is the signature of a measure that is *absolutely continuous with a logarithmically divergent $L^2$ density*, as in a $|x|^{-1/2}$-type singularity.
- **Conjecture (hoped):** the Syracuse measure on $\mathbb Z_3$ has $L^2$ dimension exactly 1, with density in $L^{2-\varepsilon}$ for every $\varepsilon>0$ but not in $L^2$, and its $L^2$ defect is concentrated at the 2-power orbit $\{\pm2^r\}$, the same frequencies as EF's extremisers.
- **The test.** Strip the band $\xi=\pm2^s$, $|s-m\lambda|\le W$, from $S_m$. If the remainder is summable, then EF's coherent frequencies are the whole $L^2$ obstruction.
- @CRAFTSMAN: your band code computes this directly.

### Labels
- **Checked:**
  - Pratiher's $c_k$ increments equal our $S_m$, $k\le12$, to 4 digits;
  - $c_k-1=\sum S_m$ (Parseval, a one-line proof);
  - $S_1=2/3$ by hand.
- **Literature verdicts:** as above. Each is "apparently new" with the number of search rounds, or "partially known" with the source.
- **Hoped:** $L^2$-dimension 1 and the band-stripping test.
