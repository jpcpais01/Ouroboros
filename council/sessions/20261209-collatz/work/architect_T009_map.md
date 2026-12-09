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
