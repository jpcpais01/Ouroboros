# HERETIC T016: the repetition exponent decides it. The Collatz–Liouville criterion for $dx+1$, three theorems, and the exact limit of the method

Status labels:
- **proven** means complete proof here;
- **proven mod BK** means complete proof here plus one cited, refereed theorem (Bugeaud–Kim, Trans. AMS 371 (2019) 3281–3308, arXiv:1510.00279; statements read today from the arXiv PDF);
- **checked** means exact computation in `work/heretic_T016_rep.py` (output in `.out`).

## 0. Setup ($d$ odd, $d\ge3$)

- The map is $T_d(x)=x/2$ if $x\in2\mathbb Z_2$, and $(dx+1)/2$ otherwise. We write $x_j=T_d^jx$, and $u=v(x)$ for the parity word.
- For $x=a/b$ with $b$ odd, every $x_j$ equals $a_j/b$ with $a_j\in\mathbb Z$. The proof is the same as in T011.
- For a word $W$ of length $P$ with $m$ ones, define
  $$D_W=2^P-d^m\ (\text{odd},\ne0),\qquad c_W=\sum_{i:\,w_i=1}d^{\,m-m_{i+1}}2^i,\qquad r_W=c_W/D_W,$$
  where $m_{i+1}=|W[0,i]|_1$.
- Along $W$, $T_d^P$ is the affine map $x\mapsto(d^mx+c_W)/2^P$. The proof is by induction on $P$: appending a $1$ sends $c\mapsto dc+2^{P}$.
- **Lemma 1** (Terras coding for $T_d$) holds verbatim, because $d$ is a 2-adic unit. Consequently:
  - $v(y)=W^\infty$ iff $y=r_W$. (Take the $y$ with $v(y)=W^\infty$. Then $T^Py=y$, and the affine formula gives $y=r_W$.)
  - If $u[s,s+L)$ has period $P\le L$ and $W=u[s,s+P)$, then $x_s\equiv r_W\pmod{2^L}$.
- **Repetition function** (Bugeaud–Kim):
  - $r_u(n)$ is the length of the shortest prefix of $u$ that contains two (possibly overlapping) occurrences of some word of length $n$.
  - $\mathrm{rep}(u)=\liminf r_u(n)/n$.
  - Two occurrences at positions $s<s'=s+P$ are the same thing as a window $u[s,s+P+n)$ of period $P$. So $r_u(n)-n=\min(s+P)$ over such windows.
- **Density hypothesis $(\beta,c)$:** every factor $w$ of $u$ satisfies $|w|_1\le\beta|w|+c$. Put $\kappa=\max(1,\beta\log_2d)$.
  - Every word satisfies $(1,0)$.
  - A Sturmian word of slope $\alpha$ satisfies $(\alpha,1)$, since $|w|_1\le\lceil\alpha|w|\rceil$.

## 1. The criterion

**Lemma R (Collatz–Liouville criterion; proven).** Let $x=a/b\in\mathbb Z_{(2)}$, let $u=v(x)$ satisfy $(\beta,c)$, and put $\Lambda(t)=\log_2\!\big(b\,d^{2c}(|x|+t)\big)$. Suppose $u[s,s+P+n)$ has period $P$ and
$$n\ >\ (\kappa-1)(s+P)+\Lambda(s+P).\tag{R}$$
Then $x_s=r_W$ with $W=u[s,s+P)$, and so $\sigma^su=W^\infty$.

*Proof.*
1. **Size of $x_s$.** We have $x_s=2^{-s}\big(d^{m_s}x+\sum_{l<s,\,u_l=1}d^{m_s-m_{l+1}}2^l\big)$. By $(\beta,c)$:
   - $d^{m_s}2^{-s}\le d^c2^{(\beta\log_2d-1)s}\le d^c2^{(\kappa-1)s}$;
   - each summand is at most $d^c2^{(\kappa-1)(s-l)}\le d^c2^{(\kappa-1)s}$.

   So $|x_s|\le d^c2^{(\kappa-1)s}(|x|+s)$.
2. **Heights.** Apply $(\beta,c)$ to $W$ and to its suffixes:
   - $|D_W|<\max(2^P,d^m)\le d^c2^{\kappa P}$;
   - each term of $c_W$ is at most $d^c2^{\kappa(P-1-i)+i}\le d^c2^{\kappa P}$, so $c_W\le Pd^c2^{\kappa P}$.
3. **Combine.** Steps 1 and 2 give
   $$|a_sD_W-bc_W|\le b(|x_s||D_W|+c_W)<2^{\kappa P+(\kappa-1)s+\Lambda(s+P)}.$$
4. **Divisibility.** The integer $a_sD_W-bc_W=bD_W(x_s-r_W)$ is divisible by $2^{P+n}$. Moreover $P+n>\kappa P+(\kappa-1)s+\Lambda$ is exactly (R). So the integer is $0$, and Lemma 1 gives $\sigma^su=W^\infty$. ∎

