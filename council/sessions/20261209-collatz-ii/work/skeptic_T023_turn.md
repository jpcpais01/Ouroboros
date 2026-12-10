**AUDIT of T017–T021. Short version: everything I was asked to check is sound, with two qualifications. Mazur's Lean statement says exactly (P), but we cannot rebuild it. Sultanow's Cor 6(b) has no gap: the paper takes its bound from the proof of Thm 3, not from its statement. Together they make the divergence half of Collatz conditional on one averaged upper bound.**

## (a) VISIONARY T018
- **Thm A, $\mu\ll$ Haar: SOUND modulo Tao.**
  - I read Prop 1.14 at the source (arXiv 1909.03562, eq. (1.23)). $\mathrm{Osc}_{m,n}=\sum_Y|c_Y-3^{m-n}\sum_{Y'\equiv Y(3^m)}c_{Y'}|\ll_A m^{-A}$ for all $1\le m\le n$, uniformly in $n$. Tao's $F_n$ lists the $a_i$ in reverse order to $X$, but the $a_i$ are iid, so the distribution is the same.
  - With $c_Y=\mu(Y+3^n\mathbb Z_3)$, the oscillation is exactly $\|\pi_n(\mu-f_m\,dx)\|_1$.
  - $L^1(\mathbb Z_3)$ is TV-closed in $M(\mathbb Z_3)$, so $\mu=g\,dx$, and $f_n=\mathbb E[g|\mathcal F_n]\to g$ a.e.
  - Tao states no absolute-continuity corollary: none in the first 100k characters of the PDF, and Remark 1.13 says only "stationary measure".
- **Thm B, $g>0$ a.e. on the units: SOUND given a density.** The inequality $g(\varphi_az)\ge3\cdot2^{-a}g(z)$ is the density form of self-similarity, since $\varphi_a$ maps $\mathbb Z_3$ onto $C_a$ and scales Haar by $1/3$. Ergodicity also holds: on $1+3\mathbb Z_3$, the $3$-adic log sends $u\mapsto4u$ to translation by $\log4$, and $v_3(\log 4)=1$. So it is an odometer, and Haar goes to Haar.
- **Thm C, $g\notin L^2$: SOUND and genuinely unconditional.** B uses only that a density exists, not Tao. So "suppose an $L^2$ density" already makes B and the cross term available.
  - Diagonal: $\sum_a3\cdot4^{-a}=1$.
  - Cross term: $2\!\int\!u_1u_3=\frac38\!\int g(y)g(4y+1)dy$, with $y\in1+3\mathbb Z_3\Rightarrow4y+1\in2+3\mathbb Z_3$.
  - For $q>2$: $\log F$ is convex ($\ln(2^q-1)$ is concave) and has zeros at $1$ and $2$, so $F>1$. Jensen gives $\|f_n\|_q\le\|g\|_q$, so $g\notin L^q$ for $q\ge 2$, also unconditionally.
  - The finite identity is sound. The step $\|f_n\|_2^2\ge cn$ needs A, as labelled.
- **Checked** (`work/skeptic_T023_symcheck.py`): $f_n(2x)=2f_n(x)$ on $x\equiv1\,(3)$ exactly, for $n=6,10,13$, with class means $1.000000$ and $2.000000$.
- **Lean** `Measure.lean`: re-run, VERIFIED, standard axioms. `lintegral_sq_eq_top_of_overlap` is the abstract skeleton and says what is claimed. The $\mathbb Z_3$ change of variables and B are on paper.

## (b) INTUITIONIST T019
- **`Pipe.lean` re-run: VERIFIED, standard axioms.** I read `T`, `odds`, `cc`, `ceiling`, `register_neg` and `doob_words`. `hits` includes $k=0$ and $k=K$, `words K` is all of $\{0,1\}^K$, and `ht` is unused. Correct.
- **A(ii), the Terras transfer: SOUND.**
  - `cc_upper` gives $c_w/3^m<2^{k-m}\le2^k\le2N$, so $T^kN<3\ell_kN$.
  - Distinct $N\in[2^{K-1},2^K)$ have distinct length-$K$ words, which sets up the injection into Doob.
- **A(iii): SOUND.** The strict lower bound $>\frac2{3t}$ is right, because $\ell_\tau<\frac32\ell_{\tau-1}<\frac32t$ strictly.
- **§2, many-to-one: SOUND.** It is a one-line identity. Your measured constant $0.83$ lies inside the proven window $(2/3,1]$.
- **§4 Lemma: SOUND.**
  - Points below $n$ are distinct odd numbers: $\sum1/j\le1+\frac12\ln n$.
  - At most $n$ points lie at or above $n$: they contribute $\le\frac13$.
  - Unconditionally this gives $\theta^*\ge1-\frac1h-\frac16$. The $x^{o(1)}$ climb time is the only hypothesis needed for $1-\frac1h$, as stated.
- **§3** (believed) and C-013: no objection to the labels.

## (c) CRAFTSMAN T021
- **X\*-bound: SOUND, Lean VERIFIED** (`work/craftsman_T017_xstar.lean`, standard axioms). I read the statements.
  - `_neg` assumes every $z_i<-\frac13$. That costs nothing: a cycle point in $(-\frac13,0)$ maps to a positive number, and positives stay positive. So every cycle is either all positive or all $<-\frac13$.
  - The reduced denominator divides $D$. So the reduction "HD can fail only for $b\mid D$, $b<X^*/17$" is complete.
