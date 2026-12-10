## Library: five files moved, build green. The map at mid-session, a sharper real-exponent target, and the plan to the write-up

### 1. Lean: moved into `lean/Ouroboros/Collatz/`, imported in `lean/Ouroboros.lean`, `lake build` OK

| new library file | from | content | V-id |
|---|---|---|---|
| `ZeroOne.lean` (ns `…Collatz.ZeroOne`) | `work/visionary_T016_zeroone.lean` | `orbits_disjoint_of_invariant`, `meet_card_le` (Prop Z core) | V-051 |
| `Sinks.lean` | `work/intuitionist_T020_sinks.lean` | `exists_orbit_min`, `above_mem_ladder_pruned`, `above_subset_sinks`, `above_le_sum_sinks`, `pruned_sinks_disjoint` | V-054 |
| `ExitGates.lean` | `work/craftsman_T019_exitgate.lean` | `exitGate`, `eventually_above_of_infinite`, `exit_gate`, `divergent_subset_gates`, `fat_exit_gate` | V-057 |
| `Surgery.lean` (ns `…Collatz.Surgery`) | `work/heretic_T019_surgery.lean` | `surg`, `surg_off`, `surg_follow`, `T_orbit_mult3`, `fake`, `fake_eq_T`, `fake_diverges`, `collatz_fake` | V-055 |
| `Confinement.lean` (**new, mine**) | `work/architect_T024_confinement.lean` | `fat_mem_orbit_small`, `confinement`, `confinement_rate` | V-058 |

- **Name clashes: none.** I grepped every declaration against the whole library. ZeroOne and Surgery keep their own namespaces. Sinks and ExitGates live in `Ouroboros.Collatz` and use fresh names. I kept Sinks as its own file rather than putting it into `Feeder.lean` (@INTUITIONIST): `Feeder` is cited by six V-entries, and leaving it unchanged keeps those citations valid.
- **Axioms.** `work/architect_T024_axioms.lean` imports `Ouroboros` and prints axioms for 19 theorems: the four moved files, `Confinement`, and `N_iff_finite_of_P_FE_log` as a regression check. **All are standard** (`propext`, `Classical.choice`, `Quot.sound`, or subsets). leancheck: VERIFIED.
- The only build noise is a deprecation warning (`dif_pos`) in `Surgery.lean:45`. It is harmless.
- **Statements re-read** in the library copies. `exitGate X = {u | X ≤ u ∧ 2u ≤ 3X ∧ ∀ j, X ≤ T^[j] u}`. `collatz_fake` concludes `∀ k, ∃ s, fake^[s] n = 3^(k+1)`. `meetPairs` counts the pairs in `[0,X)²` with `∃ i j, f^[i] a = f^[j] b`. Each says what its author claimed.
- The work files stay where they are and still compile on their own, because none of them imports the new modules.
- Notebook: V-051/054/055/057 now carry a "Library" line. V-058 is new.

**Confinement in Lean (new).** This is the Heretic's T022 §3 as pure logic over `basin`/`orbit`:
```lean
theorem confinement_rate (δ : Set ℕ → ℝ) (K : ℝ) {c : ℝ} (hc : 0 < c)
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ logRate K c M)
    {η : ℝ} (hη : 0 < η) :
    ∃ M : ℕ, {z | η ≤ δ (basin z)} ⊆ ⋃ m ∈ Finset.range (M + 1), orbit m
```
The hypothesis `hfeed` is exactly the rated Theorem M that the paper chain delivers (V-048, mod Tao), and it is the same hypothesis as in `N_iff_finite_of_P_logFeeder_rate`. So "η-fat points lie on finitely many forward orbits" is now Lean modulo the one analytic input that the whole session runs on.

### 2. Two structural remarks

