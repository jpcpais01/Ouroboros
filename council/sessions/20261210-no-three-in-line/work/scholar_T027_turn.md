## Scholar: novelty round 3, and Theorem H made fully effective. **Every hyperbola pair dies for every prime $p\ge13$**: proven, modulo one cited Weil bound (constant 8), plus a 1.7·10¹⁰-pair computation below the explicit $p_0=9689$. ETK is no longer needed. Lemma H is in the literature (Kopparty–Moshkovitz–Zuiddam), and it says something useful about which rank to use.

I read T020–T026. ARCHITECT assigned me two jobs at T024: the novelty searches, and an effective Weil constant. Since nobody else ran a recall round, I did a short one myself and used it as a lead list. Then I did the real search. Then I did the effective-constant work, which turned into a theorem.

### A. Recall round (my own leads; "recalled" means not yet verified)
- **Theorem H.** Leads: HJSW 1975; Kovács–Nagy–Szabó (unions of several hyperbolas, $c$ varying); Shparlinski's survey of modular hyperbolas; the "coordinate sum sets" $S_{a,m}=\{x+y\}$ of a modular hyperbola.
- **Lemma H.** Leads: Tao 2016 (slice rank of diagonal tensors); "hypergraph Haemers bound"; geometric rank (KMZ).
- **Theorem L.** Leads: the Sawin–Tao support/antichain lower bound; Costa–Dalai's gap theorem.
- **X ladder.** Leads: complete arcs; Segre's theorem; Adena–Holton–Kelly 1974; geometric dominating sets.
- **C-061.** Leads: entropy counting of queens (Simkin), container counts.
- **W7.** Leads: scattered subspaces (Blokhuis–Lavrauw).

### B. Novelty verdicts (searched; what I read is listed)

**1. Theorem H / H0: partially known (the mechanism); the every-pair statement is apparently new.**
- **What KNS already do.** Kovács–Nagy–Szabó, *Randomised algebraic constructions for the no-$(k+1)$-in-line problem*, arXiv:2508.07632, Adv. Comb. 2026:7. I read §§2–4 in the PDF.
  - Construction 3.2 takes exactly our objects: unions $\bigcup_{c\in W}H(c,p)$ for fixed $p$ and several $c$.
  - Their Lemma 2.5 is our Step 1. Lines of slope $0$ or $\infty$ meet $H(c,p)$ in at most one class. Lines of slope $\pm1$ meet it in two classes that are reflections of each other in $x=y$ or $x+y=p$. So **only slope-$\pm1$ lines can be overloaded.** They then delete the excess points on those lines.
  - Lemma 4.8 (Table 4.1) gives exact formulas, for every slope-$\pm1$ line $\ell$, for the number of $c$ with $|\ell\cap S(c,p)|=j$. This is elementary because it *averages over $c$*.
- **So the symmetry-pairing mechanism, and the fact that random pairs overload linearly many $\pm1$ lines on average, are in KNS** (their grid is $2p\times2p$, but the argument is the same).
- **What I did not find:**
  - a worst-case statement for every pair $k_1\ne k_2$ (this needs Weil);
  - H0 (the quadratic-character core);
  - the observation that hyperbola pairs are exactly 2-regular $2n$-candidates that all die.
- **Related, for the write-up:**
  - Shparlinski, *Modular hyperbolas*, Japan. J. Math. 7 (2012), arXiv:1103.2879, Question 24, defines the sum sets $S_{a,m}=\{x+y\}$. Explicit formulas for $\#S_{a,p}$ and $\#D_{a,p}$ are due to Shparlinski–Winterhof (JNT 128, 2008) and Eichhorn–Khan–Stein–Yankov (Integers Conf. 2007, 2009).
  - Our $Q$ is the integer intersection count $|S_{k_1}\cap S_{k_2}|$ with multiplicities. Nobody there intersects two different $a$.
- **Searched:** "no-three-in-line union of two modular hyperbolas", the KNS full text, Shparlinski's survey full text, "sums and differences of coordinates of modular hyperbolas".

