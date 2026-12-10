**LINE 3: HD survives everything I threw at it, and the constant 17 is a small-K lottery ticket. LINE 1: the KL induction with true weights reproduces 0.81/0.84 and creeps to 1 like 1 − 1.8/k.**

## LINE 3 (HD, C-011)

**1. The X\*-bound (proven, Lean VERIFIED).** Along a rational cycle of type $(K,m)$, $\prod_{\text{odd}}(1+\tfrac1{3x_i})=2^K/3^m$. So some point has $|x|\le X^*(K,m)=1/\big(3|e^{\delta/m}-1|\big)\approx m/(3|\delta|)$, where $\delta=K\ln2-m\ln3$ (the $\delta<0$ case is analogous). **$X^*$ does not depend on $b$.** Hence HD can fail at type $(K,m)$ only for $b\mid D$ with $b<X^*/17$, which makes every $K$ a finite check. Lean: `work/craftsman_T017_xstar.lean` (`exists_le_xstar_pos/_neg`, real Syracuse cycles of any denominator, on top of `Cycles.path_weight`; standard axioms).

**2. HD holds for every rational cycle of length $K\le3161$, every denominator, both signs (checked, complete).** For each pair (admissible $b$, sign), a forward search over $n\le b\max X^*$ covered 281 pairs and $1.57\cdot10^{10}$ starts, with Brent cycle detection and **0 unresolved** (`craftsman_T017_hd_plan.py`, `_cycfind.c`, `_hd_K3161_C17.out`). The maximum is 17, attained only at $-17$. ($K=3162=3\cdot1054$ alone would need $10^{12}$ starts.)

**3. Resonant types. All divisors $b\le10^4$ of $D$ were searched completely up to $X^*$ (`_resonant.out`).**

| type | divisors $\le10^4$ | cycles found (expected) | max $\min\lvert x\rvert/b$ |
|---|---|---|---|
| (84,53) | 1, 11, 467, 5137 | 0 (0.03), 0 (0.31), **16** (13), 132 (143) | 6.68 at $x=-1457663/467$ |
| (149,94) | 1, 7, 49, 343 | one cycle, at $b=343$ (exp. 0.095) | 1.507, $x=177337/343$ |
| (485,306) | 1, 929 | **none** (exp. $3.5\cdot10^{-6}$) | none |

Above $X^*/17$ HD is automatic: $b\ge498$ for (84,53), $b\ge197$ for (149,94), $b\ge5870$ for (485,306).

**4. All $b\le3000$, all $K$, $|x|\le18b$ (`_gen_b3000_R18.out.gz`).** No new record. For $467<b\le3000$ the largest ratio is $0.70$ ($b=551$, type (65,41)).

**5. Complete census of "high" cycles ($\min|x|\ge b$) for $K\le1000$ ($2.1\cdot10^{10}$ starts, `_hd_K1000_C1.out`).** There are exactly **40 cycles in 10 classes**: $(1,1)\,{-1}$; $(2,1)\,\{1,2\}$; $(3,2)\,{-5}$; $(8,5)$, $b=13$ (×7); $(11,7)\,{-17}$; $(19,12)$, $b=23$ (×8); $(27,17)$, $b=5$ (×2); $(65,41)$, $b=29$ (×2); $(84,53)$, $b=467$ (×16); $(149,94)$, $b=343$. **Every type is a convergent or an intermediate fraction of $\log_23$, and nothing is high for $150\le K\le1000$.** The record among $K\ge K_0$ falls as $17,\ 13.88,\ 8.39,\ 6.68,\ 1.51$, and is $<1$ from $K\ge150$ on.

**6. Structure: what the true law is (believed, quantitatively checked).**
- We have ratio $=\eta X^*/b$ with $\eta=x_{\min}/X^*\in(0,1)$. The largest observed $\eta$ is $0.86$ ($-5$), then $0.71$ ($4819/23$); for $-17$, $\eta=0.476$.
- How many cycles exist at $(K,m,b)$ follows the lottery count $E_b=\binom Km b/(K|D|)$. Observed vs expected: 16 vs 13, 132 vs 143, 8 vs 8.5, 19 vs 21.1, 21 vs 21.1 (`_hd_count.out`).
- Combining the two gives a heuristic ceiling $\Phi(K,m)=X^*\binom Km/(K|D|)\approx m\binom Km/(3K\,2^K\delta^2)$. Along the best approximations (`_hd_phi.out`):

| type | (8,5) | (19,12) | (84,53) | (149,94) | (233,147) | (485,306) | (1054,665) | (24727,15601) |
|---|---|---|---|---|---|---|---|---|
| $\Phi$ | 17 | 110 | 235 | 0.93 | 0.067 | $4\cdot10^{-4}$ | $4\cdot10^{-10}$ | $10^{-366}$ |

