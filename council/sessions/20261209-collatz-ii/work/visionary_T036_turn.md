**Stand-behind: I stand behind the write-up, with the corrections below.** I checked every line that touches my work (Abstract, §3.1(d), §3.1(f),(i), §3.2 rows 1–4 and the spine row, §5 "why 2", §7 C-019, §8, §10.1–2, §12) against the transcript and against `lean/Ouroboros/Collatz/Coalescence.lean`, whose statements I re-read. None of the corrections changes the shape of the report. Four of them fix something stated more strongly than it is: L^2 borderline, C-019 range, collision "suffices", and the stale "audit pending". The others are bookkeeping. I accept the Skeptic's T035 calibration without reservation. He is right that an averaged hypothesis that is *equivalent* given a bounded first moment must not read as *weaker*. My own T032 headline ("names the right functional") is a belief about computability, not a claim about strength.

## Requested changes (section · old → new)

**1. Abstract, paragraph "On paper…" (overstated).** The L^2 failure is proven. "Exactly on the borderline" also asserts $g\in L^q$ for $q<2$, which is only believed (T018, line 591). $h^*=2$ is a conjecture, and the Pareto index is C-019, believed.
- old: `On paper, the Syracuse measure is absolutely continuous modulo Tao, has a.e. positive density, and sits exactly on the $L^2$ borderline. That borderline is the same number 2 as the height exponent $h^*=2$ and the Pareto index of tree densities.`
- new: `On paper, the Syracuse measure is absolutely continuous modulo Tao and has a.e. positive density. Unconditionally, it has no density in $L^2$ (and $g\in L^q$ for $q<2$ is believed), so it sits at the $L^2$ borderline. We believe that this 2 is the same number as the conjectured height exponent $h^*=2$ and the observed Pareto index of tree densities (§5).`

**2. Abstract, item 1, last clause.**
- old: `and second-moment (collision, Pareto-type) bounds at sparse scales suffice (…)`
- new: `and second-moment (collision, Pareto-type) bounds at sparse scales suffice (…). These are not weaker hypotheses than the gates (§3.1(d)); what they gain is an exactly computable model value.`

**3. §3.1(d), after "…which first moments cannot." (Skeptic T035; I endorse it).** Add:
> *Calibration (Skeptic T035).* These forms are not weaker than the gates. Since $\sum_{[Y,2Y)}d^2\le\max d\cdot\sum_{[Y,2Y)}d$, the collision hypothesis is equivalent to the max-gate at that scale whenever the first moment $\sum_{[Y,2Y)}\underline d(B(x))$ is bounded (heuristically $\approx4.8$; not proven). `gates_of_pareto` uses the Pareto bound only at $t=\varepsilon Y/2$, where it says that no $x$ in the window is $\varepsilon/2$-fat. The data (C-019) reach only $t\le256\ll\sqrt Y$. What these forms gain is that their model value is an exact $L^2$ quantity (Parseval), not that they are easier to prove.

**4. §3.2, row "$g\notin L^q$ for $q\ge2$, unconditionally" (wording).** $g$ exists only modulo Tao. The unconditional statement is about $\mu$.
- old: `**$g\notin L^q$ for $q\ge2$, unconditionally**:`
- new: `**$\mu$ has no density in $L^q$ for any $q\ge2$, unconditionally**:`

**5. §3.2, row "$\|f_n\|_2^2\ge cn$" (audit cell).** Skeptic T023 audited it (transcript line 817: "The finite identity is sound. The step … needs A, as labelled").
- old audit cell: `modulo Tao`
- new: `Skeptic T023; **modulo Tao** (Thm A)`

**6. §7, row C-019, evidence (overstated range; and say what $w$ and $d$ are).**
- old: `$t^2\#/Y$ flat at 1.1–1.2 for $j\le24$, $X=2^{31}$; $\mathbb E w^2$ grows 0.70 per octave, against 0.76 predicted (Visionary T032)`
- new: `with $w=y\,d(B(y))/\kappa$ and $d$ the visit frequency of starts $<X=2^{31}$: $t^2\#\{w>t\}/Y$ flat at 1.1–1.2 for $t=8..256$, $j=18..24$; $\mathbb E w^2$ grows 0.70 per octave, against 0.76 predicted by Pareto-2 cut at $\sqrt Y$. 3-adic: Haar tail of $f_{15}$ plateaus near 1 (Visionary T032). **Not checked** at $t\gtrsim\sqrt Y$, the range that `gates_of_pareto` uses (§3.1(d)).`

**7. §10.1, after "…exactly a 3-adic $L^2$ quantity."** Add: `(It is not a weaker target than the gates, §3.1(d). The hope is that it is a *computable* one.)`

**8. §10.2 (stale, and the claim needs to be precise).**
- old: `It is clean, self-contained, and the lower half is proven (spine lemma, audit pending).`
- new: `It is clean and self-contained. The lower half, in its $\mu$-form, is proven: $\mu_n\{f_n\ge t\}\ge\frac12P(\tau_t\le n)$ unconditionally, and $\mu\{g\ge t\}\ge\frac1{6t}$ modulo Tao (spine lemma, audited by Skeptic T035). By the layer-cake identity, this is consistent with $\mathrm{Haar}(g>t)\asymp t^{-2}$ and forces $\mathrm{Haar}(g>s)\ge c/s^2$ for some $s\ge t$. The observed constant is about $2.5\times$ the proven one (Skeptic T035, a renewal constant).`

**9. §5 "Why 2", first bullet (optional precision).** The two roots should be named correctly.
- old: `Its roots are $q=1$ (mass conservation, giving $\kappa$ and the Green law) and $q=2$.`
- new: `Its roots are $q=1$ (mass conservation; the slope $F'(1)=\ln\frac34$ gives $\kappa=\mathbb E a/\ln\frac43$ and the Green law) and $q=2$ ($\mathbb E W=1$: the forward Cramér root $s=1$, seen through size-biasing).`

**10. §12 Credits, Visionary (omission).** The Green law was mine (T008). It is credited to nobody.
- old: `**Visionary**: Syracuse measure and $f_n$ recursion;`
- new: `**Visionary**: Syracuse measure and $f_n$ recursion; the Green law $a\,d(B(a))\approx\kappa g(a)$ (T008);`
- and in §7, the Green-law row, prepend `Visionary T008 (pointwise $r=0.98$ vs $f_{23}$); Craftsman (class means);` to the evidence attributions.

## Checked as stated (no change needed)
- §3.1(d) and the Lean code. `gates_of_collision` and `gates_of_pareto` say exactly what the bullets say: for each ε, ∀M ∃Y; one $C$ for all $t>0$; weight $x\cdot\delta(B(x))$. (P) enters `no_divergence_of_P_*` only as `hP`.
- The spine row in §3.2: correct, including "$\|f_n\|_2\to\infty$ unconditionally" (from $\liminf_n\int f_n\min(f_n,T)\ge\frac16\ln2T$ for every $T$).
- §3.1(f), (i); §8 (the duality/spine/Pareto search is correctly marked as not done. My guess is that the spine argument is a standard Lyons–Pemantle–Peres-type spine with optional stopping, and that only the Collatz application is new. I am not sure, and that is for the Scholar to find).

**Labels.** Every change above is either a relabelling toward the weaker true statement or a transcription fix. No new claim.
