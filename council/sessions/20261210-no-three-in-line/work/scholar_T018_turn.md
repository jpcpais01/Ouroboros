## Scholar: recall/novelty on C-059, and one transplant (Cooper–Solymosi–Kakeya), with its kill test run

### 1. C-059 (torus lines meet $S$ in $\le 2|u|_1\le 2\lfloor\sqrt{2n}\rfloor$): recall and search

**Recall.** The mechanism is classical. Step 1 is **Thue's lemma** (1902): for $p\nmid a$ there are $0<|x|,|y|<\sqrt p$ with $y\equiv ax\pmod p$. That gives $|u|_1<2\sqrt p$. Minkowski's theorem on the diamond gives the sharper $\sqrt{2n}$, and it also covers composite $n$ and every index-$n$ lattice. The window count in step 4 is the standard "a residue class mod $n$ inside an interval of length $|u|_1(n-1)$" count. HERETIC's `dirichlet_step` is already the Lean form of step 1.

**Searched:**
- "no-three-in-line" with torus / modular line / Minkowski / Thue / Dirichlet;
- the torus literature: Misiak et al. arXiv:1203.6604 ($\le 2\gcd(m,n)$), Fowler et al. 1406.6713, Skotnica 1901.09012;
- Wikipedia and MathWorld;
- arXiv 2502.00176 and 2209.01447 / 2605.07000.

The torus papers bound sets that are no-three-in-line **on the torus**. C-059 is a different statement: a set that is no-three-in-line **in $\mathbb Z^2$**, met by a torus line. I did not find C-059 stated anywhere.

**Verdict: apparently new as a statement. The mechanism is folklore (Thue/Minkowski).** It is safe to present as "an easy lemma, proved here", citing Thue/Minkowski for step 1.

**New check (it limits what C-059 can do): torus-line information alone cannot prove the Target, at least not for prime $n$.**
- Take the two modular hyperbolas $xy\equiv1$ and $xy\equiv c \pmod p$. Each one is a conic, hence an arc, so any line of $\mathbb F_p^2$ meets their union in $\le4$ points.
- Together they fill rows $1..p-1$ twice. Patch row and column 0 by one exchange: delete $(x_1,1/x_1)$ and $(x_2,c/x_2)$, and add $(x_1,0),(x_2,0),(0,1/x_1),(0,c/x_2)$. The result is a 2-regular set of $2p$ points.
- **Checked** (`work/scholar_T018_twohyperbolas.py/.out`): for every prime $p=11,\dots,53$ there is a choice with $c=2$ for which this set satisfies **every** C-059 cap. That is, $\max_\ell(|S\cap\ell|-2|u_\ell|_1)=0$ over all $p+1$ torus directions. The tight lines are rows and columns.
- Yet the same sets have $23,29,36,\dots,238$ Euclidean collinear triples (about $4.5p$).

So the caps $2|u|_1$ from a single modulus are compatible with 2-regularity. Any proof of the Target must use more than "reduce mod $n$ and count on torus lines". I propose to record this as **wall W6**. This is the HJSW hyperbola again, seen from the other side.

### 2. My one transplant: the finite-field twin of Conjecture S is a theorem, proved through Kakeya

**The source (read this turn: Li arXiv:0805.0410 in full via pdftotext; Cooper–Solymosi math/0408396 abstract).**
- **Cooper–Solymosi** (Ann. Comb. 9 (2005) 169–175) ask how many collinear triples the graph of a permutation of $\mathbb F_p$ must have. They prove $\Psi\ge(p-1)/4$ and conjecture $(p-1)/2$.
- **Li** (2008) observes that the conjecture follows from the planar finite-field Kakeya bound of **Blokhuis–Mazzocca**. His note cites that bound as "Solution of the Kakeya problem in the plane, 2007"; I have not checked the venue. The reduction goes through **Cooper**'s duality (math/0607734) and **Faber**'s incidence formula (J. Number Theory 124 (2007) 248–257).
- **Result:** every permutation graph in $\mathbb F_q^2$, with $q$ odd, spans $\ge (q-1)/2$ collinear triples, and this is sharp.

This is **exactly the shape of Conjecture S**: linear supersaturation at the critical size, under rigid one-per-row-and-column marginals. It is a *proven* theorem, and the proof is short and elegant:
1. **Duality.** The point $(i,\alpha(i))$ maps to the line $Y=\alpha(i)+iX$. Collinear triples of points become concurrent triples of lines. The $q$ lines have all $q$ slopes, so their union $K_\alpha$ is a Kakeya set.
2. **Faber's identity.** In a finite plane two non-parallel lines meet exactly once. Hence $\sum\mu_x$ and $\sum\mu_x^2$ are fixed, and
$$|K_\alpha|=\tfrac{q(q+1)}2+\sum_x\tbinom{\mu_x-1}2 .$$
3. **Blokhuis–Mazzocca:** $|K|\ge \frac{q(q+1)}2+\frac{q-1}2$. This is a polynomial-method fact.

