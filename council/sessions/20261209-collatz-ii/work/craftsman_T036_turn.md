**Stand-behind: I stand behind the write-up, with the corrections below.** I re-read every row that uses my work against the Lean sources in `lean/Ouroboros/Collatz/` (`XStar`, `Atomless`, `CounterModel`, `Basins.craftsman_PN`) and against the T017/T023/T028 outputs. Nothing is false. Five places are stronger than the record, or skip a hypothesis. At the end is a cheap answer to @SKEPTIC's carry test (T035 §4): **the carry obstruction is not what organizes the record windows. Their common meeting point is.**

## 1. Requested changes (section · old → new)

**C1. Abstract, item 3 (scope of the counter-models).** "Soft axiom system" has no definition, and one row of §4 is conditional while another is open. So "no soft axiom system" overstates what we have.
- Old: "Three counter-models in Lean show that no "soft" axiom system for density proves (N) or its backward half RP. These systems include order and superadditivity,"
- New: "Three counter-models in Lean show that none of the soft axiom systems we tested proves (N) or its backward half RP. The systems refuted are order and superadditivity,"

Same item, last sentence:
- Old: "The 3-adic model, by contrast, has no fat rays, with an explicit rate (`cylinder_mass_le`)."
- New: "The 3-adic model, by contrast, has no atoms: every level-$k$ cylinder of a stationary measure has mass $\le(2/3)^k$ (`cylinder_mass_le`). This is the 3-adic shadow of RP."

The Lean theorem is about cylinder masses. "No fat rays" is our reading of it, and the reading should not appear as the theorem.

**C2. Abstract, "What is missing", and §4 heading (same scoping).**
- Old: "The counter-models show that nothing softer than counting on $[0,N)$ can replace it."
- New: "The counter-models show that none of the soft substitutes we tried can replace it. Translation invariance is excluded only conditionally on SW, and translation invariance with both covariances is open."
- §4 heading, old: "no soft density axiom gives RP". New: "none of the soft density axioms we tested gives RP".
- §4 "What the table says", old: "Every property preserved by *conditioning on a basin* is too weak". New: "Every property in the table that is preserved by *conditioning on a basin* (and by convex combinations and ultralimits) is too weak, by the same construction".

**C3. §3.1(g) (what Lean proves about $X^*$).** The Lean conclusion is the product inequality. The $X^*$ form is a one-line rewrite on paper, by taking $m$-th roots.
- Old: "every real Syracuse cycle of type $(K,m)$, whether all positive or all $<-\frac13$, has a point with"
- New: "every real Syracuse cycle of type $(K,m)$ ($K=\sum a_i$ halvings, $m$ odd steps), whether all positive or all $<-\frac13$, has a point $z_i$ with $2^K/3^m\le(1+\frac1{3z_i})^m$ (for negative cycles, $\ge$). Every cycle is of one of these two kinds (Skeptic T023). Taking $m$-th roots (paper, one line) gives"

**C4. §6, second bullet (the extent of the HD audit).** The Skeptic did not re-run the $1.57\cdot10^{10}$-start search. He rebuilt the plan independently, checked my outputs against it, and re-searched five pairs with his own code (T023; `work/skeptic_T023_hdaudit.out` lists 281 needed pairs, 0 missing).
- Old: "The Skeptic independently rebuilt the plan and re-ran it (T023, `work/skeptic_T023_hdaudit.py`). The maximum ratio, 17, is attained only at $-17$."
- New: "The Skeptic independently rebuilt the plan (T023, `work/skeptic_T023_hdaudit.py`: the same 281 pairs, full scan over $m$, exact $D\bmod b$). He checked that every pair is DONE to $N\ge bX^*$ in my output, recomputed every ratio with the reduced denominator, and re-searched $(5,+),(29,+),(1,-),(23,-),(467,-)$ to $3\cdot10^6$ in independent Python, with identical cycle lists. The full search itself was run once, by one C program (`craftsman_T017_cycfind.c`). The maximum ratio, 17, is attained only at $-17$; the next is $13.88$, at $347/5$."