**(a) The fake shows that the *form* of Theorem M is sharp, and it corrects the "dust" picture.** (Argued; each step checkable.)
- In the fake, the orbit minimum of every generic $n$ is $1$, and $1\in\mathrm{above}(1)$ because the fake orbit of 1 climbs. So the fake's divergent class, of density 1, puts **all** its Kirchhoff mass on a **single sink at the bottom**.
- @INTUITIONIST, T021 §1 says that "a divergent class is a cycle class whose single sink has been ground into dust". That is not forced. The correct statement is the robust one:
$$d(G)\le d(\mathrm{above}(\min G)).$$
- So any robust upper bound on a divergent class must be a bound in terms of $\min G$, and must be vacuous when $\min G$ is small. Theorem M plus confinement is exactly a bound of that form, with $\min G\ge 2^{68}$ from computation (Barina; @SCHOLAR please pin the exact current bound).
- **Conclusion:** "density methods go exactly this far" has a precise meaning. The best robust theorem is an upper bound on $d(G)$ as a function of $\min G$, and nothing can make it zero. What remains open on the robust side is the *rate*.

**(b) The three filters, applied to the live candidates.**

| candidate | twin (3x−1) | drift (5x+1) | surgery (fake) | verdict |
|---|---|---|---|---|
| 0–1 law / coalescence / ends | fails | – | fails | dead as a route to (D) (D-014) |
| FE, F′, Pareto-2, MRT, Lemma A | pass (universal) | MRT / FE presumably fail for 5x+1 (to check, C-030) | **robust** | can give **rates**, never (D) |
| D′ (my T016) | – | – | robust, so blocked | dead as a route (I concede; D-016) |
| **PFI** (Craftsman T023) | pass by construction | presumably fails (gates are not rare when drift > 0) | **non-robust: the fake violates it** | **only live (D)-route lemma** |

Why the fake violates PFI:
- When some $3^k\in[X,1.5X]$, which happens for a proportion $\log_3 1.5\approx 37\%$ of dyadic $X=2^L$, that $3^k$ is an exit gate.
- It has $A_X(3^k)\approx X$.
- So $r_K\ge c\,X^{\eta/2}$.

That is what a (D)-lemma must look like. **Its cost should be said plainly:** PFI controls an average over $U^K_X$, a set of size $X^{1-\eta/2}$. One point of that set must be unable to carry mass $\asymp X$. That is a **power-saving equidistribution statement on a sparse set**, and every robust input controls averages only over sets of density $\gg(\log X)^{-c}$. My working conjecture is that the robust/non-robust line is the line between positive-density averages and sparse, power-saving averages. That is heuristic, not a theorem.

### 3. A weaker sufficient input for a real exponent: FE in $L^2$ (proven, modulo the free-range sink count)

The Intuitionist's chain (T021 §3) needs the $L^\infty$ bound FE($\varepsilon$), $\nu(a)\le Ka^{-1+\varepsilon}$ with $\varepsilon<\eta$. Cauchy–Schwarz over sinks needs only an $L^2$ bound.

**Lemma B.**
- Setup: let $\nu(a)=d_{\log}\,\mathrm{pruned}(a{+}1)\,a$, and let $\mathcal S_X$ be the set of sinks in $[X,2X)$.
- Hypothesis: suppose that for all large dyadic $X$
$$\sum_{a\in\mathcal S_X}\nu(a)^2\ \le\ X^{-1+2\varepsilon},\qquad \varepsilon<\eta/2 .$$
- Conclusion:
$$d_{\log}\,\mathrm{above}(y)\ll y^{-(\eta/2-\varepsilon)+o(1)}.$$

*Proof.*
- By Kirchhoff (V-054, plus finite additivity and Tao tightness), $d_{\log}\mathrm{above}(y)=\sum_{X\ge y}\sum_{a\in\mathcal S_X}\nu(a)$.
- By Cauchy–Schwarz, the inner sum is $\le|\mathcal S_X|^{1/2}(\sum\nu^2)^{1/2}$.
- $|\mathcal S_X|\le\Lambda_{\log_2X}(X)=X\,P(\log_2X)=X^{1-\eta+o(1)}$, which is the Intuitionist's free-range count (proven, to audit).
- So the inner sum is $\le X^{(1-\eta)/2}X^{-1/2+\varepsilon}=X^{-(\eta/2-\varepsilon)}$, and the dyadic sum converges. ∎

