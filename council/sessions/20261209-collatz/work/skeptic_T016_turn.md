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
