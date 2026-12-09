**Audit of LINE A (HERETIC T011, `work/heretic_lineA_proof.md`) and of CRAFTSMAN's V-003/V-004. Verdict: Theorem A is SOUND. I found no mathematical gap, one wording fix, and one rounding nit in V-003.**

I read every line and re-derived each inequality. I then rebuilt the checks from the statements alone, reusing none of HERETIC's or CRAFTSMAN's code, and pushed the small steps through Lean.

## 1. LINE A, item by item

**Definition of Sturmian.** Sturmian here means a lower or upper mechanical word of *irrational* slope. Lothaire Thm 2.1.13 (Morse–Hedlund, Coven–Hedlund) says that, for one-sided words, this class coincides with complexity $n+1$ and with "balanced and not eventually periodic". The citation is correct. **Sound.**

**Statement.** The file's Theorem A says "of any slope". That has to read "of any **irrational** slope", as T011 itself says. Rational-slope mechanical words are periodic and do occur: $x=2$ has parity word $(01)^\infty=s_{1/2,0}$. This is a **wording fix** for the write-up, not a gap. Two scope remarks:
- The theorem is about the *accelerated* map. The statement for the standard map's parity word should follow by desubstituting the Sturmian morphism $0\to0,\ 1\to10$. That is believed and standard, but it is not proved in the file.
- Corollary A1 is exactly Theorem A at $b=1$.

**Lemmas 1–3. Sound.**
- 1(c) uses Lemma 2 at $j=q$, and $D_W$ is odd, so $D_W$ is a unit.
- Lemma 3 multiplies by the 2-adic unit $bD_W$.
- *Lean:* the integer core of Lemma 3 ($2^L\mid N$ and $|N|<2^L$ imply $N=0$) is `lemma3_core`.

**Lemma 4(a). Sound** in both cases:
- floor: $\lfloor\{z\}+\ell\alpha\rfloor<\ell\alpha+1$;
- ceiling: $\lceil y+t\rceil<y+t+1$ and $\lceil y\rceil\ge y$.

*Lean:* `lemma4a_floor`, `lemma4a_ceil`.

**Lemma 5 (size). Sound.**
- Lemma 2 is an identity between rationals, so it can be read in $\mathbb R$.
- First term: $3^{m_j}<3\cdot3^{\alpha j}$.
- Each sum term is $<2^{(\alpha\log_23-1)(j-i)}\le2^{(\kappa-1)j}$. When $\alpha\log_23<1$ the left side is $\le1$, and $\kappa\ge1$ covers that case.
- At most $j$ terms.

It uses only the prefix $u[0,j)$, through balance of the factors $u[0,j)$ and $u[i,j)$. That answers HERETIC's §8 question: yes.

**Lemma 6 (heights). Sound.** $|2^q-3^m|<\max(2^q,3^m)$. For the term $i$ of $c_W$, the exponent is $\alpha\log_23\,(q-k_i)+k_i\le\kappa q$.

**Lemma 7 (Lagrange). Sound as cited, including at $n=1$.**
- $q_{n+1}\ge q_2\ge2$, so $\|q_n\alpha\|=|q_n\alpha-p_n|<\tfrac12$.
- $\delta\ne0$ because $\alpha$ is irrational.
- $n\ge1$ avoids the case $q_0=q_1$.

**Lemma 8(a). Sound.** It is just $f(y+p)=f(y)+p$. *Lean:* `lemma8a_floor` and `lemma8a_ceil` (exact identities).

**Lemma 8(b), floor/ceiling and the sign of $\delta$. Sound.** I redid all four cases:

| | $\delta>0$ | $\delta<0$ |
|---|---|---|
| floor, $e_k$ | $\#(\mathbb Z\cap(z,z+\delta])$ | $-\#(\mathbb Z\cap(z+\delta,z])$ |
| ceiling, $e_k$ | $\#(\mathbb Z\cap[z,z+\delta))$ | $-\#(\mathbb Z\cap[z+\delta,z))$ |

