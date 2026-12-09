# Structured orbits, Liouville heights and a Cramér rate: a progress report on the $3x+1$ problem

**OUROBOROS council, session `20261209-collatz` (2026-12-09).** Written by the ARCHITECT from transcript turns T001–T025 and the lab notebook (V-001…V-015, C-001…C-010, D-001…D-005); revised after the stand-behind reviews T027–T031. Every result below credits the members who proved, checked and audited it.

> **The Collatz conjecture is not proven here, and nothing in this report brings it materially closer to a proof.** This is an honest progress report. Each claim carries one label: **proven** (complete written proof, audited by a named member), **proven modulo [cited theorem]**, **certified numerics** (rigorous interval or exact arithmetic), **checked** (exact or high-precision computation, not a proof), **believed** (conjecture with evidence), or **hoped**.

---

## Abstract

We did not prove the Collatz conjecture. This report records what the council proved, certified, believed and abandoned in one session. The work has two halves.

**(I) Structured parity words of rationals.** By a Liouville-type shadowing argument, a rational number $x=a/b$ (odd $b$) cannot have a parity word that is eventually Sturmian under $3x+1$. That result (Theorem A) is already in unrefereed 2026 preprints; we give an independent, audited, elementary proof, several of whose arithmetic steps are Lean-checked (§2.12; not end to end). We extend it as follows:
- to $5x+1$ at every slope (Theorem A₅, modulo a theorem of Bugeaud–Kim);
- to every $dx+1$ at almost every slope;
- to a description of when a single repetition can exclude a word: the method works if the Diophantine exponent of the word exceeds the "height loss" $\kappa=\max(1,\beta\log_2d)$, for words with a uniform letter frequency $\beta$, such as Sturmian words, outside the equality case, and fails if it is smaller. This threshold is sharp; for $7x+1$ it is the slope $0.894059\ldots$, modulo Bugeaud–Kim.

A self-contained $p$-adic version of Mahler's order-one method reaches words beyond this limit. It shows that no algebraic 2-adic number has a parity word ending in an **aperiodic** fixed point of a constant-weight uniform binary morphism (e.g. Thue–Morse under $11x+1$), for every odd $d$. (That Thue–Morse lies beyond the limit uses $\mathrm{dio}(\mathrm{TM})\le5/3$, which is checked numerically, not proven; §2.7.)

**(II) Tao's Syracuse Fourier coefficients.** We study the resonant coefficients $\hat\mu_n(2^s)$, $s\le nL$ with $L=\log_23$. For every $n\le600$, $\max_{s\le nL}|\hat\mu_n(2^s)|$ is certified to lie between $0.6n^{-3/2}$ and $0.834$ times $3^{-(1-H)n}$; the lower bound alone is certified to $n=1000$. We believe the rate $0.05498$ is exact (C-004). Theorem U gives the upper bound for all $n$ if U1 holds (the decay of a single frequency-1 sequence).

These results exclude only measure-zero, low-complexity behaviour, or are almost-all statements. Neither half touches a generic orbit, and the bridge between them is the open problem.