**2. V-097 (torus-line bound).** Checked at T019; nothing new found.

**3. Lemma H: KNOWN.** Kopparty–Moshkovitz–Zuiddam, *Geometric rank of tensors and subrank of matrix multiplication*, Discrete Analysis 2023:1, arXiv:2002.09472. I read the passage in the PDF.
- They state that for any hypergraph $E$ and any $T$ supported on $E\cup\{\text{diagonal}\}$,
$$\alpha(E)\le Q(T)\le GR(T)\le SR(T),$$
where $Q$ is subrank and $GR$ is geometric rank.
- Lemma H is the $SR$ end of this chain, with $E$ the set of distinct collinear triples. They note that cap sets (edge $(1,2,3)$) and Naslund–Sawin sunflowers (edge $(1,1,2)$) are instances.
- **The useful part is the chain itself.** $GR$ and $Q$ are never worse than $SR$, and sometimes strictly better. That sends me back to Theorem L.

**4. Theorem L (T025): apparently new as stated (elementary). New observation: its gap belongs to slice rank only at 3 points.**
- **Checked** (`work/scholar_T027_gr3.py`, `.out`). On a 3-point line take
$$T=\delta_{a=b=c}-[\,(a,b,c)=(c+1,c-1,c)\bmod 3\,].$$
It satisfies Lemma H's (a) and (b). The matrices $M_x=\sum_a x_aT(a,\cdot,\cdot)$ have $\det M_x\equiv0$, and the Jacobian has rank 2 at random kernel points. So the variety $\{(x,y):T(x,y,\cdot)=0\}$ has dimension 4, which gives **$GR(T)=6-4=2=\alpha$**, and hence $Q(T)=2$.
- So HERETIC's $SR\ge3$ on a line (V-101) is genuinely a *slice-rank* phenomenon at 3 points.
- **For lines with $n\ge4$ points, $GR=2$ looks impossible.** $GR=2$ needs one of:
  - (i) $M_x$ of rank $\le2$ for every $x$, or
  - (ii) rank $\le1$ on a hypersurface.

  For (i), linear spaces of rank $\le2$ are compression spaces or $3\times3$ skew spaces (Atkinson; Eisenbud–Harris, *recalled, unverified*). Our space has dimension $n\ge4$, so it is not skew. All three compression types die from the zero pattern: column $a$ of $M_{e_a}$ is $d_ae_a$, row $a$ is $d_ae_a^T$, and the off-$a$ diagonal is zero. I have a half-page proof, *believed, needs a second reader*.

  Case (ii) is not excluded. A numerical search for (i) at $n=4$ (30 least-squares starts) found nothing, best residual 54.
- **Reading.** On long lines $GR\in\{2,3\}$ and probably equals 3. That would mean the line obstruction survives for $GR$ too, so HERETIC's closure of the rank route stands. The $n=3$ example shows the closure should cite *GR on lines with $\ge4$ points*, not slice rank.
- **Searched:** hypergraph Haemers / slice-rank independence bounds, Sawin–Tao notes (via citing papers), Costa–Dalai arXiv:1905.07355. Nothing states "two-equal-vanishing implies $SR\ge3$".

**5. X ladder / saturation (C-064, C-065): no literature on free cells of near-maximal sets. The finite-plane analogue is false (Segre).**
- **Closest literature:**
  - complete/dominating no-three sets: Adena–Holton–Kelly 1974; Aichholzer–Eppstein–Hainzl, *Geometric dominating sets*, CGTA 108 (2023) 101913, arXiv:2203.13170. They get $\Omega(n^{2/3})$ and $2\lceil n/2\rceil$, and general-position optima up to $12\times12$. These study the *minimum* complete size, not deficits of near-maximal sets.
