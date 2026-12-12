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