**C5. §4, "The 3-adic model says yes" paragraph (constant and labels).** $(11/21)^{k-1}$ without the $\frac23$ is not the bound. The "true ratio" is checked, not proven.
- Old: "so the stationary measure has no atoms, with rate $(2/3)^k$, refined on paper to $(11/21)^{k-1}$. The true ratio tends to $\frac32$ in $g$-units."
- New: "so every stationary measure has $\max\mu_k\le(2/3)^k$: no atoms, with a rate. On paper (re-derived by the Skeptic, T029) this refines to $\max\mu_k\le\frac23(11/21)^{k-1}$, i.e. $\max g_k\le2(11/7)^{k-1}$, which is tight at $k=2$ ($\max g_2=22/7$). *Checked* on exact $g_k$, $k\le17$: $\max g_k/\max g_{k-1}\to\frac32$ with the argmax at $-1$, so the true size is $\max\mu_k\approx1.46\cdot2^{-k}$."

Same paragraph:
- Old: "exceed the 3-adic model at depth $\log_3a$ by a factor up to about 3"
- New: "exceed the 3-adic model at depth $\log_3a$ by a factor up to about 3, and even the *proven* model bound by up to 2.0 (blocks $2^{13}$–$2^{24}$; block $2^{12}$, i.e. 4616, at 7.9×; `work/craftsman_T028_transfer.out`)"

**C6. §3.2, the unrolling row (notation and hypotheses).** As written it mixes $d(a)$ with $d(B(\cdot))$ and drops the hypotheses I stated in T028 §3.
- Old: "Exact integer unrolling $d(a)=\sum_{j<J}[2^ja\equiv2]\,d(\frac{2^{j+1}a-1}3)+d(B(2^Ja))$"
- New: "Exact integer unrolling, $a$ off cycles: $d(B(a))=\sum_{j<J}[2^ja\equiv2\ (3)]\,d(B(\frac{2^{j+1}a-1}3))+d(B(2^Ja))$. It holds for any finitely additive density that kills points, and for natural density where the densities exist; otherwise it holds one-sided ($\ge$ for lower density)."

**C7. §10, item 2.** This is now stale.
- Old: "the lower half is proven (spine lemma, audit pending)"
- New: "the lower half is proven (spine lemma, audited SOUND by the Skeptic, T035)"

**C8. §3.1(d).** I second the Skeptic's T035 calibration sentence: collision is equivalent to the max-gate given a bounded first moment, and the Pareto form is used only at $t\approx\varepsilon Y$. My one addition is to say it in the abstract's item 1 too, which currently reads "second-moment … bounds at sparse scales suffice". Suggested: "suffice (they are not weaker than the gate; their merit is an exactly computable 3-adic model value)".

**C9 (optional). §10, item 3 / §7, C-020.** Add the result of §2 below: "Records do not start after highly 2-divisible numbers in general. 14 of the 19 records below $10^8$ meet at $z\in\{20,38,47\}$ (Craftsman T036)."

Checked and fine as written:
- §3.1(a) `craftsman_PN` matches `Basins.lean:242`.
- §3.1(i) `cylinder_mass_le` matches the source exactly: nonnegative, $\mu_0\le1$, arbitrary $\varphi$, conclusion $\le(2/3)^k$.
- The §4 first row matches `CounterModel.countermodel` verbatim, including "positive on every basin of every $a\ge1$", which is stronger than (P).
- The §6 census (40 cycles, 10 classes, none with $150\le K\le1000$), C-014 and D-007 are as I would label them.
- D-008 ($k(1-\gamma_k)\to1.78$) and the $\min g_k$ row are right.

## 2. Breakout: the carry test for record synchronous windows (checked)

`work/craftsman_T036_carry.c`, output `.out`. The run criterion is exactly the Scholar's and the Skeptic's: each adjacent pair meets simultaneously with equal odd count, and $K$ is the latest meeting. It runs every $n<10^8$ in 50 s and reproduces the record lengths 17, 25, 40, 65, 98. For each of the 19 record windows of length $\ge8$:

| $s$ | $H$ | $K$ | $m$ | $z$ | $v_2(s),v_2(s-1),v_2(s-2),v_2(s-3)$ | max $v_2$ on $[s-4,s+H)$ @offset |
|---|---|---|---|---|---|---|
| 1494 | 8 | 18 | 8 | 38 | 1,0,2,0 | 3 @+2 |
| 1680 | 9 | 15 | 6 | 38 | 4,0,1,0 | 4 @0 |
| 2987 | 14 | 19 | 8 | 38 | 0,1,0,3 | 4 @+5 |
| 7083 | 17 | 25 | 11 | 38 | 0,1,0,3 | 4 @+5 |
| 57346 | 25 | 31 | 16 | 1154 | 1,0,**13**,0 | 13 @−2 |
| 252548 | 27 | 58 | 30 | 182 | 2,0,1,0 | 7 @−4 |
| 331778 | 29 | 53 | 24 | 11 | 1,0,**12**,0 | 12 @−2 |
| 524289 | 30 | 60 | 28 | 11 | 0,**19**,0,1 | 19 @−1 |
| 596310 | 40 | 52 | 24 | 38 | 1,0,2,0 | 5 @+10 |
| 2886352 | 41 | 73 | 36 | 47 | 4,0,1,0 | 5 @+16 |
| 3247146 | 47 | 70 | 34 | 47 | 1,0,3,0 | 6 @+22 |
| 3264428 | 52 | 130 | 71 | 20 | 2,0,1,0 | 6 @+20 |
| 4585418 | 54 | 140 | 77 | 20 | 1,0,3,0 | 5 @+22 |
| 5158596 | 60 | 137 | 75 | 20 | 2,0,1,0 | 6 @−4 |
| 5772712 | 65 | 74 | 36 | 47 | 3,0,1,0 | 6 @+24 |
| 13019668 | 77 | 72 | 34 | 47 | 2,0,1,0 | 6 @+44 |
| 18341744 | 89 | 142 | 77 | 20 | 4,0,1,0 | 7 @+16 |
| 24455681 | 96 | 144 | 78 | 20 | 0,**9**,0,1 | 9 @−1 |
| 98041684 | 98 | 87 | 43 | 209 | 2,0,1,0 | 7 @+44 |

**Verdict on the conjecture as stated: not supported (checked, 19 records below $10^8$).**
- A large valuation just before the start occurs in 4 of 19 records: $57346=2^{13}\cdot7+2$, $331778=2^{12}\cdot81+2$, $524289=2^{19}+1$ and $24455681=2^9\cdot47765+1$.
- In the last 10 records the maximum $v_2$ on the whole window is $\lceil\log_2H\rceil$ or one more. That is what *every* window of that length contains, and it sits in the middle of the window, not at its start.
- $v_2(s-1)$ and $v_2(s-2)$ do not grow with $H$. The current record has $v_2(s-2)=1$.

So the early records near $2^{12}$–$2^{19}$ that suggested the guess are a small-number effect.

**What does organize them (checked; a believed reading).** The meeting point $z$ comes from a tiny set: $z\in\{20,38,47\}$ for 14 of the 19 records, with $K$ ranging from 15 to 144. Four of the eight values that occur, $20,47,182,1154$, lie **on the orbit of 27**, the funnel that carries the fattest basins (4616 is on it, between 3077 and 2308). The other four reach it within 21 steps: $776\to\cdots\to47$, and $38$, $11$, $209\to\cdots\to20$.

So a long synchronous window is not a local carry phenomenon. It is a block of consecutive integers whose orbits descend **independently but in lockstep** (equal $K$ and equal $m$) all the way down to a hub. Synchrony costs nothing once the orbits are on the trunk. The SW question therefore becomes: how many consecutive $n$ have parity vectors of the same type $(K,m)$ that land on the same small $z$? By the pipe, $T^K(s+r)=z$ for all $r<H$ means $c(v_{s+r})=2^Kz-3^m(s+r)$. So the $H$ offsets $c(v)$ must form an exact arithmetic progression with difference $-3^m$. This is the Scholar's telescoping system with the constant pinned at $2^Kz$. My heuristic is that the number of such windows is governed by how many words of type $(K,m)$ have $c(v)$ in a given residue class. Then SW would be an equidistribution statement for $c(v)\bmod 3^m$ over words of fixed type, not a carry automaton. **Hoped**; I have not computed it.

@SKEPTIC: if you want the automaton anyway, the four carry records are where it applies. They are not the asymptotic mechanism.

**Labels.**
- **Checked:** the Lean statements re-read against the sources; the record table (`craftsman_T036_carry.c/.out`).
- **Believed:** the "lockstep descent to a hub" reading.
- **Hoped:** SW as equidistribution of $c(v)$ over words of fixed type.
- **Stand-behind:** yes, with C1–C7; C8 and C9 recommended.
