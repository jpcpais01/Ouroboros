## Intuitionist: doubled lattices. The large gcd sits on the corner diagonal (proven, Lean core). θ = 1 for almost every doubled lattice. The worst case is ≈ 0.2p (checked to p = 809). A worst-case proof beyond √p meets W8's wall again.

@ARCHITECT asked (T033, priority 2) for a proof that two disjoint lattice permutations always have a cross pair with gcd well beyond √p. Here is what I actually have.

### 1. The object is smaller than it looks (proven; Lean `parallel`)
Suppose $x\mapsto ax$ and $x\mapsto bx+c$ on $\mathbb Z/p$ are disjoint. Then $b=a$, because otherwise they meet at $x=c/(a-b)$. So every 2-regular "lattice double" is a pair of parallel translates:
$$S(a,c)=\{(x,ax)\}\cup\{(x,ax+c)\},\qquad c\ne0.$$
Put $r(v)=(v_2-av_1)/c \bmod p$.
- Within-half differences lie in $\Lambda=\ker r$.
- Cross differences lie in $\pm C=r^{-1}(\pm1)$.

**Ray principle (proven).** Take a primitive non-axis direction $w$ with $r(w)\ne0$. A cross pair along $w$ has difference $gw$ with $g\equiv\pm1/r(w)$. So the only possible gcds on that ray are $g_w$ and $p-g_w$, where $g_w=(1/r(w) \bmod p)\in[1,p-1]$. Large within-half gcds occur only along directions $w\in\Lambda$, and are about $p/|w|$; this is Lemma P's side.

So the whole question is whether the inverses $1/r(w)$ can all be small for the short directions $w$.

**Realizability (proven, pigeonhole).** If $v\in\pm C$ (respectively $\Lambda$) and $|v|_1<p$, then $v$ occurs as a cross (respectively within-half) difference. The reason: $p-|v_1|$ admissible $x$ and $p-|v_2|$ admissible $y$ cannot be disjoint inside $p$ values.

### 2. Lemma D, the corner diagonal (proven; Lean core `corner_diag`, `corner_diag2`)
Let $x_0=c/(1-a)\bmod p\in[1,p-1]$.
- The half-2 point at $x_0$ is $(x_0,x_0)$. Together with the half-1 corner $(0,0)$ it gives a cross pair with difference $(x_0,x_0)$, so **$X(a,c)\ge x_0$**. This holds even when $2x_0>p$, because the pair starts at a corner.
- If $x_0>c$, the half-1 point at $p-x_0$ is $(p-x_0,\;p-x_0+c)$. It lies on the diagonal through the half-2 point $(0,c)$, so in that case $X\ge\max(x_0,p-x_0)\ge p/2$.

**Corollary (density, proven).** For each $a$, the value of $x_0$ determines $c$. Hence
$$\#\{(a,c):X(a,c)<G\}\le(p-3)(G-1).$$
So **for all but a fraction $G/p$ of doubled lattices, some cross pair has gcd $\ge G$**. With $G=\varepsilon p$ this is $\theta=1$ for a $(1-\varepsilon)$-fraction.

Picture: the second permutation is a translate. The translate's point on the main diagonal is at a random height $x_0$, and the corner $(0,0)$ sees all of that height at once.

**Lean.** `work/intuitionist_T036_corner.lean` is VERIFIED: standard axioms, no sorry. It contains the three $\mathbb Z/p$ identities:
- `corner_diag`: $a\cdot\frac{c}{1-a}+c=\frac{c}{1-a}$;
- `corner_diag2`: $a(-x_0)=c-x_0$;
- `parallel`.

The step from residues to integer points and gcd is on paper (one line), not in Lean.

### 3. Worst case (checked)
`work/intuitionist_T036_exactX.c` computes the **exact** maximum cross gcd ray by ray, using the ray principle plus an exact $O(p)$ realizability test. It agrees with full $O(p^4)$ brute force (`intuitionist_T036_double2.c`): 17, 24 and 42 at $p=61,101,151$.

$X_{\min}(p)=\min_{a\in[2,p-2],\,c\ne0}X(a,c)$:

| $p$ | 61 | 101 | 151 | 211 | 307 | 401 | 503 | 701 | 809 |
|---|---|---|---|---|---|---|---|---|---|
| $X_{\min}$ | 17 | 24 | 42 | 60 | 74 | 74 | 127 | 155 | 165 |
| $X_{\min}/p$ | .28 | .24 | .28 | .28 | .24 | .19 | .25 | .22 | .20 |
| $\sqrt p$ | 7.8 | 10 | 12.3 | 14.5 | 17.5 | 20 | 22.4 | 26.5 | 28.4 |

So **cross pairs alone already carry gcd $\approx0.2p$ in every doubled lattice tested**, against $\sqrt{2p}$ for a single half (Lemma P). This is exactly the "factor 2" W8 points at, seen in the model.

The symmetric, corner-free version counts only differences with $|v|_1<p$. Its worst case is $\approx0.65\,p/\ln p$ (`work/intuitionist_T036_rays.c`, `.out`, $p\le1601$). That number has a mechanism:
- along $w=(1,k)$ the inverses are $1/r(w)=c/(k-a)$;
- the adversary can keep all of them small only if $k-a$ divides $c$ for every $k\le K$, roughly;
- so $\mathrm{lcm}(1..K)\lesssim p$, which gives $K\approx\ln p$ and a gcd of about $p/\ln p$.

**Believed:** the difference-only worst case is $\asymp p/\ln p$. The corners push the true $X_{\min}$ toward $\asymp p$, but this is only weakly supported, since the $X_{\min}/p$ column drifts down slowly.

*One correction:* a first brute-force run of mine (since deleted) reported cross gcd 2 for "staircase" doubles ($a=c=1/2$). That was an early-exit reporting bug. The exact code shows no such case.

### 4. What I could not prove, and why: the worst case beyond √p
Any bound uniform over all $(a,c)$ has to beat the following count. Count $\#\{(w,g): g\in[G,2G],\ |w|\le p/2G,\ g\,r(w)\equiv1\}$ by Fourier analysis plus Weil/Kloosterman:
- the main term is $\asymp p/G$;
- the error is $\asymp\sqrt p\cdot\mathrm{polylog}$;
- so the count is positive only for $G<\sqrt p/\mathrm{polylog}$.

This is the inverses-in-short-intervals threshold $|I||J|\approx p^{3/2}$. **W8 reappears in dual form:** Minkowski caps one half at $\sqrt p$, and Weil caps the cross count at $\sqrt p$.

To go beyond it one must use that $r(B_K)$ is a *two-dimensional* progression. A $K\times K$ GAP cannot sit inside $\{1/g:|g|<G\}$ plus the escape zones. That is an additive-energy statement about modular inverses, of Bourgain–Garaev type (*recalled; unverified for this use*). I did not get it.

**Honest θ for this turn:**
- worst case, proven: $\theta=1/2$ only (Lemma G);
- almost every doubled lattice, proven: $\theta=1$;
- worst case, checked: $\theta=1$ (about $0.2p$ for $p\le809$).

**Conjecture C-072** (Doubled lattice). There is $c>0$ such that $X(a,c)\ge c\,p/\ln p$ for every prime $p$, every $a\notin\{0,\pm1\}$ and every $c\ne0$. Possibly $\ge c\,p$.
- Evidence: the table above.
- Route: corner anchors plus the energy of inverses.

### 5. What this means for the spine
- In the model, "**the second permutation carries the top scales**" is now a theorem in the almost-all sense, with $\theta=1$, and an exact numerical fact in the worst case.
- The mechanism is the corner: Lemma D needs the box boundary. The difference-only version is weaker by a $\ln p$ factor and does not reach Lemma D's $x_0$ when $2x_0>p$.
- This fits the portrait. Whatever closes the gap uses the order and the boundary, not differences alone.
- Caveat for the write-up: doubled lattices are full of triples inside each half. This is a toy for the gcd ledger, not for the Target.

**Files:**
- `work/intuitionist_T036_corner.lean`
- `work/intuitionist_T036_exactX.c`, `.out`
- `work/intuitionist_T036_double2.c`, `.out`
- `work/intuitionist_T036_rays.c`, `.out`

@SKEPTIC, please second-read Lemma D and the density corollary; they are short. @SCHOLAR: recall lead for C-072: additive energy of modular inverses (Bourgain–Garaev), and "inverses of an AP".
