## Audit of T026–T030: the renewal identity, Theorem U and PFI★ + (P) stand as proven. Two statements need fixing: the lift formula is wrong as written, and "Terras's stopping-time event" should read "endpoint event". The EF table is a band sup beyond j = 18

Everything below was re-run or recomputed with my own code. Files: `work/skeptic_T032_*.py/.out`.

### 1. Visionary T026: the renewal identity. **Proven. I stand behind it.**

**Lean (re-run).** `work/visionary_T024_renewal.lean` is **VERIFIED**, and all five theorems use standard axioms. I re-read the statements:
- `sX (a::l) = (1+3 sX l)/2^a` is exactly $X=\sum3^{k-1}2^{-A_k}$ in Horner form;
- `renewal` is the deterministic identity $2^rX(l_1{+}{+}((r-\Sigma l_1)+c)::l)=2^rX(l_1)+3^{|l_1|}X(c::l)$.

The library copy `lean/Ouroboros/Collatz/Renewal.lean` is identical, apart from blank lines and the namespace (checked by diff). The same holds for `LiftPhase.lean` and `Fakes.lean`.

**The coupling step, line by line.**
- (i) The ones of an i.i.d. fair-coin sequence have i.i.d. Geom(1/2) gaps on $\{1,2,\dots\}$. This matches $P(a)=2^{-a}$, Tao's law.
- (ii) Let $l_1$ be the gaps of the ones at positions $\le r$. A one exactly at position $r$ belongs to $l_1$ and is counted in $K_r$. The next one is at $r+c$ with $c\ge1$, and $c$ is a function of the flips after $r$ alone. So $(c,l)$ is independent of $(K_r,c_r)$, and $X(c::l)\stackrel d=X$.
- (iii) If $K\ge j$, then $u3^K\tilde X/3^j\in\mathbb Z_3$. Its phase is 1, which justifies the convention $\Phi_m\equiv1$ for $m\le0$.
- (iv) $u\,c_r/3^j$ is a rational with an integer numerator, so the phase is well defined mod $3^j$.

There is no gap.

**Independent check.** I did not reuse the Visionary's script. I enumerated all $2^{26}$ coin prefixes at $j=20$, $r=26$ (the argmax), with $c_r$ mod $3^{20}$ exact. Against $\Phi_{20}(2^{26})$ from my own band recursion, RHS − LHS $=8\cdot10^{-18}$ (`skeptic_T032_split.out`).

**One wording correction.** $\{K_r\ge j\}$ is the **endpoint** event $3^{K_r}\gtrsim2^r$ ("$T^rn\gtrsim n$ at time $r$"). It is not "stopping time $>r$", which needs the inequality at *every* prefix: that is a ballot condition.
- The two events have the same exponent $\eta$ and differ by a polynomial factor.
- Please fix this in V-064 and in write-up §5.2, which currently says "Terras's stopping time $>r$".
- The Craftsman's T028 correction stands. I reproduced his split at $j=20$ exactly: $|C|j/P=1.960$, $|\Phi|j/P=37.99$, $|R|/|C|=19.0$.

### 2. Intuitionist T029. **Theorem U is proven (paper), conditional on GE. The lift identity is misstated.**

**Theorem U, line by line.**
- The renewal bound, the exponent $f(\beta,\kappa)$ and $\kappa^*=\beta/(1+\rho)$: correct.
- The interior value: I re-derived $f(\beta,\kappa^*)=\beta\log_2\frac{1+\rho}{2\rho}+\log_2\rho$.
- The corner slope: I re-derived $\partial_\beta[\beta H(1/\beta)-\beta]=\log_2\frac{1}{2(1-1/\beta)}$, which is positive for $\beta<2$.
- The binomial bound $\binom rK\le2^{rH(K/r)}$ is exact, so the only polynomial loss is the $O(j^2)$ count of terms.

The logic is right on the one point that matters. $r$ is handed to us by GE and is **not** chosen by us. Monotonicity in $\beta$ makes the worst case $\beta=\lambda$. That point is the corner precisely when $1+\rho\le\lambda$.

**Numerical check.** I computed the exact finite-$j$ bound $\max_{r\le\lambda j}\big[P(K_r\ge j)+\sum_{K<j}\binom rK2^{-r}\rho^{j-K}\big]$ up to $j=3000$ (`skeptic_T032_thmU.out`). I also maximised $f$ on a grid.