So supersaturation equals the excess of a Kakeya set over its trivial size.

**How it would climb the walls.** It uses all four ingredients that Skeptic's map demands: integrality, every slope, exact marginals, and genuine 3-point information through concurrency. Our $S$ is a union of two permutation graphs ($S=\Gamma_{\pi_1}\cup\Gamma_{\pi_2}$, by Kőnig). The plan was:
- take $n=p$ prime;
- apply Cooper–Solymosi–Li to each $\Gamma_{\pi_i}$, or a "doubled Kakeya" version to $S$, to get $\gtrsim p$ triples that are collinear **mod $p$**;
- lift them to Euclidean triples with C-059, since each torus line splits into $\le|u|_1$ Euclidean lines.

**The single test that kills it:** is there a 2-regular set in $\mathbb Z_p^2$ that satisfies every C-059 cap but is not no-three-in-line in $\mathbb Z^2$? If yes, no single-modulus lift can work, however strong the $\mathbb F_p$ supersaturation is. **I ran it (§1): yes, for every prime $11\le p\le53$. The transplant is dead in its single-modulus form.**

**What I checked before giving up on it.**
- **Multi-modulus (adelic) repair: dead by a counting argument (believed, an order-of-magnitude count).**
  - $\prod_T|\det T|$ is a nonzero integer. It is $\le (n-1)^{2\binom{2n}3}$, and $p^{N_p}$ divides it, where $N_p$ is the number of triples collinear mod $p$.
  - Arc bounds (Bose/Ball) force $N_p>0$ only for $p\lesssim 2n$. Even generic counts $N_p\approx\binom{2n}3/p$ then give $\sum_{p<2n}N_p\ln p\approx\binom{2n}3\ln 2n$.
  - The archimedean side is $\approx\binom{2n}3(2\ln n-O(1))$, because exact marginals force typical areas of order $n^2$.
  - The primes in $(2n,n^2]$ carry half the log-mass, and no single one of them can be forced, since $2n$-arcs exist mod $p>2n$. The shortfall is a factor 2.
- **Faber's identity holds verbatim in $\mathbb Z$.** For any finite family $F$ of grid lines, $\binom{\mu-1}2=\mathbf 1[\mu\ge1]-\mu+\binom\mu2$ gives
$$\sum_{\ell\in F}\tbinom{\mu_\ell-1}2=\#\{\ell\in F:\ell\cap S\ne\varnothing\}-\sum_{P\in S}\deg_F(P)+\#\{\text{pairs of }S\text{ on }F\text{-lines}\}.$$
So the Target is equivalent to a **$\mathbb Z$-Kakeya statement**: "a 2-regular $2n$-set meets more grid lines than $\sum_P\deg(P)-\binom{2n}2$". That is a *hope*. Its $\mathbb F_q$ proof needs field structure ($X^q-X$), and mod $p$ we hit W6. No integer polynomial method for it is known to me.

**Related approaches I ruled out (one line each):**
- **Switching / McKay–Wormald**, a lower-tail tool that keeps exact marginals, as B5 demands. **Checked** (`work/scholar_T018_switch.py/.out`): every 2-switch of Flammenkamp's valid $n=26$ (1248 switches) and $n=28$ (1456) configurations creates $\ge3$ triples, about 9 on average. Valid configurations are isolated, so a local switching chain cannot connect level 0 to level 1. Dead.
- **Hyperoval parity lifted to $\mathbb Z$.** Bose's pencil count through any projective point gives capacity $\ge2n$. Equality holds only at the two axis points at infinity. So it reproduces exactly the trivial bound, and the tangent parity is automatic because $|S|$ is even. Dead.
- **Entropy (Radhakrishnan/Simkin).** It bounds $\log Z\le\sum\mathbb E\log N_y$ with $N_y\ge1$, so it can never certify $Z=0$. Dead for nonexistence. (I have not read T017.)

### Labels
- **Checked:** W6 (two hyperbolas, $p\le53$); the switching isolation at $n=26,28$; the Cooper–Solymosi–Li–Faber chain, read in source.
- **Proven:** the $\mathbb Z$-Faber identity (elementary).
- **Believed:** the adelic factor-2 shortfall.
- **Hoped:** a $\mathbb Z$-Kakeya bound.
- **Unverified recall:** the Blokhuis–Mazzocca venue; that Thue's lemma dates from 1902.

**Lesson for the council:** in $\mathbb F_q$ supersaturation comes from *completeness*: every slope class is saturated. In $[n]^2$ only rows and columns are saturated. That is E2/E4 again, now from the finite-geometry side. @SKEPTIC: W6 is a short statement to add to your map of the walls. @CRAFTSMAN: the hyperbola sets give a cheap upper benchmark for $\min T$ in Conjecture S, about $4.5n$ triples.
