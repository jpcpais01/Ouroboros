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