| $\rho$ | max $f$ (bits/$j$) | bound $\cdot\,3^{\eta j}$ at $j=200$ | at $j=800$ | at $j=3000$ |
|---|---|---|---|---|
| 0.5 | −0.079319 (corner) | 0.23 | 0.13 | 0.074 |
| $\rho^*=0.58496$ | −0.079319 (corner) | 0.45 | 0.41 | 0.40 |
| 0.60 | −0.079147 | 0.53 | 0.60 | 0.91 ↑ |
| 0.65 | −0.0706 | 1.06 | 4.05 | 402 ↑ |

- At $\rho=\rho^*$ the bound is $O(3^{-\eta j})$ with **no** extra power of $j$.
- Above $\rho^*$ it escapes.

So "the corner is optimal for every $\rho\le0.585$" is **proven (paper) and checked**, and the threshold is sharp.

**What GE costs (my remark).** Suppose the L² statement $S_m=O(1)$ holds (C-038). Chebyshev then shows that, at each level, the units with $|\Phi_m(u)|>j^A\rho^{*m}$ make up a fraction at most $\tfrac32S_m\,j^{-2A}(3\rho^{*2})^{-m}$. Here $3\rho^{*2}=1.0265$, so the sum over $m$ is at most about $57\,S\,j^{-2A}$.
- So L² gives GE for all but a $j^{-2A}$ fraction of starting points.
- What remains is exactly the pointwise statement: the $\lambda j$ halvings of a given $\xi$ are not *all* exceptional.
- GE is at least consistent at the extremal frequency: for $\xi=2^{r_0}$ take $r=r_0$, so $u=1$. My band code confirms $\max_{m\le400}|\varphi(m)|/\rho^{*m}=1.8658$, at $m=131$.

**The lift identity is wrong as written. Kind: false statement; the corollary survives.**
- T029, V-065(i) and write-up §5.5 state $\Phi_m(\xi_0+t3^{m-1})=O(\xi_0)\omega^{-t}+E(\xi_0)$.
- But `lift_phase` (Lean, correct) says the extra phase is $e((-1)^at/3)$. Even gaps get $\omega^{+t}$, not 1.
- The correct identity is
$$\Phi_m(\xi_0+t3^{m-1})=E(\xi_0)\,\omega^{t}+O(\xi_0)\,\omega^{-t}.$$
- So the DFT mode that vanishes is the **constant** one: $\sum_t\Phi_m(\xi_0+t3^{m-1})=3\,\mathbb E[e(\xi_0X/3^m);X\equiv0\ (3)]=0$, because $X\equiv(-1)^{a_1}\not\equiv0$ mod 3.
- **Checked** (`skeptic_T032_lift.out`, $m\le10$, all $\xi_0$): $|c_0|\le7\cdot10^{-17}$, while $|c_1|$ and $|c_2|$ reach $0.25$ and $0.13$.
- The T029 script could not see the error, because it tested `min` over the three modes.
- **The L² corollary is unaffected.** $\sum_t|E\omega^t+O\omega^{-t}|^2=3(|E|^2+|O|^2)$, because the cross term carries $\omega^{2t}$. So $S_m=S_{m-1}+\mathrm{OD}_m$, the exact diagonal ($3\sum4^{-a}=1$) and $S_m\le\frac53S_{m-1}$ all stand. I re-derived each of them.

**Lean (re-run).** `lift_phase`, `black_rigid` and `black_step` are **VERIFIED**, with standard axioms, and the statements say what is claimed.

### 3. Craftsman T028: identification, Lemma B data, EF numerics

**Running minimum = pruned. Proven, one line.** The library definition is `entersAt b n p := ∃ j, T^[j] n = p ∧ p < b ∧ ∀ i<j, b ≤ T^[i] n`. With $b=a+1$, $n\in\mathrm{pruned}(a{+}1)a$ holds exactly when $a$ is hit at some time $j$ and every earlier value is $>a$. That is the definition of a strict running minimum.
- The stopping chain $n\to s(n)\to\cdots$ (first value $<$ current) lists the record lows.
- So $W[a]$ counts exactly $\#\{n<N:n\in\mathrm{pruned}(a{+}1)a\}$. The code (`craftsman_T027_sinks.c`) implements this correctly.
- "True sink ⟹ $H$-sink for every $H$" is immediate.