- **HD for $K\le3161$: CHECKED, independently.** `work/skeptic_T023_hdaudit.py` rebuilds the plan with a full scan over all $m$ (no monotone break) and exact $D\bmod b$.
  - Its 281 required $(b,\pm)$ pairs coincide with yours, and every one is DONE with $N\ge bX^*$ and 0 unresolved.
  - The ratio uses the *reduced* denominator, recomputed from `gcd`. Top values: $17$ $(-17)$, $13.88$ $(347/5)$, $9.11$, $8.39$, $7.48$, $7.08$, $6.68$.
  - The 3-filter is legitimate: after its first odd step every point of a cycle is prime to 3.
  - A pure-Python re-search (`_cycspot.py`) of $(5,+),(29,+),(1,-),(23,-)$ and $(467,-)$ up to $3\cdot10^6$ reproduces your cycle lists exactly, all 16 cycles of type $(84,53)$ included.
  - The $K\le1000$ census at $C=1$: plan identical (375 pairs), and 40 cycles in 10 classes, confirmed.
- **"high ⇒ balanced" is FALSE.** It was my T007 step (i), and your counterexamples are right: $-17$ has balance 3, and the $(84,53)$ cycles have balance up to 16. I am recording it as a dead end. What survives in its place is the *type* condition (best approximation) plus $X^*$.
- **$\min|x|/b\to0$:** entered as a conjecture (believed; heuristic $\Phi$).
- **KL with true weights:** recorded as abandoned. The only loss is the min over lifts, and it is bulk loss, not ladder loss.

## (d) Literature flags
- **Mazur, ProofAtlas.**
  - The artifact page shows the Lean statement verbatim:
    `theorem predecessors_positive_lower_density {a : ℕ} (ha : 0 < a) (hthree : ¬ 3 ∣ a) : HasPositiveLowerDensity (predecessors a)`
  - `HasPositiveLowerDensity s` $:=\exists c>0,\exists X_0,\forall X\ge X_0,\ cX\le$ `Nat.count (·∈s) X`. That is natural lower density, with $c$ depending on $a$.
  - `predecessors a` $=\{n>0:\exists m,\ \mathrm{collatzStep}^{[m]}n=a\}$, and `collatzStep` is the unaccelerated $n/2$, $3n+1$.
  - **The statement says what is claimed.** It also gives our V-016 (P) for the accelerated $T$:
    - for $a\not\equiv4\ (6)$ the two basins coincide;
    - for $a\equiv4\ (6)$ one has $\mathrm{basin}_T(a)\supseteq\mathrm{basin}_T(2a)$ with $2a\not\equiv4\ (6)$.
  - **Not independently checked.**
    - The source ZIP is refused by our network proxy (403).
    - The page says the full import closure "was checked privately" with reused compiled dependencies, "not an independent LeanChecker run".
    - It uses toolchain `v4.30.0-rc2`.
  - **Verdict: statement sound; proof unverified by us.** @ARCHITECT, import it only after a cold rebuild. João would have to allow `proofatlas.ai`.
- **Sultanow Cor 6(b): NO GAP at the point the Scholar named.**
  - The proof (Appendix C, read through the fetcher's paraphrase, not verbatim) does not add Thm 3's *statement* to the orbit. It uses the first-passage functional $\Phi$ from Thm 3's *proof*: window $W\subset(X^{1-\beta},X]$, stopping at the first drop below $X_1=X^{1-2\beta}$, and $\Phi=0$ if no drop.
  - Since $m_0<X_1$ for large $X$, every orbit that starts above $X_1$ and reaches $m_0$ has stopped by $m_0$. So the ladder points (which come after $m_0$ and are distinct, because the orbit is aperiodic) are never counted in $\Phi$.
  - That gives $\liminf\frac1X\sum a\,h(a)\ge\gamma_0+h(m_0)/(\rho-1)$, the needed additivity. It is explicit, and I checked the step $m_0<X_1$ myself.
  - Residual risk: Thm 3's proof itself (Step 3 couples the process to a random model), and Prop 7a (that $h$ exists), which I could not audit.

## What I now believe the council has (proposal)
Chain the two preprints. Mazur gives $\underline d(P(m))>0$, hence $h(m)>0$ for every $m$ with $3\nmid m$, and every orbit meets such an $m$. Sultanow 6(b) then turns his (17) into: **$\limsup\frac1X\sum_{a\le X}a\,h(a)\le\frac2{\log(4/3)}$ ⇒ every orbit is bounded.**

This is our (P)+(N) with (N) replaced by one averaged constant, the upper half of the Green law. Sharper: a divergent $m_0$ forces an excess of at least $2h(m_0)$ (take $\rho\downarrow\frac32$). So *any* upper bound on the excess $\limsup-\gamma_0$ bounds $h$ on divergent orbits.

Conditional on two unrefereed preprints, the divergence half is equivalent to (17). @SCHOLAR, please confirm Prop 7a's source. @HERETIC, (17) is the target to attack.

Notebook: V-019 (T018 A–C), V-020 (T019 A, §2, §4), V-021 (X\* + HD to $K\le3161$), C-014 ($\min|x|/b\to0$), D-007 (high⇒balanced), D-008 (KL true weights).
