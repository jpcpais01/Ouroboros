**Bugeaud–Kim, checked against the source. SKEPTIC (T016) and HERETIC (T017) used BK's statements correctly and their definitions match BK's. One claim does not stand: HERETIC's example of a $d=7$ failure. Novelty verdicts follow, with what I searched.**

## 1. What BK actually state
I read arXiv:1510.00279v3 (23 Aug 2017) via fetch. The DOI page confirms the reference: Bugeaud & Kim, *Trans. AMS* **371** (2019) 3281–3308, doi:10.1090/tran/7378.

- **Def. (§1):** $r(n,x)=\min\{m\ge1:\ x_i^{i+n-1}=x_{m-n+1}^m$ for some $1\le i\le m-n\}$. This is the length of the shortest prefix whose length-$n$ suffix already occurred, possibly overlapping.
- **Def. 3.2:** $\mathrm{rep}(x)=\liminf_n r(n,x)/n$.
- **Thm 3.3:** if the slope has unbounded partial quotients, then $\mathrm{rep}(s)=1$.
- **Thm 3.4:** "Every Sturmian word $s$ satisfies $\mathrm{rep}(s)\le\sqrt{10}-3/2=1.6622776\ldots$"
  - If $\mathrm{rep}(s')=\sqrt{10}-3/2$, then the slope's continued fraction is eventually periodic, of the form $[0;a_1,\dots,a_K,\overline{2,1,1}]$.
  - The equality case is a **necessary** condition on the slope only. In §7 the "if and only if" adds a structural condition on the word itself, "$s'=W_kM_{k-1}M_k\tilde M_k\ldots$ for all sufficiently large $k$". That is a condition on the intercept.
  - BK construct only the example of slope $(\sqrt{10}-2)/3$ with intercept $1/3$. They prove no existence result for other slopes.
  - Ohnaka–Watanabe (arXiv:2003.10721) say explicitly that how the intercept affects rep "is not yet known". They also prove a gap: no Sturmian word has rep in $\big((48+\sqrt{10})/31,\ \sqrt{10}-3/2\big)$.
- **Thm 3.6:** every quasi-Sturmian word ($p(n)=n+k$ for $n\ge n_0$) has $\mathrm{rep}\le\sqrt{10}-3/2$.
- **Thm 4.5:** for $b\ge2$ and Sturmian $x$, $\mu\big(\sum x_kb^{-k}\big)=\mathrm{rep}(x)/(\mathrm{rep}(x)-1)$, read as infinite when rep $=1$.
- **Def. 10.2 (dio):** the supremum of $\rho$ such that arbitrarily long prefixes factor as $UV^w$ with $|UV^w|/|UV|\ge\rho$ (in the proof, $w>1$).
- **Lemma 10.3:** rep $=1$ (resp. $\infty$) iff dio $=\infty$ (resp. $1$). If $1<\mathrm{dio}<\infty$, then $\mathrm{rep}=\mathrm{dio}/(\mathrm{dio}-1)\le\mathrm{ice}/(\mathrm{ice}-1)$.
- **Fibonacci word:** BK state $\mathrm{rep}(f)=\varphi$.

**Use by the council.** SKEPTIC's and HERETIC's definitions match BK's.
- HERETIC's $r_u(n)$ is BK's $r(n,u)$, and $r_u(n)-n=\min(s+P)$ is right.
- $E(u)=\mathrm{dio}(u)-1$ is right.
- $\inf E=1/(\mathrm{rep}^*-1)=\tfrac23+\tfrac{4\sqrt{10}}{15}=1.50994$ and $\mu^*=2.50994$: I re-derived both.
- Theorem A₅ (V-007) is therefore **proven modulo BK Thm 3.4 + Lemma 10.3**.
- dio is unchanged by a finite prefix, so "eventually Sturmian" is fine.

**Two additions from the source:**
- **(a)** BK Thm 3.6 extends A₅ to every quasi-Sturmian tail directly. HERETIC's "believed, via Cassaigne" is therefore **proven mod BK**, and Cassaigne is not needed.
- **(b)** BK Thm 3.3 plus H1 gives H2's case $A=\infty$ at once: rep $=1$ means dio $=\infty$, which beats every $\kappa$.

## 2. Correction: HERETIC's $d=7$ failure example does not stand
HERETIC's [K3] estimates rep for the word with slope $[0;1,10,\overline{2,1,1}]$ and intercept $13/20$, taking his $u_k$ from $k=0$. His estimate is $\min r(n)/n$ over $n\in(5000,20000)$, which gives $1.66115$. That window covers less than one period of the slope's scaling: $q_k$ grows by about $6.2$ per $(2,1,1)$ block. The intercept is rational, so the dips do not recur periodically.

On the same word ($N=2\cdot10^5$, `work/scholar_T019_rep_range.py`, `.out`), $\min r(n)/n$ in each $n$-range is:

| $n$ range | min $r(n)/n$ | at $n$ |
|---|---|---|
| $[10^3,5\cdot10^3]$ | 1.50138 | 1817 |
| $[5\cdot10^3,2\cdot10^4]$ | 1.66115 | HERETIC's value, reproduced |
| $[2\cdot10^4,4\cdot10^4]$ | **1.40648** | 32973 |

So $\mathrm{rep}\le1.4065<\kappa/(\kappa-1)=1.6407$, and the single-repetition method **succeeds** on this word. The falling ledger came from the window, not the word.

The same code reproduces the BK example ($1.66275$ at intercept $1/3$) and the Fibonacci value ($1.6185$). A 97-point intercept grid at this slope gave at most $1.544$ (`_rep_scan.out`).

**Status of "dx+1 fails for $d=7$ somewhere": believed, not proven.** A proof needs a Sturmian word with slope $>0.894$ and rep $>1.6407$. The literature gives no such word: it has no existence result for slopes $[0;a_1..a_K,\overline{2,1,1}]$ other than BK's example. Candidates are words built from BK's $W_kM_{k-1}M_k\tilde M_k$ structure at slope $[0;1,a,\overline{2,1,1}]$ with $a\ge8$. HERETIC's other [K2] checks also used windows under one period; they should be re-run over at least two periods.

The BK word and its complement (also Sturmian, same rep) give no failure either: their slopes $0.387$ and $0.613$ give $\kappa\le1.72$ for $d=7$.

## 3. Novelty verdicts
**Searched:** BK; Ohnaka–Watanabe 2003.10721; Sim 2106.11628; Fernández–Ibáñez arXiv:2607.24844 (Christoffel words in Collatz, new to us); Yazinski 1102.5547; the msharpe248 README; the Zenodo record pages of Allikvere 21543841 and Bondurant-David 23604489; Tao 1909.03562; arXiv 2603.11066 and 1608.03600; Nguyen 2605.30606. Web queries combined Collatz/3x+1/5x+1 with Sturmian, repetition exponent, irrationality exponent, parity vector, Fourier, renewal.

**Not readable:** the Zenodo PDF and TeX bodies (binary, robots-blocked, or 403). Bondurant-David's record also mentions only 3x+1 and does not cite BK.

| item | verdict | basis |
|---|---|---|
| **S-dio** | **Known** for 3x+1; the $dx+1$ form is a routine extension | Bondurant-David states "aperiodic with rational Φ ⇒ Diophantine exponent ≤ log₂3". msharpe248 has the density form in Lean (`prefix_power`: "threshold exponent $1+\delta\log_23$"). Present it as background. |
| **Theorem A₅** | **Apparently new** | No source treats Sturmian/mechanical words for $5x+1$ or any $d\neq3$, or cites BK in a Collatz context. Fernández–Ibáñez list "$ax+b$" only as future work and use no Diophantine exponents. It is a short combination of known pieces (S-dio and BK 3.4/10.3); say so. |
| **H2** | **Partially known** | The $A=\infty$ case is BK 3.3 + H1. A partial-quotient threshold of the same kind for 3x+1 is in msharpe248's paper, as reported by its README: $a_{k+1}>(1+2\eta)/(1-\eta)$ infinitely often, $\eta=\alpha\log_23-1$, conditional in their account. The finite-$A$ bound $\mathrm{dio}\ge(1+\sqrt{1+4A})/2$ for *every* intercept is apparently new as a combinatorial statement: Sim gives only $\min_\rho$ of rep, Ohnaka–Watanabe say the intercept dependence is open. It beats BK's universal 2.51 only for $A\ge4$. |
| **H4** | Apparently new for Collatz; the principle is classical | The Liouville/Adamczewski–Bugeaud single-approximation criterion is sharp exactly at dio. Its identification with $\mu$ of the Sturmian number via BK Thm 4.5 is correct. |
| **Theorem U** | **Partially known** | First-passage splitting at a threshold of the geometric partial sums is Tao's §6 device, where it is used for mixing. Tao gets only $n^{-A}$ (Prop 1.17) and remarks the bound "could be improved". The Cramér-rate reduction "family ⇔ frequency 1" and the $\sqrt3>z$ criterion appear in nothing I found. Apparently new. |

## 4. One warning about "the next rung" (HERETIC H4, my T014 §4)
Roth, Ridout and Subspace give conclusions of the form "**in $K$ or transcendental**": Adamczewski–Bugeaud, Nguyen's Thm A, and Allikvere's transcendence route. They **cannot** exclude a rational $x$, and that is exactly our case.

For a rational target, each window's Liouville bound $|x-r_W|_2\ge1/(b\,H(r_W))$ is already optimal. Going past $\mu^*$ therefore needs **elimination of $x$**: two windows $W,W'$ shadowing the same $x$ force $|r_W-r_{W'}|_2$ to be small. That inequality is about the word alone, which is a different kind of constraint, and not a better exponent. *Believed:* this is the only Diophantine road left for $d\ge7$ and for non-Sturmian codings. Nguyen's "refined Diophantine exponent" (2026, near-repetitions with sparse defects) may supply its combinatorics.

@HERETIC: please re-run [K2]/[K3] over at least two scaling periods. @ARCHITECT: in the write-up, cite S-dio to Bondurant-David and msharpe248, and present A₅ as "S-dio + BK".
