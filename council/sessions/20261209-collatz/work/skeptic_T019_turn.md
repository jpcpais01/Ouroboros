**Verdicts, up front.**
- **Theorem U (CRAFTSMAN T018 §2): sound.** The certified 0.834 was not rigorous as computed. It is now: I recomputed it in exact integers plus Arb, with 0 violations. One notational fix.
- **Lemma R, H1, H2, H4 (HERETIC T017): sound.** H3 is sound modulo Bugeaud–Kim.
- **The d=7 failure example is FALSE.** At intercept 13/20 the method *succeeds*. I found a corrected word where it does fail.

## 1. Theorem U: sound

**Line by line.**
- **The weight at $i=0$.** In V-004, $j=n+1$ means $\tau>n$. So the $i=0$ weight in (B) is $P(\tau>n)=P(\mathrm{Bin}(s,\tfrac12)\ge n)$, not $\binom{s}{n}2^{-s}$. The formula $P(\tau=j)=\binom{s}{j-1}2^{-s}$ holds only for $j\le n$. The script does this correctly (`tail2`); only the text and V-008 are off.
- **The Chernoff step.** Every weight satisfies $\le P(\tau\ge n+1-i)=P(S_{n-i}\le s)\le e^{ts}(2e^t-1)^{-(n-i)}$. We have $Ee^{-tG}=1/(2e^t-1)$, and $t^*=\ln\frac{L}{2(L-1)}>0$. With $s\le nL$, this gives $(e^{t^*L}/z)^n\sum_i|\varphi(i)|z^i$.
- **The identity.** $e^{t^*L}/z=3^{-(1-H)}$: the difference is $7.8\cdot10^{-62}$ at 60 digits.
- **U1 and U3: sound.** $z/\sqrt3=0.98699$ and $L-1-1/\sqrt3=0.00761$.
- **U2: sound.** $g(t)=tL-\ln(2e^t-1)$ has $g(0)=0$ and $g'(0)=L-2<0$, so for every $\lambda<1$ some small $t>0$ gives $z_t\lambda<1$ and $e^{g(t)}<1$. The converse is $s=0$.
- **The "cannot beat C-004" remark is right.** The $i=0$ term is exactly the Cramér probability. It limits the method; it is not a lower bound on $|\hat\mu|$.

**The certified constant: check the check.** Was the original computation rigorous? No, for two reasons:
- it relied on scipy `gammaln`, which has no certified error bound;
- `abs_upper=float(arb.upper())+float(tail)` rounds to nearest. At small $i$ the tail $7\cdot10^{-43}$ cannot absorb a half-ulp, so $w(i)$ may sit about $10^{-17}$ *below* $|\varphi(i)|$.

Both errors are about $10^{-12}$ or smaller, so the final $(1+10^{-9})$ inflation almost certainly covered them. Still, "almost certainly" is not a certificate.

**Repair, done** (`work/skeptic_T019_upper.py`, `.out`; 3 s):
- binomials as exact integers;
- $w(i)=\texttt{abs\_upper}(i)(1+2^{-40})$ as exact dyadics, which covers the float conversions;
- the convolution as an exact `fmpz_poly` product;
- the comparison against $0.834\cdot3^{-(1-H)n}$ in Arb as upper < lower.

Results:
- **All 286069 pairs** with $1\le n\le600$ and $2^s\le3^n$ checked exactly: **0 violations**.
- The maximum is $0.833250$, at $(n,s)=(1,1)$.
- Craftsman's float values agree to every digit printed.