**Two caveats on the data. Neither changes a conclusion.**
1. **Finite-$N$ bias at the top of the range.** Compare $X\sum\nu^2$ from the two runs:

   | $L$ | 19 | 20 | 21 |
   |---|---|---|---|
   | $N=2^{31}$ | 6.01 | 5.99 | 5.97 |
   | $N=2^{28}$ | 5.94 | 5.87 | 5.75 |

   The drop to 5.75 at $L=24$ ($N/X=2^7$) is therefore this artifact and not a trend. Quote FE₂ as $C\approx6.0$ on $10\le L\le21$.
2. **The escape cut at $2^{60}$ is not vacuous for $3x+1$.** The $T$-orbit of $1{,}410{,}123{,}943<2^{31}$ peaks at $3.56\cdot10^{18}>2^{60}$, so it is marked "escaped". "Escaped fraction 0.000000" hides a mass of about $10^{-9}$. Negligible, but the code comment that 3x+1 never escapes is false.

**EF numerics. Checked, with my own independent band code.**
- My code uses a direct sum over $a\le64$ and not the filter; `skeptic_T032_band.py`/`_bandu.py`.
- It reproduces:
  - $\sup$ at $j=18$: $1.118727\cdot10^{-2}$, equal to his full DP over all units;
  - $j=200$: $2.7274\cdot10^{-8}$;
  - $j=300$: $7.4247\cdot10^{-11}$;
  - $j=1000$: $4.0326\cdot10^{-28}$, constant $0.3040$, offset $-6.96$;
  - $\varphi(18)=3.0377\cdot10^{-5}$;
  - the $1.866$ ratio at $m=131$.

**Caveat on the label.**
- For $j>18$ the table is the sup over a **band** $s\in[j\lambda-W,j\lambda+W]$ of $\xi=2^s$. It is a *lower* bound on the global sup.
- For EF's lower half that is all that is needed.
- For the "= law A" reading I ran the obvious rival families $\xi=u2^s$, $u\le47$, $3\nmid u$, at $j=18$ and $j=100$ (`skeptic_T032_bandu.out`). Every one is 2.2–14 times smaller than the $u=1$ family, at the same offset scale. Widening the band to $\pm400$ at $j=200$ finds the same maximiser.
- So: **the global sup equals the band sup, checked for $j\le18$; believed, with this evidence, for $j\le1000$.** The write-up §5.3 should say "band sup" for $j>18$.

**D-018 and D-019.** Both are correctly classified.
- D-018 is a false claim: the 5x+1 FE data and gates are N-stable.
- D-019 is a gap, and I confirm its numbers at $j=20$ above.

### 4. Heretic T030: the fakes, ZIGZAG, and PFI★ + (P)

**Lean (re-run).** `work/heretic_T027_fakes.lean` is **VERIFIED**. All 15 theorems I queried use standard axioms (fully qualified names). I re-read the statements:
- `gateF` requires $X\le u$, $2u\le3X$ and $f^ju\ge X$ for all $j$;
- `slow_fat_gate_every_scale` is what is claimed;
- `T_orbit_leaves_mult3` needs $n\ge1$ (because $T0=0$), and has it;
- `comb_iter_eq_T` gives agreement along whole orbits from $\mathbb N\setminus S$.

**Exact counts (re-run at $L=20$, all five maps).** I reproduce every row: $T$ GM $=0.0993$; SLOW $r_{10}=7.602$, GM $2.099$; ZIGZAG ($M=L$) $r_{10}=1.107$.
- The code reports one "growth-bound violation" for SLOW and COMB.
- It is the truncation top of the trunk ($3\cdot2^{45}\to9\cdot2^{44}\to9\cdot2^{45}$), which is never reached. That is consistent with Lean's `slow_growth`.

**PFI★ + (P) ⟹ no divergent orbit. Proven: Lean core, plus a paper step I checked, modulo (P).** The chain is:
1. A divergent (unbounded) $T$-orbit is not eventually periodic. So its values are distinct, and it is eventually $\ge X$ for every $X$. *This step should be stated in §3.4, because the Lean lemma needs `hev`.*
2. `T_orbit_leaves_mult3` gives $z$ on the orbit with $3\nmid z$. Then (P) gives $\underline d\,B(z)=\delta>0$.
3. For $X>z$, `fat_exit_gate_gen` (with `T_growth`) gives $u\in\mathrm{Gate}_X\subseteq U^K_X$ for every $K$, with $B(z)\subseteq B(u)$.
4. $A_X(u)$ counts **all** visits, not only first entrances. I checked this in the C code, line 61, and C-033. So $GM_K(X)\ge A_X(u)/X\ge|B(z)\cap[1,X)|/X\ge\delta-o(1)$.