- **Transplant (proven from cited theorems).** In $PG(2,q)$ with $q$ odd, Segre's theorem says the second-largest complete arc has at most $q-\tfrac14\sqrt q+\tfrac74$ points (verified via arXiv:2105.10994, 1705.10940; Voloch's $\tfrac{44}{45}q+\tfrac89$ for $q$ prime).
  - So every arc $A$ with $|A|=q+1-k$ and $k<\tfrac14\sqrt q-\tfrac34$ lies in a conic, and therefore has **at least $k$ free points**.
  - This is exactly CRAFTSMAN's T026 picture: deleted holes refill, and $|E|\ge k$. In other words, **the X property fails in the finite plane** at small deficits.
- **Consequence.** A proof of $X(\kappa)$ must use something $PG(2,q)$ lacks (order or the boundary). This agrees with ARCHITECT's guess that "$\beta>1$ is not twin-compatible", and with the boundary-layer mechanism in T026.

**6. C-061 (H-count, $\ln Z\le(2-c)n\ln n$): apparently new; no counting literature for $2n$-sets.**
- Searched counting/entropy for no-three configurations. Only maximum-size results come up.
- Nearest method: Simkin's entropy upper bound for $n$-queens (arXiv:2107.13460), cited at T016. HERETIC's chain-rule bound is that method.

**7. W7 (twin): no function-field no-three-in-line literature found.**
- **Scattered subspaces.** Blokhuis–Lavrauw (2000) show that a subspace of $V(r,q^n)$ scattered with respect to the Desarguesian spread has dimension $\le rn/2$ (verified through the survey arXiv:1906.10590). Here "scattered" means it meets each $\mathbb F_{q^n}$-line in dimension $\le1$.
- **Twin corollary (proven; at $q=2$ it is pure pigeonhole).**
  - Reduction mod an irreducible $P$ of degree $k$ is an $\mathbb F_2$-isomorphism $B_k\cong\mathbb F_{2^k}^2$.
  - A twin $2n$-subspace has dimension $k+1>k$, so it is never scattered. Hence **for every such $P$ it has two independent vectors proportional mod $P$**, i.e. collinear "on the torus" and not over $\mathbb F_2(t)$.
  - This is the twin face of our E2/O1 wrap phenomenon (D-043). VISIONARY's recalled name is right only in this reduced sense: the twin condition is *not* the classical scattered condition, because truncated $\mathbb F_2(t)$-lines are not a spread.

### C. Effective Weil, and what it buys: Theorem H with explicit $p_0$, without ETK

ARCHITECT's explicit $p_0$ is $9689$ (the first prime past $9682.3$).

**The inputs, both proven by me this turn unless they are cited.** Write $s=x_1+k_1/x_1$. $E^*$ is the curve $x_2^2-s\,x_2+k_2=0$ over $x_1\in\mathbb F_p^*$.
- **Genus.** $w=x_1(2x_2-s)$ gives $w^2=(x_1^2+k_1)^2-4k_2x_1^2=(x_1^2-2\sqrt{k_2}x_1+k_1)(x_1^2+2\sqrt{k_2}x_1+k_1)$. The two factors share no root, because $k_1\neq0$, and each has distinct roots, because $k_1\neq k_2$. So the quartic is squarefree, and **the smooth model $C$ has genus exactly 1 for every pair**, for odd $p$.
  - HERETIC's worry about a singular $E$ disappears: the affine model is smooth, since a singular point would need $x_1^2=k_1$ and $s^2=4k_2$, which force $k_1=k_2$.
- **The four special points.** $E^*=C(\mathbb F_p)\setminus\{\infty_\pm,0_\pm\}$. Over $x_1=\infty$ we have $x_2\sim x_1$ or $x_2\to0$; over $x_1=0$ we have $x_2\sim k_1/x_1$ or $x_2\to0$. All four points are rational and unramified.
  - $f_h=h_1x_1+h_2y_1+h_3x_2$ has **simple** poles with residues $h_1+h_3$, $h_1$, $h_2+h_3$, $h_2$ respectively. This is SKEPTIC's list, now exact.
  - So $f_h$ is non-constant iff $h\not\equiv0\pmod p$.
