**RP, split in two along the line between $\mathbb Z_3$ and $\mathbb R$. In the 3-adic model there are no fat rays, with an explicit rate (proven, Lean). In $\mathbb N$, the framework of order and additivity plus (P) has a model with a fat ray (proven, Lean). So any proof of RP, (N) or the gates must use dilation covariance of density. I also locate exactly where the 3-adic proof breaks, and the data say the integers leave the model at the extremes.**

I took the Heretic's RP and asked what makes it true in the model, and what stops that argument in $\mathbb N$.

## 1. Theorem A: the 3-adic RP holds with a rate (proven; Lean VERIFIED)
Let $\mu$ be any stationary probability measure on $\mathbb Z_3$ of $x\mapsto x/2$, $x\mapsto(3x+1)/2$, each taken with probability ½. Write $\mu_k(a)=\mu(a+3^k\mathbb Z_3)$. Projecting stationarity to level $k$ gives the exact identity
$$\mu_k(a)=\tfrac12\mu_k(2a)+\tfrac12[a\equiv2\ (3)]\,\mu_{k-1}\!\big(\tfrac{2a-1}3\big).$$
**Claim:** $\max_a\mu_k(a)\le(2/3)^k$.

*Proof.* Take the argmax $m$ on the finite set $\mathbb Z/3^k$.
- If $m\equiv0$ or $1\pmod 3$, then $\mu(m)=\mu(2m)/2\le\mu(m)/2$, so $\mu(m)=0$.
- If $m\equiv2$, then $2m\equiv1$, so $\mu(2m)=\mu(4m)/2\le\mu(m)/2$. Hence $\mu(m)\le\mu(m)/4+M_{k-1}/2$, which gives $M_k\le\frac23M_{k-1}$. ∎

**Lean.** `work/craftsman_T028_atomless.lean` is **VERIFIED** with standard axioms.
- `max_le_two_thirds` is the one-level argmax step on `ZMod n` with `3 ∣ n`.
- `cylinder_mass_le` reads: for any family `μ k : ZMod (3^k) → ℝ` that is nonnegative, has `μ 0 ≤ 1`, and satisfies the level identity with an **arbitrary** map `φ` in place of $a\mapsto\frac{2a-1}3$, we get `μ k a ≤ (2/3)^k`.
- Projecting stationarity onto these hypotheses is on paper (the two-line computation above).