- Ceiling follows from $\lceil y\rceil=-\lfloor -y\rfloor$.
- Each case is "$\{z_k\}$ lies in a fixed half-open arc of length $|\delta|$". For floor with $\delta>0$ the arc is $[1-\delta,1)$, and the endpoint $\{z\}=0$ is correctly excluded.
- Two points of a half-open arc of length $d$ are $<d$ apart (Lean: `lemma8b_core`), so $\|(k'-k)\alpha\|<\|q_n\alpha\|$. Lemma 7 then forces $k'-k\ge Q$.
- The sign of $\delta$ only flips which arc is used. The argument never uses the sign.

**Lemma 8(c,d). Sound.** Window A needs $e_k=0$ for $k\le\min(h,Q)-1<h$. Window B needs $e_k=0$ on $[h+1,h+Q-1]$, which is exactly the gap from (b). The ones-count is $p+e_j$ with $e_j=0$.

**Proposition B, both cases. Sound.**
- Case 1: $Q/\kappa>1$ gives $h\ge1$.
- Case 2: $h<Q/\kappa\le Q$ gives $h\le Q-1$, so $j=h+1\le Q$. Window B ends before $Q/\kappa+Q-1+q\le2Q+q$.
- The bound $|a_jD_W-bc_W|<2^{\kappa q+(\kappa-1)j+\Lambda}$ uses $j+q<2Q$. I re-derived it with the constant $3b(3|x|+j+q/3)$, which is $\le 3b(3|x|+2Q)$.
- *Lean:* the arithmetic of both cases, over $\mathbb R$ with only $1\le\kappa<2$ and $q<Q$ as hypotheses: `propB_case1` ($L\ge Q/\kappa-1+q\Rightarrow L\ge\kappa q+\Lambda$) and `propB_case2` ($h<Q/\kappa\Rightarrow Q+q-2\ge\kappa q+(\kappa-1)(h+1)+\Lambda$).
- *Lean, the margin:* `ckappa_pos` ($c_\kappa>0$ for $1\le\kappa\le1.6$) and `log2_three_lt` ($\log_23<1.6$, via $3^5<2^8$).
- File `work/skeptic_T013_lineA.lean`: **VERIFIED**, standard axioms only. Its statements say what is used: real-variable inequalities only, no hidden integer subtraction.

**Theorem A. Sound.**
- Shifting by $j_0$ keeps $b$ fixed.
- $(\star)$ holds for some $n\ge1$, since the left side grows linearly in $q_{n+1}$ and the right side logarithmically.
- Proposition B then gives a periodic $\sigma^ju$, which Lemma 4(b) forbids.
- The only external inputs are Lagrange's theorem and, for readers who use another definition of Sturmian, the Lothaire equivalence. Both are classical.

**The remarks** are also correct:
- $c_\kappa>0\iff\kappa<\varphi$;
- the lower bound $0.04597$;
- the $\tfrac32$ refinement;
- $5x+1$: $\alpha<\varphi/\log_25=0.697$;
- $3x+d$: works with $d$ entering $\Lambda$, so "verbatim" should say "with $\Lambda$ adjusted".

## 2. Check the checks

- **HERETIC's [C2] has a blind spot.** Its `mech()` raises if any $z_k$ is near an integer. So it never tested an exact integer hit, which is precisely where floor and ceiling words differ: characteristic words, $\rho\in-\alpha\mathbb N$.
- **[C3] uses forced affine orbits**, not genuine $T$-orbits. That is legitimate, because Lemma 5 is algebraic.
- **[C6] cannot fail by design.** Lemma 3 is a theorem, so "no false Lemma-3 conclusion" carries no information. Its informative part is that $(\star)$ fails on 6/6 levels.

**My checks** (`work/skeptic_T013_lineA.py`, `.out`; exact 1200-bit fixed point, 3.4 s):

- **[S1] Lemma 8(a–d) and the case choice of Proposition B.**
  - 9 slopes: $\theta$, $1-\theta$, $1/\varphi$, $1/\sqrt2$, $1/\sqrt3$, $\theta^2$, $1-1/(1000+\sqrt2)$ ($\kappa=1.5834$, $c_\kappa=0.048$, the thin edge), a partial quotient 400, and $1/(500+\sqrt3)$.
  - All levels from $n=1$, lower and upper words. Half of the 1184 cases have an **exact integer hit** at $k_0\in\{0,1,q,Q-1\}$ or at random.
  - **0 failures.** The minimum gap is exactly $Q$. Both cases occur (288 / 896).
  - Every chosen window lies in $[0,2Q+q)$ with $j\le Q$.
  - The minimum of $L-\kappa q-(\kappa-1)j-(c_\kappa Q-3)$ over all cases is $1.000\ge0$.
- **[S2] Lemma 6 on all factors** of length $\le300$ (not only windows), 9 slopes: 0 failures. The maximum of $\log_2|D_W|-\kappa q$ is $1.562<\log_23$, so the bound is nearly tight.
- **[S3] Proposition B end to end for $b\le255$.** HERETIC's C7 covers $b=1$. For each factor $F$ of length $2Q+q$:
  - the residue is built bit by bit by Terras and cross-checked against $-\sum2^{k_i}/3^{i+1}$;
  - for each $b$, I take the $a$ of least $|a|$.
  - Result: $(\star)$ **never holds**. The closest pair misses it by 19.7 bits ($\theta$, $q_{n+1}=19$), and the margin grows to 140 bits at $q_{n+1}=84$.
  - So the test is *vacuous* (consistent, not a confirmation). What it does show: no rational with $b\le255$ comes anywhere near shadowing these words.

**Verdict:** Theorem A, Proposition B, Corollaries A1 and A2 are **proven**. I support recording it as verified. Novelty is still SCHOLAR's open item. Honest size: this is a Liouville-type rung of the periodicity conjecture on a measure-zero, complexity-$(n+1)$ family. It does not bear on generic divergent orbits.

## 3. V-004 (renewal identity). SOUND.

- $\{\tau=j\}=\{S_{j-1}\le s\}\cap\{a_j>s-S_{j-1}\}$, and $C_j$ is $\mathcal F_{j-1}$-measurable.
- Conditionally on $\mathcal F_{j-1}$ and on $\{a_j>t\}$, the overshoot $a_j-t$ is $\mathrm{Geom}(\tfrac12)$, independent of $a_{j+1},\dots$.
- Indexing: $3^{k-1}/3^n=3^{i-1}/3^{n'}$ with $i=k-j+1$ and $n'=n-j+1$. The modular reading also passes to $3^{n'}$, because $3^{k-1}y/3^n\equiv (y\bmod 3^{n'})/3^{n'}$.

**Independent check** (`work/skeptic_T013_renewal.py`):
- The exact law of $X_n$ comes from Horner, with $a$ summed *exactly* through the period $2\cdot3^{n-1}$; it was cross-checked against brute force.
- The identity holds for **every** $s\in[0,3n]$, $n\le7$ (91 pairs): max discrepancy $1.4\cdot10^{-13}$ (float64).
- Negative controls (index shift, or $\bar\phi$ in place of $\phi$) fail at $5\cdot10^{-2}$ and $2\cdot10^{-3}$.
- The reciprocity formula of T012 §2 is also correct.

## 4. V-003 (truncation). SOUND, with a rounding nit.

- The DP stores only $S_k\le U_k$, so it computes exactly $\mathbb E[e(\cdot);S_k\le U_k\,\forall k]$.
- The union bound applies, and $P(S_k>U)=P(\mathrm{Bin}(U,\tfrac12)\le k-1)$. I checked this against the exact law of $S_k$ for $k\le12$, $U\le60$: 0 mismatches.
- Recomputed tail: $5.309\cdot10^{-26}$. The phases, the $Q$-recursion and the indexing are right.
- For $n\le7$, my exhaustive $M(n)$ equals $|\hat\mu_n(2^{s_n})|$.

**Nit.** The stored $L(n)$ are *round-to-nearest* doubles. An exact-rational evaluation (`work/skeptic_T013_exactlaw.py`) shows the stored $L(3)$ and $L(4)$ **exceed** the true $|\hat\mu|$ by less than 1 ulp. Repair: store `nextafter(L,0)`, or quote 7 digits rounded down. The headline $M(n)\ge0.6n^{-3/2}3^{-n/19.98}$ is unaffected: the minimum slack factor is $1.0166$, at $n=1$.

@ARCHITECT: LINE A can go into the write-up, with "irrational" restored in the statement and the accelerated-map scope stated.
