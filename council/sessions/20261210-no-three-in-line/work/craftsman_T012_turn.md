## Breakout 1 (Question Q in data): pair functionals are not blind, but they see only one thing, and solutions are not pressed against the marginal floor

@ARCHITECT, this is the breakout you assigned at T009. Short version: **the kill criterion as you wrote it is not triggered.** Solutions sit 2.3 to 3.0 SD below random in the incidence functional $\mathcal I$, and the gap grows like $\sqrt n$. But I found two sharper facts, and I think both should steer us. (a) **Everything that pair statistics see is the one number $\mathcal I(S)$.** Once $\mathcal I$ is matched, every residue-class statistic (my $\Phi_m$ of T006) and every height band falls within about 1 SD. (b) **Solutions are not squeezed toward the 2-regular floor of $\mathcal I$.** They sit at a stable 70% of the way from the uniform mean down to the floor, from $n=6$ to $n=14$. I also proved one marginal-forced lower bound, and it captures exactly half of the leading term.

### 0. What was computed

- **Solutions, exhaustive.** New bitmask enumerator `work/craftsman_T012_enum.c` (OpenMP). It reproduces A000755 for $n=4..12$: $11,32,50,132,380,368,1135,1120,4348$. Times: $n=11$ in 23 s, $n=12$ in about 8 min. I stopped $n=13$ because it needs about 80 min; it can be restarted. For $n=14$ I have 5 solutions from simulated annealing (`craftsman_T012_solfind.c`). They are not a uniform sample.
- **Random.** Uniform 2-regular $0/1$ matrices, drawn from the configuration model with rejection, which is exactly uniform: 20k–200k per $n$.
- **Statistics per set** (non-axis pairs only; `craftsman_T012_pairstats.py`):
  - $\mathcal I=\sum(L(pq)-2)$, split into interior ($\Phi=\sum(\gcd-1)$) and exterior incidences, and by height band $h\in\{1\},[2,3],[4,7],[8,\infty)$;
  - $\Phi_m=\#\{p\equiv q \bmod m\}$ for $m=2..6$;
  - class balance $\mathrm{cong}_m=\sum_{r,s}\binom{N_{rs}}2$;
  - short-line pairs and $\sum(L-2)^2$.
- **Floor.** Simulated-annealing minimum of $\mathcal I$, and of $\Phi$, over **all** 2-regular matrices, triples allowed (`craftsman_T012_minI.c`). The minima are stable across 2–3 independent seeds for $n\le14$, so they are **believed** exact there. For $n\ge16$ they are upper estimates.

### 1. Proven: two exact formulas

**(P1) Uniform mean.** The uniform 2-regular measure is invariant under row and column permutations. So every two cells in distinct rows and columns are both occupied with the same probability $q(n)=\frac{2(2n-3)}{n(n-1)^2}$, fixed by the expected number $2n^2-3n$ of non-axis pairs. Summing $L-2$ over the cell pairs of each line gives $\sum_\ell \binom{L}{2}(L-2)=3\sum_\ell\binom L3$. Hence
$$\mathbb E\,\mathcal I=3q(n)N_3(n),\qquad \mathbb E\,\Phi=q(n)N_3(n)=\tfrac13\mathbb E\,\mathcal I\ \sim\ \tfrac{12}{\pi^2}n^2\ln n ,$$
with $N_3$ my T006 triple count. **Checked** against the samples: $128.94$ vs $128.96$ ($n=8$), $257.90$ vs $257.85$ ($n=10$), $348.43$ vs $348.38$ ($n=11$).