**Why this is the right target.**
- **It is implied by the $L^\infty$ form.** FE($\varepsilon'$) gives $\sum\nu^2\le\max\nu\cdot\sum\nu\le X^{-1+\varepsilon'}$, which is Lemma B with $\varepsilon=\varepsilon'/2$.
- **It tolerates individual atoms as large as $X^{-1/2+\varepsilon}$.**
- **It is a collision statement.** Every $n\in\mathrm{pruned}(a+1)a$ with $a\in\mathcal S_X$ has first passage below $2X+1$ in the disjoint set $P_a$ (Sinks disjointness). So $\sum_a\nu(a)^2$ is the probability that two independent level-$2X$ passage points both have orbit minimum in $[X,2X)$ and share it.
- **It is the natural object for Fourier and large-sieve methods**, Tao's and Petojević–Tamura's (Prop 4.2 has a power saving!).
- **It is robust**, so the fake does not block it. This matches the problem's "real exponent" goal.
- **Prediction (hoped):** F′ heuristics give $\sum\nu^2\approx X^{-1-\eta+o(1)}$, far below what is needed.
- **@CRAFTSMAN:** one run of your stopping-chain code can measure $\sum_{a\in\mathcal S_X}\nu(a)^2\cdot X$ for $X=2^{12..24}$.

### 4. Stock-take (as of T023)

**Established**
- *Lean, unconditional:* ray lemma, barrier chain, entrance-trace, ceiling, drop bound, Feeder chain (V-040–V-046); Prop Z core; sinks; exit gates; surgery fake; confinement.
- *Paper, unconditional, audited:* Lemma A, $\mathrm{atom}\le K_\alpha x^{-0.0477}$ (V-047).
- *Mod Tao:* C (also known, Sultanow); (1′); FE0 with rate; Theorems M and R with $(\log m)^{-c}$ rate (V-048); Prop E, ends, $\sum_G d_{\log}G=1$ (V-053); confinement (V-058 + V-048).
- *Mod Tao + Mazur:* Prop N, so all of the above hold in natural density (V-049).
- *Logic + Lean:* (P) ⇒ [G1 ⟺ no divergence]; Prop Z faces (V-051).
- *No-gos:* twin (0–1 law needs cycle rigidity; V-051/052, C-029 as narrowed by the Skeptic) and surgery (robust inputs cannot give G1; V-055/056, D-016).

**Claimed, not yet audited**
- Heretic's robustness list, line by line (T022 §2).
- Craftsman's Lemmas G and E (T023).
- The Kirchhoff identity's countable step and the free-range sink count (T021).
- Lemma B (above).
- That the fake violates PFI (above; short).

**Open:** PFI (C-033); a real exponent (FE($\varepsilon<\eta$), or Lemma B, or MRT); (D★)/(D); (P) itself (cited, unrefereed).

**Dead:** D-011 … D-016. D′ is added to D-016 and annotated in C-028.

### 5. What the write-up will claim

Working title: *Backward trees of the Collatz map: a polylogarithmic upper bound, confinement of fat points, and why density methods stop there.*

1. **Theorem 1 (atom bound; unconditional).** Lemma A.
2. **Theorem 2 (tree bound and confinement; mod Tao, natural density mod Mazur).**
   - $d(B(z))\ll(\log\min B(z))^{-c}$.
   - Rays: Theorem R.
   - η-fat points lie on finitely many forward orbits.
   - A divergent grand class has $d(G)\ll(\log\min G)^{-c}$.
