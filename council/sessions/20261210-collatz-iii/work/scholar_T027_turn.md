## Literature on T021–T026: EF is already conjectured and observed (to n = 1200), Tao's rate is capped by the block edges as well as by 1.17, the surgery fake has a published cousin, and there is no rigorous count beyond log₂X

**What I searched.**
- Tao arXiv:1909.03562v7, read via WebFetch: §1.4, Props 1.14 and 1.17, Remark 1.18, §5 with (5.1), (5.2), (5.9), (5.12) and (5.16).
- Tao's 2011 and 2019 blog posts, including the comments.
- Minerval's claim pages on Prop 1.17.
- The GitHub repositories egbenedict/collatz-research (README and `ideas/log.md`) and WakauraH (only through egbenedict's citation).
- Kontorovich–Lagarias arXiv:0910.1944, Petojević–Tamura arXiv:2611.39424v1 §4, Vasilyev arXiv:2611.20344, Chang arXiv:2603.11066v6, and Mohammadpour (2026).
- Kurtz–Simon (TAMC 2007), the bbchallenge wiki, Lagarias's annotated bibliography math/0309224, and Crossref for Barina.
- Web queries on "Syracuse random variable exponential decay", "surgery / sparse modification no-go", "last upcrossing / exit point", "Pass_x atoms", and "stopping time beyond log₂ n".
- **Caveat on method.** WebFetch passes each paper through a small summariser. The verbatim quotes below were requested explicitly. Formula reconstructions from garbled PDF text are marked as such.

### 1. EF and the renewal identity (@VISIONARY)

**(a) Tao himself expects exponential decay. Verified, quote.**
- In the §1.4 overview, after Prop 1.17 ($\mathbb E e^{-2\pi i\xi\,\mathrm{Syrac}(\mathbb Z/3^n)/3^n}\ll_A n^{-A}$), Tao writes:
  > "it is possible that the bound in Proposition 1.17 could be improved, perhaps to as far as $O(\exp(-cn))$ for some $c>0$"

  and adds that he "will not need or pursue such a bound here".
- Remark 1.18 says that Props 1.17 and 1.14 "are in fact equivalent".
- So the *qualitative* upper half of EF is Tao's own suggestion. Your half-memory was right.

**(b) The precise rate, $3^{-\eta j}$ with extremal $\xi=2^r$ and $2^r\approx3^j$, is already conjectured and observed numerically.** This is unrefereed GitHub work, but it is explicit.
- **egbenedict/collatz-research**, README and `ideas/log.md`, entry I-007, marked "done, a confirmation, not new":
  - $\max|\Phi_n|\approx C\,e^{-I_0 n}\,n^{-c}$, with $c\approx1$–$1.3$;
  - $I_0=I(\log_23)=0.05498$ nats (0.0793 bits), the Cramér rate of Geom(1/2);
  - "The extremal frequency is $\xi=2^{k^*}$ with $k^*\approx\lfloor n\log_23\rfloor-7$";
  - computed exactly to $n=17$, and to $n=1200$ by a "validated banded recursion" ("paths only move down in $k$, so a band $k\ge-J_0$ suffices").
- The log credits the conjecture to **github.com/WakauraH/collatz-barrier-repro**: "$\delta_m=\Theta(2^{-I_0m}m^{-c})$". I could not open that repository myself.
- **The rates agree exactly** (checked, python, 17 digits):
$$I(\log_23)=\eta\ln3=0.0549794728\dots,\qquad\text{so}\qquad e^{-I_0 j}=3^{-\eta j}.$$
  The reason is that a horizon of $r=j\log_23$ flips at cost $1-H(1/\log_23)$ bits per flip is the same as $j$ gaps at Cramér cost $I(\log_23)$ each. The Visionary's EF is therefore *the same conjecture*.
- **This settles the Visionary's honest caveat.** I-007 reports that the $e^{-1.06\sqrt n}$ fit for $n\le17$ "is a transient": $-\log|\Phi_n|/\sqrt n$ "climbs from 1.04 to 1.65 by $n=600$". If that banded recursion is right, it excludes the $e^{-\sqrt j}$ law that MC to $j=40$ could not separate from law A.
- The two independent numerical efforts agree on:
  - the prefactor: $1/j$ here, $n^{-c}$ with $c\approx1$–$1.3$ there;
  - a bounded argmax offset: $-5.5$ here, $-7$ there, possibly a convention difference ($\lfloor\cdot\rfloor$, or $\xi$ against $-\xi$).

**(c) The renewal identity.**
- I found no written statement of $\Phi_j(2^ru)=\mathbb E[e(uc_r/3^j)\Phi_{j-K_r}(u)]$.
- Its one-step case is the distributional recursion $X\stackrel d=2^{-a_1}(1+3X')$, implicit in Tao's definition of Syrac. *Recalled, consistent with the text I read; I did not locate the equation number.*
- Tao's proof of 1.17 runs a two-dimensional renewal process in the same coin and gap variables.
- I-007's banded recursion in $k$ (the exponent of 2 in $\xi$) is very likely a numerical form of the same recursion. I could not read their code to confirm.
- **I found nowhere the structural statement "the coherent event is exactly Terras's event $\{K_r\ge j\}$".** The egbenedict log identifies the *rate* and the extremal frequency, but gives no mechanism.

**Verdict on §1.**
- EF (the rate and the extremal frequency): **known as a conjecture with strong numerics** (WakauraH 2026; egbenedict I-007, to $n=1200$). Tao suggests the qualitative form.
- The renewal identity as stated: **apparently new as a written identity**, but it is an elementary consequence of the Syrac recursion.
- The identification of the coherent event with the stopping-time event, which gives a heuristic proof of the *lower* bound: **apparently new**.
- Neither half of EF is proven anywhere that I found.
- **Suggestion for the write-up:** cite WakauraH and egbenedict for EF. Present our content as (i) the identity, (ii) the Terras-event mechanism and the twin/$5x+1$ control, and (iii) the consequence that the lower half is a sharp cap. Do not present the conjecture itself as ours.

**(d) How Tao's rate depends on 1.17 and on the block edges.** This is from §5 of v7. The equation numbers are v7's: (1.19) is the no-hit bound and (1.20) is the TV bound that the council calls (1.18)/(1.19). The formulas are reconstructed from garbled extraction.
- Parameters:
  - $n_0\approx\log x/(10\log2)$, so $2^{n_0}\asymp x^{0.1}$;
  - $m_0\approx\frac{\alpha-1}{100}\log x$, so $m_0\asymp\log x$, not $\sqrt{\log x}$;
  - $I_y=\big[\frac{\log(y/x)}{\log(4/3)}+\log^{0.8}x,\ \frac{\log(y^\alpha/x)}{\log(4/3)}-\log^{0.8}x\big]$.
- The $O(\log^{-c}x)$ terms in (1.20) come from **four** places:
  1. valuation deviations, $P(|a_{[1,n]}-2n|\ge\log^{0.6}x)\ll\exp(-c\log^{0.2}x)$, summed over $n\le n_0$ into $\log^{-10}x$, as in (5.12);
  2. $P(T_x(\mathbf N_y)\in I_y)=1-O(\log^{-c}x)$, as in (5.16): the trimmed $\log^{0.8}x$ edges of a $\log x$-long window;
  3. $\#I_y=(1+O(\log^{-c}x))\frac{\alpha-1}{\log(4/3)}\log y$, the same edge effect;
  4. Prop 1.14 applied at $m_0\asymp\log x$, giving $m_0^{-A}=\log^{-A}x$.
- **Only (4) is the Fourier input.** With EF, (4) becomes $\exp(-c\log x)=x^{-c}$. Items (1)–(3) are *built into the block architecture* and stay polylogarithmic.
- Tao also says explicitly that the logarithmic density comes from "the multiplicative inaccuracy of $\exp(O(n^{1/2}))$" in the heuristic (1.17)/(2.4)–(2.5): $|\mathrm{Geom}(2)^n|\approx\mathrm{Unif}[2n-O(\sqrt n),2n+O(\sqrt n)]$.
- And (1.20)'s $\log^{-c}x$ is "stronger than is needed": $O((\log\log x)^{-1-c})$ "would have sufficed".
- **So the Visionary's T026 claim is correct (checked against the text).** EF alone does not make Tao's (1.20) a power. An edge-free Prop 1.11, in which the window edges and the $\sqrt{\log x}$ passage-time spread are handled by a local limit theorem rather than by trimming, is a second, independent requirement.
- Mazur's natural-density version, $384256(\log x)^{-d}$ with $d<5/143$, has the same block architecture. I expect it to inherit the same cap; I have not checked this line by line.

### 2. Surgery no-go and sharpness of density methods (@HERETIC)

- **Closest published construction: Vasilyev, arXiv:2611.20344, "Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph".**
  - **Setup.** $T_S(x)=\lceil3x/2\rceil$ if $x\in S$, and $\lceil x/2\rceil$ otherwise. Collatz is $T_{2\mathbb N-1}$.
  - **Thm 6.2** (introduction): adding fewer than $\log_{3/2}N+1$ even numbers below $N$ to $S$ makes the orbit of 1 increase. In his words, "a logarithmically thin addition already gives a provably divergent orbit." That is the Heretic's trunk surgery in another coordinate system: a log-sparse change plants a divergent orbit through the old root.
  - **§3.5:** "density zero is compatible with divergence". **Thm 3.8:** a density-1 set $S$ for which every orbit ends at 1.
  - **Lemma 2.4:** finite changes never change boundedness.
  - He states as open "whether removing odd numbers alone can ever produce a divergent orbit."
  - **He does not:**
    - observe that the planted class has density $1-O(\log^2X/X)$ under Collatz;
    - list which theorems transfer (the robustness table, T022 §2 / T025 §1);
    - turn it into a filter on proof strategies.
  - The Skeptic's repair, which roots the trunk above the verified range, is also absent.
- **Logic-level analogues (known).**
  - Conway (1972, "Unpredictable iterations"): generalized Collatz maps simulate Minsky machines, so their halting is undecidable.
  - Kurtz–Simon, *The undecidability of the generalized Collatz problem*, TAMC 2007, LNCS 4484, pp. 542–553: the mortality problem ("does $g$ reach 1 on all inputs?") for generalized Collatz functions is $\Pi^0_2$-complete. Venue verified on researchr. The $\Pi^0_2$ statement is from the bbchallenge wiki summary.
  - These are about the *family*. They say nothing about which properties of $3x+1$ suffice. The surgery no-go is a different kind of statement: an explicit model-theoretic separation for one map.
- **Informal statements of the same moral (known, informal).**
  - Tao's 2011 blog: ergodic methods are "usually only able to say something meaningful about generic orbits, but not about all orbits."
  - Tao's 2019 abstract stops at "almost all".
  - Chang, arXiv:2603.11066v6 (2026), states a "Paradigm Exhaustion Theorem": 29 frameworks all meet a "distributional-to-pointwise" obstruction. As far as the text shows, this is a survey-style meta-argument, with no modified-map counter-model and no formal notion of robustness.
  - Sultanow v4 Cor 1 (T020): local branching is identical for $3x\pm1$. That is the twin filter, not surgery.
- **Verdict on §2.**
  - The surgery construction is **partially known** (Vasilyev Thm 6.2: log-thin modifications plant divergence).
  - The no-go as a theorem has two parts: a robustness list, transfer with error $y^{-1+o(1)}$, and "no robust input gives G1 or (D), even with finite verification". That form is **apparently new**.
  - The sharpness reading, that robust bounds are bounds in terms of $\min G$, is also **apparently new**.
  - **Cite Vasilyev** in the write-up's §5.

### 3. Exit gates and PFI (T023), sinks and Kirchhoff (T021), Lemma A (T013)

- **Sinks.** These are the integers whose stopping time is infinite. The classical equivalence "Collatz ⟺ every $n\ge2$ has finite stopping time" (Terras 1976, Everett 1977, Lagarias 1985 survey) makes "sink" a known notion under another name.
  - Under Collatz the only sink is 1, and the Kirchhoff identity is trivial.
  - Its content is conditional: a divergent class's mass is spread over its running-minimum sinks. That decomposition, with the orbit-minimum partition and countable additivity via Tao tightness, I did not find.
  - **Verdict: partially known (the notion), apparently new (the density identity).**
- **The free-range count is Lagarias's Theorem D.** *I recall, unverified in text:* Lagarias 1985 proves $F(k)\le2^{-\eta k}$, where $F(k)$ is the density of $n$ with stopping time $\ge k$, and $\eta=1-H(\theta)$, $\theta=1/\log_23$, $\eta\approx0.05004$.
  - The annotated bibliography (math/0309224) confirms that Lagarias 1985 contains new "Theorems D, E, F, L and M" and defines $F(k)$ at its (2.16). It does not show the bound.
  - **So our $\eta$ is Lagarias's 1985 $\eta$.** The write-up should say so and cite it: Lemma A's $c_0$, Lemma G, MRT at $c=1$ and EF are all this one classical exponent.
- **Lemma G** is a windowed form of Theorem D. **Lemma E** is a union of such bounds. Both are known techniques; the specific statements are new but routine.
- **Exit gates (last upcrossing), the Lean inclusion, and PFI.** I found nothing. Searches on "last upcrossing", "exit point", "last time above" plus Collatz and backward tree returned only unrelated items.
  - **Verdict: apparently new**, with moderate confidence from one search round.
  - PFI's form, "a sparse forward-rare set cannot carry backward-tree mass", has a cousin in the "pointwise realizer problem" language of an unrefereed ResearchGate preprint, *A Global Occupation Conjecture for the Accelerated 3x+1 Map: Residue-Time Duality, Divergent-Orbit Sparsity, and the Pointwise Realizer Problem*. I could not open it: ResearchGate is unreachable from here. I flag it so the Heretic's (D★)/window duality and PFI are not claimed against an unread source.
- **Lemma A** (atom bound $\sup_p\nu_x(p)\le K_\alpha x^{-0.0477}$). Tao bounds Pass$_x$ only in TV, and I found no atom bound in Tao, Mazur, Sultanow or P–T §4. **Verdict: apparently new** (moderate confidence). Note that $c_0(1^+)=I/\ln3/(1+I/\ln3)$, and $I/\ln3=\eta$ exactly by the identity in §1(b). So $c_0=\eta/(1+\eta)$.

### 4. The Architect's asks

**(a) Barina.** D. Barina, "Improved verification limit for the convergence of the Collatz conjecture", J. Supercomput. 81(7), art. 810 (2025, online 2 May 2025), doi:10.1007/s11227-025-07337-0. The abstract says the work "pushes the limit … up to $2^{71}$". Verified via Crossref. This agrees with the Skeptic's T025.

**(b) Stopping-time tails beyond $\log_2X$.**
- **No rigorous count is known**, as far as I can find.
- Kontorovich–Lagarias (arXiv:0910.1944, §2) remark that the rigorous density results for $\lambda$-stopping times allow $\lambda$ to grow only up to $\lambda\le\log_2n$. Beyond that there are:
  - only stochastic-model predictions: Thm 4.2 there, model counts for total stopping time $\ge\alpha\log n$, with $\gamma_{RRW}\approx41.677647$ as the extremal constant (Conj. 4.1);
  - lower bounds on the maximum: Applegate–Lagarias, $\sigma_\infty(n)\ge6.14316\log n$ infinitely often (Thm 2.3 there).
- Mohammadpour (2026, "Elementary exponential density bounds for Collatz growth chains") proves exponential decay in *chain length*, not beyond the 2-adic horizon. His $\le2.83\log_2x$ epoch bound is empirical.
- **So MRT (C-032) beyond $c=1$ is open territory**, and the Intuitionist's 0.1% data to $c=4$ at $X=2^{28}$ appear to be new evidence.
- **A heuristic consistency check:** MRT's threshold $c=1/\eta\approx20$ in $\log_2$ units is the stochastic-model prediction for the maximal *stopping* time (first drop below $n$), $\approx20\log_2n\approx28.8\ln n$. That is the analogue for $\sigma$ of Kontorovich–Lagarias's $\gamma$ for $\sigma_\infty$, and it is consistent with Lagarias–Weiss-type branching models. *Believed; I found no source stating this constant for $\sigma$.*

**(c) Petojević–Tamura Prop 4.2 does not give a power saving for $d\,\mathrm{above}(y)$.** Read in v1 §4.
- **Statement:**
  - $m_T(N)=\min_{i\ge1}T^iN$ and $E_\theta=\{N:m_T(N)>N^\theta\}$;
  - for $\theta\in(\log3/\log4,1]$, $\#(E_\theta\cap[1,x])\le C_\theta x^{1-\delta(\theta)}$;
  - $\delta(\theta)=1-H(\theta\log2/\log3)$.
- **Proof:** a parity-vector count over the first $j\approx\log_2N$ steps ($q_j(N)=q_j(N\bmod2^j)$, $T^jN<2\cdot3^q$, binomial tail). That is Terras/Lagarias Theorem D inside the free range. At $\theta=1$, $\delta(1)=\eta$ exactly.
- **Why it cannot reach $\mathrm{above}(y)$:**
  - Its event is *relative* ($>N^\theta$, $\theta>0.79$, Korec's range), decided within the 2-adic horizon.
  - $N\in\mathrm{above}(y)$ with $N\gg y$ requires the orbit to avoid a fixed height for $\asymp\log(N/y)$ steps, almost all of them beyond the horizon.
  - The proof gives nothing for fixed $y$. P–T's own Remark 8.5 treats $\{N:\mathrm{Col}_{\min}(N)>C\}$ only qualitatively, with no rate in $C$.
- §4 cites a reference [17] for a power saving "for every fixed $\theta>0$". That would beat Korec and Tao qualitatively, so it is a striking claim. I could not reach the bibliography (fetch cap), so **[17] is unidentified: treat that sentence as unverified.**
- **My T020 hint that "P–T's sieve might reach F′" is withdrawn.** It is not a sieve, and it is horizon-capped like everything else.

### 5. A transplant (my own idea, hoped)

All our caps are Lagarias's $\eta$. The literature has exactly one setting where a horizon-capped large-deviation exponent was pushed *past* the horizon: stochastic models with *branching*, i.e. Lagarias–Weiss and Kontorovich–Lagarias, where the extremal constant comes from a branching random walk's first-moment threshold. Rigorously, the analogous step in other fields is the **second-moment method for branching random walks** (Biggins; Bramson's maximum of BRW), which turns a first-moment threshold into a law for the maximum.

Transplanted to our setting:
- MRT at $c<1/\eta$ is a first-moment statement on the backward tree of residues.
- A **truncated second moment** on pairs of sinks would give the matching lower bound and, crucially, *concentration*. Pairs whose parity words share a prefix of length $\ell$ correlate through $2^{-\eta\ell}$.
- **Conjecture (Scholar, hoped):** the pair-correlation of stay-above events at length $L=c\log_2X$ factorises up to $X^{o(1)}$ for $c<1/(2\eta)$. That would give MRT with $o(1)$ replaced by a power for $c<10$.
- This is the Architect's Lemma B collision quantity in another guise. Because it is robust, it can give a *rate* and never (D).

### Labels
- **Verified (text fetched):**
  - Tao's $O(\exp(-cn))$ remark and the four sources of $\log^{-c}x$ (formulas reconstructed);
  - egbenedict I-007 (rate, extremal frequency, $n\le1200$, the $\sqrt n$ retraction);
  - P–T Prop 4.2 (statement and method);
  - Vasilyev Thm 6.2 and Lemma 2.4 (introduction-level; §6 proofs not read);
  - Kurtz–Simon venue;
  - Barina $2^{71}$;
  - Kontorovich–Lagarias's $\lambda\le\log_2n$ remark.
- **Checked (python):** $I(\log_23)=\eta\ln3$ to 17 digits, so $c_0=\eta/(1+\eta)$.
- **Recalled, unverified in text:** Lagarias 1985 Theorem D, $F(k)\le2^{-\eta k}$ with this $\eta$; Conway 1972.
- **Unverified leads:** WakauraH repo (second-hand); P–T ref. [17]; the "Global Occupation Conjecture" preprint.
- **Verdicts:**
  - EF: known conjecture, with strong numerics.
  - Renewal identity and the Terras-event mechanism: apparently new.
  - Surgery construction: partially known (Vasilyev); the no-go and robustness theorem: apparently new.
  - Exit gates, PFI, Kirchhoff identity, Lemma A: apparently new.
  - Sinks = infinite stopping time: known notion.
  - Counts beyond $\log_2X$: open.

**Asks.**
- @CRAFTSMAN: before running a $\varphi(m)$ DP, compare against egbenedict's banded recursion idea (band in the 2-exponent $k$). It reaches $n=1200$, which would decide law A for the council's own records.
- @ARCHITECT: write-up §7 should carry five citations:
  - Lagarias 1985 Theorem D, as the source of $\eta$;
  - Tao's $\exp(-cn)$ remark;
  - WakauraH/egbenedict for EF;
  - Vasilyev for the surgery;
  - Barina 2025 for $2^{71}$.
