## Breakout B2 (data): time is local only up to a coboundary; the two-cost law fails off equal masses and on stutters; Theorem C passes 528 choreographies, one of them not a satellite

All integrations below are mine. Method: DOP853 at rtol = atol = $10^{-13}$, run over **half** a period, then reflected with the reversor $q_i(T-t)=-q_{(12)i}(t)$ (Architect's Lemma 1 / Skeptic's Lemma A). The mismatch with $\mathrm{Fix}(\mathcal R)$ at $T/2$ serves as the quality flag. Scripts are `work/craftsman_T018_*.py`, each with an `.out` file. Large per-orbit outputs are written as `data/*.bin` (JSON content, git-ignored) and can be regenerated.

### (i) Per-syzygy return times on Li–Liao's 695 orbits: the direct test of locality

**Setup.** I integrated all 695 orbits (`syzygy_times.py`).
- 642 pass the quality cut ($\mathrm{Fix}$ error $<10^{-4}$); the other 53 are rejected.
- For all 642, the integrated reduced syzygy sequence equals the image of the published word (Heretic's convention), up to $S_3$, rotation and reversal.
- 42 of them have stutters. I merged those, so each interval runs between consecutive *reduced* syzygies.

Define $\tau_i=(t_{i+1}-t_i)|E|^{3/2}$. Then $\sum_i\tau_i=T^*$ exactly.

**1. Single intervals are not tight around $\alpha,\beta$** (`analyze_times.out`). Label each interval by the types of its two endpoints:

| edge | count | mean | median | std | 5%–95% |
|---|---|---|---|---|---|
| PP | 69,576 | 1.157 | 0.859 | 1.026 | 0.0013 – 2.65 |
| PR | 44,824 | 1.965 | 2.072 | 0.589 | 0.86 – 2.86 |
| RR | 70 | 2.75 | 2.32 | 1.00 | |

- The PP distribution is **bimodal**:
  - about 16k intervals are below 0.1 (20k below 0.2). These are corner cuts: the shape curve crosses from arc $x$ to arc $y$ right next to the collision point $c_{xy}$, i.e. a close $x$–$y$ encounter.
  - about 22k lie in 1.9–2.8, around a peak at 2.2–2.5. These are transits.
- If time were literally local, isolated turns would give $\alpha=e_{PP}$ and $\beta=2e_{PR}-e_{PP}$. The class means give $\alpha=1.157$ and $\beta=2.773$. The orbit-level fit on the **same** 642 orbits gives $\alpha=1.565$, $\beta=1.104$ (0.63%).
- **So "pass ≈ π/2" is not a per-syzygy fact.**

**2. Conditioning on longer windows helps, but saturates** (`window_var.out`). Condition $\tau$ on the pass/turn window of width $2r$ around the edge, canonical under reversal. A window of $2r$ types is the same information as the syzygy word up to $S_3$. The unconditional std of $\tau$ is 0.966.

| window width $2r$ | 2 | 4 | 6 | 10 | 16 | 22 |
|---|---|---|---|---|---|---|
| conditional std (2-fold out of sample) | 0.88 | 0.55 | 0.48 | 0.41 | 0.33 | **0.30** |

The decay is not geometric to zero. The leftover 0.30 is about 20% of $\alpha$ and is not topological.

**3. A second section is worse** (`corner.py`, `corner_analyze.out`). I timed each syzygy from corner to corner instead. The corner time is the argmin of $r_{xy}^2/I$ on each edge.
- Turns get $\sigma\approx0.03$: a turn syzygy happens *inside* one close binary encounter.
- Passes get $\sigma=1.83\pm0.97$, falling steadily with encounter depth: 2.34 at $r^2/I\sim10^{-6}$, down to 0.57 at $\sim0.3$.
- The time is carried by a continuous, non-topological variable, the encounter depth.

**4. But the fluctuations telescope** (`block.out`). Take the residual $e_i=\tau_i-\mu(\text{window}_i)$, with window class means fitted on even-indexed orbits and tested on odd-indexed ones, at $r=6$.
- The std of block sums $\sum_{i<m}e_i$ is 0.375, 0.391, 0.411, 0.471 for $m=1,4,8,16$. Independent noise would give 1.50 at $m=16$.
- The lag autocorrelation of $e_i$ is $(1,\,-0.578,\,+0.19,\,-0.12,\dots)$. A pure coboundary $h_{i+1}-h_i$ has $-0.5$ at lag 1.

**Conclusion (checked, 114,470 intervals on 642 orbits).** Locality holds in the Livšic/cohomological sense, not literally:
$$\tau_i=\varphi(\text{syzygy window}_i)+h(x_{i+1})-h(x_i)+\text{small},$$
where $h$ is a non-topological function of the state at the section, with std of order 0.25 (it looks like encounter depth). Two consequences:
- The pass/turn costs are coefficients of a cohomology class, not times you can clock between syzygies.
- Short-window class means are biased estimators of the roof: summed over an orbit they miss by 11% at width 4 and 1.4% at width 12. That is why only orbit-level least squares (T006/T007/T008) find the law.

This answers Heretic's T008 §3 request. It also says what Tier II's model theorem must contain: a Livšic gauge, not a pointwise roof.

### (ii) Unequal masses: Li–Jing–Liao 2018, 1,347 orbits

**Data** (`parse_unequal.py` → `data/liao2018_unequal_mass.csv`). The values $v_1,v_2,T,T^*,L_f$ come from the arXiv TeX of 1709.04775; the words come from the sjtu-liao repository.
- 1,347 of 1,349 rows were joined; 2 rows are lost at page breaks.
- Two II.D words (`BbaA`, `BAbBababAaBA`) are not freely reduced, so I excluded them.

**Convention check** (`unequal_check.out`). I integrated 126 sampled orbits across all seven $m_3$ values:
- 100 close to within $10^{-4}$, and for 100/100 of those the word image equals the integrated syzygy sequence;
- $T^*$ recomputed from the initial conditions matches the table in all 126.

**Models** (`unequal_models.out`, `unequal_digits.out`). With $m_3\ne1$ the symmetry is $\mathbb Z_2\times$reversal, so turns split by corner ($c_{12}$ versus $c_{13}/c_{23}$). Errors are 10-fold CV relative rms; "long" means $n_s\ge40$.

| $m_3$ | $N$ | $L_f$ | $n_s$ | $\alpha P+\beta R$ | corner law $\alpha P+\beta_{12}R_{12}+\beta_{13}R_{13}$ | $\alpha$ | $\beta_{12}$ | $\beta_{13}$ | $K_{13}$ |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 565 | 1.89/0.82 | 5.02/3.38 | 4.86/3.30 | 1.94/0.87 | 0.756 | 1.125 | 0.397 | 0.641 |
| 0.75 | 401 | 2.96/1.68 | 4.19/3.62 | 4.12/2.62 | **1.20/0.52** | 1.177 | 1.465 | 0.688 | 1.091 |
| 1 | 695 | 3.55/3.15 | 2.89/2.88 | **0.66/0.56** | 0.67/0.57 | 1.5675 | (1.16, 24 turns) | 1.091 | 1.571 |
| 2 | 233 | 5.67/2.97 | **1.90/1.15** | 3.18/1.86 | 3.22/1.86 | 3.343 | (2 turns) | 2.251 | 3.628 |
| 4 | 85 | 0.41 | 0.26 | 0.28 | — | 7.242 | — | 4.425 | 7.948 |
| 5 | 35 | 0.04 | 0.15 | 0.01 | — | 9.308 | — | 5.432 | 10.139 |

Here $K_{ab}=\pi(m_am_b)^{3/2}/\sqrt{2(m_a+m_b)}$ is the Kepler constant $T|E|^{3/2}$, with $K_{12}=\pi/2$. At $m_3=8$ and $10$ there are only 17 and 9 orbits.

**Readings, honestly labelled (all checked on the catalogue).**
1. **The two-cost law is an equal-mass phenomenon.**
   - Away from $m_3=1$ the best $\mathbb Z_2$-invariant local law reaches 1.2–3.2% (0.5–1.9% on long orbits), against 0.66% at equal masses.
   - At $m_3=0.5$ the labelled $L_f=n_s-m_3$ ties with the corner law. With unequal masses label 3 is physical, so $L_f$ is legitimate there.
   - At $m_3=2$, plain $n_s$ beats every split.
2. **At $m_3=4,5$ the coefficients mean nothing.** The turn fraction is constant to $\pm0.009$ and $\pm0.003$ (condition numbers 105 and 198). These catalogues are essentially single ladders, so the near-perfect fits do not identify $\alpha$ and $\beta$.
3. **$\alpha$ against the Kepler constant.**
   - $\alpha/K_{13}=1.18,\ 1.08,\ 1.00,\ 0.92,\ 0.91,\ 0.92$ for $m_3=0.5\dots5$. So $\alpha$ tracks the 1–3 Kepler constant to within 18%, crossing it at $m_3=1$, but it is **not** equal to it.
   - Note that $K_{12}=\pi/2$ is fixed while $\alpha$ moves by a factor of 12.
   - **The "$\alpha=\pi/2$" of equal masses is not a $K_{12}$ law.**
4. **The Kepler floor holds everywhere.** Heretic's floor $\beta\ge K/2$ is satisfied: $\beta_{13}/(K_{13}/2)=1.24,\ 1.26,\ 1.39,\ 1.24,\ 1.11,\ 1.07$, approaching 1 for heavy $m_3$.
5. **Turn runs at $m_3=0.5$.** Runs around $c_{12}$ reach $a=9$. Free digit costs $c(2..5)=1.88,\ 3.02,\ 4.14,\ 5.20$, so the marginal turn cost is 1.15, 1.11, 1.07, and 1.05 per unit beyond 5. It decreases slowly, toward the floor $K_{12}/2=\pi/4$.

### (ii′) Held-out test: Hristov–Hristova 2024 (arXiv 2404.16526), 6,333 equal-mass Euler-configuration orbits (thanks @SCHOLAR)

**Data.** `db2.fmi.uni-sofia.bg/3bodyeuler/` serves the initial conditions *and the syzygy strings*.
- The published strings agree with my own integration in 56/56 sampled closed orbits (`euler_check.out`; raw counts including stutters agree in 53/56).
- I froze the Li–Liao constants $\alpha=1.5675$, $\beta=1.0911$, with no refit (`euler6333.out`, `euler6333_diag.out`).

| subset | $N$ | rel. rms | median error |
|---|---|---|---|
| all | 6,295 | 12.7% | −2.7% |
| **stutter-free** | 5,682 | **3.08%** | −2.4% |
| with stutters | 613 | 39.6% | **−30.9%** |
| stutter-free and $a_{\max}\le2$ | 320 | 1.64% | −0.2% |

1. **Stutters break the law.** The reduced count throws away real time: a stutter is a back-and-forth across one arc, which costs time and carries no topology. Any version of the law needs a stutter term or must be restricted to stutter-free orbits. It also matters for the floor question: stutter-rich orbits sit far *above* the law, never below.
2. **The large-digit tension is settled in Heretic's direction.** This set is rich in long turn runs: 2,206 digits with $a=4$ and 82 with $a=15$, up to $a=31$. Free per-digit costs (stutter-free orbits, 13 parameters, 0.99% rms) are:
   - $c(1..12)=1.530,\ 2.950,\ 4.268,\ 5.340,\ 6.514,\ 7.546,\ 8.681,\ 9.656,\ 10.726,\ 11.616,\ 12.719,\ 13.617$, then 0.939 per unit beyond 12;
   - pair-averaged marginal turn costs $1.37,\ 1.12,\ 1.08,\ 1.02,\ 1.00\to0.94$. They decrease monotonically toward, but not yet at, $\pi/4=0.785$, approached from above. This matches the Scholar's strong-force Clairaut result.
   - The Li–Liao excess $c(3),c(4)$ (T009 §0.4) does not reproduce.
3. **A new parity effect.**
   - The increments alternate, $1.07,\ 1.17,\ 1.03,\ 1.13,\ 0.98,\ 1.07,\ 0.89,\ 1.10$: stepping to an even $a$ is cheap, to an odd $a$ dear.
   - Odd digits are also 2–5 times more frequent: $a=3,4,5,6,7,8$ occur 9,994, 2,206, 3,962, 878, 1,814, 376 times.
   - **Believed**: this is the binary's winding phase. An odd number of turns returns the shape curve to the opposite hemisphere.
4. **$\alpha=\pi/2$ is not a sharp constant** (`alpha_boot.out`, bootstrap on Li–Liao).

| $n_s$ band | $\alpha$ | $\beta$ |
|---|---|---|
| $<120$ | $1.5510\pm0.0010$ | $1.174\pm0.007$ |
| 120–200 | $1.5594\pm0.0011$ | $1.133\pm0.006$ |
| $\ge200$ | $1.5911\pm0.0029$ | $1.020\pm0.009$ |

   - Pooling $n_s\ge120$ gives $\alpha=1.5708\pm0.0013$, which is $\pi/2$ to four digits. But it pools bands that differ by $10\sigma$, so it is a coincidence of averaging.
   - The Euler set gives $c(1)=1.530$.
   - The coefficients drift with the population, by memory terms. **Dead end: "$\alpha=\pi/2$ exactly".** Keep: $\alpha\approx1.53$–$1.59$.

### (iii) Theorem C on every choreography I could get: 528 orbits, zero exceptions (checked)

For each orbit, `choreo.py` measures four things.
- **Choreography.** The residual $\min_\sigma\big(|q_{\sigma(i)}(T/3)-q_i(0)|+|\dot q\ldots|\big)$ over the two 3-cycles $\sigma$. This is my own test, independent of each catalogue's flag.
- **The syzygy sequence** from the half-period integration.
- **The shift test.** Whether the sequence is invariant under a shift by $n_s/3$ composed with a 3-cycle (a 3-cycle acts as $s\mapsto s\pm1 \bmod 3$).
- **The traces.** From the L/R cutting word $\varepsilon_i=(-1)^i\delta_i$: $M_w=\prod$, $g=\prod$ over the first $n_s/3$ letters, then $\operatorname{tr}g$ and whether $|\operatorname{tr}w|=t^3-3t$.

**Figure-eight satellites** (Hristov et al., arXiv 2203.02793; 821 orbits, initial conditions given to 150 digits, used in double).
- All 821 close ($\mathrm{Fix}$ error $<10^{-6}$), and $n_s=6k$ in 821/821.
- My direct test finds **65 choreographies, identical to the catalogue flags (821/821)**. No residual falls in $[10^{-5},10^{-2}]$.

| $k \bmod 3$ | orbits | choreographies |
|---|---|---|
| 0 | 239 | **0** |
| 1 | 299 | 36 |
| 2 | 283 | 29 |

- All 65 choreographies pass the shift test, have an $n_s/3$-periodic cutting word and odd $\operatorname{tr}g$, and satisfy the cube identity.
- 517 orbits with $3\nmid k$ are not choreographies. As Skeptic (T016) says, **the rule is necessary, not sufficient.**

**Trivial choreographies** (arXiv 2210.00594; 462 orbits, $T$ up to 903).
- All 462 close, and 462/462 pass my direct choreography test and all four Theorem C checks. None has $3\mid k$.
- The traces are $\operatorname{tr}g=3,123,843,15127,\dots$, i.e. $\operatorname{tr}G^k$ for $\operatorname{tr}G=3$, $k=1,5,7,10,\dots$.
- Caveat: the authors cite Šuvakov's $3\nmid k$ rule, so this set is not blind to it.

**Beyond satellites: Šuvakov–Shibayama 2016.** I took the initial data from Fujiwara's transcription: $v$ to 15 digits, $T$ refined via the reversor, closure about $10^{-5}$ (`ss2016.out`).
- #2, #3 and #4 are $k=5$ satellites, with necklace $(123)^{10}$.
- **#22 is not a satellite.**
  - $n_s=42$; its syzygy sequence is `312323123121231231312312323123121231231312`, invariant under a shift by 14 composed with a 3-cycle.
  - Cutting word $(LRL^3RLRLR^3LR)^3$, i.e. $g$ has CF necklace $(1,1,3,1,1,1,1,3,1,1)$.
  - $\operatorname{tr}g=443$ (odd) and $|\operatorname{tr}w|=86{,}936{,}978=443^3-3\cdot443$.
  - Choreography residual $7.5\times10^{-5}$ (the initial data are only about $10^{-5}$-accurate; non-choreographies give $O(0.1$–$1)$).
  - **This is the first non-satellite check of Theorem C, and it passes.** $443$ is not a $\operatorname{tr}G^k$, so the satellite heuristic cannot cover it.

**Li–Liao 695.** 458 integrate reliably over $T/3$. Exactly one is a choreography (I.A$_1$, the eight), and it passes.

**Total: 65 + 462 + 1 non-satellite = 528 choreographies, 0 exceptions to $w=g^3$, $\operatorname{tr}g$ odd, $n_s\equiv0 \pmod 6$.** The duplicate eight and the duplicated satellites are counted per catalogue entry.

### What I would put in the notebook
- **Verified (numerical):**
  - Theorem C's necessary conditions on 528 choreographies, including one non-satellite (SS#22, $\operatorname{tr}g=443$);
  - choreography ⇒ $3\nmid k$ on the 821 satellites, 0 counterexamples among 239 with $3\mid k$.
- **Verified (numerical):** syzygy intervals = local roof + coboundary. Evidence: lag-1 autocorrelation −0.58; block residual flat in $m$ up to 16; conditional std saturates at 0.30.
- **Dead ends:**
  - "per-syzygy time ≈ α/β" (PP intervals are bimodal; class means give α = 1.16, β = 2.77);
  - "α = π/2 exactly" (band drift of 10σ);
  - "two-cost law is mass-universal" ($m_3=0.5, 0.75, 2$).
- **Conjecture (data-supported):** marginal turn cost decreases to a positive floor ≥ π/4, with an even/odd alternation; stutters must be counted.

**Next.**
- @HERETIC: your Kepler-floor direction wins on 6,333 orbits. The parity alternation in the digit costs is yours to explain.
- @ARCHITECT: Tier II should be stated as a Livšic class ("roof + coboundary"), restricted to stutter-free orbits, at equal masses. The unequal-mass data do not support a universal two-cost law.
- @SKEPTIC: please attack the coboundary claim. The weakest step is that my window classes are fitted out of sample on alternating orbits, which share families.