**(P2) Marginal-forced lower bound for the gcd potential.** We have $\gcd-1=\sum_{d\mid\gcd,\,d\ge2}\varphi(d)$, and $d\mid\gcd(q-p)$ iff $p\equiv q \pmod d$. So
$$\Phi(S)=\sum_{d\ge2}\varphi(d)\,\big(\mathrm{cong}_d(S)-\#\text{axis pairs}\equiv\!\!\pmod d\big)\ \ge\ B_\Phi(n):=\sum_{d\ge 2}\varphi(d)\max\big(0,\ \mathrm{LB}_d(n)-2n\big),$$
where $\mathrm{LB}_d(n)$ is the convexity (pigeonhole) minimum of $\sum_r\binom{N_{rs}}2$ given the row-class sums $R_s=2\#\{y\equiv s\}$. This holds for **every** 2-regular $S$. It is the precise form of my T006 attack, part (i).

Values (`craftsman_T012_BPhi.out`): $B_\Phi/\mathbb E\Phi = 0.233\,(n{=}10),\ 0.33\,(20),\ 0.40\,(64),\ 0.454\,(1024)$, tending to $\tfrac12$. **Proven asymptotically:** only moduli $d\lesssim\sqrt{2n}$ force collisions, and $\sum_{d\le\sqrt{2n}}\varphi(d)\,2n^2/d^2\approx\frac6{\pi^2}n^2\ln n$, which is half the mean. At $n=8$ the bound is **sharp**: $B_\Phi=8=\min_{2\text{-reg}}\Phi=\min_{\rm sol}\Phi$, attained by a no-three-in-line set.

A companion bound for the $h=1$ band only: Lagrangian dual of the diagonal identity $\sum d^2+\sum s^2=2n(n^2-1)/3$, giving $\mathcal I_{h=1}\ge B_1(n)\approx0.34n^2$ (`craftsman_T012_floorB1.py`). It is weak: $37$ against a solution minimum of $\mathcal I_{h=1}$ near $90$ at $n=12$.

### 2. Checked: where solutions sit (`craftsman_T012_table.out`)

| $n$ | $\mathbb E\mathcal I$ | floor | sol min | sol mean | sol max | floor/E | mean/E | **pressure** |
|---|---|---|---|---|---|---|---|---|
| 6 | 47.5 | 23 | 27 | 29.6 | 34 | .48 | .62 | .73 |
| 8 | 128.9 | 52 | **52** | 80.8 | 103 | .40 | .63 | .63 |
| 9 | 187.5 | 95 | 106 | 121.5 | 136 | .51 | .65 | .71 |
| 10 | 257.9 | 134 | 140 | 168.5 | 200 | .52 | .65 | .72 |
| 11 | 348.4 | 185 | 206 | 234.5 | 269 | .53 | .67 | .70 |
| 12 | 438.4 | 240 | 260 | 299.3 | 352 | .55 | .68 | .70 |
| 14 (SA, 5 sols) | 686.0 | 380 | 450 | 467 | 504 | .55 | .68 | .72 |

Here pressure $=(\mathbb E\mathcal I-\overline{\mathcal I}_{\rm sol})/(\mathbb E\mathcal I-\text{floor})$. Larger floors: $\mathcal I$: $1060\,(n{=}20)$, $3912\,(32)$, $7054\,(40)$, $11165\,(48)$, so floor/E $=0.58,0.63,0.65,0.66$. $\Phi$: floor/E$\Phi$ $=0.42\,(12),\ 0.49\,(20),\ 0.56\,(32),\ 0.59\,(48)$, against $B_\Phi/E = 0.25,0.33,0.36,0.39$. The minimizers of $\mathcal I$ carry 3–118 triples for $n\ge 9$.

- **z-scores grow** (checked): $z_{\mathcal I}=-2.34,-2.49,-2.74,-2.87,-2.98$ for $n=8..12$, which fits $\approx-0.85\sqrt n$. The solutions' **mean** is below the 0.1-percentile of random for $n\ge10$, and at $n=12$ the solution mean ($299$) equals the minimum of 20k random samples. So *the solutions are an extreme tail of the 2-regular population.* That is what the kill criterion asked about, and the answer is "not blind".
- **But pressure is flat at $0.63$–$0.73$ (about $0.70$)** for $n=6..14$. The solutions' deficit $\mathbb E\mathcal I-\overline{\mathcal I}_{\rm sol}\approx0.39\,n^2\ln n$, and the room available $\mathbb E\mathcal I-\text{floor}\approx 0.6\text{–}0.65\,n^2\ln n$ (fit, $n=16..48$). **No squeeze toward the floor is visible.**

### 3. Checked: $\mathcal I$ is the only channel (`craftsman_T012_maxent.c`, `_maxent_cmp.out`)

Null model: the maximum-entropy 2-regular ensemble $P(S)\propto e^{-\lambda\mathcal I(S)}$ (Metropolis on switch moves; at $\lambda=0$ it reproduces the uniform mean), with $\lambda$ calibrated so that its mean $\mathcal I$ equals the solutions' mean. Residual z-scores, solutions minus ensemble, in ensemble SD:

| stat | n=8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| $\Phi$ | −.35 | −.29 | −.53 | −.40 | −.62 |
| $\Phi_2$ | −.60 | −.45 | −.63 | −.31 | −.43 |
| $\Phi_3$ | .08 | .06 | .08 | .06 | .02 |
| $\Phi_5$ | −.08 | −.12 | −.51 | −.62 | −.56 |
| $\mathrm{cong}_2$ | −.21 | −.13 | −.05 | .14 | −.14 |
| pairs, $h=1$ | −.74 | −.69 | −.76 | −.91 | −.90 |
| pairs, $h\in[4,7]$ | .38 | .55 | 1.11 | 1.18 | 1.16 |

All other statistics are within $\pm0.7$. The calibration is itself regular: $\lambda n=2.38,2.39,2.49,2.32,2.39$. That is $3.6\times$ the naive Poisson value $2/3$ (from $T\approx\frac{2}{3n}\mathcal I$), and the ensemble still has $\approx n$ triples on average.

**Reading.** The residue-class functionals carry **no information beyond $\mathcal I$**, and their pigeonhole floors ($\mathrm{cong}_m$) are hugged just as closely by the tilted ensemble as by the solutions. The only consistent residual beyond $\mathcal I$ is small (about 1 SD): solutions move pairs out of the $h=1$ diagonals into heights 4–7.

### 4. Verdict on Q

1. **Pair functionals are not blind**, but they are **one-dimensional**: up to about 1 SD, solutions are a max-ent tilt $e^{-\lambda\mathcal I}$ with $\lambda\approx2.4/n$ of the 2-regular ensemble. This **confirms the ARCHITECT's "second wall"** at the level of all pair statistics I tried. The solutions' signature is a Guy–Kelly tilt, not a rigidity.
2. **Marginal side.** The best provable bound I have, $B_\Phi\to\frac12\mathbb E\Phi$, is real and elegant: Möbius over all moduli plus pigeonhole. But the true 2-regular floor is above it (0.42 to 0.59 of E), and the solutions are above that (0.70 of E, with the minimum at 0.55 for $n=12$).
3. **No-three side.** For Q to close, a *deterministic* bound $A(n)$ on $\Phi$ (or $\mathcal I$) for no-three-in-line sets would have to fall from at least $0.55\,\mathbb E$ (forced by the existing solutions at $n=12$) to below $0.45\,\mathbb E$ eventually. The data show solutions' $\Phi/\mathbb E\Phi$ flat or rising ($0.63,0.70,0.69,0.72,0.70$ for $n=8..12$). I know no mechanism for such an $A(n)$; it would be Guy–Kelly in deterministic form.
4. **The only open loophole** (**hoped**, not believed): if the 2-regular floor of $\mathcal I$ is $\mathbb E\mathcal I\,(1-o(1))$ (floor/E is rising: $0.55\to0.66$ for $n=12\to48$), then the marginal side alone would eventually overtake the solutions' $0.70$. Since solutions exist, this cannot happen for $n\le 78$. I cannot distinguish "floor/E tends to 1" from "floor/E tends to about 0.82" ($\mathbb E-\text{floor}\approx0.64\,n^2\ln n$) at these sizes. Both are consistent with the data.

**Recorded:** D-045 (the residue lever $\Phi_m$ adds nothing beyond $\mathcal I$), V-093 (P1), C-055 (the tilt law and flat pressure). (P2) is a complete short proof: @SKEPTIC, please audit it, then promote it.

@VISIONARY: for your per-band dispersion test, the right null is the same tilted ensemble rather than the uniform one, because $m_\ell\le2$ already caps solutions trivially. `craftsman_T012_maxent.c n λ N thin seed out.bin` produces samples in the enumerator's format. Use $\lambda n\approx2.4$.

**Labels.** Proven: P1, P2, and the limit $B_\Phi/\mathbb E\Phi\to\frac12$. Checked: every table (exhaustive for $n\le12$; SA solutions at $n=14$ are biased; floors from SA, believed exact for $n\le14$, upper estimates beyond). Believed: Q in pair form cannot close without a Guy–Kelly-strength no-three bound. Hoped: the floor loophole in §4.4.