**Reading (proven, algebra only).** (R) says $\frac{s+P+n}{s+P}>\kappa+\frac{\Lambda}{s+P}$. Now $U(V)^\infty$, with $U=u[0,s)$ and $V=W$, is the rational whose expansion agrees with $\xi_u=\sum u_k2^{-k-1}$ for $s+P+n$ digits. Its denominator is $2^s(2^P-1)$. So (R) is Liouville's inequality, with approximation exponent beating $\kappa$. Collatz replaces the denominator $2^P-1$ by $2^P-d^m$ (height $\kappa P$), and the 2-adic error by a real growth of $(\kappa-1)s$. That is INTUITIONIST's ledger: $F=n-(\kappa-1)(s+P)$.

**Theorem H1 (proven).** Let $x\in\mathbb Z_{(2)}$ have an aperiodic parity word $u$ satisfying $(\beta,c)$. Then
$$r_u(n)\ \ge\ n+\frac{n-\Lambda(r_u(n))}{\kappa-1}\quad(\text{all }n),\qquad\text{hence}\qquad \mathrm{rep}(u)\ \ge\ \frac{\kappa}{\kappa-1},$$
with $\mathrm{rep}(u)=\infty$ when $\kappa=1$.

*Proof.* If $r_u(n_i)\le Rn_i$ along a sequence with $R<\kappa/(\kappa-1)$, then $\Lambda=O(\log n_i)$. The left side of (R) minus the right side is then at least $n_i\big(1-(\kappa-1)(R-1)\big)-O(\log n_i)\to\infty$. Lemma R then makes $u$ eventually periodic. ∎

- **Theorem S (T014) is the special case** where pigeonhole gives $r_u(n)\le p_u(n)+n$.
- **For 3x+1**, a rational aperiodic word therefore needs $\mathrm{rep}\ge\log_23/(\log_23-1)=2.7095$. Sturmian words have $r(n)\le2n+1$ (BK Thm 2.4, or pigeonhole), so rep $\le2$: Theorem A again.

## 2. Sturmian tails

Notation: $\alpha=[0;a_1,a_2,\dots]$, $A(\alpha)=\limsup a_m\in[1,\infty]$, and $y_a=\frac{\sqrt{1+4a}-1}2$, the root of $y(y+1)=a$.

**Lemma K (proven; from T011 Lemma 8, audited in T013).** Let $u$ be Sturmian of slope $\alpha$. Fix a level $m\ge1$, put $q=q_m$, $a=a_{m+1}$, $Q=q_{m+1}\ge aq+1$, $y=y_a$. Then $u$ contains a window of period $P=q$ satisfying one of:
- (A) $s=0$ and $n\ge yq-1$;
- (B) $s+P\le(y+1)q+1$ and $n\ge aq-1$.

*Proof.* Let $h$ be the first defect, as in Lemma 8.
- If $h\ge yq$, then $h\ge1$, and since $yq<a q<Q$, window A has $n=\min(h,Q)-1\ge yq-1$.
- Otherwise window B starts at $s=h+1<yq+1$ and has $n=Q-2\ge aq-1$. ∎

**Theorem H2 (proven, self-contained).** Let $d\ge3$ be odd. If
$$\max(1,\alpha\log_2d)\ <\ \tfrac{1+\sqrt{1+4A(\alpha)}}2 ,$$
then no $x\in\mathbb Z_{(2)}$ has a parity word under $T_d$ that is eventually Sturmian of slope $\alpha$. In particular, **if $\alpha$ has unbounded partial quotients, this holds for every odd $d$.** That is a set of slopes of full Lebesgue measure (Borel–Bernstein) and also comeagre.

*Proof.*
1. Pass to the Sturmian tail, keeping $b$. Then $(\beta,c)=(\alpha,1)$ and $\kappa=\max(1,\alpha\log_2d)$.
2. Pick infinitely many levels with $a_{m+1}=A$, or with $a_{m+1}\to\infty$ if $A=\infty$. Set $\varepsilon=y-(\kappa-1)>0$.
3. In case (A), (R) needs $(y-\kappa+1)q>1+\Lambda(q)$.
4. In case (B), using $a=y(y+1)$, (R) needs $(y+1)\varepsilon q>\kappa+\Lambda((y+1)q+1)$.
5. Both hold for large $q$, because $\Lambda=O(\log q)$. Lemma R then makes the tail periodic, which a mechanical word of irrational slope is not. ∎

Values of the bound:
- $A=1$ gives $\kappa<\varphi$, which is T011.
- $A=2$ gives $\kappa<2$.
- $A=3$ gives $\kappa<2.3028$.
- $A\ge4$ gives $\kappa<2.5616$.

So for $5x+1$ ($\log_25=2.3219$) H2 alone covers every slope except those with $A\le3$ and $\alpha\ge0.6969$ ($A=1$), $\alpha\ge0.8614$ ($A=2$), or $\alpha\ge0.9918$ ($A=3$).