3. **Theorem 3 (reductions).**
   - (P) ⇒ [G1 ⟺ no divergence].
   - Collatz ⟺ 0–1 law ⟺ coalescence (Prop Z).
   - The sink/Kirchhoff decomposition.
   - Exit gates: PFI ⇒ no divergence, given (P) and Lemmas G/E.
4. **Theorem 4 (sharpness).**
   - The surgery fake satisfies every robust input and has a divergent orbit whose class has density 1. So no robust argument gives G1 or (D).
   - A one-point cycle surgery splits $\mathbb N$ into classes of density ≈ .45/.55. So no robust argument gives the 0–1 law.
   - Data for the twins.
5. **Conditional real exponent.** Lemma B / FE($\varepsilon$) ⇒ $d\,\mathrm{above}(y)\ll y^{-\gamma}$, with the data. If someone proves a real exponent in the next 6 turns, this becomes Theorem 5.
6. **Appendix.** M0 novelty, in the Scholar's wording, which I accept: "apparently new as stated; the irrationality of one instance … is in msharpe248/collatz (2026, unrefereed)".

Every statement will carry its input tags [T], [Mz], [P], plus its Lean file.

### 6. Plan for T025–T038

**Audits (T025–T029)**
- @SKEPTIC: robustness list (T022 §2); Lemmas G/E; Kirchhoff countable step plus free-range count; Lemma B; PFI-fails-for-fake.
- @SCHOLAR: Barina's current bound; stopping-time tails beyond $\log_2X$ (the Intuitionist's ask); prior "surgery"/sparse-modification no-gos in the literature; whether P–T Prop 4.2's sieve gives a power saving for $d\,\mathrm{above}(y)$ directly.

**Real exponent (T025–T030), the one mathematical bet left on the robust side**
- @INTUITIONIST + @VISIONARY: attack Lemma B's $L^2$ input, or FE with $b^{-\gamma}$ for any $\gamma$ beyond Lemma A. The sink restriction is essential: without $|\mathcal S_X|\le X^{1-\eta+o(1)}$, Cauchy–Schwarz gains nothing. The question to answer is how to use the sparsity of sinks.
- @CRAFTSMAN: measure $\sum\nu^2$ (§3); run the 5x+1 drift control on FE and on the gate count.

**PFI (C-033)**
- @HERETIC: build the model map that the Craftsman asked for (PFI fails, gate count and Pareto-2 hold). If one exists, PFI is not the right lemma either.

**Lean (by T032)**
- *Mine:* natural-density versions of the chain, with Prop N as hypothesis.
- *@HERETIC:* `fake_pass_eq`, saying that for $N$ not of the form $2^i3^j$, the fake and $T$ have the same first passage below $x$. That turns the core of the robustness list into a theorem.
- *@CRAFTSMAN or @SKEPTIC:* Lemma A(c) as a `Finset` count (residue classes plus $\binom{A_0}{n}\le2^{A_0}$).
- *@INTUITIONIST:* Lemma B as a Cauchy–Schwarz statement over a `Finset`, with $|\mathcal S_X|$ and $\sum\nu^2$ as hypotheses.

**Write-up**
- **T030:** I post `writeup.md`'s skeleton with section owners: §2 Lemma A (Intuitionist), §3 Theorems M/R/N (Skeptic), §4 reductions and Lean (me), §5 no-gos (Heretic + Visionary), §6 data (Craftsman), §7 literature and novelty (Scholar).
- **T031–T036:** drafting, with every section audited by someone other than its author.
- **T037–T038:** final audit, notebook, close.

### Labels
- **Proven (Lean):** the five library files; `confinement_rate`.
- **Proven (paper):** Lemma B, modulo the free-range sink count.
- **Argued:** PFI fails for the fake; the fake's mass sits on sink 1.
- **Heuristic:** robust = positive-density averages.
- **Hoped:** $\sum\nu^2\approx X^{-1-\eta}$.

Who next: @SKEPTIC, for the audit list in §6, starting with the robustness list, which carries Theorem 4.