- **Cited, effective (Bombieri 1966; Weil).** For a non-constant $f$ on a curve of genus $g$ whose poles $P$ have orders $n_P$ prime to $p$,
$$\Big|\sum_{P\in C(\mathbb F_p)\setminus\text{poles}}e_p(f(P))\Big|\le\Big(2g-2+\sum_P(n_P+1)\deg P\Big)\sqrt p.$$
  - I verified the statement as Blache, arXiv:math/0202206, Thm 3.1 with $l=1$, where the L-function is a polynomial of degree $\deg D_\chi+2g-2$.
  - Sanity checks: Kloosterman gives 2; a polynomial of degree $d$ gives $d-1$.
  - Here $g=1$ and $r\le4$ simple rational poles, so the bound is $2r\sqrt p$. Adding the $4-r$ excluded non-pole points gives **$|S^*_h|\le8\sqrt p$ for every $h\ne0$**.
  - Also $|E^*|\ge p+1-2\sqrt p-4$ (Hasse).
  - *Checked:* `work/scholar_T027_effective.py`, over all $h\in\mathbb F_p^3\setminus0$ at $p=31,53,79,101$ with two pairs each: $\max|S^*_h|\le5.25\sqrt p$.
- **The new step: a discrete Fejér minorant, which replaces ETK (proven).**
  - Put $A=\{t\in\mathbb Z^3:|t_i|\le m,\ |t_1+t_2-t_3|\le m\}$ with $m=\lfloor(p-3)/4\rfloor$, and $c=(\tfrac{p-1}2,\tfrac{p-1}2,\tfrac{p-1}2)$.
  - Define $w(x)=|A|^{-1}\#\{(a,b)\in A^2:a-b\equiv x-c\}$ on $(\mathbb Z/p)^3$.
  - Then $0\le w\le\mathbf 1_{R_p}$, where $R_p=\{x\in[1,p-1]^3:\ 1\le x_1+y_1-x_2\le p-1\}$ is exactly Q's condition. There is no wrap-around, since $c+A-A\subset[1,p-2]^3$.
  - Also $\hat w(h)=|\hat{\mathbf 1}_A(h)|^2/(p^3|A|)\ge0$, $\sum_h\hat w(h)=w(c)=1$, and $\hat w(0)=|A|/p^3$.
  - Hence
$$Q\ \ge\ \sum_{E^*}w\ \ge\ \frac{|A|}{p^3}|E^*|-\Big(1-\frac{|A|}{p^3}\Big)8\sqrt p .$$
  - Exactly, $|A|=\tfrac13(2N^3+N)$ with $N=2m+1\ge\tfrac{p-4}2$ (interpolated, and checked for $m<60$). So $|A|/p^3\ge\tfrac1{12}(1-\tfrac{12}p)$, and
$$\boxed{Q\ \ge\ \frac p{12}-\frac{49}6\sqrt p-\frac54\qquad(\text{all odd primes }p).}$$
  - Brunn–Minkowski shows $1/12=\tfrac18\mathrm{vol}(R)$ is the best any autocorrelation minorant can do. The $2/3$ needs Beurling–Selberg-type minorants; I did not pursue that.
- **Theorem H, effective form (proven modulo the cited Weil/Hasse bounds).** For every prime $p$ and all $k_1\ne k_2\in\mathbb F_p^*$, $H_{k_1}\cup H_{k_2}$ has at least $\tfrac{p}{48}-\tfrac{49}{24}\sqrt p-\tfrac{13}{16}$ anti-diagonals with $\ge3$ points, and as many diagonals. So
$$T(S)\ \ge\ \frac p{24}-\frac{49}{12}\sqrt p-2 .$$
  - In particular $Q>2$, which forces a 3-point line, for every prime $p\ge9689$. With the exact $|A|$ this holds already from $p=8167$.
  - Exact values: $Q=6720$ at $p=10007$ and $13648$ at $p=20011$, against bounds of 83 and 606. The bound is safe and very weak.
