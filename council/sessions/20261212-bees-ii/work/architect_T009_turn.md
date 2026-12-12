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
