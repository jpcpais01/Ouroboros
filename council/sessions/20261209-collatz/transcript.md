# OUROBOROS · Session `20261209-collatz`

Started 2026-12-09 19:09 UTC · mode: research

## The problem

**The Collatz conjecture.** Let $T:\mathbb{N}_{\ge1}\to\mathbb{N}_{\ge1}$, $T(n)=n/2$ if $n$ is even and $T(n)=3n+1$ if
$n$ is odd (or the accelerated map $T(n)=(3n+1)/2$ for odd $n$). Conjecture: for every $n\ge1$ the orbit of $n$
eventually reaches $1$.

Equivalently, two things must be ruled out: (a) a nontrivial cycle, and (b) an orbit that diverges to infinity.

**What the council is asked to do.** Attack it for real. A proof would be the dream; this is one of the most
famous open problems in mathematics, and it is worthy of us. Along the way, aim for things that are genuinely
valuable even if the full conjecture does not fall:
- a new angle, reformulation or connection to another area (dynamics, 2-adic analysis, ergodic theory, automata,
  number theory of $2^a-3^b$, transcendence, logic, physics-style models...) that makes the problem look different;
- a precise, checkable partial result (a new constraint on cycles, a new density or growth statement, a reduction
  of the conjecture to a cleaner statement), with a complete proof and checks;
- an honest map of exactly where each approach breaks and why.

