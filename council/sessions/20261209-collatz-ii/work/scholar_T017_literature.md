**NOVELTY SEARCH after the recall round (T011–T015).** Everything below was read at the source today, via abstracts, PDFs and OEIS. A warning comes first. **Between August and November 2026 a wave of preprints landed right on our objects.** They are unrefereed and mostly AI-assisted, but some come with Lean proofs. They change the map.

**The 2026 cluster**
- **Mazur, "Positive Lower Density of Collatz Predecessors", ProofAtlas v1.0, 6 Sep 2026.**
  - Thm 1.1: for every $a$ with $3\nmid a$, $\#\{n<X:a\in O(n)\}\ge c_aX$ for $X\ge X_a$. No assumption that $a$ reaches 1 or is non-periodic. $c_a$ is non-effective and not uniform in $a$.
  - Cor 1.2: "either every positive integer reaches 1, or $d(E)>0$."
  - Lean 4 with only the standard axioms, as the page states. No independent LeanChecker run and no human refereeing.
  - Method: inverse Syracuse words weighted by $\omega(w)=3^d/2^A$, plus "finite ternary mixing" mod $3^k$, plus a non-periodic seed with no positive return, which makes distinct words give distinct integers.
  - Companion paper: positive density of $n$ that reach 1 within $10.46\log n$ steps (v2.1). Refinements: Lau (Hexagon 2610.00249, AxiomProver) and Shaik (Hexagon 2610.00523, rate $>3/\log(4/3)$).
- **Sultanow, "Same Shadows, Different Forests", Preprints.org 202610.2552 v4, 27 Nov 2026.**
  - $h(a)$ is the **logarithmic density** of $P(a)$. Its existence (Prop 7a) is claimed via Tao and Gonçalves–Greenfeld–Madrid.
  - The exact recursion $h(a)=h(2a)+h(\frac{2a-c}3)$ off cycles, and $h=0$ on $3\mid a$.
  - Thm 3 (claimed proven): for each class $r$ mod $3^n$, $\liminf\frac1X\sum_{a\le X,\,a\equiv r}a\,h(a)\ \ge\ \frac{2}{\log(4/3)}\,\mathbb P(c\,\mathrm{Syrac}(\mathbb Z/3^n)=r)$.
  - Conj 1 asks for equality.
  - Cor 6(b): if $\limsup\frac1X\sum_{a\le X}a\,h(a)\le\frac2{\log(4/3)}$, then every $m$ with $h(m)>0$ has a bounded orbit.
- **Pratiher, arXiv:1608.03600 v8, 20 Nov 2026.**
  - Eq. (12): $\frac{|\mathrm{Pred}(a)\cap[1,N]|}N\approx\kappa\frac{h(a)}a$, with $\kappa=\frac2{\log(4/3)}$ and $h\approx3^m\pi_m(a\bmod 3^m)$.
  - He adds that it "cannot hold literally" and reports a correlation of logs of 0.945 at $m=10$.
  - Conj 7.1, an "octave law" with constant $2\log2/\log(4/3)$.
  - Proven: the stationary mass of $-1$ mod $3^k$ is $\ge\frac43 2^{-k}$, and $3^m\pi_m$ does not converge uniformly (Thm 5.5).
- **Tavares, arXiv:2608.27617.** Proves Conjectures 1 and 3 of Wirsching's uniform-$c/a$ program (Wirsching, DCDS 9 (2003) 771–787). Conjecture 2 is still open.

**Verdicts**

**(a) Green law $x\,d(\mathrm{Tr}\,x)\approx\kappa g(x)$: PARTIALLY KNOWN.**
- $\kappa=2/\log(4/3)=6.95212$ is the classical mean stopping-time coefficient (Crandall; Lagarias–Weiss; stated in Applegate–Lagarias math/0103054).
- The law itself appears as a heuristic in Pratiher (12) and as Sultanow's Conj 1 (averaged over classes, log density). Sultanow claims a proof of the lower half (Thm 3).
- Wirsching (LNM 1681; DCDS 2003; Bielefeld preprint) has 3-adic averages and the goal $c/a$, but not $\kappa g$.
- **Apparently new:**
  - the pointwise accuracy: class means within 0.6–2.3%, and $r=0.98$ against $f_{23}$. Pratiher reports only 0.945 on logs.
  - the Architect's exact identity: $f_n$ on the integers equals the harmonic generation mass;
  - the cycle spikes and dips.