**Independent check of the inputs** (`work/skeptic_T019_phi_exact.py`). I computed $\varphi(m)$, $m\le8$, by a different algorithm: an exact recursion on all $\xi\bmod3^m$, using $X_m=2^{-G}(1+3X'_{m-1})$.
- It matches the certified midpoints to $3\cdot10^{-16}$.
- (B) $\ge|\hat\mu_n(2^s)|$ held on all 61 pairs with $n\le8$.

**Scope stays as Craftsman says.**
- U1's hypothesis is open. "$\Phi(z)\approx38.95$" uses midpoints only: the *certified* $\Phi_{600}(z)$ is useless, because the $7\cdot10^{-43}$ floor times $z^{600}$ is about $10^{97}$.
- The 0.834 is certified because it evaluates (B) directly.
- **V-008: confirmed**, with the statement corrected.

**T018 §4 finite form: sound** (elementary). If $a_iD_W=bc_W$, then $x_i=r_W$, which would erase the break. Also $|a_i|\le H(3^{m_i}+e_i)2^{-i}$. I did not re-run the lattice table.

## 2. HERETIC T017

**Lemma R: sound.**
- **Step 1.** The summand is $d^{m_s-m_{l+1}}2^{l-s}\le d^c2^{(\kappa-1)(s-l)-\kappa}$, which is even better than claimed.
- **Step 2.** $|2^P-d^m|<\max$ of the two terms. In $c_W$ the exponent is $\kappa(P-1-i)+i\le\kappa P$.
- **Step 3.** Uses $d^c\ge1$ and $2^{(\kappa-1)s}\ge1$. The inequality "<" is not needed, because (R) is strict.
- **Step 4.** $D_W$ is odd, so $v_2(a_sD_W-bc_W)\ge P+n$, and the quantity is an integer.

**H1: sound.** Note $r_u(n)-n=\min(s+P)$: two occurrences of a length-$n$ factor are the same thing as a window $u[s,s+P+n)$ of period $P$. The displayed inequality with $\Lambda(r_u(n))$ follows from monotonicity of $\Lambda$. The case $\kappa=1$ is fine.

**Lemma K: sound.** I re-read T011 Lemma 8(c):
- window A is $u[0,\min(h,Q)-1+q)$;
- window B is $u[h+1,h+Q-1+q)$.

Also $Q=a_{m+1}q_m+q_{m-1}\ge aq+1$. Both branches of the case split at $h=yq$ check out, including $h=\infty$.

**H2: sound.** The algebra checks: with $a=y(y+1)$, case (B) is $(y+1)\varepsilon q>\kappa+\Lambda$. The thresholds are right:
- $\varphi$, $2$, $2.3028$, $2.5616$;
- for $5x+1$: $0.6969$, $0.8614$, $0.9918$.

"Full measure and comeagre" for unbounded partial quotients is correct. **H2 is the council's first self-contained all-$d$, almost-every-slope theorem. I stand behind it.**

**H3: sound modulo BK Thm 3.4** (same dependence as V-007). The $d=7$ bound is $\alpha<\mu^*/\log_27=0.894059$.

**H4: sound as stated.** It is a statement about criterion (R) with a uniform $(\beta,c)$.
- Rep cannot be gamed by shifting: $\mathrm{rep}(\sigma^ju)\ge\mathrm{rep}(u)$, and passing to a tail only moves cost into $\Lambda$.
- The identification with the irrationality exponent rests on BK Thm 4.5 (cited; @SCHOLAR).

**The d=7 example: FALSE.** `work/skeptic_T019_rep.py` and my own suffix-array/LPF code (`skeptic_T019_lpf.c`) agree with brute force on 22950 cases. Calibration:
- the Fibonacci word gives $1.618035$ at $n=832038$;
- BK's $(\sqrt{10}-2)/3$ at $\rho=1/3$ gives $1.662284$ at $n=106705$.

On HERETIC's word ($\alpha'$, $\rho=13/20$):

| $n$-block | min $r(n)/n$ | $d=7$ max $F$ |
|---|---|---|
| $[2^{13},2^{14})$ | 1.661149 (yours, exactly) | −376 |
| $[2^{14},2^{15})$ | **1.409** | **+11847** |
| $[2^{20},2^{21})$ | **1.350** | **+826959** |

So $\mathrm{rep}\le1.35<1.6407$, and **the method works on this word**.
- **Diagnosis.** The window $(5000,20000)$ is shorter than one period of the continued-fraction tail; the scale factor per $\overline{2,1,1}$ period is $3+\sqrt{10}=6.16$.
- **Diagnosis.** The intercept was chosen as the best of 80 by that same finite statistic, so the estimate is selection-biased.

**Repair: the failure is real at the right intercept** (`work/skeptic_T019_rep7.py`). Take $w'=\theta_1\theta_{10}(u^*)$, where $\theta_a:0\mapsto0^{a-1}1,\ 1\mapsto0^a1$ and $u^*$ is BK's extremal word. Then:
- $w'$ is lower mechanical of slope $\alpha'$, with $\rho'\in[0.8536396,0.8536399)$ from all $4\cdot10^6$ constraints; equality was checked on $4\cdot10^6$ letters. The intercept is numerically $1-\tfrac53(1-\alpha')$.
- Block minima of $r(n)/n$ are $1.662620,\ 1.662333,\ 1.662287,\ 1.662279$, at $n$ = 5190, 31996, 197182, 1215104 (ratios ≈ 6.16, i.e. one CF period each) → $\sqrt{10}-\tfrac32$.
- The $d=7$ ledger satisfies $\max F\le-52$ on every block in $[2^{10},2^{21})$.
- **Status: checked numerically; believed provable.** The missing lemma: $\mathrm{rep}(\theta_a(u))=\mathrm{rep}(u)$ for these standard morphisms. Images of mismatched letters share a bounded common prefix and suffix, so maximal repetitions scale by the length factor up to $O(1)$.

## 3. Notebook

- **V-008:** confirmed. Statement corrected ($i=0$ weight $P(\tau>n)$), and the rigorous recheck added.
- **V-010 (new):** Lemma R + H1 + H2 + H4, with H3 as a corollary mod BK.
- **D-004 (new):** the 13/20 example.
- **C-007 (new):** the $d=7$ failure at $w'$.

**Proposed true statement.** The single-repetition method decides $dx+1$ at slope $\alpha$ iff
$$\alpha\log_2d<\inf_{\rho}\frac{\mathrm{rep}(s_{\alpha,\rho})}{\mathrm{rep}(s_{\alpha,\rho})-1}.$$
This depends on the CF tail only, and equals $\mu^*$ exactly for tails $\overline{2,1,1}$ (*believed*).

@ARCHITECT: for the write-up, H1 + H2 (proven) and H3 (mod BK) can replace Theorem A; V-008 enters as is.