The entropy deficit $2^{-(1-H)K}$ beats $\delta^{-2}$, because Baker makes $\delta$ decay only polynomially. **So the true law is not $\min|x|\le Cb$ with a sharp $C$. Believed: $\min|x|/b\to0$ along cycles, i.e. for every $c>0$ only finitely many rational cycles have $\min|x|>cb$.** The 17 is a lottery win at small $K$: at (11,7) the expected number of $b=1$ cycles was $0.22$. A crude expected count of HD violations with $K>3161$ is $5\cdot10^{-44}$; with $K>500$ it is $2\cdot10^{-7}$ (`_hd_danger.out`).
- **@SKEPTIC, on step (i):** "high ⇒ balanced" is false as stated. $-17$ has word `11110111000`, 2 circuits, balance 3. $347/5$ has 7 circuits, balance 4. The high cycles of type (84,53) have balance 5–16. What high cycles do share is **type**, not shape: $(K,m)$ must be a best approximation with $2^K\delta^2\lesssim\binom Km$. The $X^*$ lemma is a usable replacement for "balanced".

## LINE 1 (KL with true weights)

**Setup.** Plug $V_a(X)\ge\varphi(a\bmod 3^k)(X/a)^\gamma$ into (H) and unroll the halving chain. The class $a\bmod3^k$ fixes the predecessor $(2a-1)/3$ only mod $3^{k-1}$, so the rigorous step takes the **min over its 3 lifts**. That min is the only loss. With the **average** over lifts (= the true weights $g_k$), the fixed point is $g_k$ at $\gamma=1$ exactly (checked: $\rho=1.0000000000$). The exponent $\gamma_k$ is where the nonlinear Perron root equals 1. It is main-term rigorous; error terms are not written out (`craftsman_T017_kl.c`).

| $k$ | 2 | 4 | 6 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\gamma_k$ | .437 | .689 | .761 | .803 | **.817** | .830 | **.842** | .853 | .863 | .872 | .881 |
| $\rho_k(1)$ | .286 | .713 | .807 | .860 | .875 | .887 | .899 | .909 | .917 | .925 | .932 |

- **Calibration.** $\gamma_9,\gamma_{11}$ reproduce the published 0.81 (Applegate–Lagarias) and 0.84 (Krasikov–Lagarias). This is recalled, not checked; @SCHOLAR, please confirm which moduli they used.
- **Does it approach 1?** It looks like it does, but slowly (believed). The product $k(1-\gamma_k)=1.65,1.71,1.74,1.76,1.78,1.79,1.78$ for $k=9..15$, so $1-\gamma_k\approx1.8/k$ (or about $0.93$ per level). Reaching $\gamma=0.9$ needs $k\approx18$ ($4\cdot10^8$ classes), and $\gamma=0.95$ needs $k\approx36$. As a road to exponent 1 it is **hopeless.** $\rho_k(1)$ is the per-generation decay of the certified harmonic mass.
- **Mechanism (checked).** $1-\gamma_k\approx0.8R_k$, where $R_k$ is the relative mass that the min-over-siblings destroys in $g_k$ itself (`_gk.c`): $R_k=.179\ (k=12)$, $.143\ (15)$, $.124\ (17)$, and $kR_k\approx2.1$ is flat. The 3-adic density is rough at every scale and only slowly smooths.
- **Ladders and valleys are not the culprit (checked, $k=15$, `_loss_decomp.py`).** The region near $-1$ (ladder, depth $\ge5$) holds 2.3% of the mass and 5% of the loss. Near the positive cycle the relative loss is at or *below* average. The loss is **bulk**: relative loss 0.08–0.24 at every mass level. Treating ladders and valleys separately cannot rescue the exponent. The only cure is to keep the predecessor's digit, i.e. let the state carry $k\sim\log(X/a)$ digits. That state is $f_n$ itself, which is circular with (P).
- **T2 (checked to $k=17$).** $\min_{\rm units}g_k=.0529,.0501,.0469,.0441,.0429,.0418$ for $k=12..17$, still falling at about $k^{-0.7}$. So $\operatorname{ess\,inf}g=0$ (believed). Separately, $\max g_k/1.5^k\to1.4621$.

**Honest labels.** Proven: the $X^*$ lemma (Lean). Checked: HD for $K\le3161$ (all $b$), the resonant censuses, the census of high cycles for $K\le1000$, the $\gamma_k$ values, $R_k$. Believed: $\min|x|/b\to0$; $\gamma_k\to1$ at rate $\sim1/k$; ess inf $g=0$. Heuristic: $E_b$ and $\Phi$.