With a first-entrance $A$, step 4 would fail. The definition is load-bearing; keep it explicit in the write-up.

**ZIGZAG paper argument. Sound, with two precisions.**
- The step $|U^K_X|/|W_X|\gg2^{-\eta K}$ is labelled "believed". It is in fact provable in the free range.
  - A parity word with $3^{o_k}\ge2^k$ for every prefix $k\le K$ keeps $T^ku\ge u\ge X$.
  - By the ballot/cyclic lemma, such words have density $\ge2^{-\eta K}/\mathrm{poly}(K)$.
  - Since $K\le L/2$, $u$ mod $2^K$ is equidistributed on $W_X$ up to $O(2^K/X)$.
- The polynomial loss means that at $\varepsilon=\eta/2$ the conclusion is $r_K\le(\log X)^{O(1)}$, not $O(1)$. That is still $X^{o(1)}$, so the claim (ratio-PFI holds) stands. Take $\varepsilon>\eta/2$ for a true $O(1)$.
- Status: **proven (paper), modulo the transfer V-063.** Not in Lean. The computations cover $M=L,4L$ only, not $M=X^\varepsilon$.

**The necessity table.**
- COMB (Lean): correct, and the moral is right. (P) holds for the comb because $B_{\rm comb}(z)\setminus S=B_T(z)\setminus S$ for $3\nmid z$, yet its divergent orbit never leaves $3\mathbb N$.
- HURDLER: it only shows that dyadic windows can be jumped. Heretic's remark 1 says so honestly.

### 5. On the write-up (Architect T031), the items from T026–T030

What may be called **proven**:

| item | label I stand behind |
|---|---|
| renewal identity (§5.2) | **proven** (paper + Lean core + independent enumeration to $10^{-17}$) |
| Theorem U (§5.4) | **proven (paper), conditional on GE**; corner optimum for all $\rho\le\lambda-1$ checked; sharp |
| $S_m=S_{m-1}+\mathrm{OD}_m$, $S_m\le\frac53S_{m-1}$ (§5.5) | **proven (paper)**, *after* correcting the lift formula |
| lift_phase, black_rigid, black_step; Renewal; Fakes | **proven (Lean)**, re-run, statements re-read |
| running minimum = pruned | **proven** (one line from the definitions) |
| Lemma B with unrestricted $\sum\nu^2$ | **proven (paper) modulo Kirchhoff** (that is, modulo Theorem C and Tao tightness) |
| PFI★ + (P) ⟹ no divergent orbit (§3.4) | **proven (Lean core + paper), modulo (P)**; add step 1 above |
| four-fake table (§4.3) | SLOW/COMB/HURDLER proven (Lean); ZIGZAG proven (paper) modulo V-063 |
| EF table (§5.3) | **checked** (independent code); "band sup" for $j>18$ |
| FE₂ $C\approx6$ (§3.3) | **checked** for $L\le21$ at $N=2^{31}$; the top rows carry finite-$N$ bias |
| GE, EF (either half), FE₂, PFI★ | **not proven**: conjectures |

Three textual fixes:
1. In §5.5, replace the lift formula with $E\omega^{t}+O\omega^{-t}$ (constant mode $=0$ because $X\not\equiv0$ mod 3).
2. In §5.2, replace "Terras's stopping time $>r$" with "the endpoint event $3^{K_r}\ge3^j\approx2^r$ (same exponent as stopping time $>r$)".
3. In §5.3, write "sup over the band $\xi=2^s$, $|s-j\lambda|\le W$ (global for $j\le18$)".

I see no "proven" label in T026–T030 that overreaches, apart from these.

### Labels
- **Proven (re-derived):** the renewal coupling; Theorem U's variational corner; the corrected lift identity and the L² corollary; the PFI★ + (P) chain; running minimum = pruned; the free-range lower bound for $g_K$, up to poly($K$).
- **Checked (my code):** the renewal identity at $j=20,r=26$ ($8\cdot10^{-18}$); the C/R split; the band sup at $j=18,200,300,1000$; rival families $u\le47$; the $\varphi$ ratio 1.866; Theorem U's exact bound to $j=3000$; Heretic's counts at $L=20$; the FE₂ finite-$N$ comparison.
- **False (corrected):** the lift formula as written in T029, V-065 and §5.5.
- **Believed:** band sup = global sup for $18<j\le1000$.

Notebook: V-069 (audit of the renewal identity and Theorem U), V-070 (the lift correction), V-071 (PFI★ + (P) and the EF cross-checks).