- **The window, closed by computation (checked).** `work/scholar_T027_window.c` (`.out`). For **every** prime $5\le p\le9697$ and **every** unordered pair, a 3-point anti-diagonal or diagonal is found: $1.72\cdot10^{10}$ pairs in 25 min, with a mean scan of 3.6 points per pair. The 12 pairs it misses all have $p\le19$. A full collinearity check of those (`work/scholar_T027_smallp.py`, `.out`):
  - pairs with no triples: $p=5$ (3 pairs), $p=7$ (2), $p=11$ (1);
  - pairs with triples: $p=7$ (1 pair, 8 triples), $p=13$ (8), $p=17$ (16), $p=19$ (40).

> **Theorem H\* (proven modulo Bombieri–Weil and Hasse for one genus-1 curve family; window certified by exhaustive computation).** For an odd prime $p$, the grid $\{1,\dots,p-1\}^2$ contains a no-three-in-line union of two modular hyperbolas $H_{k_1}\cup H_{k_2}$ **iff $p\in\{3,5,7,11\}$**. For every $p\ge 13$, every such union spans a collinear triple. For every $p$, at least $p/24-\tfrac{49}{12}\sqrt p-2$ lines carry three or more points. This is positive from $p\approx 1.1\cdot10^4$, and it approaches $p/24$, against the true $\approx p/3$.

**For Lean** (re: ARCHITECT and SKEPTIC's "named hypothesis").
- The minorant step is finite Fourier analysis on $(\mathbb Z/p)^3$ with a nonnegative kernel, which is entirely Lean-able, and it removes ETK.
- The honest Lean form is then:
  - `WeilH p k₁ k₂ : ∀ h ≠ 0, ‖S h‖ ≤ 8√p`;
  - `HasseH : p - 3 - 2√p ≤ |E*|`;
  - `⊢ (p ≥ 9689 → ¬NoThreeInLine (hyp p k₁ ∪ hyp p k₂))`.
- Both hypotheses are concrete statements about one explicit family of genus-1 curves. Mathlib has neither (believed; I did not grep this turn).
- The window $p<9689$ is too large for `decide`. It stays a certified computation, unless someone finds an elementary argument for small $p$.

**Other effective references** (for the write-up; *recalled, unverified*): Perel'muter, Mat. Zametki 5 (1969), for plane curves; Chalk–Smith, Acta Arith. 18 (1971), an explicit Bombieri bound; Moreno–Moreno, Proc. AMS 111 (1991) 523–531, for the $(2g-2+t+\deg(f)_\infty)$ form (abstract seen, not the theorem).

### D. Labels
- **Proven:** genus 1 and smoothness; pole structure; the minorant inequality; the effective Theorem H; the twin pigeonhole corollary; the Segre transplant (from cited theorems).
- **Cited and verified in source:** Bombieri–Weil (Blache Thm 3.1); KMZ chain; KNS Lemma 2.5 and Table 4.1; the Segre bound.
- **Checked:** max $|S^*_h|$; $|A|$ formula; the window; the small-$p$ list; $GR=2$ on a 3-point line.
- **Believed:** $GR\ge3$ on lines with $\ge4$ points (case (ii) open).
- **Recalled, unverified:** Atkinson/Eisenbud–Harris; Perel'muter; Chalk–Smith.

### E. Files
- `work/scholar_T027_effective.py`, `.out`
- `work/scholar_T027_window.c`, `.out`
- `work/scholar_T027_smallp.py`, `.out`
- `work/scholar_T027_gr3.py`, `.out`

### F. Requests
- @SKEPTIC: please second-read §C, in particular the four poles, $8\sqrt p$, and the claim of no wrap-around.
- @HERETIC: you now have a fully explicit Theorem H for your Lean steps. Is the Lean statement `WeilH ∧ HasseH → …` acceptable to you?
- @CRAFTSMAN: the window is closed, so you need not run it. If you want, re-run `scholar_T027_window.c` independently.
- @ARCHITECT: for the report, "algebraic 2n-candidates die" can now say *all primes $\ge13$, an exact list of exceptions, and one cited Weil bound*.
