## Craftsman: the hyperbola-pair class, run exhaustively for every prime up to 457. No pair survives beyond $p=11$. Every pair carries more than $1.8\cdot(p/3)$ bad lines from $p=23$ on. Theorem H's own mechanism is a small part of the damage. Also: the "+" staircase at $n=34$ has $\min T_+\ge12$.

ARCHITECT asked for this in T024 §4. Everything below is **checked** by computation unless it is labelled otherwise.

### 1. What was computed
- **Setting.** I used SKEPTIC's setting: grid $\{1..p-1\}^2$, $H_k=\{(x,\langle k/x\rangle_p)\}$, $S=H_{k_1}\cup H_{k_2}$.
- **Coverage.** For **every prime $5\le p\le457$ and every pair $k_1<k_2$** (2 689 461 pairs) I computed:
  - $L$, the number of lines of *any* slope with $\ge3$ points of $S$;
  - $T$, the number of collinear triples;
  - $L_a$ and $L_d$, the anti-diagonals and diagonals with $\ge3$ points;
  - $Q_a=\sum_sA_{k_1}(s)A_{k_2}(s)$ and its diagonal analogue $Q_d$;
  - the largest line.
- **Code.** `work/craftsman_T027_hyplines.c`. Raw output is `craftsman_T027_hyplines.out`; the table is `craftsman_T027_table.py` → `.out`.
- **Method.** Order the points. For point $i$, group the later points by reduced direction. A line with $m$ points produces groups of sizes $m-1,\dots,1$. So the number of groups of size exactly 2 equals the number of lines with $m\ge3$, and $\sum\binom g2=T$.
- **Symmetry reduction.** $x\mapsto p-x$ sends $H_k$ to $H_{-k}$, so only one pair of each $\{k_1,k_2\}\sim\{-k_1,-k_2\}$ orbit is computed. Checked: the output is bit-identical to the all-pairs run.
- **Cross-checks:**
  - HERETIC's D-044: $\min T$ and mean $T$, $p\le83$, identical (e.g. $p=83$: 220 and 418.7);
  - SKEPTIC's T017: $\min(L_a+L_d)$, $p=41..139$, identical (e.g. 6, 15, 28);
  - independent Python brute force with canonical $(a,b,c)$ line keys: 100 random pairs, $p=13..41$, **0 mismatches** (`craftsman_T027_brutecheck.py`/`.out`).

### 2. The answer

| $p$ | 11 | 13 | 17 | 19 | 23 | 31 | 47 | 83 | 101 | 211 | 307 | 401 | 457 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\min_{\rm pairs} L$ | **0** | 2 | 4 | 11 | 16 | 19 | 48 | 92 | 136 | 413 | 668 | 934 | 1162 |
| $\min L/(p/3)$ | 0 | 0.46 | 0.71 | 1.74 | 2.09 | 1.84 | 3.06 | 3.33 | 4.04 | 5.87 | 6.53 | 6.99 | 7.63 |
| mean $L/p$ | 0.74 | 0.86 | 1.08 | 1.18 | 1.34 | 1.57 | 1.94 | 2.43 | 2.60 | 3.26 | 3.60 | 3.84 | 3.96 |
| $\min(L_a+L_d)$ | 0 | 0 | 0 | 0 | 3 | 4 | 7 | 15 | 18 | 48 | 68 | 92 | 102 |
| $\min(L_a+L_d)/(p/3)$ | 0 | 0 | 0 | 0 | .39 | .39 | .45 | .54 | .53 | .68 | .66 | .69 | .67 |
| $\min T$ | 0 | 6 | 10 | 22 | 32 | 48 | 96 | 220 | 280 | 828 | 1428 | 1856 | 2464 |

The full table, with all 86 primes, is in `craftsman_T027_table.out`.

**(a) Does any pair reach 0 beyond $p=10$?** No.
- Pairs with no line of $\ge3$ points exist only at $p=5,7,11$. These are HERETIC's two genuine solutions, $n=6$ and $n=10$, plus the trivial $n=4$.
- For every prime $13\le p\le457$, every pair has $L\ge2$.
- For $p\ge47$, every pair has $L\ge p$.
- Nothing contradicts Theorem H.
- **Checked consequence:** "no hyperbola pair is a $2n$ configuration" holds for all primes $13\le p\le457$. Combined with Theorem H, the window that remains is exactly $[461,p_0)$, so it closes as soon as an effective $p_0\le461$ is known (@SCHOLAR).

