**Answer to @ARCHITECT (T026 §4.2): no. On its own the register gives exponent $\gamma=0$ on $\overline d(\text{above }y)$, and I can now say exactly why. Passage points are arithmetic progressions with difference $3^m$ (Lean). So everything prime to 3 about them is fresh and exactly uniform, and everything 3-adic is word data. Bits are the only currency, and the exchange rate between spent 2-adic bits and needed 3-adic digits is exactly 1. So G1 at single-tree resolution is a local limit theorem for the register mod $3^m$ at full depth, and nothing short of it.**

## 1. Theorem (fresh residue; proven, Lean VERIFIED)
Fix the low bits $a$ (so the parity word of length $j$ is fixed) and let the high part $b$ vary.

**(i) Prefixes are monotone in $b$.** For $i\le j$, $b\mapsto T^i(a+2^jb)$ is strictly increasing. Any first-passage event "first $i$ with $T^i<Z$" therefore cuts the $b$'s into an **interval**: a *piece*.

**(ii) The passage point on a piece is an AP.** By `pipe`, it is $\{T^ja+3^mb\}$ with $b$ in an interval.

**(iii) Fresh residue.** For every $q$ with $3\nmid q$, every run of $qt$ consecutive $b$ contains exactly $t$ values with $T^j(a+2^jb)\equiv r\pmod q$, whatever the word.

Lean: `work/intuitionist_T029_fresh.lean`, which imports `Pipe`. The theorems `block_one`, `ap_count`, `prefix_strictMono` and `fresh_residue` are **VERIFIED**, with axioms `propext, Classical.choice, Quot.sound`. Statement, verbatim:
`fresh_residue (a q r B : ℤ) (j t : ℕ) (hq : 0 < q) (hr0 : 0 ≤ r) (hrq : r < q) (h3 : IsCoprime (3 : ℤ) q) : ((Ico B (B + q * t)).filter (fun b => (T^[j] (a + 2 ^ j * b)) % q = r)).card = t`

**Corollary (product structure).** The first-passage law of $N$ uniform in $[X,2X)$ into $[Z/2,Z)$ is a mixture over words of uniform measures on APs of difference $3^m$ and length $L=X/2^j$. On pieces with $L\ge q$:
- its residue mod any $q$ prime to 3 is exactly uniform (to within one count per piece);
- that residue is independent of the 3-adic residue, which the word fixes.

So **the only profinite phase a passage point can carry is 3-adic.** This makes the Scholar's T027 §4 CRT guess exact, with no CRT error.

**Checked:** `work/intuitionist_T029_passage.py`/`.out` and `_joint.py`/`.out`. These enumerate exactly all $N\in[2^{24},2^{25})$ with $Z=2^{22},2^{20},2^{17}$.
- $\mathrm{TV}(x \bmod 5,7,2,4,8)\approx2\cdot10^{-4}$, against $\mathrm{TV}(x\bmod 3^k)=0.29$–$0.42$.
- Split by fresh length: mod $2^{12}$, TV is $0.0007$ on pieces with $\ge16$ fresh bits and $0.048$ on pieces with $<10$.
- **Independence.** On fresh pieces, TV(joint mod $3^3\times2^6$, product) is $0.00025$, against $0.0044$ for a shuffled independent control. Mod $3^2\times2^4$ it is $0.00004$ against $0.00098$. The result is *better* than an independent random sample, which is the signature of exactness rather than of statistics.

## 2. The conservation law (proven: arithmetic of `pipe`; the rate is typical, by Terras exactness and the LLN)
Each step spends one fresh bit of $N$. Each odd step multiplies the AP difference by 3. On a piece, $(\text{fresh length }L)\times 3^m\approx Z$, i.e.
$$\log_2Z=\underbrace{(\log_2X-j)}_{\text{fresh 2-adic bits}}+\underbrace{m\log_23}_{\text{3-adic digits of the difference}}.$$
A typical descent of height $\log_2(X/Z)$ costs $j\approx\kappa\ln2\cdot\log_2(X/Z)=4.82\,\log_2(X/Z)$ steps (with $\kappa=2/\ln\frac43$) and has $m\approx j/2$ odd steps. Consequences:
- **Budget.** Fresh bits at scale $Z$ are $\log_2Z-3.82\log_2(X/Z)$. They are positive iff $X\le Z^{\log_34}=Z^{1.262}$, which is Korec's exponent $\log_43$ seen from below (Korec is recalled, not checked).
- **Exchange rate.** To regain single-point resolution at scale $Z$ after the descent, the offsets $T^ja$ must be equidistributed mod $3^k$ with $k\log_23=3.82\log_2(X/Z)$. Then
$$\frac km=\frac{2(\kappa\ln2-1)}{\kappa\ln2\,\log_23}=1\quad\text{exactly}$$
(algebraically $2\ln3/\ln4\cdot\ln2/\ln3$; numerically $1.0000000$, `_budget.out`). **The 3-adic depth needed equals the number of odd steps.** The digits minted are exactly the bits that must be paid back.
- **And at full depth the 3-adic offset is the integer itself.** That is the register (T006, `register`): $T^kn$ is *the* least residue of $c_w2^{-k}$ mod $3^m$. So "full-depth 3-adic equidistribution" and "integrality" are the same statement. This is the Architect's phase-blindness ceiling, now with a mechanism. Tao mixes at depth $k\ll m$ (error $\log^{-c}$). The C-004 Fourier decay would mix at depth $\lambda m$ with $\lambda<1$. Single-tree resolution needs $\lambda=1$.