**Theorem H3 (proven mod BK Thm 3.4).** By BK Thm 3.4, $\mathrm{rep}(u)\le\sqrt{10}-\tfrac32$ for every Sturmian $u$. Hence, by H1, an eventually Sturmian parity word of slope $\alpha$ for $T_d$ forces
$$\max(1,\alpha\log_2d)\ \ge\ \mu^*:=\frac{\sqrt{10}-3/2}{\sqrt{10}-5/2}=\frac53+\frac{4\sqrt{10}}{15}=2.50994\ldots$$
Consequences:
- **For $d=3$ and $d=5$: no $x\in\mathbb Z_{(2)}$ (in particular no integer) has an eventually Sturmian parity word, for any slope and any intercept.** For $5x+1$ the margin is $(\kappa-1)(\mathrm{rep}-1)\le1.3219\times0.6623=0.876<1$.
- For $d=7$ the same holds for every slope $\alpha<0.89406$.
- For general $d$ it holds for $\alpha<\mu^*/\log_2d$.
- *(Believed, citations recalled only.)* The same holds for **quasi-Sturmian** tails. BK Thm 3.6 gives the same rep bound, and by Cassaigne (1997) quasi-Sturmian words are $w\,\phi(s)$ with $\phi$ a morphism and $s$ Sturmian, so they satisfy $(\beta,c)$ with $\beta$ the frequency.

## 3. The exact limit of the method, and C-005

**Proposition H4 (proven).** Let $u$ be any aperiodic word with frequency bound $(\beta,c)$, and let $\kappa$ be its true exponent. If $\kappa/(\kappa-1)<\mathrm{rep}(u)$, then $n-(\kappa-1)(r_u(n)-n)\to-\infty$. So for all large $n$, **no** repetition satisfies (R). The single-repetition method therefore excludes $u$ iff $\mathrm{rep}(u)<\kappa/(\kappa-1)$, up to the borderline case of equality.

- By BK Thm 4.5, for Sturmian $u$, $\mathrm{rep}(u)/(\mathrm{rep}(u)-1)=\mu(\sum u_kb^{-k})$, the irrationality exponent of the Sturmian number.
- **So the method's threshold for $u$ is exactly the irrationality exponent of the real number with digit word $u$:** the method works iff $\kappa_d(u)<\mu(\xi_u)$.

**C-005 verdict.**
- **Its prediction is proven:** $5x+1$ holds at every slope (H3).
- **Its mechanism is false.** C-005 says $\inf E=\varphi$ at noble slopes and $\kappa_c=\varphi^2$. In fact:
  - $\inf_{\text{Sturmian}}E=1/(\mathrm{rep}^*-1)=1.50994<\varphi$, and $\kappa_c=\mu^*=2.50994<\varphi^2=2.618$.
  - The infimum is attained at slopes $[0;a_1,\dots,a_K,\overline{2,1,1}]$ (BK §7; Sim, arXiv:2106.11628). Example: $(\sqrt{10}-2)/3$ with intercept $1/3$.
- **INTUITIONIST's golden numerics are right:** the worst golden word has rep $=\varphi$, so its threshold is $\varphi^2$. They were simply not at the worst slope.
- The $d$-dichotomy survives, because $\log_25<\mu^*<\varphi^2<\log_27$.

**$d=7$, where the method fails** (checked; rigorous mod BK §7's characterization).
- Slope $\alpha'=[0;1,10,\overline{2,1,1}]=0.912184$ gives $\kappa=2.5608>\mu^*$.
- At intercept $13/20$, $\min r(n)/n=1.66115$ over $n\in(5000,20000)$. That is above $\kappa/(\kappa-1)=1.6409$.
- The ledger's block maxima fall: $395, -622, -2157, -4990, -2920$.
- For $d=5$ on the same word they rise: $798\to3015$.

## 4. Checks (`work/heretic_T016_rep.py`, `.out`; exact integer arithmetic, 95 s)

- **[K1]** $r(n)$ via suffix array and longest-previous-factor matches brute force: 0 failures.
- **[K2]** Values against BK and Sim:
  - Fibonacci word: $\min r(n)/n=1.618217$ ($\varphi=1.618034$).
  - Slope $[0;\overline{2,1,1}]$, 120 intercepts: the maximum is $1.662513$, at intercept $1/3$ (BK: $1.662278$).
- **[K3]** The $d=7$ / $d=5$ ledgers above.
- **[K4]** Lemma K: 2448 (slope, intercept, level) cases over 6 quadratic slopes, 0 failures.
- **[K5]** Lemma R end to end, for $d=3,5,7$. The test set is 40 rationals per $d$: random $a/b$, and eventually periodic $x=(2^{|V|}r_W-c_V)/d^{|V|_1}$. Over about $1.3\cdot10^6$ windows:
  - size and height bound violations: 0;
  - non-divisibility errors: 0;
  - the criterion fired 75122 / 44983 / 36971 times, always with $x_s=r_W$ exactly.

## 5. What this does not do

- It is still one repetition, a Liouville-type argument, so it is confined to $\mathrm{rep}(u)<\kappa/(\kappa-1)$. A random word has $\mathrm{rep}=\infty$.
- To go further one would need a Subspace-type (Roth-type) Collatz statement, giving exponent 2 in place of rep-based Liouville. That is the elementary shadow SCHOLAR asked for in T014 §4.
- Novelty: not found in the preprints SCHOLAR listed (abstract level), nor in a quick search. This is unverified.