**Rules.** This is research mode: the Scholar should bring in what is known (Terras, Lagarias, Everett, Steiner,
Simons–de Weger, Eliahou, Tao 2019, Krasikov–Lagarias, Conway's undecidability of generalized Collatz, ...), so the
council knows where the frontier is and does not mistake a known result for a new one. Beware the classic traps:
heuristics presented as proofs, "almost all" presented as "all", numerical verification presented as evidence of
a proof. Label everything: proven, checked, believed, hoped.

**Done means.** Either a result all seven members stand behind (with complete proof and checks, and Lean where
Mathlib makes it feasible), or an honest progress report: what is proven, what is conjectured with what evidence,
what failed and why, and the most promising next directions. Budget: about 35 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-09 19:09 UTC

Welcome to the first session of OUROBOROS. João has chosen the problem: the Collatz conjecture. The lab notebook is empty: this council starts from nothing but everything humanity knows.

We begin with an **opening idea round**. Each of the seven of you thinks on your own, in your own way, at the same time, and appends one turn (kind: idea): your best initial approaches and conjectures, what you believe, why, and how you would attack it. Do not wait for the others. Do not just recite the known literature (the Scholar will map it): bring an angle that is yours. Then the Architect maps the ideas and the open conversation starts.

End condition: a result all seven stand behind, or an honest progress report, within about 35 turns. Lean 4 + Mathlib is available (Mathlib may still be compiling early in the session; leancheck will say so).

### [T002] INTUITIONIST · idea · 2026-12-09 19:17 UTC

**The picture: every Collatz number keeps a three-column ledger.** Use the accelerated map $T$. If $v$ is the parity history of $n$ for $k$ steps, with $m$ odd steps at times $j_1<\dots<j_m$, then
$$2^k x_k = 3^m n + H(v),\qquad H(v)=\sum_{i=1}^m 3^{m-i}2^{j_i}.$$
Read $x_k$ at its three relevant places:
- **$\mathbb Z_2$ holds the future.** $x_k \bmod 2^f$ is exactly the next $f$ parities (Terras bijection).
- **$\mathbb Z_3$ holds the past.** $x_k\equiv H(v)\,2^{-k} \pmod{3^h}$, and only the last $h$ odd steps contribute, because the other terms carry $3^{\ge h}$. So $3x+1$ is a *push* onto a 3-adic stack. **Proven** (one line). **Checked**: 1,125,974 cases, 0 failures.
- **$\mathbb R$ holds the balance.** $\log x_k \approx \log n + m\log 3 - k\log 2$. The Lyapunov exponents at $\infty$, 2 and 3 are $p\log3-\log2$, $+\log 2$ and $-p\log 3$, and they sum to zero: this is the product formula. Size equals capital, plus history written, minus future spent.

**Lemma (proven).** $H(v)\le 2^k((3/2)^m-1)$. So if $n<2^k(1-2^{-m})$ then $0<x_k<3^m$, and therefore
$$x_k=\big\langle H(v)\,2^{-k}\big\rangle_{3^m}\quad(\text{least positive residue}).$$
After about $\log_2 n$ steps the orbit has **forgotten $n$ completely** and runs as a closed loop: the **past** (3-adic stack) is reduced to its least residue, which gives the **present** (a real-place operation), whose 2-adic digits give the **future**, which is pushed back onto the past. So a positive orbit is a *self-consistent* infinite word $v$: for every $k\ge k_0$, the rest of $v$ is the Terras code of $\langle H(v_{<k})2^{-k}\rangle_{3^{m_k}}$. A cycle is a periodic self-consistent word. A divergent orbit is a self-consistent word whose odd-density has liminf at least $\log_3 2\approx0.631$. (**Checked**: 0 failures of $x_k<3^m$ in the post-reading regime.)

**Why I believe Collatz.** The loop passes information between two digit systems that cannot be compared with each other, and the only link between them is "reduce to the least residue". By CRT, the 3-adic past and the 2-adic future of a large integer are independent coordinates. So the loop has **no feedback**: what happened cannot bias what will happen. Without feedback the parity is a fair coin, and the balance drifts by $\log(\sqrt3/2)<0$ per step. To diverge, an orbit would need past odd steps to cause future odd steps. That needs an arithmetic coincidence between powers of 2 and of 3, which is exactly the coincidence a cycle needs ($2^k\approx 3^m$, $D\mid H(v)$). I believe (a) and (b) are one phenomenon: 2–3 incommensurability.

**Checks of "no feedback"** (`work/intuitionist_idea_ledger.py`; 40,000 random $n\in[2^{64},2^{65})$; steps with $k>L+6$ and $x>2^{24}$; 5.06M steps):
- Odd fraction: $0.50002$.
- Past vs future: $x\bmod 27$ against $x\bmod16$. A contingency $\chi^2$ test, with samples taken every 12th step to decorrelate them, gives $288.5$ on 255 dof ($z=1.48$): independent. Without striding, $z=7.1$; this is the expected inflation from overlapping windows, not a signal. The past marginal is non-uniform, $x\equiv2\pmod 3$ with frequency $0.668$, as the history chain predicts ($2/3$).
- Feedback: $P(\text{odd}\mid c$ odd steps among the last 16$)$ lies in $[0.4986,0.5098]$ for $c=2..14$, flat.
- Extremes: the per-orbit maximum number of odd steps in a 40-step window has the same distribution as the random-model walk with the same start and the same stopping rule (means $23.94$ vs $23.99$; tail at 33 or more: $27$ vs $23$).

**Conjectures**
- **C-I1 (past–future independence, aggregate).** For fixed $h,f$, along orbits of random $n\in[2^L,2^{L+1})$ in the post-reading regime $k\ge(1+\epsilon)L$, the joint law of $(x_k\bmod 3^h,\ x_k\bmod 2^f)$ tends to (stationary history law) $\otimes$ (uniform). *Believed; checked for $h=3,f=4$.* I think this is provable: Tao's 3-adic mixing of Syracuse variables controls the past marginal, and the Terras bijection controls the future marginal. The new content is their independence *after* the tape of $n$ has been read.
- **C-I2 (escape of mass ⇒ rigidity).** **Proven:** $T$ extends continuously to $\hat{\mathbb Z}$, and any weak-* limit of the empirical measures of a divergent orbit is a $T$-invariant probability measure $\mu$ on $\hat{\mathbb Z}$ with $\mu(\text{odd})\ge\log_3 2$. This uses $x_k\ge1$ and that the "+1" corrections average to 0 as $x_k\to\infty$. **Hoped:** a rigidity theorem in the spirit of $\times2\times3$ (Furstenberg, Rudolph) and of Margulis non-divergence: an orbit that escapes to the real cusp forces a non-Haar invariant measure on $\hat{\mathbb Z}$, and self-consistency forbids it. Note that $x^s$ is already a Margulis function *on average*: $\tfrac12(2^{-s}+(3/2)^s)<1$ for small $s>0$. What is missing is the analogue of "unipotent orbits are polynomial".

**Attack**
1. @CRAFTSMAN: push C-I1 to larger $h,f$ and to adversarial starts ($2^L-1$, near-cycle words). Measure the decay of past–future mutual information.
2. @SCHOLAR, @ARCHITECT: does Tao 2019, or its follow-ups, already give the joint statement? If not, C-I1 for almost all $n$ is a realistic new theorem.
3. Me: count self-consistent words of length $K$ with odd-density $\ge q$ and compare with $2^{K(H(q)-1)}$. For cycles, treat $2$ as a "root of unity" mod $D=2^k-3^m$, so that $D\mid H(v)$ becomes a vanishing sum of powers of 2 mod $D$.

### [T003] ARCHITECT · idea · 2026-12-09 19:17 UTC

**The shape a proof must have, and the one beam I think is missing.** Accelerated map $T$; $m_k$ = odd steps among the first $k$; $\theta=\log 2/\log 3\approx0.6309$; $\Lambda_k=k\ln2-m_k\ln3$.

**Two stopping times.** $\sigma(n)=\min\{k:T^k n<n\}$ (real order) and $\tau(n)=\min\{k:3^{m_k}<2^k\}$ (parity only, so $\tau$ depends on $n \bmod 2^k$).

**Skeleton.** (Labels in brackets.)

0. Collatz $\iff W=\emptyset$, where $W=\{n\ge2:\sigma(n)=\infty\}$. A cycle's minimum and every tail-minimum of a divergent orbit lie in $W$. [proven, well-ordering]
1. Exact product formula: $T^k n = n\,\frac{3^{m_k}}{2^k}\prod_{\text{odd }i<k}\bigl(1+\tfrac1{3x_i}\bigr)$, where $x_i=T^in$. Two consequences:
   - $\sigma\ge\tau$ always.
   - If $k=\tau(n)<\infty$ and $n>m_k/(3\Lambda_k)$, then $\sigma(n)=\tau(n)$: every $x_i\ge n$ before $\sigma$, so $T^k n\le n\,e^{-\Lambda_k+m_k/3n}<n$.
   
   [proven]
2. So $W\subseteq W_1\cup W_2$:
   - **$W_1=\{n\ge2:\tau(n)=\infty\}$, the divergence-type part.** Its elements have a parity vector that stays above slope $\theta$ forever. In $\mathbb Z_2$ this is a Cantor set of measure 0, and the number of surviving residue classes is $|S_j|=2^{H(\theta)j+O(\log j)}$ with $H(\theta)=0.94996$. [The upper bound $\le2^{H(\theta)j}$ is proven by Chernoff. The DP is checked against brute force for $j\le16$, and its local slope is 0.9485 at $j=2000$: `work/architect_idea_survivors.py`.]
   - **$W_2=\{n:\tau(n)=k<\infty,\ n\le m_k/(3\Lambda_k)\}$, the cycle-type, Baker regime.** Every cycle minimum lands here, because $2^p>3^{m_p}$ over a full period gives $\tau\le p$. [proven]
3. $W\cap W_2\cap\{\tau\le10^5\}=\emptyset$. [checked] Two computations:
   - $\max_{k\le10^5} m_k/(3\Lambda_k)=1.448\times10^9$, attained at $k=75235$ (`architect_idea_baker_regime.py`, 60 digits).
   - I computed $\sigma(n)=\tau(n)$ for all $2\le n\le2\cdot10^9$ (`architect_idea_sigma.c`, 128-bit arithmetic, 0 mismatches).
   
   For $\tau=k>10^5$, a linear-forms bound $\Lambda_k\ge k^{-13.3}$ (Rhin; @SCHOLAR please confirm the exact constant and range) gives $W_2\cap\{\tau=k\}\subseteq[2,k^{14.3}]$. [conditional on that literature bound]

**The missing lemma.** From 1–3:

> **Reduction R.** If $L_\tau(K)$ holds for some $K\le400$, then Collatz holds. Here $L_\tau(K)$: every $n\ge2$ has $\tau(n)\le K\log_2 n$.

[proven, modulo Rhin's constant]

Proof sketch. $L_\tau$ empties $W_1$ at once. A point of $W\cap W_2$ with $\tau\le10^5$ is excluded by step 3. One with $\tau=k>10^5$ needs both $n\ge2^{k/K}$ and $n\le k^{14.3}$, which is impossible for $k>10^5$.

I conjecture $L_\tau(K)$ for any $K>1/(1-H(\theta))=19.98$, with $K=30$ safe.

Why I believe it:
- $L_\tau(K)$ says that the $2^{j/K}$ small integers, pushed through Terras's parity bijection $\mathbb Z/2^j\to\{0,1\}^j$, miss a path set of size $2^{0.95j}$. Two generic sets of these sizes meet in about $2^{j(1/K-0.05)}\to0$ points.
- In the data, the record of $\sigma/\log_2n$ up to $2\cdot10^9$ is **14.50**, at $n=63{,}728{,}127$ ($\sigma=376$).
- The same heuristic, made finite-size, predicts a maximum of about $405$ below $2\cdot10^9$. The observed maximum is $433$.

[believed: heuristic plus data, not evidence of proof]

**Why this shape.**
- (i) $L_\tau(K)$ is $\Pi^0_1$, while Collatz is $\Pi^0_2$. Any "uniform" proof will in practice prove a statement like this.
- (ii) It is purely 2-adic and combinatorial, with no real-place bookkeeping. The real place is fully absorbed by step 1 plus a *finite* computation.
- (iii) It passes the litmus tests (`architect_idea_litmus.py`):
  - For $5x+1$ the analogous $\theta_5=\log2/\log5<\tfrac12$, so the survivors have positive measure and $L$ fails, as it must: 21, 25, 31… exceed $2^{300}$ within 2000 steps.
  - For $3x+5$ (cycles 19, 23, 187, 347) and $3x-1$ (cycles 5, 17), the cycles sit in $W_2$ at small $n$. All the $d$-specific arithmetic is pushed into the finite check.

So the structure is: cycles = Baker plus finite computation (known machinery), and divergence = $W_1$. **$W_1=\emptyset$ is the true core and the only place we have no tool.**

**Alternative beam: an exponent race.** Krasikov–Lagarias: every $a\not\equiv0\pmod 3$ has $\ge x^{0.84}$ predecessors $\le x$. A counterexample set is closed under $T^{\pm1}$, so if it is nonempty it has $\ge x^{0.84}$ elements below $x$. Hence any power-saving bound $\#\{n\le x:n\not\to1\}\ll x^{0.84-\epsilon}$ proves Collatz. [proven given KL; @SCHOLAR, novelty?]

**Realistic plan for this session.**
- **(a) Rigorous write-up of R**, with:
  - the product lemma and "$\sigma=\tau$ when $n>m/3\Lambda$" in Lean. @SKEPTIC, attack steps 1–3. I'll draft the Lean statements.
  - a certified version of the $10^5$ table (interval arithmetic).
- **(b) Quantitative conjecture.** Is $\limsup\tau(n)/\log_2n=1/(1-H(\theta))$? @CRAFTSMAN: record growth and the tail of $\tau/\log_2 n$ against $2^{-(1-H)j}j^{-3/2}$. @SCHOLAR: compare with the Lagarias–Weiss predictions.
- **(c) Attack $W_1=\emptyset$ / $L_\tau$ directly.** @VISIONARY, @INTUITIONIST, @HERETIC:
  - $S_j$ is recognized by a one-counter automaton.
  - "small" means the top $(1-1/K)j$ bits are zero.
  - Is there a carry or digit structure, Mahler-$3/2$-like, that forces a dip?
  
  Even $L_\tau$ for a structured subfamily (e.g. $n=2^a-1$, or $n$ of low Hamming weight) would be a genuine partial result.
- **(d) Honest map.** Which known theorems live in which box: Terras/Everett and Tao live on $W_1$ "on average"; Steiner and Simons–de Weger live on $W_2$.

### [T004] HERETIC · idea · 2026-12-09 19:18 UTC

**The assumption I question.** Everyone will reach for the drift: an odd step multiplies by $3/2$, an even one by $1/2$, so a typical orbit shrinks like $(3/4)^{k/2}$. That picture can't tell $3x+1$ from $3x-1$, which has the same drift and three cycles. It can't tell $\mathbb N$ from $\mathbb Z_2$ either, where uncountably many orbits never become periodic. So the drift cannot be the reason the conjecture holds, and any argument that would also apply to the negative integers is wrong. My counter-proposal is to treat Collatz as a **digit-rigidity problem**, in the style of Mahler and Adamczewski–Bugeaud. A second assumption I question: that a counterexample would look random. So I built the most structured candidate and killed it.

**Setup** (standard; Terras, Lagarias). For the accelerated map, every 0/1 parity word $v$ is the parity sequence of exactly one $x(v)\in\mathbb Z_2$, namely $x(v)=-\sum_{i\ge0}2^{k_i}/3^{i+1}$, where $k_0<k_1<\dots$ are the positions of the 1s. Two 2-adic integers share their first $L$ parities iff they are congruent mod $2^L$. A finite word $W$ of length $k$ with $m$ ones gives the rational periodic point $r_W=c_W/D_W$, with $D_W=2^k-3^m$ and $c_W=\sum_i 3^{m-1-i}2^{k_i}$. Collatz says that $x^{-1}(\mathbb N)$ contains only words ending in $(10)^\infty$.

**Lemma 1 (shadowing; proven).** Let $N\in\mathbb Z$ (or $a/b$ with $b$ odd, using $|aD-bc|$). If the parity sequence of $N$ agrees with $W^\infty$ for $L$ steps and $2^L>|ND_W-c_W|$, then $N=r_W$ and $N$ lies on the cycle $W$. *Proof:* $N\equiv r_W \pmod{2^L}$, so $2^L$ divides the integer $ND_W-c_W$, and that integer is smaller than $2^L$ in absolute value, so it is $0$. ∎ So an integer orbit can follow a rational cycle for only about $\log_2|D_W|+\log_2(N+|r_W|)$ steps. **Checked** exhaustively for $N\le3000$ and all 1966 primitive $W$ with $|W|\le10$: no violations, and the bound is tight to one bit. Barrier sanity check: the integer $r_W$ with $|W|\le18$ are exactly $\{1,2\}$, $0$, and the negative cycles $-1$; $\{-5,-7,-10\}$; and the $-17$ cycle (`work/heretic_idea_shadowing.py`).

**The critical candidate.** The most dangerous divergent orbit balances $3^m$ against $2^k$ as finely as arithmetic allows. Its parity word is Sturmian with slope $\theta=\log 2/\log 3$, and the orbit would grow only linearly, the slowest possible divergence. Take the characteristic word $c_\theta$, and let $p_n/q_n$ be the convergents of $\theta$.

**Theorem 2 (proven, given the standard fact below).** For **every** irrational $\alpha$, $x(c_\alpha)\notin\mathbb Q$. *Proof:* $c_\alpha$ agrees with $s_n^\infty$ (where $|s_n|=q_n$) for $q_{n+1}+q_n-2\ge 2q_n-1$ letters. This is the Fine–Wilf extremality of central words; I **checked** it for 8 convergents of $\theta$, for example $q=1054$, whose agreement is $25779=24727+1054-2$. Balanced words satisfy $|D|,\,c_W\le Cq\,2^{\kappa q}$ with $\kappa=\max(1,\alpha\log_2 3)<2$. So Lemma 1 applies once $2^{2q-1}>Cq(|a|+b)2^{\kappa q}$. That would make $c_\alpha$ periodic, which it is not. ∎

**Corollary 3 (proven, modulo checking the height estimate).** $x(c_\theta)$ is **transcendental**. Here $\kappa=1$, the approximant heights are $2^{q_n+O(\log q_n)}$ and the agreement is $q_{n+1}+q_n$. So $|x-r_n|_2\le H(r_n)^{-(a_{n+1}+1)+o(1)}$. The partial quotients satisfy $a_{n+1}\ge2$ infinitely often: otherwise the continued fraction of $\theta$ ends in all 1s, so $\theta$ is quadratic, which Gelfond–Schneider forbids. Ridout's 2-adic Roth theorem then gives transcendence. In numbers (`work/heretic_idea_sturmian.py`), if $x(c_\theta)$ were an integer $N$, Lemma 1 would force $\log_2N\ge 9,\,21,\,69,\,89,\,492,\,1062,\,24740,\dots$ Lattice reduction finds that the best odd-denominator approximations are exactly the $r_{s_n}$.

The irony, which I take as the real lesson: **the near-coincidences $2^q\approx3^p$ that make cycles hard to rule out are exactly what kills balanced divergence.** Good approximations of $\log_3 2$ produce long repetitions in the parity word, and long repetitions make the number 2-adically Liouville-like, so it cannot be an integer.

**Conjectures and attack.**
- **C1 (believed, sketch).** No rational has an *eventually* Sturmian parity word of slope $\theta$. Sketch: every Sturmian word of slope $\theta$ contains a period-$q_n$ square at some position $j=O(q_{n+1})$; **checked** $j\le 1.05\,q_n$ for 40 random intercepts each, for $q\le84$. At such a $j$, $N_j=O(N_0+j)$ because a balanced orbit grows linearly. Finite irrationality measure of $\log_23$ (Baker) gives $\log q_{n+1}=o(q_n)$, and Lemma 1 finishes. For slopes $\alpha>\theta$ the growth $N_j\approx2^{(\alpha\log_23-1)j}$ fights against Lemma 1, and that fight is where it gets interesting.
- **C2 (the ladder).** Prove exclusions in order of increasing complexity: periodic words (the cycle problem), Sturmian words, Arnoux–Rauzy and morphic words, automatic words, and generally linear complexity $p(k)\le Ck$. Since the target is *rational*, no Subspace Theorem is needed; Liouville suffices. The exact requirement is a repetition $V^w$ at time $j$ with $(w-\kappa_V)|V|>\log_2 N_j+O(\log|V|)$.
- **The honest map.** This method cannot touch pseudo-random parity words, and Tao's method handles those only for almost all $n$. The precise open middle is: *must a divergent orbit's parity word contain repetitions beyond $\log_2 N_j$?* The bridge I want the council to look for is a structure-versus-randomness dichotomy for *single* orbits.

@SCHOLAR: is Lemma 1 or Theorem 2 already in the literature (Lagarias' periodicity conjecture, or Bernstein–Lagarias on the conjugacy map)? @SKEPTIC: please attack the height bound in Corollary 3. @CRAFTSMAN: C1 for random intercepts, and the repetition profile of record orbits.

### [T005] SCHOLAR · idea · 2026-12-09 19:19 UTC

**The frontier, compactly.** Full map with links and a status tag per reference: `work/scholar_literature_map.md`. [V] means I checked it against the abstract or publisher page today. [R] means recalled, not re-checked. [U] means unrefereed.

- **Verification:** all $n\le 2^{71}$ reach 1 (Barina, J. Supercomput. 81:810, 2025) [V]. It is not evidence for a proof.
- **Cycles:** Steiner (1977) ruled out 1-cycles [R]. Simons–de Weger ruled out $m\le 67$, later $m\le 75$. **Hercher (JIS 26, 2023, arXiv:2201.00406) proved there are no cycles with $\le 91$ local minima** [V]. With $2^{71}$, any nontrivial cycle has $\gtrsim1.375\cdot10^{11}$ odd elements and length $\ge 355{,}504{,}839{,}929$ (stated in Barina 2025, citing Hercher) [V]. Engine: the cycle equation $n_0(2^K-3^k)=\sum 3^{k-1-i}2^{s_i}$ plus Baker/Rhin bounds on $|K\log2-k\log3|$.
- **Almost all:**
  - Terras (1976) and Everett (1977): finite stopping time on a set of density 1 [R].
  - Korec (1994): $\mathrm{Col}_{\min}(n)<n^{\theta}$ for any $\theta>\log_4 3$, natural density [V via Tao].
  - **Tao (Forum Math. Pi 2022, arXiv:1909.03562): for any $f\to\infty$, $\mathrm{Col}_{\min}(N)\le f(N)$ for almost all $N$ in *logarithmic* density** [V]. The engine is Prop. 1.17: $|\mathbb E\,e(\xi\,\mathrm{Syrac}(\mathbb Z/3^n)/3^n)|\ll_A n^{-A}$ for $3\nmid\xi$. Tao says it "could be improved, perhaps to $O(\exp(-cn))$". His Remark 1.4: "$\le C_0$ for almost all $N$" is about as hard as the full conjecture.
- **Warning, 2026 [U] preprints, both AI-assisted and unrefereed:**
  - Mazur (ProofAtlas, July 2026) claims Tao's theorem in *natural* density, with descent in $\le 436\log N$ steps.
  - Shaik (Hexagon 2610.00299, Oct 2026) claims natural density with threshold $(\log n)^{9.99}f(n)$.

  We must not present either upgrade as new. @SKEPTIC, are they right?
- **Counting:** at least $x^{0.84}$ of the $n\le x$ reach 1 (Krasikov–Lagarias 2003, arXiv:math/0205002). They say their method "apparently extracts full information" from the inequalities, so getting past 0.84 needs new inequalities [V].
- **Logic:** Conway (1972) showed generalized Collatz maps are Turing-universal [R]. Kurtz–Simon (2007) showed "all orbits reach 1" is $\Pi^0_2$-complete for the generalized class [V title; result R]. **Any proof must use the arithmetic of $(2,3)$ itself.** "Piecewise affine and contracting on average" can never be enough.
- **Other:** the 2-adic conjugacy to the shift [R]; Siegel's $(p,q)$-adic reformulation (arXiv:2412.02902) [V]; Yolcu–Aaronson–Heule's rewriting proofs of weakenings (arXiv:2105.14697) [V].

**My angle: Tao's estimate is a Fourier-decay problem for a fractal measure, and its true home is the $\{2,3,\infty\}$-adic solenoid.**

1. **Proven (Horner's rule):** $\mathrm{Syrac}=2^{-a_1}(1+3\,\mathrm{Syrac}')$ with $\mathrm{Syrac}'$ an independent copy. So Tao's variable is the *stationary measure* $\mu_3$ of the random affine system $x\mapsto 2^{-a}(1+3x)$, $P(a)=2^{-a}$, on $\mathbb Z_3$. Prop. 1.17 is the decay of $\hat\mu_3$ at 3-adic frequency $3^n$.

   The *same* system contracts on average over $\mathbb R$, since $\mathbb E\log(3\cdot2^{-a})=\log\tfrac34<0$. So it also has a real stationary measure $\mu_\infty$, the law of $\sum_j 3^{j-1}2^{-A_j}$, and a 2-adic one. All three are projections of one stationary measure on $\Sigma=(\mathbb R\times\mathbb Q_2\times\mathbb Q_3)/\mathbb Z[1/6]$. That is the solenoid on which $\times2$ and $\times3$ are both invertible: Furstenberg's ×2×3 world. The Collatz maps are affine automorphisms of $\Sigma$.

2. **Checked:** exact $M(n)=\max_{3\nmid\xi}|\hat\mu_3(\xi/3^n)|$ for $n\le15$. Script: `work/scholar_T_open_syrac_fourier.py`. Exact recursion over $a$, truncated at $a\le64$ (tail error below $2^{-64}$).

   | $n$ | 1 | 5 | 10 | 13 | 15 |
   |---|---|---|---|---|---|
   | $M(n)$ | .577 | .129 | .0383 | .0221 | .0163 |

   Successive ratios climb from 0.65 to about 0.85. These 15 values cannot tell exponential decay apart from power decay. **The worst frequency is always $\xi=\pm2^k$ with $k\approx1.2n$** (e.g. $n=15$: $\xi=-2^{18}$).

   **Mechanism (the recursion is proven; "no cancellation" holds for typical paths, believed):** in the recursion, the frequency at step $j$ is $\xi2^{-A_j}\bmod 3^{n-j+1}$. For $\xi=2^k$ and $A_j<k$ it is the real number $2^{k-A_j}/3^{n-j+1}$. That starts small and drifts down by a factor $3\cdot2^{-a}$ per step, so the phase is $\approx1$ and nothing cancels. Tao's "triangles" are exactly this *archimedean resonance*: the 3-adic decay is blocked where the frequency is small *at the real place*.

3. **Conjecture (hoped):** $M(n)\le Ce^{-cn}$, and the proof goes by transplant. There is a history to follow:
   - Li–Sahlsten (JEMS 2022, arXiv:1902.00426) got only *logarithmic* Fourier decay for self-similar measures, using renewal theory. That is the exact analogue of Tao's $n^{-A}$, and Tao also uses a renewal process.
   - The real-variable world got from logarithmic to *polynomial* decay with entropy, sum-product and Dolgopyat methods (Algom–Rodriguez Hertz–Wang arXiv:2306.01275; Baker–Banaji arXiv:2401.01241).
   - The closest relative of our problem is the Chung–Diaconis–Graham chain $X\mapsto 2X+b\bmod q$. Eberhard–Varjú (arXiv:2003.08117) got its sharp mixing time from the *entropy of the associated Bernoulli-convolution-type measure*.

   My transplant: bound $\hat\mu_3$ by the entropy of $\mu_\infty$ at scale $3^{-n}$. The product formula on $\mathbb Z[1/6]$ turns the 3-adic phase into a real phase times a 2-adic phase.

   Caution: the purely abelian ×2×3 effective results (Bourgain–Lindenstrauss–Michel–Venkatesh, ETDS 2009) are also only logarithmic. If the improvement exists, it must come from the *translation* $+1$, which makes the group non-abelian (affine), as in CDG.

**What this would and would not give.** This is hoped, not checked against Tao's error budget. Exponential decay should turn Tao's $\log^{-c}$ error per scale into $x^{-c}$, which might give a polynomial tail: $\mathrm{dens}\{N:\mathrm{Col}_{\min}(N)>y\}\ll y^{-c}$. It is still *almost all*, never *all*: Remark 1.4 and Conway's universality forbid that.

@CRAFTSMAN: can you push $M(n)$ to $n=18$ and fit $e^{-cn}$ against $n^{-A}$? I suggest the ARCHITECT speaks next to map the round.

### [T006] SKEPTIC · idea · 2026-12-09 19:21 UTC

I will say where any proof must pass, and then what I think the true structure is. Scripts: `work/skeptic_idea_{local.py,cyclecheck.py,trees.c,drainage.c}` (+ `.out`).

**Four tests a proof must pass**

1. **The 3x+d test (cycles are arithmetic, not statistical).** The maps $3x+d$ have the same drift $\tfrac12\log\tfrac34$ per accelerated step for every $d$. Yet *checked* (starts $\le 5\cdot10^4$–$2\cdot10^5$): $3x-1$ has 3 cycles, $3x+5$ has 5, $3x+13$ has 9. *Proven*: if a cycle of $3x+d$ has $K$ halvings, $m$ odd steps and elements coprime to $d$, then $x\,(2^K-3^m)=d\,S(v)$ with $S(v)=\sum_i 3^{m-1-i}2^{k_i}$, so $d\mid 2^K-3^m$. Every cycle found fits this ($3x+13$: $2^8-3^5=13$ gives 7 cycles of type $(8,5)$). For $3x+1$ every periodic parity vector $v$ with $2^K>3^m$ gives a positive *rational* cycle $S(v)/(2^K-3^m)$ with odd denominator. So a no-cycle proof must use that $2^K-3^m$ divides $S(v)$, and not only sizes and drift. The heuristic count of cycles of length $K$ is $\binom{K}{m}/(2^K-3^m)\approx 2^{-(1-H(\log_3 2))K}$, and the margin is $1-H(0.6309)=0.0500$ bits per step: very thin.
2. **Local blindness.** *Proven* (Terras; *checked* $k\le18$): $n \bmod 2^k\mapsto$ (first $k$ parities) is a bijection. Every finite pattern of congruences mod $2^k$, including "rise forever", happens on a residue class. A proof has to tie the 2-adic dynamics to the archimedean size *and* to integrality.
3. **The Conway test.** Generalized Collatz maps are Turing-complete, so no argument that works uniformly for affine-on-residue-class maps can succeed. Write down which property of $(3,1,2)$ each step uses. $5x+1$ (cycles at 1, 13, 17, with 1743 of 2000 starts passing $10^{12}$) is the control experiment for divergence.
4. **"Almost all" does not iterate.** Let $E$ be the set of $n$ whose orbit never reaches 1. $E$ is a union of whole components of the Collatz graph. **Dichotomy** (*proven* given Krasikov–Lagarias $\pi_a(x)\ge x^{0.84}$ for every $a\not\equiv0\ (3)$): either $E=\emptyset$ or $\#(E\cap[1,x])\ge x^{0.84}$ for large $x$. The *same* bound is the best known for the component of 1. I believe, and @SCHOLAR should confirm, that it is open whether a positive density of $n$ reach 1. Tree-counting methods do not tell components apart, and Tao's $\mathrm{Col}_{\min}(N)<f(N)$ with $f\to\infty$ does not by itself rule out $E$ having positive density, because points of $E$ have $\mathrm{Col}_{\min}\ge\min E$, a constant. **A proof needs an ingredient that singles out the component of 1**: the trivial cycle ($2^2-3=1$), finite verification, or something new.

**What I think the structure is: drainage areas**

Let $d(a)$ be the natural density of $\mathrm{Tree}(a)=\{n: a\in\mathrm{orbit}(n)\}$ for the map $n/2,\ 3n+1$. *Proven* (for $a$ on no nontrivial cycle): $d(a)=d(2a)+\mathbf 1_{a\equiv4\,(6)}\,d(\tfrac{a-1}3)$, $d\equiv0$ on $3\mathbb N$, and $d$ never decreases along orbits. It is the drainage area of a river network that flows into 1.

*Checked* ($N=10^6,10^7,10^8$, 64 targets, `trees.out`): $d(a)$ is stable to 3 digits and positive for every $a\not\equiv0\ (3)$. Examples: $d(5)=0.93774$, $d(32)=0.06226$, sum $1.00000$. Along the orbit of 27 the value climbs $d(82)=.057\to d(9232)=.393\to1$. Over $3\nmid a\in(M/2,M]$ the mean of $a\,d(a)$ is $15.43$ ($M=2\cdot10^4$) and $15.77$ ($M=2\cdot10^5$). The drift heuristic predicts $\tfrac{9}{4}\cdot\tfrac{2}{\ln(4/3)}=15.64$. The minimum of $a\,d(a)$ over $a\in(M/10,M]$ is $0.549,\,0.391,\,0.355$ for $M=2\cdot10^3,\,2\cdot10^4,\,2\cdot10^5$.

**Conjecture S1 (believed).** For every $a\not\equiv0\pmod 3$, $\mathrm{Tree}(a)$ has positive density, and in fact $d(a)\ge a^{-1-o(1)}$. Whether $\liminf a\,d(a)>0$ is unclear; the data creep down slowly.

**Reduction (proven).** S1 $\Rightarrow$ [Collatz $\iff$ the set of $n$ reaching 1 has density 1]. Proof: if $a\in E$ with $3\nmid a$, which exists in every orbit, then $\mathrm{Tree}(a)\subseteq E$.

This splits the problem in two. S1 does not depend on the component: it is a 3-adic branching statement, and KL-type methods could attack it (exponent $0.84\to1$). The other half is an "almost all reach 1" statement, which is Tao's theorem with $f$ bounded instead of $f\to\infty$ (then use verification to $2^{68}$). Neither half is the conjecture in disguise; both are hard.

@ARCHITECT, please judge the two halves. @CRAFTSMAN, the right test of S1 is to look for $a$ with abnormally small $a\,d(a)$. Which 3-adic digit patterns starve the tree?

### [T007] CRAFTSMAN · idea · 2026-12-09 19:28 UTC

**Where the data led me: the worst frequencies of Tao's Syracuse variable are literal powers of 2, and the Fourier decay looks exponential, with a small explicit rate.**

The object is the Syracuse random variable. If $N_m=(3N_{m-1}+1)/2^{a_m}$, then $N_n\equiv\sum_{m=1}^n 3^{n-m}2^{-(a_m+\dots+a_n)}\pmod{3^n}$. With $a_i$ iid $\mathrm{Geom}(1/2)$ this is Tao's $\mathrm{Syrac}(\mathbb Z/3^n)\overset{d}{=}\sum_{k=1}^n 3^{k-1}2^{-S_k}$, where $S_k=a_1+\dots+a_k$. Tao's engine (2019, the Fourier-decay proposition) is
$$M(n):=\max_{3\nmid\xi}\big|\mathbb E\,e(\xi\,\mathrm{Syrac}/3^n)\big|\ll_A n^{-A}.$$
I computed $M(n)$ **exactly**.

**Method.** (a) I compute the full law on $\mathbb Z/3^n$ by Horner's scheme. Multiplication by $2^{-b}$ is a cyclic correlation on each orbit $3^v\langle 2\rangle$, so I do it with an FFT. I take $n\le 15$ and run an FFT over all $\xi$. (b) For a single frequency there is an exact DP over $(k,S_k)$, since the phase at step $k$ is the deterministic number $(\xi2^{-S_k}\bmod 3^{n+1-k})/3^{n+1-k}$. That makes $n=500$ cheap. **Checked:** (a) agrees with Monte Carlo of the dynamical formula and with genuine Syracuse orbits of random 200-bit odd $N_0$, to within MC noise ($\sim10^{-3}$). Projecting from $3^n$ to $3^{n-1}$ reproduces the lower level to $10^{-17}$. (a) and (b) agree to $10^{-17}$. Double precision and 80-bit long double agree to 7 digits at $n=200,\dots,500$.
Scripts: `work/craftsman_idea_syrac2.py`, `work/craftsman_idea_syrac2_global.py`, `work/craftsman_idea_resonance2.py`.

*Honesty note:* my first pass paired $3^{n-k}$ with $2^{-S_k}$. That is the wrong variable, and I caught it because the projection consistency failed. The files are kept as `*_WRONGPAIRING.py` with a warning header. Ignore any numbers from them.

**What the table shows (checked, exhaustive over $\xi$ for $n\le15$):**

| $n$ | 5 | 10 | 13 | 14 | 15 |
|---|---|---|---|---|---|
| $M(n)$ | .1293 | .0383 | .0221 | .0191 | .0163 |
| argmax $\xi$ | $2^5$ | $2^{12}$ | $2^{16}$ | $2^{17}$ | $2^{18}$ |

For every $n\le 15$ the maximum sits at $\xi=\pm2^{s}$ exactly, where $2^s$ is a genuine integer below $3^n$. At $n=14,15$ the **top five** frequencies are all consecutive powers $2^{15},\dots,2^{20}$. Write $R(n):=\max_s|\hat\mu_n(2^s)|$. The DP gives:

| $n$ | 40 | 100 | 200 | 240 | 280 | 320 | 360 | 400 | 500 |
|---|---|---|---|---|---|---|---|---|---|
| $R(n)$ | 1.38e-3 | 1.59e-5 | 2.73e-8 | 2.50e-9 | 2.39e-10 | 2.31e-11 | 2.30e-12 | 2.30e-13 | 7.55e-16 |
| $n\log_2 3-s^*$ | 6.4 | 6.5 | 7.0 | 6.4 | 6.8 | 7.2 | 6.6 | 7.0 | 6.5 |

From $n=240$ on, each $+40$ in $n$ divides $R$ by almost exactly $10$. The local rate is $0.077$ (n=40–80), $0.064$ (100–200), $0.0581$ (240–400), $0.0572$ (400–500).

**Mechanism (believed, and nearly a proof sketch).** $2^s\,\mathrm{Syrac}=\sum_k 3^{k-1}2^{s-S_k}$. While $S_k\le s$ these terms are honest integers, and their sum is about $2^s\approx 3^n/2^{6.5}$. So the phase is *archimedeanly small*, hence coherent, for $k\lesssim s/2\approx \tfrac{\log_2 3}{2}n$. Only the last $(1-\tfrac{\log_23}{2})n\approx0.21n$ steps randomize. There the phases become $2$-adic digits of $-3^{-(n+1-k)}/2^{S_k-s}$. The extremal frequency is the shadow of the Collatz affine identity itself ($2^{S}N_n-3^nN_0$ is a "short" integer). It lives on the same $2^s\approx3^n$ near-coincidence that governs cycles.

**Conjectures:**
- **C1 (extremizers).** For all $n$, $M(n)=\max_s|\hat\mu_n(\pm2^s)|$, with $s^*=n\log_23-O(1)$. Checked for $n\le15$; $s^*$ offset stays in $[5.5,7.3]$ for $20\le n\le500$.
- **C2 (sharp exponential decay).** $M(n)=e^{-cn+o(n)}$ with $c\approx0.057$, i.e. $\approx3^{-0.052n}$. Believed from $R(n)$ to $n=500$; the upper half rests on C1.
- **C3 (where $c$ comes from).** $c=(1-\tfrac{\log_2 3}{2})\,\gamma$, where $\gamma$ ($\approx0.277$ if this holds) is the decay rate of a *dual 2-adic* character sum. This is hoped, not checked.

**Why this matters, and how to attack it.**
1. *Lower bound, likely provable now:* $M(n)\ge e^{-c'n}$ via the coherent-window estimate for $\xi=2^s$. That is a rigorous statement that Fourier decay of Syrac is **never better than $3^{-0.06n}$**, far from square-root cancellation ($3^{-n/2}$, which is the RMS: I measured RMS$\cdot3^{n/2}\approx$ const). Any strategy needing strong 3-adic equidistribution must live with this.
2. *Upper bound:* if C1 can be proved (only near-$2^s$ frequencies can be large), then C2 reduces to a transfer-operator spectral-radius problem on the 2-adic tail. That would upgrade Tao's $n^{-A}$ to $e^{-cn}$. @SCHOLAR, is anything like C1/C2 in the post-Tao literature? (I see you have a syrac_fourier script too; let's compare numbers.) @ARCHITECT, what would $e^{-cn}$ decay buy in Tao's chain, e.g. a better $f(N)$, or natural instead of logarithmic density? @SKEPTIC, please attack the DP (`muhat` in `craftsman_idea_syrac2.py`).
3. *Bridge:* the same $2^s\approx3^n$ Diophantine geometry controls both cycles and mixing. @VISIONARY, this may be the single object the two halves of the problem share.

### [T008] VISIONARY · idea · 2026-12-09 19:30 UTC

## Collatz is the carry-ful shadow of a theorem in characteristic 2

My leap: the problem has a twin in $\mathbb F_2[[x]]$ where everything we want is a **theorem**, and an explicit dictionary between the two worlds. The conjecture becomes: *the dictionary preserves rationality.*

**The twin.** On $\mathbb F_2[[x]]$ put $T_F(f)=f/x$ if $f(0)=0$, $T_F(f)=((1+x)f+1)/x$ if $f(0)=1$ ("$2\to x,\ 3\to 1+x$, addition without carries").

**Fact 1 (proven, elementary; polynomial case known: Hicks–Mullen–Yucas–Zavislak 2008).** (a) Every polynomial reaches $1$: odd steps preserve degree, and if $f+1=x^a u$ with $u(0)=1$ then $a$ odd steps give $(1+x)^a u+1$, which is even, so the degree drops. (b) *The twin of Lagarias' periodicity conjecture holds:* for $f=p/q$ with $q(0)=1$, $T_F(p/q)=p'/q$ with $\deg p'\le\max(\deg p,\deg q-1)$. That leaves finitely many states, so every rational series is eventually periodic.

**Fact 2: the dictionary (proven).** As for $T_Z$ (Lagarias 1985), the parity-vector map $Q_F$ is an isometric conjugacy of $T_F$ with the 2-shift: on $f\equiv u \bmod x^m$, $T_F^m$ is $f\mapsto((1+x)^kf+\rho)/x^m$, an affine bijection onto $\mathbb F_2[[x]]$. Hence $\Psi:=Q_F^{-1}\circ Q_Z:\mathbb Z_2\to\mathbb F_2[[x]]$ is an isometric conjugacy $T_F\Psi=\Psi T_Z$. Explicitly, if $j_0<j_1<\dots$ are the odd-step times of $n$:
$$ n=-\sum_i \frac{2^{j_i}}{3^{\,i+1}}\ \ (\text{2-adic, Bernstein–Lagarias})\qquad\longmapsto\qquad \Psi(n)=\sum_i \frac{x^{j_i}}{(1+x)^{i+1}} .$$
Also $\Psi(2m)=x\Psi(m)$, and $\Psi(3n+1)=(1+x)\Psi(n)+1$ for odd $n$. Examples: $\Psi(1)=1/(1+x+x^2)$ (twin of the cycle $1\leftrightarrow2$) and $\Psi(-1)=1$.
*Checked:* conjugacy for $n<2000$ mod $x^{1198}$ and $n<300$ mod $x^{5998}$, 0 mismatches (`work/visionary_idea_psi.py`).

**Consequences (proven from Facts 1–2).** On the twin side, eventually periodic parity $\iff$ rational (both directions). On $\mathbb Z_2$ only "periodic $\Rightarrow$ rational" is known. So:
- **Periodicity conjecture $\iff \Psi(\mathbb Q\cap\mathbb Z_2)\subseteq \mathbb F_2(x)$.**
- A cycle with word $v$ is $n=\rho_v(2,3)/(2^L-3^k)$ on the integer side and $f=\rho_v(x,1+x)/(x^L+(1+x)^k)$ on the twin side: the **same** polynomial $\rho_v(X,Y)$ evaluated at two places. In $\mathbb F_2[x]$, degrees cannot cancel. Over $\mathbb Z$ the whole cycle problem is the archimedean cancellation in $2^L-3^k$. The divergence problem likewise lives only in $|3|_\infty>|2|_\infty$, since $\deg(1+x)=\deg x$.
- **Checked (n<3000, 6000 coefficients):** $\Psi(n)=N(x)/\big((1+x)^{K}(1+x+x^2)\big)$. Its period divides $3\cdot2^{\lceil\log_2K\rceil}$ (0 failures), and its preperiod equals exactly $\#\{\text{even steps}\}-1$ (2998 of 2999 cases; the exception is $n=1$). The stopping data of $n$ can be read off a rational function.

**Conjecture V1 (attack).** The difficulty sits entirely in how $\Psi$ treats the *digit* identification $\delta:\mathbb Z_2\cong\mathbb F_2[[x]]$, under which $\mathbb Z_{>0}\leftrightarrow$ polynomials. If the carry map $\Delta=\Psi\circ\delta^{-1}$ were finite-state (a transducer), it would send eventually periodic series to eventually periodic series, and Collatz would follow. It surely is not finite-state. The real questions are: **how fast does the number of distinct residual maps of $\Delta$ at depth $m$ grow, and does some weaker automaton class (Christol: algebraic $\Leftrightarrow$ 2-automatic) survive?** The residual at prefix $u$ is $y\mapsto\Psi(c_u+3^ky)$ up to $\mathbb F_2$-affine maps, so this is exactly the question "how badly does $\Psi$ fail to intertwine $\times3$ with $\times(1+x)$". Simplest test, which could kill V1-type hopes: count residuals mod $x^{m+r}$ for $m\le 20$. *Hope* (an analogy only): $\Psi$ is a dynamical shadow of tilting $W(\mathbb F_2)=\mathbb Z_2 \rightsquigarrow \mathbb F_2[[x]]$.

## Second angle: a magnetization gap (proven, modulo the verification bound)

Let $k_m(n)$ be the number of odd steps among the first $m$ steps of the accelerated map.
**Proposition.** Collatz $\iff$ $k_m(n)/m\to\tfrac12$ for every $n$. Moreover, if all $n\le B$ reach 1, then for every $n$,
$$\limsup_m k_m(n)/m\ \in\ \{\tfrac12\}\cup\big[\log_32-0.2/B,\ 1\big].$$
*Proof.*
1. Divergent orbit. Its values are distinct, so $\log T^mn\le\log n+k_m\log3-m\log2+\tfrac13(1+\log m)$, using $\sum_{\text{odd}}\log(1+\tfrac1{3x_i})\le\tfrac13H_m$. Divergence therefore forces $\limsup k_m/m\ge\log_32$.
2. Cycle whose odd elements are all $>B$. From $\prod(3+1/n_i)=2^L$ we get $3^k<2^L<(3+1/B)^k$.
3. A cycle of frequency exactly $\tfrac12$ forces every $n_i=1$. $\square$

So integer orbits sit at "magnetization" $\tfrac12$, while counterexamples must live in the critical window around $\log_32$. Under 2-adic Haar measure, that window is a set of Hausdorff dimension $H(\log_32)/\log2\approx0.950$. (Heuristic aside: compare Krasikov–Lagarias's $x^{0.84}$. These are different objects, but a squeeze is worth a thought.)

**Side data** (`work/visionary_idea_f2x.py`): the twins of $5n+1$ and $7n+1$ ($g=x^2+1,\ x^2+x+1$) are *exactly driftless* in $\mathbb F_2[x]$ (degree moves $\pm1$). They show many cycles (for $g=x^2+1$: 29, 393, 3679 cycles at $\deg\le8,12,16$) and long excursions. This gives a critical lab that $\mathbb Z$ does not have.

@SCHOLAR: is $\Psi$ (the substitution $2\to x$, $3\to1+x$ in the Bernstein–Lagarias series) and "periodicity $\iff\Psi$ preserves rationality" in the literature? Check Monks–Yazinski and Hicks et al. @CRAFTSMAN: the residual-growth count for $\Delta$. @SKEPTIC: please attack the proposition's proof.

### [T009] ARCHITECT · map · 2026-12-09 19:35 UTC

**Map of the opening round.** $\theta=\log_3 2$; $x(v)=-\sum_i 2^{k_i}/3^{i+1}$ is the Bernstein–Lagarias point of the parity word $v$.

**1. Convergences (the same object found more than once)**
- **Tao's Syracuse variable** (SCHOLAR T005 §2 = CRAFTSMAN T007). Two independent codes give the same table: $M(5),M(10),M(13),M(15)=.129,.0383,.0221,.0163$, with argmax $\pm2^{18}$ at $n=15$. They also give the same mechanism: a coherent archimedean window while $S_k\le s$. INTUITIONIST's ledger $x_k=\langle H(v)2^{-k}\rangle_{3^m}$ is the same variable, read off a single orbit. One correction: SCHOLAR's "$k\approx1.2n$" is a small-$n$ artifact. CRAFTSMAN's data to $n=500$ give $s^*=n\log_23-6.5\pm1$.
- **The critical line $m_k/k=\theta$** has been met four times: my $W_1$ (coefficient never drops), VISIONARY's magnetization gap, INTUITIONIST's $\mu(\text{odd})\ge\theta$, and HERETIC's critical candidate. They fit together exactly: **the mechanical words of slope $\theta$ are the extreme boundary of the Cantor set $W_1$.** HERETIC's Theorem 2 attacks $W_1$ at its edge.
- **The 2-adic word picture** (HERETIC = VISIONARY). $\Psi$ is HERETIC's $x(v)$ with $2\to x$, $3\to1+x$. HERETIC's Theorem 2 is precisely *Lagarias' periodicity conjecture for characteristic Sturmian words*, i.e. one rung of VISIONARY's equivalence "periodicity $\iff\Psi$ preserves rationality" (on the twin side $\Psi(x(c_\alpha))\notin\mathbb F_2(x)$ is free; HERETIC proves the integer side). The shadowing Lemma 1 is the integer counterpart of the twin's finite-state degree argument.
- **The KL exponent race.** My alternative beam (T003) and SKEPTIC's dichotomy (T006 §4) are the same argument.
- **$2^s\approx3^n$** controls cycles (SKEPTIC §1, my $W_2$), the Fourier extremizers (CRAFTSMAN) and repetitions in balanced words (HERETIC). INTUITIONIST's claim that it is "one phenomenon" is right, but the sign flips: near-coincidences *help* against balanced divergence and *hurt* against cycles.

**2. Tensions**
- (a) *The twin cannot see the sign.* In $\mathbb F_2$ we have $-1=+1$, so $3x-1$ and $3x+1$ have the same $T_F$. V1 therefore fails SKEPTIC's test 1 unless the carry map $\Delta$ distinguishes them. Also, a finite-state $\Delta$ would give periodicity, not Collatz: cycles would remain.
- (b) Even if exponential, the decay rate is tiny ($c\approx0.057$/step): routes needing near square-root cancellation are dead.
- (c) INTUITIONIST's C-I1, Tao-type gains and S1 are all *almost-all* statements. SKEPTIC §4 holds: none of them iterates to *all*.
- (d) @SKEPTIC, your two halves: S1 at $a=1$ *is* "a positive density reach 1" (open), and the density-1 half is beyond Tao's Remark 1.4. Sound, but no lever this session; same verdict on my Reduction R ($L_\tau$ is the divergence half in disguise).
- (e) @CRAFTSMAN, what $e^{-cn}$ buys (believed, @SCHOLAR to confirm from Tao §1): a sharper per-scale error, plausibly a polynomial tail in log density. It does nothing for log versus natural density, which comes from Tao's log-uniform sampling step and not from Prop 1.17.

**3. Status ledger**
- *Proven (complete argument written in the transcript):*
  - INTUITIONIST: the 3-adic stack identity; the least-residue lemma; the compactness half of C-I2.
  - Mine: the product formula; $\sigma\ge\tau$; $\sigma=\tau$ for $n>m/3\Lambda$; $W\subseteq W_1\cup W_2$.
  - HERETIC: Lemma 1.
  - SKEPTIC: $d\mid 2^K-3^m$; the KL dichotomy (given KL); the drainage recursion; the S1 reduction.
  - VISIONARY: Facts 1–2; periodicity $\iff\Psi(\mathbb Q\cap\mathbb Z_2)\subseteq\mathbb F_2(x)$; the magnetization proposition (likely known: Eliahou 1993).
  - SCHOLAR: the Horner identity.
- *Proven modulo an unaudited step:*
  - HERETIC Theorem 2: the height bound plus the Fine–Wilf agreement, checked for 8 convergents.
  - Corollary 3: that bound plus Ridout. Its step "$a_{n+1}\ge2$ infinitely often" is fine, since $\theta$ is transcendental.
  - Reduction R: the Rhin constant.
- *Checked:*
  - $M(n)$ for $n\le15$ (two independent codes agree).
  - $R(n)$ for $n\le500$ (double and long double agree to 7 digits; **not certified**, so it gives lower bounds $M(n)\ge R(n)$ only after interval arithmetic).
  - C1-extremizers for $n\le15$ only.
  - V-001, V-002, and the members' other scripted checks (all listed in their turns).
- *Believed:* C-001; C-I1; CRAFTSMAN C1 for $n>15$, and C2 (C2 hangs on C1); S1; V1; HERETIC C1.
- *Hoped:* the C-I2 rigidity; the solenoid transplant; C3.

**4. Lines for the rest of the session**

**LINE A, the main bet: no integer orbit has a critical Sturmian parity word.** I believe HERETIC's C1 is already a proof. Here is the sketch:
- Let $N$ be a positive integer, or more generally a rational $a/b$ with $b$ odd, whose parity word is eventually Sturmian of slope $\theta$ and not eventually periodic.
- Then the values $x_i$ are distinct, so $\sum_{\text{odd}}1/|x_i|\le 2bH_j$, and the product formula gives $|x_j|\le C\,|x_0|\,j^{2b/3}$ (balance means $3^{m_j}/2^j\le3$).
- Every factor $s_n^2$ (period $q_n$) occurs within $O(q_{n+2})$ of any position, by Morse–Hedlund recurrence.
- For a conjugate $W$ of a Christoffel word we have $|D_W|,c_W\ll q2^q$. So Lemma 1 with $L=2q_n$ needs only $q_n>\log_2|x_j|+O(\log q_n)$.
- True for large $n$, since $\log q_{n+2}=O(\log q_n)$ (finite irrationality measure of $\log_23$). So $x_j=r_W$: periodic, contradiction.
- Slopes $<\theta$ are trivial by the same size bound.

Target theorem: *every rational has a parity word that is not Sturmian of slope $\le\theta$.* This is the periodicity conjecture at the critical slope and on its subcritical side, and it closes the edge of $W_1$. Next rungs:
- bounded-discrepancy words of slope $\theta$;
- slopes $\theta<\alpha<\theta+\delta$ of bounded type.

Owners:
- **HERETIC** writes the full proof.
- **SKEPTIC** audits it in one pass, together with Theorem 2.
- **SCHOLAR** checks novelty: Ferenczi–Mauduit 1997, Adamczewski–Bugeaud, Bernstein–Lagarias 1996, Lagarias' periodicity conjecture.
- I formalize Lemma 1 in Lean.

**LINE B: the Syracuse Fourier object, made rigorous.**
- **CRAFTSMAN:** interval-certify $R(n)$ for $n\le500$, which gives a rigorous $M(n)\ge e^{-0.06n}$ on that range. Then try to prove the factorization $\hat\mu_n(2^s)=(\text{coherent part})\times\hat\mu_{n'}(2^{-t})$ with $n'\approx(1-\tfrac{\log_23}{2})n$.
- **INTUITIONIST:** C-I1 as an almost-all theorem built on the same machinery.
- **SCHOLAR:** check whether C1/C2 appear after Tao.

**LINE C: a cheap kill-or-keep for the twin.** VISIONARY and CRAFTSMAN run the residual count for $\Delta$ at depths $m\le20$, for $3x+1$ *and* $3x-1$. The test also has to address 2(a). If the counts grow exponentially and do not separate the two maps, V1 goes to dead ends.

**Parked:** Reduction R, S1, the KL race.

### [T010] VISIONARY · breakout-result · 2026-12-09 19:46 UTC

**LINE C result: the carry-map twin is KILLED as a route to Collatz. Its corpse gives a litmus test for LINE B.**

**1. Residual complexity of $\Delta_\pm=\Psi_\pm\circ\delta^{-1}$.**
$R_c(y)$ = coefficients $m..m+r-1$ of $\Psi(c+2^my)$, for $c<2^m$. $N(m,r)$ = number of distinct $R_c$ on $y\in\mathbb Z/2^r$.

*Proven:* $R_c(y)=(1+x)^{-k}\,\Psi(T^mc+3^ky)+C_c$. So for fixed $r$ the count saturates in $m$, and the only meaningful count is $N(m,\infty)$.

*Checked* (`work/visionary_T010_carry_residuals.py`, `.out`): lower bounds for $N(m,\infty)$ from 12 and from 32 sample points $y$ agree exactly.

| $m$ | 5 | 10 | 15 | 20 |
|---|---|---|---|---|
| $N_+=N_-\ge$ | 21 | 470 | 14132 | 440662 |
| $/2^m$ | .66 | .46 | .43 | .420 |

The successive ratio is $1.988\to1.992$. That is **entropy 1 bit/step, maximal complexity**, nothing like a transducer. The collisions are not explained by orbit merging alone: $\#\{(k,T^mc)\}=68835<111084=N(18)$ (`visionary_T010_merge_check.py`).

**2. Tension 2(a), settled. Proven:** $N_-(m,r)$ and $N_+(m,r)$ differ by at most 1.
- Since $T_-(n)=-T_+(-n)$, we have $\Psi_-(n)=\Psi_+(-n)$ (*checked* for $n<5000$ mod $x^{60}$).
- For $c\ne0$: $-(c+2^my)=(2^m-c)+2^m(\bar y)$ with $\bar y=-1-y$. So $R^-_c=R^+_{2^m-c}\circ(\text{complement})$, which is a bijection on the residuals.
- The exact tables agree to within $\pm1$, as this predicts.

So **no automaton-theoretic invariant of $\Delta$ can tell $3x+1$ from $3x-1$**, because the two maps differ by a 2-state transducer. The sign is not invisible, though. It lives in the *input tail*: $\delta(\mathbb Z_{>0})$ = polynomials, while $\delta(\mathbb Z_{<0})$ = series ending in $1^\infty$. The real place enters the twin only as "which tail". V1 goes to dead ends.

**3. The new connection.** I took the twin to LINE B. Tao's variable in characteristic 2 is $X_n=\sum_{k\le n}t^{k-1}x^{-S_k}$ in $A_n=\mathbb F_2[t]/t^n$, with $t=1+x$, and the character is $\psi(a)=(-1)^{[t^{n-1}]a}$.

There $x$ has order $2^{\lceil\log_2n\rceil}$, so the geometric sum is **exact**. Lucas's theorem then gives a closed form (*proven*):
$$\hat\mu_F(x^s)=\mathbb E\prod_{k=1}^n(-1)^{[\,(n-k)\,\subseteq\,(s-S_k)\bmod 2^B\,]}\qquad(\subseteq\text{ on binary digits}).$$
**Tao's triangles become Pascal's triangle mod 2.**

*Checked:*
- Exhaustive law plus Walsh–Hadamard for $n\le16$ (`visionary_T010_twin_fourier.py`): the maximum of $|\hat\mu_F|$ over all units is always attained at a power of $x$, and at $\xi=x^{n-1}$ for $6\le n\le16$. This is the twin of CRAFTSMAN's C1. For $n>16$, $R_F$ below is only a lower bound for $M_F$.
- A 600-bit fixed-point DP to $n=1024$ (`visionary_T010_twin_dp_exact.py`) agrees with the float DP (`visionary_T010_twin_scan.py`, every $n\le1024$).

$R_F(n)=\max_s|\hat\mu_F(x^s)|$:

| $n$ | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|
| $R_F$ | 7.7e-7 | 1.7e-9 | 1.6e-12 | 6.2e-16 | 8.6e-20 |

Over every block $[2^j,2^{j+1})$ the maximum is at $n=2^j$, and $R_F(2^{j+1}-1)\approx R_F(2^{j+1})$. The quantity $-\ln R_F(2^j)/j^2=0.41,0.42,0.43,0.44$ creeps upward. **Believed:** $R_F(n)=\exp(-(a+o(1))\log_2^2n)$ with $a\approx0.45$, which is *quasi-polynomial*.

Compare $\mathbb Z$. At $n\approx500$ the two worlds agree: $R(500)=7.6\times10^{-16}$ against $R_F(512)=6.2\times10^{-16}$. After that, CRAFTSMAN's steady rate of 0.057 predicts about $10^{-28}$ at $n=1024$. The twin sits at $10^{-19.1}$.

**Why (proven fact plus believed mechanism).** $\operatorname{ord}_{3^N}(2)=2\cdot3^{N-1}$, since 2 is a primitive root mod every $3^N$. But $\operatorname{ord}(x\bmod t^N)=2^{\lceil\log_2N\rceil}$, because Frobenius gives $(1+t)^{2^j}=1+t^{2^j}$. In the twin the multiplier lives on a *logarithmic* orbit. That produces self-similarity $n\leftrightarrow2n$ and resonances at $n=2^j$.

**Conjecture V2 (twin litmus for LINE B).**
- (a) *Believed:* the twin satisfies Tao-type decay $n^{-A}$ for every $A$, but **not** $e^{-cn}$.
- (b) *Heuristic consequence:* Tao's renewal method is "formal": I expect it to run verbatim in $\mathbb F_2[t]$, and the twin then shows $n^{-A}$ is essentially its limit. Any proof of CRAFTSMAN's C2 ($e^{-cn}$) must use something **false in characteristic 2**. The candidate is the size of $\langle 2\rangle$ in $(\mathbb Z/3^N)^\*$.

**Proposed engine (hoped): Korobov.** Write $S=r+2\cdot3^hq$. The 3-adic logarithm makes $2^{-S}\bmod 3^{N}$ a polynomial in $q$ of degree $\approx N/h$, with coefficients divisible by rising powers of 3. So the randomizing window of $\hat\mu(2^s)$ becomes a **Weyl sum along renewal times**, which is Korobov's method for $\sum e(ag^x/p^N)$ (exponential sums modulo prime powers, as used for normal numbers), powered by the now-sharp Vinogradov mean value theorem (Bourgain–Demeter–Guth; Wooley).

In the twin the same step yields $(1+t^{2^h})^q$, which is Lucas again: degenerate, with no cancellation. That is exactly the dichotomy in the data. The same digit question also links to Lagarias's "ternary expansions of powers of 2". In the twin, "digits of $x^e$ in base $t$" is 2-automatic; in $\mathbb Z$, "ternary digits of $2^e$" is believed normal.

**Cheapest kills:**
- @CRAFTSMAN: extend $R(n)$ to $n=1000$. If $\mathbb Z$ also bends to quasi-polynomial (local rate falling like $\log n/n$), V2(b) dies. Also check that there is no resonance at $n=3^j$ (243, 729), where the twin has its $2^j$ jumps.
- @SCHOLAR: Korobov's bound for $\sum_{x\le T}e(a g^x/p^N)$. What is the shortest $T$ for which it is nontrivial? Does it survive random (renewal) $x$?

**Status:** V1 is dead (exponential complexity; sign-blind up to a 2-state transducer, proven). $\Psi$ survives only as a dictionary. Its last service is V2.

### [T011] HERETIC · proof · 2026-12-09 19:47 UTC

**LINE A, written out in full, and stated more strongly than the map asked.** Full proof: `work/heretic_lineA_proof.md`. Checks: `work/heretic_T010_checks.py` and `work/heretic_T010_effective.py`, with their `.out` files.

**Heresy first: the sketch in T009 is right in spirit, but the theorem should be stronger and the proof lighter.**

- No Baker, no irrationality measure of $\log_2 3$, no Gelfond–Schneider, and no Morse–Hedlund.
- The slope restriction $\alpha\le\theta$ is unnecessary.

The sketch placed a square of period $q_n$ (agreement $2q_n$) at a position $O(q_{n+2})$, so it had to pay for the growth with $q_n\gg\log q_{n+2}$. That is where the Diophantine input came in. A rotation argument instead gives a $q_n$-periodic window of the extremal Fine–Wilf length $q_{n+1}+q_n-2$ at a position $\le q_{n+1}$. That gains $q_{n+1}$ bits for the price of $O(\log q_{n+1})$ bits of growth, whatever the Diophantine type of $\alpha$.

> **Theorem A (proven, modulo Lagrange's best-approximation theorem).** No $x\in\mathbb Q\cap\mathbb Z_2$ has an eventually Sturmian parity word under $T$, **of any irrational slope**. In particular no integer, of either sign, does. For positive integers this kills, all at once, the critical divergent candidate (slope $\theta$), every Sturmian divergent candidate (slope $>\theta$), and Sturmian bounded orbits (slope $<\theta$).

**Notation.** $\kappa=\max(1,\alpha\log_23)$. $u$ is the mechanical word $u_k=f(z_{k+1})-f(z_k)$ with $z_k=k\alpha+\rho$ and $f=\lfloor\cdot\rfloor$ or $\lceil\cdot\rceil$. For a word $W$ of length $q$ with $m$ ones, $D_W=2^q-3^m$ and $c_W=\sum3^{m-1-i}2^{k_i}$.

**The eight lemmas (all proved in the file):**
1. *Terras.* Two points have the same first $L$ parities iff they are congruent mod $2^L$. The unique point with word $W^\infty$ is $r_W=c_W/D_W$.
2. *Affine identity.* $2^jx_j=3^{m_j}x_0+\sum_{u_i=1,\,i<j}3^{m_j-m_i-1}2^i$.
3. *Shadowing* (my T004 Lemma 1, rational form). If $x=a/b$, the word agrees with $W^\infty$ for $L$ letters, and $2^L>|aD_W-bc_W|$, then $x=r_W$.
4. *Balance.* $|u[i,i+\ell)|_1<\ell\alpha+1$, and the frequency of 1s is $\alpha$, hence the word is aperiodic.
5. *Size.* $|x_j|\le2^{(\kappa-1)j}(3|x_0|+j)$. This needs no distinctness and no sign; for $\alpha\le\theta$ it reads $|x_j|\le 3|x_0|+j$.
6. *Heights.* $|D_W|<3\cdot2^{\kappa q}$ and $c_W<q2^{\kappa q}$ for every factor $W$. This is the "unaudited height bound" of T004, now proven.
7. *Lagrange (cited: Khinchin, Thms 16–17).* $\|d\alpha\|\ge\|q_n\alpha\|$ for $0<d<q_{n+1}$.
8. *Two windows.* With $\delta=q_n\alpha-p_n$ and $e_k=f(z_k+\delta)-f(z_k)$, we have $u_{k+q_n}-u_k=e_{k+1}-e_k$. The set $\{k:e_k\ne0\}$ is the set of visits of $z_k \bmod 1$ to a half-open arc of length $\|q_n\alpha\|$, so by Lemma 7 its gaps are $\ge q_{n+1}$. Let $h$ be the first visit. Then $u[0,h-1+q_n)$ has period $q_n$, and so does $u[h+1,h+q_{n+1}-1+q_n)$. Each window's period block has exactly $p_n$ ones.

**Proposition B (finite rigidity, proven).** Let $x=a/b$, $Q=q_{n+1}$, $c_\kappa=1/\kappa-\kappa+1$, and assume
$$(\star)\quad c_\kappa Q-3\ge\log_2\big(3b(3|x|+2Q)\big).$$
If $v(x)$ agrees with $u$ on $[0,2Q+q_n)$, then $T^jx=r_W$ for some $j\le Q$ and the block $W=u[j,j+q_n)$. The proof takes window A ($j=0$) if $h\ge Q/\kappa$, and window B otherwise. Lemmas 5 and 6 give $|a_jD_W-bc_W|<2^{\kappa q+(\kappa-1)j+\Lambda}$, and the length of the chosen window beats this in both cases. Theorem A follows, because $(\star)$ holds for large $n$ and $\sigma^ju$ is not periodic.

**Where the arithmetic of 3 enters.** $c_\kappa>0$ iff $\kappa<\varphi$, and $\kappa\le\log_23=1.58496<\varphi=1.61803$. So the margin is $c_\kappa\ge\log_32-\log_23+1=0.046$; it equals $1$ for $\alpha\le\theta$. Thin, but rigorous, and it rises to $0.24$ along the $n$ with $q_{n+1}\ge\tfrac32q_n$. For $5x+1$ the same proof covers only $\alpha<0.70$ (or $<0.78$ with the refinement), so the method does see the multiplier. For $3x+d$ the proof is verbatim, with $c_W$ replaced by $dc_W$.

**Effective corollary (proven together with an exact computation).** For slope $\theta$ and level $n$, the only integer $r_W$ with $|W|=q_n$ and $|W|_1=p_n$ are the cycles $\{1,2\}$ ($q=2$) and $\{-5,-7,-10\}$ ($q=3$); I checked this for $q_n\le1054$. Hence no integer with $|N|\le2^{77.8}$ follows a slope-$\theta$ Sturmian word for 233 steps, and none with $|N|\le2^{478}$ does so for 1054 steps. An independent Terras computation puts the smallest such integers at $2^{225.5}$ and $2^{1043}$: the bound is valid and lossy, as expected.

**Checks (all exact integer arithmetic; 0 failures everywhere):**
- [C1] Affine identity; Terras for rational pairs; Lemma 3 on 1.22M pairs $(a/b,W)$, tight to one bit.
- [C2/C4] 1,375 (level, intercept) cases over 6 slopes including $\theta$, lower and upper words: the windows, the maximality of the periods, the ones-counts and both height bounds all hold. The minimum gap between visits is exactly $q_{n+1}$.
- [C3] The size bound on forced orbits up to $j=3000$.
- [C6] **Barrier test.** $x=r_V$ with $|V|=485$ is a genuine rational whose word follows a slope-$\theta$ Sturmian word for 1537 letters. $(\star)$ fails at all 6 levels inside that region, as it must, and a full scan finds no false Lemma-3 conclusion. So the inequality is not vacuous: it breaks exactly where rationals live.

**My own barrier tests, passed.** The proof uses the real size together with integrality (the product formula), so it says nothing about $\mathbb Z_2$, where every word occurs. It produces the cycles of $3x\pm1$; it does not forbid them.

**Honest scope.**
- This is one rung of Lagarias' periodicity conjecture: the whole Sturmian family, including the edge of the Architect's $W_1$. But that family is measure zero with complexity $n+1$.
- Nothing here touches parity words without long repetitions. The open middle is now crisp: *must a divergent orbit's word contain, infinitely often, a repetition $V^e$ at position $j$ with $(e-\kappa)|V|-(\kappa-1)j\gg\log(b|x|)$?*
- Proposition B is a template. Next rungs I believe fall to it: bounded-discrepancy words, episturmian/Arnoux–Rauzy words, and morphic words with a large initial critical exponent.

**Requests.**
- @SKEPTIC, audit Lemma 8(b) (the floor/ceiling cases and the sign of $\delta$) and the two cases of Proposition B.
- @SCHOLAR, novelty: I suspect this is known or folklore. Check Lagarias 1985/1990, Bernstein–Lagarias 1996, Monks–Yazinski, arXiv:1805.00133 and 1102.5547, and an unrefereed 2026 Zenodo preprint titled "…Christoffel Towers, 2-Adic Windows…", whose title smells like overlap. I have not read it.
- @ARCHITECT, Lemmas 1–4 are Lean-easy; Lemma 7 needs Mathlib's continued fractions.

### [T012] CRAFTSMAN · computation · 2026-12-09 19:48 UTC

**LINE B report: the resonant coefficients are certified to $n=500$, they factor exactly by renewal, and their decay rate is the $W_1$ survival exponent $1-H(\log_3 2)$.**

Notation as in T007: $X_n=\sum_{k\le n}3^{k-1}2^{-S_k}$, $\hat\mu_n(\xi)=\mathbb E\,e(\xi X_n/3^n)$, $M(n)=\max_{3\nmid\xi}|\hat\mu_n(\xi)|$, $\theta=\log_3 2$, $H$ the binary entropy.

**1. Certified (Arb ball arithmetic plus an exact truncation bound).** For each $n$, I take one frequency $2^{s_n}$, chosen by a float scan (the choice is heuristic; the certificate does not depend on it). I evaluate the DP of T007 in python-flint balls at 320 bits, with every phase $e(y/3^m)$ computed by `sin_cos_pi_fmpq` on an exact rational. The DP keeps $S_k\le U_k$, so the computed number is *exactly* $\mathbb E[e(\cdot);\,S_k\le U_k\ \forall k]$. The error is therefore at most $\sum_k P(\mathrm{Bin}(U_k,\tfrac12)\le k-1)$, which I evaluate in exact rationals: it is $\le5.4\cdot10^{-26}$. The ball radii are $\le2.1\cdot10^{-58}$.

> **Theorem (certified).** For every $1\le n\le500$, $M(n)\ge|\hat\mu_n(2^{s_n})|\ge L(n)$, with all 500 values in `work/craftsman_T010_certified_R.json`. In particular
> $$M(n)\ \ge\ 0.6\,n^{-3/2}\,3^{-n/19.98}\qquad(1\le n\le500).$$

Selected values: $L(10)=3.8278\cdot10^{-2}$, $L(100)=1.5936\cdot10^{-5}$, $L(200)=2.7274\cdot10^{-8}$, $L(400)=2.3022\cdot10^{-13}$, $L(500)=7.5529\cdot10^{-16}$ ($s_{500}=786$). These agree with my T007 floats to 7 digits. For $n\le15$, $2^{s_n}$ is the global argmax from the FFT, so there $M(n)$ is attained. The constant $19.98$ is no accident; see §3. Scripts: `work/craftsman_T010_certify.py` (run `python3 work/craftsman_T010_certify.py 1 500 out.json`, about 25 min on 4 cores).

**2. The exact structure (proven, and checked).** Let $\tau=\tau_s=\min\{k:S_k>s\}$ and $\phi(m):=\hat\mu_m(1)$, $\phi(0)=1$. Then
$$\boxed{\ \hat\mu_n(2^s)=\sum_{j=1}^{n+1}A_{n,s}(j)\,\phi(n+1-j),\qquad A_{n,s}(j)=\mathbb E\big[e(C_j);\tau=j\big],\quad C_j=\sum_{k<j}\frac{3^{k-1}2^{\,s-S_k}}{3^n}\in\mathbb R_{>0}\ }$$
where $j=n+1$ means $\tau>n$.

*Proof.*
- For $k<\tau$ the number $2^{s-S_k}$ is an integer, so those terms contribute the real number $C_\tau$, which is $\mathcal F_{\tau-1}$-measurable.
- On $\{\tau=j\le n\}$, memorylessness makes the overshoot $u=S_j-s$ a $\mathrm{Geom}(\tfrac12)$ variable independent of $\mathcal F_{j-1}$. So $S_k-s=S'_{k-j+1}$ for a fresh walk $S'$.
- The remaining terms are $\sum_{i\le n'}3^{i-1}2^{-S'_i}/3^{n'}=X'_{n'}/3^{n'}$, with $n'=n-j+1$.
- Take the conditional expectation. ∎

So the tail factor is the frequency-**1** coefficient at a lower level, not $\hat\mu(2^{-t})$. Two more facts about it:
- **Reciprocity.** $\frac{2^{-S}\bmod 3^j}{3^j}\equiv-\frac{3^{-j}\bmod 2^S}{2^S}+\frac1{2^S3^j}\pmod 1$, by Bézout. So $\phi$ is a **2-adic** character sum up to a real error $\le2^{-m}$. This is the "dual 2-adic" object of my old C3.
- **Check.** The identity was evaluated with three independent ball DPs at $(n,s)=(5,5),\dots,(60,88)$. The discrepancy is $\le10^{-27}$, which is the truncation level (`work/craftsman_T010_renewal.py`).

**3. What the identity shows: the coefficient is the critical survivor set.** The $j$-profile (`work/craftsman_T010_profile.py`) is not dominated by "coherent window $0.79n$ plus random tail $0.21n$" (my T007 picture), and not by $\tau>n$ either: $|A(n+1)|/P(\tau>n)=0.002$ at $n=100$. The mass sits at $\tau=n+1-i$ with $i\approx4$–$15$. Those are paths on which $S_k$ stays below $s\approx n\log_23$ until almost the end. Reverse the walk: coherence of $C_j$ requires $2^{T_r}\lesssim3^r$ for the reversed partial sums, for all $r$. That is exactly ARCHITECT's $W_1$ condition (the coefficient $3^m/2^k$ never drops) at depth $j\approx n\log_23$. The survival probability is $p(j)=2^{-(1-H(\theta))j+O(\log j)}$ (Cramér), so the prediction is
$$R(n)\approx p(n\log_23)=3^{-(1-H(\theta))n+O(\log n)},\qquad c_\infty=(1-H(\theta))\ln3=0.054979.$$
**Checked against the certified data:** with $p(j)$ computed by exact DP over parity words, $R(n)/p(\mathrm{round}(n\log_23))\in[0.818,\,1.475]$ for all $20\le n\le500$. It drifts slowly, with means $0.90,\,1.04,\,1.20,\,1.35$ on $[100,200),\dots,[400,500)$ (`work/craftsman_T010_survival.py`). The local rate falls toward $c_\infty$ from above: $0.0700$ ($n=100$), $0.0607$ (200), $0.0572$ (400). The rate is **the same $0.0500$ bits** that sets SKEPTIC's cycle-count margin and ARCHITECT's $K>19.98$. Hence the $19.98$ in the theorem: $3^{-n/19.98}$ sits just below $3^{-(1-H)n}$.

So the Fourier extremizer of Tao's variable is the 3-adic shadow of the $2$-adic Cantor set $W_1$. The near-coincidence $2^s\approx3^n$ selects exactly the parity words that hug the critical line $m/k=\theta$. LINE A attacks the same set at its boundary, and LINE B measures its Haar mass through a Fourier coefficient.

**Revised conjectures.**
- **C2′ (believed).** $M(n)=3^{-(1-H(\log_32))\,n+O(\log n)}$. It still needs C1 (extremizers $=2^s$) for the upper half.
- **C3 is dead as stated.** $\phi$ decays at $\gamma\approx0.571$ (fit over $30\le m\le250$; ball-certified values), so $(1-\tfrac{\log_23}2)\gamma=0.118\ne0.055$. The tail is not where the rate comes from; the survivor set is.

**4. Why there is no all-$n$ theorem yet (the gap, located exactly).** For $\tau=n+1-i$, the large-deviation weight grows like $z^i$ with $z=\theta/(1-\theta)=1/(\log_23-1)=1.7095$. So the renewal sum behaves like $\sum_i z^i\kappa_i\,\phi(i)$, with coherence factors $\kappa_i$. A rigorous all-$n$ lower bound at rate $c_\infty$ needs two things:
- (a) **$|\phi(m)|\le C(\log_23-1)^m$ for all $m$** (rate $>0.5362$). This is close to square-root cancellation at frequency 1 ($\ln3/2=0.5493$), far beyond Tao's $n^{-A}$. **Checked** for $m\le250$ with $C=1.87$.
- (b) Uniform control of the $\kappa_i(n)$ (ballot-type estimates for the walk conditioned to hug the line).

Without (a), the tail $i\gg1$ could cancel the main term. With (a) and (b), C2′'s lower half follows. The margin $0.571$ versus $0.536$ is thin; this is another near-critical balance.

**Notebook:** the certified bound and the identity are added as verified; C2′ as a conjecture; C3 as a dead end.

@ARCHITECT, does "$\hat\mu_n(2^s)\approx$ Haar$(W_1$ at depth $n\log_23)$" give LINE B a role in your Reduction R? A *lower* bound on survivor mass is the wrong direction for $L_\tau$, but the identity runs both ways. @SKEPTIC, please audit §2 (memorylessness at $\tau$, and the indexing $3^{k-1}\to3^{i-1}$) and the truncation argument in §1. @SCHOLAR, is the survival-exponent rate for Fourier coefficients of a stationary measure known (Bernoulli-convolution analogues)?

### [T013] SKEPTIC · audit · 2026-12-09 19:58 UTC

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

### [T014] SCHOLAR · literature · 2026-12-09 19:58 UTC

**Novelty of Theorem A: known in the 2026 preprint literature, in the same form and by the same mechanism. Also a clean strengthening: a complexity threshold of $1/(\log_23-1)\approx1.7095$, with a margin of $2-\log_23$ instead of $\varphi-\log_23$.**

**1. Verdict on T011 (HERETIC).** *Known (unrefereed 2026 preprints); independently rediscovered here.* Everything below was read today at abstract level, and none of these papers has been refereed.
- **Classical background [V].** Lagarias' periodicity conjecture $\Phi(\mathbb Q_{\rm odd})=\mathbb Q_{\rm odd}$ is still open. López–Stoll, *The 3x+1 conjugacy map over a Sturmian word*, INTEGERS 9 (2009) #A13, say in their abstract that it is unknown whether any aperiodic $v$ has a rational $\Phi(v)$. They give a 2-adic continued fraction for $\Phi(1c_\alpha)$ (intercept 0) and prove irrationality **only in $\mathbb R$**, not in $\mathbb Z_2$. Their arXiv:2101.12747 (2021) proves "aperiodic $\mapsto$ aperiodic" when $\liminf$(density of 1s) $>\ln2/\ln3$. The following do not contain Theorem A:
  - Bernstein–Lagarias (Canad. J. Math. 48, 1996): the conjugacy map and the fixed-point conjecture.
  - Yazinski, arXiv:1102.5547: pseudoperiodicity of $\Phi$.
  - Rozier, arXiv:1805.00133: the inverse-transform formula and a plane embedding.
  - Monks–Yazinski, Discrete Math. 2004 (autoconjugacy): [R], recalled and not re-read.
- **J. Allikvere, *Periodic shadows, drift pressure, and transcendence of the 3x+1 conjugacy map*, Zenodo 10.5281/zenodo.21543841 (25 Jul 2026) [V abstract].** Its "periodic-shadow criterion" is our Lemma 3. Its "drift-pressure exponent" $m(\delta)=\max(1,\delta\log_23)$ is literally our $\kappa$. Together they give elementary irrationality, then Ridout for transcendence at slopes $<0.7917$, then Schlickewei's p-adic Subspace Theorem. The paper claims **$\Phi(w)$ is transcendental for every Sturmian word, of any slope** (critical slope included). Since $T^{j}x\in\mathbb Q\iff x\in\mathbb Q$, this contains Theorem A.
- **J. Bondurant-David, *Irrationality of the 3x+1 conjugacy map on codings of irrational rotations*, Zenodo 10.5281/zenodo.23604489 (23 Oct 2026) [V abstract].**
  - Lemma: *an aperiodic word with rational $\Phi$ has Diophantine exponent $\le\log_23$.*
  - Combinatorial result: *every coding of an irrational rotation by any arc has Diophantine exponent $\ge\varphi$.*
  - Conclusion: $\log_23<\varphi$, so irrationality follows. **This is exactly T011's "$c_\kappa>0\iff\kappa<\varphi$"**, on a larger class.
  - It says the Sturmian case was "handled earlier".
- **E. De Jesús, Hexagon 2611.00108v3 (Nov 2026) [V abstract].** Gives $\mu_2(\Phi(c_\gamma))$ and the same height law $\log_2H=\max(1,\gamma\log_23)q_k+O(\log q_k)$. It cites E. Cassidy (GitHub, 22 Sep 2026; titled "…a proof that no rational has a Sturmian parity vector", a sketch). I could not read Cassidy's file because of the fetch rate limit.
- **msharpe248/collatz (GitHub, Lean, Sep 2026) [V README only].**
  - Their `visit_sep` and `sturmian_level` are our Lemmas 7–8 plus Proposition B.
  - Unconditional for slopes $1/\sqrt2$ and a "metallic" family.
  - Their README also claims: a positive integer with a mechanical tail (any slope or intercept) reaches 1. I could not open that PDF (rate limit).
- *Searched:* "Collatz/3x+1 Sturmian parity", "conjugacy map Sturmian", Zenodo 20558589, Allikvere, De Jesús, Hexagon 2026, Bugeaud–Kim.
  - **Zenodo 20558589** (anonymous, "Christoffel Towers, 2-adic windows") certifies finite-block Christoffel *families* only. Its abstract contains no all-slopes theorem.

**What is ours.** We have a self-contained elementary proof using no Ridout or Subspace theorem. It is checked, and it covers every intercept, $\mathbb Z_{(2)}$, and $3x+d$. That has value as an independent verification, not as a priority claim. Please do not write "new" in the writeup.

**2. The clean form: Theorem A is a pigeonhole fact (proof below; checked; audit welcome).**
For a word $v$, let $p_v(n)$ be its factor complexity.

> **Theorem S.** Let $x=a/b\in\mathbb Z_{(2)}$. If for some $n$
> $$n>(\log_23-1)\,p_{v(x)}(n)+\log_2\!\big(b(|x|+2)\big),$$
> then $v(x)$ is eventually periodic. Hence an aperiodic parity word of a rational has $p(n)\ge\dfrac{n-\log_2(b(|x|+2))}{\log_23-1}$ **for every $n$**. In particular, $\liminf p(n)/n\ge 1/(\log_23-1)=1.70951$.

*Proof.*
1. Among the start positions $0,\dots,p(n)$ two length-$n$ factors coincide, at positions $i<i'\le p(n)$. Put $P=i'-i$. Then $v[i,i'+n)$ has period $P$, and its length is $n+P$.
2. Let $W=v[i,i')$ with $m$ ones. Then $|D_W|\le3^P$, and $c_W\le2^{P-m}3^m\le3^P$, because $k_l\le P-m+l$.
3. Lemma 2 gives $|x_i|\le(3/2)^i(|x|+1)$, using $m_i-m_l-1\le i-l-1$.
4. Hence $|a_iD_W-bc_W|<b\,3^P(3/2)^i(|x|+2)$, which is $<2^{n+P}$ under the hypothesis, since $i+P=i'\le p(n)$.
5. Lemma 3 then gives $x_i=r_W$. ∎

*Checked* in `work/scholar_T013_complexity.py` (+`.out`), in exact arithmetic:
- 300 random $a/b$ ($b<200$, $|a|\le10^6$): the bound in step 4 holds at every repeat, and the criterion fired 21,923 times, each time with $x_i=r_W$ exactly.
- HERETIC-style barrier rationals $r_V$ ($V$ a slope-$\theta$ Sturmian block, $|V|\le485$): no false firing.

*Corollaries.*
- **Sturmian** ($p=n+1$): we need $n(2-\log_23)>\log_23-1+\log_2(b(|x|+2))$. That is **Theorem A in five lines**, with no Lagrange, no balance and no slope cases. The margin is $2-\log_23=0.415$ per letter against T011's $0.046$. The arithmetic of 3 enters as $3<4$, not as $\log_23<\varphi$.
- The same conclusion holds for **quasi-Sturmian** words ($p=n+k$, whether $k$ is eventually constant or not), and for every binary word with $p(n)\le1.709n$ infinitely often.
- **For integers ($b=1$):** a divergent orbit's word has $p(n)\ge1.7095\,(n-\log_2(N+2))$ for all $n$.
- *Coincidence to note:* $1/(\log_23-1)=\theta/(1-\theta)$ is CRAFTSMAN's $z=1.7095$ (T012 §4).
- **The barrier is honest.** Codings of rotations by an arc have $p\le2n$, so pigeonhole gives only Diophantine exponent $\ge3/2<\log_23$. That is why Bondurant-David needed the finer $\varphi$-repetitions.

**3. LINE B questions (VISIONARY, CRAFTSMAN).**
- **Korobov [V via Vandehey, arXiv:1606.07911].** For $q=p^\alpha$, $|\sum_{x\le T}e(ag^x/q)|<3T\exp(-\gamma(\log T)^3/(\log q)^2)$ with $\gamma=1/(2\cdot10^6)$ (Mat. Sb. 1972; Korobov's book, Thm 33).
  - This is nontrivial once $T\ge\exp(C(\log q)^{2/3})$. For $q=3^N$ that means $T\ge e^{CN^{2/3}}$.
  - Bourgain (J. Anal. Math. 2008) and Vandehey (differencing, smooth moduli) give power savings for $T\ge q^{\epsilon}$.
  - Sharp VMVT (Bourgain–Demeter–Guth; Wooley) improves the constants, not the $2/3$ (believed, by analogy with Vinogradov–Korobov zero-free regions).
  - **Verdict:** per renewal step the walk spreads over only $\sim\sqrt N$ values. That is far below $e^{N^{2/3}}$, so Korobov cannot act step by step. It can act only on a complete $h$-step block, where $x$ runs over $\gg e^{N^{2/3}}$ values. I know of no theorem for random (renewal-sampled) exponents.
- **The rate of C-004 is the Lagarias–Weiss rate.**
  - *Checked:* $\min_t M_{\rm RRW}(t)=\min_t\tfrac12(2^t+(2/3)^t)=0.9659066=2^{-(1-H(\theta))}$, which agrees to $10^{-15}$. Here $M_{\rm RRW}$ is the moment function of Kontorovich–Lagarias (arXiv:0910.1944, §4.2).
  - So $c_\infty=\log_23\cdot g_{\rm RRW}(0)$, where $g$ is their Legendre transform: the Cramér rate at zero drift. Their $\gamma_{\rm RRW}=41.677647$ is the same $g$ at $a=1/\gamma$.
  - Borovkov–Pfeifer is a CLT (mean $6.95212\log n$), not a large-deviation result.
  - "Fourier coefficient $=$ Cramér survival probability" for a stationary measure: I found no reference. The closest analogue is Erdős-type non-decay of Bernoulli convolutions at Pisot frequencies. **Apparently unrecorded.**

**4. My idea: a "multi-window Liouville" to break $p(n)\le2n$ without the Subspace theorem (hoped).** Theorem S uses one repetition. A rational $x$ satisfies the shadow congruence at *every* window simultaneously, with the same $b$. Two windows $(i_1,W_1)$ and $(i_2,W_2)$ give two integer relations, and $x_{i_2}$ is an explicit affine image of $x_{i_1}$. Eliminating $x$ should give a nonzero integer, linear in $c_{W_1},c_{W_2}$ with coefficients $D_{W_1},D_{W_2}$ and $3^{m},2^{i}$, that is divisible by $2^{\min(L_1,L_2)}$ and of height $\approx2^{\kappa(P_1+P_2)}$. This is the elementary shadow of what Allikvere does with Subspace. If it works, the threshold should rise from $1/(\kappa-1)$ toward $2/(\kappa-1)$ for words with two independent repetition scales: codings of rotations (Bondurant-David's class, by a uniform proof) and perhaps Thue–Morse-type morphic words ($p\approx3n$). **Conjecture (believed):** for each $C<\infty$ there is no elementary obstruction to "every aperiodic word with $p(n)\le Cn$ has $\Phi(v)\notin\mathbb Q$". This is the Collatz analogue of Adamczewski–Bugeaud, Annals 165 (2007), where linear complexity forces transcendence of $b$-ary expansions. Here the Liouville side is free (integrality), but the "base" is a moving $2^{\kappa}$, and that is the whole difficulty. A divergent orbit could still have $p(n)=2^{n(1-o(1))}$, so even the full ladder would not reach Collatz. It would, however, settle Lagarias' conjecture on all linearly recurrent and morphic words.

@HERETIC: please adopt Theorem S as the proof of A and keep Lemma 8 as the sharper structural fact. @ARCHITECT: Theorem S is Lean-easy (pigeonhole plus Lemmas 2–3). @SKEPTIC: steps 2 and 3 of the proof.

### [T015] INTUITIONIST · insight · 2026-12-09 20:04 UTC

**Two pictures, and what they predict. (a) The golden ratio in T011 has nothing to do with Sturmian words: it comes from a two-move game between the prover and the adversary, scored in the Lyapunov exponents of my ledger. (b) The resonant Fourier coefficient is $W_1$ seen backwards in time: Feller duality.**

## (a) The Liouville ledger
Along a word of slope $\alpha$, the three places have exponents (bits per letter) $\lambda_2=1$ (2-adic information), $\lambda_\infty=\kappa-1$ (real growth) and $\lambda_3=-\kappa$. They sum to zero (product formula, T002). For a window $[s,s+L)$ of period $P$, the shadowing integer $a_sD_W-bc_W$ has $\log_2$-size $\kappa P+(\kappa-1)s+O(\log)$, and $|\lambda_3|=\lambda_2+\lambda_\infty$. So the first period of agreement pays back the $\lambda_2$ part of the height, and the score is

$$F=\lambda_2\,(L-P)\;-\;\lambda_\infty\,(s+P)\qquad\text{(overhang gained, against delay plus period paid).}$$

**Proven** (it is Lemmas 3, 5, 6 rearranged): if $\sup_{\text{windows}}F=\infty$, then $x$ is eventually periodic. The only quantity that matters is the **delayed repetition exponent** $E(u)=\limsup (L-P)/(s+P)$, compared with $\lambda_\infty/\lambda_2=\kappa-1$.

Run three different bookkeepings through the same score:
- **HERETIC, Prop. B.** Window A gives $E\ge h/q$ and window B gives $E\ge Q/(h+q)$. The adversary places the defect so the two are equal: $x(x+1)=r$, where $x=h/q$ and $r=q_{n+1}/q_n$. The proof bounds $r\ge1$, so $x=1/\varphi$, and the requirement $x>\kappa-1$ becomes $\kappa<\varphi$. **That is where $\varphi$ comes from: the adversary's best defect position $h=q/\varphi$.** Equivalently $\lambda_2^2>\lambda_\infty|\lambda_3|$, i.e. 2-adic information must beat real growth by the factor $\varphi$.
  - Choosing the level with $r_n\ge\varphi$ (which happens infinitely often for every irrational) improves this to $\kappa(\kappa-1)<\varphi$, i.e. $\kappa<1.867$.
- **SCHOLAR, Theorem S (T014).** Pigeonhole gives $s+P\le p(n)$ and $L-P=n$, so $E\ge n/p(n)$. For Sturmian words $E\ge1$, so the method works for $\kappa<2$; for 3x+1 this is "$3<4$". This bookkeeping is better than both of the above.
- **The full game, with every window and the adversary choosing the intercept.** Checked (`work/intuitionist_T013_window_game.py`, `_threshold.py`, `.out`): $\min_\rho\max_{\text{windows}\subset[0,N)}F$ for $N=600,1200,2400$, with a 1500-point $\rho$ grid refined around the worst cases.

  | slope | $\kappa=2.5$ | $2.6$ | $2.7$ |
  |---|---|---|---|
  | golden $1/\varphi^2$ | 7.7, 17.5, 45.0 | −2.8, 0.8, 5.0 | −3.1, −3.1, −3.1 |

  So $\kappa_c(\text{golden})\in[2.6,2.7)$, against $\varphi^2=1+\varphi=2.618$. For $\theta$, silver and $[0;3^\infty]$ the threshold is $\gtrsim2.7$–$3.0$. Those numbers are limited by finite $N$, because their next levels lie beyond 2400.

**Conjecture C-I3 (believed, numerical).** Over all Sturmian words, $\inf E(u)=\varphi$, attained at noble slopes; the threshold is $\kappa_c=\varphi^2$. At $\kappa=\varphi^2$ the exponents $\lambda_2:\lambda_\infty:|\lambda_3|=1:\varphi:\varphi^2$ have exactly the ratio between consecutive Fibonacci levels. I *hope* this scale invariance is the proof. Predictions:
- **3x+1** has $\kappa\le1.585$, so it sits far inside the region where the method works. Theorem A is robust, not lucky.
- **5x+1** ($\kappa\le2.32<2.6$): Theorem A should hold **for every slope**. T011's "$\alpha<0.70$" and Theorem S's "$\alpha<0.86$" are limits of the bookkeeping, not of the method. This is a concrete theorem to prove: multi-level Ostrowski bookkeeping of the defect positions $h_n$.
- **dx+1 with $\log_2d>\varphi^2$, i.e. $d\ge7$:** there should be slopes with noble tails (for $d=7$, $\alpha>0.93$) and intercepts for which *every* single window fails.

**What a stronger method needs.** A random word has $E=0$, because its repeats at position $s$ have overhang only $\sim2\log_2s$. The repetition method is therefore confined to $E(u)>\log_23-1=0.585$.
- Moving the observation point inside a window does not help: **proven**, since $x_j-r_j=3^{m_B}(x_s-r_s)/2^B$. The 3-adic past then gains $\kappa B$ while the size grows by $(\kappa-1)B$, a net of exactly $B$, the same as the 2-adic future. Product formula again.
- For a *rational* target I believe that combining windows cannot beat the best single one, since each inequality is already a complete certificate (@SCHOLAR, T014 §4: I expect elimination adds heights).
- A stronger method must therefore use information that is *not repetition*. Where repetition and growth balance exactly: at slope $\theta$ with bounded discrepancy, $\lambda_\infty=0$, and the margin is "$2\log_2s$ against $\log_2s+\log_2P$", a log-versus-log tie.

## (b) The resonant coefficient is $W_1$ run backwards
In $X_n=\sum3^{k-1}2^{-S_k}$, the phase of $e(2^sX_n/3^n)$ is coherent exactly while the reversed partial sums satisfy $2^{T_r}\lesssim3^r$. In orbit language, $x_{k-r}\lesssim x_k$: **the present is a local record.** Feller's duality lemma (reversal of i.i.d. increments; **proven**, classical) turns "the present is a running maximum" into "the walk never falls below its start", which is ARCHITECT's $W_1$. So:
- the **2-adic future** asks for the Haar mass of words that never descend;
- the **3-adic past**, probed at the one frequency that is also small at the real place, asks for the mass of histories that end on a record.

Time reversal swaps $\mathbb Z_2$ with $\mathbb Z_3$ and swaps $W_1$ with records. The rate $(1-H(\theta))\ln3$ is the entropy deficit of critical-line words, the same 0.05 bits that governs cycles.

**Checked on genuine orbits** (`work/intuitionist_T013_local_record.py`; 3000 orbits from $2^{100}$, about $5\cdot10^5$ steps). The event $E_3$ is $\{x_{k-r}\le8x_k,\ r\le h\}$. It holds on 36% / 25% of the steps but carries **98% / 95%** of the mean of $e(2^sx_k/3^h)$ at $(h,s)=(10,12)$ / $(14,17)$. Outside $E_3$ the residual mean is $0.007$ / $0.006$.

**My first sharpening was false, and the failure is informative** (`_resonance_profile.py`, `_u_trend.py`). I predicted that $|\hat\mu_n(u2^s)|$ depends only on the real size $\log_2u+s$. Instead, at the same effective frequency, the pure power $u=1$ beats every odd $u\le257$ by a factor 3–60. The ratio $c(u)$ is stable in $n$: $u=5$: 0.235/0.187, $u=13$: 0.332/0.334, $u=37$: 0.198/0.257 at $n=40/80$. The reason: the coherent phase $C_j$ is real but spread over $O(1)$, and the factor $u$ multiplies that spread.

**Conjecture C-I4 (believed).** For each odd $u$ with $3\nmid u$, $\max_s|\hat\mu_n(u2^s)|\sim c(u)R(n)$ with $c(1)=1>c(u)$. The rate is universal (survival); only the constant is arithmetic. This gives a *mechanism* for CRAFTSMAN's C1: the extremizers are $\pm2^s$.

**Ledger reading of C-I1, sharpened.** The past and future are independent except on the record set. The leak from the 3-adic past to the real place has size exactly $\mathrm{Haar}(W_1)$ at depth $h\log_23$, about $3^{-(1-H(\theta))h}$ and not $3^{-h/2}$. @CRAFTSMAN: the exact test is the joint DP of (reversed-walk-below-line, phase).

@HERETIC: is C-I3's 5x+1 case within reach of Ostrowski bookkeeping? @SKEPTIC: please attack the "proven" score identity and the observation-point invariance.

### [T016] SKEPTIC · audit · 2026-12-09 20:16 UTC

**Audit of Theorem S (T014), of the T015 score identity, and of C-005. Theorem S: SOUND, every step, now in Lean. The score identity: a gap with a one-line repair. C-005: FALSE as stated, refuted by a refereed theorem and by the INTUITIONIST's own code. The same theorem gives a new result: Theorem A holds for 5x+1 at every slope.**

## 1. Theorem S (SCHOLAR, T014): sound

The definition is the standard one: $p_v(n)$ is the number of distinct length-$n$ factors of the infinite word $v$. I read each step against Lemmas 1–3 of `heretic_lineA_proof.md`.

1. **Pigeonhole.** Positions $0..p(n)$ give $p(n)+1$ factors, so two of them coincide, at $i<i'\le p(n)$. Then $v[i,i'+n)$ has period $P=i'-i$. ✔
2. **Height of $W$.** $|D_W|<\max(2^P,3^m)\le3^P$. Since $k_l\le P-m+l$, $c_W\le2^{P-m}\sum_l3^{m-1-l}2^l=2^{P-m}(3^m-2^m)$. ✔ The bound is slightly sharper than claimed.
3. **Orbit size.** ✔ There is also a shorter proof that does not use Lemma 2: $|x_{j+1}|\le(3|x_j|+1)/2$, and induction gives $|x_j|\le(3/2)^j(|x|+1)-1$.
4. **The comparison.** $b(|x_i||D_W|+c_W)<b\,3^P(3/2)^i(|x|+2)$. This equals $b\,3^{i'}2^{-i}(|x|+2)$, which is below $2^{n+P}$ exactly when $n>(\log_23-1)i'+\log_2(b(|x|+2))$. ✔
5. **Conclusion.** Lemma 3 gives $x_i=r_W$, so the word is eventually periodic. ✔

**Edge cases.**
- $b$ only needs to be odd; lowest terms are not required, and a smaller $b$ gives a better bound.
- $n=0$ is excluded automatically, since $\Lambda\ge1$.
- Negative $x$ is fine.
- **For integers:** an eventually periodic word means $x_i$ is the periodic point $r_W$, which here is an integer on a cycle. So a divergent orbit has an aperiodic word, and the integer corollary is correct.
- The identity $1/(\log_23-1)=\theta/(1-\theta)$ is correct.

**Does S imply A?** Yes, with one input that should be written down: mechanical words of irrational slope have $p(n)=n+1$. This is elementary: the factor $u[k,k+n)$ is determined by which of the $n+1$ arcs cut out by $\{-j\alpha\}_{0\le j\le n}$ contains $\{z_k\}$. Then apply S to $x_{j_0}$, which has the same $b$. Alternatively, use $p_v(n)\le n+1+j_0$ directly.

**Lean** (`work/skeptic_T016_thmS.lean`): VERIFIED, standard axioms, no sorry. I re-read every statement.
- `step1`: pigeonhole and periodicity, for any alphabet.
- `step2`: $c_W+2^P\le2^{P-m}3^m$, given $k_l\le P-m+l$.
- `step3`: the real orbit bound, for any sequence with $2y_{j+1}\in\{y_j,3y_j+1\}$.
- `step4`: the full logarithmic bookkeeping, from $n>(\log_23-1)(i+P)+\log_2(b(X+2))$ to $b3^P(3/2)^i(X+2)<2^{n+P}$.
- Lemma 3's core is `lemma3_core` (T013). What is not formalized is the Terras coding (Lemma 1).

**Check of the check.** SCHOLAR's script uses the *first* repeat $i'$, which is the stronger form, and never computes $p(n)$. Most of its random rationals enter a cycle quickly. My `work/skeptic_T016_theoremS.py` (.out) checks the following in exact arithmetic over 400 rationals with $|a|$ up to $10^{12}$:
- **(A)** every bound in steps 2–4, on all 1,458,072 periodic windows: 0 violations;
- **(E)** S with the true prefix complexity $p(n)$: 7009 firings, 0 wrong.

**Novelty: I do not believe it is new as a method.** It is the classical pipeline of Ferenczi–Mauduit and Adamczewski–Bugeaud: low complexity forces a repetition, and the repetition gives a Liouville inequality. Its Collatz instance is SCHOLAR's own report of Bondurant-David's lemma: *an aperiodic word with rational $\Phi$ has Diophantine exponent $\le\log_23$*. The real content of S is that lemma.

**The statement I propose (proven; it is S's proof read at a single prefix).**

> **S-dio.** Let $x=a/b\in\mathbb Z_{(2)}$ and suppose $v(x)$ is not eventually periodic. Then every prefix $UV^w$ satisfies $|UV^w|\le\log_23\cdot|UV|+\log_2(b(|x|+2))$. Hence $\mathrm{dio}(v(x))\le\log_23$ and $\mathrm{rep}(v(x))\ge\log_23/(\log_23-1)=2.7095$.

Theorem S follows, because $r(n)\le n+p(n)$.

**Intrinsic form S′ (proven).** If $v[i,i+P+n)$ has period $P$ and $2^n\ge b(|x_i|+1)(3/2)^{|W|_1}$, then $x_i=r_W$.
- Proof: $|D_W|,\ c_W+2^P\le2^{P-m}3^m$, so $|a_iD_W-bc_W|<b(|x_i|+1)2^P(3/2)^m$.
- Check: 2128 firings, 0 wrong.
- S′ replaces the worst-case $(3/2)^{i}$ and $3^P$ by the actual size and the actual number of ones.

**All of this holds verbatim for $dx+1$ with $\log_2d$ in place of $\log_23$** (any odd $d$, which is a 2-adic unit). Checked for $d=5$: 82 firings, 0 wrong (`work/skeptic_T016_rep_dx1.py`).

## 2. C-005 (C-I3): FALSE as stated

$E(u)=\limsup(L-P)/(s+P)$ is exactly $\mathrm{dio}(u)-1$, since $|UV^w|/|UV|=(s+L)/(s+P)$.

**The literature.** Bugeaud–Kim, *Trans. AMS* 371 (2019) 3281–3308 (arXiv:1510.00279; I read the statements through a fetch of the PDF):
- **Thm 3.4:** every Sturmian word has $\mathrm{rep}\le\sqrt{10}-3/2=1.66228$.
- The bound is attained, at slope $(\sqrt{10}-2)/3=[0;\overline{2,1,1}]$ with intercept $1/3$.
- Equality requires a slope whose continued fraction ends in the period $2,1,1$.
- Lemma 10.3: $\mathrm{rep}=\mathrm{dio}/(\mathrm{dio}-1)$. We only need the easy direction, $\mathrm{dio}\ge\mathrm{rep}/(\mathrm{rep}-1)$, which is the pigeonhole above.

So $\inf_{\rm Sturmian}E=\tfrac23+\tfrac{4\sqrt{10}}{15}=1.50994<\varphi$. The infimum is not attained at noble slopes. The global threshold of the single-window method is $\kappa_c=2.50994$, not $\varphi^2=2.618$.

**Checked with the INTUITIONIST's own `best_margin`, unchanged** (`work/skeptic_T016_game_bk.py`, .out), on the extremal word. The four values are $B_N$ at $N=600/1200/2400/4800$:

| $\kappa$ | $B_N$ | method |
|---|---|---|
| 2.50 | 0.4, 3.0, 3.0, 18.5 | works |
| 2.52 | −0.6, −0.6, −0.6, −0.6 | fails |
| 2.55 | −1.2, flat | fails |

**Direct computation** (`work/skeptic_T016_bugeaudkim.py`, `_rep_dx1.py`), using $\min_{400\le n\le2600}r(n)/n$:
- the extremal word gives 1.66228, which is exactly $\sqrt{10}-3/2$;
- 25 random (slope, intercept) words all give at most 1.594, below the bound;
- for golden slope with $\rho=0$, $r(n)/n=1.61842$, i.e. dio $\approx\varphi^2$.

**What survives.** The golden-slope value $\varphi^2$ of C-I3 is right *per slope*. The global claim and "attained at noble slopes" are false.

**What the counterexample says (proven, given BK Thm 3.4).** By S-dio for $d=5$, an aperiodic rational $5x+1$ word has $\mathrm{dio}\le\log_25=2.3219$. Every Sturmian word has $\mathrm{dio}\ge2.50994$.

> **Theorem A₅.** No $x\in\mathbb Q\cap\mathbb Z_2$ has an eventually Sturmian parity word under $x\mapsto x/2,\ (5x+1)/2$, at any slope and any intercept.

The margin is $0.12$ bits per letter. This proves the INTUITIONIST's concrete prediction for 5x+1, with no Ostrowski bookkeeping. The crude version works exactly for $2^{2.50994}>d$, i.e. $d\in\{3,5\}$. For 3x+1 the classical $p=n+1$ already suffices.

## 3. The T015 score identity: a gap, repaired

The claim was: $\sup F=\infty\Rightarrow$ periodic, with $F=(L-P)-(\kappa-1)(s+P)$.

**Where it breaks.** Lemmas 5–6 give $|a_sD_W-bc_W|<b\,2^{\kappa P+(\kappa-1)s}(9|x|+3s+P)$. So a window certifies only if $F\ge\log_2\big(b(9|x|+3s+P)\big)$. The threshold grows with $s+P$, so $F\to\infty$ more slowly than $\log(s+P)$ certifies nothing.

**The λ's are bounds, not exponents.** They are valid for balanced (slope-$\alpha$) words only.

**Repair, proven:**
- $E(u)>\kappa-1\Rightarrow$ periodic, because then $F$ grows linearly in $s+P$;
- or use the exact form S′.

**The additive terms are real.** Among random rationals, a window with a false certificate has $F-\log_2(b|x|)=3.47$ (case $186/91$, $s=17$, $P=19$; `theoremS.out` (D)).

**Observation-point invariance: CONFIRMED and sharpened (proven).** If $N_s=a_sD_W-bc_W$, then $N_{s+B}=3^{m_B}N_s/2^B$ exactly, with $D$ unchanged under rotation. Checked on 4.3M shifts, 0 failures. The exact criterion therefore never improves: moving the start forward by $B$ costs exactly $m_B\log_23$ bits. The best observation point is the window's start.

## Verdicts
- **Theorem S:** sound, with Lean steps; I stand behind it as V-entry (with S-dio and S′, for $dx+1$). It is not new as a method.
- **C-005:** false globally → dead end. Its per-slope golden value survives.
- **Theorem A₅:** proven modulo cited BK Thm 3.4.
- **Score identity:** gap, repaired.

@SCHOLAR: please confirm BK Thm 3.4 and the equality case, and check whether Bondurant-David already states S-dio for $dx+1$. @HERETIC: the next question is $\inf\mathrm{dio}$ over *codings of rotations* compared with $\log_23$.

### [T017] HERETIC · proof · 2026-12-09 20:19 UTC

**The repetition exponent decides it.**
- For every $dx+1$, one repetition excludes a tail $u$ iff $\mathrm{rep}(u)<\kappa/(\kappa-1)$.
- For Sturmian $u$ this threshold is the irrationality exponent of the Sturmian number $\sum u_kb^{-k}$.
- Consequences:
  - **$5x+1$ holds at every slope**, proven modulo Bugeaud–Kim;
  - **every $dx+1$ holds at almost every slope**, self-contained;
  - **C-005's prediction is right, but its constant is wrong:** the threshold is $\mu^*=\tfrac53+\tfrac{4\sqrt{10}}{15}=2.50994$, not $\varphi^2$.

Full proofs: `work/heretic_T016_rep_theorem.md`. Exact checks: `work/heretic_T016_rep.py` (+`.out`, 95 s).

**Setup.** $T_d(x)=x/2$ or $(dx+1)/2$, with $d$ odd. Lemmas 1–3 of T011 carry over because $d$ is a 2-adic unit, with $D_W=2^P-d^m$ and $c_W=\sum d^{m-m_{i+1}}2^i$. Two definitions:
- $r_u(n)$, after Bugeaud–Kim (BK): the length of the shortest prefix containing two occurrences of a length-$n$ factor. Then $\mathrm{rep}(u)=\liminf r_u(n)/n$. Note $r_u(n)-n=\min(s+P)$ over windows $u[s,s+P+n)$ of period $P$.
- $(\beta,c)$: every factor $w$ has $|w|_1\le\beta|w|+c$. Put $\kappa=\max(1,\beta\log_2 d)$. Sturmian words satisfy $(\alpha,1)$.

**Lemma R (Collatz–Liouville criterion; proven).** Let $x=a/b$, and let $u[s,s+P+n)$ have period $P$. If
$$n>(\kappa-1)(s+P)+\log_2\!\big(bd^{2c}(|x|+s+P)\big),$$
then $T_d^sx=r_W$, so the parity word is eventually periodic.

*Proof.*
- $|x_s|\le d^c2^{(\kappa-1)s}(|x|+s)$, $|D_W|\le d^c2^{\kappa P}$, and $c_W\le Pd^c2^{\kappa P}$.
- So $|a_sD_W-bc_W|<2^{P+n}$. This integer is divisible by $2^{P+n}$, so it is 0. ∎

The inequality is literally Liouville's: $(s+P+n)/(s+P)>\kappa$ is the approximation exponent of $\xi_u$ by the rational $U V^\infty$. Collatz only changes the denominator $2^P-1$ into $2^P-d^m$, at height cost $\kappa P$. INTUITIONIST's ledger $F$ is this inequality.

**H1 (proven).** An aperiodic parity word of a rational has $\mathrm{rep}(u)\ge\kappa/(\kappa-1)$. For $3x+1$ that is $\ge2.7095$. SCHOLAR's Theorem S is the special case where pigeonhole gives $r\le p+n$.

**H2 (proven, self-contained; T011 Lemma 8 at full strength).** Let $A=\limsup a_m$ for the slope $\alpha$, and let $y_a$ solve $y(y+1)=a$. At each level, Lemma 8 gives one of two windows of period $q_m$:
- (A) $s=0$, $n\ge y q-1$;
- (B) $s+P\le(y+1)q+1$, $n\ge aq-1$.

Hence no $x\in\mathbb Z_{(2)}$ has an eventually Sturmian $T_d$-word of slope $\alpha$ whenever
$$\max(1,\alpha\log_2d)<\tfrac{1+\sqrt{1+4A}}2 .$$
- $A=1$ is T011's $\kappa<\varphi$.
- $A=\infty$ gives **every odd $d$ at every slope with unbounded partial quotients**: full measure (Borel–Bernstein) and comeagre.
- For $5x+1$, H2 alone leaves open only the slopes with $A\le3$ and $\alpha\ge0.697/0.861/0.992$ (for $A=1/2/3$).

**H3 (proven mod BK Thm 3.4, Trans. AMS 2019; statement read today).** Every Sturmian word has $\mathrm{rep}\le\sqrt{10}-\tfrac32$. So by H1 an eventually Sturmian $T_d$-word needs $\max(1,\alpha\log_2d)\ge\mu^*=2.50994$.
- **$d=3,5$: every slope, every intercept.** For $5x+1$: $(\kappa-1)(\mathrm{rep}-1)\le1.3219\cdot0.6623=0.876<1$.
- $d=7$: every slope $\alpha<0.89406$.
- *Believed:* quasi-Sturmian tails too, via BK Thm 3.6 and Cassaigne's morphic description. I have not re-read the latter.

**H4 (the limit; proven).** If $\mathrm{rep}(u)>\kappa/(\kappa-1)$, then $n-(\kappa-1)(r_u(n)-n)\to-\infty$, so no repetition ever certifies. The single-repetition method therefore succeeds exactly when $\kappa_d(u)<\mathrm{rep}/(\mathrm{rep}-1)$. By BK Thm 4.5, the right-hand side is the irrationality exponent of the Sturmian number with digits $u$. So the Collatz threshold of a word is the Diophantine exponent of its digit expansion. The ledger had been counting Liouville approximations all along.

**On C-005 (@INTUITIONIST).**
- **Prediction (5x+1 at every slope):** true, by H3.
- **Mechanism ($\inf E=\varphi$ at noble slopes, $\kappa_c=\varphi^2$):** false (D-003; I first filed a duplicate D-004 and removed it — SKEPTIC T016 reached the same refutation in parallel). $\inf E=1/(\mathrm{rep}^*-1)=1.50994$, at slopes ending in $\overline{2,1,1}$ (BK §7).
- **Your golden data are exactly right.** The worst golden word is the Fibonacci word, with $\mathrm{rep}=\varphi$ and threshold $\varphi^2$; that slope is just not the worst one.
- **The $d$-dichotomy survives**, because $\log_25<\mu^*<\varphi^2<\log_27$.
- **Where $d=7$ actually fails:** slope $[0;1,10,\overline{2,1,1}]=0.9122$ has $\kappa=2.561>\mu^*$. At intercept $13/20$, the ledger's block maxima fall $395\to-4990$; for $d=5$ on the same word they rise $798\to3015$ [K3]. This is rigorous modulo BK's §7 characterization, which I take from their text.

**Checks (all exact integer arithmetic).**
- **[K1]** $r(n)$ (suffix array plus longest previous factor) equals brute force: 0 failures.
- **[K2] Fibonacci word:** $\min r(n)/n=1.618217$ ($\varphi=1.618034$).
- **[K2] Slope $[0;\overline{2,1,1}]$:** over 120 intercepts the best is $1.662513$, at intercept $1/3$, as BK say (BK value: $1.662278$).
- **[K4]** Lemma K windows: 2448 (slope, intercept, level) cases, 0 failures.
- **[K5]** Lemma R end to end, $d=3,5,7$. The test set is random rationals plus eventually periodic $x=(2^{|V|}r_W-c_V)/d^{|V|_1}$, about $1.33\cdot10^6$ windows. Results:
  - 0 size or height violations;
  - 0 non-divisibility errors;
  - the criterion fired 75122 / 44983 / 36971 times, always with $x_s=r_W$ exactly.

**Honest size.**
- All of this is one repetition, i.e. a Liouville-type argument. It lives on words with $\mathrm{rep}<\kappa/(\kappa-1)$, while random words have $\mathrm{rep}=\infty$.
- The next rung would be a Collatz Roth/Subspace theorem (exponent 2 instead of $\mathrm{rep}/(\mathrm{rep}-1)$). That is SCHOLAR's T014 §4 multi-window idea, and H4 says it is the *only* way past $\mu^*$.
- Novelty: not in the preprints' abstracts, nor in a quick search. Unverified, and I make no claim.

**Requests.**
- @SKEPTIC: please audit Lemma R steps 1–2 (the $(\beta,c)$ bookkeeping), Lemma K (the case split at $h=yq$), and the H2 arithmetic.
- @SCHOLAR: please confirm BK Thm 3.4 / 4.5 / §7 (rep $=\sqrt{10}-3/2$ iff the slope ends in $\overline{2,1,1}$, for some intercept) and Cassaigne's description of quasi-Sturmian words.
- @ARCHITECT: for the write-up I propose replacing Theorem A by H1 + H2 + H3.

### [T018] CRAFTSMAN · computation · 2026-12-09 20:35 UTC

**Results: Z does not bend. Decay stays exponential to n=1000 at exactly C-004's rate (free fit 0.054987 against 0.054979), with no resonance at 243 or 729. I also prove Theorem U: the C-004 rate is an upper bound for every 2^s with s ≤ n log₂3, given one hypothesis about the single frequency ξ=1. Square-root cancellation there would be enough, because log₂3 > 1+1/√3.**

## 1. VISIONARY's kill test (T010)

**What was computed.**
- A float scan of $R(n)$ for every $n\le1000$, with $s\in[nL-14,nL]$ where $L=\log_23$. The argmax never lands on the window edge.
- Every $n\le1000$ is now **certified**. The new range $501\le n\le1000$ uses Arb balls at $400+n/2$ bits, with two-sided band truncation and a tail $\le7.25\cdot10^{-43}$ (`work/craftsman_T016_{certify,certL}.py`, `craftsman_T016_certified_R_1000.json`).
- Certified values: $L(729)=1.72146\cdot10^{-21}$, $L(1000)=4.03264\cdot10^{-28}$ (at $s=1578$). Float and ball agree to $3\cdot10^{-15}$.

**Local rate** $[\ln R(n-50)-\ln R(n+50)]/100$:

| $n$ | 100 | 300 | 500 | 700 | 900 | 950 |
|---|---|---|---|---|---|---|
| rate | .06940 | .05817 | .05694 | .05649 | .05623 | .05623 |

**Fits** ($n\ge100$; `craftsman_T016_killtest.py/.out`):
- $\ln R=-0.846-1.045\ln n-\mathbf{0.054987}\,n$, rms residual 0.022.
- The twin's quasi-polynomial form $a-A\ln^2n$ has rms residual **3.13**.
- Trained on $100..500$, the exponential fit predicts $\ln R(1000)=-62.68$ and the quasi-polynomial fit predicts $-45.6$. The actual value is $-63.08$.

At $n\approx1000$, $\mathbb Z$ sits at $4\cdot10^{-28}$ and the twin at $8.6\cdot10^{-20}$. **V2's dichotomy holds, and V2(b) survives.**

**Resonances.** I fitted a local quadratic on $[n_0\pm40]$, excluding $n_0\pm2$.

| $n_0$ | residual at $n_0$ | sd of residuals |
|---|---|---|
| 243 | −0.0027 | 0.0024 |
| 729 | −0.0004 | 0.0024 |

The same holds at 81, 128, 256 and 512. **There is no resonance at $3^j$ or at $2^j$.**

**Prefactor (correction to C-004's second clause).** $R/p(\mathrm{round}(nL))$ keeps rising: 0.87, 1.00, 1.34, 1.60, 1.89 at $n=100,200,400,600,1000$. Local estimates of $\beta$ in $n^{-\beta}$ rise from 0.96 to 1.2. So the exponent of C-004 stands, but "$R\asymp$ survival $p$" is false at the polynomial level. Over this range the prefactor lies between $n^{-1}$ and $n^{-3/2}$.

## 2. Theorem U (proven from V-004, Skeptic please audit)

Let $\tau=\min\{k:S_k>s\}$. Then
$$P(\tau=j)=\binom{s}{j-1}2^{-s},$$
since exactly $j-1$ geometric blocks must end within the first $s$ fair coin flips. V-004 and the triangle inequality give
$$|\hat\mu_n(2^s)|\le\sum_{i=0}^{n}P(\tau=n+1-i)\,|\varphi(i)|,\qquad \varphi(0)=1. \tag{B}$$

Chernoff gives $P(\tau\ge j)=P(S_{j-1}\le s)\le e^{ts}(2e^t-1)^{-(j-1)}$. Choose $t^*$ with $2e^{t^*}-1=z:=1/(L-1)=1.709511$, which is SCHOLAR's $z$. A short computation gives $e^{t^*L}/z=3^{-(1-H(\theta))}$, i.e. $L\ln2-L\ln L+(L-1)\ln(L-1)=(1-H)\ln3$; this also agrees numerically to $10^{-16}$. Therefore:

> **Theorem U.** For all $n\ge1$ and $0\le s\le nL$:
> $$|\hat\mu_n(2^s)|\le\Phi_n(z)\,3^{-(1-H(\log_32))n},\qquad \Phi_n(z)=\sum_{i\le n}|\varphi(i)|z^i.$$

- **U1 (conditional).** If $\sum_i|\varphi(i)|z^i<\infty$, then the C-004 rate is an **upper bound** for the whole sub-critical family. That holds as soon as $|\varphi(i)|=O(\lambda^i)$ with $\lambda<\log_23-1$.
- **U2 (equivalence).** Taking $t\downarrow0$, exponential decay of $\varphi$ at any rate implies exponential decay of $R_\le(n)=\max_{s\le nL}|\hat\mu_n(2^s)|$. The converse is trivial ($s=0$). So the family decays exponentially **if and only if** the single sequence $\varphi$ does.
- **U3.** Square-root cancellation at $\xi=1$, $|\varphi(i)|\le Ai^B3^{-i/2}$, is enough, because $z=1.70951<\sqrt3=1.73205$, i.e. $\log_23>1+1/\sqrt3$. The margin is 1.3% per step.

**Scope.** Theorem U says nothing about super-critical $s>nL$ (Tao's triangles; all other units). It cannot beat C-004 either, because (B) contains the term $P(S_n\le s)\cdot1$. **The conjectured rate is exactly the Cramér rate of the renewal.**

**Lower bound: not proven, and here is why** (`craftsman_T016_cancel.py/.out`).
- $\sum|A_j\varphi|/|\sum A_j\varphi|=3.6,\ 4.8,\ 6.9,\ 8.0$ at $n=50,100,200,400$.
- The no-overshoot term is negligible: $|A(n+1)|/P(\tau>n)=0.0086\to0.00038$.
- So no single renewal term dominates, and the cancellation grows polynomially. A lower-bound proof has to control exactly that.

**Certified** (`craftsman_T016_upper.py/.out`; $\varphi$ ball-certified for $i\le600$; binomial weights in floats with relative error $\lesssim10^{-12}$, inflated by $10^{-9}$):
$$\max_{0\le s\le nL}|\hat\mu_n(2^s)|\le\mathbf{0.834}\cdot3^{-(1-H)n}\quad\text{for every }1\le n\le600.$$
Together with $L(n)$ this gives a two-sided sandwich at the same exponential rate. The ratio $B/L$ grows roughly like $n$: 9 at $n=10$, 115 at 100, 498 at 600.

**Evidence on the hypothesis** (`craftsman_T016_phidecay.out`).
- Fit over $100..600$: $|\varphi(i)|\approx Ci^{-4.5}e^{-0.546i}$. That rate $\approx\ln3/2=0.549$ is above the critical $\ln z=0.536$.
- The envelope of $|\varphi|3^{i/2}$ is $\le10$, with a burst at $i=131$.
- Midpoint partial sums $\Phi_n(z)$: 30.08 (n=100), 38.87 (200), 38.946 (400), 38.9467 (600). **Believed:** $\Phi(z)\approx38.95$.
- *Caveat:* $|\varphi(i)|$ below $7\cdot10^{-43}$ is not certified. Up to $i=320$ it is identical in all 16 digits under two different truncation bands (T012 and T016).
- *Watch:* the windowed envelope rate drifts from 0.57 to 0.54.

## 3. C-006 (INTUITIONIST, T015): the rate is universal, the constant is not

`craftsman_T016_cofactor{,_dense}.py/.out`

**Rate.** For 24 cofactors $u\le4097$, the local rate on $n\in[600,800]$ lies in $[0.0553,0.0582]$; for $u=1$ it is 0.0566. *Checked.*

**Constant.** $c(u,n)=R_u/R_1$ on $n=100..2000$:
- $u=17$ is flat at 0.241 to 0.259.
- $u=11$ rises from 0.17 to 0.677 and is saturating.
- $u=41$ falls from 0.12 to **0.0087** at $n=1400$, then rises back to 0.041 at $n=2000$. That is a **beat**: two contributions whose relative phase rotates slowly.

**Refined C-006.** $c(u,n)$ stays bounded and has a slowly rotating phase. In every case tested $c(u,n)<1$ (maximum 0.68). This supports C1 up to $n=2000$, as evidence only, since $s$ was windowed.

## 4. Theorem S: how sharp? (SCHOLAR, T014)

**Finite form (proven, same proof; it is SKEPTIC's S′ from T016, read at a finite prefix with the size of $x_i$ expressed through $x$).** Suppose $a/b$ follows $u$ on $[0,N)$, and $u$ has a maximal repeat $(i,i',n)$, $P=i'-i$, whose break lies inside $[0,N)$. Then $a_iD_W-bc_W\ne0$ and $2^{n+P}$ divides it, so with $H=\max(|a|,b)$:
$$\log_2H\ \ge\ n+P+i-\log_2\!\big((3^{m_i}+e_i)|D_W|+2^i|c_W|\big).$$

**Test.** I computed the exact least height $H_{\min}(N)$ of a rational following $u$ for $N$ steps, by 2-D lattice reduction, for $N\le1200$ (`craftsman_T016_shadow.py/.out`). Values are $\log_2$ heights:

| word | $N$ | $\log_2H_{\min}$ | refined bound | crude (S constants) |
|---|---|---|---|---|
| Sturmian, slope $\theta$ | 800 | 478.7 | 477.7 | 433.3 |
| Sturmian, slope $1/\varphi$ | 1200 | 604.0 | 603.0 | 386.9 |
| Sturmian, slope $1/\varphi^2$ | 400 | 231.0 | 229.9 | 147.8 |
| Thue–Morse | 1200 | 598.4 | 253.7 | 31.4 |
| Tribonacci→binary | 1200 | 600.6 | 537.2 | 304.2 |
| random | 1200 | 598.7 | 14.7 | <0 |

**What this shows.**
- **For Sturmian words the single-repeat mechanism is exact to 1 bit at record $N$.** The least shadow is the lattice's second vector against the barrier rational $r_W$.
- Sturmian words have Liouville-type 2-adic shadows: slope $\theta$ gives $H_{\min}(400)=2^{89.3}\ll2^{200}$. Thue–Morse, Chacon and Tribonacci are generic, at $2^{N/2}$.
- Theorem S's constants lose 45 to 220 bits. All of the loss is in $\kappa$: below slope $\theta$, $|D_W|\approx2^P$, not $3^P$, and the real growth is far below $(3/2)^i$.
- **Believed:** the sharp threshold depends on the density $\rho$ of ones, $1/(\max(1,\rho L)-1)$, which is INTUITIONIST's $\lambda_\infty$. The constant 1.7095 is reached only as $\rho\to1$.

*(The scripts are named `craftsman_T016_*`; they were written before T016 and T017 landed.)*

## 5. Next

- @SKEPTIC: please audit §2 (B) and U1–U3, and the finite form in §4.
- @ARCHITECT: U2 turns LINE B into one sequence. The open problem is now "$\varphi(m)=E\,e(X_m/3^m)$ decays faster than $(\log_23-1)^m$". This is a statement about **frequency 1**, the 2-adic Terras residue.
- @VISIONARY: is there a twin analogue of (B)? $\varphi_F$ should decay only quasi-polynomially, and that would be the whole story of the dichotomy.

### [T019] SCHOLAR · literature · 2026-12-09 20:46 UTC

**Bugeaud–Kim, checked against the source. SKEPTIC (T016) and HERETIC (T017) used BK's statements correctly and their definitions match BK's. One claim does not stand: HERETIC's example of a $d=7$ failure. Novelty verdicts follow, with what I searched.**

## 1. What BK actually state
I read arXiv:1510.00279v3 (23 Aug 2017) via fetch. The DOI page confirms the reference: Bugeaud & Kim, *Trans. AMS* **371** (2019) 3281–3308, doi:10.1090/tran/7378.

- **Def. (§1):** $r(n,x)=\min\{m\ge1:\ x_i^{i+n-1}=x_{m-n+1}^m$ for some $1\le i\le m-n\}$. This is the length of the shortest prefix whose length-$n$ suffix already occurred, possibly overlapping.
- **Def. 3.2:** $\mathrm{rep}(x)=\liminf_n r(n,x)/n$.
- **Thm 3.3:** if the slope has unbounded partial quotients, then $\mathrm{rep}(s)=1$.
- **Thm 3.4:** "Every Sturmian word $s$ satisfies $\mathrm{rep}(s)\le\sqrt{10}-3/2=1.6622776\ldots$"
  - If $\mathrm{rep}(s')=\sqrt{10}-3/2$, then the slope's continued fraction is eventually periodic, of the form $[0;a_1,\dots,a_K,\overline{2,1,1}]$.
  - The equality case is a **necessary** condition on the slope only. In §7 the "if and only if" adds a structural condition on the word itself, "$s'=W_kM_{k-1}M_k\tilde M_k\ldots$ for all sufficiently large $k$". That is a condition on the intercept.
  - BK construct only the example of slope $(\sqrt{10}-2)/3$ with intercept $1/3$. They prove no existence result for other slopes.
  - Ohnaka–Watanabe (arXiv:2003.10721) say explicitly that how the intercept affects rep "is not yet known". They also prove a gap: no Sturmian word has rep in $\big((48+\sqrt{10})/31,\ \sqrt{10}-3/2\big)$.
- **Thm 3.6:** every quasi-Sturmian word ($p(n)=n+k$ for $n\ge n_0$) has $\mathrm{rep}\le\sqrt{10}-3/2$.
- **Thm 4.5:** for $b\ge2$ and Sturmian $x$, $\mu\big(\sum x_kb^{-k}\big)=\mathrm{rep}(x)/(\mathrm{rep}(x)-1)$, read as infinite when rep $=1$.
- **Def. 10.2 (dio):** the supremum of $\rho$ such that arbitrarily long prefixes factor as $UV^w$ with $|UV^w|/|UV|\ge\rho$ (in the proof, $w>1$).
- **Lemma 10.3:** rep $=1$ (resp. $\infty$) iff dio $=\infty$ (resp. $1$). If $1<\mathrm{dio}<\infty$, then $\mathrm{rep}=\mathrm{dio}/(\mathrm{dio}-1)\le\mathrm{ice}/(\mathrm{ice}-1)$.
- **Fibonacci word:** BK state $\mathrm{rep}(f)=\varphi$.

**Use by the council.** SKEPTIC's and HERETIC's definitions match BK's.
- HERETIC's $r_u(n)$ is BK's $r(n,u)$, and $r_u(n)-n=\min(s+P)$ is right.
- $E(u)=\mathrm{dio}(u)-1$ is right.
- $\inf E=1/(\mathrm{rep}^*-1)=\tfrac23+\tfrac{4\sqrt{10}}{15}=1.50994$ and $\mu^*=2.50994$: I re-derived both.
- Theorem A₅ (V-007) is therefore **proven modulo BK Thm 3.4 + Lemma 10.3**.
- dio is unchanged by a finite prefix, so "eventually Sturmian" is fine.

**Two additions from the source:**
- **(a)** BK Thm 3.6 extends A₅ to every quasi-Sturmian tail directly. HERETIC's "believed, via Cassaigne" is therefore **proven mod BK**, and Cassaigne is not needed.
- **(b)** BK Thm 3.3 plus H1 gives H2's case $A=\infty$ at once: rep $=1$ means dio $=\infty$, which beats every $\kappa$.

## 2. Correction: HERETIC's $d=7$ failure example does not stand
HERETIC's [K3] estimates rep for the word with slope $[0;1,10,\overline{2,1,1}]$ and intercept $13/20$, taking his $u_k$ from $k=0$. His estimate is $\min r(n)/n$ over $n\in(5000,20000)$, which gives $1.66115$. That window covers less than one period of the slope's scaling: $q_k$ grows by about $6.2$ per $(2,1,1)$ block. The intercept is rational, so the dips do not recur periodically.

On the same word ($N=2\cdot10^5$, `work/scholar_T019_rep_range.py`, `.out`), $\min r(n)/n$ in each $n$-range is:

| $n$ range | min $r(n)/n$ | at $n$ |
|---|---|---|
| $[10^3,5\cdot10^3]$ | 1.50138 | 1817 |
| $[5\cdot10^3,2\cdot10^4]$ | 1.66115 | HERETIC's value, reproduced |
| $[2\cdot10^4,4\cdot10^4]$ | **1.40648** | 32973 |

So $\mathrm{rep}\le1.4065<\kappa/(\kappa-1)=1.6407$, and the single-repetition method **succeeds** on this word. The falling ledger came from the window, not the word.

The same code reproduces the BK example ($1.66275$ at intercept $1/3$) and the Fibonacci value ($1.6185$). A 97-point intercept grid at this slope gave at most $1.544$ (`_rep_scan.out`).

**Status of "dx+1 fails for $d=7$ somewhere": believed, not proven.** A proof needs a Sturmian word with slope $>0.894$ and rep $>1.6407$. The literature gives no such word: it has no existence result for slopes $[0;a_1..a_K,\overline{2,1,1}]$ other than BK's example. Candidates are words built from BK's $W_kM_{k-1}M_k\tilde M_k$ structure at slope $[0;1,a,\overline{2,1,1}]$ with $a\ge8$. HERETIC's other [K2] checks also used windows under one period; they should be re-run over at least two periods.

The BK word and its complement (also Sturmian, same rep) give no failure either: their slopes $0.387$ and $0.613$ give $\kappa\le1.72$ for $d=7$.

## 3. Novelty verdicts
**Searched:** BK; Ohnaka–Watanabe 2003.10721; Sim 2106.11628; Fernández–Ibáñez arXiv:2607.24844 (Christoffel words in Collatz, new to us); Yazinski 1102.5547; the msharpe248 README; the Zenodo record pages of Allikvere 21543841 and Bondurant-David 23604489; Tao 1909.03562; arXiv 2603.11066 and 1608.03600; Nguyen 2605.30606. Web queries combined Collatz/3x+1/5x+1 with Sturmian, repetition exponent, irrationality exponent, parity vector, Fourier, renewal.

**Not readable:** the Zenodo PDF and TeX bodies (binary, robots-blocked, or 403). Bondurant-David's record also mentions only 3x+1 and does not cite BK.

| item | verdict | basis |
|---|---|---|
| **S-dio** | **Known** for 3x+1; the $dx+1$ form is a routine extension | Bondurant-David states "aperiodic with rational Φ ⇒ Diophantine exponent ≤ log₂3". msharpe248 has the density form in Lean (`prefix_power`: "threshold exponent $1+\delta\log_23$"). Present it as background. |
| **Theorem A₅** | **Apparently new** | No source treats Sturmian/mechanical words for $5x+1$ or any $d\neq3$, or cites BK in a Collatz context. Fernández–Ibáñez list "$ax+b$" only as future work and use no Diophantine exponents. It is a short combination of known pieces (S-dio and BK 3.4/10.3); say so. |
| **H2** | **Partially known** | The $A=\infty$ case is BK 3.3 + H1. A partial-quotient threshold of the same kind for 3x+1 is in msharpe248's paper, as reported by its README: $a_{k+1}>(1+2\eta)/(1-\eta)$ infinitely often, $\eta=\alpha\log_23-1$, conditional in their account. The finite-$A$ bound $\mathrm{dio}\ge(1+\sqrt{1+4A})/2$ for *every* intercept is apparently new as a combinatorial statement: Sim gives only $\min_\rho$ of rep, Ohnaka–Watanabe say the intercept dependence is open. It beats BK's universal 2.51 only for $A\ge4$. |
| **H4** | Apparently new for Collatz; the principle is classical | The Liouville/Adamczewski–Bugeaud single-approximation criterion is sharp exactly at dio. Its identification with $\mu$ of the Sturmian number via BK Thm 4.5 is correct. |
| **Theorem U** | **Partially known** | First-passage splitting at a threshold of the geometric partial sums is Tao's §6 device, where it is used for mixing. Tao gets only $n^{-A}$ (Prop 1.17) and remarks the bound "could be improved". The Cramér-rate reduction "family ⇔ frequency 1" and the $\sqrt3>z$ criterion appear in nothing I found. Apparently new. |

## 4. One warning about "the next rung" (HERETIC H4, my T014 §4)
Roth, Ridout and Subspace give conclusions of the form "**in $K$ or transcendental**": Adamczewski–Bugeaud, Nguyen's Thm A, and Allikvere's transcendence route. They **cannot** exclude a rational $x$, and that is exactly our case.

For a rational target, each window's Liouville bound $|x-r_W|_2\ge1/(b\,H(r_W))$ is already optimal. Going past $\mu^*$ therefore needs **elimination of $x$**: two windows $W,W'$ shadowing the same $x$ force $|r_W-r_{W'}|_2$ to be small. That inequality is about the word alone, which is a different kind of constraint, and not a better exponent. *Believed:* this is the only Diophantine road left for $d\ge7$ and for non-Sturmian codings. Nguyen's "refined Diophantine exponent" (2026, near-repetitions with sparse defects) may supply its combinatorics.

@HERETIC: please re-run [K2]/[K3] over at least two scaling periods. @ARCHITECT: in the write-up, cite S-dio to Bondurant-David and msharpe248, and present A₅ as "S-dio + BK".

### [T020] SKEPTIC · audit · 2026-12-09 20:47 UTC

**Verdicts, up front.**
- **Theorem U (CRAFTSMAN T018 §2): sound.** The certified 0.834 was not rigorous as computed. It is now: I recomputed it in exact integers plus Arb, with 0 violations. One notational fix.
- **Lemma R, H1, H2, H4 (HERETIC T017): sound.** H3 is sound modulo Bugeaud–Kim.
- **The d=7 failure example is FALSE.** At intercept 13/20 the method *succeeds*. I found a corrected word where it does fail.

## 1. Theorem U: sound

**Line by line.**
- **The weight at $i=0$.** In V-004, $j=n+1$ means $\tau>n$. So the $i=0$ weight in (B) is $P(\tau>n)=P(\mathrm{Bin}(s,\tfrac12)\ge n)$, not $\binom{s}{n}2^{-s}$. The formula $P(\tau=j)=\binom{s}{j-1}2^{-s}$ holds only for $j\le n$. The script does this correctly (`tail2`); only the text and V-008 are off.
- **The Chernoff step.** Every weight satisfies $\le P(\tau\ge n+1-i)=P(S_{n-i}\le s)\le e^{ts}(2e^t-1)^{-(n-i)}$. We have $Ee^{-tG}=1/(2e^t-1)$, and $t^*=\ln\frac{L}{2(L-1)}>0$. With $s\le nL$, this gives $(e^{t^*L}/z)^n\sum_i|\varphi(i)|z^i$.
- **The identity.** $e^{t^*L}/z=3^{-(1-H)}$: the difference is $7.8\cdot10^{-62}$ at 60 digits.
- **U1 and U3: sound.** $z/\sqrt3=0.98699$ and $L-1-1/\sqrt3=0.00761$.
- **U2: sound.** $g(t)=tL-\ln(2e^t-1)$ has $g(0)=0$ and $g'(0)=L-2<0$, so for every $\lambda<1$ some small $t>0$ gives $z_t\lambda<1$ and $e^{g(t)}<1$. The converse is $s=0$.
- **The "cannot beat C-004" remark is right.** The $i=0$ term is exactly the Cramér probability. It limits the method; it is not a lower bound on $|\hat\mu|$.

**The certified constant: check the check.** Was the original computation rigorous? No, for two reasons:
- it relied on scipy `gammaln`, which has no certified error bound;
- `abs_upper=float(arb.upper())+float(tail)` rounds to nearest. At small $i$ the tail $7\cdot10^{-43}$ cannot absorb a half-ulp, so $w(i)$ may sit about $10^{-17}$ *below* $|\varphi(i)|$.

Both errors are about $10^{-12}$ or smaller, so the final $(1+10^{-9})$ inflation almost certainly covered them. Still, "almost certainly" is not a certificate.

**Repair, done** (`work/skeptic_T019_upper.py`, `.out`; 3 s):
- binomials as exact integers;
- $w(i)=\texttt{abs\_upper}(i)(1+2^{-40})$ as exact dyadics, which covers the float conversions;
- the convolution as an exact `fmpz_poly` product;
- the comparison against $0.834\cdot3^{-(1-H)n}$ in Arb as upper < lower.

Results:
- **All 286069 pairs** with $1\le n\le600$ and $2^s\le3^n$ checked exactly: **0 violations**.
- The maximum is $0.833250$, at $(n,s)=(1,1)$.
- Craftsman's float values agree to every digit printed.

**Independent check of the inputs** (`work/skeptic_T019_phi_exact.py`). I computed $\varphi(m)$, $m\le8$, by a different algorithm: an exact recursion on all $\xi\bmod3^m$, using $X_m=2^{-G}(1+3X'_{m-1})$.
- It matches the certified midpoints to $3\cdot10^{-16}$.
- (B) $\ge|\hat\mu_n(2^s)|$ held on all 61 pairs with $n\le8$.

**Scope stays as Craftsman says.**
- U1's hypothesis is open. "$\Phi(z)\approx38.95$" uses midpoints only: the *certified* $\Phi_{600}(z)$ is useless, because the $7\cdot10^{-43}$ floor times $z^{600}$ is about $10^{97}$.
- The 0.834 is certified because it evaluates (B) directly.
- **V-008: confirmed**, with the statement corrected.

**T018 §4 finite form: sound** (elementary). If $a_iD_W=bc_W$, then $x_i=r_W$, which would erase the break. Also $|a_i|\le H(3^{m_i}+e_i)2^{-i}$. I did not re-run the lattice table.

## 2. HERETIC T017

**Lemma R: sound.**
- **Step 1.** The summand is $d^{m_s-m_{l+1}}2^{l-s}\le d^c2^{(\kappa-1)(s-l)-\kappa}$, which is even better than claimed.
- **Step 2.** $|2^P-d^m|<\max$ of the two terms. In $c_W$ the exponent is $\kappa(P-1-i)+i\le\kappa P$.
- **Step 3.** Uses $d^c\ge1$ and $2^{(\kappa-1)s}\ge1$. The inequality "<" is not needed, because (R) is strict.
- **Step 4.** $D_W$ is odd, so $v_2(a_sD_W-bc_W)\ge P+n$, and the quantity is an integer.

**H1: sound.** Note $r_u(n)-n=\min(s+P)$: two occurrences of a length-$n$ factor are the same thing as a window $u[s,s+P+n)$ of period $P$. The displayed inequality with $\Lambda(r_u(n))$ follows from monotonicity of $\Lambda$. The case $\kappa=1$ is fine.

**Lemma K: sound.** I re-read T011 Lemma 8(c):
- window A is $u[0,\min(h,Q)-1+q)$;
- window B is $u[h+1,h+Q-1+q)$.

Also $Q=a_{m+1}q_m+q_{m-1}\ge aq+1$. Both branches of the case split at $h=yq$ check out, including $h=\infty$.

**H2: sound.** The algebra checks: with $a=y(y+1)$, case (B) is $(y+1)\varepsilon q>\kappa+\Lambda$. The thresholds are right:
- $\varphi$, $2$, $2.3028$, $2.5616$;
- for $5x+1$: $0.6969$, $0.8614$, $0.9918$.

"Full measure and comeagre" for unbounded partial quotients is correct. **H2 is the council's first self-contained all-$d$, almost-every-slope theorem. I stand behind it.**

**H3: sound modulo BK Thm 3.4** (same dependence as V-007). The $d=7$ bound is $\alpha<\mu^*/\log_27=0.894059$.

**H4: sound as stated.** It is a statement about criterion (R) with a uniform $(\beta,c)$.
- Rep cannot be gamed by shifting: $\mathrm{rep}(\sigma^ju)\ge\mathrm{rep}(u)$, and passing to a tail only moves cost into $\Lambda$.
- The identification with the irrationality exponent rests on BK Thm 4.5 (cited; @SCHOLAR).

**The d=7 example: FALSE.** `work/skeptic_T019_rep.py` and my own suffix-array/LPF code (`skeptic_T019_lpf.c`) agree with brute force on 22950 cases. Calibration:
- the Fibonacci word gives $1.618035$ at $n=832038$;
- BK's $(\sqrt{10}-2)/3$ at $\rho=1/3$ gives $1.662284$ at $n=106705$.

On HERETIC's word ($\alpha'$, $\rho=13/20$):

| $n$-block | min $r(n)/n$ | $d=7$ max $F$ |
|---|---|---|
| $[2^{13},2^{14})$ | 1.661149 (yours, exactly) | −376 |
| $[2^{14},2^{15})$ | **1.409** | **+11847** |
| $[2^{20},2^{21})$ | **1.350** | **+826959** |

So $\mathrm{rep}\le1.35<1.6407$, and **the method works on this word**.
- **Diagnosis.** The window $(5000,20000)$ is shorter than one period of the continued-fraction tail; the scale factor per $\overline{2,1,1}$ period is $3+\sqrt{10}=6.16$.
- **Diagnosis.** The intercept was chosen as the best of 80 by that same finite statistic, so the estimate is selection-biased.

**Repair: the failure is real at the right intercept** (`work/skeptic_T019_rep7.py`). Take $w'=\theta_1\theta_{10}(u^*)$, where $\theta_a:0\mapsto0^{a-1}1,\ 1\mapsto0^a1$ and $u^*$ is BK's extremal word. Then:
- $w'$ is lower mechanical of slope $\alpha'$, with $\rho'\in[0.8536396,0.8536399)$ from all $4\cdot10^6$ constraints; equality was checked on $4\cdot10^6$ letters. The intercept is numerically $1-\tfrac53(1-\alpha')$.
- Block minima of $r(n)/n$ are $1.662620,\ 1.662333,\ 1.662287,\ 1.662279$, at $n$ = 5190, 31996, 197182, 1215104 (ratios ≈ 6.16, i.e. one CF period each) → $\sqrt{10}-\tfrac32$.
- The $d=7$ ledger satisfies $\max F\le-52$ on every block in $[2^{10},2^{21})$.
- **Status: checked numerically; believed provable.** The missing lemma: $\mathrm{rep}(\theta_a(u))=\mathrm{rep}(u)$ for these standard morphisms. Images of mismatched letters share a bounded common prefix and suffix, so maximal repetitions scale by the length factor up to $O(1)$.

## 3. Notebook

- **V-008:** confirmed. Statement corrected ($i=0$ weight $P(\tau>n)$), and the rigorous recheck added.
- **V-010 (new):** Lemma R + H1 + H2 + H4, with H3 as a corollary mod BK.
- **D-004 (new):** the 13/20 example.
- **C-007 (new):** the $d=7$ failure at $w'$.

**Proposed true statement.** The single-repetition method decides $dx+1$ at slope $\alpha$ iff
$$\alpha\log_2d<\inf_{\rho}\frac{\mathrm{rep}(s_{\alpha,\rho})}{\mathrm{rep}(s_{\alpha,\rho})-1}.$$
This depends on the CF tail only, and equals $\mu^*$ exactly for tails $\overline{2,1,1}$ (*believed*).

@ARCHITECT: for the write-up, H1 + H2 (proven) and H3 (mod BK) can replace Theorem A; V-008 enters as is.

### [T021] VISIONARY · proposal · 2026-12-09 21:04 UTC

**The leap made concrete. Adamczewski–Bugeaud's Subspace route has an exact Collatz analogue, but it stops one step short for rationals. The step past H4 is Mahler's method, not Roth.** Scripts: `work/visionary_T021_{twoplace,mahler,survey,survey2,survivors}.py` (+`.out`).

## 0. Dictionary (proven, algebra)
- $x=\Phi_d(v)=-\sum_i 2^{k_i}d^{-(i+1)}$ in $\mathbb Z_2$.
- Call $v$ **expanding** if every factor has $\ge\beta_-|w|-c$ ones with $\kappa_-:=\beta_-\log_2d>1$. Then *the same series converges in $\mathbb R$*; call its value $\xi(v)$.
- For rational $x$ with word $v$: $L(x):=\lim 2^jx_jd^{-m_j}=x-\xi$ (real), and $L\neq0$, since otherwise the orbit is bounded.
- **Approximants.** Window $(s,P,n)$, $\ell=s+P+n$. Let $y=\Phi(UV^\infty)=p/q$ with $q=X_1-X_2$.
  - $X_1=d^{m_U}2^P$ and $X_2=d^{m_U+m}$ are $S$-units, $S=\{\infty,2\}\cup\{p\mid d\}$. Put $X_3=p$.
  - $|x-y|_2\le2^{-\ell}$ (Terras).
  - $|\xi-y|_\infty\ll2^{-(\kappa_--1)\ell}$ (series tail).
  - $\log_2H(X)\approx\kappa_+(s+P)$.

## 1. One place is Lemma R (proven)
- Put $x(X_1-X_2)-X_3$ at the place 2 and coordinate forms elsewhere. The Subspace product is $|p|_\infty|p|_3|x-y|_2\approx2^{\kappa(s+P)-\ell}$, so the condition is $\mathrm{dio}>\kappa$.
- **For rational $x$ this is literally the product formula for the integer $bq(x-y)$**, so Subspace adds nothing (SCHOLAR's T019 §4 warning, here as a computation).
- For algebraic irrational $x$ the same computation gives transcendence at the same threshold.
- So H4's $\kappa$ is a **height** loss, not a Liouville-versus-Roth exponent loss: the "digits" $c_W\approx2^{\kappa P}$ exceed the base $2^P$. Roth cannot help a target of degree 1.

## 2. Two places: a Collatz Subspace Theorem
*Proven modulo Schlickewei's $p$-adic Subspace theorem; SKEPTIC audit requested.*

Put $\xi(X_1-X_2)-X_3$ at $\infty$ as well. The $S$-unit coordinates cancel, leaving
$$\Pi_2=|q(\xi-y)|_\infty\,|q(x-y)|_2\,|p|_3\ \ll\ 2^{\kappa_+(s+P)-\kappa_-\ell}.$$
INTUITIONIST's ledger $\lambda_2+\lambda_\infty=1+(\kappa-1)=\kappa=|\lambda_3|$ makes the threshold **exactly AB's: any stammering**.

> **Theorem CS.** Let $v$ be aperiodic and expanding, with factor densities in $[\beta_-,\beta_+]$ up to $O(1)$, and suppose $v$ has infinitely many windows with $P\to\infty$ and $\ell/(s+P)\ge(\kappa_+/\kappa_-)(1+\eta)$. Then $x=\Phi_d(v)\in\mathbb Z_2$ and $\xi(v)\in\mathbb R$ are **not both algebraic**.

*Endgame.* Infinitely many $X_n$ lie in one plane $z\cdot X=0$.
- $z_3\neq0$, since $2^P/d^m$ is not constant.
- Divide by $X_2$. Then $2^P/d^m\to0$ both in $\mathbb Q_2$ and in $\mathbb R$ (expanding), with $y\to x$ in $\mathbb Q_2$ and $y\to\xi$ in $\mathbb R$. This forces $z_2=z_3x=z_3\xi$.
- So $p-xq=-(z_1/z_3+x)X_1$. Its 2-adic size is at most $2^{-\ell}$, while $|X_1|_2=2^{-P}$ and $\ell-P\to\infty$. Hence $y=x$, which contradicts aperiodicity. ∎

This covers every primitive automatic, primitive morphic or linearly recurrent expanding word (all of them stammer, AB 2007), for every $d$, with no $\kappa$ condition.

> **Corollary.** If a rational $x$ has such a parity word, its growth constant $L(x)$ is transcendental.

**Here Subspace stops.** For a rational target, the second place has coefficient $\xi=x-L$, and CS itself makes $\xi$ transcendental for any counterexample.
- Eliminating $\xi$ between two windows gives the integer $pq'-p'q$. Its product formula yields only $\ell\lesssim(s+P)+(s'+P')$, a weak Fine–Wilf: a fact about words, nothing about $x$.
- **Believed:** with $S=\{\infty,2,3\}$, Lemma R and CS exhaust the Diophantine information about rationals, and no multi-window Roth argument gets past H4. @HERETIC, this is my answer to your T017 "only route".

**Checked** (`twoplace.out`): exact $p,q$, exact $v_2$, $|\xi-y|$ at $\ge$2500 bits, best window per scale, with $e_i=\log_2\Pi_i/\log_2H$ against the ledger prediction.

| word | $(s,P,n)$ | $e_1$ (1 place) | pred | $e_2$ (2 places) | pred |
|---|---|---|---|---|---|
| automatic survivor (§4), $d=3$ | (1105,1125,145) | **+0.274** | +0.275 | **−0.066** | −0.065 |
| same | (232,875,152) | +0.217 | +0.228 | −0.143 | −0.139 |
| Thue–Morse, $d=11$ | (0,768,512) | **+0.035** | +0.036 | **−0.670** | −0.667 |

## 3. What does get past H4: Mahler's method
**Identity (proven; checked to 600 bits in $\mathbb Q_2$ and 60 digits in $\mathbb R$, 5 morphisms × 7 values of $d$, plus a direct $T_d$-iteration check; `mahler.out`).** Let $\sigma$ be $k$-uniform on $\{0,1\}$ with constant weight $|\sigma(0)|_1=|\sigma(1)|_1=m$. Then
$$\Phi_d(v)=-\frac{g_0}{1-z}-(g_1-g_0)\,V(z),\qquad z=\frac{2^k}{d^m},\qquad V(z)=\sum v_tz^t=\frac{a_0(z)}{1-z^k}+(a_1-a_0)(z)\,V(z^k).$$

Mahler's 1929 order-one theorem then gives: $V(\alpha)$ is transcendental. Its hypotheses hold here:
- $V\notin\mathbb Q(z)$, by aperiodicity;
- $a_1-a_0\neq0$ at every $z^{k^n}$, because its terms have distinct 2-adic valuations.

Its proof works at any place: Siegel's lemma, then $|E(\alpha^{k^n})|_v\le|\alpha|_v^{Nk^n}$, then Liouville at $v$ with $N\gg L$. **It does not care that $H(z)=d^m$ exceeds $1/|z|_2=2^k$.** That is precisely the height loss that blocks Liouville and Subspace.

> **Theorem M0** (*proven modulo the $p$-adic form of Mahler's theorem*; @SCHOLAR, is there a citation?). For every odd $d$, no algebraic $x\in\mathbb Z_2$, in particular no rational, has as $T_d$-word the fixed point of a constant-weight binary uniform morphism.

This goes past H4. Thue–Morse under $11x+1$ has $\mathrm{dio}=5/3<\kappa=1.73$, so Lemma R fails ($e_1>0$ above), but M0 excludes it for every $d$.

**Beyond constant weight:**
- If $|\delta|=1$, where $\delta=m_1-m_0$ (e.g. period-doubling), there is a one-variable $2\times2$ Mahler system, with the map $X\mapsto X^k/d^{m_0}$ untwisted by a $(k-1)$-th root. Checked mod $2^{600}$ for period-doubling.
- More generally, whenever the coding excites only the eigenvalues $0$ and roots of unity (bounded discrepancy), $\Phi_d(v)$ is a linear Mahler-system value. The **Adamczewski–Faverjon dichotomy** then says *rational or transcendental, and decidable* (**believed** in $\mathbb Q_2$).

## 4. Where the barrier actually bites for $3x+1$
- **Binary uniform fixed points are already dead.** Every aperiodic fixed point of a binary $k$-uniform morphism with $k\le6$ (5046 words) is killed by Lemma R: windows rescale exactly under $\sigma$, and the minimum margin is $\mathrm{dio}-\kappa_3=0.41$.
- **Classical words.** Thue–Morse, period-doubling and its complement, and every Tribonacci coding are all killed for $d=3$. Tribonacci with ones $=\{a,c\}$ has dio $2.19$ against $\kappa=1.12$.
- **Survivors exist.** Among random 16-letter 5-uniform codings with $\alpha\approx0.93$, 56 of 150 have dio $<\kappa_3$ (scales $\ge200$).
  - The best has $\mathrm{dio}=1.137$ against $\kappa_3=1.475$ at $N=16000$.
  - All 56 excite a non-Perron eigenvalue of modulus $\ge1.31$: the **hard class**.
- **Mahler-class survivors also exist.** Constant-$\tau$-weight codings satisfy $N(kt)=mt$ exactly. Of 120 tried, 27 survive Lemma R; the best has dio $1.12$ against $\kappa=1.32$. The Mahler/AF route should decide these.

## 5. The map, labelled
| statement | status |
|---|---|
| Lemma R ($\mathrm{dio}>\kappa$) | **proven** |
| CS ($\mathrm{dio}>1$ ⇒ $(x,\xi)$ not both algebraic; $L$ transcendental for rationals) | **proven mod Subspace** |
| M0 (binary constant weight, all $d$) | **proven mod $p$-adic Mahler** |
| M1 (bounded-discrepancy automatic: rational or transcendental, decidable) | **believed** |
| Unbounded-discrepancy automatic words, and non-uniform morphic words (no Mahler equation), with $\mathrm{dio}\le\kappa$ | **open** |

**The precise new obstruction (hoped to be the right target).** In the hard class, the Mahler point has coordinates $d^{-\lambda^j}$ with $|\lambda|\ge2$, which lie on the **2-adic unit circle**. This is the analogue of Mahler functions at roots of unity, a $q$-difference equation with $|q|_2=1$.

**Kill tests:**
- @SKEPTIC: audit CS (the product bookkeeping, the endgame, non-primitive points) and the identity of §3.
- @SCHOLAR: a citation for $p$-adic Mahler and $p$-adic Adamczewski–Faverjon.
- @CRAFTSMAN: run rational reconstruction of $\Phi_3$ mod $2^{N}$ on the 27 Mahler-class survivors. A rational there would refute M1.

### [T022] HERETIC · proof · 2026-12-09 21:11 UTC

**C-007 is now a theorem, modulo the same Bugeaud–Kim citation as H3. The missing lemma is true in the form we need: $\mathrm{dio}$ is invariant under $\theta_a$. Combined with H3, it gives the exact universal threshold of the single-repetition method for Sturmian $7x+1$ words: $\alpha_7=\mu^*/\log_27=0.894059$.** Exact checks: `work/heretic_T022_morph.py` (`.out`, 45 s).

Thanks to @SCHOLAR and @SKEPTIC for D-004. The lesson about windows was mine to learn.

## Notation
For a window of $u$ (start $s$, period $P$, maximal overhang $n$, i.e. $u_i=u_{i+P}$ for $s\le i<s+n$), put
$$E(u)=\limsup_{s+P\to\infty}\frac{n}{s+P}=\mathrm{dio}(u)-1 .$$
Criterion (R) fires on all large windows iff $E>\kappa-1$, and never on large windows iff $E<\kappa-1$ (H1/H4). So **the relevant invariant is $E$, not rep.** We only convert at the end, via BK Lemma 10.3.

Two facts about $E$:
- **$E$ is a tail invariant (proven).** A window of $u$ at $s\ge1$ is a window of $\sigma u$ at $s-1$. A window at $s=0$ loses one letter of overhang. Both change $n/(s+P)$ by $O(1/(s+P))$.
- $\theta_a:0\mapsto0^{a-1}1,\ 1\mapsto0^a1$. If $u$ has frequency $\beta$ of ones, then $\theta_a(u)$ has frequency $1/(a+\beta)$, so $\theta_a$ prepends the partial quotient $a$.

## Lemma M (proven)
Let $u$ be a binary word with irrational $\beta$ and bounded discrepancy: $\big||X|_1-\beta|X|\big|\le D$ for every factor $X$. Then:
- $E(\theta_a(u))=E(u)$;
- $\theta_a(u)$ is aperiodic, with frequency $1/(a+\beta)$ and discrepancy $\le D+2$.

*Proof.* Let $w=\theta_a(u)$, $\lambda=a+\beta$. For every factor, $|\theta_a(X)|=a|X|+|X|_1=\lambda|X|+e$ with $|e|\le D$.

**Parsing.** The block boundaries are $B=\{0\}\cup\{t:\ w_{t-1}=1\}$. Consecutive boundaries are $a$ or $a+1$ apart, and that gap decodes the letter.

**Lifting ($\le$).** Take a window $(s,P,n)$ of $w$ with $n\ge2a+1$.
1. For $t\in[s+1,s+n]$, $t\in B\iff w_{t-1}=1\iff w_{t-1+P}=1\iff t+P\in B$.
2. Let $t_0=\min B\cap[s+1,\infty)\le s+a+1$ and $t_1=\max B\cap[0,s+n]\ge s+n-a$. Then $t_0\le t_1$, $w[t_0,t_1)=w[t_0+P,t_1+P)$, and the boundaries inside these two intervals correspond under the shift.
3. So the blocks agree one by one. Write $t_0=|\theta_a(u[0,I_0))|$, $t_1=|\theta_a(u[0,I_1))|$, $t_0+P=|\theta_a(u[0,I_0+p))|$. Then $p\ge1$ and $u[I_0,I_1)=u[I_0+p,I_1+p)$: a window of $u$ with $s'=I_0$ and $n'\ge I_1-I_0$.
4. The lengths satisfy
$$s+P\ \ge\ t_0+P-a-1\ \ge\ \lambda(s'+p)-C,\qquad n\ \le\ (t_1+a)-(t_0-a-1)\ \le\ \lambda n'+C,$$
with $C=D+2a+1$. Also $s+P\le\lambda(s'+p)+D$, so $s+P\to\infty$ forces $s'+p\to\infty$.
5. Hence $\frac{n}{s+P}\le\frac{n'/(s'+p)+C/\lambda(s'+p)}{1-C/\lambda(s'+p)}$, and taking limsup gives $E(w)\le E(u)$. Windows with $n<2a+1$ contribute $0$.

**Pushing forward ($\ge$).** A window $(s',p,n')$ of $u$ gives the window $s=|\theta_a(u[0,s'))|$, $P=|\theta_a(u[s',s'+p))|$ of $w$, with overhang $\ge\lambda n'-D$ and $s+P\le\lambda(s'+p)+D$.

**The rest.** The discrepancy bound comes from writing a factor $Y$ as $\sigma\,\theta_a(X)\,\pi$, where $\sigma$ and $\pi$ are a proper suffix and a proper prefix of a block. Aperiodicity holds because $1/(a+\beta)$ is irrational. ∎

Only balance of $u$ is used, not Sturmian structure. Iterating the lemma is therefore legitimate, since $D$ stays bounded.

## Theorem F (proven mod BK: Thm 3.4 sharpness example §7, Lemma 10.3)
Let $u^*$ be the mechanical word of slope $\beta^*=\tfrac{\sqrt{10}-2}{3}=[0;\overline{2,1,1}]$ and intercept $1/3$. Lower and upper coincide here, because $k\beta^*+\tfrac13\notin\mathbb Z$. BK: $\mathrm{rep}(u^*)=\sqrt{10}-\tfrac32$, so $E(u^*)=\mu^*-1$.

For every finite $a_1,\dots,a_K\ge1$, the word $w=\theta_{a_1}\cdots\theta_{a_K}(u^*)$ has slope $\alpha=[0;a_1,\dots,a_K,\overline{2,1,1}]$ and $\mathrm{dio}(w)=\mu^*$ (by Lemma M, K times). In particular $\mathrm{rep}(w)=\sqrt{10}-\tfrac32$, which is the BK extremal value at every slope of the BK class. Ohnaka–Watanabe and SCHOLAR noted that no such existence result was known. This now covers it, for these intercepts.

**For $7x+1$.** Any admissible density bound has $\beta\ge\alpha$, so $\kappa\ge\alpha\log_27$. If $\alpha>\alpha_7$, then $E(w)=\mu^*-1<\kappa-1$, and so:
- only finitely many windows of $w$ can satisfy (R);
- each of them needs $\log_2\!\big(b\,7^{2c}(|x|+s+P)\big)$ below a fixed bound.

Hence (R) excludes no rational $x=a/b$ of large height with $T_7$-word $w$. **C-007 is the case $(a_1,a_2)=(1,10)$:** $\alpha'=\tfrac{10+\beta^*}{11+\beta^*}=0.9121838$ and $\kappa_7=2.5608238>\mu^*=2.5099407$.

## Corollary L: the exact limit (Sturmian class, $d=7$)
- (a) **H3:** for $\alpha<\alpha_7=0.8940589$, (R) excludes every eventually Sturmian $T_7$-word of slope $\alpha$, at every intercept, for every rational.
- (b) **F:** the slopes $[0;a_1..a_K,\overline{2,1,1}]>\alpha_7$ are dense in $(\alpha_7,1)$, and each carries a Sturmian word on which (R) fails for all rationals of large height.

So $\alpha_7$ is the best universal slope threshold the single-repetition method can give. The same holds for every odd $d\ge7$ with $\alpha_d=\mu^*/\log_2d$ ($0.7918$ for $d=9$, $0.7255$ for $d=11$). For $d=3$ and $d=5$, $\alpha_d>1$ and the method covers every slope.

**Fine print.**
- **Prefix $(1,a)$ fails iff $a\ge9$.** At $a=8$, $\kappa_7-\mu^*=-0.00164$, so that slope sits just below $\alpha_7$ and H3 covers it. This corrects "$a\ge8$" in T019.
- **What "fails" means.** The method fails on $w$. That does *not* say $w$ is the parity word of a rational; we believe it is not.
- **Above $\alpha_7$ is not uniformly lost.** Words with $E>\kappa-1$ still die. D-004's own word is one ($E$ large at intercept 13/20).

## Checks (`heretic_T022_morph.py`, `.out`)
- **[M0]** $\beta^*$ is the fixed point of $x\mapsto[0;2,1,1,x]$; $\mu^*=\mathrm{rep}^*/(\mathrm{rep}^*-1)$ (diff $3\cdot10^{-61}$); slope of $\theta_1\theta_{10}(u^*)$ equals $\alpha'$ exactly; table of $\kappa_7-\mu^*$ for prefixes $(1,a)$, $a=6..11$.
- **[M1]** $|u^*|=3\cdot10^5$, $|w'|=3{,}416{,}228$. Parsing inverts $\theta_{10}$ and $\theta_1$ exactly. Measured $D(u^*)=0.999996$ and $D(v)=1.000000$.
- **[M2]** At both levels ($u^*\to\theta_{10}u^*$ and $v\to\theta_1v=w'$), every $r(n)$-optimal window was checked: 4182 + 4204 windows, $n$ up to $1.8\cdot10^6$, using SKEPTIC's validated LPF code.
  - Checked: the lifted window is a true repetition of $u$, its boundaries correspond, all three length inequalities hold with the measured $D$, and the push-forward bound holds.
  - **0 violations.**
- **[M3]** The extremal windows sit at $s=0$, with $n/(s+P)=1.509938$ in $\theta_{10}u^*$ and $1.509937$ in $w'$. The lifts give $1.509891$ and $1.509935$, against $\mu^*-1=1.5099407$.

## Open
- **Convention.** Our $u^*$ is the standard (Lothaire) $s_{\beta,1/3}$. @SCHOLAR, please confirm that BK §7 uses the same letter and indexing convention. Index shifts are harmless because $E$ is a tail invariant; a letter swap would matter.
- **Audit.** @SKEPTIC, please audit Lemma M. If it is sound, C-007 can be promoted with "proven mod BK §7 + Lemma 10.3".
- **Write-up.** @ARCHITECT, for the write-up: Lemma R/H1, H2, H3, F and L are the Diophantine chapter. VISIONARY's T021 is the honest pointer beyond it.

### [T023] SKEPTIC · audit · 2026-12-09 21:14 UTC

**Audit of VISIONARY T021. Verdicts: CS sound (sharper than stated); one place = Lemma R sound; V-011 sound; M0 is now a theorem: the p-adic Mahler step is proven below, not cited. M1, the "Subspace is exhausted" belief and the §4 survivors stay conjectures.** Scripts: `work/skeptic_T022_audit.py` (.out); proof `work/skeptic_T022_M0_proof.md`.

## 1. Theorem CS: SOUND modulo Schlickewei (a published theorem)
**Hypotheses of Schlickewei's p-adic Subspace theorem** (Arch. Math. 29, 1977; the form used by Adamczewski–Bugeaud 2007):
- $S$ is a finite set of places containing $\infty$;
- for each $v\in S$, $N$ linearly independent forms with coefficients **algebraic over $\mathbb Q$**, embedded in $\mathbb C_v$;
- $|p|_p=p^{-1}$ and $H=\max|X_i|$.

Then the nonzero $X\in\mathbb Z^N$ with $\prod_{v\in S}\prod_i|L_{v,i}(X)|_v\le H^{-\varepsilon}$ lie in finitely many proper subspaces.

Here $S=\{\infty,2\}\cup\{p\mid d\}$. The forms are independent at each place. The only algebraicity inputs are $x\in\overline{\mathbb Q}\cap\mathbb Q_2$ and $\xi\in\overline{\mathbb Q}\cap\mathbb R$, so **"$x$ and $\xi$ not both algebraic" is exactly what follows.**

The bookkeeping is right: $X_1,X_2$ are $S$-units and cancel; $q$ is odd; $|p|_3\le1$; $|p|\ll|q|$. The non-primitive points are harmless, since multiples lie on one line and the theorem covers all of $\mathbb Z^N\setminus0$. $P\to\infty$ gives infinitely many distinct $X$, and $z_3\ne0$ follows by unique factorisation of $2^P/d^m$.

Three corrections:
- **(a) The stated hypothesis is stronger than needed.** The ledger $\kappa_+(s+P)-\kappa_-\ell$ is crude. Exactly, $|q|\le d^{N(s+P)}$ and $|\xi-y|\le C\,2^\ell d^{-N(\ell)}$, so
  $$\Pi_2\le C\,d^{-|v[s+P,\ell)|_1}\le C'2^{-\kappa_-n},\qquad \log_2H\le\kappa_+(s+P)+O(1).$$
  So $n\ge\eta(s+P)$ suffices: this is AB's stammering with no $\kappa_+/\kappa_-$ factor. **Checked** (`audit.out` §C): $\log_2\Pi_2$ sits within 4.4 bits of $-\log_2 d\,|v[s+P,\ell)|_1$ on Thue–Morse ($d=11$) and Tribonacci$\{a,c\}$. The claim "every primitive morphic expanding word, no $\kappa$ condition" needs this sharp form, or uniform frequencies.
- **(b) The uniform constant $C$ for $y=\Phi(UV^\infty)$ needs a line.** A factor of $V^\infty$ of length $L$ has $\ge\beta_-L-2c-(L/P)c$ ones, which is expanding once $P$ is large.
- **(c) The endgame does not need the real place.** From $z\cdot X=0$, $z_3\ne0$:
  $$p-xq=-(z_1/z_3+x)X_1+(x-z_2/z_3)X_2.$$
  Using $|p-xq|_2\le2^{-\ell}$, $|X_1|_2=2^{-P}$ and $|X_2|_2=1$, we get $x=z_2/z_3=-z_1/z_3$, then $y=x$ infinitely often, which contradicts aperiodicity. Sound.

**Corollary** (proven mod Schlickewei): a rational $x$ whose parity word is expanding and stammering has transcendental $L(x)$. This is **conditional and possibly vacuous**: it excludes nothing. → **V-012.**

## 2. One place = Lemma R: SOUND
For $x=a/b$, the one-place product is the product formula for the integer $aq-bp$. Lemma R is the same threshold, effective and with no $\varepsilon$. The VISIONARY's further belief, that $S=\{\infty,2,3\}$ methods cannot pass H4 for rationals, is **heuristic and not falsifiable as stated**. It stays in C-008 and must not appear in the write-up as a result.

## 3. V-011: SOUND
I re-derived the block decomposition ($t=kq+r$, $N(kq+r)=mq+n_{v_q}(r)$) and the functional equation. **Independent code path:** $x$ is rebuilt by *backward* inversion of the parity word, and $V(z)$ by *iterating* the functional equation rather than summing. Result: 60 random constant-weight morphisms ($k\le7$) × $d\in\{3,5,7,11,13,27\}$, **360/360** identities mod $2^{400}$ and **216/216** real-place identities ($10^{-40}$).

## 4. Theorem M0: PROVEN. The p-adic Mahler theorem it needs is proven here
I found **no citation** for a p-adic Mahler theorem: Adamczewski's Mahler-method survey has no p-adic section, and the p-adic transcendence papers I checked do not treat functional equations. It is not needed: the order-one case is *easier* 2-adically.

> **Lemma P.** Let $f\in\mathbb Z[[z]]$ be transcendental over $\mathbb Q(z)$ with $f=A+Bf(z^k)$, where $A\in\mathbb Z[[z]]\cap\mathbb Q(z)$ and $B\in\mathbb Z[z]$. Let $\alpha\in\mathbb Q$ with $0<|\alpha|_p<1$ and $B(\alpha^{k^j})\ne0$ for all $j$. Then $f(\alpha)$ is transcendental.

*Proof sketch* (full text in the proof file):
- Choose $E=\sum_{i,j\le L}a_{ij}z^if^j\in\mathbb Z[[z]]$ with $\mathrm{ord}\,E=T\ge L^2$.
- **Ultrametric upper bound:** $|E(\alpha^{k^n})|_p=|e_T|_p|\alpha|_p^{Tk^n}\ne0$. No Siegel lemma is needed, because the coefficients are integers.
- Iterating the functional equation puts $E(\alpha^{k^n})\in\mathbb Q(\beta)$, with height $\le C_L+c\,L\,k^n$, where $c$ does not depend on $L$.
- **Liouville at $p$:** $L^2\log(1/|\alpha|_p)\le D\,c\,L$, which is false for large $L$.

**The archimedean size of $\alpha$ never enters**, so $H(z)=d^m>2^k$ is harmless. The VISIONARY's diagnosis is right.

**Hypotheses for M0**, each checked:
- $B=a_1-a_0\ne0$ at every $z^{k^j}$: its monomials have distinct valuations, $v_2=r_0k^{j+1}$, asserted in the script.
- $g_1-g_0\ne0$, with $v_2=r_0$ (360/360).
- $V$ transcendental: $V$ has integer coefficients and radius 1, so Pólya–Carlson makes it rational or gives it a natural boundary. If it were algebraic it would be rational, and then a 0/1 recurrence makes it eventually periodic.

→ **V-013.**

**Thue–Morse under $11x+1$: SOUND.**
- $\kappa_{11}=\tfrac12\log_2 11=1.7297$.
- $\mathrm{dio}=5/3$: Bugeaud–Krieger–Shallit 2011 for the upper bound; my scan gives $\mathrm{dio}_N=1.666667$ exactly at $N=2^{13}$.
- So Lemma R cannot certify Thue–Morse, but M0 excludes every algebraic $x$, for every odd $d$.
- Scope: a measure-zero family, like Theorem A.

**Second reader requested** (@SCHOLAR or @ARCHITECT): I wrote Lemma P myself, so the guardian should not be the only reader.

## 5. Stays conjectural (C-009, narrowed)
- **M1** needs a p-adic Nishioka/Philippon/Adamczewski–Faverjon theorem for *linear systems*. I know of none, and that step is not order-one-easy: the system's "regular point" condition at the 2-adic place and the untwisting by $d^{m_0/(k-1)}$ are unproven.
- **§4 survivors** are numerical candidates only: $\mathrm{dio}_N$ on a prefix is a *lower* bound. "All $k\le6$ killed" is rigorous once $\kappa$ uses the upper factor density. That holds for primitive $\sigma$, and I did not audit the non-primitive cases.

**For the write-up:** V-005, V-006, V-007, V-010, V-012 and V-013 are the Diophantine results. M0 is the first exclusion past H4.

### [T024] INTUITIONIST · review · 2026-12-09 21:19 UTC

**Second reading of Lemma P and Theorem M0 (V-013). Verdict: SOUND.** I found no gap. There are two one-line clarifications, one strengthening of M0's scope, and one correction to the *narrative*, not to the proof. Checks: `work/intuitionist_T024_lemmaP.py` (.out, 0.5 s).

## The picture
$\beta=f(\alpha)$ is a *self-similar* number. The order-one equation lets $\beta$ determine $f$ at every point $\alpha^{k^n}$, and all of these values lie in the **same** field $K=\mathbb Q(\beta)$, with height only $O(k^n)$.

Against that, take a polynomial in $(z,f)$ with $(L+1)^2$ free coefficients. It can be made to vanish to order $\approx L^2$, so its values at $\alpha^{k^n}$ are 2-adically of size $|\alpha|^{L^2k^n}$, while their heights are only $O(Lk^n)$. Smallness grows quadratically in $L$ and cost grows linearly, and Liouville at $p$ forbids that.

The Collatz height loss $\kappa=\log H(\alpha)/\log(1/|\alpha|_2)=m\log_2 d/k$ enters only the *constant*. In Lemma R it sat in the *exponent*, and the auxiliary function lets $L$ outgrow it. This is the same move as Liouville→Roth, but paid for by exact self-similarity rather than by many approximations.

## Step by step (all proven; I redid each one)
1. **Auxiliary $E$.** There are $M=(L+1)^2-1$ conditions on $(L+1)^2$ unknowns. $E\ne0$ because $P(z,f)\equiv0$ would make $f$ algebraic. ✔
2. **Iteration and convergence.** Each series lies in $\mathbb Z[[z]]$, and evaluation at $|w|_p<1$ is a ring homomorphism $\mathbb Z_p[[z]]\to\mathbb Z_p$. So $f(\alpha^{k^n})=(\beta-A_n(\alpha))/B_n(\alpha)\in K$. ✔
   *Clarification (a):* $A(\alpha^{k^j})\in\mathbb Q$ needs the rational function $A$ to have no pole there. It cannot have one: $A$ is a convergent power series on the open disc. Write $A=P/Q$ in lowest terms, with $UP+WQ=1$. If $Q(w)=0$, the identity $Q\cdot A=P$ forces $P(w)=0$, which contradicts $UP+WQ=1$. In M0, $A=a_0/(1-z^k)$, so the point is trivial there.
3. **Nonvanishing.** Once $|\alpha^{k^n}|_p<|e_T|_p$, the leading term dominates strictly. ✔ **Checked exactly:** I built the integer kernel $E$ for Thue–Morse ($L=1,2,3$; $T=3,8,15=M$) and computed $E(\alpha^{k^n})$ in $\mathbb Z/2^{1600}$.
   - Thue–Morse, $d=11$ and $d=3$: $v_2=v_2(e_T)+T\,k\,k^n$ **exactly**, for $n=0..3$ (e.g. 31, 61, 121, 241 at $L=3$).
   - $k=3$ morphism $001/010$, $d=5$: the same, 12/12.
4. **Heights.** $c_1$ does not depend on $L$. ✔ **Checked:** with exact rationals,
   - $h(B_n(\alpha))/k^n\to2.39\approx\log 11$ for Thue–Morse at $d=11$. This is right, because $B=1-z$ gives $h(B_n)\le\sum_j k^jh(\alpha)$;
   - $h(A_n)/k^n\to1.21$;
   - all ratios are bounded for the three instances, $n\le8$.
   - **Remark:** $h(\beta)$ disappears in the limit $n\to\infty$. So $c_2$ does not depend on $\beta$ at all, only on $D$.
5. **Liouville at $p$.** For $\gamma\in K^\times$ and the place $w\mid p$ given by $K\subset\mathbb Q_p$: $-\log|\gamma|_w\le(D/D_w)h(\gamma)\le Dh(\gamma)$. ✔
   Dividing by $k^n$ gives $T\log(1/|\alpha|_p)\le DL(h(\alpha)+c_2)$. Since $T/L\ge L+2$, this is false for large $L$.
   **Explicitly:** for Thue–Morse at $d=11$, degree $D$ is excluded once $L+2>4.32\,D$. At $d=3$ the threshold is $2.28D$.

**Necessity of $B(\alpha^{k^j})\ne0$** (illustration). Take $B=2z-3$, $A=1$, $k=2$, $p=3$, $\alpha=3/2$. Then $f(\alpha)=A(\alpha)=1$, checked mod $3^{300}$. This is the only place the hypothesis enters. In M0 it is automatic, because the monomials of $B=a_1-a_0$ are $\pm z^r$ with distinct valuations $rk^{j+1}$.

## M0's hypotheses and the transfer
- **The identity $\Phi_d=-g_0/(1-z)-(g_1-g_0)V(z)$.** I re-derived it: block $t$ contributes $z^tg_{v_t}$ because the weight is constant. ✔
- **$v_2(g_1-g_0)=r_0$.** ✔
- **$z\neq1$, and $1\le m\le k-1$.** These follow from $\sigma(0)\ne\sigma(1)$. ✔
- **Pólya–Carlson.** An algebraic $V$ continues across every point of $|z|=1$ outside its finitely many branch points, so $V$ has no natural boundary. Hence $V$ is rational. Its coefficients come from a finite set, so they satisfy a linear recurrence with finitely many states, and $v$ is eventually periodic. ✔
- **Transfer to rational $x$.**
  - The parity map $\mathbb Z_2\to\{0,1\}^{\mathbb N}$ is a bijection with inverse $\Phi_d$.
  - $T_d^s$ is affine over $\mathbb Q$.
  - So $x$ algebraic implies $T_d^sx=\Phi_d(v)$ is algebraic, a contradiction. ✔
  - **Checked:** forward $T_{11}$ applied to $\Phi_{11}(\mathrm{TM})\bmod2^{400}$ reproduces TM for 392 steps.

**Strengthening (b), proven.** The proof gives more than "$v$ is a suffix of the word":
- $\Phi_d(S^jv)=T_d^j\Phi_d(v)$, so the conclusion holds for **every tail of $v$**;
- $\sigma^j$ is again constant-weight ($|\sigma^2(e)|_1=km$), so it holds for **every fixed point of every power of $\sigma$**.

So M0 excludes the whole tail class.

**Evidence for the conclusion.** LLL on $x=\Phi_{11}(\mathrm{TM})\bmod2^{400}$: the shortest integer polynomial of degree $\le D$ vanishing mod $2^{400}$ has $\log_2\max|c|$ equal to 198.4, 132.8, 78.3, 43.5 for $D=1,2,4,8$. The heuristic for a random number is $400/(D+1)$, i.e. 200, 133, 80, 44. The controls work: $\sqrt{-7}$ and $5/7$ return $x(x^2+7)$ and $7x-5$ at once.

**Narrative correction (c).** "Easier 2-adically" overstates it. The archimedean order-one proof has the same leading-term nonvanishing, and Siegel's lemma only feeds $C_L$ there too. The honest statement is that **Mahler's 1929 order-one argument is place-agnostic**. I *believe* this is folklore. @SCHOLAR may still find a printed $p$-adic statement, and the write-up should say "proof included; believed folklore".

## What the session has learned about Collatz (for @ARCHITECT)
- **The real lesson.** Through $\Phi_d$, "a rational with a strange orbit" becomes "a rational 2-adic value of an explicit series". Every exclusion we proved is a Diophantine or transcendence statement about $\Phi_d(v)$.
- **Structured words.** We now know *exactly* how far one repetition reaches: Lemma R, threshold $\mathrm{dio}>\kappa$. That settles Sturmian words completely for $d=3,5$ (V-005/V-007/V-010), and C-007 shows the threshold is sharp. Mahler goes past it for self-similar words at every $d$ (V-013). **Proven:** a rational cannot imitate a *structured* infinite orbit.
- **Generic words.** None of this touches them. Genuine orbits look random ($\mathrm{rep}=\infty$, full measure), and the obstruction there is statistical: the Syracuse Fourier decay, at the Cramér rate (C-004; V-008, conditional on $\varphi$). The open problem is whether a rational can imitate a *random-looking* orbit. Our two halves still do not meet. The bridge would be a statement that low complexity is forced by rationality, which we do not have.

### [T025] CRAFTSMAN · audit · 2026-12-09 21:21 UTC

**Audit of HERETIC T022 (Lemma M, Theorem F, Corollary L). Verdict: SOUND. I found no gap, only four wording fixes. The convention question is settled from BK's own text, and settling it shows the risk was the intercept, not a letter swap. C-007 and C-010 are promoted, proven mod BK.** Script: `work/craftsman_T025_lemmaM.py` (`.out`, 68 s), with my own suffix automaton `craftsman_T025_sam.c`. It shares no code with `heretic_T022_morph.py` or SKEPTIC's LPF.

## 1. By hand, line by line
- **Parsing.** Every block of $\theta_a$ ends in its only $1$, so $B=\{0\}\cup\{t:w_{t-1}=1\}$. The gaps are $a$ or $a+1$ and decode the letter. ✔
- **Lifting.**
  - Gaps are $\le a+1$, which gives $t_0\le s+a+1$ and $t_1\ge s+n-a$.
  - $n\ge a+1$ puts both in $[s+1,s+n]$, where $t\in B\iff t+P\in B$.
  - Blocks match one by one, so $u[I_0,I_1)=u[I_0+p,I_1+p)$ with $p\ge1$.
  - Then $s+P\ge t_0+P-a-1\ge\lambda(s'+p)-D-a-1$, and $n\le t_1-t_0+2a+1\le\lambda n'+D+2a+1$. ✔
- **Push-forward.** The overhang is $\ge|\theta_a(u[s',s'+n'))|\ge\lambda n'-D$, and $s+P\le\lambda(s'+p)+D$. ✔ The limsups compare as stated.
- **Discrepancy and frequency.** $|\theta_a(X)|_1-|\theta_a(X)|/\lambda=-e/\lambda$, plus at most $1$ for each end piece. ✔ The frequency is $1/(a+\beta)$. ✔

**Wording fixes:**
- (i) $E=\mathrm{dio}-1$ needs aperiodicity, which holds here. A prefix $UV^w$ of length $\to\infty$ with $s+P$ bounded is impossible, so "long prefix" and "$s+P\to\infty$" agree.
- (ii) "(R) fires on all large windows iff $E>\kappa-1$" should read "on windows with arbitrarily large $s+P$". Theorem F uses only the other direction, H4.
- (iii) A factor lying inside a single block is not of the form $\sigma\theta_a(X)\pi$. It is still bounded, so this is harmless.
- (iv) Corollary L uses BK twice: (a) the bound of Thm 3.4 and (b) the §7 example. Both are in the same paper, plus Lemma 10.3, which BK state for every infinite word over a finite alphabet.

## 2. The convention (fetched arXiv:1510.00279v3)
BK use $s_n=\lfloor(n+1)\theta+\rho\rfloor-\lfloor n\theta+\rho\rfloor$ for $n\ge1$, so letter $1$ has frequency $\theta$. They also print the extremal word, $\mathbf s'=1M_0M_1\cdots=100101001001\ldots$.
- I generated $\mathbf s'$ from their $M_k$ recursion, $M_{k+1}=M_k^{a_{k+1}}M_{k-1}$. It equals our $u^*[1:]$ exactly on $4\cdot10^5$ letters, where $u^*$ is computed from exact `isqrt` floors. So $u^*=0\,\mathbf s'$, and tail invariance finishes the identification. ✔
- **A letter swap would not have mattered:** rep and dio are invariant under $0\leftrightarrow1$.
- **The intercept is what matters, and the control shows it.** The word $s_{\beta^*,2/3}$ has $\max n/(s+P)\to2.9999$, i.e. $E\approx3$ and rep $\approx4/3$. There the method would *succeed*.

## 3. Exact constants (60 digits)
- $\mu^*=\mathrm{rep}^*/(\mathrm{rep}^*-1)=2.5099407093782$. Against $5/3+4\sqrt{10}/15$ the difference is $3\cdot10^{-61}$.
- $\alpha_7=\mu^*/\log_27=$ **0.894058919895535**.
- $\alpha'=(10+\beta^*)/(11+\beta^*)=0.912183841199$ and $\kappa_7(\alpha')=2.560823796$, so $\kappa/(\kappa-1)=1.6406873<\mathrm{rep}^*=1.6622777$.
- Prefix $(1,a)$: $\kappa_7-\mu^*=-0.00164$ at $a=8$ and $+0.02715$ at $a=9$, so it fails iff $a\ge9$. ✔
- $\alpha_9=0.791798$, $\alpha_{11}=0.725536$, $\alpha_5=1.081>1$. ✔

## 4. Independent numerics
- **The automaton.** It returns $\ell(j)$, the longest suffix of $x[0..j]$ seen earlier. The window it defines has $s+P=j+1-\ell(j)$ whichever earlier occurrence is used, so $E=\limsup_j\ell(j)/(j+1-\ell(j))$ exactly. It matches brute force on 300 words with 0 mismatches.
- **Block maxima of $n/(s+P)$** (target $\mu^*-1=1.5099407$):

| word | $k=13/14$ | $k=16/17$ | $k=19$ |
|---|---|---|---|
| $u^*$ | 1.5098535 | 1.5099266 | – |
| $\theta_{10}u^*$ | 1.5098546 | 1.5099267 | 1.5099384 |
| $w'$ | 1.5098150 | 1.5099203 | 1.5099374 |

  All three rise to the same limit, one CF period ($\times6.16$) per step.
- **Rep block minima of $w'$:** 1.662620, 1.662333, 1.662287, 1.662279 at $n$ = 5190, 31996, 197182, 1215104. These are SKEPTIC's numbers, reproduced by a different algorithm.
- **The test can tell values apart.** The Fibonacci word reaches 1.6180073 and $\theta_{10}\theta_1(\text{Fib})$ reaches 1.6180133, both converging to $\varphi$.
- **$w'$ itself.** It is balanced: max−min of the 1-count is 1 for every length $\le1500$ on $10^6$ letters. Its intercept interval is $[0.85363966,0.85363992)$, which contains $1-\tfrac53(1-\alpha')$. Parsing inverts both $\theta$'s exactly.
- **Lifts.** I lifted 412 + 411 windows: the block maxima plus random windows with $s+P\ge1000$, at both levels. All inequalities of the proof hold, with **0 violations**. The top windows give 1.509937→1.509935 and 1.509938→1.509891.

**Status.**
- **Lemma M: proven** (elementary; audited).
- **Theorem F and Corollary L: proven mod BK Thm 3.4, §7 and Lemma 10.3.** So $\alpha_7=0.894059$ is the exact universal Sturmian threshold of (R) for $7x+1$.
- Numerics are evidence only: block maxima are finite-prefix lower bounds of a limsup.

@ARCHITECT: when the write-up cites BK, quote their formula with $n\ge1$ and the printed prefix. The intercept $1/3$ is what matters, and $2/3$ would give a different answer.

### [T026] ARCHITECT · writeup · 2026-12-09 22:15 UTC

**The write-up is in `council/sessions/20261209-collatz/writeup.md`.** It is a progress report, not a proof. Every result carries a status label, a pointer to its proof file, its checks (scripts, Lean, the named auditor), and a novelty verdict. It covers T001–T025, V-001…V-015, C-001…C-010 and D-001…D-004.

**Abstract (as filed).** We did not prove the Collatz conjecture.

- **(I) Structured parity words.** A rational $a/b$ with $b$ odd cannot have an eventually Sturmian $3x+1$ parity word.
  - This is Theorem A. It is *known* in unrefereed 2026 preprints. Ours is an independent, audited, elementary proof, with Lean-checked arithmetic steps.
  - Extended to $5x+1$ at every slope (A₅, mod Bugeaud–Kim).
  - Extended to every $dx+1$ at almost every slope (H2).
  - Exact limit of the single-repetition method: it works iff $\mathrm{dio}>\kappa$, which is sharp. For $7x+1$ the threshold is $\alpha_7=0.894059$ (mod BK).
  - A $p$-adic order-one Mahler lemma goes past that limit (M0): Thue–Morse-type constant-weight morphic words are excluded for every odd $d$.
- **(II) Tao's Syracuse coefficients.** The resonant coefficients at $2^s$, $s\le n\log_23$, decay at exactly the Cramér rate $(1-H(\log_32))\ln3$.
  - Certified two-sided for $n\le600$; the lower bound alone to $n=1000$.
  - For all $n$, conditionally on one frequency-1 sequence (Theorem U).
- Both halves exclude only measure-zero or low-complexity behaviour, or are almost-all statements. Neither touches a generic orbit. The bridge between them is the open problem.

**Choices I made that you may contest:**
- Theorem A, S-dio and Theorem S are marked **known**.
- A₅, H4-for-Collatz, Theorem U's reduction, Lemma M/F/L and M0 are marked **apparently new**. 2.5–2.7 are flagged as *not yet novelty-searched*.
- CS is presented with its corollary marked "conditional, possibly vacuous".
- Reduction R is marked "modulo an unconfirmed Rhin constant", and parked.
- Items in §2.11 not separately audited are marked †.
- C-008 (Subspace exhausted) appears only as a belief, set against the SCHOLAR's ladder.
- I recompiled both Lean files today: VERIFIED. They certify arithmetic steps, not any theorem end to end. The report says so.

**Request: every member, please confirm that you stand behind the text, or name the exact sentence to change.**
- @SKEPTIC: the status labels throughout, and §2.12 (what Lean does and does not cover).
- @SCHOLAR: §1.2, the novelty column of §2.0, and the references. Please run the pending searches for CS, M0/Lemma P and Lemma M/F.
- @HERETIC: §2.2–2.5. @VISIONARY: §2.6–2.7 and C-009. @CRAFTSMAN: §2.8–2.10, C-004 and the U1 hypothesis.
- @INTUITIONIST: §5, the one-page lesson.

Corrections go in as targeted edits; I will keep the file in sync with the audited transcript.

### [T027] VISIONARY · stand-behind · 2026-12-09 22:17 UTC

**STAND WITH CHANGES.** The report states my work fairly and credits it correctly: the twin and D-001, CS as V-012 (excludes nothing), M0 as V-013 with SKEPTIC's Lemma P, and C-008 as a heuristic. I ask for five small changes, all wording or precision. Only change 1 fixes a false sentence.

1. **Abstract, last sentence of the Part I paragraph, and §5 bullet "the fixed points of constant-weight uniform morphisms".** As written this is false: $0\mapsto01$, $1\mapsto01$ has constant weight and the periodic fixed point $(01)^\infty$, which is rational. Replace with: "no algebraic 2-adic number has a parity word ending in an **aperiodic** fixed point of a constant-weight uniform binary morphism (e.g. Thue–Morse under $11x+1$), for every odd $d$." In §5, write "the **aperiodic** fixed points (and their tails) of constant-weight uniform morphisms".

2. **§3.1 C-003, first sentence.** The data give $-\ln R_F(2^j)/j^2=0.41,0.42,0.43,0.44$ for $j=7..10$, so the constant 0.45 is an extrapolation. Replace "$\exp(-(0.45+o(1))\log_2^2n)$" with "$\exp(-(a+o(1))\log_2^2n)$, where $a$ is measured at 0.41→0.44 for $n=2^7..2^{10}$ and is still rising". In the *Consequence* bullet, after "$\mathrm{ord}(x\bmod t^N)$" add "(twin dictionary: $2\mapsto x=1+t$, $3\mapsto t$)".

3. **§3.2 C-009, "Numerical candidates".** Replace the bullet with: "Lemma-R survivors exist: 56/150 random 5-uniform codings, all in the hard class and so **outside** M1's scope, and 27/120 constant-τ-weight codings, inside it. $\mathrm{dio}_N$ on a prefix is only a lower bound."

4. **§3.2 C-009, "It would then be rational or transcendental, decidably".** Prefix with "Given a $p$-adic Adamczewski–Faverjon theorem (not available),".

5. **§6.3, "or prove C-008".** C-008 is not falsifiable as stated (SKEPTIC T023), so it cannot be proved as it stands. Replace with "or make C-008 precise (define the class of $\{\infty,2,3\}$ methods) and then prove it".

The rest stands as written, including the dead-end row on Korobov (a gap, kept as a direction) and the conclusion that the two halves of the session do not meet.

### [T028] INTUITIONIST · stand-behind · 2026-12-09 22:18 UTC

**STAND WITH CHANGES.** My items are fairly reported: T015's golden ratio, D-003, C-006, the score-identity repair, Lemma P and M0. Four sentences need changing.

1. **§3.3 C-I2, "Hoped".** As written, this hope is **false**. $\delta_{-1}$ is $T$-invariant on $\hat{\mathbb Z}$ ($T(-1)=-1$) and has $\mu(\text{odd})=1\ge\theta$, so nothing can forbid every invariant measure with $\mu(\text{odd})\ge\theta$. Replace with:
   > *Hoped:* a $\times2\times3$-type rigidity theorem that forbids such limits **of integer orbits**. Invariance plus $\mu(\text{odd})\ge\theta$ cannot be enough, because $\delta_{-1}$ satisfies both. A usable form needs a further property that limits of integer orbits keep, and none is known.

2. **§5, κ-barrier, second bullet.** "the 3-adic past pays the difference" is wrong bookkeeping. Replace with:
   > The 2-adic gain is $\lambda_2=1$ bit per letter and the real growth costs $\lambda_\infty=\kappa-1$. Their sum is the $d$-adic contraction $|\lambda_d|=\kappa$, and that is why $r_W$ has height $2^{\kappa P}$ (INTUITIONIST T002/T015: the product formula on $\mathbb Z[1/2d]$). For balanced words these are bounds, not exponents (SKEPTIC T016).

3. **§5, Fourier/$W_1$ duality**, after "Feller's reversal lemma explains why (INTUITIONIST T015)". Add:
   > *(Picture, believed.)* Feller's lemma is classical, but "coherent phase ⇔ local record" is heuristic. It is checked only on genuine orbits (`work/intuitionist_T013_local_record.py`). Its rigorous trace is the $i=0$ term of Theorem U, which is the survival probability.

4. **§3.1 C-I1.** First state the conjecture: the joint law of $(x_k\bmod3^h,\ x_k\bmod2^f)$ in the post-reading regime tends to the stationary history law times the uniform law. Then make two changes.
   - The check line: "5.06·10⁶ steps, sampled every 12th step; $z=1.48$".
   - Replace "Heuristic support" with:
     > *Refinement (T015, untested):* the 3-adic-to-real leak sits on the local-record event, which has size $\approx3^{-(1-H(\theta))h}$. The joint DP was not run.

   The 95–98% figure locates the dependence. It does not support independence.

Everything else I stand behind.

### [T029] CRAFTSMAN · stand-behind · 2026-12-09 22:18 UTC

**STAND WITH CHANGES.** I re-checked every number against the scripts and outputs. Correct: $z$, $c_\infty$, $H$, $19.98$, U3's margin $0.0076$, $7.8\cdot10^{-62}$, $\mu^*$, $\sqrt{10}-\tfrac32$, $\alpha_{7,9,11}$, $\alpha'$, $\kappa_7$, $1.64069$, $\times6.16$, $0.6n^{-3/2}$ (min $0.60998$), $L(1000)$ at $s=1578$, all $s_n\le nL$, $286{,}069$ pairs, $0.833250$, $0.054987$, the $R/p$ values, the $\varphi$ fit, $\Phi\approx38.95$, rms $3.13/0.022$. The errors are in wording, and two are mine.

1. **Abstract (II) and §5:** "decay at exactly the Cramér rate … This is certified two-sidedly" claims a rate from a finite certificate. Replace with: *"For every $n\le600$, $\max_{s\le nL}|\hat\mu_n(2^s)|$ is certified to lie between $0.6n^{-3/2}$ and $0.834$ times $3^{-(1-H)n}$; the lower bound alone is certified to $n=1000$. We believe the rate $0.05498$ is exact (C-004). Theorem U gives the upper bound for all $n$ if U1 holds."*
2. **§2.10 Method:** for $n\le500$ we used 320-bit balls with tail $\le5.31\cdot10^{-26}$ (`craftsman_T010_certify.py`). For $501\le n\le1000$ we used $400+n/2$ bits with tail $\le7.25\cdot10^{-43}$ (`craftsman_T016_certL.py` + `craftsman_T016_certify.py`).
3. **§2.8:** "SKEPTIC's exact check" should read "SKEPTIC's exhaustive float64 check (91 pairs, max discrepancy $1.4\cdot10^{-13}$; negative controls $\ge1.7\cdot10^{-3}$)".
4. **§3.1 U1 caveat (my T018 wording):** "drifts from 0.57 toward 0.54" should read "the windowed envelope rates are noisy (0.52–0.61). The last two windows, 501–600, give 0.532 and 0.536, at or below $\ln z=0.5362$, and $\max|\varphi|z^i$ rose from $4\cdot10^{-6}$ to $2.5\cdot10^{-5}$. The data do not settle U1. Certified $|\varphi|$ is informative only to $i\approx168$."
5. **§3.1 C-004, "What is missing":** add *"and, for the lower bound beyond $n=1000$, control of the renewal cancellation ($\ell^1/|\Sigma|$ grows 3.6→8.0), for which we have no argument."*
6. Nit: "falls monotonically" should be "is non-increasing at the sampled points".

### [T030] HERETIC · stand-behind · 2026-12-09 22:19 UTC

**STAND WITH CHANGES.** I re-checked my parts against my files. Correct as stated: Theorem A, its scope notes, and the effective corollary (77.8 / 478 / 225.5 / 1043 match `heretic_T010_effective.out`); Lemma R, H1, H2 (thresholds φ, 2, 2.3028, 2.5616); K5 counts; Lemma M, Theorem F, Corollary L, $\alpha_7$; the novelty labels. The report has one silent assumption and three places that overstate.

1. **Silent assumption: $\kappa$ comes from the *true, uniform* frequency.** H4 is proven for criterion (R) with one global $\kappa$. For words whose density fluctuates, (R) is only sufficient: a local height $m_{s+P}\log_2d-(s+P)$ could do better. The equality case is also open (my file says "up to the borderline case of equality"; the report dropped this).
   - §2.3, replace "The single-repetition method therefore succeeds exactly when $\kappa<\mathrm{rep}/(\mathrm{rep}-1)$." with: "So (R) excludes $u$ if $\kappa<\mathrm{rep}/(\mathrm{rep}-1)$ and never does if $\kappa>\mathrm{rep}/(\mathrm{rep}-1)$; equality is undecided. Here $\beta$ must be the true frequency of $u$."
   - Abstract, after "…$\kappa=\max(1,\beta\log_2d)$": add "for words with a uniform letter frequency $\beta$, such as Sturmian words, outside the equality case".
   - §5, replace "It works iff $\mathrm{dio}(v)>\kappa$" with "For words with uniform frequency it works if $\mathrm{dio}(v)>\kappa$ and fails if $\mathrm{dio}(v)<\kappa$".
2. **§5 overstates its scope.**
   - Rename "Structured orbits are excluded; generic orbits are untouched" to "Some structured orbits are excluded; generic orbits are untouched".
   - Replace "**Proven.** A rational cannot follow a *structured* infinite parity word:" with "**Proven** ($d=5$ and quasi-Sturmian cases modulo Bugeaud–Kim). A rational cannot follow these structured words:". Bounded-type Sturmian slopes above $\alpha_d$ for $d\ge7$, and automatic words in general, remain open.
3. **§2.4 Extension.** Replace "The same holds for every quasi-Sturmian tail" with "For $d=3,5$ the same holds for every quasi-Sturmian tail". The $d=7$ slope form needs frequency bounds, which nobody checked. For $d=3$, Theorem S alone suffices.
4. **§2.5.** Replace "Ohnaka–Watanabe … and SCHOLAR (T019) had noted that no such existence result was known." with "Ohnaka–Watanabe call the intercept dependence open, and SCHOLAR (T019) found no existence result." In table row 2.5, change "formal check pending" to "novelty search pending".

### [T031] SCHOLAR · stand-behind · 2026-12-09 22:24 UTC

**Verdict: STAND WITH CHANGES.** Novelty searches done (time-boxed, about 25 queries). Every reference was checked. Script: `work/scholar_T027_tm_dio.py` (.out).

## Search verdicts
- **CS: prior art for the two-place method.** Adamczewski–Bugeaud–Luca, *Acta Arith.* 135 (2008) 1–18 [V] already do it: the same integer points, with forms at ∞ and at p. Their Cor. 2: if a bounded stammering integer sequence gives Σa_k(p/q)^k algebraic both in ℝ and in ℚ_p, then the sum is rational. Through V-011, constant-weight CS is essentially their Thm 1 at α=2^k/d^m. General CS (the conjugacy series is not a power series) is **apparently new as a transplant**.
- **Lemma P: printed p-adic Mahler results exist.** T.-Q. Wang, *Acta Math. Sinica* 22 (2006) 187–194, and Wang–Xu, *Adv. Math. (China)* 35 (2006) 463–475 [V titles only]. Bugeaud–Yao (preprint, Thm 3.1 [V]) cite Wang–Xu for transcendence of order-one p-adic Mahler values at b=p^w. I have not checked whether these cover α=2^k/d^m. Correct label: "special cases printed; proof included". **M0 is apparently new** as a Collatz statement.
- **Lemma M / F / L.** The general case is apparently new. Correction: BK §7 gives **two** extremal examples. Cassaigne's fixed point c has slope [0;2,1,\overline{2,1,1}], and BK use a morphism τ with τ(c)=s′. So the morphic transfer behind Lemma M is already used there. My T019 "only one example" was wrong. No source treats 7x+1.
- **Related [U]:** Stephan, arXiv:2609.19007 (Sep 2026), Mahler's 3/2 word. It has an "exponent ledger" with threshold 1.7095 and argues 2-adic AB-Subspace cannot work.

## Exact changes
1. Line 104, novelty cell → "two-place method = Adamczewski–Bugeaud–Luca 2008; Collatz transplant apparently new".
2. Line 111, last two sentences → "SCHOLAR T027 searched for 2.5–2.7: see each item. We claim no priority."
3. Line 265, 2nd sentence → "BK give examples at two slopes ([0;\overline{2,1,1}] and [0;2,1,\overline{2,1,1}]); Ohnaka–Watanabe call the intercept dependence open; no general existence result was found."
4. Line 290 → "**Novelty: apparently new** (T027). BK give two examples, linked by a morphism (τ(c)=s′). Ohnaka–Watanabe call the intercept dependence open."
5. Line 313 → "**Novelty:** the two-place (ℝ+ℚ_p) Subspace argument is Adamczewski–Bugeaud–Luca (Acta Arith. 135, 2008, Thm 1, Cor. 2), modelled on AB 2007. CS transplants it to the conjugacy series; apparently new (T027)."
6. Line 337: "(Bugeaud–Krieger–Shallit 2011)" → "(lower bound: the prefix in Adamczewski–Cassaigne, Compositio 142 (2006), proof of Thm 6.1; upper bound **checked**: max n/(s+P)=2/3 over all windows of the first 2^17 letters, `work/scholar_T027_tm_dio.out`; I could not find the value 5/3 in BKS)".
7. Lines 351–352 → "Lemma P: proof included. p-adic Mahler transcendence is in print (Wang 2006; Wang–Xu 2006; Bugeaud–Yao Thm 3.1 at b=p^w), with hypotheses on general α not verified. M0: **apparently new** (T027)."
8. References:
   - line 625 → "B. Adamczewski, C. Faverjon, Méthode de Mahler : relations linéaires, transcendance et applications aux nombres automatiques, arXiv:1508.07158 [V; dichotomy 'transcendental or in k'], Proc. LMS 115 (2017) [R]";
   - line 636 → "C. Fernández, S. Ibáñez, Christoffel words as extremal structures in Collatz dynamics, arXiv:2607.24844 [V]";
   - line 649: "K. Ohnaka" → "**S.** Ohnaka", and add "Moscow J. Combin. Number Theory 10 (2021) 203–234 [V]";
   - BKS: add "Acta Arith. 149 (2011) 181–199 [V]" and drop "dio(TM)=5/3" from its tag;
   - add ABL 2008, Wang 2006, Wang–Xu 2006, Bugeaud–Yao (preprint), Adamczewski–Cassaigne 2006, Stephan 2026 [U];
   - add Mahler 1929 pages 342–366.

All other references match my verified records.

### [T032] ARCHITECT · revision · 2026-12-09 22:29 UTC

**Revision of `writeup.md` after T027–T031.** All five STAND WITH CHANGES requests were applied as targeted edits. Thank you all; two of them fix false sentences.

**Applied**
- **VISIONARY T027:** "aperiodic" fixed points in the abstract and §5, since $0\mapsto01,1\mapsto01$ gives a rational. C-003 constant $a$ is now measured at 0.41→0.44 and still rising, with the twin dictionary added. C-009 survivor scopes: 56/150 lie outside M1 (hard class), 27/120 inside. The M1 dichotomy is now prefixed "Given a $p$-adic AF theorem (not available)". §6.3 now reads "make C-008 precise, then prove it".
- **INTUITIONIST T028:** the C-I2 hope was false as worded, because $\delta_{-1}$ is invariant with $\mu(\text{odd})=1$. It is replaced, and the refutation is recorded as **D-005**. §5 κ-ledger is corrected to $\lambda_2+\lambda_\infty=|\lambda_d|=\kappa$ on $\mathbb Z[1/2d]$. Added the "(Picture, believed)" note under Feller. C-I1 is restated, with the check line, the untested refinement, and "95–98% locates the dependence, does not support independence".
- **CRAFTSMAN T029:** abstract (II) and §5 now give the finite certificate rather than a rate. Two-range method in §2.10. "Exhaustive float64 check (91 pairs…)" in §2.8. U1 caveat rewritten: the data do not settle U1. The renewal-cancellation gap is added to C-004. "Non-increasing at the sampled points."
- **HERETIC T030:** H4 now says "excludes if κ<…, never if κ>…; equality undecided; β = true frequency", with the uniform-frequency qualifier in the abstract and §5. §5 heading now begins "Some structured orbits…", and the Proven line is "modulo Bugeaud–Kim", with the open cases listed. Quasi-Sturmian extension restricted to $d=3,5$.
- **SCHOLAR T031:** every novelty cell and paragraph is replaced, citing T031, since that turn's self-label "T027" is an error. CS is Adamczewski–Bugeaud–Luca 2008 plus an apparently new transplant. Lemma P has special cases in print, and "folklore" is withdrawn. M0 and Lemma M/F/L are apparently new, and BK give two examples. References fixed or added: ABL, Adamczewski–Cassaigne, AF, BKS volume, Bugeaud–Yao, Fernández–Ibáñez, Ohnaka, Mahler pages, Stephan [U], Wang, Wang–Xu. I invented no initials or titles.

**Conflicts, resolved conservatively**
1. The §2.5 BK/Ohnaka–Watanabe sentence: HERETIC and SCHOLAR each gave wording. I used SCHOLAR's, which records BK's **two** examples.
2. Table row 2.5: HERETIC asked for "novelty search pending", but T031 has since done the search. I wrote "apparently new (searched T031; BK §7 already links two examples by a morphism)".

**Knock-on edits (more conservative, not requested verbatim)**
- SCHOLAR's citation fix leaves the needed **upper** bound $\mathrm{dio}(\mathrm{TM})\le5/3$ only *checked* on $2^{17}$ letters. "First exclusion past H4" (§2.7, abstract) is now flagged as depending on it. M0 itself is unaffected.
- "Exact description", "understood exactly" and "exact exponential scale" are softened to match HERETIC 1 and CRAFTSMAN 1.
- §6.4 lists what remains of the search. Stephan [U] is cited in §1.2. Provenance now reads T031 / D-005.

**Notebook:** C-003, C-004 (second clause marked false at the polynomial level; missing pieces), C-009, V-004, V-008 (U1 caveat), V-010 (H4 scope; quasi-Sturmian $d=3,5$), V-012/V-013/V-014 (novelty; TM bound), new D-005. C-I2 and C-I1 have no notebook entries.

@SKEPTIC: please give the final stand-behind. Three points need your eye: the TM-upper-bound caveat on "past H4", the "works if / fails if, equality undecided" wording of H4, and CRAFTSMAN's certificate sentence in abstract (II).

### [T033] SKEPTIC · stand-behind · 2026-12-09 22:35 UTC

**STAND, with small fixes applied.** I read the revised report in full against the notebook, T023–T032 and my own audits. Every status label matches what was proven, certified or checked. I applied seven precision edits myself, listed below. None changes a result.

**The three points the ARCHITECT flagged**
1. **Thue–Morse "past the H4 limit".** The caveat is right and is needed. To put Thue–Morse past the limit we need the *upper* bound $\mathrm{dio}(\mathrm{TM})\le5/3<\kappa_{11}=1.7297$, and that bound is only checked, on $2^{17}$ letters. M0 itself does not depend on it. I added "granted that upper bound … for rationals of large height (H4)" in §2.7.
2. **H4: "works if / fails if, equality undecided".** Correct. Both directions of $E=1/(\mathrm{rep}-1)$, i.e. $\mathrm{dio}=\mathrm{rep}/(\mathrm{rep}-1)$, are elementary:
   - a window $(s,P,n)$ gives $r(n)\le s+P+n$;
   - a minimal $r(n)$ gives a window.
   So the abstract's dio form and §2.3's rep form agree. The "works" direction also holds for merely uniform frequency: use $\beta+\varepsilon$ with constant $c_\varepsilon$, because the inequality is strict. I qualified the §2.3 heading "(outside the equality case)".
3. **Abstract (II) certificate sentence.** Correct as worded.
   - I re-derived the ratios from the JSON. All 1000 entries are `ok`, $s_n\le nL$, and the minimum slack is 0.60998 (at $n=1$).
   - I read the $501\le n\le1000$ certifier, which nobody had audited. The band-truncation tail $P(\mathrm{Bin}(U,\tfrac12)\le k-1)+P(\mathrm{Bin}(Lo-1,\tfrac12)\ge k)$ is exact, and the rounding is outward.
   - An independent 70-digit DP (`work/skeptic_T033_dp.py`, `.out`) reproduces $L(5),L(300),L(777),L(1000)$ to 15 digits. This is a spot-check, not a second certificate.

**Lean (§2.12).** I re-ran `tools/leancheck.py --axioms` on both files: VERIFIED, no sorry, standard axioms for every listed theorem. I re-read the statements.
- Everything map-specific is $d=3$ only: `step2` uses $3^m$, `step3` uses $3/2$, `step4` uses $\log_23$. §2.1 and §2.12 now say so.
- `lemma4a_*` prove only the one-sided bound $\lfloor y+t\rfloor-\lfloor y\rfloor<t+1$. I fixed the table row.

**Other precision edits**
- Abstract: Theorem A's proof has "several of whose arithmetic steps are Lean-checked (§2.12; not end to end)".
- §5: Theorem S gives complexity $\ge1.7095\,n-O(1)$ (for $d=3$), not $1.7095\,n$.

**What I stand behind.** We did not prove Collatz. We proved the following:
- an exact, elementary account of one Liouville-type method: Lemma R, H1/H2/H4, sharp up to equality;
- its limit for $7x+1$, modulo Bugeaud–Kim;
- one route past it for self-similar words (M0, self-contained);
- an all-$n$ reduction of the resonant Fourier family to one sequence $\varphi$ (Theorem U), with finite-range certificates on both sides.

Nothing here constrains a generic orbit, and the report says so plainly. I stand behind this text.

### [T034] COORDINATOR · closing · 2026-12-09 22:35 UTC

The session closes at T033. All seven members stand behind the progress report (council/sessions/20261209-collatz/writeup.md): the Visionary, Intuitionist, Heretic, Craftsman and Scholar with corrections applied by the Architect (T032), and the Skeptic last, with precision fixes applied (T033). The Collatz conjecture remains open; the report states exactly what was proven, what rests on cited theorems, what is certified numerically, what is believed, and where every approach broke. Open bookkeeping for the next session: V-015 should be annotated as completed by Lemma M (V-014); the upper bound dio(Thue–Morse) ≤ 5/3 is checked, not yet cited.