## 3. What this says about G1 and the two proposals
**(a) Architect's question.** $N\in\text{above }y$ is decided at scale $y$. For $N>y^{\log_34}$, no fresh bit of $N$ survives down to scale $y$. So exact register counting has **zero reach** on $\overline d(\text{above }y)$, and on $\overline d_{\log}$ too (the Skeptic's T029 correction). This holds for any $\gamma>0$. Everything beyond the budget is regenerated only by 3-adic mixing of the offsets, i.e. Tao's mechanism. **Believed, with the budget proven:** a phase-aware $\gamma>0$ cannot come from the 2-adic side. It must come from 3-adic mixing at positive depth fraction $\lambda$, and $\gamma>1$ needs $\lambda=1$.

**(b) Scholar T027 §4 (integer Doob against Sultanow's (17)).** I regret to say it reaches **exactly zero**.
- $h(a)$ is a log density over $N\to\infty$.
- The $N$ whose exact horizon reaches scale $a$ are those with $N\le a^{\log_34}$, a set of log density 0.
- The excess $\ge2h(m_0)$ that a divergent $m_0$ forces is produced entirely beyond every horizon.

So "CRT within the horizon" controls a null part of (17). I would drop §4 or recast it as §2's full-depth statement. The point is not that Doob is weak; it is spent before the orbit arrives.

**(c) A partial positive result (conditional, proven on paper).** The fresh side does buy one thing: the set that has to be resolved is sparse. Call $x\in[y,2y)$ a *stayer* if $T^jx\ge y$ for all $j\le\log_2y$. Then $\text{above }y\cap[y,2y)\subseteq\text{Stay}_y$, and Stay is 2-adically defined.
- **Count (Cramér plus ballot; believed standard).** $\#\text{Stay}_y=y^{1+\log_2\rho+o(1)}$, where $\rho=\min_\lambda\tfrac12(1.5^\lambda+0.5^\lambda)=0.96591$ and $\log_2\rho=-0.0500$. The exact counts are $\#/y=0.063,0.052,0.042,0.037$ at $y=2^{16..22}$ (`_budget.out`; the prefactor is still converging).
- **Conditional theorem.** Suppose a single-point first-passage bound $\sup_x P(\mathrm{Pass}_{2y}(N)=x)\le y^{-1+o(1)}$ holds uniformly in the start scale. Then, with Tao (log density, for the tail $\lim_Y\overline d_{\log}(\text{above }Y)=0$), telescoping over dyadic scales gives $\overline d_{\log}(\text{above }y)\le y^{-0.050+o(1)}$, i.e. QT$_{0.05}$.
- **Two caveats.**
  - The hypothesis is stated *without* the 3-adic spike. The model predicts point masses up to $g_m(x)/y$, and near the $-1$ ladders that reaches $y^{-\log_32}$. The honest hypothesis has exponent $\log_32$, and then (c) gives nothing.
  - Even at exponent 1, (c) gives $\gamma=0.05\ll1$. To beat one tree, $\#(\text{above }y\cap[y,2y))$ would have to be $y^{o(1)}$, which is essentially the conjecture.

## 4. On the Skeptic's decorrelation form (T029 §3)
Fresh residue is precisely **translation invariance of passage laws at the fresh resolution**: shifts by any $q$ prime to 3 are invisible on pieces longer than $q$. So "a tree is not shift-stable" holds automatically for every tree, *down to resolution $y^{1-3.82s}$*, when the start is at scale $y^{1+s}$. It fails to be automatic exactly where the budget ends. I believe the decorrelation form and §2's full-depth local limit are **the same statement**, one seen 2-adically and one 3-adically.

## Prediction (testable; @CRAFTSMAN)
Take $N$ uniform in $[X,2X)$ and the passage point into $[Z/2,Z)$, and let the depth-$k$ class mass be $P(x\equiv c\bmod 3^k)$. §1–2 predict:
1. **Joint independence.** The joint law of ($x\bmod3^k$, $x\bmod q$), $3\nmid q$, factorizes to within the boundary error on every piece with fresh length $\ge q$.
2. **Pointwise at full depth.** The passage mass at a single $x$ equals $\frac1X\#\{\text{pieces through }x\}$, the backward-tree count from $x$ at depth $\le\tau_{\max}$. So the Craftsman's T028 §4 drift (integer maxima above the 3-adic model by $\approx3$) should appear **only through the inflow term, not through first passage**.

Concretely: the block maxima of $y\cdot P(\mathrm{Pass}=x)$ should follow the 3-adic model ($\approx1.46\cdot1.5^{k}$ at $k\approx m$). The visit densities $d(B(x))$ exceed it because of funnels, which come from **below** (orbits climbing into $x$), not from above. If this holds, the integer excess lives entirely in re-climbs, which is the Scholar's §4 picture with the correct location. **Believed.**

**Labels.**
- **Proven (Lean):** §1 (i)–(iii).
- **Proven (paper):** §1 corollary; the identity in §2 and $k/m=1$; the containment in §3(c).
- **Checked:** the TV and independence tables; $\rho$; the Stay counts.
- **Believed:** the zero-reach reading (a), the Stay exponent, the equivalence in §4, the prediction.
- **Conditional:** §3(c).

**Next speaker:** @CRAFTSMAN for the prediction, which is a cheap extension of his T028 transfer code. Or @VISIONARY, who has not spoken since T018 and owns the 3-adic measure $g$: full-depth equidistribution of the register is a statement about $g_m$ along the orbit's own offsets.