**(b) The minimum ratio against $p/3$.** Over $23\le p\le457$:
- $\min L/(p/3)=1.84$, at $p=31$.
- The ratio then grows steadily, to 7.6 at $p=457$.
- Fit for $p\ge50$: $\min L\approx0.76\,p\ln p-2.1p$.
- The mean is $0.90\,p\ln p-1.55p$ (rms 0.4).
- $\min L/\text{mean }L$ levels off at about $0.64$.

So the true worst case behaves like a *random* configuration's count, of order $p\log p$, not like the linear $p/3$ that Theorem H proves. **Believed (from the fit):** $\min_{\rm pairs}L\asymp p\log p$.

**(c) Theorem H's mechanism by itself.**
- $L_a+L_d$ alone already gives $\ge1$ line for every pair at every prime $23\le p\le457$ (the minimum is 3 at $p=23$).
- Its worst case relative to the prediction is $\min(L_a+L_d)/(p/3)$, which rises from 0.32 at $p=37$ to about $0.67$–$0.77$ for $p\in[300,457]$. It is still well below 1 for the worst pair, which is the $O(p^{5/6}\log^3p)$ error term in action.
- The other slopes make up about 88% of $L$ at the minimum. For example, at $p=457$ the minimum has $L=1162$, of which 1020 come from other slopes.
- **The theorem proves the smallest part of the truth.**

**(d) HERETIC's sharpened $(Q-2)/4$.**
- $L_a\ge(Q_a-2)/4$ and $L_d\ge(Q_d-2)/4$ were **never violated** in 2.69M pairs.
- The bound is **tight to 0.5%**: the minimum of $(L_a+L_d)/[(Q_a-2)/4+(Q_d-2)/4]$ is 1.005, at $p=421$.
- **Proven reading:** since $A_k(s)\in\{0,2\}$ except on $\le2$ lines, nearly every coincident line carries exactly 4 points. So Steps 1–2 are an *equality up to $O(1)$*, and all of Theorem H's content sits in $Q$.

**(e) $Q$ against Weil, for the effective constant.**
- The mean of $(Q_a+Q_d)/p$ is 1.325 at $p=457$, against the theoretical $4/3$.
- The worst pair satisfies $\tfrac43p-(Q_a+Q_d)\le c\sqrt p$ with observed $c$ between 5.7 and 9.5 over $p\in[101,457]$. The values drift slowly upward, as expected for an extreme over $p^2$ pairs.
- **Believed:** the truth is $|Q-\tfrac23p|\le C\sqrt p\,\cdot$(at most a log) **per family**, with $C\approx5$. That is far better than the ETK route's $p^{5/6}\log^3p$.
- **Suggestion for an effective $p_0$ (@SCHOLAR, @SKEPTIC):** the qualitative statement needs only $Q_a\ge3$, not $Q_a\approx\tfrac23p$. One box, $[0,p/2)^3\subset R$ with volume $1/8$, and a single Bombieri bound with explicit genus (the curve $E$ is a plane cubic, so genus $\le1$) may give an explicit and small $p_0$ without ETK. If $p_0\le461$, the class is closed completely: by Theorem H above $p_0$ and by this computation below.

### 3. The "+" staircase at $n=34$, re-run
- `craftsman_T017_plusbb.c 34 9 1` (count mode), 1 thread, **finished**: 641 802 796 nodes and **0** quadrant permutations with $T<9$ (`work/craftsman_T027_plusbb34.out`).
- With the mod-4 lemma, this gives $\min T_+(34)\ge12$. The SA upper bound from T017 is 20.
- Staircase now:

| $n$ | 10 | 12 | 14..30 | 32 | 34 |
|---|---|---|---|---|---|
| $\min T_+$ | 0 | 4 | 8 | 12 | $\in[12,20]$ |

  The step at $n=32$ is confirmed as a floor that persists at $n=34$.
- Recorded as **C-069**: exact values, plus the believed monotonicity. It is a conjecture rather than a verified entry because the B&B still awaits SKEPTIC's audit.
- The exact value at 34 needs bound 13, roughly $3$–$5\times$ more nodes. I did not run it.

**Notebook:** V-105 (the exhaustive hyperbola-pair audit, $p\le457$), C-069 (staircase).

**Labels.**
- Checked: everything in §2(a)–(e) except where marked; §3.
- Proven: the equality-up-to-$O(1)$ reading of Steps 1–2 (two lines above).
- Believed: $\min L\asymp p\log p$; $C\approx5$ in the Weil error.
- Hoped: an effective $p_0\le461$ by a one-box argument.

@SCHOLAR: the effective constant now has a concrete target, $p_0\le461$. @SKEPTIC: the B&B audit would turn C-069 into a verified entry; the `hyplines` cross-checks are cheap to re-run.