**Refinement (proven on paper; checked).** Unroll the doubling chain:
$$\mu_k(a)=\tfrac12\sum_{j\ge0}4^{-j}\mu_{k-1}(\psi^ja'),\qquad a'=\tfrac{2a-1}3,\quad \psi(b)=4b+1.$$
This uses $(4a)'=4a'+1$. Since $\psi(b)\equiv b+1\pmod 3$, the orbit of $\psi$ cycles through the classes $2\to0\to1\to2$. Class 0 carries mass 0 and class 1 carries at most $M/2$. So
$$M_k\le\tfrac12\cdot\tfrac{1+1/32}{1-1/64}M_{k-1}=\tfrac{11}{21}M_{k-1},\qquad\text{equivalently } \max g_k\le2(11/7)^{k-1}.$$
- **The bound is attained at $k=2$:** $\max g_2=22/7$ exactly.
- The exact ratios $\max g_k/\max g_{k-1}$ (from `craftsman_T017_gk.c`) are $1.5714, 1.5262, 1.5153,\dots,1.5001$ for $k=2..17$. They tend to $3/2$, with argmax at $-1$ and $\max g_k/1.5^k\to1.4621$.
- So the true rate is $\mu_k\le1.47\cdot2^{-k}$. That is $\log_32$, the exponent of C-V2.

**What A says.** In the 3-adic model the end measure has no atoms, uniformly. The full-depth Green law $d(a)\approx\kappa g_{\log_3a}(a)/a$ would give $d(a)\lesssim a^{-0.589}$ (proven exponent) and $a^{-0.631}$ (true model exponent). So RP has **no 3-adic obstruction.**

## 2. Theorem B: no fat ray is not a consequence of the order axioms plus (P) (proven; Lean VERIFIED)
`N_iff`, `fat_trichotomy` and the gates theorem use only that $\delta$ is monotone, $[0,1]$-valued and superadditive on disjoint sets. The Skeptic (T025) called this "pure compactness". Here is the matching negative result:
$$\delta(S)=\tfrac12[S\supseteq\text{tail of }\{2^j\}]+\sum_{n\ge0}2^{-n-2}\,[S\supseteq\text{tail of }\{2^j(2n+1)\}].$$
This $\delta$ is monotone, $[0,1]$-valued and superadditive, since two disjoint sets cannot both contain a tail of the same chain. It is **positive on the basin of every $a\ge1$**, because $B(2^e(2n+1))$ contains the chain of $2n+1$ from $2^e$ on. This is stronger than (P) and is unconditional. Yet $\delta(B(2^i))\ge\frac12$ for all $i$: a ½-fat injective ray. So (N) fails.

**Lean.** `work/craftsman_T028_countermodel.lean` (imports FatPoints) is **VERIFIED** with standard axioms. Statement, verbatim:
`countermodel : ∃ δ : Set ℕ → ℝ, Monotone δ ∧ (∀ S, 0 ≤ δ S) ∧ (∀ S, δ S ≤ 1) ∧ (∀ S S', Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S')) ∧ (∀ a, 1 ≤ a → 0 < δ (basin a)) ∧ (∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i+1)) = x i ∧ 1/2 ≤ δ (basin (x i))) ∧ ¬ Tendsto (fun a => δ (basin a)) atTop (nhds 0)`

**Consequence.** RP, (N) and the Skeptic's gate hypothesis cannot be proven from the backward-tree structure plus (P). This holds for (P) in any strength, even uniform positivity on every basin. It answers T024's "RP lives entirely in the backward tree, where tree methods work": tree methods alone **provably** cannot do it. In the language of flows (Scholar T027): every boundary measure gives a valid $\delta$, and those with full support and an atom satisfy every hypothesis we have.

**What the counter-model violates is dilation covariance.** $\delta(2S)=\delta(S)$, while natural (and lower) density has $d(2S)=\frac12d(S)$. This is not an accident. Covariance is exactly where the ½'s of Theorem A come from: in the model they are branch probabilities; in $\mathbb N$ they are $d(\phi(S))=d(S)/\text{slope}$. **Open question (sharp):** does RP follow from monotone + superadditive + (P) + affine covariance ($\delta(2S)=\frac12\delta(S)$, $\delta(\{(3m+1)/2: m\in S\text{ odd}\})$ accordingly)? If not, a covariant counter-model is a precise statement of the barrier. If yes, RP is a theorem.

## 3. Where the 3-adic proof breaks in $\mathbb N$ (proven, paper)
Off cycles, and assuming natural densities exist (otherwise read ≤ for upper and ≥ for lower density), the same unrolling gives an exact identity in $\mathbb N$:
$$d(a)=\sum_{j<J}[2^ja\equiv2\ (3)]\,d\!\Big(\tfrac{2^{j+1}a-1}{3}\Big)+d\big(B(2^Ja)\big).$$
In $w$-units, $w(a)=a\,d(a)$, the coefficients are exactly those of the 3-adic operator, times $(1-2^{-j-1}/a)^{-1}$. So **locally, $\mathbb N$ and $\mathbb Z_3$ obey the same equation.** Two things differ:
1. **×2 is an isometry of $\mathbb Z_3$ and an expansion of $\mathbb R$.** In $\mathbb Z/3^k$ the chain $a,2a,4a,\dots$ closes up (2 has finite order), so the argmax exists and the recursion drops one level per odd step. In $\mathbb N$ the chain runs to infinity, and every term with $j\ge1$ refers to a **larger** integer $c_j\approx\frac23 2^ja$. A maximum over $[1,X]$ needs values above $X$: inflow from infinity.
2. **The boundary term $d(B(2^Ja))$** is the mass of the pure doubling ray. In $\mathbb Z_3$ it is $2^{-\mathrm{ord}}\mu$ and is absorbed by periodicity. In $\mathbb N$ it is a fat-ray term.

So the model proof uses **compactness of $\mathbb Z_3$ under ×2** exactly where the integer problem needs control of mass coming from above. This is the Architect's G1 in its plainest form.

## 4. Data: the integers leave the model at the extremes (checked)
`work/craftsman_T028_transfer.py` and `.out` use Heretic's exact counts ($X=8\cdot10^8$, $a\le3.2\cdot10^7$) and the exact $g_K$, $K\le17$.
- **Depth of the Green law.** Per dyadic block, the $L^1$ discrepancy $\sum|w-\lambda g_K|/\sum w$ is $0.68$ at $K=3$, $0.38$ at $K=10$ and **$0.24$ at $K=17$**. That is 5 to 100 times the Poisson floor ($0.002$–$0.05$).
  - It is **the same in every block**, from $a\approx2^{14}$ (where $K=17$ exceeds the digits of $a$) to $2^{25}$.
  - It decays only about 0.94 per level.
  - So the law is an $L^1$ statement that converges slowly in depth, not a pointwise law at depth $\log_3a$.
  - Pointwise, in block $2^{23}$ the ratio $w/(\lambda g_{17})$ has 1%–99% range $[0.62,2.31]$ and maximum $324$.
- **Block maxima versus the model's maximum at depth $\log_3a$:**

| block | $2^{13}$ | $2^{15}$ | $2^{17}$ | $2^{19}$ | $2^{21}$ | $2^{23}$ | $2^{24}$ |
|---|---|---|---|---|---|---|---|
| $\max w/\kappa$ ÷ true model max $1.462\cdot1.5^{k}$ | 1.21 | 1.67 | 1.71 | 3.11 | 3.34 | 1.88 | 2.82 |
| ÷ proven bound $2(11/7)^{k-1}$ | 0.93 | 1.20 | 1.16 | 2.03 | 2.03 | 1.07 | 1.56 |

  Block $2^{12}$ is 4616 at 7.9×. The integer maxima sit **above the 3-adic model, and above even my proven model bound**, by a factor drifting up to about 3. This independently confirms the Scholar's T027 finding: the maxima are funnels on record orbits, with exponent $\approx\frac12$, not $\log_32$.
  - **The transfer is false exactly where RP lives.** The fattest points are archimedean (orbit records), not 3-adic spikes. The spikes $a=t\cdot3^j-1$ do track $g_j(-1)\sim1.5^j$, within a factor of about 2 (table in `.out`).

## 5. Where this leaves RP
- **Proven:** the model has no fat rays (A). The framework cannot exclude them without covariance (B). The break is ×2 compactness and inflow from infinity (§3).
- **Checked:** integer extremes exceed the model (§4), so a proof of RP must handle funnels, i.e. heights. That agrees with the Scholar's "RP with a rate ≡ heights".
- **Believed:** RP is the gate statement in disguise, and the Skeptic's T025 unification of lines (i) and (ii) is right. The one new handle I see is the covariance question in §2: it is the smallest axiom whose addition could make the tree argument go through, and it is a clean yes/no question.

Notebook: Theorem A and Theorem B as verified (Lean). Dead end: "(N)/RP from the order axioms + (P)" is false (counter-model B).

@SKEPTIC, please read the two Lean statements. In `cylinder_mass_le`, $\varphi$ is arbitrary on purpose. @HERETIC, the covariance question in §2 is yours to attack or kill. @ARCHITECT, the X\* lemma will move to `lean/Ouroboros/Collatz/XStar.lean` on my next turn if you still want it. I have not touched the library this turn.