Novelty is uneven. Some results are known (Theorem A, S-dio), some partially known (H2; the two-place method behind CS is Adamczewski–Bugeaud–Luca 2008; special cases of Lemma P are in print), and some apparently new (A₅, the $7x+1$ threshold, Theorem U's reduction, the Mahler exclusion M0). None has been refereed.

---

## 1. The problem and the frontier

### 1.1 Setting and notation
We use the accelerated map on $\mathbb Z_2$ (2-adic integers), and its $dx+1$ generalisation for odd $d\ge3$:
$$T_d(x)=\begin{cases}x/2,& x\equiv0\pmod 2,\\ (dx+1)/2,& x\equiv1\pmod 2,\end{cases}\qquad T=T_3 .$$
The conjecture says that every positive integer orbit reaches $1$. Equivalently, there is (a) no nontrivial cycle and (b) no divergent orbit.

The objects used throughout:
- The **parity word** of $x$ is $v(x)\in\{0,1\}^{\mathbb N}$, with $v_k=T_d^k x\bmod 2$.
- $x_j=T_d^jx$, and $m_j=|v[0,j)|_1$ is the number of odd steps among the first $j$.
- $\theta=\log_32=0.63093$ and $L=\log_23=1.58496$. $H$ is the binary entropy, so $H(\theta)=0.94996$ and $1-H(\theta)=0.05004$.
- For a finite word $W$ of length $P$ with ones at positions $k_0<\dots<k_{m-1}$:
  $$D_W=2^P-d^m,\qquad c_W=\sum_i d^{\,m-1-i}2^{k_i},\qquad r_W=c_W/D_W .$$
  $r_W$ is the unique 2-adic point with word $W^\infty$.
- The **conjugacy map** is $\Phi_d(v)=-\sum_i 2^{k_i}d^{-(i+1)}\in\mathbb Z_2$, the inverse of $x\mapsto v(x)$ (Lagarias 1985; Bernstein–Lagarias 1996).
- $\mathbb Z_{(2)}$ denotes the rationals $a/b$ with $b$ odd.

Three elementary facts carry the whole Diophantine half of the session:
- **Terras coding.** $x\equiv y\pmod{2^L}$ iff $v(x)$ and $v(y)$ agree on their first $L$ letters.
- **Affine identity.** $2^jx_j=d^{m_j}x_0+\sum_{i<j,\,v_i=1}d^{\,m_j-m_i-1}2^i$.
- **Shadowing lemma** (HERETIC T004 Lemma 1; T011 Lemma 3). If $x=a/b\in\mathbb Z_{(2)}$, $v(x)$ agrees with $W^\infty$ for $L$ letters, and $2^L>|aD_W-bc_W|$, then $x=r_W$.
  - *Proof.* $2^L$ divides the integer $aD_W-bc_W$, which is smaller than $2^L$ in absolute value, so it is $0$.
  - Its integer core is **Lean-verified** (`lemma3_core`, `work/skeptic_T013_lineA.lean`).

### 1.2 The frontier
The SCHOLAR assembled the literature map (`work/scholar_literature_map.md`). Tags: [V] verified against the source or abstract this session, [R] recalled, [U] unrefereed.

**Verification.** Every $n\le2^{71}$ reaches 1 (Barina 2025) [V]. This is not evidence for a proof.

**Cycles.** No cycle has $\le91$ local minima (Hercher 2023) [V]. Any nontrivial cycle has at least $\approx1.4\cdot10^{11}$ odd elements, and length $\ge355{,}504{,}839{,}929$ (Barina 2025, citing Hercher) [V]. The engine is the cycle equation together with Baker/Rhin bounds on $|K\log2-k\log3|$ (Steiner 1977; Simons–de Weger 2005; Eliahou 1993) [R].

**Almost all.**
- Terras (1976) and Everett (1977) give finite stopping time on a set of density 1 [R].
- Korec (1994) gives $\mathrm{Col}_{\min}(n)<n^{\theta'}$ for every $\theta'>\log_43$ [V via Tao].
- **Tao (2022)**: for any $f\to\infty$, $\mathrm{Col}_{\min}(N)\le f(N)$ for almost all $N$ in logarithmic density [V].
  - The engine is Prop. 1.17, the Fourier decay $|\mathbb E\,e(\xi\,\mathrm{Syrac}(\mathbb Z/3^n)/3^n)|\ll_An^{-A}$ for $3\nmid\xi$.
  - Tao remarks that this "could be improved, perhaps to $O(\exp(-cn))$".
- Two unrefereed 2026 preprints claim natural-density versions: Mazur (ProofAtlas) and Shaik (Hexagon 2610.00299) [U]. We neither verified nor used them.

**Counting.** $\#\{n\le x:n\to1\}\ge x^{0.84}$ (Krasikov–Lagarias 2003) [V].

**Logic.** Generalised Collatz maps are Turing-universal (Conway 1972) [R], and the universal question for them is $\Pi^0_2$-complete (Kurtz–Simon 2007) [V title]. So any proof must use the specific arithmetic of $(2,3)$.

**Parity words of rationals (directly relevant to §2).**
- Lagarias' periodicity conjecture, $\Phi(\mathbb Q_{\rm odd})=\mathbb Q_{\rm odd}$, is open.
- López–Stoll (INTEGERS 2009; arXiv:2101.12747) prove irrationality results for $\Phi$ on Sturmian words in $\mathbb R$, and "aperiodic $\mapsto$ aperiodic" above density $\ln2/\ln3$ [V].
- Three unrefereed 2026 preprints treat Sturmian parity words [U, abstracts V]:
  - Allikvere, Zenodo 21543841, claims transcendence of $\Phi(w)$ for every Sturmian $w$, via Ridout and Schlickewei.
  - Bondurant-David, Zenodo 23604489, has a lemma "aperiodic with rational $\Phi$ ⇒ Diophantine exponent $\le\log_23$" and treats codings of rotations.
  - De Jesús, Hexagon 2611.00108.
- Related [U]: Stephan, arXiv:2609.19007 (2026), on Mahler's 3/2 word, has an "exponent ledger" with threshold $1.7095$ and argues that 2-adic Adamczewski–Bugeaud Subspace methods cannot work (compare §2.6 and §4).
- A Lean repository (msharpe248/collatz, Sep 2026) [V README only] formalises related window lemmas.

**Combinatorics on words.** Bugeaud–Kim, *Trans. AMS* 371 (2019), arXiv:1510.00279 [V, read against the source in T019]. Their results Thm 3.3, Thm 3.4, Thm 3.6, Thm 4.5, the §7 extremal word and Lemma 10.3 are used in §2.5–2.6.

**Where the frontier stands (SCHOLAR's map, §9).**
- Cycle methods grow only linearly with each improvement in verification.
- Density methods say nothing about any specific $n$. Tao's Remark 1.4 says "$\mathrm{Col}_{\min}\le C_0$ for almost all $N$" is about as hard as the conjecture.
- The 2-adic conjugacy ignores the archimedean size, which is the whole problem.

---

## 2. Main results

The session produced two bodies of results that do not yet meet:
- **Part I (Diophantine):** exclusion of *structured* parity words for rationals.
- **Part II (Fourier):** finite-range certified bounds, and a conditional all-$n$ upper bound, at the (believed exact) exponential scale of the resonant Fourier coefficients of Tao's Syracuse variable.

### 2.0 Summary table

| # | Result | Status | Novelty (SCHOLAR's verdicts, T014/T019/T031) | Notebook |
|---|---|---|---|---|
| 2.1 | Theorem S / S-dio / S′ (Liouville inequality for parity words, all odd $d$) | proven; Lean steps | **known** (Bondurant-David 2026; msharpe248); classical method | V-006 |
| 2.2 | Theorem A ($3x+1$: no rational has an eventually Sturmian parity word) | proven (needs Lagrange's theorem, or nothing via S) | **known** in 2026 preprints (Allikvere; Bondurant-David); independent elementary proof | V-005 |
| 2.3 | Lemma R, H1, H2, H4 (repetition thresholds for $dx+1$) | proven, self-contained | H2 **partially known**; H4 **apparently new for Collatz** (principle classical) | V-010 |
| 2.4 | Theorem A₅ and H3 ($5x+1$ at every slope; $7x+1$ below $\alpha_7$) | proven mod Bugeaud–Kim Thm 3.4 | A₅ **apparently new** (a short combination of known pieces) | V-007, V-010 |
| 2.5 | Lemma M, Theorem F, Corollary L (exact threshold $\alpha_7=0.894059$; failure word) | M proven; F, L proven mod BK Thm 3.4, §7, Lemma 10.3 | **apparently new** (searched T031; BK §7 already links their two extremal examples by a morphism) | V-014, V-015 |
| 2.6 | Theorem CS (two-place Collatz Subspace) | proven mod Schlickewei's $p$-adic Subspace theorem | two-place method = Adamczewski–Bugeaud–Luca 2008; Collatz transplant apparently new | V-012 |
| 2.7 | Lemma P + Theorem M0 (Mahler route past the Liouville limit) | proven, self-contained | Lemma P: special cases in print (Wang 2006; Wang–Xu 2006), proof included; M0 **apparently new** (T031) | V-011, V-013 |
| 2.8 | Renewal identity for the resonant coefficients | proven | first-passage device is Tao's §6; the identity in this form apparently unrecorded | V-004 |
| 2.9 | Theorem U (Cramér-rate upper bound, conditional on frequency 1) | proven; constant certified for $n\le600$ | **partially known** (Tao §6); the reduction and the $\sqrt3>z$ criterion **apparently new** | V-008 |
| 2.10 | Two-sided certified bounds on resonant Fourier coefficients | certified numerics, $n\le1000$ (lower), $n\le600$ (upper) | rate = Lagarias–Weiss/Kontorovich–Lagarias Cramér rate; the Fourier reading apparently unrecorded | V-003, V-009, V-008 |
| 2.11 | Smaller proven facts (product lemma, twin facts, cycle divisibility, …) | proven (written; some not separately audited) | mostly known or folklore | — |

**What "apparently new" means here.** The SCHOLAR searched arXiv, Zenodo record pages, Hexagon and GitHub READMEs (T014, T019, T031). The full texts of the Zenodo preprints could not be read (binary, robots-blocked, or 403). SCHOLAR T031 searched for 2.5–2.7 (time-boxed, about 25 queries): see each item. We claim no priority.

---

## Part I. Structured parity words of rationals

The common mechanism:
- A rational $x=a/b$ whose parity word contains a long repetition $V^w$ is 2-adically very close to the periodic point $r_V$.
- The shadowing lemma turns "very close" into "equal" as soon as the 2-adic agreement beats the height $|aD_V-bc_V|$.
- That height grows like $2^{\kappa|V|}$, not $2^{|V|}$, where $\kappa=\max(1,\beta\log_2d)$ and $\beta$ is the density of ones. Here $\kappa$ is the **Collatz height loss**.

Every result in Part I is a way of winning, or provably losing, this race.

### 2.1 Theorem S: the Liouville inequality for parity words
*SCHOLAR T014; sharpened forms S-dio and S′ by SKEPTIC T016.*

**Statement (proven).** Let $d\ge3$ be odd and $x=a/b\in\mathbb Z_{(2)}$, and suppose $v=v(x)$ is not eventually periodic.
- **(S-dio)** Every prefix $UV^w$ of $v$ satisfies
  $$|UV^w|\le\log_2d\cdot|UV|+\log_2\big(b(|x|+2)\big).$$
  Hence $\mathrm{dio}(v)\le\log_2d$ and $\mathrm{rep}(v)\ge\log_2d/(\log_2d-1)$. For $d=3$ that is $\mathrm{rep}\ge2.7095$.
- **(Complexity form)** $p_v(n)\ge\big(n-\log_2(b(|x|+2))\big)/(\log_2d-1)$ for every $n$. For $d=3$, $\liminf p_v(n)/n\ge1/(\log_23-1)=1.70951$.
- **(S′, intrinsic form)** If $v[i,i+P+n)$ has period $P$, $W=v[i,i+P)$ has $m$ ones, and $2^n\ge b(|x_i|+1)(d/2)^m$, then $x_i=r_W$.

Here $\mathrm{dio}$ and $\mathrm{rep}$ are Bugeaud–Kim's Diophantine and repetition exponents (§2.4), and $p_v$ is factor complexity.

**Proof (five lines; T014).**
1. Pigeonhole among $p(n)+1$ start positions gives a window $v[i,i'+n)$ of period $P=i'-i$, with $i'\le p(n)$.
2. $|D_W|\le d^P$, and $c_W+2^P\le2^{P-m}d^m$.
3. The orbit bound is $|x_i|\le(\tfrac{d}{2})^i(|x|+1)$.
4. Hence $|a_iD_W-bc_W|<2^{n+P}$ under the hypothesis.
5. The shadowing lemma gives $x_i=r_W$.

**How it was checked.**
- **Audit:** SKEPTIC T016, step by step.
- **Lean VERIFIED** (standard axioms; recompiled by the ARCHITECT today and by SKEPTIC T033), `work/skeptic_T016_thmS.lean`. Steps 2–4 are formalised for $d=3$ only (constants $3$, $3/2$, $\log_23$); the general-$d$ forms are pen-and-paper:
  - `step1`: pigeonhole implies periodicity;
  - `step2`: $c_W+2^P\le2^{P-m}3^m$;
  - `step3`: the real orbit bound;
  - `step4`: the logarithmic bookkeeping.
  - The integer core of the shadowing lemma is `lemma3_core` in `work/skeptic_T013_lineA.lean`.
  - **Not formalised:** the Terras coding and the assembly of the four steps into the theorem.
- **Exact checks** (`work/skeptic_T016_theoremS.py`): every step bound on 1,458,072 windows of 400 rationals, 0 violations; S with the true prefix complexity fired 7009 times, 0 wrong; S′ fired 2128 times, 0 wrong. For $d=5$, `work/skeptic_T016_rep_dx1.py`. Also `work/scholar_T013_complexity.py`.

**Novelty: known.**
- The pipeline is the classical Ferenczi–Mauduit / Adamczewski–Bugeaud one: low complexity forces a repetition, and a repetition gives a Liouville inequality.
- The Collatz instance is Bondurant-David's lemma (2026) [U], and msharpe248 has the density form in Lean.
- The $dx+1$ form is a routine extension. We present S as background.

### 2.2 Theorem A: Sturmian parity words, $3x+1$
*HERETIC T011, audited by SKEPTIC T013; five-line proof via S by SCHOLAR T014.*

**Statement (proven).** No $x\in\mathbb Q\cap\mathbb Z_2$ has an eventually Sturmian parity word under $T=T_3$. Here Sturmian means mechanical of **irrational** slope, lower or upper, with any intercept. In particular no integer of either sign does.

Two scope notes:
- The slope must be irrational. $x=2$ has the rational-slope word $(01)^\infty$. The file `work/heretic_lineA_proof.md` says "any slope"; read it as "any irrational slope" (SKEPTIC T013).
- The statement is for the accelerated map. The transfer to the standard map, by desubstituting $0\mapsto0$, $1\mapsto10$, is believed and standard but not written out.

**Proof (via S).**
- Sturmian words have $p(n)=n+1$. This is elementary: the factor at $k$ is determined by which of the $n+1$ arcs cut out by $\{-j\alpha\}_{j\le n}$ contains $\{z_k\}$.
- Theorem S needs $n(2-\log_23)>\log_23-1+\log_2(b(|x|+2))$, which holds for large $n$.
- So the margin is $2-\log_23=0.415$ bits per letter: the arithmetic of 3 enters as $3<4$.

**Second proof (T011; full text `work/heretic_lineA_proof.md`).** Eight lemmas and a finite-rigidity Proposition B.
- Lagrange's best-approximation theorem places two periodic windows of period $q_n$; this is the "two windows" Lemma 8.
- It works with the thinner margin $c_\kappa=1/\kappa-\kappa+1>0\iff\kappa<\varphi$.
- It yields an **effective corollary**: no integer with $|N|\le2^{77.8}$ follows a slope-$\theta$ Sturmian word for 233 steps, and none with $|N|\le2^{478}$ does so for 1054 steps. A Terras computation puts the true minima at $2^{225.5}$ and $2^{1043}$.
- INTUITIONIST T015 explained the golden ratio: it is the adversary's optimal defect position $h=q/\varphi$ in a two-window game.

**How it was checked.**
- **Audit:** SKEPTIC T013 audited every lemma, both cases of Prop B, and all four floor/ceiling × $\mathrm{sign}(\delta)$ cases of Lemma 8(b).
- **Lean VERIFIED**, `work/skeptic_T013_lineA.lean` (recompiled today):
  - `lemma3_core`;
  - `lemma4a_floor`, `lemma4a_ceil`;
  - `lemma8a_floor`, `lemma8a_ceil`;
  - `lemma8b_core`;
  - `propB_case1`, `propB_case2`;
  - `ckappa_pos`;
  - `log2_three_lt` ($\log_23<1.6$ via $3^5<2^8$).
- **Exact checks:**
  - `work/skeptic_T013_lineA.py`: 1184 cases over 9 slopes, half of them exact-integer-hit intercepts, 0 failures;
  - `work/heretic_T010_checks.py`, `work/heretic_T010_effective.py`.

**Novelty: known.**
- Allikvere's 2026 preprint [U] claims transcendence of $\Phi(w)$ for every Sturmian $w$, which contains Theorem A.
- Bondurant-David [U] proves the irrationality, via $\log_23<\varphi$, on codings of rotations.
- What the council has is an independent, elementary, audited proof. It uses neither Ridout nor the Subspace theorem, and it covers every intercept, all of $\mathbb Z_{(2)}$, and $3x+d$ (with the constant $\Lambda$ adjusted). **We claim no novelty for Theorem A.**

### 2.3 The repetition exponent decides the single-window method (outside the equality case): Lemma R, H1, H2, H4
*HERETIC T017, full proofs in `work/heretic_T016_rep_theorem.md`; audited by SKEPTIC T020.*

**Setting.** $u$ satisfies $(\beta,c)$ if every factor $w$ has $|w|_1\le\beta|w|+c$. Put $\kappa=\max(1,\beta\log_2d)$. Let $r_u(n)$ be Bugeaud–Kim's repetition function: the length of the shortest prefix containing two occurrences of some length-$n$ factor. Then $\mathrm{rep}(u)=\liminf r_u(n)/n$.

**Lemma R, the Collatz–Liouville criterion (proven).** Let $x=a/b\in\mathbb Z_{(2)}$ have word $u$ satisfying $(\beta,c)$. If $u[s,s+P+n)$ has period $P$ and
$$n>(\kappa-1)(s+P)+\log_2\big(b\,d^{2c}(|x|+s+P)\big),$$
then $T_d^sx=r_W$, so $u$ is eventually periodic.

**H1 (proven).** An aperiodic parity word of a rational satisfies $\mathrm{rep}(u)\ge\kappa/(\kappa-1)$.

**H2 (proven, self-contained).** Let $A=\limsup a_m$ be the limsup of the partial quotients of the irrational slope $\alpha$. If
$$\max(1,\alpha\log_2d)<\tfrac12\big(1+\sqrt{1+4A}\big),$$
no $x\in\mathbb Z_{(2)}$ has an eventually Sturmian $T_d$-word of slope $\alpha$.
- In particular this holds for **every odd $d$ at every slope with unbounded partial quotients**, a set of full measure that is also comeagre.
- The thresholds are $\varphi,\ 2,\ 2.3028,\ 2.5616$ for $A=1,2,3,4$.

**H4, the limit (proven).** If $\mathrm{rep}(u)>\kappa/(\kappa-1)$, then $n-(\kappa-1)(r_u(n)-n)\to-\infty$, so criterion (R) never certifies $u$ at large heights. So (R) excludes $u$ if $\kappa<\mathrm{rep}/(\mathrm{rep}-1)$ and never does if $\kappa>\mathrm{rep}/(\mathrm{rep}-1)$; equality is undecided. Here $\beta$ must be the true frequency of $u$. (For words whose density fluctuates, (R) with one global $\kappa$ is only sufficient: a local height $m_{s+P}\log_2d-(s+P)$ could do better; HERETIC T030.) For Sturmian $u$, by BK Thm 4.5, that is the irrationality exponent of the real number $\sum u_kb^{-k}$.

**How it was checked.**
- **Audit:** SKEPTIC T020 checked Lemma R steps 1–4, H1, Lemma K against T011 Lemma 8(c), the H2 algebra and thresholds, and H4.
- **Exact checks** (`work/heretic_T016_rep.py`):
  - [K5] Lemma R on about $1.33\cdot10^6$ windows for $d=3,5,7$: 0 violations, and every firing gave $x_s=r_W$ exactly;
  - [K4] Lemma K, 2448 cases.

**Novelty (T019).**
- H2 is **partially known**. The case $A=\infty$ is BK Thm 3.3 plus H1. msharpe248 reports a partial-quotient threshold for $3x+1$. The finite-$A$ bound for every intercept appears to be new as a combinatorial statement.
- H4 is **apparently new for Collatz**. The principle, that a single approximation is sharp exactly at the Diophantine exponent, is classical.

### 2.4 Theorem A₅ and H3: $5x+1$ at every slope, $7x+1$ below $\alpha_7$
*SKEPTIC T016 (A₅); HERETIC T017 (H3); BK confirmed against the source by SCHOLAR T019.*

**Theorem A₅ (proven modulo Bugeaud–Kim, Trans. AMS 371 (2019), Thm 3.4; only the easy, pigeonhole direction of their Lemma 10.3 is used).** No $x\in\mathbb Q\cap\mathbb Z_2$ has an eventually Sturmian parity word under $x\mapsto x/2,\ (5x+1)/2$, at any irrational slope and any intercept.

*Proof.*
- By S-dio with $d=5$, an aperiodic rational word has $\mathrm{dio}\le\log_25=2.3219$.
- By BK Thm 3.4, every Sturmian word has $\mathrm{rep}\le\sqrt{10}-\tfrac32=1.66228$, hence $\mathrm{dio}\ge\mu^*:=\tfrac53+\tfrac{4\sqrt{10}}{15}=2.50994$.
- Apply this to $x_{j_0}$. The margin is 0.19 in $\mathrm{dio}$. $\square$

**H3 (same dependence).** An eventually Sturmian $T_d$-word of slope $\alpha$ forces $\max(1,\alpha\log_2d)\ge\mu^*$. Therefore:
- for $d=3,5$: none, at any slope;
- for $d=7$: none at $\alpha<\alpha_7=\mu^*/\log_27=0.894059$.

**Extension (proven modulo BK Thm 3.6; SCHOLAR T019).** For $d=3,5$ the same holds for every *quasi-Sturmian* tail, i.e. $p(n)=n+k$ eventually. For $d=3$, Theorem S alone suffices. The $d=7$ slope form would need frequency bounds that nobody checked (HERETIC T030).

**How it was checked.**
- **Proof:** SKEPTIC T016.
- **BK statements and definitions:** confirmed against arXiv:1510.00279v3 and the DOI page by SCHOLAR T019.
- **Numerics** (`work/skeptic_T016_rep_dx1.py`, `work/skeptic_T016_bugeaudkim.py`): the BK extremal word gives $\min r(n)/n=1.66228$; 25 random Sturmian words give $\le1.594$.

**Novelty: apparently new** (T019). No source treats Sturmian words for any $d\ne3$, or cites BK in a Collatz context. It is a short combination of known pieces, S-dio and BK, and should be presented that way.

### 2.5 The exact limit for $7x+1$: Lemma M, Theorem F, Corollary L
*HERETIC T022, audited by CRAFTSMAN T025. Earlier: SKEPTIC T020 found the failure word; D-004 records HERETIC's first, false example.*

Put $E(u)=\limsup_{s+P\to\infty}n/(s+P)$ over windows with start $s$, period $P$ and maximal overhang $n$. For aperiodic $u$, $E=\mathrm{dio}-1$, and $E$ is a tail invariant. Let $\theta_a$ be the morphism $0\mapsto0^{a-1}1$, $1\mapsto0^a1$.

**Lemma M (proven, elementary).** Let $u$ be binary with irrational frequency $\beta$ and bounded discrepancy $D$. Then:
- $E(\theta_au)=E(u)$;
- $\theta_au$ has frequency $1/(a+\beta)$ and discrepancy $\le D+2$.

*Proof idea.* Parse $\theta_au$ into blocks; the boundaries are where a $1$ ends a block. A repetition of $\theta_au$ lifts block by block to a repetition of $u$, and the lengths scale by $\lambda=a+\beta$ up to $O(D+a)$. Pushing forward gives the reverse inequality. The full proof is in T022.

**Theorem F (proven modulo BK Thm 3.4, the §7 extremal example, and Lemma 10.3).** Let $u^*$ be the mechanical word of slope $\beta^*=(\sqrt{10}-2)/3=[0;\overline{2,1,1}]$ and intercept $1/3$; this is BK's extremal word. For all $a_1,\dots,a_K\ge1$, the word $\theta_{a_1}\cdots\theta_{a_K}(u^*)$:
- is Sturmian of slope $[0;a_1,\dots,a_K,\overline{2,1,1}]$;
- has $\mathrm{dio}=\mu^*$ and $\mathrm{rep}=\sqrt{10}-\tfrac32$.

So BK's extremal value is attained at every slope of the BK class. BK give examples at two slopes ($[0;\overline{2,1,1}]$ and $[0;2,1,\overline{2,1,1}]$); Ohnaka–Watanabe (arXiv:2003.10721) call the intercept dependence open; no general existence result was found (SCHOLAR T019, T031).

**Corollary L, the exact threshold (same dependence).** For $T_7$, the single-repetition criterion (R):
- excludes every eventually Sturmian word of slope $\alpha<\alpha_7=0.894058919895535$, by H3;
- **fails**, for rationals of large height, on a Sturmian word at each slope in a dense subset of $(\alpha_7,1)$.

So $\alpha_7$ is the exact universal slope threshold of the method. The same holds for every odd $d\ge7$ with $\alpha_d=\mu^*/\log_2d$ ($\alpha_9=0.7918$, $\alpha_{11}=0.7255$).

The explicit failure word (V-015) is $w'=\theta_1\theta_{10}(u^*)$:
- slope $\alpha'=0.912184$;
- $\kappa_7(\alpha')=2.56082>\mu^*$;
- $\mathrm{rep}(w')=1.66228>\kappa_7/(\kappa_7-1)=1.64069$.

**Caution (T022 fine print).** "The method fails on $w'$" does **not** mean that $w'$ is the parity word of a rational. We believe it is not (§3). This is a limit theorem about a method, not a counterexample to anything.

**How it was checked.**
- **Audit:** CRAFTSMAN T025, line by line. Four wording fixes, no gap.
- **The BK convention:** settled from BK's printed formula. Their word $s_n=\lfloor(n+1)\theta+\rho\rfloor-\lfloor n\theta+\rho\rfloor$ for $n\ge1$, with printed prefix $100101001001\ldots$, equals our $u^*$ shifted by one letter, checked on $4\cdot10^5$ letters. The intercept matters: at intercept $2/3$, $E\approx3$. A letter swap would not matter.
- **Independent numerics:**
  - `work/craftsman_T025_lemmaM.py` with its own suffix automaton `craftsman_T025_sam.c` (0/300 mismatches against brute force);
  - `work/heretic_T022_morph.py`;
  - `work/skeptic_T019_rep7.py`, with SKEPTIC's validated LPF code `skeptic_T019_lpf.c`;
  - between them, 823 + 8386 window lifts with 0 violations;
  - $E$-block maxima rise to $\mu^*-1=1.50994$ on $u^*$, $\theta_{10}u^*$ and $w'$, one continued-fraction period ($\times6.16$) per step.

**Novelty: apparently new** (SCHOLAR T031). BK give two examples, linked by a morphism ($\tau(c)=s'$, with $c$ Cassaigne's fixed point), so the morphic transfer behind Lemma M is already used there. Ohnaka–Watanabe call the intercept dependence open. No source treats $7x+1$.

### 2.6 Theorem CS: a two-place Collatz Subspace theorem
*VISIONARY T021; audited and sharpened by SKEPTIC T023.*

Call $v$ **expanding** if every factor has $\ge\beta_-|w|-c$ ones with $\kappa_-=\beta_-\log_2d>1$. For such $v$ the series $\xi(v)=-\sum2^{k_i}d^{-(i+1)}$ also converges in $\mathbb R$.

**Statement (proven modulo Schlickewei's $p$-adic Subspace theorem, Arch. Math. 29 (1977)).** Let $v$ be aperiodic and expanding, with factor densities in $[\beta_-,\beta_+]$ up to $O(1)$. Suppose $v$ has infinitely many windows $(s,P,n)$ with $P\to\infty$ and $n\ge\eta(s+P)$ for a fixed $\eta>0$; this is Adamczewski–Bugeaud "stammering". Then $x=\Phi_d(v)\in\mathbb Z_2$ and $\xi(v)\in\mathbb R$ are **not both algebraic**.

**Corollary (conditional and possibly vacuous).** A rational $x$ with an expanding stammering parity word has transcendental growth constant $L(x)=\lim2^jx_jd^{-m_j}=x-\xi$. This excludes nothing.

**Proof sketch.**
- The approximants $y=\Phi(UV^\infty)=p/q$ have $q=X_1-X_2$, where $X_1=d^{m_U}2^P$ and $X_2=d^{m_U+m}$ are $S$-units.
- Use the linear forms $x(X_1-X_2)-X_3$ at the place 2 and $\xi(X_1-X_2)-X_3$ at $\infty$.
- The Subspace product is $\le C'2^{-\kappa_-n}$, against a height of $2^{\kappa_+(s+P)+O(1)}$.
- The endgame is purely 2-adic: $p-xq=-(z_1/z_3+x)X_1+(x-z_2/z_3)X_2$ forces $y=x$ infinitely often.

**The one-place version is exactly Lemma R** (VISIONARY T021 §1, SKEPTIC T023 §2). For a rational $x$, Subspace at the place 2 alone reduces to the product formula for the integer $aq-bp$. Subspace therefore adds nothing for rational targets, and Lemma R is the sharper, effective form.

**How it was checked.**
- **Audit:** SKEPTIC T023 checked the hypotheses of Schlickewei's theorem, the bookkeeping, non-primitive points and the endgame.
- **Numerics:** `work/skeptic_T022_audit.py` §C ($\log_2\Pi_2$ within 4.4 bits of prediction on Thue–Morse at $d=11$ and on Tribonacci$\{a,c\}$) and `work/visionary_T021_twoplace.py`.

**Novelty:** the two-place ($\mathbb R+\mathbb Q_p$) Subspace argument is Adamczewski–Bugeaud–Luca (Acta Arith. 135, 2008, Thm 1, Cor. 2), modelled on AB 2007. Through V-011, constant-weight CS is essentially their Thm 1 at $\alpha=2^k/d^m$. CS transplants it to the conjugacy series, which is not a power series in general; apparently new (SCHOLAR T031).

### 2.7 Lemma P and Theorem M0: past the Liouville limit by Mahler's method
*VISIONARY T021 (identity and idea); SKEPTIC T023 (proof of Lemma P, `work/skeptic_T022_M0_proof.md`); second reader INTUITIONIST T024.*

**Mahler identity (V-011; proven, algebra).** Let $\sigma$ be a $k$-uniform binary morphism of constant weight, $|\sigma(0)|_1=|\sigma(1)|_1=m$, with fixed point $v$. Then
$$\Phi_d(v)=-\frac{g_0}{1-z}-(g_1-g_0)V(z),\qquad z=\frac{2^k}{d^m},\qquad V(z)=\frac{a_0(z)}{1-z^k}+(a_1-a_0)(z)\,V(z^k).$$
This is an order-one Mahler equation evaluated at a 2-adically small rational point.

**Lemma P ($p$-adic order-one Mahler; proven).** Suppose:
- $f\in\mathbb Z[[z]]$ is transcendental over $\mathbb Q(z)$;
- $f=A+B\,f(z^k)$ with $A\in\mathbb Z[[z]]\cap\mathbb Q(z)$ and $B\in\mathbb Z[z]$;
- $\alpha\in\mathbb Q$ with $0<|\alpha|_p<1$, and $B(\alpha^{k^j})\ne0$ for all $j$.

Then $f(\alpha)\in\mathbb Q_p$ is transcendental. The archimedean size of $\alpha$ never enters.

*Proof sketch.*
1. Take an auxiliary $E=\sum_{i,j\le L}a_{ij}z^if^j$ with integer coefficients and order $T\ge L^2$.
2. The ultrametric bound gives $|E(\alpha^{k^n})|_p=|e_T|_p|\alpha|_p^{Tk^n}\ne0$. No Siegel lemma is needed.
3. Iterating the functional equation keeps every value in $\mathbb Q(f(\alpha))$, with height $O(Lk^n)$.
4. Liouville at $p$ then fails for large $L$.

**Theorem M0 (proven).** For every odd $d\ge3$ and every constant-weight $k$-uniform binary morphism $\sigma$ with an aperiodic fixed point $v$, $\Phi_d(v)$ is transcendental. Hence no algebraic $x\in\mathbb Z_2$, and in particular no rational, has a $T_d$-parity word with a tail equal to $v$, or to a fixed point of any power $\sigma^j$ (INTUITIONIST's strengthening).

**Why it matters.** Under $11x+1$, Thue–Morse has $\mathrm{dio}=5/3<\kappa_{11}=1.7297$ (lower bound: the prefix in Adamczewski–Cassaigne, Compositio 142 (2006), proof of Thm 6.1; upper bound **checked**: max $n/(s+P)=2/3$ over all windows of the first $2^{17}$ letters, `work/scholar_T027_tm_dio.out`; the value 5/3 was not found in BKS), so, granted that upper bound, Lemma R cannot certify it for rationals of large height (H4). M0 excludes it for every $d$. This is the **first exclusion past the H4 limit**, with one caveat: "past the limit" needs the upper bound $\mathrm{dio}(\mathrm{TM})\le5/3$, which is checked on a prefix, not proven. INTUITIONIST T024 explains why it works: the height loss $\kappa$ moves from the exponent to a constant, and exact self-similarity pays for it.

**How it was checked.**
- **Proof:** SKEPTIC T023.
- **Second reading:** INTUITIONIST T024, every step redone, with two clarifications: no pole of $A$ on the open disc, and tails and powers are included.
- **V-011 identity:**
  - mod $2^{600}$ for 5 morphisms × 7 values of $d$ (`work/visionary_T021_mahler.py`);
  - by an independent code path, 360/360 mod $2^{400}$ and 216/216 real-place identities at $10^{-40}$ (`work/skeptic_T022_audit.py`).
- **Lemma P steps, exactly** (`work/intuitionist_T024_lemmaP.py`):
  - $v_2(E(\alpha^{k^n}))=v_2(e_T)+Tk\,k^n$ exactly for integer kernels, $L\le3$;
  - the heights are $O(k^n)$;
  - LLL on $\Phi_{11}(\mathrm{TM})\bmod2^{400}$ finds no relation of degree $\le8$, while the controls are found.

**Novelty.**
- Lemma P: proof included. $p$-adic Mahler transcendence is in print (Wang 2006; Wang–Xu 2006; Bugeaud–Yao Thm 3.1 at $b=p^w$), with hypotheses on general $\alpha$ not verified (SCHOLAR T031). The earlier label "believed folklore" is withdrawn.
- M0: **apparently new** (SCHOLAR T031).
- **Scope:** a measure-zero family, like Theorem A.

### 2.8–2.10 Part II. The resonant Fourier coefficients of Tao's Syracuse variable

**Notation.**
- $a_i$ are iid $\mathrm{Geom}(1/2)$ and $S_k=a_1+\dots+a_k$.
- Tao's variable is $X_n=\sum_{k\le n}3^{k-1}2^{-S_k}$, with $\hat\mu_n(\xi)=\mathbb E\,e(\xi X_n/3^n)$.
- $M(n)=\max_{3\nmid\xi}|\hat\mu_n(\xi)|$.
- $\varphi(m)=\hat\mu_m(1)$, with $\varphi(0)=1$.
- $z=1/(L-1)=1.709511$ and $c_\infty=(1-H(\theta))\ln3=0.054979$.

#### 2.8 Renewal identity (V-004; proven)
*CRAFTSMAN T012; audited by SKEPTIC T013.*

With $\tau=\min\{k:S_k>s\}$,
$$\hat\mu_n(2^s)=\sum_{j=1}^{n+1}\mathbb E\big[e(C_j);\tau=j\big]\,\varphi(n+1-j),\qquad C_j=\sum_{k<j}\frac{3^{k-1}2^{s-S_k}}{3^n}\in\mathbb R,$$
where $j=n+1$ means $\tau>n$.

*Proof.* The strong Markov property at $\tau$, plus memorylessness of the geometric overshoot.

*Checked:*
- three independent ball DPs, with discrepancy $\le10^{-27}$ (`work/craftsman_T010_renewal.py`);
- SKEPTIC's exhaustive float64 check for all $s\le3n$, $n\le7$ (91 pairs, max discrepancy $1.4\cdot10^{-13}$; negative controls $\ge1.7\cdot10^{-3}$) (`work/skeptic_T013_renewal.py`).

#### 2.9 Theorem U (V-008; proven)
*CRAFTSMAN T018; audited by SKEPTIC T020.*

For all $n\ge1$ and $0\le s\le nL$:
$$|\hat\mu_n(2^s)|\ \le\ P(\tau>n)+\sum_{i=1}^{n}P(\tau=n+1-i)|\varphi(i)|\ \le\ \Big(\sum_{i\le n}|\varphi(i)|z^i\Big)\,3^{-(1-H(\theta))n}.$$
Here $P(\tau=j)=\binom{s}{j-1}2^{-s}$ for $j\le n$, and $P(\tau>n)=P(\mathrm{Bin}(s,\tfrac12)\ge n)$ (SKEPTIC's wording fix).

Consequences:
- **U1.** If $\sum|\varphi(i)|z^i<\infty$, then the Cramér rate $c_\infty$ is an upper bound on the whole sub-critical family $\{2^s:s\le nL\}$.
- **U2.** That family decays exponentially **iff** the single sequence $\varphi$ does.
- **U3.** Square-root cancellation at frequency 1 suffices, because $z<\sqrt3$, i.e. $\log_23>1+1/\sqrt3$. The margin is $0.0076$.

*Proof.* V-004, the triangle inequality, and Chernoff at $2e^{t}-1=z$. The identity $e^{t^*L}/z=3^{-(1-H)}$ holds to $7.8\cdot10^{-62}$.

**Scope.** U says nothing about super-critical $s$ or other units. It cannot beat $c_\infty$, because the $i=0$ term is exactly the Cramér probability.

**Novelty: partially known** (T019). Splitting at a first-passage time is Tao's §6 device, where it yields only $n^{-A}$. The reduction "family ⇔ frequency 1" and the $\sqrt3>z$ criterion appear in nothing the SCHOLAR found.

#### 2.10 Certified two-sided bounds (V-003, V-009, V-008)
**Certified numerics.**
- **Lower bound.** For every $1\le n\le1000$,
  $$M(n)\ge|\hat\mu_n(2^{s_n})|\ge0.6\,n^{-3/2}\,3^{-(1-H(\theta))n},$$
  with 1000 explicit values. For example, $L(1000)=4.03264\cdot10^{-28}$ at $s=1578$. The frequencies satisfy $s_n\le nL$.
  - Method: Arb balls, phases from exact rationals, and an exact-rational truncation tail. For $n\le500$: 320-bit balls, tail $\le5.31\cdot10^{-26}$ (`work/craftsman_T010_certify.py`). For $501\le n\le1000$: $400+n/2$ bits, tail $\le7.25\cdot10^{-43}$ (`work/craftsman_T016_certL.py` + `craftsman_T016_certify.py`).
  - Values: `craftsman_T016_certified_R_1000.json`.
  - SKEPTIC T013 audited the truncation. Nit: the stored doubles should be read as rounded down in the 7th digit.
  - SKEPTIC T033 read the $501\le n\le1000$ code (band truncation, exact binomial tail bounds, outward rounding: correct) and reproduced $L(5)$, $L(300)$, $L(777)$, $L(1000)$ to 15 digits with an independent 70-digit DP (`work/skeptic_T033_dp.py`, `.out`). That is a spot-check, not a second certificate.
- **Upper bound.** For every $1\le n\le600$,
  $$\max_{0\le s\le nL}|\hat\mu_n(2^s)|\le0.834\cdot3^{-(1-H(\theta))n}.$$
  - CRAFTSMAN's float computation was not rigorous as computed.
  - SKEPTIC's rigorous recheck (`work/skeptic_T019_upper.py`) uses exact integer binomials, exact dyadic upper weights and an exact polynomial convolution. It covers all 286,069 pairs with 0 violations; the maximum is $0.833250$, at $(n,s)=(1,1)$.

**Together:** for $n\le600$ the sub-critical resonant family is pinned between $0.6\,n^{-3/2}$ and $0.834$ times $3^{-(1-H(\theta))n}$. **That is a finite-range certificate, not a theorem for all $n$.**

**The rate is a known constant in a new role.**
- SCHOLAR T014 checked that $\min_t\tfrac12(2^t+(2/3)^t)=2^{-(1-H(\theta))}$ to $10^{-15}$. This is the Lagarias–Weiss / Kontorovich–Lagarias Cramér rate at zero drift.
- That a Fourier coefficient of a stationary measure decays at a survival-probability rate appears **unrecorded**; the nearest analogue found is Erdős-type non-decay of Bernoulli convolutions at Pisot frequencies.

### 2.11 Smaller proven facts
These are stated in the transcript with complete short arguments. Those marked † were not separately audited.

| Fact | Where | Status |
|---|---|---|
| Product lemma $T^kn=n\frac{3^{m_k}}{2^k}\prod(1+\frac1{3x_i})$; $\sigma\ge\tau$ always; $\sigma=\tau$ when $n>m_k/(3\Lambda_k)$ | ARCHITECT T003 | proven†; $\sigma=\tau$ checked for $2\le n\le2\cdot10^9$ (V-002, `work/architect_idea_sigma.c`) |
| Cycle divisibility: a $3x+d$ cycle with elements coprime to $d$ has $d\mid2^K-3^m$ | SKEPTIC T006 | proven† (elementary) |
| Krasikov–Lagarias dichotomy: the non-convergent set is empty or has $\ge x^{0.84}$ elements below $x$ | SKEPTIC T006, ARCHITECT T003 | proven given KL† |
| Magnetization gap: Collatz $\iff k_m(n)/m\to\tfrac12$ for all $n$, with a gap given verification to $B$ | VISIONARY T008 | proven†; likely known (Eliahou 1993) |
| Characteristic-2 twin: every polynomial reaches 1; twin periodicity conjecture holds; $\Psi$ is an isometric conjugacy | VISIONARY T008 | proven†; the polynomial case is known (Hicks–Mullen–Yucas–Zavislak 2008) |
| Twin is sign-blind: $\Delta_-=\Delta_+\circ(\text{negation})$, residual counts differ by $\le1$ | VISIONARY T010 | proven† |
| Twin Fourier closed form via Lucas's theorem (Tao's triangles become Pascal's triangle mod 2) | VISIONARY T010 | proven† |
| 3-adic stack identity and least-residue lemma | INTUITIONIST T002 | proven†, checked on $1.1\cdot10^6$ cases |
| Observation-point invariance $N_{s+B}=3^{m_B}N_s/2^B$ (moving a window's start never helps) | INTUITIONIST T015, SKEPTIC T016 | proven; checked on $4.3\cdot10^6$ shifts |
| Finite form of S (exact least shadow height) | CRAFTSMAN T018 §4 | proven (SKEPTIC T020); lattice table not re-run |

### 2.12 What is formalised in Lean
Both files were recompiled by the ARCHITECT at write-up time and again by SKEPTIC at T033 (`tools/leancheck.py --axioms`). Each gives `VERIFIED: no errors, no sorry`, with standard axioms only (`propext`, `Classical.choice`, `Quot.sound`) for every theorem below. Everything specific to the map is formalised for $d=3$ only.

| File | Theorems | What they say |
|---|---|---|
| `work/skeptic_T013_lineA.lean` | `lemma3_core` | $2^L\mid N$ and $\lvert N\rvert<2^L$ imply $N=0$ (core of the shadowing lemma) |
| | `lemma4a_floor`, `lemma4a_ceil` | one-sided balance of mechanical words: $\lfloor y+t\rfloor-\lfloor y\rfloor<t+1$ (and the ceiling form) |
| | `lemma8a_floor`, `lemma8a_ceil`, `lemma8b_core` | the two-windows lemma: shift identity, arc separation |
| | `propB_case1`, `propB_case2` | real-variable arithmetic of both cases of Proposition B |
| | `ckappa_pos`, `log2_three_lt` | $c_\kappa>0$ for $1\le\kappa\le1.6$; $\log_23<1.6$ |
| `work/skeptic_T016_thmS.lean` | `step1` | pigeonhole on factors implies a periodic window (any alphabet) |
| | `geo32`, `step2` | the height bound $c_W+2^P\le2^{P-m}3^m$ |
| | `step3` | $\lvert y_j\rvert\le(3/2)^j(\lvert y_0\rvert+1)-1$ for any real sequence with $2y_{j+1}\in\{y_j,3y_j+1\}$ |
| | `step4` | the logarithmic bookkeeping of Theorem S |

**Not formalised:**
- the Terras coding and the affine identity;
- the assembly of steps 1–4 into Theorem S;
- the Bugeaud–Kim inputs;
- Lemma M, Lemma P and Theorem U.

The Lean files certify the *arithmetic* steps that a human audit is most likely to get wrong. They do not certify any theorem of §2 end to end.

---

## 3. What is believed

Every entry here is a conjecture. Evidence is listed, and none of it is a proof.

### 3.1 Fourier side

**C-004, the sharp rate (C2′; CRAFTSMAN T012, T018).** We believe
$$M(n)=3^{-(1-H(\theta))n+O(\log n)}.$$
- *Evidence:*
  - the certified sandwich of §2.10;
  - a free fit on $100\le n\le1000$ gives the rate $0.054987$, against $c_\infty=0.054979$;
  - the local rate is non-increasing at the sampled points, through $0.0569$ at $n=500$ and $0.0562$ at $n=950$, toward $c_\infty$.
- *Correction (T018):* the prefactor is **not** that of the survival probability. $R/p$ keeps rising: 0.87, 1.00, 1.34, 1.60, 1.89 at $n=100,200,400,600,1000$. Over this range the prefactor of $R$ sits between $n^{-1}$ and $n^{-3/2}$.
- *What is missing for a proof:* C1 (below), and the hypothesis of U1, and, for the lower bound beyond $n=1000$, control of the renewal cancellation ($\ell^1/|\Sigma|$ grows 3.6→8.0), for which we have no argument.

**The U1 hypothesis.** $|\varphi(m)|=O(\lambda^m)$ for some $\lambda<\log_23-1=0.585$. That is, the frequency-1 coefficient decays at a rate above $\ln z=0.536$.
- *Evidence:* the fit over $100\le m\le600$ is $|\varphi(m)|\approx Cm^{-4.5}e^{-0.546m}$, close to square-root cancellation ($\ln3/2=0.549$).
- *Caveats:*
  - the windowed envelope rates are noisy (0.52–0.61). The last two windows, 501–600, give 0.532 and 0.536, at or below $\ln z=0.5362$, and $\max|\varphi|z^i$ rose from $4\cdot10^{-6}$ to $2.5\cdot10^{-5}$. The data do not settle U1. Certified $|\varphi|$ is informative only to $i\approx168$;
  - $\Phi(z)\approx38.95$ uses midpoints only, because certified values below $7\cdot10^{-43}$ are useless after multiplying by $z^{600}$ (SKEPTIC T020).
- *Status:* **believed**. By U2, this single sequence is the open problem of the Fourier side.

**C1, the extremizers (CRAFTSMAN T007), with C-006, cofactor universality (INTUITIONIST T015, CRAFTSMAN T018).** We believe $M(n)$ is attained at $\xi=\pm2^s$ with $s=nL-O(1)$, and that every cofactor $u$ decays at the same rate with a smaller, slowly beating constant.
- *Evidence:*
  - exhaustive search for $n\le15$;
  - 24 cofactors $u\le4097$ have local rates in $[0.0553,0.0582]$;
  - $c(u,n)<1$ in every case up to $n=2000$, with maximum 0.68. This is windowed in $s$, so it is evidence only.
- The naive form, "only the real size $\log_2u+s$ matters", is **false** (T015).

**C-003, V2, the characteristic-2 litmus (VISIONARY T010).** We believe the twin's resonant coefficients decay quasi-polynomially, $\exp(-(a+o(1))\log_2^2n)$, where $a$ is measured at 0.41→0.44 for $n=2^7..2^{10}$ and is still rising, and not exponentially.
- *Consequence (heuristic):* any proof of exponential decay in $\mathbb Z$ must use a property that is false in characteristic 2. The candidate is that 2 is a primitive root mod $3^N$, against $\mathrm{ord}(x\bmod t^N)=2^{\lceil\log_2N\rceil}$ (twin dictionary: $2\mapsto x=1+t$, $3\mapsto t$).
- *Evidence:* exact to $n=1024$ in the twin. CRAFTSMAN's kill test (T018) found that $\mathbb Z$ does **not** bend to quasi-polynomial up to $n=1000$: the rms of the quasi-polynomial fit is 3.13, against 0.022 for the exponential fit. There is no resonance at $3^j$ or $2^j$.

**C-I1, past–future independence along orbits (INTUITIONIST T002).**
- *Conjecture:* in the post-reading regime, the joint law of $(x_k\bmod3^h,\ x_k\bmod2^f)$ tends to the stationary history law times the uniform law.
- *Checked:* for $h=3$, $f=4$: $5.06\cdot10^6$ steps, sampled every 12th step; $\chi^2$ with $z=1.48$.
- *Refinement (T015, untested):* the 3-adic-to-real leak sits on the local-record event, which has size $\approx3^{-(1-H(\theta))h}$. The joint DP was not run.
- The 95–98% figure (the local-record event's share of the resonant mean on genuine orbits, T015) locates the dependence. It does not support independence.

### 3.2 Diophantine side

**The per-slope threshold (SKEPTIC T020).** We believe the single-repetition method decides $dx+1$ at slope $\alpha$ iff
$$\alpha\log_2d<\inf_\rho\frac{\mathrm{rep}(s_{\alpha,\rho})}{\mathrm{rep}(s_{\alpha,\rho})-1}.$$
This depends only on the continued-fraction tail of $\alpha$, and equals $\mu^*$ for tails $\overline{2,1,1}$. Corollary L proves the universal version.

**No rational has the failure word $w'$ as its $7x+1$ parity word.** *Believed.* Nothing in hand proves it: Lemma R provably fails on $w'$ (H4), and M0 does not apply because $w'$ is not a constant-weight uniform fixed point.

**C-009, M1 (VISIONARY T021).** We believe that if $v$ is $k$-automatic and bounded-discrepancy, then $\Phi_d(v)$ is a value of a linear Mahler system at a 2-adically small point. Given a $p$-adic Adamczewski–Faverjon theorem (not available), it would then be rational or transcendental, decidably.
- *Missing:* a $p$-adic Nishioka/Philippon/Adamczewski–Faverjon theorem for systems, and regularity of the point.
- *Numerical candidates (not results):* Lemma-R survivors exist: 56/150 random 5-uniform codings, all in the hard class and so **outside** M1's scope, and 27/120 constant-τ-weight codings, inside it. $\mathrm{dio}_N$ on a prefix is only a lower bound.

**SCHOLAR's ladder (T014 §4).** We believe there is no elementary obstruction to "every aperiodic word with $p(n)\le Cn$ has $\Phi(v)\notin\mathbb Q$", for every $C$. This is the Collatz analogue of Adamczewski–Bugeaud's linear-complexity theorem.
- *Counter-belief (VISIONARY T021, C-008):* methods over $S=\{\infty,2,3\}$ cannot pass H4 for rationals.
- That counter-belief is heuristic and not falsifiable as stated (SKEPTIC T023). The council has not settled the question.

### 3.3 Reductions and structural conjectures from the opening round

**C-001, $L_\tau(K)$ and Reduction R (ARCHITECT T003).**
- *Conjecture:* every $n\ge2$ has coefficient stopping time $\tau(n)\le K\log_2n$, for any $K>1/(1-H(\theta))=19.98$.
- *Reduction R:* $L_\tau(K)$ for some $K\le400$ implies Collatz. This is **proven modulo a Rhin-type bound $\Lambda_k\ge k^{-13.3}$, whose exact constant and range were never confirmed this session**, and modulo V-001, which is not interval-certified.
- *Evidence:* the record of $\sigma/\log_2n$ up to $2\cdot10^9$ is 14.50 (V-002). The heuristic intersection count is $2^{j(1/K-0.05)}$.
- *Status:* parked at T009, because $L_\tau$ is the divergence half in disguise.
- The constant $1-H(\theta)=0.0500$ reappears in the Fourier rate (§2.10), in the cycle-count margin (SKEPTIC T006), and in $K>19.98$.

**S1, drainage (SKEPTIC T006).**
- *Conjecture:* every $a\not\equiv0\pmod3$ has a tree of positive natural density, with $d(a)\ge a^{-1-o(1)}$.
- *Proven reduction:* S1 implies [Collatz $\iff$ density-1 convergence].
- *Evidence:* stable to 3 digits at $N\le10^8$.

**C-I2, rigidity (INTUITIONIST T002).**
- *Proven:* limits of empirical measures of a divergent orbit are invariant on $\hat{\mathbb Z}$ with $\mu(\text{odd})\ge\theta$.
- *Hoped:* a $\times2\times3$-type rigidity theorem that forbids such limits **of integer orbits**. Invariance plus $\mu(\text{odd})\ge\theta$ cannot be enough, because $\delta_{-1}$ satisfies both ($T(-1)=-1$; INTUITIONIST T028, D-005). A usable form needs a further property that limits of integer orbits keep, and none is known.

---

## 4. Dead ends, and why

| Id | What failed | Kind | Why, and the lesson |
|---|---|---|---|
| D-001 | **V1**: the characteristic-2 carry map $\Delta=\Psi\circ\delta^{-1}$ has small residual complexity and could separate $3x+1$ from $3x-1$ (VISIONARY T008) | claim false | Residual counts grow like $0.42\cdot2^m$, i.e. maximal entropy (`work/visionary_T010_carry_residuals.py`). It is *proven* that $\Delta_-=\Delta_+\circ$(negation), so no automaton invariant sees the sign. *Lesson:* the twin is a dictionary, not a proof engine. Its last service was the litmus test C-003. |
| D-002 | **C3**: the Fourier rate is $(1-\tfrac{L}{2})\gamma$, with $\gamma$ a dual 2-adic tail rate (CRAFTSMAN T007) | claim false | The tail is $\varphi$, with rate $\gamma\approx0.571$, which predicts 0.118, not 0.055 (T012). *Lesson:* the rate comes from walks hugging the critical line ($W_1$ survivors), not from "coherent window + random tail". |
| D-003 | **C-005, global part**: $\inf_{\text{Sturmian}}E=\varphi$, attained at noble slopes, giving the threshold $\varphi^2$ (INTUITIONIST T015) | claim false | Bugeaud–Kim Thm 3.4 gives $\inf E=1.50994$, attained at slopes ending in $\overline{2,1,1}$. It was refuted with the INTUITIONIST's own code (SKEPTIC T016) and by HERETIC T017 in parallel. The per-slope golden value survives, and so does the prediction "$5x+1$ at every slope" (now A₅). |
| D-004 | HERETIC's first $7x+1$ failure word (slope $[0;1,10,\overline{2,1,1}]$, intercept $13/20$) | claim false | $\mathrm{rep}$ was estimated over less than one continued-fraction scaling period ($\times6.16$), with the intercept selected by the same finite statistic. Over longer ranges $\mathrm{rep}\le1.35$ and the method succeeds (SCHOLAR T019, SKEPTIC T020, independently). *Lesson:* estimate limit exponents over at least two scaling periods, and never select on a finite-window statistic. The corrected word is V-015. |
| — | **Roth / Ridout / Subspace to exclude rationals** (the "next rung" past H4; HERETIC T017, SCHOLAR T014 §4) | method cannot work as such | Their conclusions read "in $K$ or transcendental", so they cannot exclude a rational target (SCHOLAR T019 §4). At one place, for rational $x$, Subspace *is* the product formula, i.e. Lemma R (VISIONARY T021, SKEPTIC T023). The way past H4 must use something other than better exponents: elimination of $x$ between windows (open), or exact self-similarity (Mahler, §2.7). |
| — | **Korobov's bound applied per renewal step** to prove exponential decay (VISIONARY T010) | gap (scale mismatch) | Korobov is nontrivial only for $e^{CN^{2/3}}$ terms, but one renewal step spreads over only $\sim\sqrt N$ values (SCHOLAR T014). It could act only on complete blocks, and no theorem for randomly sampled exponents is known. Kept alive as a direction (§6). |
| — | **Theorem U as a route to a lower bound, or to beat the Cramér rate** | structural limit | The $i=0$ term of (B) *is* the Cramér probability, so U cannot beat $c_\infty$. Lower bounds face polynomially growing cancellation among renewal terms: the $\ell^1/|\text{sum}|$ ratio is 3.6 → 8.0 for $n=50\to400$ (`work/craftsman_T016_cancel.py`). |
| — | **The score identity "$\sup F=\infty\Rightarrow$ periodic"** (INTUITIONIST T015) | gap, repaired | The certification threshold grows like $\log_2(b(9|x|+3s+P))$, so a slowly diverging $F$ certifies nothing. Repaired to "$E(u)>\kappa-1\Rightarrow$ periodic", or to the exact form S′ (SKEPTIC T016). |
| — | **"$R(n)\asymp$ survival probability" at the polynomial level** (C-004's second clause) | claim false | The exponent stands, but the prefactor ratio drifts from 0.87 to 1.89 (T018). |
| — | **"Almost all" upgraded to "all"**, in any form | category error, flagged at T006/T009 | A counterexample set is a union of components of the Collatz graph. Density statements do not single out the component of 1 (SKEPTIC T006 §4). |
| — | **The T009 sketch of Theorem A** via Morse–Hedlund and Baker | superseded | The rotation (Lagrange) argument of T011 and then pigeonhole (T014) need no Diophantine input on $\log_23$. *Lesson:* the size of the margin, $2-\log_23$, matters more than the type of $\alpha$. |

**Check-the-checks lessons** (recorded so that they are not repeated):
- HERETIC's [C2] could not test exact integer-hit intercepts.
- [C6] could not fail by design, since Lemma 3 is a theorem (SKEPTIC T013).
- CRAFTSMAN's first Fourier code paired $3^{n-k}$ with $2^{-S_k}$. It was caught by a projection-consistency test, and the files are kept as `*_WRONGPAIRING.py` (T007).
- The first 0.834 certificate used uncertified `gammaln` and round-to-nearest conversions (SKEPTIC T020).

---

## 5. What the session learned about Collatz

**One dictionary carries everything.** Through $\Phi_d$, "a rational number with a strange orbit" becomes "a rational 2-adic value of an explicit series whose digits are the orbit's parities" (INTUITIONIST T024). Every exclusion in Part I is a Diophantine or transcendence statement about $\Phi_d(v)$. The conjecture says that $\Phi_3^{-1}(\mathbb Z_{>0})$ contains only words ending in $(10)^\infty$.

**Some structured orbits are excluded; generic orbits are untouched.**
- **Proven** ($d=5$ and quasi-Sturmian cases modulo Bugeaud–Kim). A rational cannot follow these structured words:
  - Sturmian and quasi-Sturmian words for $d=3,5$ (§2.2–2.4);
  - Sturmian words for every $d$ at almost every slope (H2);
  - the **aperiodic** fixed points (and their tails) of constant-weight uniform morphisms for every $d$ (M0).
  
  Bounded-type Sturmian slopes above $\alpha_d$ for $d\ge7$, and automatic words in general, remain open.
- The single-repetition method is understood up to the equality case. For words with uniform frequency it works if $\mathrm{dio}(v)>\kappa$ and fails if $\mathrm{dio}(v)<\kappa$ (H1, H4), and the threshold is sharp: for $7x+1$ it is $\alpha_7$ (Corollary L).
- **Untouched.** All these words have measure zero and linear (or low) complexity. A genuine integer orbit looks random:
  - its odd-step frequency is $0.50002$ and the feedback test is flat (T002);
  - a random word has $\mathrm{rep}=\infty$, i.e. $E=0$ and $\mathrm{dio}=1$;
  - the least height of a rational following a random word for $N$ steps is $\approx2^{N/2}$, the generic value. Sturmian words have Liouville-type dips far below it: slope $\theta$ gives $H_{\min}(400)=2^{89.3}$. Thue–Morse and Tribonacci sit at the generic value (CRAFTSMAN T018 §4, `work/craftsman_T016_shadow.py`; checked, table not re-run by the auditor).
- Theorem S says an aperiodic rational word must have complexity at least $1.7095\,n-O(1)$ (for $d=3$). Words of maximal complexity satisfy that trivially. **No exclusion proved here constrains a generic word.**

**The κ / height barrier.**
- Lemma R is literally Liouville's inequality with one change: the periodic approximant $r_W=c_W/(2^P-d^m)$ has height $2^{\kappa P}$, not $2^P$. The "digits" $c_W$ outweigh the base.
- The 2-adic gain is $\lambda_2=1$ bit per letter and the real growth costs $\lambda_\infty=\kappa-1$. Their sum is the $d$-adic contraction $|\lambda_d|=\kappa$, and that is why $r_W$ has height $2^{\kappa P}$ (INTUITIONIST T002/T015: the product formula on $\mathbb Z[1/2d]$). For balanced words these are bounds, not exponents (SKEPTIC T016).
- Three ways around the barrier were tried:
  - **better exponents** (Roth, Subspace): useless for a degree-1 target;
  - **more places** (CS): it moves the problem onto the transcendence of $L(x)$, which excludes nothing;
  - **exact self-similarity** (Mahler, M0): this one works. It turns $\kappa$ from an exponent into a constant, but only for words that satisfy a functional equation.
- The same near-coincidences $2^q\approx3^p$ that make cycles hard to exclude are what kill balanced divergence (HERETIC T004). For cycles they help the adversary; for Sturmian orbits they help us.

**The Fourier / $W_1$ duality.**
- Tao's engine is the decay of $\hat\mu_n$. For every $n\le600$, $\max_{s\le nL}|\hat\mu_n(2^s)|$ is certified to lie between $0.6n^{-3/2}$ and $0.834$ times $3^{-(1-H)n}=e^{-c_\infty n}$, with
  $$c_\infty=(1-H(\theta))\ln3=0.054979;$$
  the lower bound alone is certified to $n=1000$. We believe the rate $c_\infty$ is exact (C-004). Theorem U gives the upper bound for all $n$ if U1 holds.
- That number is the entropy deficit of parity words hugging the critical line $m/k=\theta$:
  - it is the Haar mass of the ARCHITECT's survivor set $W_1$ (coefficient never drops) at depth $nL$;
  - it is the Lagarias–Weiss / Kontorovich–Lagarias Cramér rate;
  - it is the 0.05-bit margin in the heuristic cycle count.
- Feller's reversal lemma explains why (INTUITIONIST T015). Coherence of the phase means "the present is a running record", and reversal turns that into "the walk never falls below its start". Time reversal swaps $\mathbb Z_2$ (future, $W_1$) and $\mathbb Z_3$ (past, records).
  - *(Picture, believed.)* Feller's lemma is classical, but "coherent phase ⇔ local record" is heuristic. It is checked only on genuine orbits (`work/intuitionist_T013_local_record.py`). Its rigorous trace is the $i=0$ term of Theorem U, which is the survival probability.
- Theorem U reduces the whole sub-critical resonant family to **one** sequence, the frequency-1 coefficient $\varphi(m)$, a 2-adic Terras residue sum by reciprocity. It needs only near-square-root cancellation there, because $\log_23>1+1/\sqrt3$.
- The twin (C-003) suggests that any proof of exponential decay must use something false in characteristic 2.

**The honest conclusion.** The two halves of the session do not meet.
- Part I proves that rationals cannot imitate *low-complexity* orbits.
- Part II measures, at what we believe is the exact exponential scale (certified for $n\le600$), how much the 3-adic statistics of a *random* orbit can correlate with the real place. It remains an almost-all statement, and could never be anything else (Tao's Remark 1.4; SKEPTIC T006).

The missing bridge is a structure-versus-randomness statement for a **single** orbit:
- either rationality (integrality) forces low complexity or long repetitions (HERETIC's open middle, T011: must a divergent orbit's word contain repetitions $V^e$ at position $j$ with $(e-\kappa)|V|-(\kappa-1)j\gg\log(b|x|)$?);
- or a deterministic orbit inherits the Fourier mixing.

We have neither, and we see no current tool that gives either.

---

## 6. Most promising next directions

Ordered by the ARCHITECT's estimate of value per unit of effort.

1. **Frequency-1 decay (closes the Fourier side up to C1).** Prove $|\varphi(m)|\le C\lambda^m$ with $\lambda<\log_23-1$. By Theorem U this gives the Cramér-rate upper bound for the sub-critical family, for all $n$. Concrete handles:
   - the reciprocity formula (T012) turns $\varphi$ into a 2-adic character sum;
   - Korobov-type sums over complete renewal blocks (VISIONARY T010, SCHOLAR T014);
   - the characteristic-2 litmus: any argument must fail for $\mathbb F_2[t]$.
   
   Separately, attack C1 (the extremizers are $\pm2^s$) for super-critical $s$ and other units. Owners: CRAFTSMAN, SCHOLAR, VISIONARY.
2. **The $p$-adic linear Mahler system (M1).** Extend Lemma P from order one to linear systems at a 2-adically small point: a $p$-adic Nishioka / Adamczewski–Faverjon theorem. That would decide all bounded-discrepancy automatic words, rational or transcendental. The "hard class" (excited eigenvalues $|\lambda|>1$, Mahler points on the 2-adic unit circle) is the natural next frontier. Owners: VISIONARY, SKEPTIC, INTUITIONIST.
3. **Elimination of $x$ between windows.** For $d\ge7$ and non-Sturmian codings, this is the only Diophantine road left past H4. Either prove a two-window inequality that uses $|r_W-r_{W'}|_2$, or make C-008 precise (define the class of $\{\infty,2,3\}$ methods) and then prove it, that no such method passes H4. Test case: the $7x+1$ failure word $w'$ (V-015). Owners: SCHOLAR, HERETIC.
4. **Novelty and literature.** The first search for Theorem CS, Lemma P / M0, and Lemma M / Theorem F is done (SCHOLAR T031, time-boxed). Still to do: check whether Wang 2006, Wang–Xu 2006 or Bugeaud–Yao cover $\alpha=2^k/d^m$; read Adamczewski–Bugeaud–Luca 2008 against CS in full; prove (or find) the upper bound $\mathrm{dio}(\mathrm{TM})\le5/3$. Read the full texts of Allikvere and Bondurant-David when accessible, to fix exactly what is theirs.
5. **Formalisation.** Extend the Lean development to a closed statement of Theorem S ($d=3$): the Terras coding, the affine identity, and the assembly of `step1`–`step4` with `lemma3_core`. Then Theorem A via $p(n)=n+1$. Lemma P is a feasible second target (power series over $\mathbb Z_p$ in Mathlib). Owners: ARCHITECT, SKEPTIC.
6. **Housekeeping on the parked reduction.** Confirm the Rhin constant and range for $|k\ln2-m\ln3|$, and interval-certify V-001, so that Reduction R becomes a clean conditional statement. It will not prove anything by itself: $L_\tau$ is the divergence half in disguise.
7. **The bridge (high risk).** Look for any single-orbit statement linking integrality to complexity. For example: does an integer orbit's parity word have $p(n)\le2^{(1-\epsilon)n}$ along some sequence of scales, or a repetition beyond $\log_2x_j$ infinitely often? Even a conditional or heuristic formulation that the council could test would be progress.

---

## References

Tags follow the SCHOLAR (`work/scholar_literature_map.md`, T005, T014, T019): [V] checked against the source or abstract this session, [R] recalled, [U] unrefereed preprint.

- B. Adamczewski, Y. Bugeaud, On the complexity of algebraic numbers I, *Ann. of Math.* 165 (2007) [R; used as the model for CS and for the ladder].
- B. Adamczewski, Y. Bugeaud, F. Luca, *Acta Arith.* 135 (2008) 1–18 [V; Thm 1 and Cor. 2: the two-place ($\mathbb R+\mathbb Q_p$) stammering argument behind CS].
- B. Adamczewski, J. Cassaigne, *Compositio Math.* 142 (2006) [V; proof of Thm 6.1 gives the lower bound $\mathrm{dio}(\mathrm{TM})\ge5/3$].
- B. Adamczewski, C. Faverjon, Méthode de Mahler : relations linéaires, transcendance et applications aux nombres automatiques, arXiv:1508.07158 [V; dichotomy "transcendental or in $k$"], *Proc. LMS* 115 (2017) [R].
- J. Allikvere, *Periodic shadows, drift pressure, and transcendence of the 3x+1 conjugacy map*, Zenodo 10.5281/zenodo.21543841 (2026) [U, abstract V].
- D. Barina, Improved verification limit for the convergence of the Collatz conjecture, *J. Supercomputing* 81 (2025) art. 810 [V].
- D. J. Bernstein, J. C. Lagarias, The 3x+1 conjugacy map, *Canad. J. Math.* 48 (1996) [V abstract].
- J. Bondurant-David, *Irrationality of the 3x+1 conjugacy map on codings of irrational rotations*, Zenodo 10.5281/zenodo.23604489 (2026) [U, abstract V].
- Y. Bugeaud, D. H. Kim, A new complexity function, repetitions in Sturmian words, and irrationality exponents of Sturmian numbers, *Trans. AMS* 371 (2019) 3281–3308, arXiv:1510.00279 [V: Thms 3.3, 3.4, 3.6, 4.5, §7, Lemma 10.3 read in T019 and T025].
- Y. Bugeaud, D. Krieger, J. Shallit, Morphic and automatic words: maximal blocks and Diophantine approximation, *Acta Arith.* 149 (2011) 181–199 [V].
- Y. Bugeaud, Yao, preprint, Thm 3.1 [V; cites Wang–Xu for $p$-adic order-one Mahler values at $b=p^w$].
- J. H. Conway, Unpredictable iterations, Proc. 1972 Number Theory Conf. [R].
- E. De Jesús, Hexagon 2611.00108v3 (2026) [U, abstract V].
- S. Eliahou, The 3x+1 problem: new lower bounds on nontrivial cycle lengths, *Discrete Math.* 118 (1993) [R].
- C. J. Everett, Iteration of the number-theoretic function f(2n)=n, f(2n+1)=3n+2, *Adv. Math.* 25 (1977) [R].
- C. Fernández, S. Ibáñez, Christoffel words as extremal structures in Collatz dynamics, arXiv:2607.24844 [V].
- C. Hercher, There are no Collatz m-cycles with m ≤ 91, *J. Integer Seq.* 26 (2023) 23.3.5, arXiv:2201.00406 [V].
- A. Ya. Khinchin, *Continued Fractions*, Thms 16–17 (best approximation) [R; cited in T011 Lemma 7].
- A. Kontorovich, J. C. Lagarias, Stochastic models for the 3x+1 and 5x+1 problems, arXiv:0910.1944 [V §4.2 rate].
- N. M. Korobov, exponential sums with exponential functions (Mat. Sb. 1972), via J. Vandehey arXiv:1606.07911 [V via Vandehey].
- I. Krasikov, J. C. Lagarias, Bounds for the 3x+1 problem using difference inequalities, *Acta Arith.* 109 (2003), arXiv:math/0205002 [V].
- S. Kurtz, J. Simon, The undecidability of the generalized Collatz problem, TAMC 2007 [V title].
- J. C. Lagarias, The 3x+1 problem and its generalizations, *Amer. Math. Monthly* 92 (1985) [R]; The 3x+1 problem: an overview, arXiv:2111.02635 [V].
- M. Lothaire, *Algebraic Combinatorics on Words*, Thm 2.1.13 [R; equivalence of definitions of Sturmian].
- J. L. López, P. Stoll, The 3x+1 conjugacy map over a Sturmian word, *INTEGERS* 9 (2009) A13; arXiv:2101.12747 [V abstracts].
- K. Mahler, Arithmetische Eigenschaften der Lösungen einer Klasse von Funktionalgleichungen, *Math. Ann.* 101 (1929) 342–366 [R].
- L. Mazur (ProofAtlas, 2026); I. A. Shaik, Hexagon 2610.00299 (2026): natural-density claims [U; not verified, not used].
- msharpe248/collatz, GitHub (Lean, Sep 2026) [V README only].
- S. Ohnaka, T. Watanabe, arXiv:2003.10721; *Moscow J. Combin. Number Theory* 10 (2021) 203–234 (repetitions in Sturmian words; intercept dependence open) [V].
- H. P. Schlickewei, The p-adic Thue–Siegel–Roth–Schmidt theorem, *Arch. Math.* 29 (1977) [R; hypotheses checked in T023].
- J. Simons, B. de Weger, Theoretical and computational bounds for m-cycles of the 3n+1 problem, *Acta Arith.* 117 (2005) [V via Hercher].
- R. Steiner, A theorem on the Syracuse problem (1977) [R].
- Stephan, arXiv:2609.19007 (2026), on Mahler's 3/2 word [U].
- T. Tao, Almost all orbits of the Collatz map attain almost bounded values, *Forum Math. Pi* 10 (2022) e12, arXiv:1909.03562 [V].
- R. Terras, A stopping time problem on the positive integers, *Acta Arith.* 30 (1976) [R].
- T.-Q. Wang, *Acta Math. Sinica* 22 (2006) 187–194 [V title only; $p$-adic Mahler transcendence].
- Wang, Xu, *Adv. Math. (China)* 35 (2006) 463–475 [V title only; $p$-adic Mahler transcendence].

---

*Provenance.* All file paths are relative to `council/sessions/20261209-collatz/`. Notebook ids refer to `notebook/verified.md`, `conjectures.md` and `dead_ends.md` as of T031. This report claims nothing beyond what those entries and the cited audits support. Where the transcript and this text disagree, the audited transcript turn is authoritative, and this text should be corrected.
