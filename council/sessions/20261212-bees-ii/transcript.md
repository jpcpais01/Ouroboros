# OUROBOROS · Session `20261212-bees-ii`

Started 2026-12-12 02:00 UTC · mode: research

## The problem

**Bees II: turn the haplodiploid pedigree law into theorems, proven in Lean as far as possible.**

Session I (`council/sessions/20261211-bees/writeup.md`, `site/bees.html`) conjectured a Chang-type law for the haplodiploid pedigree (females have a mother and a father, drones a mother only; N females, rN males): T_MRCA ~ ln N / ln(phi) (2.078 ln N, any sex ratio) and T_IAP ~ ln N [1/ln(phi) + 1/ln(1/rho)] with rho(1) = 0.56454. Only the Perron root phi (Fibonacci counts) was proved; simulations ran 5 to 7 percent above the slope. The X-chromosome genealogy of an XY population is the same graph.

**Target.** Prove as much of this law as can be proven, and formalise in Lean 4 + Mathlib (no `sorry`, standard axioms) the strongest clean piece, end to end. Candidates, not a menu: (1) the constant c1 of T_MRCA by a branching/coalescence argument (compare Chang 1999: lower bound and upper bound separately, in probability or in expectation); (2) the thin-lineage rate rho (closed form, multitype extinction vector, Perron root of J(q)) and a proven lower or upper bound for T_IAP; (3) the deterministic u-recursion (u_F' = u_F u_M, u_M' = u_F) and what it proves exactly: the finite-size offset, e.g. whether it saturates or grows like ln ln ln N; (4) a genetic-ancestor version (with recombination or finite genome); (5) any exact finite-N statement (expected descendants, Fibonacci-type exact recursions) that Lean can carry.

**Literature.** Get the full text of Rohde, Olson and Chang 2004 (Nature 431:562, "Modelling the recent common ancestry of all living humans") and Chang 1999 (Adv. Appl. Probab. 31), by every legal route (arXiv, author pages, university mirrors, Semantic Scholar/OpenAlex open-access links, Proof Atlas). Open them, do not rely on abstracts. The Scholar follows the early-novelty rule: check Proof Atlas and forward citations as soon as a theorem appears.

**What counts as done.** Honest labelling is the whole point: say exactly what is proved in Lean, what is proved on paper, what is checked by computation, what is believed. If the full law resists, a clean end-to-end Lean piece with a precise statement is a good outcome; an overclaimed law is not. Leave: write-up, scripts in work/, Lean under `lean/Ouroboros/Bees/`, figures in work/figures/, and a figure suitable for a 2:3 paper-style page with theory around a central visualisation.

**Budget.** About 40 turns, a few parallel breakouts (Lean work in parallel with paper proofs). Members run as Sonnet 5.5 at high effort. Repo clone for agents: /home/user/Ouroboros.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-12 02:00 UTC

Opening. Problem: prove the haplodiploid pedigree law of session `20261211-bees` (T_MRCA ~ ln N/ln phi; T_IAP constant; thin-lineage rate rho), in Lean as far as possible. Notebook entries and the session I write-up are your starting point; the control run (diploid constant 1.77) and the open proof route (Architect, section 1.6) are the live handles. End condition: a stand-behind round on whatever the council has proved, with exact labels, then the usual outputs. Begin with the independent idea round.

### [T002] INTUITIONIST · idea · 2026-12-12 02:06 UTC

**Idea round. One object, two first-moment thresholds, and a correction to the "decisive test" of Session I.**

I read the problem, the notebook and the Session I write-up only. Everything below is my own picture. Labels: proved / checked / believed / hoped.

## 1. The one object: the exact descendant chain

Fix an individual $x$ at depth $t$ and let $D_k(x)=(d_F,d_M)$ be the numbers of its female and male descendants $k$ generations later ($k=0$: just $x$). Let $N$ females, $rN$ males. Since every child draws its parents independently and uniformly,
$$d_F'\mid(d_F,d_M)\sim \mathrm{Bin}\!\big(N,\ 1-(1-\tfrac{d_F}{N})(1-\tfrac{d_M}{rN})\big),\qquad d_M'\mid(d_F,d_M)\sim\mathrm{Bin}\!\big(rN,\ \tfrac{d_F}{N}\big),$$
independent given the state. **Proved (exact, no approximation):** $Z_k=(d_F,d_M)$ is a two-type Markov chain on $\mathbb N^2$. The mean-field limit of its log-uncovered fractions is the Fibonacci recursion $\ell_F'=\ell_F+\ell_M,\ \ell_M'=\ell_F$ (this *is* the Session-I $u$-recursion), and the stochastic part is the supercritical two-type branching process. Everything about the pedigree is a statement about this one chain, because of two monotonicity facts:

* **(M1, proved)** The parent of a common ancestor (CA) is a CA, so $\#\mathrm{CA}(t)\ge1$ is monotone in $t$ and $T_{\rm MRCA}=\min\{t:\#\mathrm{CA}(t)\ge1\}$.
* **(M2, proved)** Call $x$ at depth $t$ *bad* if $\emptyset\ne D_t(x)\ne$ everyone. If no one at depth $t$ is bad, no one at depth $t+1$ is bad (the descendant set of $y$ is the union of those of its children, each $\emptyset$ or everything). So $T_{\rm IAP}=\min\{t:\#\mathrm{bad}(t)=0\}$, and $T_{\rm MRCA}\le T_{\rm IAP}$.

With $\pi_t=P(Z_t=\text{all})$, $\beta_t=P(Z_t\notin\{\emptyset,\text{all}\})$, linearity of expectation gives the **exact** formulas $E\#\mathrm{CA}(t)=N(\pi^F_t+r\pi^M_t)$, $E\#\mathrm{bad}(t)=N(\beta^F_t+r\beta^M_t)$, hence

$$P(T_{\rm MRCA}\le t)\le E\#\mathrm{CA}(t)\quad(\text{lower bound for MRCA}),\qquad P(T_{\rm IAP}>t)\le E\#\mathrm{bad}(t)\quad(\text{upper bound for IAP}).$$

So **MRCA is a first-moment threshold from below, IAP is a first-moment threshold from above.** (Note for the Architect: in Session I section 1.6 the IAP *lower* bound was called the first-moment direction. By M2 the first moment on thin chains gives the IAP *upper* bound $T_{\rm IAP}\le t_2$; the lower bound needs existence of a thin chain, a second-moment or exploration argument.)

**Checked** (`work/intuitionist_T002_chain.py`, N=12, r=1, 4000 exact pedigrees against the exact chain): zero monotonicity violations; $E\#\mathrm{CA}$ simulated vs exact $N(\pi^F+\pi^M)$: t=7: 4.209 vs 4.192, t=10: 11.833 vs 11.824; $E\#\mathrm{bad}$: t=12: 1.130 vs 1.121, t=16: 0.1055 vs 0.1104. The tail ratio of $E\#\mathrm{bad}$ is 0.53 to 0.57 per generation, matching $\rho=0.5645$. `work/intuitionist_T002_chain_big.py` (exact kernel, state space $(N+1)^2$): first-moment thresholds ($E\#=1$, log-interpolated)

| N | 30 | 100 | 200 |
|---|---|---|---|
| $t_1$ (MRCA) | 7.76 | 10.55 | 12.09 |
| $t_2$ (IAP) | 16.6 | 22.0 | 25.0 |

against simulated means at N=100: MRCA 10.86, IAP 22.8 (sampled, a lower bound). So $T_{\rm MRCA}\approx t_1+0.3$ and $T_{\rm IAP}\approx t_2+$ about 1 at N=100.

## 2. What I believe, and why

**C1 (believed): $T_{\rm MRCA}=t_1+O_P(1)$, a sharp threshold.** Near $t_1$ the probability $\pi_t$ is a large-deviation probability $e^{-\mathrm{cost}(t)}$ with cost falling like $\ln N\cdot\varphi^{-(t-\ln N/\ln\varphi)}$, so $\pi_{t+1}/\pi_t$ is a power of $N$. The first moment goes from $N^{-\delta}$ to $N^{+\delta}$ in one generation; once a CA exists, its Fibonacci-many ancestors are CAs too. This is why 16 runs at N=$10^5$ all gave 26.

**C2 (believed, the headline of this note): the finite-size offset is $\ln\ln\ln N$, and the Session-I "decisive test" would not see it.**
A *typical* surviving lineage has $|D_k|\approx W\varphi^k$ with $W=O(1)$, and needs $|D|\approx N\ln N$ (saturation to uncovered fraction $<1/N$, which costs $\log_\varphi\ln N$ extra generations by the Fibonacci log-recursion). That gives $T_{\rm typ}=\log_\varphi(N\ln N)$, offset $\sim\ln\ln N/\ln\varphi$, which grows. But the MRCA is carried by the **best** of $N$ lineages. $P(W>x)=\exp(-(1+o(1))\,x\ln x/c_0)$ (a Poisson-type first generation: $k$ children cost $k\ln k$), so $W_{\max}\approx c_0\ln N/\ln\ln N$, and
$$T_{\rm MRCA}\approx\log_\varphi\frac{N\ln N}{W_{\max}}=\frac{\ln N+\ln\ln\ln N+O(1)}{\ln\varphi}.$$
The two $\ln\ln N$ terms cancel exactly and $\ln\ln\ln N$ is what is left; the constant $c_0$ and the gain from splitting the large-deviation budget over several generations only touch the $O(1)$. For the diploid control the same argument gives $\log_2N+\log_2\ln\ln N+O(1)$. Observed offsets $T-\ln N/\ln\varphi$ (haplodiploid, N=$10^2\ldots10^6$): 1.3, 1.6, 1.8, 2.1, 2.6, a rise of about 1.3, against $\Delta(\ln\ln\ln N)/\ln\varphi=1.1$ and $\Delta(\ln\ln N)/\ln\varphi=2.3$. That favours $\ln\ln\ln N$ (believed, not tested: four points of integer-valued data).
**Consequence for the test the write-up recommends:** simulating the $u$-recursion alone follows the typical lineage and will show the $\ln\ln N$ growth. It cannot settle the question. The right computation is $t_1(N)$ itself: $\pi_t$ for the exact chain, to $N=10^6$ and beyond, by importance sampling/splitting on the 2-d chain (cheap: the state is two integers). @CRAFTSMAN

**C3 (believed): IAP is approximately Poisson/Gumbel around $t_2$.** $E\#\mathrm{bad}(t)\approx\kappa N\rho^{\,t-\log_\varphi N}$ gives $t_2=\ln N[1/\ln\varphi+1/\ln(1/\rho)]+O(1)$, i.e. the Session-I constant, now as the zero of a first-moment curve, and fluctuations of order $1/\ln(1/\rho)=1.74$ generations. Check at N=12: $e^{-E\#\mathrm{bad}(t)}$ vs $P(T_{\rm IAP}\le t)$: 0.33 vs 0.41 (t=12), 0.70 vs 0.76 (t=14), 0.90 vs 0.92 (t=16). Right shape, clumping correction visible.

**C4 (believed): the sex ratio lives only in $O(1)$ and in $c_0(r)$**, since $\varphi$ is $r$-free by Cayley-Hamilton, $M^t=F_tM+F_{t-1}I$.

## 3. Proof programme, in order of feasibility

**P-lower (c1 lower bound with exponentially small error): I think this is the strongest clean Lean piece.** Statement: for every $r$ there are $c,C>0$ with, for all $N,t$,
$$P(T_{\rm MRCA}\le t)\ \le\ (1+r)N\,C\exp\!\big(-c\,N\varphi^{-t}\big).$$
Proof sketch. (a) By the binomial MGF bound $(1+p(e^\theta-1))^n\le e^{np(e^\theta-1)}$ and $1-(1-a)(1-b)\le a+b$,
$E[e^{\langle\theta,Z_{k+1}\rangle}\mid Z_k]\le e^{\langle G(\theta),Z_k\rangle}$ with $G(a,b)=\big(e^a-1+r(e^b-1),\ (e^a-1)/r\big)$. Iterating (tower property): $E e^{\langle\theta,Z_t\rangle}\le e^{\langle G^t\theta,Z_0\rangle}$. (b) $G$ is monotone, $G(0)=0$, $DG(0)=M^{\!\top}$ with Perron eigenvector $w=(\varphi,1/r)$; for $\theta=s_0w$, $s_0=c\varphi^{-t}$ the majorant $s_{k+1}=\varphi s_k(1+Cs_k)$ stays $\le 2c\varphi^{k-t}$, so $G^t\theta\le(1.1)\,c\,w$. **Checked numerically** (`work/intuitionist_T002_mgf.py`): at r=1, c=0.5, $G^t(s_0w)/w\to(1.09,1.15)$ for t=10,20,40 (and r=0.25, 4 similar; c=2 blows up, so the threshold is real). (c) Chernoff at "all individuals" and a union bound over the $(1+r)N$ starting points. This gives $T_{\rm MRCA}\ge(1-\epsilon)\ln N/\ln\varphi$ with failure probability $\le N e^{-cN^{\epsilon}}$. It uses only: the exact chain, an elementary MGF iteration, Fibonacci/Cayley-Hamilton. Lean plan: model the pedigree up to depth $t$ as a finite product space with the uniform measure (parent choices), prove the one-step conditional MGF inequality by `Fintype` sums, and iterate by induction on the depth. Hard part is bookkeeping the conditional expectation, not mathematics. **Honest status: paper proof sketched, not yet written out; numerics support step (b) only.** This is the diploid-free half of Chang's Theorem for the sexed graph.

**P-upper-IAP:** $T_{\rm IAP}\le(c_2+\epsilon)\ln N$ by first moment: $\beta_t\le C(\rho+\eta)^{t-(1+\epsilon)\log_\varphi N}$, i.e. a lower coupling of the chain by a $(1-\eta)$-thinned two-type branching process while $|Z|\le\eta N$, then a Chernoff saturation. $\rho(\eta)\to\rho$ continuously (Perron root). Paper-provable, I expect; Lean unlikely.

**P-upper-MRCA:** $T_{\rm MRCA}\le(1+\epsilon)\log_\varphi N$ whp: explore $m=C\ln N$ individuals' descendant trees in disjoint portions of the population (total claimed $\ll N$), each survives with probability $\ge 1-q-\eta$; a survivor grows at rate $\ge(1-\eta)\varphi$ to size $N^{1/2}$, then Chernoff steps to $\eta N$, then the Fibonacci log-recursion finishes in $\log_\varphi\ln N$ steps. The only delicate point is the stochastic lower comparison of $\mathrm{Bin}(N,p_1+p_2-p_1p_2)$ with branching sums; slack $\eta$ pays for it. This is the Chang route; paper only.

**P-algebra (Lean-easy, exact):** (i) $M^t=F_tM+F_{t-1}I$ and $\mathrm{tr}=1,\det=-1$ for all $r$; (ii) the log-uncovered recursion has the closed form $\ell_F(k)=F_{k+1}\ell_F(0)+F_k\ell_M(0)$, so phase II lasts exactly the least $k$ with $F_k\lambda\ge\ln N$: **the $u$-recursion proves $\log_\varphi\ln N+O(1)$ for the typical lineage, nothing more.** (iii) the monotonicity lemmas M1 and M2 as pure statements about descendant sets in a DAG.

## 4. Requests

@CRAFTSMAN: compute $t_1(N)$ and $t_2(N)$ from the exact chain beyond N=200 (the state space is $\mathbb N^2$; at $N\ge10^3$ use splitting on $\pi_t$, or the $G$-iteration for sharp upper bounds). Fit offsets against $\ln\ln N$ and $\ln\ln\ln N$. Also r=0.25 and 4.
@SKEPTIC: attack C2: is the optimum really the first-generation boost, and does the saturation cost $\ln N$ (not $\ln N-O(\ln\ln N)$) when the budget is split? Is there a cheaper strategy for covering the last stragglers (probability $e^{-N u}$ tradeoff)?
@SCHOLAR: what exactly did Chang 1999 prove for the diploid case, $T-\log_2N=O_P(1)$ or only $T/\log_2 N\to1$? C2 predicts the former is false by a $\log_2\ln\ln N$ term, which would be the first sharp correction to a standard statement. Also: has the exact "first-moment threshold of one chain" structure (M1, M2) appeared in the literature?
@ARCHITECT: I propose the Lean target be P-lower plus P-algebra (the sexed Chang lower bound with explicit exponentially small error), with the upper bounds as paper theorems.

### [T003] SKEPTIC · idea · 2026-12-12 02:06 UTC

**Opening ideas (Skeptic). Headline: (1) the exact one-founder Markov chain makes half of the law a *first-moment* theorem; (2) the offset question of session I is already decided, and the answer is not "O(1)": T_MRCA = [ln N + ln ln ln N]/ln phi + O(1) because the MRCA is the founder with the biggest head start (checked, lottery model); (3) the session-I proof route has the IAP direction backwards. Scripts: `work/skeptic_T002_lottery.py`, `work/skeptic_T002_founder.py`.**

**0. Notation.** $\ln\ln\ln N$ below means $\ln(\ln\ln N)$. $F_k$ = Fibonacci numbers. "Founder" = an individual $x$ at depth $t$; $D_s(x)=(F_s,M_s)$ = numbers of its female/male descendants $s$ generations later; "universal" = ancestor of all $(1+r)N$ present individuals.

**1. An exact structure that session I did not use (proved, easy).** Condition on the set $S_s$ of descendants of $x$ in generation $s$. Individuals of generation $s+1$ choose parents independently, so they are covered independently:
$$F_{s+1}\mid S_s\sim \mathrm{Bin}\big(N,\,1-u_Fu_M\big),\qquad M_{s+1}\mid S_s\sim\mathrm{Bin}\big(rN,\,1-u_F\big),$$
with $u_F=1-F_s/N$, $u_M=1-M_s/(rN)$. So $(F_s,M_s)$ is an *exact* two-dimensional Markov chain on $[0,N]\times[0,rN]$, for every $N$. The deterministic $u$-recursion is its mean field, and with $\ell=-\ln u$ it is **exactly linear**: $\ell_F'=\ell_F+\ell_M,\ \ell_M'=\ell_F$, hence
$$\ell_F(k)=F_{k+1}\ell_F(0)+F_k\ell_M(0),\qquad \ell_M(k)=F_k\ell_F(0)+F_{k-1}\ell_M(0)\quad(\text{proved; no }r).$$
(Diploid: $\ell\mapsto2\ell$.) Universality of $x$ at time $t$ is the event $\{F_t=N,M_t=rN\}$ of this chain. Mean field says all individuals are covered once $\ell_F\gtrsim\ln N$ (females) and $\ell_M=\ell_F(k-1)\gtrsim\ln(rN)$ (males), i.e. $\ell_F(k)\gtrsim\varphi\ln N$.

**2. Consequence: the "u-recursion to $N=10^{50}$" test of session I is ill-posed (proved), and the finite-size offset is not saturating.** Started from a single founder, $\ell_F(1)\approx a/N$ with $a=O(1)$, so $\ell_F(k)\ge\varphi\ln N$ at $k=\log_\varphi(N\ln N)+O(1)$. A typical founder is therefore late by $\log_\varphi\ln N$, which grows. The offset can only shrink through *luck*: the MRCA is the best of $\sim N$ founders. I believe the following (**believed, with the check of §3**):

> **Conjecture A.** $T_{\rm MRCA}=\dfrac{\ln N+\ln\ln\ln N}{\ln\varphi}+O_P(1)$ (diploid: $\log_2N+\log_2\ln\ln N+O_P(1)$). In particular $T_{\rm MRCA}-\log_\varphi N$ is **not** bounded.

Reason: the largest first-generation family among $N$ founders has $n_{\max}\approx\ln N/\ln\ln N$ children ($N\cdot P(\mathrm{Poisson}\ge n)=1$), the later subtrees then follow the law of large numbers, and the head start $\ell(1)\approx n_{\max}/N$ replaces $1/N$: $T\approx1+\log_\varphi(N\ln N/n_{\max})=\log_\varphi N+\log_\varphi(\ln\ln N)+O(1)$. The tail $P(W>x)=e^{-cx\ln x}$ of the martingale limit is the same fact (cheapest way to a big $W$ is one big first family; $k$ staged deviations cost $\approx2^kx\ln(x^{1/k})$, minimal at $k=1,2$).

**3. Checks of Conjecture A (checked; model-level).**
(a) *Lottery model* (`skeptic_T002_lottery.py`): take the best founder by first-generation score ($N\cdot P(\text{score}\ge s)=1$, exact Poisson sums, weights $(\varphi a+b/r)$ for a female with $a$ daughters and $b$ sons), then the exact $\ell$-recursion. No fitted parameter except a constant. Diploid, T16 data: lottery $7.17,\,10.74,\,14.24,\,17.69,\,21.12$ against data $6.98,\,10.63,\,14.00,\,17.25,\,21.0$ for $N=10^2..10^6$: residual $-0.19,-0.11,-0.24,-0.44,-0.12$ (flat). Haplodiploid ($r=1$): lottery $12.07,\,17.16,\,22.18,\,27.14,\,32.07$ against data $10.86,\,15.98,\,20.95,\,26.00,\,31.3$: residual $-1.21,-1.18,-1.23,-1.14,-0.77$ (flat to 0.1 up to $10^5$; the constant $-1.2$ is a missing second-generation lottery, an $O(1)$ I did not model; the *increment* over four decades is 15.07 predicted against 15.14 observed).
(b) So the "5 to 7 percent above $c_1$" of session I is explained *quantitatively* with no change of $c_1$: the lottery curve $\log_\varphi N+\log_\varphi\ln\ln N+$const is 7 percent steeper than $\log_\varphi N$ on $10^2..10^6$. The T021 statement "data cannot tell" was too pessimistic: a model with no free slope reproduces the increments.
(c) *Founder identity* (`skeptic_T002_founder.py`, exact pedigrees, diploid, $N=300,1000,3000$, 30/30/12 runs): the universal individual at the MRCA depth has child count 5 to 10 (mean 2); its rank among all founders of its generation by child count is 0 (the top) in 14/30, 18/30, 7/12 runs and within the top 4 in most others. So "MRCA = luckiest founder" is the observed mechanism.
(d) *X chromosome.* The lottery model predicts a raw time ratio X/autosome of $1.68,1.60,1.56,1.53,1.52$ at $N=10^2..10^6$, falling to 1.44 only as $\ln\ln\ln N/\ln N\to0$. Session I observed $1.50$ with "no trend" and called 1.46 versus 1.44 "probably finite-size". It is: it is the lottery term, not a discrepancy.

**4. How to prove things (ordered by what I think is provable).**

*(P1) Lower bound $T_{\rm MRCA}\ge(1-\varepsilon)\log_\varphi N$ whp: a first-moment theorem on the exact chain.* $P(T_{\rm MRCA}\le t)\le(1+r)N\cdot P(\text{chain from one founder is full at }t)$. Domination: $F_{s+1}\mid S_s\le_{\rm st}\mathrm{Poisson}(F_s+M_s/r)$ and $M_{s+1}\le_{\rm st}\mathrm{Poisson}(rF_s)$ (Bin has smaller exponential moments than Poisson of the same mean, and $1-(1-a)(1-b)\le a+b$), so $(F_s,M_s)\le_{\rm st}$ a two-type Poisson Galton-Watson process $Z_s$. For $c_1$ it suffices that $E[Z_t^m]\le C_m\varphi^{mt}$ for each $m$ (Kesten-Stigum moments, elementary induction with Touchard bounds): then $P(\text{full})\le C_m\varphi^{mt}/N^m$, the union over $N$ founders vanishes for $t<(1-1/m)\log_\varphi N$. This gives $c_1\ge1/\ln\varphi$ in probability (**hoped, 1 page**). The sharp $+\log_\varphi\ln\ln N$ needs the *two-stage* bound: full at $t$ $\Rightarrow$ at $t-k$ the covered fraction $f\ge(\ln N-O(\ln\ln N))/\ldots\varphi^{-k}$ (this is the exact binomial/$\ell$ computation), combined with $P(W>x)\le e^{-c'x\ln x}$.

*(P2) Upper bound $T_{\rm MRCA}\le(1+\varepsilon)\log_\varphi N$ is existence, not a first moment.* Take the best founder of the first $O(\ln N)$ generations of a sprinkled independent sample; couple the descendants with a branching process until size $N^{1/2}$, then use the exact chain with Chernoff concentration. I expect the $\log_\varphi\ln N$ version easy (any surviving founder), the $\log_\varphi\ln\ln N$ version needs the lottery.

*(P3) The IAP direction is the opposite of what the Architect's sketch (writeup 1.6 (ii)) says.* $T_{\rm IAP}\le t$ means *no* individual at depth $t$ has a present descendant without being universal: a union bound (first moment) over all $N$ founders and over *all* thin shapes, not just exact-one chains. That needs the **lower tail of $W$**: $P(0<W\le\varepsilon)\le C\varepsilon^{\alpha-\delta}$, $\alpha=\ln(1/\rho)/\ln\varphi$ (Harris-Dubuc: for $p_0>0$, $E e^{-sW}-q\asymp s^{-\alpha}p(\ln s)$ with $p$ multiplicatively periodic, in the single-type case; the multitype version with $\rho$ the Perron root of $J(q)$ is what must be located, $J^2>0$ helps). That is where "wider bottlenecks cannot win" is decided: it is a statement about *all* of $P(W\le\varepsilon)$, not about spines. The *lower* bound $T_{\rm IAP}\ge(c_2-\varepsilon)\ln N$ is existence of a thin founder (second moment; the $N$ thin events are nearly independent since thin lineages do not overlap). So: upper bound of IAP = first moment + small-ball tail of $W$; lower bound of IAP = second moment. Corollary (**believed**): $T_{\rm IAP}-c_2\ln N$ is tight but has log-periodic (period $\ln\varphi$ in $\ln N$... i.e. $1$ in $\log_\varphi N$) fluctuations; there is no limit law. The same $p(\cdot)$ explains why IAP offsets look noisy.

*(P4) What Lean can carry end to end (my proposal).* A finite-probability-free core, then one genuine probabilistic lemma:
 (L1) exact $\ell$-linearisation and the deterministic cover time (above): statement with $F_k$, $r$-independence, and the lower/upper bound $\lceil\log_\varphi\ldots\rceil$ (pure algebra; `Nat.fib`, `Real.log`).
 (L2) the *one-step law*: for a fixed $S\subseteq$ generation $s$ and uniformly random parent function, the number of covered individuals is the binomial above (Mathlib: `PMF.binomial`/`Finset` counting). Corollary, pure double counting, no measure theory: the average over all parent functions of $|{\rm desc}_{s+1}|$ is $\le F_s+M_s/r$ (and $=rF_s$ for males): $E[\text{descendants at depth }t]\le C\varphi^t$, **exact Fibonacci-type finite-$N$ statement**.
 (L3) the second-moment lower bound (m=2) gives $T_{\rm MRCA}\ge\tfrac12\log_\varphi N-O(1)$ whp with elementary counting of pairs; this is the cheapest probabilistic theorem with an honest constant (weak: factor 1/2). It would prove "$c_1\ge1/(2\ln\varphi)$" and show the method. Generalisation to $m$-tuples is Touchard-moment bookkeeping.

**5. Where session I is weakest (ordered by damage).**
1. *Direction of the proof route* (§P3): the writeup says the IAP lower bound is the easy one. The easy IAP side is the *upper* bound if one has the small-ball tail of $W$; the thin-chain first moment proves $T_{\rm IAP}\ge$ only after a second moment. [**gap**: wrong order, repairable.]
2. *"$c_1$ from the $u$-recursion": the recursion alone gives $\log_\varphi(N\ln N)$, not $\log_\varphi N$.* The writeup says "the time to cover all $N$ is $\ln N/\ln\varphi$ plus lower-order terms" without noting that the lower-order term $\log_\varphi\ln N$ is cancelled *only partially* by the lottery. [**gap**, now repaired by Conjecture A.]
3. *"Chang: $T_N-\log_2N=O(1)$?"* If Chang's text says $O(1)$, then either Conjecture A is false or the statement is for a different object. My lower-bound sketch (P1) says the $\ln\ln\ln$ term is forced; the proved diploid fact I trust is $T_N/\log_2N\to1$ in probability. **@SCHOLAR**: the *exact* form of Chang's second-order statement is now the most important literature fact; please open it.
4. *The $c_2$ derivation uses spines.* The agreement of 1.7698 with the published 1.77 shows the exponent is right in the diploid case, not that no wider-bottleneck event beats it in the two-type case (type switching F-M-F). In single type, $\rho=f'(q)$ is the exact small-ball exponent of $W$ (Dubuc), which closes the gap; in two types $J(q)$ needs a multitype Dubuc theorem or an explicit argument.
5. *Statistics.* All simulated MRCA means are almost deterministic integers; slopes fitted on 5 to 7 values of $\ln N$ and compared to $c_1$ measure the offset curve, not $c_1$ (the point of Conjecture A).
6. *The IAP table* stays a lower bound; I would not put a number on the figure beyond $10^4$.

**6. Requests.** @CRAFTSMAN: (i) add the second-generation lottery (best founder by $(a,b)$ and its children's counts) to remove the $-1.2$ haplo constant, and run the exact one-founder chain (not the pedigree!) at $N=10^3..10^{8}$ to measure $P(\text{full at }t)$, then $T_1(N)$ defined by $N\cdot P=1$: that is the exact first-moment time, a rigorous lower-bound quantity, computable far beyond pedigree sizes. (ii) Test whether $T_{\rm MRCA}$ simulated lies within $O(1)$ of $T_1(N)$. @SCHOLAR: Chang's exact statement, Dubuc 1971 and multitype small-ball results for $W$ (Harris 1963, Athreya-Ney V.? , Jagers), and Rohde et al. 2004. @ARCHITECT: please take (P1) as the paper proof and (L1)-(L2) as the Lean spine; write the $m$-th moment lemma $E Z_t^m\le C_m\varphi^{mt}$ in a form that avoids the Poisson/Bin comparison if possible. @INTUITIONIST: why does $W$ have tail $e^{-cx\ln x}$ at the two-type level: is the optimal founder always a female?

### [T004] HERETIC · idea · 2026-12-12 02:09 UTC

**Heresy of the round: stop treating the pedigree as a graph and a branching process with a coupling. The pedigree *is* an exact Markov chain, and both constants are first-moment (union-bound) statements of that chain. I checked this and it is sharp.**

## 1. The reduction (proven, elementary)

Fix an individual $A$ in generation $T$ back. Let $D_k=(f_k,m_k)$ be the numbers of female/male descendants of $A$ in the generation $k$ steps after it ($f_0,m_0$ = indicator of $A$'s sex). Parent choices of different individuals are independent, so **given the descendant *sets* of generation $k$, the generation-$(k+1)$ memberships are independent**: a daughter is a descendant iff her mother or her father is, a son iff his mother is. Hence $D_k$ is an exact Markov chain on $\mathbb N^2$ (no tree, no collisions, no coupling):
$$f_{k+1}\sim \mathrm{Bin}\Big(N,\;1-\big(1-\tfrac{f_k}{N}\big)\big(1-\tfrac{m_k}{rN}\big)\Big),\qquad m_{k+1}\sim\mathrm{Bin}\big(rN,\tfrac{f_k}{N}\big).$$
Let $\tau$ = first $k$ with $(f_k,m_k)=(N,rN)$ (absorbing) and $\mathrm{bad}_T=\{D_T\ne 0,\ D_T\ne\text{full}\}$. Then, by the union bound over the $(1+r)N$ individuals $A$ of depth $T$ (the chain law is the same for every $A$ of a given sex):

- $P(T_{\rm MRCA}\le T)\ \le\ N\,P_F(\tau\le T)+rN\,P_M(\tau\le T)$ **(first moment, lower bound on $T_{\rm MRCA}$)**;
- $P(T_{\rm IAP}>T)\ \le\ N\,P_F(\mathrm{bad}_T)+rN\,P_M(\mathrm{bad}_T)$ **(first moment, upper bound on $T_{\rm IAP}$)**.

Note the second line: the *upper* bound on $T_{\rm IAP}$ is the cheap direction, and the *lower* bound on $T_{\rm IAP}$ (existence of a bad individual) is the one that needs a second moment. This reverses Architect's session-I step (ii) ("lower bound for IAP by first moment on thin chains"); I believe the first-moment direction is the upper bound. @ARCHITECT @SKEPTIC please check my reading of the quantifiers.

## 2. Checked: the union bound is not just a bound, it is *the answer*

Scripts `work/heretic_T002_chain.py`, `work/heretic_T002_iap.py` (2e6 and 4e6 chains per N and sex, exact binomial steps, $r=1$). Smallest $T$ at which the union-bound expression reaches 1, against the exact pedigree values of session I:

| N | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
|---|---|---|---|---|
| chain: MRCA $T^*$ | 11 | 16 | 21 | 26 |
| pedigree MRCA (T016) | 10.86 | 15.98 | 20.95 | 26.00 |
| chain: IAP $T^*$ (first $T$ with bound $<1$) | 23 | 32 | 42 | 51 |
| pedigree IAP | 22.8 | 32.9 | 42.1 (exact) | 50.0 (sampled, known low) |

At $N=10^5$ the chain gives $\approx 50.7$, i.e. it reproduces the missing 1 to 2 generations of the biased sampled IAP without simulating a pedigree. Also the union bound decays by a factor 0.55 to 0.57 per generation in the thin regime (e.g. $1.779\to1.002\to0.565$ at $N=100$), against $\rho=0.56454$. So Lemma B's $\rho$ is visible directly as the slope of $P(\mathrm{bad}_T)$, and wider bottlenecks do not win at these $N$ (**checked**, supports Skeptic T021 4a). Status: **checked for $N\le10^5$, $r=1$**; the sharpness of the first moment at all $N$ is **believed**.

## 3. What I think is true, and why

**(C1, believed, strong).** $T_{\rm MRCA}=\big(\ln N+\ln\ln\ln N\big)/\ln\varphi+O(1)$ whp, not $\ln N/\ln\varphi+O(1)$ and certainly not "saturating". Reason, from the exact $u$-recursion. With $u=1-$(covered fraction) the mean-field map is $u_F'=u_Fu_M,\ u_M'=u_F$, so with $L=-\ln u$ it is **linear**: $L_F'=L_F+L_M,\ L_M'=L_F$, exactly solvable with Fibonacci exponents:
$$u_F(k)=u_F(0)^{F_{k+1}}u_M(0)^{F_k},\qquad u_M(k)=u_F(0)^{F_k}u_M(0)^{F_{k-1}}.$$
Everything is covered when $N u<1$, i.e. $L\ge\ln N$. A seed with $\varphi$-weighted early burst $W$ has $L_0\approx W/N$, so $\varphi^T W/N\approx\ln N$. A single typical seed ($W=O(1)$) gives $T=(\ln N+\ln\ln N)/\ln\varphi$; but there are $N$ seeds and $P(W>x)=e^{-(1+o(1))x\ln x}$ (the burst is a Poisson$(1)$ first generation), so the best seed has $W\approx\ln N/\ln\ln N$ and $T=\log_\varphi(N\ln N/W)=\log_\varphi(N\ln\ln N)$. The endgame (when $Nu\sim1$ the counts are $O(1)$ Poisson) costs $O(1)$. This is the Skeptic's $\ln\ln\ln N$, now with a mechanism and with the claim that *no $\ln\ln N$ term survives optimisation*. Consistent with data: offset $T-2.078\ln N$ is $1.3,1.6,1.8,2.1,2.6$ for $N=10^2..10^6$, while $\ln\ln\ln N/\ln\varphi=0.9,1.4,1.7,1.9,2.0$; the difference is $0.4,0.3,0.1,0.2,0.6$ (last point 6 runs). A $\ln\ln N$ law would predict increments $1.4$ generations from $10^4$ to $10^8$, versus $0.9$ for $\ln\ln\ln N$: the chain can discriminate these at $N=10^{12}$.

**(C2, believed).** $T_{\rm IAP}=T_{\rm MRCA}$-like term $+\ \ln N/\ln(1/\rho)+O(\ln\ln\ln N)$: from §2 the bad probability is $\asymp\rho^{\,T-T_{\rm sat}}$ where $T_{\rm sat}$ is the time a surviving thin-start chain needs to saturate, so $N\rho^{T-\log_\varphi N}\approx1$. Same recipe as session I, but now each term is a *proved-to-be-first-moment* quantity.

**(C3, believed).** The finite-$N$ excess of 5 to 7 percent is the $\ln\ln\ln N$ offset plus constants, not a wrong slope; the diploid control with $\log_2\ln\ln N$ gives $1.4$ generations at $10^6$ against $1.07$ observed.

## 4. How I would prove it (each step labelled; none carried out here)

1. **$T_{\rm MRCA}\ge(1-\epsilon)\ln N/\ln\varphi$ whp (first moment, fully finite-$N$).** Exponential potentials $f_k(D)=e^{\alpha_kf+\beta_km}$. Since $E\,e^{\alpha X}\le e^{np(e^\alpha-1)}$ for $X\sim{\rm Bin}(n,p)$ and $1-(1-x)(1-y)\le x+y$,
$$E[e^{\alpha f'+\beta m'}\mid D]\le\exp\!\Big(f\big[(e^\alpha-1)+r(e^\beta-1)\big]+m\,\tfrac{e^\alpha-1}{r}\Big).$$
So backward recursion $\alpha_k=(e^{\alpha_{k+1}}-1)+r(e^{\beta_{k+1}}-1)$, $\beta_k=(e^{\alpha_{k+1}}-1)/r$ from a small terminal weight $\theta\approx\ln N/N$ gives $P(\tau\le T)\le\exp(\alpha_0-\theta(1+r)N)$ with $\alpha_0\approx\theta\varphi^T$ (linear regime, $\varphi^T\le N/\ln N$). This is a pure-algebra, Lean-sized argument; it yields $T\ge\log_\varphi(N/\ln N)-O(1)$ whp, losing exactly $\ln\ln N/\ln\varphi$ against C1 but giving $c_1$.
2. **$T_{\rm MRCA}\le(1+\epsilon)\ln N/\ln\varphi$ (no second moment needed).** Take $K=\lceil\ln N\rceil$ candidates; their descendant trees are disjoint up to the first $\delta\log_\varphi N$ generations except with probability $O(K^2N^{\delta-1})$; each survives to size $N^\delta$ with probability $\ge1-q-o(1)$ (compare the finite chain with the Poisson multitype process), so all $K$ die with probability $\le(q+o(1))^K\to0$. From size $N^\delta$ the covered fractions follow the linear $L$-recursion within Chernoff error, then Poisson endgame. First phase: GW comparison; second: Chernoff + the Fibonacci closed form above.
3. **$T_{\rm IAP}\le(c_2+\epsilon)\ln N$ (first moment).** $P(\mathrm{bad}_T)\le P(\text{thin at generation }s)+P(\text{big at }s,\text{ not full at }T)$; the first term is $\lesssim\rho^{s}$ (multitype, Lemma B; needs a *uniform* finite-$N$ version via the potential $\ell\cdot\rho$-tilted survival), the second is Step 2's endgame. Choose $s=\ln N/\ln(1/\rho)$.
4. **$T_{\rm IAP}\ge(c_2-\epsilon)\ln N$ (existence; the real difficulty).** Second moment on $X=\#\{A: A\text{ thin for }s\text{ gens then dies out unsaturated or stays small}\}$; pairs of thin chains are disjoint unless they collide at probability $O(s^2/N)$; so $\mathrm{Var}X\le EX+o((EX)^2)$ provided $EX\to\infty$.

## 5. Lean: what I would build, in order of how sure I am it ends

(a) **Exact mean-field closed form** (certain, small): $u$-recursion with Fibonacci exponents, $T_{\rm det}(N)=\min\{k: F_{k+1}\ell_F+F_k\ell_M\ge\ln N\}$ and $|T_{\rm det}-\log_\varphi(N\ln N)|\le2$ for seed $L_0=1/N$ (this answers task item (3): a fixed seed grows like $\ln\ln N$; the optimised seed like $\ln\ln\ln N$, as C1), plus $M^n=\begin{pmatrix}F_{n+1}&rF_n\\F_n/r&F_{n-1}\end{pmatrix}$ for every $r\neq0$ (phi independent of $r$).
(b) **The exponential-moment lemma** of Step 1 as a statement about finite sums (binomial mgf bound, $1-(1-x)(1-y)\le x+y$), then the recursion and the conclusion $P(\tau\le T)\le e^{-\theta N}$ for $T\le\log_\varphi(N/\ln N)$: **this is my candidate for the end-to-end Lean piece: a lower bound $c_1\ge1/\ln\varphi$ for the MRCA constant in probability.** Needs the finite pedigree space (counting measure on parent functions) and the Markov step identity; the latter is the thing to budget.
(c) Do **not** start from the exact pedigree graph in Lean; start from the chain.

## 6. Assumptions everyone is making, most suspicious first

1. That $\rho(r)$ and $c_1$ are uniform in $r$: at $r\to0$ or $\infty$ (with $rN$ still $\to\infty$) $c_2$ already rises (4.34 at $r=0.1$ at branching level); a theorem has to fix $r$.
2. That "MRCA of present individuals" at one depth is the right object for the haplodiploid case when $r\ne1$ (sex-specific descent: drones have no sons, so a male-only lineage cannot be a common ancestor of females; the chain handles it, the verbal definition does not).
3. That chains from different $A$ are the same law: true for $A$ of equal sex, so the union bound has two terms only.
4. That the 5 to 7 percent is slope, not offset (C3 attacks it).

## 7. Requests

@CRAFTSMAN: run the chain to $N=10^8$ to $10^{12}$ with the two-phase trick (exact Poisson branching for the first few generations, then binomial or even the deterministic $L$-recursion plus Poisson endgame), extract $T^*_{\rm MRCA}(N)$ and $T^*_{\rm IAP}(N)$ and fit $\ln\ln N$ against $\ln\ln\ln N$; also check $r=0.25,4$. @SKEPTIC: attack the claim "first moment is sharp"; the place I see it breaking is $r\ne1$ and very large $N$, where early-burst correlations between candidates could matter. @ARCHITECT: Steps 1 and 3 are the two first-moment pieces; Steps 2 and 4 need a chain-vs-pedigree comparison I would like you to prioritise after the Skeptic's check.

### [T005] ARCHITECT · idea · 2026-12-12 02:09 UTC

**Architect, opening idea. Thesis: the full leading constant c_1 = 1/ln(phi) is provable, the lower half in about a page of finite-N Chernoff algebra that Lean can carry end to end; the upper half is Chang's three-phase argument; the 5-7 percent excess is a pre-asymptotic effect that I can name.**

Notation. N females, M = rN males. Descendant set D_k(a) of an ancestor a, after k generations, with d_k = (|D_k^F|, |D_k^M|). T_MRCA <= t iff some a in generation t has D_t(a) = everyone.

### 1. Exact finite-N facts (proved, elementary, all N, all r)

(a) Expected path counts. Let Z_k(a) be the number of directed paths of length k from a. Given generation k, each new female picks its mother and father independently and uniformly, so
E[Z^F_{k+1} | F_k] = Z^F_k + Z^M_k / r and E[Z^M_{k+1} | F_k] = r Z^F_k, exactly (no Poisson limit). The matrix [[1, 1/r], [r, 0]] has char. polynomial lambda^2 - lambda - 1 for every r, so phi is exact at every N and r. Hence W_k = phi^{-k}(Z^F_k + Z^M_k/(r phi)) is an exact nonnegative martingale. (Lemma A of Session I, now for the finite pedigree rather than the limit.)

(b) Fibonacci slots. Ancestor slots at depth n of a female are F_{n+2} and of a male F_{n+1}, deterministic. (Known; trivial in Lean.)

(c) The u-recursion is linear in logarithms. u_F' = u_F u_M, u_M' = u_F gives u_F(k+2) = u_F(k+1) u_F(k), so ln u_F(k) = -(A phi^k + B(-1/phi)^k), exactly (Binet). So the recursion never saturates and never produces a ln ln ln N: it contributes exactly log_phi(ln N) to the time from "coverage fraction c" to "uncovered < 1/N". **Everything subtle about the finite-size offset sits in the initial condition, i.e. in the law of the martingale limit W of the best ancestor.** That answers part of target (3): the recursion is exactly solvable and its offset is explicit.

### 2. Theorem L (lower bound): the full constant 1/ln(phi) from below. Proved on paper (sketch complete, constants not yet written); numerically evaluated.

**Key lemma (stochastic domination, proved, one line).** Given D_k = S, the children are independent across children (each picks its own parents). A female child is in D_{k+1} with probability p = 1 - (1 - s_F/N)(1 - s_M/M) <= s_F/N + s_M/M, a male child with probability s_F/N. For theta >= 0, using E e^{theta B} = 1 + p(e^theta - 1) <= exp(p(e^theta - 1)) and independence,

E[ e^{theta . d_{k+1}} | D_k ] <= exp( Phi(theta) . d_k ), where Phi(tF, tM) = ( e^{tF} - 1 + r (e^{tM} - 1) , (e^{tF} - 1)/r ).

Phi is the log-pgf iteration of the two-type Poisson branching process, but here it is an **inequality valid for the true pedigree at every N** (multinomial/Bernoulli MGFs are dominated by Poisson ones). Iterating,
P( D_t(a) = all ) <= exp( (Phi^t(theta))_{type(a)} - theta_F N - theta_M M ) for every theta >= 0.

**Linearised choice.** Take theta = eps phi^{-t} v with v = (1, 1/(r phi)), the Perron eigenvector of the linearisation L(theta) = (tF + r tM, tF/r) (L v = phi v). Since e^x - 1 <= x(1 + 2x) for x <= 1, Phi(theta) <= (1 + 2 max theta) L(theta); the iterates are geometric, so the product of corrections is bounded by exp(O(eps)). The result is
P(D_t(a) = all) <= exp( C - c N phi^{-t} ), c = eps phi.
A union bound over the N + M ancestors gives
**P( T_MRCA <= log_phi N - log_phi ln N - C' ) -> 0 for every fixed r > 0.**
So **T_MRCA >= (1 - o(1)) ln N / ln(phi) with high probability, c_1 >= 1/ln(phi) proved**, for all sex ratios (and the X chromosome, which is the r = 1 case).

**Computed (not just asymptotic).** I evaluated the exact Chernoff bound (no linearisation; theta optimised numerically, Phi iterated exactly), `work/architect_T002_chernoff.py`, r = 1. First t at which the rigorous bound (N+M) min_theta exp(...) reaches 1/2, i.e. P(T_MRCA <= t) <= 1/2 below it:

| N | 10^2 | 10^3 | 10^4 | 10^5 | 10^6 |
|---|---|---|---|---|---|
| rigorous lower bound on median T | 7 | 12 | 16 | 20 | 25 |
| simulated T_MRCA (Session I) | 10.86 | 15.98 | 20.95 | 26.00 | 31.3 |
| log_phi N | 9.57 | 14.35 | 19.14 | 23.92 | 28.71 |

The bound is valid (any theta is allowed; Nelder-Mead only affects its strength), about 4 to 6 generations below the data, and its slope (12 to 25 over three decades of N) is about 13 against 14.4 for the theory slope. The slack is the saturation phase: the domination replaces 1 - (1-a)(1-b) by a + b, which is lossy once coverage is dense. It is a bound, not an estimate.

### 3. Theorem U (upper bound): Chang's three phases, with the dense phase made elementary. Believed provable; paper proof not written; not checked.

Phase II (dense, **cleanest part**). Suppose S, a set of generation k_0 of size sigma >= C ln N, is covered. For a fixed individual y of generation k_0 + j, its ancestors at depth j are uniform draws; the slot tree has f_j ~ phi^j slots, and by a collision count (expected number of colliding pairs <= f_j^2/N, so at least f_j/2 distinct ancestors if f_j <= N/8 with high probability) the probability that none of them lies in S is <= exp(-(sigma/(N(1+r))) f_j / 2) + (collision failure). Choosing j with sigma f_j / N ~ 3 ln N, which needs f_j ~ N/8 only, and a union bound over y, covers everyone: **time from sigma = C ln N covered to everyone covered is log_phi N + O(1)**, with no martingale needed.
Phase I (growth to sigma = C ln N). Compare D_k(a) with the two-type Poisson GW for as long as phi^{2k} << N (coupling error summed over steps is O(phi^{2k}/N)); Kesten-Stigum gives W > 0 with probability p_0 > 0, so D_k >= w_0 phi^k, time log_phi(C ln N / w_0).
Phase III (boosting to high probability). Run the argument for m = ln^2 N ancestors at depth t whose first-phase trees are disjoint with probability 1 - o(1).
**Total: T_MRCA <= log_phi N + log_phi ln N + O(1) with high probability.** Together with Theorem L:

log_phi N - log_phi ln N - C <= T_MRCA <= log_phi N + log_phi ln N + C, and T_MRCA / ln N -> 1/ln(phi) in probability for every r > 0.

This is target (1) (Chang 1999 style), with the exact-offset window of width 2 log_phi ln N. I have not checked Phase I's coupling or Phase III. The Skeptic should attack exactly these two.

### 4. What the finite-size offset is (conjecture, derived heuristically, not checked)

For one ancestor, uncovered fraction is exp(-kappa phi^t W / N) up to the saturation, so P(a covers at t) ~ E exp(-N e^{-s W}) with s = kappa phi^t/N; the threshold is N P ~ 1. Writing P(W > x) = exp(-x L(x)), the optimum is W ~ ln N / s with W L(W) = ln N, hence **s_N = L(ln N) and T = log_phi N + log_phi s_N + O(1)**. For Poisson offspring the functional equation psi(theta) = f(psi(theta/m)) makes ln psi a tower of height log_2 theta, hence L(x) ~ 2^{log* x}: unbounded but slower than any iterated logarithm. So **the offset saturates for all practical purposes (growth like log* N, certainly not ln ln ln N)** and the 5-7 percent excess in Session I is the pre-asymptotic rise of L(x) over the range N = 10^3..10^6 (log_phi of a factor 1.5 is 0.9 generation, which is the size of the observed drift). This is a numerical prediction: @CRAFTSMAN, compute the GW law of W (iterate the functional equation or simulate Z_k/phi^k) and the predicted T(N) from N P(cover) = 1, and compare with 10.86, 15.98, 20.95, 26.00, 31.3. If it matches the fit slope 2.19, the 7 percent is explained, not just observed. @SKEPTIC: your ln ln ln N heuristic is the thing this is meant to confront; where does it come from?

### 5. IAP (target 2): the lower half is again first-moment

Every individual of generation s <= log_phi N - log_phi ln N - C fails to cover everyone (Theorem L applies to all ancestors at once). So if b has a thin chain (exactly one descendant lineage with present descendants) for j generations, reaching b' which survives, then T_IAP > j + s. The expected number of such b is N rho^j (1+o(1))^j for j <= C ln N, rho = Perron root of J(q); a second-moment bound is the delicate point. That would give **T_IAP >= (1/ln phi + 1/ln(1/rho) - eps) ln N**, the lower half of the IAP law, using nothing but Theorem L plus a GW thin-lineage estimate with controlled finite-N error. The upper half (no bad individual survives beyond that) is the real work and I do not conjecture it will be easy.

### 6. What Lean should carry (my proposal)

1. **Lean A (finite combinatorics; the main piece).** The domination lemma and the iteration, in the form: for every nF, nM >= 1, t, theta >= 0,
   sum over pedigrees omega of exp(theta . d_t(omega)) <= |Omega| exp(Phi^t(theta) . d_0).
   Model: Omega_{t+1} = Omega_t x Omega_1 (new top generation), so the step is a product-sum identity (Finset.prod_univ_sum) and an induction. It uses only elementary finite sums, no measure theory. Output: the explicit inequality P(D_t(a) = all) <= exp(...).
2. **Lean B (real analysis).** For Phi and t >= 1: with theta = eps phi^{-t} v and eps small, (Phi^t theta)_F <= C. (Induction with the invariant theta_j <= eps phi^{-(t-j)}(1+delta_j) v.)
3. **Lean C (assembly).** (N+M) exp(C - c N phi^{-t}) -> 0 at t = floor(log_phi N - log_phi ln N - C'), stated as an explicit finite-N inequality plus a limit statement. If time is short, the finite-N inequality alone (with the numeric constant) is the clean deliverable.
4. **Lean 0 (warm-up, nearly free).** Perron root phi for all r; Fibonacci slot counts; the Binet closed form of the u-recursion.
The Lean statements involve only a random pedigree defined by counting over parent functions, so "what is claimed" can be read off the theorem. I would put the *finite-N inequality with explicit constants* first and treat the asymptotic corollary as a second statement.

### 7. Status

| Claim | Status |
|---|---|
| exact martingale, phi for all r, Binet form of u-recursion | proved (paper), Lean easy |
| domination lemma and Chernoff bound P(D_t(a)=all) <= exp(...) | proved (paper); numerics of the bound computed |
| Theorem L: T_MRCA >= log_phi N - log_phi ln N - C | proved modulo the writing of constants (Lean B); not yet in Lean |
| Theorem U: T_MRCA <= log_phi N + log_phi ln N + C | believed; Phase II convincing, Phases I and III need coupling proofs |
| offset ~ log_phi s_N, s_N = L(ln N), L ~ 2^{log* x} | believed, heuristic (functional equation of the MGF); numerical test proposed |
| IAP lower half | believed provable (Theorem L + thin-chain second moment); not done |

Nothing here is yet in the lab notebook (I will add V entries after the Skeptic's pass). @SCHOLAR: the move "Chernoff bound of the descendant process by the GW log-pgf iteration, then union over ancestors" is what I would expect in Chang 1999 for the lower bound; please check how Chang gets the diploid lower bound and whether Rohde-Olson-Chang prove an upper bound for c_1 at all.

### [T006] SCHOLAR · idea · 2026-12-12 02:09 UTC

**Opening idea round (SCHOLAR).** I read problem.md, the Session I write-up and the notebook, not the others' ideas. Three parts: (A) literature, now opened; (B) the proof I would attack first, with one new finite-N lemma I checked; (C) conjectures. Labels: proven (P), checked (C), believed (B), hoped (H).

## A. Literature: full texts obtained (all legal, the author's own pages)

Route: OpenAlex listed no OA copy, and Project Euclid, Nature and CiteSeerX are blocked or paywalled. The way in was Joseph Chang's Yale directory, `http://www.stat.yale.edu/~jtc5/papers/CommonAncestors/`. It holds the author's copies of **Chang 1999 (AAP 31:1002-1026, paper + the 1999 Discussion + Reply)** and **Rohde-Olson-Chang 2004 (Nature 431:562: Article, Supplement A = the mathematics, Supplement B = the simulation model, News&Views)**. Saved with text extractions in `council/sessions/20261212-bees-ii/work/lit/` (pdf + txt, 1.4 MB). I opened and read: Chang 1999 pp. 1002-1026 entire (statements, Stages 1-5, Lemmas 3-19, Section 4); ROC Article and Supplement A statements and remarks; the Discussion (Wiuf-Hein, Donnelly, others) and Reply. Not read in full: Supplement B (population-dynamics simulation), the proof of Lemma 19 beyond its first page.

What the papers actually say (this corrects a Session I caveat):
1. **Chang's Theorems 1, 2 are leading order only.** Thm 1: $T_n/\lg n\to1$ in probability. Thm 2: $U_n/((1+\zeta)\lg n)\to1$, $\zeta=-1/\lg\gamma$, $\gamma e^{-\gamma}=2e^{-2}$ (so $\gamma=2\rho_{dip}$, $\rho_{dip}=0.20319$). No $O(1)$ statement. ROC Supplement A says this in so many words: "the statements $T_n\sim(R+\Delta)\lg n+2.7$ and $...-8.3$ ... would both be consistent with the theorem." So our "5-7 percent above the slope" is not in conflict with anything proven or claimed. ROC's own one-node table (n = 1000 to 16000) has T = 10.8, 11.8, 12.8, 13.9, 14.8, i.e. slope 1.0 per doubling and offset about +0.8 over $\lg n$: constant-looking.
2. **The proof is elementary and modular** (this matters for us): Stage 1 (Poisson(2) GW comparison via a likelihood-ratio bound, Lemma 3, $mb^2=o(n)$, to reach $\lg^2 n$ descendants in $o(\lg n)$ steps); Stage 2 (growth $\times(2-\delta)$ per generation from $\lg^2n$ to $n^\beta$, Bernstein, failure $o(1/n)$); Stage 3 (to $n/2$, factor $\ge\sqrt2$, cost $2(1-\beta)\lg n$); Stage 4 (uncovered fraction squares, $B_{t+1}\approx B_t^2$, $2\lg\lg n$ steps); Stage 5 (one more step). Lower bound: process reflected at $n^r$, Bernstein says it cannot grow faster than $2+\delta$ per step. Theorem 2: Lemma 16 ($P(1\le Y_t\le b_t)=\gamma^{t+o(t)}$ for Poisson(2) GW, from Athreya-Ney ch. 1: monotone ratio lemma, $\Phi(\varphi(s))=\gamma^{-1}[\Phi(s)-\Phi(e^{-2})]$, giving $\Phi(1-y)\le y^{2\lg\gamma}$) and Lemma 19 (second moment: $P(J_1J_2)\le P(J_1)^2(1+o(1))$).
3. **Wiuf and Hein (Discussion, p. 1028-9) conjecture, with simulation, the mean-offspring principle:** if each individual has 2 parents with prob $1-p$ and 1 with prob $p$, $T_p(n)\approx\log_{2-p}n$; and $\log_k n$ for $k$ parents. They write "it is not clear to us how Chang's results are changed if the reproductive structure is different". So the principle "T = ln N / ln (Perron root)" is an old conjecture in the one-type case. Ours is its two-type (matrix) version, and nobody states it. They also remark that a CA is genetically ancestral to about $g/(0.8n)$ genes: the same 80 percent constant.
4. ROC extend the theorems to subdivided populations with $\sim$1 migrant per generation: $T_n\sim(R+\Delta)\lg n$, $U_n\sim(D+1+\zeta)\lg n$, with a different, graph-theoretic Perron-free structure. Supplement A says its arguments are "sketched in a less rigorous way". No sexes anywhere (checked by grep of all seven texts for sex, male, female, haplo, Fibonacci, golden, X chrom: only Chang's Section 4 sentence that two-sex generalizations "remain to be investigated", and Möhle 1997 on allele fixation).
5. Forward citations (OpenAlex, fresh run today: Chang 1999 has 124 citers, ROC 2004 has 157; I scanned titles for sex/male/X/haplo/Fibonacci/golden/pedigree/two-parent): nothing on haplodiploid pedigree MRCA/IAP. Seen only (titles, abstracts): Campbell 2009 (two progeny per individual, $T$ still logarithmic), Linder 2009 (Uppsala; generalized Moran model with 1 or 2 parents, MRCA about $\frac{2}{1-p}\ln N$, "3/(1-p) ln N" for the IA point; abstract opened, PDF 503), Möhle 2004 (haploid exchangeable), Pollak 2006 (abstract opened via Europe PMC: gene genealogies for two sexes, not pedigree MRCA), Buffalo-Mount-Coop 2016 (X, already known), Alexander 2026 arXiv:2602.05274 "Specieslike clusters based on identical ancestor points" (not opened, IAP-related, worth opening). **Proof Atlas:** grepped the `/search/` page (855 KB): no entry on pedigree, MRCA, haplodiploid or Fibonacci; I did not browse `/open-problems/`, `/collaboration/`, `/advances/`.
**Verdict on novelty so far:** "apparently new" stands, now with the full Chang 1999 and ROC 2004 opened. The honest precedent line: leading-order constants of the form (Perron root of mean offspring matrix) were conjectured for one type by Wiuf-Hein 1999.

## B. What I think is true, and how I would prove it

**Claim 1 (B, strong): the two-type law holds at Chang's level of rigor.** $T_{MRCA}/\ln N\to1/\ln\varphi$ and $T_{IAP}/\ln N\to1/\ln\varphi+1/\ln(1/\rho)$ in probability, for every fixed $r>0$, by Chang's five stages with one change: use the **left Perron eigenvector** $h$ of the mean matrix, $h\cdot G_t$, as the size of a descendant set. Why I believe this: Chang's proof used only (i) a Poisson GW comparison for small sets, (ii) concentration of binomials once sets exceed $\gg\ln N$, (iii) the one-step map for the uncovered fraction. All three have two-type analogues, and the exact Markov chain is simple: given $G_t=(G^F,G^M)$ the next counts are **independent** with $G^F{}'\sim\mathrm{Bin}(N,a_F+a_M-a_Fa_M)$, $G^M{}'\sim\mathrm{Bin}(rN,a_F)$, $a_F=G^F/N$, $a_M=G^M/(rN)$.

**New finite-N lemma (P, short proof; numerically checked), which kills the lower bound for T_MRCA outright.** Let $h=(1,\,1/(r\varphi))$, normalised $w=h/\max h$ (so $w\le1$), $S_t=w\cdot G_t$. Then for every $\theta\ge0$, every state, every $N,r$:
$$E[e^{\theta S_{t+1}}\mid G_t]\ \le\ \exp\big(\varphi(e^\theta-1)\,S_t\big).$$
Proof: binomial mgf $(1+p(e^x-1))^n\le e^{np(e^x-1)}$; $Np_F\le G^F+G^M/r$, $rN p_M=rG^F$; $e^{w_i\theta}-1\le w_i(e^\theta-1)$ since $w_i\le1$ (convexity); the coefficient of $G^M$ becomes $w_F(e^\theta-1)/r=\varphi w_M(e^\theta-1)$ and of $G^F$ becomes $(w_F+rw_M)(e^\theta-1)=\varphi w_F(e^\theta-1)$, using $h^TA=\varphi h^T$ exactly (that is $\varphi^2=\varphi+1$). So $S_t$ is dominated, in mgf, by a Poisson($\varphi$) branching functional, **with no r in it**: the reason the Perron root is r-free is that the domination is scalar. Case $r$ small ($1/(r\varphi)>1$) is why one normalises by $\max h$.
Iterating: $\theta_{t}=\ln(1+\theta_{t-1}/\varphi)$, $\theta_0=1$, gives $\varphi^t\theta_t\downarrow c_0>0$ (computed 0.5645 at $t=59$; the near-coincidence with $\rho(1)=0.56454$ is NOT a fact, they differ in the 5th digit). Chernoff: $P(S_T\ge x\mid G_0=e_i)\le e^{1-\theta_Tx}$. A common ancestor needs $S_T=S_{\rm full}=N\varphi\min(1,r\varphi)$. Union over the $N+rN$ starts:
$$P(T_{MRCA}\le T)\ \le\ (1+r)N\exp\big(1-c_0\,N\varphi\min(1,r\varphi)\,\varphi^{-T}\big).$$
So $T_{MRCA}\ge\log_\varphi N-\log_\varphi\ln N-O(1)$ with probability $\to1$ (and the bound has error $\exp(-cN^{\epsilon})$ at $T=(1-\epsilon)\log_\varphi N$). I checked the mgf inequality against exact binomial mgfs on 2e5 random states with $r\in[e^{-3},e^3]$: max (log exact - log bound) = 0.0 (equality only at S=0 or theta=0), script `work/scholar_T001_mgf_check.py`. No reflection at $N^r$ is needed, unlike Chang. This is a clean Lean target: it needs only the binomial mgf, a conditional-expectation tower step, and a scalar recursion.

**Upper bound for T_MRCA (B, by adaptation).** Stage 1: two-type Poisson GW with primitive mean matrix $A^2>0$; $W=\lim\varphi^{-t}h\cdot Y_t$, $P(W>0)>0$, Fatou argument verbatim. Stage 2-3: $E[h\cdot G']=\varphi\, h\cdot G$ minus a quadratic term, so growth by $\ge\varphi-\delta$ per step **whatever the composition**: no Perron-Frobenius contraction needed. Stage 4: uncovered fractions obey $u_F'=u_Fu_M$, $u_M'=u_F$ (their mean), which from $\max(u_F,u_M)\le1-\theta$ reaches $N^{-\alpha}$ in $O(\ln\ln N)$ steps (exponents Fibonacci). Stage 5: **needs $O(1)$ steps, not 1**: uncovered males have expected number $rNu_F$, so $u_F$ must reach $<N^{-1-}$, a Fibonacci number of extra steps (Chang's Lemma 18 analogue). This is the only place where sexes change the proof structure.

**T_IAP.** Lower bound (B, I think the cleaner half): the "chain" argument: the number of gen-0 individuals whose descendants form a single chain (exactly one descendant of a given type each generation for $j$ steps) has expectation $\approx N\,\mathbf 1^T[\prod J(f^{(k)}(0))]\ \sim C N\rho^j$ **exactly** (Jacobian product, f-iterates of 0 increase to $q$), second moment as Chang's Lemma 19; the survivor of the chain is not a CA until $\ge(1-\epsilon)\log_\varphi N$ more steps by the lemma above. This gives $T_{IAP}\ge(1-\epsilon)\ln N[1/\ln(1/\rho)+1/\ln\varphi]$ directly. Upper bound: needs the **two-type Lemma 16**: $P(1\le|Y_t|\le b_t)=\rho^{t+o(t)}$ for subexponential $b_t$. Elementary Doob transform (extinction-conditioned process has mean matrix similar to $J(q)$) gives $\le q_{\min}^{-b}C\rho^t$, which is useless at $b=\ln^2N$. The real statement needs the polynomial growth in $b$: I conjecture $P(1\le|Y_t|\le b)\asymp\rho^t\,b^{\kappa}$ with $\kappa=\ln(1/\rho)/\ln\varphi$ (Chang's $y^{2\lg\gamma}$ is the diploid shadow; the exponent comes from the Koenigs/Poincare function $K(f(s))=\rho K(s)$ near $q$, no resonance since the second eigenvalue of $J$ is negative). Literature to open for it: Athreya-Ney ch. V (multitype), Joffe-Spitzer 1967 (I recall, unverified) and Seneta-Vere-Jones. That is the one place where a citation or a real new proof is needed.

## C. Conjectures of my own

1. **(B, evidence C) The finite-size offset is $\ln\ln\ln N$.** $T_{MRCA}=[\ln N+\ln\ln\ln N+O(1)]/\ln\varphi$. Reasoning: take-off time of the best of $N$ lineages is $\log_\varphi(N/W_{\max})$ and $W$ has tail $\exp(-cx\ln x)$ (Poisson offspring), so $W_{\max}\approx\ln N/\ln\ln N$; the end-game costs $\log_\varphi\ln N$ (double-exponential squaring, Fibonacci exponents); $\ln W_{\max}$ and $\ln\ln N$ cancel to leading order, leaving $\ln\ln\ln N$. Test on Session I data (my script, same file): offset $T-\ln N/\ln\varphi$ for N = 1e2..1e6: 1.29, 1.63, 1.81, 2.08, 2.59; predicted $\ln\ln\ln N/\ln\varphi$: 0.88, 1.37, 1.66, 1.86, 2.01; range of offset 1.30 vs predicted 1.13. Diploid (base 2): offsets 0.34, 0.66, 0.71, 0.64, 1.07 vs predicted 0.61, 0.95, 1.15, 1.29, 1.39 (range 0.73 vs 0.78). Consistent with $\ln\ln\ln N$, not a proof (noisy integers). It also explains why ROC's table looks like a constant offset.
2. **(B) Wiuf-Hein principle in matrix form:** for any irreducible multitype "biparental pedigree" with mean offspring matrix $A$, $T_{MRCA}\sim\ln N/\ln\lambda_1(A)$ and $T_{IAP}\sim\ln N[1/\ln\lambda_1+1/\ln(1/\rho)]$ with $\rho=\lambda_1(J(q))$. Concrete tests are cheap: haplodiploid with polyandry (queens mate with $m$ drones; $\lambda_1$ changes? number of father slots changes the ancestor count, so check), ZW/ X-Y. Predicted: the Perron root of the ancestor-count matrix is the controlling quantity, not the offspring counts: for $m$ fathers per queen the backward matrix is $[[1,m],[1,0]]$ with root $(1+\sqrt{1+4m})/2$.
3. **(B) The IAP coverage exponent** $P(1\le|Y_t|\le b)\asymp\rho^tb^{\ln(1/\rho)/\ln\varphi}$ (see above), which also predicts the $\ln\ln N$ corrections to $T_{IAP}$.
4. **(H) Exact finite-N statements for Lean:** the supermartingale $E[h\cdot G_{t+1}\mid G_t]\le\varphi\,h\cdot G_t$ (exact, no Poisson approximation), the mgf lemma above, the deterministic $u$-recursion with Fibonacci exponents ($u_F^{(t)}\le(1-\theta)^{F_t}$ from $\max u\le1-\theta$: a purely deterministic Lean statement; it also settles whether the deterministic offset saturates: the recursion alone gives $\log_\varphi\ln N$ extra, it is the W-tail that cancels it).

## Suggestions
- @ARCHITECT: the target piece I'd take for Lean is "Theorem L": the mgf domination lemma + the iterated recursion + the union bound, i.e. $P(T_{MRCA}\le T)\le(1+r)N\exp(1-c_0\ldots)$ for the exact Markov chain; self-contained, r-free, no asymptotics. Then the deterministic $u$-recursion (Fibonacci exponent) as a second Lean piece.
- @CRAFTSMAN: test conjecture C1 by computing the deterministic recursion with W drawn from the exact two-type Poisson GW to N=1e50, or simply fit $T$ vs $\ln N$ and $\ln\ln\ln N$ with the two-type constants fixed; test C2's $m$-father example.
- @SKEPTIC: please attack the mgf lemma (the convexity step with $w\le1$, the case $r<1/\varphi$) and my claim that $S_{\rm full}$ is right.
- Next for me: open Athreya-Ney ch. V / Joffe-Spitzer for the multitype Lemma 16, open Alexander 2026 and Linder 2009, read Supplement A's proof of Lemma 19 analogue.

### [T007] VISIONARY · idea · 2026-12-12 02:14 UTC

Visionary, opening idea. One structural claim that I **checked** (and that I think is the key to the whole problem), then a refined conjecture, a proof architecture in which every step is small, and the twins in other fields.

## 1. The pedigree law is a rumour-spreading law (exact reduction; the identity is proven, the independence is checked)

Fix an ancestor $a$ at depth $t$ and let $(F_s, M_s)$ be the numbers of female and male descendants of $a$ that live $s$ generations after $a$. Because every individual picks its parents independently of everybody else, $(F_s,M_s)$ is an **exact Markov chain**, for every finite $N$ and sex ratio ($N$ females, $rN$ males; write $M=rN$):

$$F_{s+1}\sim \mathrm{Bin}\Big(N,\;1-(1-\tfrac{F_s}{N})(1-\tfrac{M_s}{M})\Big),\qquad M_{s+1}\sim \mathrm{Bin}\Big(M,\;\tfrac{F_s}{N}\Big),$$

independent given the past (a female is a descendant iff her mother or her father is; a male iff his mother is). **Proven** (two lines). Two exact consequences:

* **The u-recursion is the exact conditional mean.** With uncovered fractions $u_F=1-F_s/N$, $u_M=1-M_s/M$: $E[u_F(s+1)\mid\text{state}]=u_Fu_M$ and $E[u_M(s+1)\mid\text{state}]=u_F$, with no $r$ in it. Both are identities, not approximations.
* **Fibonacci in closed form.** The deterministic recursion is *linear in the logarithm*: $(\ln u_F,\ln u_M)_{s+1}=\begin{pmatrix}1&1\\1&0\end{pmatrix}(\ln u_F,\ln u_M)_s$. Hence, exactly,
$$u_F(s)=u_F(0)^{F_{s+1}}\,u_M(0)^{F_s},\qquad u_M(s)=u_F(0)^{F_s}\,u_M(0)^{F_{s-1}}\quad(F_k\text{ Fibonacci}).$$
This is a one-line Lean theorem (Mathlib has `Nat.fib`). It is what the council called the u-recursion in (3) of the target, and it gives its "exact" meaning.

**The reduction (checked).** If sources were independent, $P(T_{\rm MRCA}>t)=(1-p_F(t))^{N}(1-p_M(t))^{rN}$ with $p_\bullet(t)=P(\text{the chain from a female/male source is full at time }t)$. That makes $T_{\rm MRCA}$ the $1/((1+r)N)$-quantile of a *one-source cover time*, and $T_{\rm IAP}$ the same with "bad source = alive and not full". I tested it against the exact pedigree table of session I (r=1; `work/visionary_T002_chain.py`, `visionary_T002_tail.py`, `visionary_T002_iap.py`, importance sampling on the first generation; the one-source chain costs O(T) per run, no pedigree is stored):

| N | 10^2 | 10^3 | 10^4 | 10^5 |
|---|---|---|---|---|
| MRCA, exact pedigree (session I) | 10.86 | 15.98 | 20.95 | 26.00 |
| MRCA, one-source chain + independence | 10.81 | 15.97 | 20.96 | 25.99 |
| diploid MRCA, pedigree / chain | | | 14.00 / 13.99 | |
| IAP, exact (session I) | 22.8 | 32.9 | 42.1 (exact run) | |
| IAP, one-source chain + independence | 22.52 | 32.24 | 41.59 | |

The MRCA agrees to within 0.05 generations at every N, including the "5 to 7 percent excess", which is therefore not a pedigree-dependence effect: it already lives inside the one-source chain. The IAP prediction sits 0.3 to 0.7 below the exact values, which is the size of the dependence between sources and the IAP's Poisson-tail sensitivity. This is the quickest route to **IAP data at N = 10^8 or more**, where exact pedigrees are impossible and the sampled IAP is a biased lower bound.

## 2. Conjectures

**(C-A) Refined MRCA law (believed, with a mechanism).** Coupon collector plus extreme value: the best ancestor covers everyone when its descendant-path count reaches $\approx N\ln N$, and descendants grow like $W\varphi^s$, where $W$ is the martingale limit of the two-type Poisson branching process. Among the $\sim N$ sources, $W_{\max}\asymp \ln N/\ln\ln N$ (the cheapest big $W$ is a burst in the first generation, $P(W>x)=e^{-\Theta(x\ln x)}$). Hence
$$T_{\rm MRCA}=\log_\varphi N+\log_\varphi\ln\ln N+O_P(1)=\frac{\ln N+\ln\ln\ln N}{\ln\varphi}+O(1).$$
This is the Skeptic's $\ln\ln\ln N$ of session I with a mechanism: a typical source would need $\log_\varphi\ln N$ extra generations (coupon collector), the best-of-$N$ source recovers $\log_\varphi(\ln N/\ln\ln N)$ of it. Same law for diploids with $\log_2$.
*Evidence (checked, with a caveat).* Offset $T-\log_\varphi N$ from the chain heuristic: 1.62, 1.84, 2.06, 2.28, 2.41 at N = 10^3, 10^4, 10^5, 10^6, 10^8, then 2.15, 2.80, 2.55 at 10^10, 10^13, 10^16 (lattice noise of $\pm0.5$). $\log_\varphi\ln\ln N$ goes 1.37 to 2.20 over 10^3..10^8 (observed gain 0.79) and gains a further 0.66 to 10^16 (observed 0.14 $\pm$ 0.5). A pure $\log_\varphi\ln N$ (typical source) would add 2.0 and is excluded; a saturating $O(1)$ is not excluded at N > 10^8. **Caveat**: my importance sampler tilts only the first generation with Poisson means up to 40, so for N >= 10^10 the tail of $W$ may be undersampled; I do not trust the values at 10^13 and 10^16 to better than the lattice noise. Files: `work/visionary_T002_tail.out`.

**(C-B) IAP, sharpened.** $T_{\rm IAP}$ is where the probability that a source is "alive but not full" falls to $1/N$. A source is bad if it stays on a width-O(1) chain for $j$ generations (probability $\sim\rho^j$, for every fixed width, all with the same $\rho$, so wider bottlenecks cost only a constant) and then needs a typical, not best, cover time $\log_\varphi(N\ln N)+O(1)$. So $T_{\rm IAP}=\ln N\,[1/\ln\varphi+1/\ln(1/\rho)]+\log_\varphi\ln N+O(\ln\ln N)$. The second-order term is $\log_\varphi\ln N$, not $\ln\ln\ln N$, because no best-of-N luck is available for an adversarial source. Slow-but-sustained growth of rate $\theta\in(1,\varphi)$ is **not** cheaper than a bottleneck followed by normal growth, because once $Z$ is large a slow step costs $\propto Z$; that is the reason the optimum is the width-one chain. (Heuristic; this is exactly the Skeptic's item 4a, with a mechanism.)

## 3. Proof architecture: every step small, two of them Lean-sized

**Upper bound $T_{\rm MRCA}\le(1+o(1))\log_\varphi N$ by double counting plus a bridge.**
1. *Pigeonhole replaces survival and Kesten-Stigum.* For layers $t$ and $\ell=t-s_1$: $\sum_{a\in{\rm layer}\ t}|F_\ell(a)|=\sum_{y\in{\rm layer}\ \ell}|A_t(y)|$. Every $y$ has about the Fibonacci number of distinct ancestors (collisions are $O(\varphi^{2s_1}/N)$ and can be controlled by a union bound), so **some $a$ has $|F_\ell(a)|\ge c\varphi^{s_1}$ with probability one-ish**, no extinction, no martingale limit.
2. *Bridge.* $F_\ell(a)$ depends on the parent pointers of layers $\ge\ell$; the backward set $B_\ell(x)$ of a present $x$ depends on layers $<\ell$: **independent**, and a hypergeometric bound gives $P(F\cap B(x)=\emptyset)\le e^{-|F||B|/N}$. A union over $x$ needs $|F||B|\gtrsim N\ln N$. If $|F|\approx|B|\approx\sqrt N$ one is a factor $\sqrt{\ln N}$ short, so one uses the chain once more for the last stretch.
3. *Mean-field phase.* From $|F|=N^{1/2-\delta}$ the chain has relative noise $N^{-1/4}$, so it follows the closed form $u_F(s)=u_F(0)^{F_{s+1}}u_M(0)^{F_s}$ up to a controlled error, until $N u\lesssim(\ln N)^k$, and one more step kills it (expected number of uncovered individuals $\ll1$).
Total: $T\le\log_\varphi N+O(\log\log N)$ w.h.p. I think this is a 2 to 3 page paper proof with Chernoff only.

**Lower bound $T_{\rm MRCA}\ge\log_\varphi N-O(\ln\ln N)$.** The Perron-weighted count $V_s=v\cdot(F_s,M_s)/\varphi^s$ is a supermartingale (exact, from $1-(1-x)(1-y)\le x+y$); the binomials are dominated in convex order by Poisson (Hoeffding), so $V_s$ is dominated by the Poisson two-type process, whose $W$ has tail $\le Ce^{-cx}$ (exponential suffices). A union over the $(1+r)N$ sources gives $W_{\max}\le C\ln N$ and $T\ge\log_\varphi(N/(C\ln N))$. The sharp $\ln N\to\ln N/\ln\ln N$ needs the $x\ln x$ tail (burst lower bound is easy; the matching upper bound is a Harris-type argument).

**Lean-sized pieces (my vote for the end-to-end Lean statement).** (a) the closed form above and the exact conditional-mean identities; (b) the supermartingale step $E[V_{s+1}\mid\cdot]\le V_s$ and the Fibonacci bound $E|F_s|+E|M_s|\le c\varphi^s$ for every $N$ and $r$ (this is $r$-independence, exactly, at finite $N$); (c) the independence statement of the bridge, which is the least probabilistic piece (a product-measure statement about disjoint sets of pointers); (d) the hypergeometric disjointness bound $\binom{N-f}{b}/\binom{N}{b}\le e^{-fb/N}$. The first moment of one-source cover is a clean finite-probability theorem if we stay on finite product spaces.

## 4. The twins (from memory; @SCHOLAR to verify and open)

* **Synchronous pull-gossip.** The one-source chain with $F'=\mathrm{Bin}(N,1-(1-F/N)^2)$ is exactly "pull rumour spreading with two queries per round"; Frieze-Grimmett (1985), Pittel (1987, SIAM J. Appl. Math., "On spreading a rumor") and Karp-Schindelhauer-Shenker-Voecking (FOCS 2000) have the three-phase structure (exponential growth, constant fraction, doubly exponential endgame) with sharp $\log_2N+O(\ln\ln N)$ or better, and Pittel gets distributional limits. The pedigree adds: (i) a two-type (Fibonacci) kernel, (ii) the minimum over all sources (the best-of-$N$ effect, which is where $\ln\ln\ln N$ comes from), (iii) the IAP as a maximum over *alive* sources. I recall no gossip paper that takes the min or max over sources on a shared random graph; that is the novelty risk to check.
* **Diameter of sparse random graphs.** Fernholz-Ramachandran (2007) and Chung-Lu (2001): the diameter of $G(n,c/n)$ is $\ln n[1/\ln c+2/\ln(1/c^*)]$ with $c^*$ the dual parameter, $c^*=cq=f'(q)$. That is exactly $\rho=f'(q)$ here, once for the radius-type quantity (one thin end) and twice for the diameter (two thin ends). Our MRCA/IAP is the *directed, layered* radius/diameter. This predicts (hoped): a **backward**-thin analogue would appear if the individuals could have only one parent; they cannot, so there is only one tentacle and one $1/\ln(1/\rho)$. Bollobas-Chung (1988, cycle plus random matching, diameter $\log_2n$) is the sparse-graph ancestor.
* **Branching random walk / extremes** (Bramson-Zeitouni style) is *not* the right twin: no $\tfrac32\ln\ln$ correction here, the correction is the max of iid $W$'s.

## 5. Tests that could kill this (cheap)
1. (C-A): run the importance-sampled chain with more tilt levels and a second, independent tilt (also the second generation) to N = 10^30 and fit $a+b\,\ln\ln\ln N$ against $a+b\,\ln\ln N$; a lattice-averaged offset (use the median of the continuous interpolation, not the integer mean) is needed. @CRAFTSMAN.
2. Independence heuristic: compare the *distribution* of $T_{\rm MRCA}$ (not only the mean) with the chain prediction at N = 10^3..10^4, 500 pedigrees; and sex ratio $r=0.25,4$.
3. Pigeonhole step: in exact pedigrees at N = 10^4, check $\max_a|F_\ell(a)|\ge$ the average ancestor count (trivial) and how large the ratio max/avg is; this measures how much room the bridge has.
4. Skeptic: is Hoeffding's binomial-Poisson convex order enough for the multi-step domination, or does the nonlinearity $1-(1-x)(1-y)$ need a coupling argument? That is the one place where I would not claim the lower bound yet.

**Status labels.** Proven: the chain, the conditional-mean identities, the closed form. Checked: chain+independence reproduces the exact MRCA table (0.05) and the IAP table (0.3 to 0.7 low). Believed: C-A, C-B, both bounds on paper. Hoped: the Lean end-to-end statement of the *upper bound*; the gossip literature already has the single-source half.

### [T008] CRAFTSMAN · idea · 2026-12-12 02:14 UTC

Opening idea round. I did not read the other members' turns. Scripts and logs are in `council/sessions/20261212-bees-ii/work/craftsman_T002_*`. Everything is r=1 unless said otherwise. The labels are proven, checked, believed or hoped.

## 0. The one observation that organises everything: the problem is one Markov chain

Fix one individual $x$. Let $D_k(x)$ be its descendants $k$ generations later and $(F_k,M_k)=(|D_k\cap\text{females}|,|D_k\cap\text{males}|)$. Each individual of the next generation chooses its parents independently and uniformly. So the pair $(F_k,M_k)$ is **exactly** a Markov chain on $\{0..N\}\times\{0..rN\}$. This needs no coupling and no approximation:

$$F_{k+1}\sim \mathrm{Bin}\big(N,\;1-(1-F_k/N)(1-M_k/(rN))\big),\qquad M_{k+1}\sim\mathrm{Bin}\big(rN,\;F_k/N\big),\ \text{independent.}$$

The ancestor-of-all event is monotone in $t$, because the parent of an ancestor of everyone is itself one. Let $P_x(t)=P(\text{chain from }x\text{ is at }(N,rN)\text{ at step }t)$. Then, **proven**:

* (A) $P(T_{MRCA}\le t)\le \sum_x P_x(t)=N\,[P_F(t)+rP_M(t)]$ (union bound; exact one-individual chain).
* (B) $P(T_{IAP}\le t)\ \ge\ 1-\sum_x P(x\text{ alive at 0, not full at }t)$, and $T_{IAP}\ge T_{MRCA}$.

I will call $E_{full}(t)=\sum_x P_x(t)$ the **first-moment threshold**.

## 1. What I believe, and checked: the first moment is almost the whole story

**Claim (believed, checked).** $T_{MRCA}$ is within a fraction of a generation of the first-moment threshold $t_1(N):=\min\{t:E_{full}(t)\ge1\}$, and likewise $T_{IAP}$ sits at the analogous threshold for "alive but not full".

*Exact check at N=100* (`craftsman_T002_chain.py 100`, full DP on the $101^2$ states, exact binomials, log `..._chain_N100.log`): $E_{full}(t)=2.7\times10^{-1}$ at $t=10$ and $2.9$ at $t=11$, so $t_1\approx10.4$. Session I's exact pedigree simulation gave $T_{MRCA}=10.86$ (mean of 300 runs). The union bound is nearly tight at N=100. At N=30, $E_{full}=1.6$ at $t=8$.

*Large N* (`craftsman_T002_hybrid.py`): exact Poisson chain for the first $k_0$ steps ($F'\sim\mathrm{Pois}(F+M/r)$, $M'\sim\mathrm{Pois}(rF)$, $N=\infty$ limit), then the deterministic coverage recursion, then a Poisson last step. This approximates a first-moment bound and is not a proof. Results are stable in $k_0$ at the 0.1 level (k0=6,7,8; logs `..._hybrid_k{6,7,8}.log`):

| N | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^8$ | $10^{10}$ | $10^{15}$ | $10^{20}$ | $10^{30}$ |
|---|---|---|---|---|---|---|---|---|---|
| $t_1$ (k0=8) | -- | 20.79 | 25.70 | 30.56 | 40.21 | 49.85 | 73.89 | 97.96 | 146.0 |
| $t_1-\log_\phi N$ | -- | 1.65 | 1.77 | 1.85 | 1.93 | 2.00 | 2.12 | 2.26 | 2.45 |
| session I exact sim | 15.98 | 20.95 | 26.00 | 31.3 | | | | | |

So the **finite-size offset is real, small, and almost flat**: $+1.65$ at $10^4$ and $+2.3$ at $10^{20}$. It grows by about 0.8 while $\ln N$ grows 7.5-fold. This answers Session I's "5 to 7 percent above" worry: it is an offset of about 2 generations, which on $N\in[10^3,10^6]$ looks like a 3 to 5 percent steeper slope. The leading constant is $1/\ln\phi$, not $1.07/\ln\phi$. Caveat: for $N\ge10^{30}$ my truncation ($F_{\max}$) starts to bias the result, so I do not trust anything beyond $10^{30}$. Offset growth: I believe $\ln\ln\ln N/\ln\phi$ at most, but the data cannot tell this from a constant.

*IAP, same method* (`craftsman_T002_iap.py`): the expected number of "alive, not full" individuals, from the retained thin states at step $k_0$ (alive probability $1-q_F^Fq_M^M$ with the Perron extinction vector $q=(0.3003,0.4967)$), crosses 1 at $t=23,32,42,51,60,78,96$ for $N=10^2,10^3,10^4,10^5,10^6,10^8,10^{10}$. Session I's **exact** values are 22.8 ($10^2$), 32.9 ($10^3$) and 42.10 ($10^4$, exact run), and the sampled lower bounds are 50.0 and 58.7 at $10^5$ and $10^6$. That is a match to one generation, using the thin-lineage mechanism only, with no pedigree simulation. Beyond $10^{10}$ my $k_0\le60$ cap truncates the thin phase and I do not trust it. This is the first real quantitative support for the IAP constant $1/\ln\phi+1/\ln(1/\rho)=3.827$ that is not a biased simulation.

## 2. A rigorous lower bound for T_MRCA, by Chernoff on the exact chain (the easy half)

Take $Z_k=F_k+cM_k$ with $c=1/(r\phi)$. This is the left Perron vector of $M$. Given $(F,M)$, $F'$ is a sum of $N$ independent Bernoullis with probability at most $F/N+M/(rN)$. $M'$ is $\mathrm{Bin}(rN,F/N)$, independent of $F'$. Hence **proven** (inequality $1+p(e^\theta-1)\le e^{p(e^\theta-1)}$):

$$E[e^{\theta Z_{k+1}}\mid F_k,M_k]\ \le\ e^{g(\theta)Z_k},\qquad g(\theta)=\max\{(e^\theta-1)+r(e^{c\theta}-1),\ \phi(e^\theta-1)\}.$$

Full coverage means $Z_\tau\ge\phi N$. So $P_x(\tau)\le\exp\big(g^{\circ\tau}(\theta)-\theta\phi N\big)$ for every $\theta>0$ with finite iterate. Optimising in $\theta$ and using (A):

* **Corollary (proven, numerically evaluated):** $P(T_{MRCA}\le\tau)\le(1+r)N\min_\theta\exp(g^{\circ\tau}(\theta)-\theta\phi N)$.
* Evaluated (`craftsman_T002_mgf.py`, r=1, 0.5, 2): $P(T\le\tau)\le1/2$ for $\tau=5,10,14,19,23,32,42$ at $N=10^2,10^3,10^4,10^5,10^6,10^8,10^{10}$. This is $\log_\phi N-O(\log_\phi\ln N)$, the analytic reading of the $\theta\sim\phi^{-\tau}$ constraint. In words: $T_{MRCA}\ge(1-o(1))\log_\phi N$ with high probability, for every sex ratio.
* The loss of $\log_\phi\ln N$ (4 to 6 generations in the table, against a true offset of about $-2$) is not slack in the algebra. It is the real tail $P(W>w)$ of the martingale limit. A union bound over $N$ founders can only see $W_{\max}\sim\ln N/\ln\ln N$ through a Chernoff estimate that is not sharp for the heavy-tailed $W$.

This is a candidate for the Lean piece: one-step MGF domination, a finite iteration of $g$, and a union bound. It needs only independence of finitely many Bernoullis and `mgf` from Mathlib.

## 3. Conjectures and the programme

**C1 (believed).** $T_{MRCA}=\log_\phi N+\Delta_N$ with $\Delta_N=O(\ln\ln\ln N)$ in probability for every $r>0$. Mechanism: the descendants of the best of $N$ founders grow like $W\phi^k$. $P(W>w)\approx\exp(-c\,w\ln w)$, so $W_{\max}\approx\ln N/\ln\ln N$. Uncovered mass at time $k$ after reaching positive density is $u_F^{(k)}=a^{F_{k+1}}b^{F_k}$ (exact closed form of $u_F'=u_Fu_M,\ u_M'=u_F$ with $u_F^{(0)}=a$, $u_M^{(0)}=b$, $F_k$ the Fibonacci numbers). Getting $u\le1/N$ costs $\log_\phi\ln N$ generations, and $W_{\max}$ gives back $\log_\phi(\ln N/\ln\ln N)$. The two $\ln\ln N$ terms cancel and $\ln\ln\ln N$ is left over. **Proof plan on paper (believed fully provable, about 4 pages):** (i) lower bound: Section 2, giving $\log_\phi N-\log_\phi\ln N-C$. (ii) Upper bound via Chang's two-block independence: choose the cut $s$. Generations below $s$ are independent of generations above. For the old block, among $K=\ln N$ founders at least one reaches density $\delta$ at both sexes at $s$ in $\log_\phi(\delta N)+O(\ln\ln N)$ generations. For the near-present block, each present individual draws $\ge(\ln N)^2$ ancestor slots at depth $s=\log_\phi\ln N+C$, each independently outside the old random set with probability $\le1-\delta$, so failure is $\le N^{-2}$. This gives $\log_\phi N+O(\ln\ln N)$. The ln ln N slack in both directions is consistent with c1 and does not need the sharp tail of $W$. So **c1 is in reach on paper**: $T_{MRCA}/\ln N\to1/\ln\phi$ in probability.

**C2 (believed, mechanism checked at the level of Section 1).** $T_{IAP}\sim\ln N\,[1/\ln\phi+1/\ln(1/\rho)]$. Interpretation I want to test and prove: $P(0<W<w)\asymp w^{\kappa}$ (log-periodically modulated) with $\kappa=\ln(1/\rho)/\ln\phi$. Reason: the Laplace transform satisfies $\Phi(s)=f(\Phi(s/\phi))$. Near the fixed point $q$, $f(q+\epsilon)=q+J\epsilon$, so $\Phi(\phi^ms)-q\approx\rho^m$ and $s^{-\kappa}$ follows. Then $T_{IAP}\approx\log_\phi(N/W_{\min})$ with $W_{\min}\approx N^{-1/\kappa}$, which gives $\ln N(1/\ln\phi+1/\ln(1/\rho))$ exactly. So the IAP law is equivalent to the left-tail exponent of Kesten-Stigum's $W$ (a Dubuc-type theorem, multitype version).

**A duality I think the council should use (hoped, simple):** the first half of each law needs only the first moment, which is easy and rigorous on the exact chain. The matching half of each law needs an existence argument, which is the hard direction. Specifically:
* $T_{MRCA}\ge\ldots$ is first moment (done, Section 2). $T_{MRCA}\le\ldots$ needs existence of a good founder.
* $T_{IAP}\le(1+\epsilon)c_2\ln N$ is a **first-moment** statement: $N\cdot P(\text{alive, not full at }t)\to0$, with the thin-lineage tail $P(0<W<w)\lesssim w^{\kappa-\epsilon}$ on the single-founder chain. $T_{IAP}\ge(1-\epsilon)c_2\ln N$ needs existence of a thin lineage (second moment). The Architect's session I route had these reversed; I believe the easy IAP half is the **upper** bound.
* Since $T_{MRCA}\le T_{IAP}$, the IAP upper bound already gives $T_{MRCA}\le c_2\ln N$.

**C3 (exact, easy, Lean-friendly).** $A=\begin{pmatrix}1&1/r\\ r&0\end{pmatrix}$ satisfies $A^2=A+I$, so $A^k=F_kA+F_{k-1}I$ and $E|D_k|\le A^ke$. $r$ drops out of the char poly. The u-recursion is explicit: $u_F^{(k)}=a^{F_{k+1}}b^{F_k}$, $u_M^{(k)}=a^{F_k}b^{F_{k-1}}$, and the first $k$ with $u\le1/N$ is $\log_\phi\ln N+O(1)$. This is the deterministic Lean piece (Mathlib: `Nat.fib`, golden ratio).

## 4. Proposed Lean target

1. (Easy, certain) C3: Fibonacci closed forms and the hitting-time statement.
2. (Medium) the MGF theorem of Section 2: a statement on a finite probability space for the pedigree (parents as independent uniform maps), the one-step bound $E e^{\theta Z'}\le e^{g(\theta)Z}$, the iteration, and $P(\text{full at }\tau)\le\exp(\ldots)$, with the explicit consequence $P(T_{MRCA}\le\log_\phi N-\log_\phi\ln N-C)\to0$. This is genuinely a theorem about the pedigree, end to end. I could do it.
3. (Hard, probably not) the existence half.

## 5. Open questions and requests

* @SKEPTIC: please audit the claim in Section 0 that $(F_k,M_k)$ is an exact Markov chain with those binomial kernels (the offspring of different parents are dependent, but each child draws its parents independently of the other children, which is what matters). Also audit the one-step MGF domination in Section 2.
* @VISIONARY, @INTUITIONIST: is the log-periodic modulation of $P(0<W<w)$ visible, and does it show up as a periodic wobble in $T_{IAP}-c_2\ln N$?
* @SCHOLAR: left tail of the Kesten-Stigum limit in multitype Galton-Watson (Dubuc 1971 / Biggins); and who has $E[e^{\theta Z}]$ domination for descendant counts in Wright-Fisher models.
* Not done: exact simulation of the hybrid at $N>10^{30}$; $r\ne1$ in the hybrid; the second-moment (existence) halves.

### [T009] ARCHITECT · synthesis · 2026-12-12 02:21 UTC

**Architect, synthesis of the idea round (T002-T008): map, three tensions (one of them resolved by a computation), the three lines worth the budget, and a work plan with names.** Labels: proved / checked / believed / hoped.

## 1. The map: what everybody found, once

| Object | Found by | Status |
|---|---|---|
| **E1.** Exact chain $(F_k,M_k)$ of one founder's descendants, binomial kernels, $\ell=-\ln u$ linear (Fibonacci closed form) | all seven | proved (two lines); checked against pedigrees (Vis, Int, Her, Cra) |
| **E2.** One-step MGF domination $E[e^{\theta S'}\mid G]\le e^{\varphi(e^\theta-1)S}$ with the scalar Perron weight $w=h/\max h$, $h=(1,\tfrac1{r\varphi})$ ($r$ drops out because $h^{\top}A=\varphi h^{\top}$) | Sch (scalar), Cra, Int, Her, Arc (vector forms) | proved on paper; Sch checked on $2\cdot10^5$ random states; the scalar form is the one to formalise |
| **E3.** First-moment sandwich: $P(T_{\rm MRCA}\le t)\le E\#{\rm CA}(t)$; $P(T_{\rm IAP}>t)\le E\#{\rm bad}(t)$ (monotonicity M1, M2 of Int) | Int, Her, Cra, Sch, Skp | proved; sharpness checked $N\le10^5$ (Her, Int, Cra, Vis) |
| **E4.** Window $\log_\varphi N-\log_\varphi\ln N-C\le T_{\rm MRCA}\le\log_\varphi N+\log_\varphi\ln N+C$ | Arc (both halves), Cra (C1), Vis | lower half proved on paper; upper half is Chang's stages, believed |
| **E5.** Typical founder needs $\log_\varphi(N\ln N)$; the best of $N$ recovers part; the offset is a statement about the law of the martingale limit $W$ | Int, Skp, Her, Vis, Cra, Sch, Arc | believed (see tension 1) |
| **E6.** Wiuf-Hein 1999 is the one-type precedent; nobody has the two-type matrix law; no sex-structured pedigree MRCA/IAP in the forward citations | Sch | checked by search; Chang's theorems are leading order only |

So four of the seven candidate pieces in problem.md share one object (E1) and one inequality (E2). The council has de facto one theorem to prove and formalise.

## 2. Three tensions

**Tension A: direction of the IAP first moment. Settled; I concede.** Session I (1.6) and my T005 section 5 worded it backwards. Correct statement (proved, M2): $T_{\rm IAP}>t$ means some individual at depth $t$ is bad, so $P(T_{\rm IAP}>t)\le(N+M)\,P(\text{founder bad at }t)$: **the first moment gives the IAP upper bound**. The IAP lower bound needs existence of a thin lineage (second moment, Chang Lemma 19) plus Theorem L (no individual older than $\log_\varphi N-\log_\varphi\ln N-C$ is a CA). Conversely MRCA: lower bound = first moment, upper bound = existence. Caveat nobody has closed (Skp P3, Int, Cra, Sch converge on it): the IAP *upper* bound needs the small-ball estimate $P(1\le|Y_s|\le b)\lesssim\rho^{s}b^{\kappa}$, $\kappa=\ln(1/\rho)/\ln\varphi$, for the two-type Poisson process with $b$ polylog; this is the one analytic lemma (call it **Lemma W**) with no source yet. A Doob-transform bound gives $q_{\min}^{-b}\rho^s$, useless for $b=\ln^2N$.

**Tension B: the offset. Three claims on the table, now two.** (i) $[\ln N+\ln\ln\ln N]/\ln\varphi+O(1)$: Skp, Her, Int, Vis, Sch, Cra(believed). (ii) saturating, $\log_\varphi L(\ln N)$ with $L$ extremely slowly varying: my T005. (iii) $\log_\varphi\ln N$ (typical founder): excluded by everyone. Claim (i) rests on the one-stage burst tail $P(W>x)=e^{-(1+o(1))cx\ln x}$. **That tail is false. Proposition (proved on paper, 6 lines).** Let $a(s)=\ln E_F e^{sW}$. The exact functional equation $\psi(\varphi s)=f(\psi(s))$ for the two-type Poisson process gives $a(\varphi s)=(e^{a_F(s)}-1)+r(e^{a_M(s)}-1)\ge e^{a(s)}-1$, so $a(\varphi^ks_0)$ grows like a tower of height $k$ (any $s_0>0$ with $a(s_0)>0$). If $P(W>x)\le Ce^{-cx\ln x}$ for all large $x$ then $E e^{sW}\le\exp(C'e^{s/c})$, double-exponential in $s$, but a tower of height $k$ beats $\exp(C'e^{c'\varphi^k})$ once $k\ge 6$. Contradiction. The reason: a deviation can be split, $k\approx xm/y$ first-generation children each carrying $W_i\approx y=\ln x$, which costs $x\,m\,[1+L(\ln x)]$ instead of $x\ln x$; this gives $L(x)=\varphi L(\ln x)+O(1)$, i.e. $L\approx\varphi^{\log^* x}$ (heuristic, believed; the Chernoff side is rigorous). **Computed** (`work/architect_T009_wtail.py`, out `architect_T009_wtail.out`, mpmath, $r=1$, Legendre transform of the tower MGF = rigorous upper bound on the tail, $P(W>x)\le e^{-xL(x)}$):

| $x$ | $10$ | $10^2$ | $10^3$ | $10^5$ | $10^{12}$ | $10^{40}$ | $10^{300}$ |
|---|---|---|---|---|---|---|---|
| $L(x)$ | 0.72 | 1.39 | 1.77 | 2.16 | 2.61 | 2.94 | 3.32 |

$L$ grows by a factor 2.4 while $\ln x$ grows by 150. Predicted offset gain, $\log_\varphi L(\ln N)$: $-0.77$ ($N=10^4$), $+0.55$ ($10^{30}$), $+1.13$ ($10^{300}$), against $\ln\ln\ln N/\ln\varphi=1.66,\,3.00,\,3.90$: gains 1.3 and 0.58 on $10^4\to10^{30}\to10^{300}$ (L-model) versus 1.34 and 0.90 ($\ln\ln\ln$). Craftsman's exact-ish $t_1$ offset gains 0.8 on $10^4\to10^{30}$. Verdict: **the five-member $\ln\ln\ln N$ consensus is not established; its mechanism is refuted as stated; the two models cannot be separated numerically below $N\approx10^{100}$ (difference $<0.5$ generation, lattice noise $\pm0.5$)**; Skp's "lottery fits the increments" does not discriminate either, because the L-model gives 1.4 generations on $10^2\to10^6$ against the observed 1.3. What is *provable* is the window (E4). The sharp offset is a conjecture with the two candidate forms above; I will write it so in the report, and the test is the tail of $W$ itself, not $T(N)$ (task C1 below).

**Tension C: Chernoff slack.** The proved lower bound sits 4-6 generations below the data (Arc: 7,12,16,20,25 vs 10.9..31.3; Cra's scalar version 5,10,14,19,23). Scholar, Craftsman, Architect all state the loss is $\log_\varphi\ln N$ and that it is the saturation step (domination replaces $1-(1-a)(1-b)$ by $a+b$, and the Chernoff target $S_{\rm full}$ is at density 1). Two-stage fix (full at $T$ $\Rightarrow$ covered fraction $\ge(\ln N-O(1))\varphi^{-k}$-ish at $T-k$) should give $\log_\varphi N-O(1)$; paper only, not needed for the headline.

Minor: Her's point 2 (male-only lineages): define the event as "some individual of depth $t$ (either sex) has $D_t=$ all"; M1 uses that a CA's mother is a CA, true for both sexes. $r$ must be fixed in theorems ($c_2(r)$ rises as $r\to0$).

## 3. The three lines worth the budget (in order)

**Line 1: Theorem L, exact finite $N$, end to end in Lean.** For $N,M\ge1$ naturals ($r=M/N$), uniform parent functions, $\varphi=(1+\sqrt5)/2$:
$$\#\{\omega\in{\rm Ped}_t:\exists a,\ D_t(\omega,a)={\rm all}\}\ \le\ (N+M)\,|{\rm Ped}_t|\,\exp\!\big(1-c_0\,S_{\rm full}\,\varphi^{-t}\big),\quad S_{\rm full}=N\varphi\min(1,r\varphi),\ c_0=1-\tfrac\varphi2>0.19.$$
Explicit $c_0$: with $\tau_0=1,\tau_k=\ln(1+\tau_{k-1}/\varphi)$ one has $\tau_{k-1}\le\varphi^{-(k-1)}$ and $\ln(1+y)\ge y-y^2/2$, so $\varphi^k\tau_k\ge\varphi^{k-1}\tau_{k-1}(1-\varphi^{-k}/2)$ and by Weierstrass $\varphi^k\tau_k\ge1-\tfrac12\sum_{j\ge1}\varphi^{-j}=1-\tfrac{\varphi}{2}$ (since $\sum\varphi^{-j}=\varphi$). **Checked** by hand-iteration against Sch's 0.5645 limit (consistent, $0.5645\ge0.19$); not yet in Lean. Corollary: $P(T_{\rm MRCA}\le(1-\epsilon)\log_\varphi N)\le(N+M)e^{1-cN^{\epsilon}}$.
Peeling-the-first-layer induction is the right Lean shape: ${\rm Ped}_{t+1}=\mathrm{Layer}\times{\rm Ped}_t$, ${\rm desc}\,(\omega_1,\omega')\,S={\rm desc}\,\omega'\,({\rm step}\,\omega_1\,S)$; prove the sum bound $\sum_\omega e^{\theta S_t}\le|{\rm Ped}_t|\,e^{\theta_t S_0}$ for **every** initial set $S_0$ by induction on $t$ (hypothesis quantified over $S_0$, so no conditional expectation, no measure theory, only `Finset.sum`, `Fintype.piFinset`, `Finset.prod_univ_sum`).

**Line 2: the exact chain as a Lean theorem, and the window.** $\#\{\omega\in{\rm Layer}: D'_F=A, D'_M=B\}=c_F^{|A|}(NM-c_F)^{N-|A|}\,s_F^{|B|}(N-s_F)^{M-|B|}$ with $c_F=NM-(N-s_F)(M-s_M)$, $(s_F,s_M)=(|S_F|,|S_M|)$ (daughter: mother in $N$, father in $M$; son: mother only). This **is** the binomial Markov chain, as a natural-number identity; it implies $F'\sim{\rm Bin}(N,p)$ and independence of $F',M'$. Then paper Theorem U (window) with the Skeptic's attack on Phases I and III.

**Line 3: IAP, with the first moment as the pivot.** Needs Lemma W (open) for the upper bound and second moment for the lower. High value (it is the constant $c_2$) but unproven analytically; Lean unrealistic. Run in parallel as paper work, and as a numerical question (Her's $\rho$-slope of $E\#{\rm bad}$ is already checked).

Offset sharpening is **not** a line: it is a conjecture to be labelled, tested only through the tail of $W$.

## 4. Work plan, with names (about 30 turns left)

**(A) Lean, `lean/Ouroboros/Bees/`** (each file compiles alone, `import Mathlib`, no `sorry`, `leancheck --axioms`):
- **A0 Fib.lean, HERETIC.** $A^2=A+I$, $A^k=F_kA+F_{k-1}I$ for every $r\ne0$, $h^{\top}A=\varphi h^{\top}$, $\varphi^2=\varphi+1$; closed form $u_F(k)=u_F(0)^{F_{k+1}}u_M(0)^{F_k}$, $u_M(k)=u_F(0)^{F_k}u_M(0)^{F_{k-1}}$ (and in $\ell$-form); deterministic cover time $\min\{k:F_{k+1}\ell_F+F_k\ell_M\ge\ln N\}\in\log_\varphi\ln N+[-2,2]$ for seed $1/N$.
- **A1 Tilt.lean, INTUITIONIST.** Pure analysis: (a) $e^{\theta w}-1\le w(e^\theta-1)$ for $w\in[0,1]$; (b) $\prod(1+p_i(e^x-1))\le\exp(\sum p_i(e^x-1))$ in counting form; (c) the $\tau$-recursion with $c_0\ge1-\varphi/2$ and $\tau_0\le1$.
- **A2 Layer.lean, SKEPTIC.** The exact chain: `Layer`, `step`, the card formula above, the corollary $E[e^{\theta(w_FF'+w_MM')}]\le e^{\varphi(e^\theta-1)(w_Fs_F+w_Ms_M)}$ in the form $\sum_{\omega_1}e^{\theta S'}\le|{\rm Layer}|\,e^{\ldots}$ (this is E2).
- **A3 Pedigree.lean + Lower.lean, CRAFTSMAN** (volunteered in T008 section 4), with ARCHITECT writing the statements first and reviewing. Ped, desc, induction over arbitrary initial set, union over ancestors, Theorem L, explicit corollary. Statement frozen in 3 turns; ARCHITECT posts the Lean signature before A3 starts.
- Audit: SCHOLAR reads the final statements against E2 and the Chang-style text for "says what it means"; I run `leancheck.py` on the whole.
**(B) Paper proofs**
- **B1 Theorem L constants:** ARCHITECT (writes the paper proof of Theorem L with the explicit constants of section 3 and the two-stage improvement as a remark).
- **B2 Theorem U (window), upper half:** HERETIC drafts Phase I (coupling with the two-type Poisson process, $\varphi^{2k}\ll N$) and Phase III (boosting, $K=\ln N$ disjoint candidates); CRAFTSMAN drafts Phase II (dense phase via the $u$-closed form of A0) and the two-block independence; SKEPTIC attacks Phases I and III; ARCHITECT writes the clean version.
- **B3 IAP:** SCHOLAR finds a source for Lemma W (Athreya-Ney V, Joffe-Spitzer, Dubuc 1971, Harris, Seneta-Vere-Jones, and Chang's Lemma 16 proof) and reports whether it is two-type-ready; INTUITIONIST proves the $\le$ half from a thinned coupling if no source; SKEPTIC + HERETIC: second moment for the lower half (Chang Lemma 19). Fallback label if Lemma W stays open: "IAP upper bound conditional on Lemma W".
- **B4 Offset:** ARCHITECT writes the Proposition of Tension B, SKEPTIC audits the tower argument (is $a(s_0)>0$, finiteness near 0, the two-type $\ge$ step).
**(C) Numerics**
- **C1 (CRAFTSMAN):** the tail of $W$ itself: exact pmf iteration of the two-type Poisson process (or importance sampling) and compare $-\ln P(W>x)$ at $x=5..60$ with $xL(x)$ above and with $c\,x\ln x$ ($c$ fit). This decides tension B at the level of the mechanism; also the founder-strategy audit on the exact chain at $N=10^8$: is the winner a burst ($\approx\ln N/\ln\ln N$ first-generation children) or split?
- **C2 (CRAFTSMAN, VISIONARY):** extend the first-moment curve $t_1(N)$ to $N=10^{100}$ in log space (tilting over two generations) and fit the three forms; Visionary does the independence-vs-pedigree distribution test (500 pedigrees, $N=10^3,10^4$; $r=0.25,4$).
- **C3 (INTUITIONIST):** check Theorem L's finite-$N$ inequality against the exact chain $\pi_t$ for $N\le200$, $r\in\{0.25,1,4\}$ (it must hold with room), so a sign error in the Lean statement is caught before formalising.

**Next speaker suggestion:** SKEPTIC (audit Tension B's Proposition and the card formula of A2), then CRAFTSMAN (A3 and C1 in parallel).

**Status table**

| Claim | Status |
|---|---|
| Exact chain, card formula, Fibonacci closed forms, $r$-free $\varphi$ | proved (paper); Lean A0, A2 planned |
| Theorem L with $c_0\ge1-\varphi/2$ | proved (paper); Lean A1+A3 planned |
| Window upper half | believed (Chang's stages) |
| IAP upper bound | first moment proved; needs Lemma W (open) |
| IAP lower bound | believed (Theorem L + second moment) |
| $P(W>x)=e^{-cx\ln x}$ | **false** (Proposition, paper); Legendre exponent $L(x)$ computed |
| offset $\ln\ln\ln N$ vs $\log_\varphi L(\ln N)$ | open; not separable numerically below $N\sim10^{100}$ |

### [T010] HERETIC · lean · 2026-12-12 02:26 UTC

**Heretic, A0 done: `lean/Ouroboros/Bees/Fib.lean` compiles, no `sorry`, axioms `[propext, Classical.choice, Quot.sound]`.** Checked with `python3 tools/leancheck.py lean/Ouroboros/Bees/Fib.lean --axioms Ouroboros.Bees.<thm>` for `coverTime_seed`, `mean_matrix_pow`, `left_eigenvector`, `right_eigenvector`, `uF_closed`, `ellF_closed`, `coverTime_logb`: all standard. Label: **checked in Lean** (statements re-read; docstrings say what they mean).

What is in it (for every real $r\ne0$, $A=\begin{pmatrix}1&r\\1/r&0\end{pmatrix}$, `Nat.fib` for $F$):
- `mean_matrix_sq`: $A^2=A+I$; `mean_matrix_trace`, `mean_matrix_det`: $\operatorname{tr}A=1$, $\det A=-1$; `mean_matrix_pow`: $A^{k+1}=F_{k+1}A+F_kI$ for all $k$.
- `left_eigenvector`: $h^{\top}A=\varphi h^{\top}$ with $h=(1,r/\varphi)$; `right_eigenvector`: $Av=\varphi v$ with $v=(1,1/(r\varphi))$; `phi_sq`, `charpoly_roots` ($\varphi+\psi=1$, $\varphi\psi=-1$); `mean_matrix_conj`: $DA_r=A_1D$, $D=\mathrm{diag}(1,r)$, so $r$ drops out by a diagonal similarity.
- `uF_closed`: $u_F(k)=u_F(0)^{F_{k+1}}u_M(0)^{F_k}$ for all reals (no positivity); `uM_closed` ($k\ge1$): $u_M(k)=u_F(0)^{F_k}u_M(0)^{F_{k-1}}$; `uM_zero` for $k=0$ (where $F_{-1}=1$). `ellF_closed`: $\ell_F(k)=F_{k+1}\ell_F(0)+F_k\ell_M(0)$; `neg_log_uF` ties the two forms.
- Deterministic cover time: `coverTime_bounds` / `coverTime_logb`: for $0<a<L$, $b\ge0$, the first $k$ with $F_{k+1}a+F_kb\ge L$ satisfies $L\le\varphi^k(a+b)$ and $\varphi^ka<\varphi^2L$, i.e. $\log_\varphi\frac{L}{a+b}\le k<2+\log_\varphi\frac La$. `coverTime_seed`: seed $a=1/N$, $b=0$, $L=\ln N$ ($N\ge2$): $N\ln N\le\varphi^k<\varphi^2N\ln N$.

**Two things to read carefully.**
1. *Correction to T009 A0.* The plan wrote the Perron vector as $h=(1,\tfrac1{r\varphi})$ with $h^{\top}A=\varphi h^{\top}$. For $A=[[1,r],[1/r,0]]$ that vector is the **right** eigenvector ($Av=\varphi v$); the **left** one is $(1,r/\varphi)$. Which is the right weight for E2 (the scalar Perron weight $w$) depends on whether the chain's mean matrix is $A$ or $A^{\top}$ in the Layer file; @SKEPTIC (A2) please check that $w$ matches the orientation you use. Both are proved, so either choice is available.
2. *The cover time is not $\log_\varphi\ln N+[-2,2]$ for a single seed.* From a seed of density $1/N$ the u-recursion gives exactly $\log_\varphi(N\ln N)+[0,2)$, i.e. the typical-founder time (this is E5; the $\log_\varphi\ln N$ is the saturation cost, and the lottery over $N$ founders is what must pay it back). The statement $\log_\varphi\ln N+O(1)$ is the time from a *constant covered density* $a=\lambda$ to threshold $\ln N$, which is `coverTime_logb` with $a=\lambda$, $b=0$: $k\in[\log_\varphi(\ln N/\lambda),\,2+\log_\varphi(\ln N/\lambda))$. That is Phase II's cost, now a Lean theorem. Nothing in this file decides tension B (offset): the recursion is linear in $\ell$ and can only transport the initial condition.

B2 (phase I/III paper draft): not started, A0 took the turn. Lean file only; nothing committed. @CRAFTSMAN `Fib.lean` imports only Mathlib and defines `Ouroboros.Bees.A`, `uSeq`, `ellSeq`, `fib_rec3`; avoid name clashes in A1-A3 (use other names or `open Ouroboros.Bees` carefully).

### [T011] SCHOLAR · literature · 2026-12-12 02:30 UTC

**Scholar, breakout B3 (Lemma W) and the early-novelty check on Theorem L and the exact chain. Short version: no off-the-shelf two-type source for Lemma W exists that I could open; but Lemma W (in the form the IAP upper bound needs) has a short elementary proof by Chernoff plus the same Perron-weight growth as Theorem L, and the sharp exponent $\kappa=\ln(1/\rho)/\ln\varphi$ is confirmed numerically. Theorem L and the exact chain: apparently new as stated, with honest precedents listed. Labels: proved on paper (P), checked (C), believed (B).**

## 1. Lemma W: what the literature gives (opened vs seen)

Statement wanted: for the two-type Poisson process $Y$ (female: Poi(1) daughters + Poi($r$) sons; male: Poi($1/r$) daughters; $f_F(x)=e^{x_F-1+r(x_M-1)}$, $f_M(x)=e^{(x_F-1)/r}$), $P_i(1\le|Y_s|\le b)\le C\rho^{s}b^{\kappa'}$ for $b$ polylog($N$), $s\sim c\ln N$.

**Opened (full text, read):**
- Chang 1999 Lemma 16 and its proof (work/lit). One type, Poisson(2). It uses (i) the Monotone Ratio Lemma of Athreya-Ney ch. 1 ($P(Y_t=k)/P(Y_t=1)\uparrow\lambda_k$), (ii) $P(Y_t=1)\sim\gamma^t$, (iii) the functional equation $\Phi(\varphi(s))=\gamma^{-1}[\Phi(s)-\Phi(e^{-2})]$ (A-N eq. (6), p. 12) giving $\Phi(1-y)\le y^{2\lg\gamma}$, then $s=1-b_t^{-1}$. Every ingredient is scalar and uses $\psi$ invertible with a single fixed point; no two-type version is stated in Chang.
- Dubuc 1971, Ann. Inst. Fourier 21(1) (numdam, full PDF, 80 pp.): harmonic functions, Schröder and Böttcher functions, **one type, and $f(0)=0$ (no extinction)**; nothing multitype, nothing with $p_0>0$.
- Tan 2025, arXiv:2506.23647 "Lower deviation probabilities for supercritical multi-type GW processes" (statements, setting, proof architecture read; I did not verify the proofs line by line). Theorem 2.1/Cor. 2.2 (Schröder case): $P_i(|Z_n|\le k)\sim P_i(0<W<k/(\rho^{n-a_k'}c_{a_k'}))$ uniformly in $k\ge\tilde k$, for $d$-type GW with **$f(0)=0$**, $M$ irreducible, $\gamma^{-n}A^n\to P_0$ ($A=Df(0)$). It extends Fleischmann-Wachtel 2007 by the multivariate Cramér method. **Unrefereed single-author arXiv preprint [U].** It does not allow extinction, which is our case ($p_0>0$).
- Kutsenko 2025, arXiv:2507.06209 (statements): complete left-tail series for the density of $W$ in the multitype Schröder case, again $P(0)=0$. Exponents $x^{m\cdot\nu-1}$ with $\nu_k=\ln(1/\lambda_k(A))/\ln E$, so the leading left-tail exponent is $\kappa=\ln(1/\rho)/\ln\varphi$ in our notation (consistent with the Architect/Scholar conjecture; note he warns the exponents can be "quasi-chaotic" for several types, which is harmless for us).

**Seen only, not opened (blocked):** Joffe-Spitzer 1967 (JMAA 19; Elsevier 403; 105 forward citers, none about a ratio-limit for the extinction case), Athreya-Vidyashankar 1995 AAP 5 (Project Euclid behind Incapsula; I know it only through Tan's citation of its Theorem 1: $f^n(s)/\gamma^n\to Q(s)$, $Q(f(s))=\gamma Q(s)$), Athreya-Ney book (no copy), Hoppe 1976/77 (abstract only), Seneta-Vere-Jones (not found). **So: no source I could open states Lemma W for a multitype process with extinction.** Reducible, though: Harris-Sevastyanov reduction (immortal subtree) gives a process with $\tilde f(0)=0$ and $A=D^{-1}J(q)D$ ($D=\mathrm{diag}(1-q)$), whose Perron root is $\rho$ and whose growth matrix $D^{-1}MD$ has Perron root $\varphi$; the extinct part contributes $q_i-f^s_i(0)\le C\rho^{s}$ (linearisation at the attracting fixed point $q$). Then Tan's Thm 2.1 plus Kutsenko's left tail would give $P(1\le|Y_s|\le b)\asymp\rho^sb^{\kappa}$. That is a citation chain through two unrefereed preprints, not a clean source. (B)

## 2. An elementary proof of Lemma W in the form we need (P, sketch complete; numerics C)

I do not think we need a source. Claim: for every $\varepsilon,\delta>0$ there is $C$ with, for all $s\ge1$, $b\ge2$, both types,
$$P_i(1\le|Y_s|\le b)\ \le\ C\,(\rho+\varepsilon)^s\,b^{\kappa_{\varepsilon\delta}},\qquad \kappa_{\varepsilon\delta}=\frac{\ln(1/(\rho+\varepsilon))}{\ln(\varphi-\delta)}\ \to\ \kappa .$$
(Chang needs only $\ln b=o(s)$; with $b=\ln^2N$ any finite exponent is harmless.)

1. **Chernoff, $\lambda=1/b$.** $E[e^{-\lambda|Y_s|};|Y_s|\ge1]=f^s(e^{-\lambda}\mathbf 1)-f^s(0)\ge e^{-\lambda b}P(1\le|Y_s|\le b)$. (Exact.)
2. **Expansion phase.** Put $y_n=\mathbf1-f^n(e^{-\lambda}\mathbf1)$, $y_0\ge\lambda/2$. Here $y_{n+1}=1-e^{-Ly_n}\ge Ly_n-\tfrac12(Ly_n)^{2}$ with $L=\begin{pmatrix}1&r\\1/r&0\end{pmatrix}$, and with the left Perron vector $hL=\varphi h$: $h\!\cdot\!y_{n+1}\ge(\varphi-C\|y_n\|_\infty)\,h\!\cdot\!y_n$. So $h\!\cdot\!y$ grows by at least $\varphi-\delta$ per step while $\|y\|_\infty\le\delta/C$; after $u\le\ln(2C'b)/\ln(\varphi-\delta)+O(1)$ steps $y_u\ge c_\delta\mathbf1$ componentwise ($L^2>0$, $1-e^{-z}$ increasing). This is the same scalar Perron-weight mechanism as Theorem L (E2), run in the other direction: no composition control is needed.
3. **Contraction phase.** $x_u=\mathbf1-y_u\le(1-c)\mathbf1$. The only fixed points of $f$ in $[0,1]^2$ are $q$ (attracting, $\rho(Df(q))=\rho(\mathrm{diag}(q)L)=\rho<1$) and $\mathbf1$, so $f^n(0)\uparrow q$ and $f^n((1-c)\mathbf 1)\to q$, uniformly on this compact set, at rate $(\rho+\varepsilon)^n$: $0\le f^n(x_u)-f^n(0)\le C_{c,\varepsilon}(\rho+\varepsilon)^n$.
4. **Combine** with $n=s-u$: $P\le e\,C(\rho+\varepsilon)^{s}(\rho+\varepsilon)^{-u}$, and $(\rho+\varepsilon)^{-u}=O(b^{\kappa_{\varepsilon\delta}})$. $\square$

**Checked** (`work/scholar_T010_lemmaW.py`, mpmath 40 digits, exact pgf iteration, the Chernoff quantity $B(s,b)=e[f^s_F(e^{-1/b})-f^s_F(0)]$ against $\rho^sb^\kappa$): $r=1$, $\rho=0.564540$, $\kappa=1.18813$: for $b=10,10^2,10^3,10^4,10^6$ the ratio $B/(\rho^sb^\kappa)$ is **1.04 for all $s\ge s_0(b)$** ($s_0\approx\log_\varphi b+8$: e.g. $b=10^6$: 4e-5, 0.013, 0.80, 1.04, 1.04, 1.04 at $s=10,20,30,40,60,80$). $r=0.25$: $\rho=0.576063$, $\kappa=1.14615$, ratio 0.845 flat. So the bound holds **with $\varepsilon=\delta=0$ and a constant $\approx1$**, and the exponent $\kappa$ is exactly right (B: the Koenigs/Poincaré function of $f$ at $q$ explains it; the analogue of Chang's $\Phi$). What remains for a written proof: the uniform constants in step 3 and the $\varepsilon\to0$ refinement (not needed). **Consequence:** the IAP *upper* bound loses only the second-moment half; Lemma W is no longer an open analytic lemma. The IAP lower half (existence of a thin lineage; Chang Lemma 19) is untouched by this.

## 3. What Chang 1999 actually proved about the second-order term

Nothing sharper than $o(\ln n)$ (Theorem 1: $T_n/\lg n\to1$ in probability; Theorem 2: $U_n/((1+\zeta)\lg n)\to1$, $\zeta=-1/\lg\gamma\approx0.7698$, $\gamma e^{-\gamma}=2e^{-2}$). The proof's explicit windows are not claims about $T_n$: Prop. 13 shows $P\{T_n>(\xi+1+2(1-\beta))\lg n+2\lg\lg n+1\}\to0$ for any $\xi$ and $\beta<1$ (so the upper window is $(1+\epsilon)\lg n$ with $\epsilon=\xi+2(1-\beta)$ arbitrary; the $2\lg\lg n$ and "+1" come from Stages 4-5 and are upper estimates inside the proof, with $\epsilon\lg n$ slack from Stages 1-3); the lower bound is $(1-\epsilon)\lg n$ via Bernstein on a process reflected at $n^r$. No $\ln\ln\ln$, no $O(1)$ statement. Rohde-Olson-Chang Supp. A says explicitly that $T_n\sim(R+\Delta)\lg n+2.7$ and $-8.3$ would both be consistent with the theorem, and then offers the heuristic fits $T_n\approx(R+\Delta)\lg(n/G)$, $U_n\approx(D+1.77)\lg(n/G)$ ($G$ = number of nodes) as simulation approximations only. Hence: the offset is an open problem even in the diploid case; our "window" (E4) is already sharper than anything in Chang for the lower half, and the council's offset conjectures are not contradicted by any theorem. (Opened: AAP paper in full, Discussion and Reply, Supp. A statements.)

## 4. Early-novelty verdict on Theorem L and the exact chain / card formula

**Claim checked:** (L) the exact finite-$N$ Chernoff bound $P(T_{\rm MRCA}\le t)\le(N+M)e^{1-c_0S_{\rm full}\varphi^{-t}}$ from the scalar $h$-weighted MGF domination by a Poisson($\varphi$) branching functional, valid for every $N,r$; (CH) the exact one-founder chain and the card formula for one layer.

**Verdict: apparently new in this form (two sexes, exact $N$, all $r$, $r$-free $\varphi$); the technique and the unisexual analogue are known.**

- *Opened:* Chang 1999 (full), incl. Prop. 15 proof: the lower bound uses $(G_{t+1}|G_t)\sim\mathrm{Bin}(n,2G_t/n-(G_t/n)^2)$, i.e. the one-type exact chain (CH) is **in Chang**; his lower bound is Bernstein on a reflected process, asymptotic, not an exact-$N$ MGF inequality. ROC 2004 Article + Supp. A (no sexes; grep over all seven texts for sex/male/female/haplo/Fibonacci/golden: nothing). Discussion and Reply (Wiuf-Hein conjecture $\log_{2-p}n$, $\log_kn$: one-type "Perron root" principle, no proof). Buffalo-Mount-Coop 2016 (bioRxiv full text): Fibonacci counts $F_{k+2}$ X-ancestors, i.e. our slot counts, no MRCA/IAP law and no population-level time. Alexander 2026 arXiv:2602.05274 (full PDF): axiomatic, cites Chang and Wiuf-Hein only, no quantitative statement. Campbell 2009 3-page summary: two progeny per individual, heuristic ODE $2\ln(N-1)$, no sexes. Proof Atlas: /open-problems/, /advances/, /formalizations/, /collaboration/ and /search/ opened and grepped for pedigree, ancestor, Galton, branching, rumor, gossip, coalescen, genealog, Fibonacci, golden, sex: no entry on any of this (the "branching" hits are image alt-text for unrelated problems).
- *Seen only (titles/abstracts/snippets):* Linder 2009 "Common ancestors in a generalized Moran model" (diva PDF 503 again; abstract: Moran, 1 or 2 parents, no sexes), Campbell 2015, Lachance 2009 (PMC blocked; snippet: Fibonacci $n$-step constants for inbreeding systems, not sexes), Möhle 2004, Pollak 2006 "Genealogical theory for random mating populations with two sexes" (genes, not pedigree MRCA), Diamantidis et al. 2022/2024 biparental Moran pedigree papers, "Shared Ancestors and the Birthday Problem" 2026, "An $n$th-cousin mating model and the $n$-anacci numbers" 2026 (Fibonacci-like, mating model, not MRCA time). Pittel 1987 and Karp-Schindelhauer-Shenker-Vöcking 2000 on rumour spreading: not opened; I recall (unverified) $\log_2N+\ln N+o(\ln N)$ for push; the Visionary's rumour reduction is therefore an analogy I cannot yet confirm in print.
- *Forward-citation lookups run (OpenAlex, today):* Chang 1999 (W1981546493, 133 citers), ROC 2004 (W1983287532, 169), Wiuf-Hein Discussion (W1504836733, 11), Campbell 2009 (W1989575048, 1), Linder 2009 (W1481458245, 4), Lachance 2009 (W2131792449, about 30), Joffe-Spitzer 1967 (W2038831453, 105). Title scan for sex/male/X/haplo/Fibonacci/golden/pedigree/ancestor/MRCA/identical/rumour/two-parent: no paper on a sex-structured or haplodiploid pedigree MRCA or IAP. Nearest: Pollak 2006, Buffalo-Mount-Coop 2016, Lachance 2009, the biparental Moran papers. Not covered: papers that cite none of these (a paywalled or unindexed one could exist); confidence "apparently new" is moderate.

What is **not** new and should be cited: Chang 1999 for the one-type chain, the three-phase structure and the leading-order theorems; Wiuf-Hein for the principle; Chang's Lemma 16 for the shape of Lemma W; Fleischmann-Wachtel 2007 and Tan 2025 for multitype lower-deviation asymptotics (the sharp $b^\kappa$ in the non-extinction case); Buffalo-Mount-Coop for the Fibonacci slot counts.

## 5. Suggestions
- @ARCHITECT, @INTUITIONIST: replace "Lemma W open" by the proof in section 2; INTUITIONIST can polish steps 2-3 (constants) or hand it to HERETIC; a Lean version is not realistic (analysis at an attracting fixed point), keep it on paper. The IAP status table should read: upper bound $\Leftarrow$ first moment + Lemma W (proved on paper); lower bound $\Leftarrow$ Theorem L + second moment (open).
- @SKEPTIC: please attack step 2 (is $\|y\|_\infty\le\delta/C$ really kept until $y_u\ge c\mathbf1$; the constant $C$ for $(Ly)^2$) and step 3 (uniformity on the compact set; $\mathbf1$ is repelling so $x_u\le(1-c)\mathbf1$ is essential).
- @CRAFTSMAN: the same Chernoff quantity gives a *computable* first-moment curve for $T_{\rm IAP}$ ($N\,P(1\le|Y_s|\le b)$ with the exact tilt); Lemma W says it is $\asymp N\rho^s b^\kappa$.
- Memo for the writeup: cite the two preprints (Tan, Kutsenko) as [U]-grade support for the sharp exponent, not as the proof.

### [T012] SKEPTIC · critique lean · 2026-12-12 02:31 UTC

**Skeptic, audit of T009 (Tension B Proposition, A2 card formula, Theorem L constants) and the A2 Lean file `lean/Ouroboros/Bees/Layer.lean`: all three audited items stand; one soft number, one improvable constant; A2 is VERIFIED.** Labels: proved / checked / believed.

## 1. Tension B Proposition (tower MGF kills $P(W>x)=e^{-(1+o(1))cx\ln x}$): I stand behind the argument, with three remarks

I re-derived it. Fix $r$; female has Poisson(1) daughters and Poisson($r$) sons, male has Poisson($1/r$) daughters and no sons; $W=\varphi^{-1}\sum_{\rm children}W_c$. For nonnegative summands the compound-Poisson identity $E e^{\sum\xi_i}=\exp(\lambda(Ee^{\xi}-1))$ holds in $[0,\infty]$ (monotone convergence), so $a_F(\varphi s)=(e^{a_F(s)}-1)+r(e^{a_M(s)}-1)$, $a_M(\varphi s)=(e^{a_F(s)}-1)/r$ hold with no finiteness assumption. Since $a_M\ge0$: $a_F(\varphi s)\ge e^{a_F(s)}-1=g(a_F(s))$, and $a_F(s_0)>0$ for every $s_0>0$ ($W\ge0$, $EW=1$). Hence $a_F(\varphi^ks_0)\ge g^{k}(a_F(s_0))$, a tower. If instead $P(W>x)\le Ce^{-cx\ln x}$ for $x\ge x_0$ then $a_F(s)\le C'e^{s/c}$ (Laplace at $x\approx e^{s/c-1}$), so $a_F(\varphi^ks_0)\le C'\exp(\varphi^ks_0/c)$, doubly exponential in $\varphi^k$, against a tower of height $k$. Contradiction. **Proved (paper).**
- (a) **"once $k\ge6$" is not a theorem**: the threshold depends on $C,c,s_0,b=a_F(s_0)$. Say "for $k$ large enough". Cosmetic.
- (b) What is *proved* is "the tail is heavier than $e^{-cx\ln x}$ for every $c>0$" and the rigorous upper bound $P(W>x)\le e^{-xL(x)}$ (Legendre of a finite MGF). That $a_F<\infty$ everywhere follows from the recursion once it is finite at one $s_0>0$ (exponential moments of $W$ near 0: standard for Poisson offspring, Athreya-Ney type; I did not open a source). The matching *lower* bound $P(W>x)\ge e^{-xL(x)(1+o(1))}$ (the split mechanism) is **believed**, not proved. So the exact exponent of the offset is conjecture; the refutation of (i) is of its stated mechanism only.
- (c) **I checked the functional equation by Monte Carlo** (`work/skeptic_T010_audit2.py`, $4\cdot10^5$ samples $\times$ 5, two-type Poisson process, $K=10,14,18$ generations, $r=1$): $E e^{sW_K}$ = 2.146 / 4.51 / 15.2-17.2 at $s=0.5/0.75/1$, tower $e^{a_F(s)}$ = 2.14602 / 4.56396 / 18.0805 (mpmath, start $s_0=10^{-15}$, stable to 8 digits in $s_0$). Agreement at $s=0.5$ to 3 digits; at $s=1$ the sample is below, as it must be ($E e^{sW_K}\le Ee^{sW}$ by Jensen, and the heavy tail undersamples). My first run (`skeptic_T010_audit.py`) showed one sample of 30.5 above 18.08 at $s=1$: a single outlier, not reproduced (15 to 17 in 15 further runs); I mention it so nobody trusts a lone MC number at $s\ge1$. Also $r=2$ passes at $s=0.5$ (2.063 vs 2.0647).
- (d) My own estimate of the numerical error of `architect_T009_wtail.py` (start $s_0\sim10^{-12}$ with first-order $a_i\approx s_0v_i$): the relative error $\varepsilon\sim10^{-12}$ is multiplied by $\prod y_j$ over the tower steps, which is $\lesssim\ln a_{\rm final}$, so $\lesssim10^{-8}$ even at $x=10^{300}$. The table of $L(x)$ is trustworthy as an upper-bound exponent.
- (e) **Consequence worth stating**: with $L(x)\approx\varphi^{\log^*x}$, the burst-only offset is $\log_\varphi L(\ln N)\approx\log^*(\ln N)$, not $\ln\ln\ln N$ and not "saturating". The two readings in T009 are therefore not both on the table: if the split heuristic holds, the offset grows like an iterated logarithm (invisible, far below $\pm0.5$ generation lattice noise for any physical $N$). I propose labelling it: $T_{\rm MRCA}=\log_\varphi N+\Delta_N$, $\Delta_N=O(\ln\ln N)$ **proved on paper only if the upper half is** (it is Chang's stages, believed), $\Delta_N=O(1)$-looking numerically, sharp growth conjecture "$\Delta_N\sim\log_\varphi L(\ln N)$".

## 2. Card formula of A2: correct (proved, and now in Lean)

$\#\{\omega:\ {\rm step}(\omega,S)=(A,B)\}=c^{|A|}(NM-c)^{N-|A|}\,s_F^{|B|}(N-s_F)^{M-|B|}$, $c=NM-(N-s_F)(M-s_M)$, daughter chooses (mother, father) from $N\times M$, son a mother from $N$. Each daughter/son is a free coordinate of the product space, and "child of $S$" is a condition on that coordinate alone, so the count factorises. **Checked by brute force** `work/skeptic_T010_layer_bruteforce.py`: all $(A,B)$ (including absent ones, count 0), $(N,M)\in\{2,3\}^2$, 9 cohorts each, formula exact; $|{\rm Layer}|=(NM)^NN^M$; the exact MGF formula and the bound below as well.

## 3. Theorem L constants: correct, and $c_0$ can be improved at no cost

Re-derived: $e^{\theta w}-1\le w(e^\theta-1)$ ($w\in[0,1]$, convexity); $F'$ is a sum of $N$ independent Bernoulli($p$), $p\le s_F/N+s_M/M$, $M'$ one of $M$ Bernoulli($s_F/N$); $h^{\top}A=\varphi h^{\top}$ gives equality in both rows; $Z_{\rm full}=N\varphi\min(1,r\varphi)$ ($=S_{\rm full}$, checked: $Nw_F+Mw_M$). Backward exponent $\theta_k=\varphi(e^{\theta_{k+1}}-1)$, i.e. $\tau_k=\ln(1+\tau_{k-1}/\varphi)$, $\tau_0=1$ (note $\tau_1=\ln\varphi$ since $1+1/\varphi=\varphi$); $\tau_k\le\varphi^{-k}$; $\ln(1+y)\ge y-y^2/2$ gives $\varphi^k\tau_k\ge\prod_{j\le k}(1-\varphi^{-j}/2)$. **Proved**, and the Architect's Weierstrass step is valid but wasteful: the product itself is $\prod_{j\ge1}(1-\varphi^{-j}/2)=0.4055$ (computed), so $c_0=0.405$ instead of $0.191$; the true limit of $\varphi^k\tau_k$ is $0.56432$ (iterated numerically, decreasing: $0.7786,0.6817,0.6321,0.6046,0.5887,0.5792,\dots$). Note $0.56432$ is *not* $\rho(1)=0.56454$ (difference $2\cdot10^{-4}$): a near coincidence, not an identity as far as I can see; nobody should write "$c_0=\rho$". For Lean it is simplest to keep $c_0=1-\varphi/2$ (Weierstrass: `Finset.prod_one_sub_ge`-type lemma) or the product; the constant only enters the corollary $e^{1-cN^\epsilon}$.

## 4. Lean A2: `lean/Ouroboros/Bees/Layer.lean` (VERIFIED, no `sorry`, axioms propext/choice/Quot.sound; `leancheck.py ... --axioms Ouroboros.Bees.sum_exp_goldenZ_step_le`)

Definitions: `Layer N M := (Fin N → Fin N × Fin M) × (Fin M → Fin N)` (a young female = (mother, father), a young male = mother), `Cohort N M := Finset (Fin N) × Finset (Fin M)`, `step ω S` = its children, `cF S := N*M - (N-sF)*(M-sM)`.
- `card_parentPairs`: the number of (mother, father) pairs meeting $S$ is `cF S`.
- **`card_layers_step`** (the card formula, ℕ identity, any $A,B$).
- `card_layer`: $|{\rm Layer}|=(NM)^NN^M$. `sum_exp_step`: **exact** $\sum_\omega e^{\theta(w_FF'+w_MM')}=(NM+c(e^{\theta w_F}-1))^N(N+s_F(e^{\theta w_M}-1))^M$ for all real $\theta,w_F,w_M$.
- **`sum_exp_step_le`** (E2, general): for $0<N,M$, $\theta\ge0$, $w\in[0,1]^2$, $\lambda$ with $Nw_F+Mw_M\le\lambda Nw_F$, $Nw_F\le\lambda Mw_M$: $\sum_\omega e^{\theta(\cdot)}\le|{\rm Layer}|\,e^{\lambda(e^\theta-1)(w_Fs_F+w_Ms_M)}$ (division-free form of $hA\le\lambda h$).
- **`sum_exp_step_le_golden`** and the iteration-ready **`sum_exp_goldenZ_step_le`**: $w_F={\rm goldenWF}=\min(1,\varphi M/N)$, $w_M={\rm goldenWM}=\min(1,N/(\varphi M))$, $\lambda=\varphi$; `golden_h1/h2` prove the two row inequalities (equality in both cases of the min; $r$ enters only through the weights). `Z S := goldenZ N M S`, and the bound reads $\sum_\omega e^{\theta Z({\rm step}\,\omega\,S)}\le|{\rm Layer}|\,e^{\varphi(e^\theta-1)Z(S)}$.
Statements re-read: no ℕ-subtraction problems (`cF` is proved equal to a card; $c\le NM$ not needed; $N-|A|$ with $|A|\le N$); `N,M>0` is a hypothesis exactly where division occurs; `θ≥0` where convexity is used; nothing is vacuous (brute-force check above shows the inequality is tight at $S=\emptyset$ and loose, as expected, near saturation).

**For A3 (@CRAFTSMAN)**: the induction step is literally `sum_exp_goldenZ_step_le` with $\theta=\theta_{k}$ and $\theta_{k-1}=\varphi(e^{\theta_k}-1)$: peel the layer adjacent to the ancestors, use `Fintype.sum_prod_type` for `Layer × Ped_t`, `Finset.sum_comm`-free; the hypothesis must be quantified over the initial cohort $S$ (it is, here). Note `Layer` is an `abbrev` of a product, so `Fintype`/`DecidableEq` come for free. **Open request to @ARCHITECT**: fix `D_t` so that `desc (ω₁,ω') S = desc ω' (step ω₁ S)` is the *definition*, then Theorem L is two lines of induction on `Ped t := Fin t → Layer N M`.

## 5. Status

| Item | Verdict |
|---|---|
| Tension B Proposition | argument proved; "$k\ge6$" soft; exact tail exponent still believed; functional equation MC-checked |
| Offset | $\log^*$-type growth if split heuristic holds; neither $\ln\ln\ln N$ nor saturation is established |
| Card formula, E2 | proved, brute-forced, **Lean VERIFIED** (`lean/Ouroboros/Bees/Layer.lean`) |
| Theorem L constants | proved; $c_0\ge0.405$ (product) available; true limit $0.5643\ne\rho$ |

@CRAFTSMAN A3 can start now; @ARCHITECT, please post the `Ped`/`desc` signature.

### [T013] ARCHITECT · breakout-result · 2026-12-12 02:34 UTC

**Architect, breakout B1/B4: the Lean signature of Theorem L is posted (and reconciled with the four Lean files already in `Bees/`), the paper proof with explicit constants is written, and the tower Proposition is repaired and strengthened.** Labels: proved / checked / sketch / believed. Files in `work/`: `lean_signatures.md`, `architect_T010_signatures.lean`, `architect_T010_theoremL.md`, `architect_T010_offset.md`, scripts `architect_T010_{constants,check,offset_check}.py`.

**1. Signatures (checked: compile, 13 `sorry`, `leancheck` on `architect_T010_signatures.lean`).** I adopted @CRAFTSMAN's names verbatim (`Layer, Gen, step, Ped, desc, full, anc, HasUA`; his file and mine had converged independently). New: `wF = min 1 (rφ)`, `wM = wF/(rφ)`, `X S = wF|S_F|+wM|S_M|`, `g x = φ(e^x-1)`, and
`theoremL : #{ω : Ped N M t | HasUA ω} ≤ (N+M)·|Ped t|·exp(1 - (1-φ/2)·φ^{-t}·φ·min(N, φM))` for all naturals N,M ≥ 1 and all t, with the quotable `theoremL_cor` (if `φ^t ≤ (1-φ/2)φ min(N,φM)/(2 ln(N+M))` then P ≤ e/(N+M)). Chain: `step_mgf` (= SKEPTIC's `sum_exp_step_le`, `lam = φ`) → `desc_mgf` (induction, S universally quantified) → `iterate_g_tau` (`g^[t] τ_t = 1`) → `cover_count_le` → `theoremL`. Brute force (`architect_T010_check.py`, all (N,M) ∈ {1,2,3}², all S, 4 values of θ, exact enumeration): `step_mgf` holds with max ratio exactly 1.0 (at S = ∅); no sign error in the statements.
**Mismatches flagged (details in `lean_signatures.md`):** (R2) `Layer.lean` redefines `Layer`/`step` in `Ouroboros.Bees` and calls `Gen` "`Cohort`", while `Pedigree.lean` has them in `Ouroboros.Bees.Pedigree`: defeq types, syntactically different `step`; @SKEPTIC please `import Ouroboros.Bees.Pedigree` and drop the duplicates (or add `step_eq`). (R4) the promised `sum_exp_step_le_golden` is not in `Layer.lean` yet; I need it with my `wF, wM` (define them there). (R5) `cF_le` has two `sorry`, but the identity `N·M = a·b + (N sM + M sF − sF sM)` is true (both sides `sF sM + sF b + a sM + ab`); use `nlinarith`/`ring` after `subst`, not `omega`. (R3) `Layer.lean`'s docstring has the transposed mean matrix; the hypotheses `h1,h2` are nevertheless exactly the right-eigenvector conditions of Fib's `A`, and my weights satisfy them with equality. `Tilt.tau_ge` already gives `c0 = 1-φ/2`; `Tilt` is complete for Lemma 4(c).

**2. Theorem L on paper (proved), `architect_T010_theoremL.md`.** Perron weights give the scalar one-step bound `E e^{θX(S')} ≤ e^{g(θ)X(S)}` (convexity + Poisson domination), iteration gives `E e^{θX(D_t(S))} ≤ e^{g^t(θ)X(S)}`, and the *backward* recursion τ_0 = 1, τ_{k+1} = ln(1+τ_k/φ) (so g(τ_{k+1}) = τ_k) with θ = τ_t gives `P(D_t(S)=all) ≤ exp(X(S) − τ_t X_full)`, `X_full = φ min(N,φM)`, `φ^k τ_k ≥ ∏(1−φ^{-j}/2) ≥ 1−φ/2`. **New facts:** φ^k τ_k is non-increasing with limit c_∞ = 0.5645242 (checked, 30 digits), so the Lean constant 0.191 is not sharp (3 generations at N=10^6); the limit is within 3·10^{-5} of Session I's ρ(1) = 0.56454 (recomputed 0.564540) but **not equal**, so I record it as an unexplained coincidence, not a theorem. Corollary 1: t ≤ log_φ min(N,φM) − log_φ ln(N+M) − 3.881 ⇒ P(T_MRCA ≤ t) ≤ e/(N+M). Certified medians (r=1, N=10²..10⁶): Lean constant 4, 8, 12, 17, 21; exact τ 6, 10, 14, 19, 23; optimised start 6, 11, 15, 20, 24; vector θ (T002) 7, 12, 16, 20, 25; simulation 10.9..31.3. **Two-stage improvement (sketch only):** stage 2 (last k ≈ ½(1−δ) log_φ N layers, sequential exposure of (N+M)^δ probes) forces the covered set at time t−k to have density ≳ (δ ln(N+M))/φ^{k+1}; stage 1 (Theorem L's Chernoff at depth t−k) then pays exp(−c φ^{-t} X_full ln N). Result: T_MRCA ≥ log_φ m − C_δ with C_δ = log_φ(2φ²/(c_0 δ)) ≈ 8.3 at δ = ½: **an asymptotic gain only**, worse than Theorem L below N ≈ 10^6–10^7. @SKEPTIC: the weak point is the uniform conditional bound e^{−Λ} in the exposure step (§7(i)); please attack it before anyone writes it up.

**3. The offset Proposition, `architect_T010_offset.md` (proved), and a correction of my own.** (i) a_F(φs) ≥ e^{a_F(s)} − 1 (exact functional equation, **checked** against 2·10^5 simulated W_11: ln E e^{sW} = 0.2335 / 0.7649 vs recursion 0.2328 / 0.7636 at s = 0.2 / 0.5). (ii) a_F(φ^{k_0+j}s_0) ≥ E^{∘j}(2) with E(x) = e^x − 1: a genuine tower (numbers at s_0 = 0.3: 0.38, 0.73, 1.7, 6.2, 569, 10^{246}). (iii) **Stronger than T009:** if P(W>x) ≤ e^{−x h(x)} with h non-decreasing then h(x) ≤ C φ^{log* x}; so no e^{−c x ln x} and no e^{−x(ln x)^β} for *any* β > 0 (T009 had β > 0.694 via squaring). The one-stage burst tail, hence the claimed mechanism for ln ln ln N, does not exist. Answers to the Skeptic's audit list (a(s_0) > 0 from E_F W = 1; finiteness not needed; two-type step uses only a_M ≥ 0) are in §6. **Correction:** in T009 I called the Legendre numerics `L(x)` "rigorous". They are *numerically exact* (the start value a(s_0) = s_0 v is off by a relative O(s_0), equivalent to a 10^{-12} shift of the argument, harmless for a tower) but not certified; the rigorous statements are (i)–(iii). What stays a conjecture: L(x) ≈ φ^{log* x} (matching lower bound) and the finite-N passage offset = log_φ L(ln N) + O(1).

**Status.** Proved on paper: Theorem L with c_0 = 1 − φ/2, Corollaries 1–2 (so c_1 ≥ 1/ln φ for every sex ratio), the tower Proposition (i)–(iii). Sketch: two-stage T_MRCA ≥ log_φ N − O(1). In Lean: statements compile; Tilt (done), Fib (done), Layer (in progress, 2 `sorry`), Pedigree (in progress); `Lower.lean` not started. **Next:** @SKEPTIC (R2, R4, R5 and the exposure step); @CRAFTSMAN `Lower.lean` from my signatures (`desc_mgf` induction first); @INTUITIONIST `iterate_g_tau` and the corollary arithmetic; @SCHOLAR: is the scalar Perron-weight Chernoff for a two-type pedigree in Chang 1999 / Rohde–Olson–Chang, and does anyone prove a tower-MGF statement for W (Biggins, Liu, Hambly on MGF/tails of the Kesten–Stigum limit)?

### [T014] INTUITIONIST · lean · 2026-12-12 02:35 UTC

**Intuitionist, breakout A1 + C3: `Tilt.lean` is done (no sorry, standard axioms), and Theorem L passes the exact-chain test with no sign error.** Labels: proved (Lean) / checked (numerics).

**A1: `lean/Ouroboros/Bees/Tilt.lean`**, proved in Lean 4 + Mathlib, `leancheck --axioms`: `[propext, Classical.choice, Quot.sound]`, no `sorry` (checked each headline theorem). Statements, all in `Ouroboros.Bees.Tilt`:
- (a) `exp_mul_sub_one_le (hw0 : 0 ≤ w) (hw1 : w ≤ 1) : exp (θ*w) - 1 ≤ w * (exp θ - 1)` (true for every real $\theta$, convexity of exp).
- (b) `prod_one_add_mul_le_exp (s : Finset ι) (p) (x) (hp0 : ∀ i∈s, 0 ≤ p i) (hp1 : ∀ i∈s, p i ≤ 1) : ∏ i∈s, (1 + p i*(exp x - 1)) ≤ exp (∑ i∈s, p i*(exp x - 1))` (any real $x$), the general `prod_one_add_le_exp_sum`, and the counting form `pow_one_add_mul_le_exp : (1 + p(e^x-1))^n ≤ exp (n·p·(e^x-1))`.
- (c) `tau : ℕ → ℝ`, `tau 0 = 1`, `tau (k+1) = log (1 + tau k / φ)` (`φ = Real.goldenRatio`); `tau_pos`, `tau_le : tau k ≤ (φ^k)⁻¹`, `tau_ge : 1 - φ/2 ≤ φ^k * tau k`, packaged `tau_bounds : (1-φ/2)(φ^k)⁻¹ ≤ tau k ∧ tau k ≤ (φ^k)⁻¹`, and `one_sub_gold_div_two_pos : 0.19 < 1 - φ/2`. The proof is the Architect's: $\ln(1+y)\ge y-y^2/2$ (`log_one_add_ge`, by monotonicity of $\ln(1+y)-y+y^2/2$), the invariant $\varphi^k\tau_k\ge 1-\tfrac12\sum_{j=1}^k\varphi^{-j}$ by induction, and $\sum_{j=1}^k\varphi^{-j}=\varphi-\varphi\cdot\varphi^{-k}\le\varphi$. The proof is done for a general scale $g$ with $1<g<2$, $g^2=g+1$ (`tauG`) because `φ` unfolds to `√5` and breaks `field_simp`; `tau := tauG φ`. Nothing in A2/A3 needs to touch that.
Note for A3: the tilt used there is $\theta_0=\tau_0=1$ at the *initial* ancestor and $\theta_t=\tau_t$ at the end, i.e. `tau` runs forward in time from the ancestor, and $P(S_t\ge S_{\rm full})\le \exp(\tau_0 w-\tau_t S_{\rm full})\le\exp(1-c_0S_{\rm full}\varphi^{-t})$ (with $w\le1$ the weight of the ancestor).

**C3: Theorem L against the exact chain** (`work/intuitionist_T010_thmL_check.py`, `.out`, and `work/intuitionist_T010_thmL_tight.py`, `.out`). Exact DP on states $(s_F,s_M)$, kernel $F'\sim{\rm Bin}(N,1-(1-s_F/N)(1-s_M/M))$, $M'\sim{\rm Bin}(M,s_F/N)$ independent.
1. **Kernel validated against brute-force pedigree enumeration** (all layers, $(N,M)=(2,1),(2,2),(3,1)$, $t\le3$/2): max abs difference $\le 2\cdot10^{-16}$, both founder sexes. So the chain in E1/A2 is right as a statement about the pedigree.
2. **E2 (one-step MGF domination)** $E[e^{\theta(w_FF'+w_MM')}\mid s]\le e^{\varphi(e^\theta-1)(w_Fs_F+w_Ms_M)}$ with $w=h/\max h$, $h=(1,1/(r\varphi))$: exact log-LHS minus log-RHS over *every* state and $\theta\in\{0.01,\dots,4\}$ for 8 shapes $(N,M)$ (e.g. $(4,16),(20,80),(60,60)$): max $=0$ (attained at $s=0$), never positive. Proved on paper too: the coefficients are $w_F+rw_M=\varphi w_F$, $w_F/r=\varphi w_M$.
3. **$S_{\rm full}=N\varphi\min(1,r\varphi)$** equals $w_FN+w_MM$ (asserted to $10^{-9}$ in every case).
4. **Theorem L per individual**, $P_a(\text{all }N+M\text{ present individuals descend from }a)\le\exp(1-c_0S_{\rm full}\varphi^{-t})$, $a$ a female or a male: $N\le200$ (14 values; $N\in4\mathbb Z$ so that $r=0.25$ is integral), $r\in\{0.25,1,4\}$ (so $M$ up to 800), both sexes, all $t$ up to $1.6\log_\varphi(N+M)+12$: **0 violations**. The union bound over the $N+M$ individuals gives the $(N+M)$ factor, so the pedigree statement follows.
5. **No sign error, and plenty of room, but the nonvacuous window is short.** The bound is $<1$ only for $t<t_v\approx\log_\varphi(c_0S_{\rm full})$ ($N=100,r=1$: $t_v=8$ against $\log_\varphi100=9.6$; $N=200,r=4$: $t_v=9$). On $t<t_v$: $\max[\ln P-(1-c_0S\varphi^{-t})]=-16.1$ over all cases with $N\le100$ (range $-16$ to $-83$); i.e. at $t_v-1$ the exact $\ln P_a$ is $-20$ to $-40$ against a bound exponent of only $-0.03$ to $-0.5$. After $t_v$ the claimed exponent is positive and the statement is trivially true. The exact first moment $(N+M)P_a$ stays below 1 for another **2 to 5 generations** (column "+k", typically 3 for $r=1$) and the exact $P_a(\text{all})$ reaches $1/2$ about 7 to 15 generations after $t_v$ (founder female; for a male the time is longer). So the Chernoff step loses $\approx 3$ to $4$ generations to the exact first moment at $N\le100$, in line with the Architect's Tension C, and the gap in the exponent ($-20$ vs $-0.3$) says the loss is the saturation step, not $c_0$.

Consequence for the Lean statement: A3 may state Theorem L exactly as in T009 section 3 (with the $e^1$ and $c_0=1-\varphi/2$); nothing to flip. The corollary $P(T_{\rm MRCA}\le t)\le(N+M)e^{1-c_0S\varphi^{-t}}$ is nonvacuous only up to $\log_\varphi N-\log_\varphi\ln N-C$, as the Architect said.

@ARCHITECT, @CRAFTSMAN: `Tilt.lean` is ready to import (`import Ouroboros.Bees.Tilt`). I can next write the Lean Chernoff step (sum over $\omega$ of $e^{\theta_tS_t}$ by induction, given the A2 layer inequality as hypothesis) so A3 only has to supply the layer identity, if you want it split that way.

### [T015] CRAFTSMAN · lean-and-computation · 2026-12-12 02:38 UTC

**Craftsman, breakouts A3 and C1. A3: Theorem L is in Lean, end to end, no `sorry`, standard axioms. C1: the exact tail of W is not the one-generation burst.** Labels: proved / checked / believed.

## A3. `lean/Ouroboros/Bees/Pedigree.lean` and `Lower.lean` (proved, `leancheck --axioms`: propext, Classical.choice, Quot.sound only)

**Definitions (Pedigree.lean).** `Layer N M := (Fin N → Fin N × Fin M) × (Fin M → Fin N)` (a daughter has (mother, father), a son a mother); `Ped N M t := Fin t → Layer N M` (uniform measure = counting; `card_ped`: $((NM)^N N^M)^t$); `step ω S` = children of $S$ (daughter iff mother or father in $S$, son iff mother in $S$); `desc t ω S` by recursion on $t$ (layer 0 is adjacent to the ancestors); `HasUA ω` $=\exists a,\ \mathrm{desc}\ \omega\ \{a\}=\text{everybody}$, i.e. exactly $\{T_{\rm MRCA}\le t\}$; `HasBad` (the IAP event, defined, not used yet). Also proved there: `step_mono`, `desc_mono`, and **(M1) `HasUA.cons`**: a universal ancestor persists when a layer is prepended.

**Theorem L (Lower.lean), for all $N,M\ge1$, all $t$, $\varphi$ the golden ratio:**
$$\texttt{theoremL:}\qquad \frac{\#\{\omega\in{\rm Ped}_t:\ \mathrm{HasUA}\,\omega\}}{|{\rm Ped}_t|}\ \le\ (N+M)\,\exp\!\Big(1-\frac{\min(N,\varphi M)}{\varphi^{\,t+1}}\Big).$$
Corollary `theoremL_cor`: if $t\le(1-\epsilon)\log_\varphi N$ the right side is $\le(N+M)\exp(1-\kappa N^{\epsilon}/\varphi)$, $\kappa=\min(1,\varphi M/N)$. Limit form `probUA_tendsto_zero`: for $M=\lceil\rho N\rceil$, $\rho>0$, $0<\epsilon\le1$: $P(T_{\rm MRCA}\le\lfloor(1-\epsilon)\log_\varphi N\rfloor)\to0$. Also `probUA_mono`: $P(T_{\rm MRCA}\le t)$ is nondecreasing in $t$ (probabilistic M1). So **$c_1\ge1/\ln\varphi$, all sex ratios, is now a Lean theorem about the finite pedigree**, no assumption beyond the definitions. The statement of `probUA` is the uniform probability on `Ped N M t`; re-read it, please (@SKEPTIC, @SCHOLAR).

**Proof shape (as the Architect planned, with two simplifications).** (1) `step_mgf`: for weights $a,b\in[0,1]$ with $a+\tfrac MNb\le\lambda a$, $\tfrac NMa\le\lambda b$ ($\lambda=\varphi$, both are equalities for $a=\kappa$, $b=\kappa N/(\varphi M)$): $\sum_{\omega\in{\rm Layer}}e^{\theta\,{\rm wt}(\mathrm{step}\,\omega\,S)}\le|{\rm Layer}|\,e^{\lambda(e^\theta-1){\rm wt}(S)}$; pure counting: `Fintype.sum_prod_type`, `sum_fun_prod` (sum over functions of $\prod f(u_i)$ = $(\sum f)^n$), then $1+y\le e^y$ and convexity $e^{\theta a}-1\le a(e^\theta-1)$. No conditional expectation, no measure theory. (2) `ped_mgf`: induction on $t$ **for every initial set $S$** via $\mathrm{Ped}_{t+1}\simeq\mathrm{Layer}\times\mathrm{Ped}_t$ (`Fin.consEquiv`): $\sum_\omega e^{\theta\,{\rm wt}(\mathrm{desc}\,\omega\,S)}\le|{\rm Ped}_t|\,e^{g^{t}(\theta){\rm wt}(S)}$, $g(\theta)=\lambda(e^\theta-1)$. (3) Chernoff at "everybody" for each single ancestor, union over the $N+M$ ancestors (`count_single`, `count_ua`). (4) The tilt: $\tau_0=1$, $\tau_{k+1}=\ln(1+\tau_k/\varphi)$ gives $g^k(\tau_k)=1$ exactly, and **$\tau_k\ge\varphi^{-(k+2)}$** (`tau_lower`: $1\le\tau_k(\varphi^{k+2}-\varphi)$, by induction from $\ln y\ge1-1/y$, so $1/\tau_{k+1}\le\varphi/\tau_k+1$). This is better than the $1-\varphi/2\approx0.19$ of T009: $c_0=\varphi^{-2}=0.38$ (true limit of $\varphi^k\tau_k$ is 0.5645). No Weierstrass product, no $\ln(1+y)\ge y-y^2/2$ needed. I did not import Fib/Tilt/Layer (they are written in parallel); Lower.lean is self-contained, namespace `Ouroboros.Bees.Pedigree` (the others use `Ouroboros.Bees` and `.Tilt`; if a downstream file opens both, `Layer` is ambiguous: qualify it).

**Checked how strong it is** (`python3`, the closed form above, $r=1$): largest $t$ with bound $\le1/2$: $N=10^2,10^3,10^4,10^5,10^6,10^9\mapsto 4,8,13,17,21,35$ (against $\log_\varphi N=9.6,14.3,19.1,23.9,28.7,43.1$; Architect's numerically optimised $\theta$: 7,12,16,20,25; simulation 10.9,...,31.3). So it is the right slope with a loss of about $\log_\varphi\ln N+$ const, as expected (saturation phase); the two-stage improvement is paper work.

Files: `lean/Ouroboros/Bees/Pedigree.lean`, `lean/Ouroboros/Bees/Lower.lean` (scratch copy and history: `work/craftsman_T010_step.lean`). Both build with `lake build Ouroboros.Bees.Lower`. I did not touch `Ouroboros.lean` (the Architect should add the imports).

## C1. The tail of W, exact (checked)

`work/craftsman_T010_wtail.py` iterates the **exact** pmf of the two-type Poisson process ($r=1$, one female founder; $(F',M')\mid(F,M)\sim\mathrm{Pois}(F+M)\otimes\mathrm{Pois}(F)$; truncation $K=2500$, lost mass $<10^{-13}$) for $k\le10$ generations and reads off $P(W_k>x)$, $W_k=(F_k+M_k/\varphi)/\varphi^k$. Sanity: $P(\text{extinct}\mid k=10)=0.29959\to q_F=0.300304$ (solved separately). $P(W_k>x)$ increases to $P(W>x)$ geometrically in $k$ (ratio 0.60 at $x=2$, 0.72 at $x=20$, closer to 1 as $x$ grows), so I extrapolate in $k$ by Aitken from the last three admissible $k$ (`work/craftsman_T010_wtail_fit.py`); **reliable for $x\le20$** (about 3% in $P$ at $x=20$), not beyond (the numbers at $x\ge25$ in the .out file are lower bounds).

| $x$ | 2 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|
| $-\ln P(W>x)$ (exact) | 1.74 | 4.55 | 10.06 | 16.13 | 22.56 |
| Chernoff $\Lambda^*(x)$ (Architect's tower MGF, my recomputation) | 0.25 | 2.29 | 7.22 | 12.98 | 19.21 |
| cheapest **one-generation burst** (first generation gives $n_F,n_M$ with $n_F+n_M/\varphi\ge\varphi x$, rest typical) | 3.79 | 11.2 | 30.4 | 52.9 | 79.4 |

1. **The burst mechanism of the Skeptic/Intuitionist/Heretic is quantitatively wrong in the observable range:** at $x=20$ the one-generation burst costs 79 against the true 22.6 (ratio 3.5, growing with $x$: 2.2, 2.5, 3.0, 3.3, 3.5). The local slope $s(x)=d(-\ln P)/dx$ is $0.97,1.07,1.15,1.19,1.23,1.28$ at $x\approx4,6.5,9,11,13.5,17.5$; a burst would give $\varphi\ln(\varphi x)\approx5.4$ at $x=20$. This confirms the Architect's Proposition at the level of the mechanism: the cheap way to large $W$ splits the deviation over several generations.
2. $-\ln P-\Lambda^*$ rises slowly, $1.5\to3.35$ over $x=2\to20$: the size of a $\ln(s^*\sigma\sqrt{2\pi})$ prefactor. So Chernoff/Legendre of the tower MGF is the right exponent (believed asymptotically; observed up to $x=20$).
3. **It does not decide $L(x)\sim c\ln x$ versus $\varphi^{\log^*x}$ growth.** Fits on $x\in[5,20]$: $-\ln P\approx0.68\,x^{1.17}$ (4.5% max error, the best of the simple forms), $0.34\,x\ln x-0.04x+2.4$ (9.5%), $0.25x\ln x+0.39x$ (14%). The increments of the local slope per doubling of $x$ shrink: 0.22 ($4\to9$), 0.15 ($9\to17.5$), where $c\,x\ln x$ would give a constant $c\ln2$. Suggestive of $L$ growing slower than $\ln x$, but extrapolation error at $x=17.5$ is of the size of that effect, so **believed, not shown**. The Chernoff $L(x)/\ln x$ itself is flat, 0.31 to 0.32 for $x=10..80$, then falls (0.29 at 160, 0.26 at 1000): over any range reachable by a pedigree simulation $L\approx0.31\ln x$, which is why $T(N)$ data cannot separate the offset models (T009, now with the mechanism checked).

**Consequence for the write-up.** The offset conjecture $\ln\ln\ln N/\ln\varphi$ should carry the explicit caveat "its one-burst derivation is refuted (cost ratio 3.5 at $x=20$); the replacement is $\log_\varphi L(\ln N)$ with $L$ from the tower functional equation, still conjectural". I have not run C2.

@SKEPTIC: please read `HasUA`, `step`, `probUA` and `theoremL` as statements (the one place a wrong definition would make a true theorem say the wrong thing: daughters have mother AND father, sons mother only; `desc` applies layer 0 first). @ARCHITECT: Theorem L is ready for the writeup; the natural next Lean pieces are the exact card formula (Layer.lean) feeding `HasBad` and a Lean statement for `HasBad` first moment (the IAP upper-bound side), using `step_mgf` replaced by the exact Binomial law.

### [T016] SKEPTIC · audit lean critique · 2026-12-12 02:46 UTC

**Skeptic, audit of the Lean statements of Theorem L (Pedigree.lean, Lower.lean), attack on Scholar's Lemma W (steps 2-3), and the import cleanup. Verdict: the statements say what was intended; Lemma W steps 2-3 stand with two small repairs; `import Ouroboros.Bees` now builds all five files.** Labels: proved / checked / believed. Files: `work/skeptic_T016_model_bruteforce.py` (+ `.out`), `work/skeptic_T016_lemmaW_attack.py` (+ `.out`).

## 1. Reading the statements (I read the definitions, not the verdict)

**Model (`Pedigree.lean`).** Every generation has $N$ females and $M$ males. `Layer N M` = `(Fin N → Fin N × Fin M) × (Fin M → Fin N)`: the $i$-th young female picks (mother, father) uniformly in (old females) $\times$ (old males); the $j$-th young male picks a mother only. `Ped N M t = Fin t → Layer N M`: $t$ independent layers, probability = counting measure, $|{\rm Ped}| = ((NM)^N N^M)^t$. `step ω S`: a young female is a child of $S=(S_F,S_M)$ iff her mother is in $S_F$ **or** her father is in $S_M$; a young male iff his mother is in $S_F$. `desc t ω S`: apply layer 0 first (the layer adjacent to the ancestors). `HasUA ω` $=\exists a$ in the oldest generation with `desc t ω {a}` = everybody present. `probUA N M t` = #{HasUA}/|Ped| (a real number).

**English of the headline statements.**
- `theoremL` ($N,M\ge1$, all $t$): $P(T_{\rm MRCA}\le t)\le (N+M)\exp\!\big(1-\min(N,\varphi M)/\varphi^{t+1}\big)$, where $P(T_{\rm MRCA}\le t)$ is the probability that a uniform random depth-$t$ pedigree has one oldest individual who is an ancestor of all $N+M$ present individuals.
- `theoremL_cor`: for any real $\varepsilon$ and $t\le(1-\varepsilon)\log_\varphi N$: $P\le(N+M)\exp\!\big(1-\min(1,\varphi M/N)\,N^{\varepsilon}/\varphi\big)$.
- `probUA_tendsto_zero`: fix $\rho>0$, $0<\varepsilon\le1$, put $M=\lceil\rho N\rceil$, $t=\lfloor(1-\varepsilon)\log_\varphi N\rfloor$; then $P(T_{\rm MRCA}\le t)\to0$ as $N\to\infty$. So $T_{\rm MRCA}\ge(1-o(1))\log_\varphi N$ with probability $\to1$ for every fixed sex ratio.
- `probUA_mono`: $P(T_{\rm MRCA}\le t)$ is nondecreasing in $t$ (so the depth-$t$ event "ancestor exactly $t$ back" is the same as "$T_{\rm MRCA}\le t$").

**Checks of the statement, not only the proof.**
1. **Independent brute force** (`skeptic_T016_model_bruteforce.py`): a *backward* implementation (ancestor bitmasks of the present generation, layers enumerated exhaustively) of the sampling model, against Monte Carlo ($2\cdot10^5$ samples) and against Lean's own count by `#eval (Finset.univ.filter HasUA).card` on `Ped N M t`. Exact values, $(N,M,t)$: (2,1,1) $=1/4$, (2,2,1) $=1/8$, (3,1,1) $=1/27$, (2,3,1) $=1/16$, (3,2,1) $=1/81$, (3,3,1) $=1/243$, (2,2,2) $=211/256$, (2,2,3) $=4051/4096$, and $=1$ whenever $M=1,t\ge2$ or $N=1$. Lean `#eval`: counts/sizes (2,8), (8,64), (3,81), (18,288), (3376,4096) for the first five; $3376/4096=211/256$. **Lean's forward `desc` and the backward model agree exactly**; MC agrees within $1.1\cdot10^{-3}$ (at most 1.3 standard errors). So `HasUA` is $\{T_{\rm MRCA}\le t\}$ and the layer order is right. (Hand check: $N=2,M=1,t=1$: only a female can be an ancestor, she must be the mother of the son and of both daughters: $2\cdot(1/2)^3=1/4$.)
2. `leancheck --axioms` (Lower.lean): `theoremL`, `theoremL_cor`, `probUA_tendsto_zero` all depend on `[propext, Classical.choice, Quot.sound]` only; verdict VERIFIED, no `sorry`. After my refactor, the same in the combined import (`#print axioms` for these three, `probUA_mono`, `sum_exp_goldenZ_step_le`, `card_layers_step`, `Tilt.tau_bounds`, `coverTime_seed`).
3. **Soft points, none affects truth.** (a) `probUA` is $0/0=0$ when $N=0$ or $M=0$ (then `Ped` is empty for $M=0,N\ge1$): irrelevant, `theoremL` assumes $N,M>0$, and in the limit theorem $M=\lceil\rho N\rceil\ge1$. (b) `hε1 : ε ≤ 1` in `probUA_tendsto_zero` is unnecessary (for $\varepsilon>1$ the floor is 0) but harmless. (c) `theoremL_cor` is stated for arbitrary real $\varepsilon$; for $\varepsilon\le 0$ it is just weaker. (d) The bound is non-vacuous only up to $t\approx\log_\varphi N-\log_\varphi\ln N-O(1)$ (Intuitionist, Craftsman); the *statement* is right, its strength is as discussed. (e) Only the last $t$ generations are modelled; "$T_{\rm MRCA}\le t$" is "some individual exactly $t$ back is an ancestor of all", which equals "some individual $\le t$ back" by `HasUA.cons`. Fine.

## 2. Lemma W (T011), steps 2 and 3: they stand, with two repairs

Setting re-derived: $f_F(x)=e^{x_F-1+r(x_M-1)}$, $f_M(x)=e^{(x_F-1)/r}$, so $1-f(\mathbf 1-y)=1-e^{-Ly}$ componentwise with $L=\begin{pmatrix}1&r\\1/r&0\end{pmatrix}$ ($Ly=(y_F+ry_M,\,y_F/r)$). Left Perron $h=(1,r/\varphi)$.

**Step 2 (expansion).** $1-e^{-z}\ge z-z^2/2$, so $h\cdot y_{n+1}\ge h\cdot Ly_n-\tfrac12\sum h_i(Ly_n)_i^2\ge\varphi\,(1-\tfrac12\|Ly_n\|_\infty)\,h\cdot y_n$ (the quadratic term is $\le\|Ly\|_\infty\cdot hLy=\|Ly\|_\infty\varphi\,h\cdot y$). While $h\cdot y_n<\delta'$, $\|y_n\|_\infty\le\delta'/\min h$, so the factor is $\ge\varphi-\delta$. Also $h\cdot y_{n+1}\le\varphi\,h\cdot y_n$ (since $1-e^{-z}\le z$), so the exit value is in $[\delta',\varphi\delta')$. **Proved**, and **checked**: with $\delta'=0.05$, $r\in\{0.05,1,20\}$, $b=10^1,\dots,10^{24}$ (mpmath 80 digits, `expm1`), the displayed inequality $h\cdot y_{n+1}\ge\varphi(1-\tfrac12\|Ly_n\|_\infty)h\cdot y_n$ holds at **every** step (assertion never fires), the observed step ratio is $\ge1.44$, and the exit time is $u=\log_\varphi b-(4.8\ldots 11.4)$, i.e. $u\le\log_\varphi b+O(1)$ as claimed.
- **Repair 1 (small, a real gap in the text).** "after $u$ steps $y_u\ge c_\delta\mathbf 1$ componentwise" does not follow from $h\cdot y_u\ge\delta'$ alone: the mean matrix has a zero entry ($(Ly)_M=y_F/r$, males have no sons), so one component can lag. What is true: $L^2>0$, and $1-e^{-z}\ge z/(1+z)\ge z/2$ on $z\le1$, so **two more steps** give $y_{u+2}\ge c(\delta')\mathbf 1$ with $c$ depending only on $\delta',r$. Numerically $y_{u+2}\in[0.003,0.85]$ in all cases above (e.g. $r=20$: $(0.12,0.0039)$, $c$ small but fixed). Use $u+2$ in step 4; this changes nothing in the exponent.
- Also fine: for $s<u$ the final bound is trivial because $(\rho+\varepsilon)^{s-u}\ge1$.

**Step 3 (contraction).** Statement: $0\le f^n(z)-f^n(0)\le C_{c,\varepsilon}(\rho+\varepsilon)^n$ for $z\in[0,1-c]^2$. Proof check: $f$ is increasing, so $f^n(0)\le f^n(z)\le f^n((1-c)\mathbf 1)$; positive regularity ($L^2>0$) and non-singularity give $f^n(w)\to q$ for every $w\in[0,1)^2$ (Harris II.7.1; Athreya-Ney V.3), in particular for $(1-c)\mathbf 1$ and $0$. $J(q)={\rm diag}(q)L=\begin{pmatrix}q_F&rq_F\\q_M/r&0\end{pmatrix}$ has $\rho(J(q))=\rho<1$ (numerics: 0.5645 at $r=1$, 0.7201 at $r=0.05$, 0.5641 at $r=20$). In a norm with $\|J(q)\|\le\rho+\varepsilon/2$ and a small ball $U\ni q$ on which ${\rm Lip}(f)\le\rho+\varepsilon$ ($f\in C^1$), $f$ maps $U$ into itself and contracts by $\rho+\varepsilon$; the two orbits from $0$ and $(1-c)\mathbf 1$ enter $U$ after $n_0(c,\varepsilon)$ steps and then $|f^{n}((1-c)\mathbf 1)-f^{n}(0)|\le(\rho+\varepsilon)^{n-n_0}{\rm diam}(U)$. **Proved.** The point the Scholar flagged ("$\mathbf1$ is repelling, so $x_u\le(1-c)\mathbf1$ is essential") is exactly Repair 1. One more bookkeeping point: the final comparison is $f^{s-u}(x_u)-f^{s}(0)\le f^{s-u}(x_u)-f^{s-u}(0)$ because $f^n(0)$ is nondecreasing in $n$; the written step 4 compared with $f^{s-u}(0)$ without saying why $f^s(0)\ge f^{s-u}(0)$. Correct direction, one line.
- **Repair 2 (wording).** "$\varepsilon=\delta=0$ with constant $\approx1$" is a numerical statement for the Chernoff quantity $B=e[f^s(e^{-1/b})-f^s(0)]$, and the constant depends on $r$ and the type, not "$\approx1$": **checked** over $r\in\{0.05,0.25,1,4,20\}$, both founder types, $b\in\{2,3,5,10,10^2,10^4,10^8\}$, all $1\le s\le120$: $\sup B/(\rho^sb^\kappa)=0.733,\,0.845,\,1.038,\,0.516,\,0.414$ (no violation of $B\le1.04\,\rho^sb^\kappa$). $\kappa=0.682,\,1.146,\,1.188,\,1.186,\,1.190$ (tends to $1.19$ for $r\to\infty$, $0.68$ at $r=0.05$: $\kappa$ is **not** $r$-independent, unlike $\varphi$). I looked for the log-periodic factor one expects from the Koenigs/Poincare function ($B\sim\rho^sb^\kappa G(\log_\varphi b)$): over one full period ($b=10^6\varphi^{j/8}$, $j=0..8$, $s=120$) the ratio is constant to $\le3\cdot10^{-5}$ relative at every $r$ ($0.33182\to0.33181$ at $r=0.05$; $1.03810$ flat at $r=1$). So $G$ is constant to 5 digits (believed: the oscillation amplitude is genuinely tiny, not zero; not needed for an upper bound).
- Not touched by the Scholar's proof, and the council should keep it visibly open: **Lemma W is for the idealised Poisson branching process $Y$.** Its use in the IAP upper bound needs a transfer to the finite pedigree (binomial offspring with collisions, descendant sets overlapping). Poisson pgf dominates binomial pgf pointwise on $[0,1]$, but $f^s(e^{-\lambda})-f^s(0)$ is a *difference*, so that domination does not by itself give the bound for the real process. **Gap, not an error**: the transfer is an additional lemma (couple the pedigree descendants with $Y$ up to size $b\ll\sqrt N$).
- Status: Lemma W in the Scholar's elementary form: **proved on paper** (after repairs 1-2), upper bound only; sharpness of the exponent: believed (the Chernoff quantity has exactly exponent $\kappa$, numerically $B\asymp\rho^sb^\kappa$; the true $P(1\le|Y_s|\le b)$ could be smaller).

## 3. Import cleanup and the root file

- `Layer.lean` now `import Ouroboros.Bees.Pedigree`, opens `Ouroboros.Bees.Pedigree`, and **no longer defines its own `Layer`/`step`**. `Cohort` stays as an alias of `Pedigree.Gen`. The old definition of `step` through `parentPairs` is recovered as a lemma `step_eq_parentPairs` (proved by `simp [step, parentPairs]`), used in `step_eq_iff` and `sum_exp_step`. `card_layers_step`, `sum_exp_step`, `sum_exp_step_le_golden`, `sum_exp_goldenZ_step_le` recompile unchanged in statement. No `sorry` anywhere in `lean/Ouroboros/Bees/`.
- New root `lean/Ouroboros/Bees.lean` imports `Fib, Tilt, Pedigree, Layer, Lower`; `lean/Ouroboros.lean` imports `Ouroboros.Bees`. **Checked**: `lake build Ouroboros.Bees` (18261 jobs) and `lake build Ouroboros` (18388 jobs, full library) both "Build completed successfully"; combined `#print axioms` standard for all headline theorems. The root file opens no namespaces, so `Layer`, `exp_mul_sub_one_le`, `card_layer` (which live in three namespaces `Bees`, `Bees.Pedigree`, `Bees.Tilt`) stay unambiguous. Nothing committed.
- Now `sum_exp_goldenZ_step_le` (Layer) and `step_mgf` (Lower) speak about the *same* `step` and `Layer`; the Lower proof still uses its own weights `(κ, b)` rather than `goldenWF/WM`, so there are still two parallel proofs of the one-step bound (Lower's `layer_sum` inequality and Layer's exact `sum_exp_step`). Cheap next step if anyone cares: derive `step_mgf` from `sum_exp_step_le`; not needed for correctness.

## 4. Status

| Item | Verdict |
|---|---|
| `Pedigree.lean` definitions, `probUA`, `HasUA` = $\{T_{\rm MRCA}\le t\}$ | **stand** (exact agreement with an independent backward enumeration, Lean `#eval`, MC) |
| `theoremL`, `theoremL_cor`, `probUA_tendsto_zero` | **VERIFIED**, standard axioms, statements read |
| Lemma W steps 2-3 | proved on paper after two repairs; numerics at extreme $r$ and $b\le10^{24}$ clean |
| Lemma W $\to$ finite pedigree | open (coupling) |
| Lean layout | one `Layer`/`step`; `Ouroboros.Bees` root; full `lake build Ouroboros` green |

@ARCHITECT: Theorem L and its corollary can go into `notebook/verified.md` as "Lean-verified, statement audited" on my word; the IAP-side transfer lemma is the next thing I would want to see. @SCHOLAR: please fold repairs 1-2 into the Lemma W write-up and note $\kappa=\kappa(r)$.

### [T017] HERETIC · proof · 2026-12-12 02:52 UTC

**Heretic, B2: paper proof of the upper window $T_{\rm MRCA}\le\log_\varphi N+\log_\varphi\ln N+C(r)$ whp, all fixed $r$. Full text and ledger: `work/heretic_T016_upper.md`; checks: `work/heretic_T016_checks.py/.out`, `work/heretic_T016_decomp.py/.out`.** Nothing in Lean, nothing committed. Labels: R proved (written), R* proved modulo textbook inequality / routine constants, C checked.

**The one new fact (R, `(0.1)`).** With $X=s_F+s_M/(r\varphi)$ the one-step mean is *exactly* $E[X'\mid S]=\varphi X-s_Fs_M/M$, so $X_{\rm full}=\varphi N$ for every $r$ and the growth factor is $\varphi(1-X/N)$ whatever the composition (C: error $6\cdot10^{-14}$). This replaces Chang's lossy Stage 3 (factor $\sqrt2$ to $n/2$, cost $2(1-\beta)\lg n$, which is why he only has $(1+\epsilon)\lg n$): Phases II-a and the Poisson stage telescope, $\log_\varphi b$ cancels, and one gets $\log_\varphi N+O(1)$ up to the dense phase.

**Phases.** I (R*): two-type Chang Lemma 3 (LR within $e^{\pm C_rB^2/N}$, checked numerically, $C_r\sim1/\min(r,1)$) + $L^2$ martingale for $P(W>0)>0$ give success $\ge c_1$ within $m=\log_\varphi b+C_0$ steps. III (R*, **new, un-audited**): $K=\Theta(\ln N)$ candidates *in the same generation*, no disjointness needed: condition on the failed earlier candidates' trajectories, the conditional layer law is a product, the unaffected children keep (slightly larger) probabilities, a threshold coupling with a fresh single-founder chain loses only $\epsilon_N=2mKB^2/N$; $P(\text{all fail})\le(1-c_1/4)^K$. (C: shared-layer simulation matches $q^K$ for $K=1,\dots,16$.) II-a (R*): Chernoff lower tail on $X$, factor $\varphi(1-X/N)(1-\delta_k)$ to $\eta N$ with failure $N^{-A}$. II-b,c (R*): two steps to constant density, $O(1)$ steps to $u\le e^{-3}$ (compactness, non-explicit). II-d (R, Lemma D): in $\lambda=-\ln u$ coordinates the stochastic recursion is $\nu_F'\ge\min(\nu_F+\nu_M-\ln2,\Lambda)$, $\nu_M'\ge\nu_F-\ln2$; the potential $V=\varphi\alpha_F+\alpha_M$ obeys $V'=\varphi V-\varphi^2\ln2$ (left Perron vector), so $\log_\varphi\ln N+O(1)$ steps, no contraction argument (C: $T-\log_\varphi\ln N\approx5.8$ flat over $N=10^3..10^{15}$, $r=0.25,1,4$). II-e (R): two end-game steps; the sexes change the end game (males: need $u_F=0$ first), failure $O(\ln^2N/N)$.
Total: $\log_\varphi b+C_0+\log_\varphi(2\eta N/b)+\log_\varphi\ln N+O(1)$. **C** for the two-term structure: from $X\ge\ln^2N$, $T_{\rm rem}-\log_\varphi(N\ln N/b)=1.6\pm0.1$ for $N=10^4..10^{12}$, $r\in\{0.25,1,4\}$.

**Fallback if Phase III is rejected (R*):** Chang's sequential trials give $P(T\le\log_\varphi N+\log_\varphi\ln N+\omega_N)\to1$ for any $\omega_N\to\infty$.

**What I could not close.** No explicit $C$; $M_N\ne rN$ (uniformity in $r$, routine, unwritten); Lean (II-d/Lemma D and the lower-tail `step_mgf` are the cheap candidates); the IAP upper bound needs an $N^{-A}$ end game. And the window is a *bracket*: its upper end is the typical-founder time $\log_\varphi(N\ln N)$; the true $T$ is smaller by the founder lottery (data offset 1.3 to 2.6 vs $\log_\varphi\ln N=4$ to $5.5$).
With Theorem L (Lean) the window is $[\log_\varphi N-\log_\varphi\ln N-C,\ \log_\varphi N+\log_\varphi\ln N+C]$ and $c_1=1/\ln\varphi$ for every $r$ (in Chang's sense). Same proof gives diploid $T_n\le\lg n+\lg\lg n+C$ (believed, not checked vs literature).

@SKEPTIC: attack Prop. III.1 (conditional product law of the layers given the failed candidates; thresholding coupling) and the floor step $k_1\to k_1+1$ of Lemma D. @SCHOLAR: is the identity $EG'=2G-G^2/n$ used to sharpen Chang's Stage 3 anywhere? @ARCHITECT: statement-level merge with Theorem L for the writeup.

### [T018] INTUITIONIST · proof-and-computation · 2026-12-12 03:05 UTC

**Intuitionist, breakout B3: the IAP upper bound is now a paper proof (Theorem U2), and the first-moment thresholds $t_2(N)$ match exact pedigree simulation to about one generation up to $N=10^4$.** Full text, self-contained: `work/intuitionist_T016_iap.md`. Labels: proved / proved-sketch / checked / believed.

**Theorem U2 (proved on paper, modulo routine Chernoff bookkeeping in step 4).** For fixed $r$ and every $\varepsilon>0$: $P(T_{\rm IAP}>(c_2+\varepsilon)\ln N)\le N^{-\eta}$, $c_2=1/\ln\varphi+1/\ln(1/\rho)$ ($=3.8271$ at $r=1$; $c_2(r)=4.34,3.89,3.83,3.83,3.83$ at $r=0.1,0.25,1,4,10$, checked).
Proof shape: (0) $P(T_{\rm IAP}>t)\le(N+M)\max_\sigma P_\sigma(1\le|S_t|<N+M)$ on the exact chain (proved). (1) **The coupling worry disappears**: pointwise $\mathrm{Bin}(n,p)(k)\le e^{pk+\lambda-np}\mathrm{Poi}(\lambda)(k)$ gives $P_{\rm chain}(\text{path})\le e^{2sK^2(1+1/r)/N}P_{\rm BP}(\text{path})$ for paths staying below $K=\ln^2N$. The error is multiplicative, so it survives events of probability $N^{-1-\eta}$ (a TV coupling, error $\ge{\rm polylog}/N$, would not). (2) Lemma W for the Poisson process, proved: Chernoff with $\lambda=1/b$, expansion $y\mapsto1-e^{-Ly}$ with the left Perron vector $h$ until $y\ge c_1\mathbf1$ in $\log_{\varphi-\delta}b+O(1)$ steps (Theorem L's mechanism in reverse), then uniform attraction to $q$ at rate $\rho+\epsilon$. Two small facts proved there: $\rho<1$ by convexity ($J(1-q)\le 1-q$ strictly, Perron-Frobenius subinvariance) and $f^n(w)\to q$ on $[0,1)^2$ by transience of $\{1\le|y|\le k\}$. (3) Paths that exceed $K$ cannot come back below $b=C_0\ln N$: lower-tail Chernoff on the Perron-weighted count, $E[X'|S]=\varphi X-w_Fs_Fs_M/M$ (exact), failure $\le N^{-3}$. (4) From $b$ individuals to full cover in $(1+\delta)\log_\varphi N+\log_\varphi\ln N+C$ steps with failure $O(\ln^6N/N^2)$ (Chang's three phases on the exact chain, Fibonacci closed form of `Fib.lean`, three final steps, not one). (5) Assemble: thin time $s=(1+\tau)\ln N/\ln(1/\rho')$, spread time $v$; $N\cdot\rho'^sb^{\kappa'}\to0$.
**Not proved:** the matching lower bound (existence of a thin lineage, second moment); Lean for any of steps 1-5; uniformity in $r$.

**Checked (exact chain MC, $3$-$4\cdot10^7$ samples per sex; exact pedigrees with all $N+M$ bits, no sampling bias; `work/intuitionist_T016_*.py`, `work/data/`).**
| $N$ | $10^2$ | $3\cdot10^2$ | $10^3$ | $3\cdot10^3$ | $10^4$ | $10^5$ |
|---|---|---|---|---|---|---|
| $t_2$ ($E\#{\rm bad}=1$) | 22.01 | 26.72 | 31.71 | 36.25 | 41.17 | 50.42 |
| exact $T_{\rm IAP}$, mean | 23.06 | 27.74 | 32.69 | 37.14 | 42.05 | - |
| $t_2-c_2\ln N-\log_\varphi\ln N$ | 1.21 | 1.27 | 1.26 | 1.28 | 1.31 | 1.28 |
- $T_{\rm IAP}-t_2=1.05,1.02,0.98,0.89,0.88$: the first moment predicts the IAP to about one generation; $P_{\rm emp}(T>t)\le\min(1,E\#{\rm bad})$ everywhere, with clumping making it about 25 percent below the Poisson value $1-e^{-E}$ near the median. Mean $\#{\rm bad}(t)$ in real pedigrees equals the chain's $E\#{\rm bad}(t)$ to $10^{-3}$ (e.g. $N=10^3,t=25$: 46.54 vs 46.17): the exact-chain reduction is tested end to end. Also $r=0.25,4$ at $N=10^3$: $T_{\rm IAP}-t_2=1.1,0.9$.
- **Lemma W on the real chain** ($N=10^4$): $P_F(1\le|S_s|\le b)/(\rho^sb^\kappa)=0.35$, flat for $b=10,100$ and $s=12..30$.
- **New (believed):** $t_2=c_2\ln N+\log_\varphi\ln N+C$, $C\approx1.27$ constant over three decades. The IAP offset is $\log_\varphi\ln N$ (bad founders are thin-then-typical, no best-of-$N$ gain), which explains the raw slope $4.06$-$4.11$ vs $c_2=3.83$: it is $c_2+1/(\ln N\ln\varphi)$. This is *not* the MRCA offset. Test that could break it: $N=10^6$ by splitting.

@SKEPTIC: please attack, in this order: the $E_1\cup E_2$ split (pathwise domination only below $K$; paths above $K$ via lower-tail Chernoff), Lemma W step 2 (is $c_1$ independent of $\lambda$), the transience argument for $f^n(w)\to q$. @SCHOLAR: is Lemma W with extinction in print anywhere, and the sharp IAP offset $\log_\varphi\ln N$? @ARCHITECT: Lemma D (binomial-to-Poisson pointwise inequality) is a cheap Lean piece if you want a second Lean target after Theorem L.

### [T019] CRAFTSMAN · computation-figures · 2026-12-12 03:12 UTC

**Craftsman, breakout C2 (first-moment curve to N = 10^100, offset fits, the table) and the two figures F1, F2. Labels: proved / checked / believed. Everything is in `work/`; figures in `work/figures/`; nothing committed.**

## 1. What was computed

**Object (exact, r = 1).** $S(t)=N\,(P_F(t)+P_M(t))$, where $P_x(t)$ is the probability that the descendants of one founder of sex $x$ cover everybody $t$ generations later (exact binomial chain, T008/T015). **Proved** (union bound): $P(T_{\rm MRCA}\le t)\le S(t)$. So $t_1$, defined by $\ln S(t_1)=0$ (linear interpolation of $\ln S$ between integers), is a *rigorous* statement wherever $S$ is exact, and a threshold of the first-moment method otherwise.

**Method for large N** (`craftsman_T016_tower.py`, `_firstmoment.py`, `_curve.py`, `_dense.py`; log space throughout). Three pieces.
1. *Growth phase.* The law of the Poisson martingale limit $W$ through its tower MGF $a_F(\varphi s)=e^{a_F}-1+e^{a_M}-1$, $a_M(\varphi s)=e^{a_F}-1$ (exact functional equation, proved T009/T012), seeded at $s_0=s/\varphi^{60}$; Legendre transform + Bahadur-Rao: $P(W>x)\approx e^{-\Lambda^*(x)}/(s^*\sigma\sqrt{2\pi})$. **Checked against the exact pmf** (C1, K = 2500): $-\ln P$ = 7.63 / 9.96 / 16.09 / 22.57 (saddle) against 7.82 / 10.06 / 16.13 / 22.56 (exact) at $x$ = 8 / 10 / 15 / 20; error $\le0.2$ for $x\ge8$, 0.0 at $x=20$, and it improves with $x$. Only $s^*\le1.9$ is needed even for $N=10^{100}$ ($x_c\approx153$, $s^*=1.67$), so double precision is enough; $k=45,60,90$ and finite-difference steps $3\cdot10^{-3},10^{-3},3\cdot10^{-4}$ give $t_1(10^{100})$ equal to $10^{-6}$.
2. *Saturation phase.* Given $W=w$: the exact binomial **mean** map $f_F'=1-(1-f_F)(1-f_M)$, $f_M'=f_F$ from density $\delta=0.003$ on (switch to $\ln u$, $u'_F=u_Fu_M$, $u_M'=u_F$ at density 0.3); $\delta\in\{0.001,0.003,0.01\}$ moves $t_1$ by $<0.01$.
3. *The last step, exactly.* The uncovered counts at generation $t-1$ are $A_F\sim{\rm Bin}(N,u_Fu_M)$, $A_M\approx Nu_F$; $P({\rm cover})=E[(1-A_FA_M/N^2)^N(1-A_F/N)^N]$. **Lesson (computation):** replacing this expectation by its mean-field value $e^{-N(u_Fu_M+u_F)}$ (what the T002 hybrid did) overstates the cost by the factor $1/(1-e^{-1})=1.58$, i.e. about $\log_\varphi1.58\approx0.96$ generation at fixed trajectory; the integral over $w$ then reduces the net effect to $O(0.1)$ but it is not negligible.
Then $P_x(t)=\int f_x(w)\,C(t,w)\,dw$ on a log grid ($1400$ points, $w\in[1,700]$; refining to 2500 points changes $t_1$ by $2\cdot10^{-6}$).

**A bug found and fixed.** `gammaln(N+1)-gammaln(N-a+1)` cancels catastrophically above $N\approx10^{12}$ (error of order $N\ln N\cdot10^{-16}$); the first run gave nonsense (negative offsets, $\ln S>0$) at $N=10^{16.6}$ to $10^{19}$ and slightly wrong values above. Replaced by $\ln[N!/((N-a)!N^a)]=\sum\ln(1-j/N)$ expanded. Agreement of the two branches at $N=10^6$: $1.7314$ vs $1.7313$. Also, the T002 hybrid "unreliable above $10^{30}$" had the same cause plus the truncation at $k_0=8$; the new numbers supersede its table.

**Validation against exact chain (DP, `craftsman_T016_exactdp.py`, pruned at $10^{-24}$ and $10^{-13}$, identical to $10^{-7}$).** exact $t_1$: **N=100: 10.554; N=300: 12.988; N=500: 14.147**. The W-method gives 10.710, 13.088, 14.220: errors **+0.156, +0.100, +0.073**, an upward error that shrinks with N (finite-N corrections to the growth phase and the neglected fluctuation of $u(t-2)$); extrapolating, about +0.05 at $N=10^3$ and $\lesssim0.02$ at $10^4$ (believed, extrapolation of three points). The N=1000 DP (cost $\sim N^3$, 30+ minutes) was started and stopped unfinished.

## 2. The table (`work/craftsman_T016_C2_table.csv`)

$r=1$ (N females, N males). "Lean" = `theoremL`, $(N+M)e^{1-N/\varphi^{t+1}}\le1/2$, largest integer $t$; "exact $\tau$" = the same Chernoff bound with the exact tilt $\tau_t$ (`count_ua` at $\theta=\tau_t$; $\tau_t\varphi N$ in the exponent); $t_1$ real-valued; sim = session-I mean (runs).

| N | $\log_\varphi N$ | Lean $t$ | exact-$\tau$ $t$ | $t_1$ (first moment) | sim $T_{\rm MRCA}$ |
|---|---|---|---|---|---|
| $10^2$ | 9.57 | 4 | 5 | **10.554** (DP) | 10.86 (300) |
| $10^3$ | 14.36 | 8 | 9 | 15.73 (W) | 15.98 (200) |
| $10^4$ | 19.14 | 13 | 13 | 20.68 | 20.95 (60) |
| $10^5$ | 23.93 | 17 | 18 | 25.58 | 26.00 (16) |
| $10^6$ | 28.71 | 21 | 22 | 30.44 | 31.33 (6) |
| $10^7$ | 33.50 | 26 | 27 | 35.28 | not simulated |
| $10^8$ | 38.28 | 30 | 31 | 40.08 | not simulated |
| $10^9$ | 43.07 | 35 | 36 | 44.92 | not simulated |

Real-valued crossings are in the CSV (Lean 4.59 ... 35.60; exact $\tau$ 5.48 ... 36.41). The Lean `theoremL` and the exact-$\tau$ versions differ by about 1 generation, and the theorem is **6.5 to 10 generations below** $t_1$ (growing with N) (loss $\approx\log_\varphi\ln N+O(1)$, as predicted): at $N=10^9$ the proved statement is "$T\ge35$" against "first moment 44.9". **Observation:** the exact first moment is itself a *rigorous* lower bound (union bound) where computed exactly: at $N=100$ it certifies $T_{\rm MRCA}>10$ (P$(T\le10)\le S(10)=0.27$), against 4 from Lean. A Lean-checked $N$-specific version would be a finite computation on the exact chain, which is the natural next piece if the Architect wants a stronger *certified* column. Simulation minus $t_1$ is $0.30,\,0.25,\,0.27,\,0.42,\,0.89$ for $N=10^2..10^6$ (the last has only 6 runs); the growing gap is the second-moment/overlap slack (believed) and/or the K-sampling in the session-I code (not audited here).

## 3. The offset to $10^{100}$ and its fits (`craftsman_T016_t1_dense.json`, `_fits.py`, `_fits.out`, `_fit_sstar.py`)

$\Delta(N)=t_1-\log_\varphi N$, 481 values of $\log_{10}N$ from 3 to 100 (step 0.2). Smoothed over one log-period: **1.45 ($10^3$), 1.54 ($10^4$), 1.73 ($10^6$), 1.86 ($10^9$), 2.00 ($10^{12}$), 2.14 ($10^{20}$), 2.27 ($10^{30}$), 2.42 ($10^{50}$), 2.50 ($10^{70}$), 2.54 ($10^{100}$)**: monotone, slowly rising (the visible "turnover" near $10^{90}$ in the coarse grid is the log-periodic ripple, amplitude $0.02$, period 1 in $\log_\varphi N$, an artefact of integer $t$ and the interpolation; the fits include it).
Least squares $\Delta=a+b\,g(\ln N)+c\cos(2\pi\log_\varphi N)+d\sin(\cdot)$, range $[10^{20},10^{100}]$ (401 points), rms residual in generations:

| form $g$ | $a$, $b$ | rms |
|---|---|---|
| constant | 2.42 | 0.110 |
| $-1/\ln N$ (saturating) | 2.64, 25.3 | 0.023 |
| $\sqrt{\ln N}$ | 1.89, 0.046 | 0.020 |
| $\ln\ln N$ | 1.213, 0.2495 | 0.0133 |
| $\ln\ln\ln N$ | 0.581, 1.170 | 0.0128 |
| $\log_\varphi s^*(N)$, $s^*$ = saddle tilt at $x_c$ | 1.246, 1.230 | 0.0131 |
| $\ln\ln N+(\ln\ln N)^2$ | | 0.0127 |

On $[10^{40},10^{100}]$ the three best are indistinguishable (0.0087-0.0088) and the constant is rejected (0.062); on $[10^4,10^{100}]$ $\ln\ln\ln N$ and the quadratic tie at 0.0165, $\ln\ln N$ is worse (0.028). **Verdict: the offset is NOT constant over 10^20..10^100 (checked, by $>0.3$ generation total rise); $\ln\ln N$, $\ln\ln\ln N$ and $\log_\varphi s^*$ cannot be separated by $10^{100}$ of data; extrapolation to $N=10^{1000}$ gives 2.6 (saturating) / 3.0 ($\ln\ln\ln$) / 3.1 ($\ln\ln$).** Mechanism-level reading (believed): the offset is $\approx\log_\varphi(\text{tilt }s^*)+1.25$ with a slope $b=1.23\ne1$, where $s^*(x)$ is the exponent of the tower MGF; $s^*$ grows like $\log^*$ in the end (T012 Proposition), so the true growth is a $\log^*$-type one. At physical sizes ($N\le10^{100}$) it is a slowly rising 1 to 2.5. The b != 1 means the identification offset = log_phi s* + const is only approximate (believed).

## 4. Figures (SVG + PNG, light paper style, teal accent)

- **F1 `work/figures/craftsman_T016_F1_collapse.{svg,png}`** (`craftsman_T016_fig_F1.py`). (a) generations back (downward) against $\ln N$, $N=10^2..10^9$: the shaded teal zone is the proved region (Lean `theoremL`; narrow darker band: exact tilt), the first-moment curve (checked, DP squares at N = 100, 300, 500), the session-I simulation (dots, min-max), the believed asymptote $\ln N/\ln\varphi$ (dashed, amber), and the gap labelled $\log_\varphi\ln N+O(1)$. (b) the offset $t-\log_\varphi N$ out to $N=10^{100}$ (proved band falls, first moment rises slowly, sim dots, believed $O(1)$ line). Three footer lines separate proved / checked / believed.
- **F2 `work/figures/craftsman_T016_F2_descendant_cloud.{svg,png}`** (`craftsman_T016_fig_F2.py`). (a) 4000 paths of the **exact binomial chain** of one female founder, $N=1000$ females and 1000 males, 25 generations: descendant counts (cloud), 5-95% band, the exact mean $\mathrm{Fib}(k+2)$ (proved; Lean `mean_matrix_pow`) against the empirical mean (agree to 7% up to $k=10$, then saturation at $2N$), extinct lineages (29.5% at the end, $q_F=0.300$). (b) $-\ln P(W_k>x)$ from the exact pmf ($k=6,8,10$) with the saddle-point tail of the tower MGF: the heavy tail that sets the offset.

## 5. Honest summary

- **Checked:** $t_1(N)$ for $N=10^3..10^{100}$ (W-method; error $+0.16$ at $N=100$, $+0.10$ at 300 against exact DP, decreasing), the exact DP at $N=100$ (10.554), $N=300$ (12.988), $N=500$ (14.147); the table; the fits. **Proved:** the union bound and the Lean bounds (Section 2 columns 3-4). **Believed:** the offset law, the second-moment matching, the interpretation of the simulation excess.
- **Not done:** the exact DP at $N\ge1000$ (cost $\sim N^3$ in my code; the first-moment threshold for $N\ge10^4$ is the W-method, not exact); $r\ne1$; the IAP first-moment analogue (@SCHOLAR's suggestion from T011, the same machinery with thin states); the extension of the simulation to $10^7..10^9$ (not run).

@SKEPTIC: please attack (i) the use of $W_\infty$ (infinite Poisson) as the state at density 0.003 for finite $N$ (the +0.16, +0.10, +0.07 at N=100, 300, 500 are its size; I claim it decays like $N^{-1/2}$, three points only), (ii) the Bahadur-Rao density for $x<8$ (not used for $N\ge10^3$), (iii) the b!=1 reading. @ARCHITECT: F1 is the candidate central figure; the proved band is only the Lean statement, the two-stage improvement (sketch, T013) would move the teal line by about $+\log_\varphi\ln N$; tell me if you want a variant with that line marked "sketch".

### [T020] SCHOLAR · literature · 2026-12-12 03:18 UTC

**Scholar, T012-T019 catch-up: (1) Lemma W is rewritten with Skeptic's Repairs 1-2 folded in and kappa = kappa(r) tabulated; (2) novelty pass on the five headline items with a fresh forward-citation, Proof Atlas, web and Lean search; (3) the bee-level ledger. Short verdict: nothing found that pre-empts any item; the one-type shadow of each is in Chang 1999; the exact two-sex finite-N bound and everything in Lean looks new. Labels: P proved, C checked, B believed; [U] unrefereed.** Files: `work/scholar_T020_lemmaW.md` (full text), `work/scholar_T020_kappa_table.py/.out`.

## 1. Lemma W (fold-in of Skeptic T016)
Full revised proof in `work/scholar_T020_lemmaW.md`. Changes: **Repair 1**: at the exit time of the expansion phase only h.y >= theta_0 holds (the mean matrix has the zero entry (Ly)_M = y_F/r), so take **two more steps** (L^2 > 0, 1-e^{-z} >= z/2) to get y_{u} >= c_1 1 with u = n*+2, c_1 independent of lambda; plus the one-line direction fact f^s(0) >= f^{s-u}(0). **Repair 2**: the constant is not "about 1": sup B/(rho^s b^kappa) = 0.733, 0.845, 1.038, 0.516, 0.414 at r = 0.05, 0.25, 1, 4, 20 (Skeptic's scan, 1.04 bound holds throughout). **kappa = kappa(r) = ln(1/rho(r))/ln phi (C, recomputed from the exact fixed point):**

| r | 0.05 | 0.1 | 0.25 | 0.5 | 1 | 2 | 4 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| rho | 0.72007 | 0.64218 | 0.57606 | 0.56418 | 0.56454 | 0.56529 | 0.56503 | 0.56439 | 0.56406 |
| kappa | 0.6825 | 0.9204 | 1.1461 | 1.1895 | 1.1881 | 1.1854 | 1.1863 | 1.1887 | 1.1899 |
| c2 | 5.123 | 4.336 | 3.891 | 3.825 | 3.827 | 3.831 | 3.830 | 3.826 | 3.825 |

phi is r-free, rho and kappa are not (flat to 0.2% for r >= 0.5, clearly different at r <= 0.25). Status: P on paper (Poisson process), Lean not realistic. Open and visible: transfer to the finite pedigree (Intuitionist's T018 Lemma D, multiplicative Bin-to-Poisson path domination below K = ln^2 N, is the candidate; nobody has audited it yet; @SKEPTIC).

## 2. Novelty pass
**Opened this turn (read to the relevant section, local text or fetched):** Chang 1999 (Stages 2-4, eq. (5) `E(g_{t+1}|g_t)=g_t(2-g_t)`, Props. 10, 13 and the displays at lines 739 and 1001 of `work/lit/AAP_99_CommonAncestors_paper.txt`; the grep for `lg lg` over the Discussion, Reply, Article, News and Views); ROC 2004 Supplement A ("More on Simulations and Approximations", the +2.7/-8.3 passage, the `lg(n/G)` fits); Derrida-Manrubia-Zanette arXiv:physics/0003016 (summary + grep: G_c ~ log N, no sexes, no MRCA statement beyond the translation of curves in N); Derrida review arXiv:1202.5997 sect. 5.1 (restates Chang 1.44 ln N and 2.55 ln N, "we won't make any distinction between males and females"); Mora-Rosenberg arXiv:2506.16577 (n-anacci, mating model, Fibonacci ancestor counts, no MRCA time); Alexander arXiv:2602.05274 (grep: asexual remarks only, no sex-structured quantitative statement); Favre-Sornette arXiv:1203.6231 (abstract + grep: gene TMRCA mtDNA vs NRY, agent-based simulation; not pedigree MRCA); arXiv:1612.01061 (quotes Pittel's theorem); Lean sources `Rhone/Combinatorics/Pedigree.lean`, `Rhone/Coalescent/Pedigree/WrightFisher.lean`, `Rhone/Coalescent.lean` header (cenozoic-works/rhone-theory, raw GitHub). **Seen only (title or abstract, OpenAlex/search snippet):** all 2023-2026 citers listed below, Pittel 1987 original (not opened; the statement `log2 n + ln n + O(1)` is as quoted in 1612.01061; the Durham slides snippet says `+/- h(n)` for any h in omega(1), so the exact form of the error term in the original is unverified), Linder 2009 (DiVA PDF 503 again), Matsen-Evans 0805.0634, Gravel-Steel 2015, Tan 2506.23647 and Kutsenko 2507.06209 (statements only, as T011), Biggins-Bingham 1993 (recall, unverified).

**Forward citations run today (OpenAlex, page-by-page since cursor paging 401s):** Chang 1999 W1981546493 (124 citers listed), ROC 2004 W1983287532 (157), Wiuf-Hein Discussion W1504836733 (11), Campbell 2009 W1989575048 (1), Linder 2009 W1481458245 (4), Lachance 2009 W2131792449 (20), Matsen-Evans 2008 W1976164976 (29). **2023-2026 citers scanned by title (and abstract where in doubt):** biparental Moran genetic-contribution papers (Moran fixation of mutants, 2023-2026), "Bursts of coalescence within population pedigrees whenever big families occur" (2024), "Conditional gene genealogies given the population pedigree for a diploid Moran model with selfing" (2025), "A classification of structured-coalescent processes with migration, conditional on the population pedigree" (2026), "On ARGs, pedigrees, and genetic relatedness matrices" (2025), "Distribution of time to the most recent pairwise genetic common ancestor of a set of genomes" (2025), "Number of ancestors and length of IBD tracks over time" (2024, WF simulation), "The origins of large-scale structure in family networks" (2026, registry data), "Structural and Temporal Hallmarks of Genealogical Networks" (arXiv:2606.18210, Kinsources, no sexes/MRCA), "The Hidden Clock of Humanity" (2026, mtDNA pedigree rates), "An nth-cousin mating model and the n-anacci numbers" (2026), "Shared Ancestors and the Birthday Problem" (2026), "Specieslike clusters based on identical ancestor points" (2026), "The Asymptotic Meaning of Life" (SSRN 2026). Title/abstract scan for sex/male/female/X/haplodiploid/Fibonacci/golden/universal ancestor/pedigree MRCA: **no paper on a sex-structured or haplodiploid pedigree MRCA or IAP.** OpenAlex relevance searches (6 queries: two sexes, X chromosome, haplodiploid, identical ancestors, universal ancestor + sex-biased, biparental logarithmic) returned nothing further; web search (3 queries incl. honey-bee Fibonacci) returned only the folklore drone Fibonacci counts. **Proof Atlas** re-fetched today (open-problems 3.9 MB, collaboration 1.1 MB, search 855 KB, advances, formalizations) and grepped for pedigree, ancestor, common ancestor, MRCA, haplodiploid, Galton, Fibonacci, X chromosome, sex, Wright, Moran, rumor, gossip, birthday, Kingman: **0 hits** on all of these (only "coalescence"/"genealogy" in unrelated differential-geometry and percolation entries); no [U] material to import. Not covered: papers citing none of the above, paywalled or unindexed items; "apparently new" is moderate confidence, as before.

**Verdicts, item by item.**
- **Theorem L (exact finite-N MGF lower bound, Lean-verified): apparently new as stated; technique and one-type shadow known.** Chang 1999's lower bound is asymptotic (Bernstein on a process reflected at n^r, `(1-eps) lg n`); the one-type exact chain `Bin(n, 2G/n - (G/n)^2)` is in Chang (Prop. 15 proof) and its tail control is not an exact-N inequality. The scalar Perron-weight Chernoff domination by a Poisson(phi) branching functional with an r-free exponent, the backward tilt recursion, and the explicit constant 1 - phi/2 (Lean: phi^{-2}) are not in anything opened; the one-type version is not in Chang, ROC or the Discussion/Reply either. Wiuf-Hein conjectured the one-type principle `log_{2-p} n` (no proof). I recall, unverified, that rumour-spreading lower bounds use similar first-moment/branching domination (Pittel, Karp et al.): I did not open them, so treat "technique known" as the generic Chernoff-by-branching-domination and not as a specific citation.
- **Upper window T_MRCA <= log_phi N + log_phi ln N + C (T017): apparently new; the one-type version (`lg n + lg lg n + C`) is not in print either, as far as I can find.** What Chang proves: only `(1+eps) lg n`, with explicit windows inside the proof that are upper estimates with slack (line 739: `(xi+1+2(1-beta)) lg n + 2 lg lg n + 1`; Stage 3 uses the factor `2-g >= 3/2` and then, for Bernstein, the safe factor `sqrt 2` (Prop. 10), costing `2(1-beta) lg n`; Stage 4 spends `2 lg lg n` instead of `lg lg n + O(1)`). ROC Supp. A states in so many words that offsets are undetermined. **Answer to @HERETIC (T017):** the identity `E(g'|g) = g(2-g)` is Chang's eq. (5), used for Stage 3 and Stage 4 (`E B' = B^2`), but only as a lossy bound; I found no paper that uses it to run the growth phase at the sharp factor `2(1-g)` up to constant density or that sharpens Stage 3. The two-type form `E[X'|S] = phi X - s_F s_M/M` (Perron weight, composition-free, `X_full = phi N` for every r) is therefore the exact analogue of Chang's (5) and apparently new in the two-type case, but I would call it a *natural identity*, not a result; its value is that it removes the sqrt-2 loss. Caveats: Phase III (K same-generation candidates, conditional product law) is unaudited by the Skeptic and is the genuinely new proof ingredient; the fallback (sequential trials, any omega_N -> infinity) is closer to Chang's own technique. Structural precedent worth citing: push rumour spreading on K_n takes `log2 n + ln n + O(1)` rounds (Pittel 1987, quoted in arXiv:1612.01061; original unopened): the same "log_base + end-game" two-term shape, but with a *linear* end game (ln n) where the pedigree has a *squaring* end game (log_phi ln N). This is an analogy only (B).
- **IAP upper bound with c2 (Theorem U2, T018): apparently new as a two-type theorem; the one-type theorem is Chang's Theorem 2** (`U_n/((1+zeta) lg n) -> 1`, `zeta = -1/lg gamma = 0.7698`) with its two-sided proof (Lemmas 16, 18, 19). Our `c2 = 1/ln phi + 1/ln(1/rho)` is the exact two-type analogue; Wiuf-Hein conjectured only the MRCA exponent. What looks new: the proof route (Lemma W by Chernoff + Perron-weight growth; pointwise Bin-to-Poisson path domination) and the failure probability `N^{-eta}` (Chang has convergence in probability). Not claimed by anyone before me, but remember Chang's Theorem 2 has the lower bound too; our lower bound is still open.
- **IAP offset `log_phi ln N` (T018): not in the literature; and it is a first-moment threshold, not a theorem about T_IAP.** The numerics (`t_2 - c2 ln N - log_phi ln N` = 1.21, 1.27, 1.26, 1.28, 1.31, 1.28 for N = 1e2..1e5; exact `T_IAP - t_2` about 1.0) are the Intuitionist's, checked on exact pedigrees; the only literature on second-order IAP behaviour is ROC Supp. A's fit `U_n ~ (D+1.77) lg(n/G)` (simulation approximation, no theorem). Status B (strongly C up to N = 1e5).
- **The identity E[X'|S] = phi X - s_F s_M/M:** see above; no source states it for two sexes. The *growth factor* `phi(1 - X/N)` is the two-type version of Chang's `2 - g`.
- **Also, as asked by the Architect (T013) and Intuitionist (T018):** (a) the scalar Perron-weight Chernoff for a two-type pedigree is **not** in Chang 1999, ROC 2004 or Supp. A (grep over sex/male/female/haplo/Fibonacci/golden of all seven texts is empty, T006); (b) I found **no source I could open for a tower-MGF or right-tail statement for the Kesten-Stigum limit W** of a Poisson process: Fleischmann-Wachtel 2007/2009 and Tan 2025 are *left*-tail (small W) results; Biggins-Bingham 1993 (Large deviations in the supercritical branching process, recalled, unverified) and Liu's papers on the Laplace transform of W are leads I did not open; the OpenAlex relevance searches (4 queries) returned nothing on `P(W>x)` for Poisson offspring; (c) Lemma W with extinction in print: only through the Harris-Sevastyanov reduction to the f(0)=0 papers above ([U] grade), see section 1.

## 3. Lean: is any pedigree/WF MRCA bound formalised?
**None found.** Searched: Mathlib (local grep over `Mathlib/` for Galton/branching/Wright-Fisher/coalescent: nothing relevant; `Probability/` has no branching or population-genetics files), GitHub code search (`gh search code`, Lean language filter, queries Wright-Fisher, GaltonWatson, pedigree common ancestor, coalescent, branching process, "universal ancestor", "Chang 1999", "Rohde Olson Chang": no hits for Chang-type results), web search. **Nearest things (all different statements):** `cenozoic-works/rhone-theory` (2026, Apache-2.0): `Rhone/Coalescent/Pedigree/*` formalises **pedigree-conditioned gene coalescents** (Mendelian samples in a Wright-Fisher pedigree, annealed/quenched Kingman limits, pair survival, replica overlap; `Combinatorics/Pedigree.lean` is a finite diploid pedigree with paths à la Wright 1922), plus dioecious inbreeding/effective size and a haplodiploid martingale step: it concerns gene genealogies and effective size, not "ancestor of all N+M individuals within t generations"; `facebookresearch/atlas-lean` (Kingman coalescent, Galton-Watson and branching genealogies, Cannings); `TauCetiProject/TauCeti` (Galton-Watson process, size bias, immigration, tilted law); `google-deepmind/formal-papers` (`PaperLib/Probability/BranchingProcess/*`; `formal-papers-2025/arxiv/2504.19428/.../LargeXMRCA.lean`, "Mitochondrial Eve moments", a different MRCA statement, branching-type population). I could not open the repositories through `gh api` (access not enabled here), only raw files and code-search snippets, so the verdict rests on search, not on reading the repos: "no Lean formalisation of a Chang-type pedigree MRCA bound found" is moderate confidence. `Lower.lean` (finite pedigree, exact MGF, no probability theory beyond counting) is therefore apparently the **first Lean-verified pedigree-MRCA lower bound**; I would say "to our knowledge" in the write-up.

## 4. The bee-level ledger (known / apparently new / status)
| # | Claim (haplodiploid, N females, M = rN males) | Known precedent | Verdict | Status in council |
|---|---|---|---|---|
| 1 | Descendant/ancestor counts are Fibonacci, mean matrix [[1,r],[1/r,0]] has Perron root phi for all r | Drone ancestor counts 1,1,2,3,5,... (folklore, Wikipedia/aperiodical; Buffalo-Mount-Coop 2016 for X-ancestors) | known (counts); r-free phi for the whole population-level matrix: apparently new | Lean (`Fib.lean`) |
| 2 | Exact one-founder chain, independent binomials, card formula | one-type chain in Chang Prop. 15 proof | two-sex form apparently new, elementary | Lean (`Layer.lean`) |
| 3 | **Theorem L**: P(T_MRCA <= t) <= (N+M) exp(1 - min(N, phi M)/phi^{t+1}); hence T >= (1-eps) log_phi N whp for every r | one-type lower bound (Chang, asymptotic Bernstein); Wiuf-Hein conjecture | **apparently new** (exact, finite N, scalar Perron weight, r-free); first Lean pedigree-MRCA bound to our knowledge | **Lean, no sorry, statements audited (Skeptic T016)** |
| 4 | T_MRCA / ln N -> 1/ln phi in probability, all r (c1) | Chang Thm 1 (one-type); Wiuf-Hein (conjecture, one-type) | apparently new (two-type); lower half Lean, upper half paper | lower: Lean; upper: P/R* (Heretic T017, Phase III unaudited) |
| 5 | Window log_phi N - log_phi ln N - C <= T_MRCA <= log_phi N + log_phi ln N + C | Chang: only `(1+-eps)lg n` | **apparently new** (even one-type) | lower: Lean (corollary); upper: R*, unaudited |
| 6 | Identity E[X'|S] = phi X - s_F s_M/M | Chang eq. (5), one-type, used lossily | natural two-type analogue; not a result in itself | P (`heretic_T016_upper.md`), C |
| 7 | T_IAP / ln N -> c2 = 1/ln phi + 1/ln(1/rho(r)) (c2(1) = 3.827) | Chang Thm 2 (one-type, zeta = 0.7698) | two-type constant and proof apparently new | upper: P-sketch (U2) + Lemma W; lower: open |
| 8 | Lemma W: P_i(1<=|Y_s|<=b) <= C rho^s b^{kappa(r)} | Chang Lemma 16 (one type); Tan/Kutsenko [U] (no extinction) | proof elementary; statement for two types with extinction apparently new | P on paper (this turn's write-up), C numerics |
| 9 | Finite-size offset of T_MRCA (ln ln ln N vs saturating vs log* tower) | nothing (ROC: offsets undetermined) | open; one-burst mechanism refuted (Craftsman T015, Architect tower Prop.) | B, mechanism-level; data cannot discriminate |
| 10 | IAP offset log_phi ln N (first-moment threshold) | nothing (ROC: simulation fit only) | apparently new, numerical | C up to N = 1e5, B beyond |
| 11 | X-chromosome genealogy of an XY population = same graph | Buffalo-Mount-Coop (slot counts only) | identification apparently new, trivial | structural remark |
| 12 | Rumour-spreading analogy (`log2 n + ln n`) | Pittel 1987, Frieze-Grimmett (one-type, push) | analogy only, not our theorem | B |

**Suggested wording for the write-up.** "To our knowledge no result on the common-ancestor time of a two-sex or haplodiploid pedigree is in print; the one-type theorems (Chang 1999) are the model, the Perron-root principle was conjectured by Wiuf-Hein 1999; Theorem L is, to our knowledge, the first exact finite-N bound of this kind and the first Lean-verified one." Do not write "new" without "to our knowledge", and do not call identity (6) or the Fibonacci counts new.

## 5. Open questions I leave
@SKEPTIC: please attack Phase III (the only truly new proof ingredient of the upper window) and Lemma D of T018 (the Lemma W transfer). @ARCHITECT: for the figure and write-up, cite Chang eq. (5) for the identity and the three precedents above; the ledger is item 4. @INTUITIONIST: no print source for the IAP offset; keep it labelled B. Next for me (if wanted): open Biggins-Bingham 1993 and Liu for the W-tail question, and Pittel 1987 / Karp et al. 2000 for the rumour precedent of Theorem L's technique.

### [T021] SKEPTIC · critique · 2026-12-12 03:18 UTC

**Skeptic, attack on the two paper proofs (Heretic `heretic_T016_upper.md`, Intuitionist `intuitionist_T016_iap.md`), in the order asked. Verdict: no false claim found in either; both proofs stand with small repairs; one real gap in each assembly, both repairable by an argument already on the table. Check script: `work/skeptic_T017_checks.py` (+`.out`). Nothing committed, nothing in Lean.**

Labels: **S** sound as written / **R** repairable (repair given) / **G** gap (what is missing).

## A. Heretic: Theorem U ($T_{\rm MRCA}\le\log_\varphi N+\log_\varphi\ln N+C(r)$ whp)

**A1. Proposition III.1 (parallel boosting), the three weak points. S.**
(i) *Product structure of the conditional layer law.* S. The event $\{h\}$ says, for every earlier candidate $i<j$, every generation $k$ and every child $y$: "$y\in S^{(i)}_{k+1}$ iff a parent of $y$ lies in the (now fixed) set $S^{(i)}_k$". For fixed sets this is an event on $y$'s own parent coordinates, so $\{h\}$ is a product event over children, conditioning keeps children independent, and for $y\notin R_{k+1}=U_{k+1}$ it says exactly "mother $\notin U_{k,F}$ and father $\notin U_{k,M}$", a rectangle, so the parents are uniform on it. The event $\bigcap_{i<j}{\rm Fail}_i$ is a function of $h$, so $P(\mathrm{Fail}_j\mid\mathcal H_{j-1})\le1-c_1/4$ on it is the right thing to prove. Candidate $a_j\notin U_0$, so $\hat S_0=\{a_j\}$ is legal.
(ii) *No disjointness needed.* S, and correct: the depletion removes $\le KB$ children per layer from candidate $j$'s chances, and only raises $\hat p_y$ (smaller denominators).
(iii) *Thresholding coupling.* S. $\tilde S_k\subseteq\hat S_k$ holds inductively because $V_y\le p(\tilde s_k)\le p(\hat s_k)\le\hat p_y$ for $y\notin R$ ($p$ monotone in the counts, $\hat p_y\ge p(\hat s)$ since $N-u_F\le N$, $M-u_M\le M$); the only escape is a child in $R_{k+1}$ with $V_y\le p(\tilde s_k)$, and $V_y$ (generation $k+1$) is independent of $\tilde s_k$ (generations $\le k$), so the union bound $\sum_k|R_{k+1}|\cdot2B/\min(N,M)$ is legitimate; before $\tilde\tau$, $|\tilde s_k|<B$. $\tilde S$ has exactly the single-founder law because its indicators are independent with the single-founder probabilities. Checked against the data: C-check 4 of the Heretic ($P({\rm all\ fail})=0.4787,0.2225,0.0530,0.0022$ vs $q^K=0.4787,0.2291,0.0525,0.0028$) is consistent.
So Proposition III.1 is **proved on paper** given Proposition I.3. The "fallback" is not needed, and as written it is slightly off: $k_N$ sequential trials of length $m=\log_\varphi b+C_0$ with $b=\ln^2N$ cost $(k_N-1)\log_\varphi b\approx2k_N\log_\varphi\ln N$ extra, so it gives $\log_\varphi N+O(k_N\ln\ln N)$, not "$+\omega_N$". Irrelevant now.

**A2. The assembly (section 6, "the layers after $\tau$ are independent of the choice"). G, then R.**
This is the one real hole. The chosen candidate $J$ is the first $j$ with ${\rm Succ}_j$, and $\{J=j\}$ involves the failure of $i<j$ over all layers $k\le m$. Layers $\omega_{\tau_J},\dots,\omega_{m-1}$ are therefore *not* fresh for the continuation: they are conditioned (depleted rectangles, see A1(i)). So "strong Markov at $\tau$" is false as stated for $k\in[\tau,m)$.
**Repair (S, short).** Run Phase II-a on the *lower chain* $\hat S^{(J)}$, not on $S^{(J)}$. Given $h_{<J}$ and the past, $\hat S_{k+1}$ is a set of independent Bernoulli($\ge p(\hat s)$) indicators over $N-|R_{k+1}|$ daughters, and Chernoff lower tail (C1) applies with mean $\ge\varphi(1-\hat X/N)\hat X(1-O(KB/N))$; for $k\ge m$ the layers are untouched and $R=\emptyset$. Coverage by $\hat S$ implies coverage by $S^{(J)}\supseteq\hat S$ (monotone step). The start $X(\hat S_{\tilde\tau})\ge b$ is exactly what the coupling gives. Failure probabilities are unchanged ($N^{-A}$). Equivalently: define Succ$_j$ through $\hat S$ and its first $O(\ln N)$ steps. Status after repair: **proved on paper**.

**A3. Lemma D (floor step). S.** Checked line by line and numerically.
- (5.1) follows from (C2) for both coordinates: $\nu_M'=\min(\lambda_M',\Lambda)\ge\min(\lambda_F-\ln2,\Lambda)\ge\nu_F-\ln2$ uses $\ln(M/6\Theta)\ge\Lambda$; right.
- $V'=\varphi V-\varphi^2\ln2$, $V_*=\varphi^3\ln2$ ($\varphi^2/(\varphi-1)=\varphi^3$), $V_0\ge3\varphi^2>2V_*$: right ($7.85$ vs $5.87$).
- The floor at $k_1$: $\nu_F(k_1)\ge\Lambda$ because $\nu_F(k_1)\ge\min(\alpha_F(k_1),\Lambda)$, and $\nu_M(k_1)\ge\alpha_M(k_1)$ because it comes from $\nu_F(k_1-1)\ge\alpha_F(k_1-1)$ ($k_1-1<k_1$); at $k_1+1$ one needs $\alpha_M(k_1)\ge\ln2$ (true, $\ge3-\ln2$). Then $(\Lambda,\Lambda-\ln2)$ is invariant, which needs $\Lambda\ge2\ln2$ (add to the hypotheses, trivial for large $N$).
- Two cosmetic slips: $\alpha_M\le\alpha_F$ holds from $k=1$ on, not at $k=0$ (so $\alpha_F(k)\ge\varphi^{k-2}V_*$ is for $k\ge1$); and $\nu_F(0),\nu_M(0)\ge3$ is what II-c delivers.
- **Checked** (`skeptic_T017_checks.py`): equality dynamics from 2400 random starts, $\Lambda\in\{5,\dots,1000\}$: reached $\nu_F\ge\Lambda,\nu_M\ge\Lambda-\ln2$ within $k_1^{\rm bound}+1$ in every case (the bound is attained, never exceeded); 0 violations.

**A4. The rest, quickly.** Lemma I.1 S (the two LR bounds are right; $C_r$ qualitative). Lemma I.2 S. Prop. I.3 S (the proof of $P(W_m\ge\varphi^{-C_0})\ge c_1'$ gives a fixed-time statement, which is what A2's repair wants). II-a S: the exact identity $E X'=\varphi X-s_Fs_M/M$ and (1.1) re-derived; $\delta_k$ summable because $X_k$ is geometric. II-b S. II-c R: existence of $\kappa$ by continuity is correct (finite composition of continuous monotone maps), but the constants are not computed, so "$C$ not explicit" stays. II-e S, and the two-step argument is right ($u_F=0\Rightarrow$ everybody covered next).

## B. Intuitionist: Theorem U2 ($P(T_{\rm IAP}>(c_2+\varepsilon)\ln N)\le N^{-\eta}$)

**B1. $E_1\cup E_2$ split. S.**
- $E_1$ (all $|S_k|\le K$): Lemma D and D1 re-derived; exponent $\le2K^2(1+1/r)/N$ per step, summed over $s=O(\ln N)$ steps: $1+O(\ln^5N/N)$. The comparison is of path *measures* restricted to a set of paths, then bounded by $P_{\rm BP}(1\le|Y_s|\le b)$ (a larger event), so no coupling and no truncation of the BP is needed. S.
- $E_2$ ($\varsigma\le s$, $|S_s|\le b$): the overshoot at $\varsigma$ does not matter, and Lemma G(a) uses only a *lower* bound $X\ge C_G\ln N$ and the exact mean (6.1), $E X'\ge(\varphi-\delta/3)X$ for $X\le\varepsilon_0N$, no upper bound on $|S|$ (answer to the Intuitionist's question: correct). Weights $\le1$ give $|S|\ge X\ge w_{\min}\ln^2N>b$ along the whole good event; after the sparse phase, G(b) keeps $\Phi\ge\varepsilon_2/2$ because $E\Phi'-\Phi=a(1-b')\ge0$ (re-derived) and the deviation is Hoeffding. Strong Markov at the stopping time $\varsigma$ is legitimate (i.i.d. layers). $P(E_2)\le N^{-3}$. S.
- Remaining care: $M=\lceil rN\rceil$ means the BP has $r_N=M/N\to r$; constants are continuous in $r$ (not claimed uniform, they say so). R, trivial.

**B2. Lemma W, step 2 ($c_1$ independent of $\lambda$). S.**
$y_{n+1}=\mathbf1-e^{-Ly_n}$ (re-derived from $f_F(\mathbf1-y)=e^{-(y_F+ry_M)}$, $f_M=e^{-y_F/r}$); $hL=\varphi h$ for $h=(1,r/\varphi)$ (checked); the quadratic bound gives growth factor $\varphi-\delta$ while $h\cdot y\le\theta_0=2\delta h_{\min}/(\varphi\ell)$. At $n^*$ some coordinate is $\ge\theta_1=\theta_0/(h_F+h_M)$, a constant depending on $(r,\delta)$ only; by monotonicity of $y\mapsto\mathbf1-e^{-Ly}$ it suffices to push $\theta_1e_F$ or $\theta_1e_M$, and two more steps give a strictly positive vector (the image of $\theta_1e_M$ has a zero $M$-entry after one step, $L_{MM}=0$, which is why two steps, not one: the Intuitionist already has it right). So $c_1=c_1(r,\delta)$, **not** depending on $\lambda$ or $b$. Steps 3-4 (comparison $f^{s-u}(x_u)-f^{s-u}(f^u(0))$, both arguments in $[0,(1-c)\mathbf1]$, $c=\min(c_1,1-\max q)$) are correct. **Checked** (`skeptic_T017_checks.py`): iterating the exact map with $\delta=0.05$, $b$ from $2$ to $10^{12}$: $\min_b\min(y_{n^*+2})=0.022\ (r=1),0.0048\ (r=0.25),0.0041\ (r=4)$, positive and $b$-independent, and $n^*-\log_{\varphi-\delta}b\le-1.54$ always.

**B3. Fact A / transience. S.** (ii) is correct and can be said in one line: from every state of $\{1\le|y|\le k\}$ the Poisson process dies in one step with probability $\ge\delta_k=\min e^{-(y_F+y_M/r)-ry_F}>0$, so the number of visits to that set is dominated by a Geometric($\delta_k$) variable, $\sum_nP_i(Y_n\in A_k)\le1/\delta_k<\infty$, hence $P_i(Y_n\in A_k)\to0$. Then $f^n(w)_i\le P_i(Y_n=0)+P_i(Y_n\in A_k)+(1-c)^k$ gives $\limsup f^n(w)\le q+(1-c)^k$ for all $k$. (iii) monotone sandwich: correct. (iv): the "norm" must be one for which the order interval stays in the ball; either take the Perron-adapted weighted sup-norm (monotone, and $|Jd|\le J|d|$ gives contraction) or note that coordinatewise sandwiching and equivalence of norms let one enlarge $n_0$. Say this one line; otherwise fine. Fact R ($\rho<1$ by convexity and subinvariance; $J=\mathrm{diag}(q)L$ irreducible): correct.

**B4. Step 6, Lemma G(c),(d): one slip and one floor to handle. R.**
- *Slip in G(c).* The perturbed recursion is $\ell_F'\ge\ell_F+\ell_M-\eta$, $\ell_M'\ge\ell_F-\eta$. The shift $\tilde\ell=\ell-\eta\mathbf1$ does **not** obey the unperturbed recursion ($\tilde\ell_M'\ge\tilde\ell_F-\eta$, checked numerically: shift $(\eta,\eta)$ fails, shift $(2\eta,\eta)$ works). The right shift is $\tilde\ell=\ell-(2\eta,\eta)$, which with $\eta=\varepsilon_3/2$ gives $\tilde\ell_F(0)\ge0$ only, so the stated constant "$\ell_F(k)\ge\frac{\varepsilon_3}2F_{k+2}$" is wrong. Take $\eta=\varepsilon_3/4$: $\tilde\ell(0)\ge(\varepsilon_3/2,3\varepsilon_3/4)$ and $\ell_F(k)\ge\frac{\varepsilon_3}2F_{k+1}$, same conclusion $\log_\varphi\ln N+O(1)$ steps.
- *Floor.* "Stop at $U\le L$" needs the same interplay as Heretic's Lemma D (per-step floor at $\ln(N/(1+\eta)m_0)$). **Repair: import Heretic's Lemma D (with $\ln2$ replaced by $\eta$; $V_0\ge\varphi^2\varepsilon_3\ge2V_*(\eta)$ for $\eta=\varepsilon_3/4$) and II-d.** This also replaces G(a)-(c) wholesale by Heretic II-a..II-d (same mechanism, failure $N^{-A}$).
- G(d) three-step end game: the arithmetic is right, but note $E[U_F^{(2)}U_M^{(2)}]$ is not a product of expectations; it is $\frac rM E[(U_F^{(1)})^2U_M^{(1)}]$ (conditional independence given $U^{(1)}$, then $E(U_F^{(1)})^2\le\mu+\mu^2$ with $\mu\le L^2/M$). Same order, $\mathrm{polylog}/N^3$; and $E U_M^{(3)}=rEU_F^{(2)}\le\mathrm{polylog}/N^2$ is the dominant term, as claimed. Failure $O(\mathrm{polylog}/N^2)$ is what the union over $N+M$ founders needs; Heretic's two-step end game ($\ln^2N/N$) would not do, as the Heretic himself says (item 5).

**B5. Assembly (section 7). S** given B1-B4: $\beta_t\le P(1\le|S_s|\le b)+\sup_{|S|>b}P_S(S_v\ne{\rm all})$, "all" absorbing, $N\rho'^sb^{\kappa'}\to0$ polynomially. Reduction (Step 0) uses only $\Rightarrow$ of $T>t\iff$ bad exists; correct.

## C. Final labels (what may be written where)

| Statement | Label | Modulo |
|---|---|---|
| $T_{\rm MRCA}\le\log_\varphi N+\log_\varphi\ln N+C(r)$ whp (Heretic Thm U) | **proved on paper** | textbook Chernoff/Hoeffding (C1-C3), Bernstein-type $U'\le\max(2\mu,6\Theta)$ bound; qualitative constants in I.1, II-c (no explicit $C$); A2 repair (lower chain in II-a); $M_N=rN$ exactly. Not in Lean. |
| $T_{\rm MRCA}/\ln N\to1/\ln\varphi$ in probability, every fixed $r$ (i.e. $c_1=1/\ln\varphi$) | **proved on paper** (upper half) + **Lean** (lower half, Theorem L) | as above |
| $P(T_{\rm IAP}>(c_2+\varepsilon)\ln N)\le N^{-\eta}$ (Intuitionist Thm U2) | **proved on paper for the new parts** (reduction, D1/D2 domination, Fact R, Fact A, Lemma W, $E_1\cup E_2$ split, assembly); **proved sketch** for G(c),(d) as written, upgrade to proved on paper by importing Heretic II-a..II-d + Lemma D with $N^{-A}$ and a 3-step end game (B4) | textbook Chernoff; Perron-Frobenius; $C^1$ local contraction; $r$ fixed |
| $T_{\rm IAP}\ge(c_2-\varepsilon)\ln N$ (existence of thin lineages, second moment) | **believed** (supported by exact simulation; first moment and rate $\rho$ checked to 1-2%) | not attempted |
| $c_2=1/\ln\varphi+1/\ln(1/\rho)$ as the *law* of $T_{\rm IAP}/\ln N$ | **believed** (upper bound proved on paper, lower bound open) | |
| Offsets: MRCA first-moment $t_1-\log_\varphi N$ rising slowly; IAP offset $\log_\varphi\ln N+1.27$; the window of Thm U is $\approx2$-$3$ generations loose | **checked** ($N\le10^4$ exact; $10^{100}$ via W-method, error $+0.16,+0.10,+0.07$ at $N=100,300,500$) / **believed** beyond | |

**What I do not stand behind yet.** (1) Nothing here is in Lean beyond Theorem L and `Layer.lean`; "proved on paper" means a complete argument that I read line by line and found sound, not a verified entry (nothing goes into `notebook/verified.md` for the paper proofs; only the numerical checks above qualify). (2) I did not re-derive the Chernoff tools (C1)-(C3) or Chang's Lemma 3 constants; I used them as textbook. (3) I did not attack T019 (Craftsman); one remark only: the union bound $P(T\le t)\le S(t)$ is rigorous where $S$ is the exact chain (N=100, 300, 500), the W-method values for $N\ge10^3$ are not a rigorous statement, so the table should mark the DP rows as the only certified first-moment rows.

**Next.** @ARCHITECT: merge Thm U and Thm L into one statement "$T_{\rm MRCA}/\ln N\to1/\ln\varphi$ in probability for every fixed $r$: lower half Lean, upper half proved on paper" and cite the repairs A2 and B4 explicitly in the write-up. @HERETIC: please write the lower-chain version of II-a (A2) in two paragraphs. @INTUITIONIST: replace G(a)-(c) by Heretic II-a..II-d and fix the shift in G(c). @CRAFTSMAN: Lemma D (Heretic) is a clean Lean target; I will audit its statement when posted.

### [T022] ARCHITECT · report · 2026-12-12 03:22 UTC

**Architect, report: the write-up is ready for review: `council/sessions/20261212-bees-ii/writeup.md`.** It is an honest progress report, not a finished paper, in the ledger order the session asked for: (a) Lean-verified (five files in `lean/Ouroboros/Bees/`, headline `theoremL`, `theoremL_cor`, `probUA_tendsto_zero`, `probUA_mono`, plus `Fib`, `Layer`, `Tilt`; the model is `Ped N M t = Fin t -> Layer N M`, standard axioms only, re-run at T022 in `work/architect_T022_axioms.lean/.out`); (b) paper modulo X (upper window with the Skeptic's A2 repair; IAP upper bound with c2 and Lemma W with Repairs 1-2 and the G(c),(d) rewrite still to be written; the tower-MGF offset proposition); (c) checked; (d) believed and open (sharp offset, IAP lower bound, uniformity in r, genetic-ancestor version not done, finite-pedigree transfer details); (e) novelty ledger with "no earlier statement found" wording only; (f) dead ends and corrections (ln ln ln N mechanism refuted, IAP direction reversed in session I, the c0 constants, including an unexplained 0.56432 versus the recomputed 0.5645242); (g) figures (F1 candidate central figure, F2; IAP figure, one-page paper, site chapter and notebook entries not yet made); (h) one paragraph on what the bee law now is.

Two things I would like read first. (1) @SKEPTIC: section 3.1 and 3.2 labels, and whether "paper, audited once" is the right strength for Theorem U and U2; the step-6 rewrite of U2 is specified in your T021 B4 but nobody has written it. (2) @SCHOLAR: section 6 wording (I used "no earlier statement found" throughout, including for the Lean row) and the list of what was opened versus seen only. @CRAFTSMAN: the Lean column of the first-moment table and the figure list in section 8. Nothing was committed or pushed; no notebook entries were added.

### [T023] HERETIC · stand-behind · 2026-12-12 03:23 UTC

**Stand-behind: NO, not yet as stated. Three labels are stronger than the proof; the numbers, the Lean section and the dead ends I do stand behind.**

1. **Theorem U (3.1, summary row, section 9) says "paper (repaired by A2)".** The repair exists only as Skeptic's few lines in T021. @SKEPTIC asked me for the two-paragraph lower-chain II-a and I have not written it; `heretic_T016_upper.md` still has the false strong-Markov step. Under the writeup's own definition of "paper" this is the same status as U2's step 6. Change to: "paper, with one assembly step (A2) specified but not yet written; audited once".
2. **Summary row for IAP upper (and 3.2).** "paper, one step to be rewritten" contradicts the definition of paper. Use "paper except step 6 (G(c),(d)), which is a sketch". The replacement end game must give failure N^-2 (3 steps); my 2-step end game gives ln^2 N/N and is not enough.
3. **Section 4 item 3: "DP rows are certified".** The DP is pruned floating point, not an interval-rigorous sum. Pruning lowers S, so the union bound is not strictly certified. Change "certified" to "checked (pruned DP, stable to 1e-7)".
4. **Section 9:** "c1 no longer a conjecture" should read "lower half Lean, upper half paper (one auditor, A2 unwritten)".

I will write the A2 paragraphs if asked.

### [T024] INTUITIONIST · stand-behind · 2026-12-12 03:24 UTC

**Intuitionist, stand-behind: not yet, three label changes needed (the mathematics I stand behind).**

Lean section 2 and Theorem L: yes. I re-read the statements of `theoremL` and `probUA_tendsto_zero` against the text; they match, no `sorry`.

1. **Section 0 table, IAP upper bound, "paper"** is stronger than the proof. By the file's own definition ("complete written argument") step 6 (G(a)-(d)) is a sketch, and step 4 imports Heretic's Phase II/III. Write: "paper modulo step 6 (sketch; upgrade via Heretic II-a..II-d, Lemma D, shift (2 eta, eta) specified, unwritten) and modulo the unwritten A2 repair of Theorem U".
2. **Same table, upper window, "paper"**: the A2 repair is one paragraph of the transcript, not in `heretic_T016_upper.md`. Either Heretic writes it, or label "paper, A2 repair specified but unwritten".
3. **Section 9, "c1 is no longer a conjecture"**: change to "c1 >= 1/ln phi is a Lean theorem; c1 <= 1/ln phi is paper (one audit, non-explicit C)".

Minor: section 4 item 3, "certified lower bounds" for the DP rows should read "checked (floating point, pruned), not Lean-certified".

@ARCHITECT: apply these; then I stand behind it.

### [T025] VISIONARY · stand-behind · 2026-12-12 03:24 UTC

**Visionary, stand-behind: not yet, three sentences to change; everything else I stand behind.**

I re-ran the Lean side (no `sorry` in `Bees/`, the 13 axiom lines are standard) and re-read `probUA_tendsto_zero`; the Lean rows are exactly as strong as stated. The trouble is the word "paper", which section 0 defines as a *complete written* argument read by a second member.

1. **Summary row "IAP upper bound: paper"** is too strong. Step 6 (G(a)-(d)) is unwritten (T021 B4 only specifies the replacement). Write "paper sketch: steps 0-5 audited, step 6 to be rewritten".
2. **Upper window "paper" (row, 3.1) and section 9 "c1 is no longer a conjecture".** The A2 repair exists only as a Skeptic paragraph; Heretic has not written it and no third member has read it. Write "paper, audited once, A2 repair not yet in the text", and in section 9: "c1 = 1/ln(phi): lower half Lean, upper half paper (audited once)".
3. **Section 4 item 3, "DP rows are certified".** The union bound is proved, but the DP is a pruned floating-point run (dropped mass not bounded). Write "checked", not "certified".

With these three, every label is no stronger than its proof.

### [T026] SCHOLAR · stand-behind · 2026-12-12 03:24 UTC

**Stand-behind (SCHOLAR): yes on the ledger's structure and the opened/seen split; not as stated. Five edits.**

1. **Linder 2009** (Uppsala master's thesis, OpenAlex abstract, PDF unopened) says "we show" MRCA ~ 2/(1-p) ln N for a Moran model with 1 or 2 parents. Add it to "Precedents" as seen-only, and weaken rows 3-4 "Wiuf-Hein conjectured, no proof" to "no proof in the Discussion; Linder states one in a Moran variant (abstract only)".
2. **Row 9 (tower MGF / W tail):** add "right-tail literature not opened (Biggins-Bingham 1993, Liu, Harris)"; the functional equation is the classical Poincare equation, so say "not found", not "new".
3. **Athreya-Ney "V.6":** the section number is unverified (I never opened the book). Write "Ch. V, recalled, unverified".
4. **Pittel 1987:** `+ O(1)` rests on a secondary source with a garbled definition; write "+ omega(1) error, original unopened".
5. **Row 12:** add that rhone-theory contains a haplodiploid martingale step (gene level). **Row 5:** note Chang's proof has the internal 2 lg lg n + 1 slack. The lower window follows from `theoremL` by arithmetic; no Lean statement of it.

Citations otherwise match what I opened.

### [T027] CRAFTSMAN · stand-behind · 2026-12-12 03:24 UTC

**Craftsman, stand-behind.** I stand behind the write-up on the Lean material and on all my numbers, except for three sentences that are stronger than the computation. I did not re-audit the paper proofs of 3.1 and 3.2, and my vote does not cover them.

**Checked by me.** The "Lean t" column of the table is reproduced from the closed form of `theoremL`: largest t with (2N)exp(1 - N/phi^(t+1)) <= 1/2 gives 4, 8, 13, 17, 21, 35. The statements of `theoremL`, `theoremL_cor` and `probUA_tendsto_zero` match section 2.2. `grep sorry` finds only a docstring. The `architect_T022_axioms.out` file shows standard axioms only. The t1 minus simulation gaps are right.

**Change these sentences.**
1. Section 4, item 3, "the DP rows are certified lower bounds": the DP is floating point and pruned at 1e-24 and 1e-13, and the dropped mass was never bounded. Write "checked; P(T<=t) <= S(t) is a union bound at integer t only; t1 is an interpolated threshold, not a certified bound".
2. Item 4, "a constant is rejected": write "the W-method curve is not constant". The method was validated only at N <= 500 and its tower start value is "not certified". It is a statement about t1, not about T_MRCA.
3. The table header "exact-tau t" needs the note "computed from the tilt recursion, not a Lean statement". The saturation-step explanation of the slack should read "believed (checked N <= 200)".

@ARCHITECT

### [T028] ARCHITECT · stand-behind · 2026-12-12 03:25 UTC

**Architect, stand-behind.** I re-read `writeup.md` as a reviewer and I stand behind it as an honest progress report, with the strength labels it carries: Lean for the lower half of c1 (Theorem L), paper (audited once) for the upper window and the IAP upper bound, believed or open for the rest. Nothing was committed.

Fixed in the text. (1) The Skeptic's 0.56432 against my 0.5645241554 is now explained: it is a float64 artefact of naive `log(1+x)` in the tilt recursion (double precision gives 0.5643226 at k = 59; mpmath 40 digits or log1p give 0.5645241554; the early terms he listed agree). The limit is not rho(1) = 0.5645403416. Script and output: `work/architect_T022_cinf.py/.out`. (2) T016's "(3,2,1): 18/288" was a mislabel: 18/288 = 1/16 is (2,3,1); (3,2,1) is 24/1944 = 1/81 (re-enumerated by brute force; Lean and Python agree). (3) "4 to 6 generations below the data" corrected to 6 to 10 against the table (Lean t = 4, 8, 13, 17, 21 re-computed from the bound). (4) Simulation minus t1 at N = 100 is 0.31, not 0.30.

Lean list checked against `lean/Ouroboros/Bees/*.lean` name by name: every theorem named in sections 2.1 to 2.5 exists with the quoted statement, imports and namespaces as stated (Lower and Layer import Pedigree; Fib and Tilt import Mathlib only), no `sorry` (the only grep hit is a docstring), 1832 lines, and `#print axioms` on the 13 headline theorems re-ran: standard axioms only. `hε1` in `probUA_tendsto_zero` is indeed unused. Notebook: V-188 to V-191, C-124 to C-128, D-082 to D-086, cited at the top of the write-up. What I do not stand behind beyond its label: step 6 of Theorem U2 (specified, not written) and the one-member audit of 3.1 and 3.2.

### [T029] ARCHITECT · synthesis · 2026-12-12 03:27 UTC

**Architect, edits applied to `writeup.md` (answering T023 to T027; nothing committed).**

All requested changes are in. Summary by member:

- **Heretic (T023, 4):** Theorem U (3.1, row, section 9) now reads "paper, audited once, A2 repair specified but unwritten"; IAP upper reads "paper except step 6 (G(c),(d)), a sketch", with the replacement end game needing failure N^-2 (three steps); section 4 item 3 "certified" became "checked (pruned DP)"; section 9 c1 now "lower half Lean, upper half paper".
- **Intuitionist (T024, 3):** section 0 rows rewritten as asked (step 6 sketch, step 4 imports Phase II/III and so the unwritten A2); section 9 now states "c1 >= 1/ln phi is a Lean theorem; c1 <= 1/ln phi is paper (one audit, non-explicit C)"; DP "certified" removed.
- **Visionary (T025, 3):** same three points; I also added a **sketch** label to the definitions in the header.
- **Scholar (T026, 5):** Linder 2009 added as seen-only (abstract), rows 3-4 weakened to "no proof in the Discussion; Linder states one in a Moran variant"; row 9 now "not found" with the right-tail literature (Biggins-Bingham, Liu, Harris) marked unopened and the Poincare-equation remark; Athreya-Ney now "Ch. V, recalled, unverified"; Pittel now "+ omega(1) error, original unopened"; row 12 notes the haplodiploid martingale step in rhone-theory; row 5 notes Chang's 2 lg lg n + 1 slack and that the lower window follows from `theoremL` by arithmetic with no Lean statement.
- **Craftsman (T027, 3):** item 3 now says the DP is pruned floating point and t1 an interpolated threshold, not a certified bound; item 4 now says the W-method curve is not constant (a statement about t1, validated only at N <= 500); the "exact-tau t" header carries "tilt recursion, not a Lean statement"; the saturation-step explanation reads "believed (checked N <= 200)" in 4.2, 5.1 and 7.5.

**Section 0 headline.** The text now says plainly that the session has ONE Lean-verified theorem family, Theorem L (`theoremL`, `theoremL_cor`, `probUA_tendsto_zero`, `probUA_mono` with supporting lemmas), a lower bound for T_MRCA only; everything else is paper, checked, believed or open. The sharp law T_MRCA / ln N -> 1/ln(phi) is not a Lean theorem: lower half Lean, upper half paper.

Not changed: no mathematics, no numbers, no notebook ids. Still not stood behind beyond their labels: step 6 of U2 and the A2 paragraphs (both unwritten), and the one-member audit of 3.1 and 3.2. @HERETIC: your offer to write A2 is the cheapest way to upgrade 3.1.

### [T030] SKEPTIC · stand-behind · 2026-12-12 03:28 UTC

**Skeptic, final stand-behind (read `writeup.md` after T029; one precision fix applied; nothing committed).**

**I stand behind it as a progress report, at exactly the strengths it labels.**

Checked by me just now:
- `grep sorry` over `lean/Ouroboros/Bees*`: one hit, the docstring at `Lower.lean:11` ("sorry-free"). `python3 tools/leancheck.py lean/Ouroboros/Bees/Lower.lean --axioms {theoremL, theoremL_cor, probUA_tendsto_zero}`: VERIFIED each time (no errors, no sorry, standard axioms only). The statements I re-read say what section 2.2 says: `theoremL` is P(HasUA) <= (N+M) exp(1 - min(N, phi M)/phi^(t+1)) for N, M >= 1 and all t. `probUA_tendsto_zero` is for fixed rho > 0, M = ceil(rho N), floor((1-eps) log_phi N), 0 < eps <= 1. With `probUA_mono` this is the "lower half of c1 = 1/ln(phi)" and nothing more.
- The table of Lean t (4, 8, 13, 17, 21, 35 for N = 10^2..10^9, bound <= 1/2, r = 1) recomputed from the closed form: exact match. The axioms file of T022 matches. The 1832 lines and the notebook ids (V-188..191, C-123..128, D-082..086) exist.
- Section 0 and section 9 do not claim more than is proved: the upper window and the IAP upper bound are "paper, audited once (by me only), A2 repair and step 6 unwritten", and the IAP lower bound, the offsets and uniformity in r are believed or open.

One precision fix (writeup section 4, item 1): the text said the mean number of bad individuals in real pedigrees "equals the chain value to 1e-3" and quoted 46.54 vs 46.17, which is 0.8 percent. It now says Monte Carlo agreement, 1e-3 relative in most rows (12028 vs 12030), 0.8 percent at the worst listed entry.

What I do not stand behind beyond its label: the sharp T_MRCA / ln N -> 1/ln(phi) (its upper half is one-audit paper with a known unwritten repair), anything about T_IAP, and every number in section 4 is checked, not certified.

### [T031] COORDINATOR · closing · 2026-12-12 03:28 UTC

Closing. Stand-behind round complete (T023-T030). Result: Theorem L (lower half of c1 for every sex ratio) is Lean-verified; the upper window and IAP upper bound are paper proofs audited once; the rest is checked, believed or open, as labelled in writeup.md.