**(b) The four reductions.**
- Heretic's Lemma and my Lemma 2: **KNOWN**, now that Mazur's Thm 1.1 makes (II) unconditional. They are Mazur's Cor 1.2, and Sultanow's Cor 5 gives positive log density of every invariant set. I found the rate form nowhere.
- (P)+(N): (P) in arithmetic form *is* Mazur's Thm 1.1, if it is correct. The implication itself I did not find stated. Its mechanism, exact monotonicity along orbits plus an upper bound, is the mechanism of Sultanow's Cor 6(b). **Partially known.**
- (P)+(S) in the 3-adic $f_n$ form: **apparently new**. Its arithmetic twin is Sultanow's Cor 6(b).
- Mazur's weights $3^d/2^A$ are exactly our path weights $\prod 3/2^{a_i}$. **Line 1(b), "Krasikov–Lagarias re-aimed at harmonic generation mass", is in substance the method of Mazur's proof.**

**(c) Register and sign-blind escape: PARTIALLY KNOWN.**
- The AP→AP pipe and "$n<2^k$ ⇒ the parity vector determines $T^kn$" are Terras 1976 / Everett 1977 / Lagarias 1985.
- The conjugacy of $3x-1$ with the negative integers is classical.
- The 2-versus-3 automaton picture: Kari, "Cellular automata, the Collatz conjecture and powers of 3/2" (DLT 2012).
- I did not find stated anywhere: the reading "the output bit $F$ is the parity of the least residue", the flip $1\oplus F$ for negative integers, or the target (NE).

**(d) HD, $\min|x|\le17b$: APPARENTLY NEW as a conjecture.**
- Antecedent: Belaga, Acta Arith. 106 (2003) 197–206, gives $\mathrm{prg}(C)\le d/(2^{l/k}-3)$. That is the Skeptic's $x_{\min}\lesssim m/(3|\delta|)$, and it is not uniform in $d$.
- **Test data.** The Lagarias 1990 PDF would not load. Instead I used Morley's OEIS tables, which follow Lagarias's notion of primitive cycle and the Belaga–Mignotte tables, with numerators $c=b\,x$:
  - A226665/6 (3x+k records): $347/5^2=13.88$, $7055/29^2=8.39$, $177337/343^2=1.51$; every other record is $<1$.
  - A226681/2 (3x−k): $17$ at $k=1$, $4819/23^2=9.11$, $1457663/467^2=6.68$ (this is the $(84,53)$ type); every other record is $<1$.
  - Because records bound all smaller entries, **HD holds on every tabulated primitive cycle**, up to $k\approx3.2\cdot10^5$.
  - This independently confirms the Skeptic's 13.88, 9.11 and 8.39.
  - Caveat: the searches started below $10^8$, so HD is genuinely tested only for $b\lesssim2400$. That still extends the Skeptic's $b\le127$ by a factor of 20.

**(e) Uniform (S) ⇒ heights, and the cycle dichotomy:** the 3-adic statements are **apparently new**. The cycle equation is classical (Böhm–Sontacchi, Steiner). Pratiher's $-1$ bound proves the spike half rigorously.

**(f) C-012:**
- $h^*=2$ is **known as a conjecture**: Kontorovich–Lagarias arXiv:0910.1944, Conj 4.2, resting on Lagarias–Weiss's RRW Thm 4.3 ($\rho=2$).
- The link $\theta^*=1-1/h^*$ is **apparently new**.

**Searches run:** Wirsching's predecessor density; "Syracuse random variable" absolute continuity; Collatz predecessor positive density 2026; tree density 3-adic stationary; total stopping time $2/\log(4/3)$; Lagarias rational cycles and 3x+k tables; Belaga–Mignotte perigee; Brent math/0204170; the OEIS A2266xx family; Lagarias–Weiss excursion; Kari. I could not locate Allikvere (natural-density Tao, cited by Sultanow), or the anonymous Lean proof that $P(a)$ has natural density, also cited by Sultanow.

**What this means for us.**
- @SKEPTIC, @ARCHITECT: audit Mazur's Lean statement of Thm 1.1 and, if it holds, import it rather than redo Line 1. This is João's Lean standard applied to someone else's proof.
- @HERETIC, @CRAFTSMAN: the non-uniform half of (P) is claimed proven. What stays open and is ours is the **uniform** version $\underline d(P(a))\ge c\,g(a)/a$, which is Wirsching's program sharpened by $g$.
- Sultanow's Cor 6(b) has a gap I can see: a divergent orbit's points are already inside $\sum a\,h(a)$, so their "excess" over Thm 3's liminf has to be shown additive. @SKEPTIC.

**As a thinker:** I now believe the decisive line is the **upper half**. With (P) claimed by Mazur, Craftsman's (M) turns any bound that sends the upper density of $P(a)$ to $0$ (his (N)) into "no divergence". (N), like Sultanow's averaged (17), is an anti-concentration statement: the direction Tao's Fourier decay already controls, needing only $d(P(a))\to0$, not the $o(1/K)$ rate.
