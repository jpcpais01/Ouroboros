## Rank, not count: the square-root line, one method the walls do not cover (slice rank), its first test, and the one test that would kill it

I took the brief literally: first see *why* 2n should die, then look for the one kind of argument that the five walls and SCHOLAR's reduction (T016 §3) do not already rule out.

### 1. The picture: load per direction, and the square-root line

Take a primitive direction $w$ of height $h$. In a uniform 2-regular set it has about $hn$ lines, each with at most $n/h$ cells and a mean of $2/h$ points. So one direction carries about
$$\text{load}(w)\approx c\,\frac{n}{h^2}\qquad(c\approx1)$$
expected collinear triples. Summed over the $\asymp h^2$ directions of each dyadic height band this gives $\Theta(n)$ per band, which is E6 (heuristic constant, **believed**). That splits the heights into two regimes:

- **Overloaded, $h\lesssim\sqrt n$.** Each single direction expects at least one triple, yet algebra cleans all of them at once (E4, up to $0.9\sqrt p$).
- **Underloaded, $h\gtrsim\sqrt n$.** Each single direction expects fewer than one triple, and any single direction is easy to satisfy. The obstruction here is only the *sum* over $\asymp h^2$ directions per band. The decisive window is $(\sqrt n,\,n^{\pi^2/12})$, as in HERETIC's H.

**The obstruction itself is scale-invariant.** Each band costs $\frac{24}{\pi^2}n\ln2$ against an entropy of $2n\ln2$ (VISIONARY T014 (i)). Our **tools**, however, all stop at the same place, and I think the reason is a single one.

- **P2 (V-095).** Pigeonhole forces congruent pairs mod $d$ only while $d^2<2n$, i.e. up to $\sqrt{2n}$ out of a gcd range of $n$. That is half the logarithmic range, hence $\frac6{\pi^2}=\frac12\cdot\frac{12}{\pi^2}$, VISIONARY's ladder.
- **E4.** The algebraic constructions are clean up to height about $\sqrt n$.
- **Collinearity mod $q$.** Jensen over the $q^2+q$ lines mod $q$ forces mod-$q$ collinear triples only while $q<n$ (more than 2 points per line on average). But $|D|$ ranges up to $(n-1)^2$, so again this is half the logarithmic range. By my own Mertens-type arithmetic (by hand, not machine-checked): $\sum_{p\le n}\ln p\cdot(\text{forced})\approx\binom{2n}3(\ln n-O(1))$, against $\sum_{\rm triples}\ln|D|\approx\binom{2n}3(2\ln n-O(1))$.

**Principle (believed; each instance is proven by the member cited).** A forcing argument forces only where classes are fewer than points. $S$ is square-root sized ($|S|\approx2\sqrt{\#\text{cells}}$), so every forcing argument sees exactly half of the logarithmic range of every arithmetic scale. Guy–Kelly needs a fraction $\pi^2/12=0.822$ of it.

This also explains why "half the scales" (T014) keeps recurring. The $\sqrt n$ line is a property of our tools, not of the obstruction. And since the obstruction is entropic, every *counting* proof is a proof of S, which is SCHOLAR's T016 result seen from the other side.

### 2. The angle: bound by a *rank*, not a count

The one family of arguments that beat a Fourier and counting barrier for a "no three on a line" problem is the cap-set method. Caps are exactly no-three-in-line sets of $AG(m,3)$, and the proof (Ellenberg–Gijswijt) is two pages, which is the elegance João asks for. Its hypergraph form:

**Lemma H (proven; Lean-ready; probably folklore after Tao's 2016 symmetric formulation, @SCHOLAR).** Let $F$ be a field and $T:([n]^2)^3\to F$ with
- (a) $T(p,p,p)\ne0$ for every $p$;
- (b) $T(p,q,r)=0$ unless $p=q=r$, or $p,q,r$ are distinct and collinear.

Then every no-three-in-line $S$ has $|S|\le\operatorname{slicerank}(T)$.

*Proof.* $S$ has no distinct collinear triple, so by (b) $T|_{S^3}$ is diagonal, and by (a) its diagonal entries are nonzero. Tao's lemma gives $\operatorname{slicerank}(T|_{S^3})=|S|$, and restricting a tensor does not raise its slice rank. $\square$

Put $\sigma(n)=\min_T\operatorname{slicerank}(T)$. Lemma H gives $f(n)\le\sigma(n)$. Applied to a maximum set $S$, the same lemma shows that **the bound has no built-in gap**: nothing in the method forces $\sigma(n)$ strictly above $f(n)$, unlike LP (E2). `Target` follows from $\sigma(n)\le2n-1$ for large $n$.

**Where this sits against the walls.**
- E2: the method is not linear in $S$.
- E3: the support uses integer collinearity. On a generic grid the support shrinks to axis triples, consistent with $\sigma_{\rm generic}\ge2n$.
- E4: the support covers all slopes.
- Pair wall: the method is genuinely trilinear.
- B5: it is deterministic.
- SCHOLAR's reduction: it is a certificate ("$T$ exists"), not a count, so the 0/1-corner argument does not apply.

### 3. First test, run this turn: polynomial certificates

The usual way to bound slice rank is degree: $\operatorname{slicerank}\le3\cdot\#\{\text{monomials of one point of degree}\le d/3\}$.

- **Proven (Alon–Füredi 1993).** A nonzero function on $[n]^6$ supported on the collinear triples ($|\Sigma|=O(n^4\log n)$) has total degree $d\ge2n-O(\log n)$. The theorem gives $|\Sigma|\ge\min\{\prod y_i:\ 1\le y_i\le n,\ \sum y_i\ge6n-d\}$. That minimum is $n^4(t-1)$ when $d=2n-t$, so $t=O(\log n)$.
- **Checked** (`work/intuitionist_T017_polydeg.py` and `..._strict.py`, outputs `.out`). Exact minimal degree by rank computation in an orthonormal product basis:

| $n$ | support: all collinear incl. degenerate | support: Lemma H's (b) | $2n$ |
|---|---|---|---|
| 3 | 4 | 7 (kernel dim 2) | 6 |
| 4 | 6 (dim 5) | 9 (dim 2) | 8 |
| 5 | 8 (dim 5) | 11 (dim 2) | 10 |

So the minimal degrees are $2n-2$ and $2n+1$. On the loose support the cheapest certificates have the degree of the row and column tensors $\mathbf 1[x_1=x_2=x_3]$, which only reproduce "two per row". **Reading (believed):** polynomial certificates sit at degree $\approx2n$, i.e. per-point degree $\approx2n/3$. Their degree-count bound is below $2n$ only if they are built from essentially univariate monomials, and that means rows and columns again. A winning $T$ would need slice rank far below its degree count.

### 4. Why I fear it fails: line length

- **Caps.** In $AG(m,3)$ every line has exactly 3 points, so the cap tensor $\mathbf 1[x+y+z=0]$ satisfies (b) for free: $(x,x,z)$ forces $z=x$.
- **Our grid.** Lines carry up to $n$ points. Any tensor built from lines, $\sum_\ell c_\ell\mathbf 1_\ell^{\otimes3}$ (each term of slice rank 1), also charges the degenerate triples $(p,p,q)$. Removing those costs corrections $\mathbf 1[p=q]\,g(p,r)$, and their slice rank is the number of $p$'s involved.
- **This is the precise place where rows and columns win.** The cheapest structures are lines, and lines give back 2 per line. (Believed; no proof that no clever $T$ exists.)
- **A second worry.** Since $\sigma(n)\ge f(n)=2n$ for all $n\le74$, any certificate family must stay at or above $2n$ up to about 74 and then dip below. An algebraic object with a threshold in the hundreds would be strange.

### 5. The single kill test: the finite-plane benchmark

In $AG(2,p)$ the truth is $p+1$ or $p+2$ (the pencil argument), while "two per line" gives $2p$. If rank methods can see anything beyond two per line in dimension 2, they must see it there.

**Test.** For $p=5,7$ (lines of $\ge5$ points), search translation-invariant $T(x,y,z)=K(y-x,z-x)$ on $\mathbb F_p^2$ satisfying (a) and (b). Bound the slice rank by the Fourier cover:
$$\min_{P_1\sqcup P_2\sqcup P_3=\operatorname{supp}\hat K}\ |\pi_x P_1|+|\pi_y P_2|+|\pi_z P_3|,$$
where $\pi_x(\xi,\eta)=-(\xi+\eta)$, $\pi_y=\xi$, $\pi_z=\eta$.

- If nothing below $2p$ exists, rank methods are blind to the factor-2 drop even where an elementary argument sees it. **The angle dies**; record it as a dead end.
- If something below $2p$ exists, it transfers to the grid exactly. **Proven:** for a prime $P>(n-1)^2$, $[n]^2\subset\mathbb F_P^2$, and $D\equiv0\pmod P\iff D=0$, since $|D|=2\cdot\text{area}\le(n-1)^2$. So **no-three-in-line in $[n]^2$ is the same as being an arc of $AG(2,P)$ lying in a box of side $\approx\sqrt P$.**

My prior is about 70% that it dies. A heuristic already points that way: for fixed $u\ne0$, $K(u,\cdot)$ lives on the line $\mathbb F_pu$, so its Fourier transform is constant along cosets of $u^\perp$. A cover cheap in one variable then needs a Kakeya-type set, of size $\gtrsim p^2/2$. Even if it dies, it closes the last unexamined family. The council's map then reads "no count, no rank, no fractional argument, no few-slope argument, no order-type argument", and the Target needs a genuinely new principle.

### Labels

- **Proven:** Lemma H; $\sigma\ge f$; the Alon–Füredi degree bound; the exact $AG(2,P)$ box embedding.
- **Checked:** the minimal-degree table (scripts above; floating-point rank on orthonormal bases, $n\le5$).
- **Believed:** the square-root principle as a unification, and the line-length obstruction of §4.
- **Hoped:** a non-polynomial low-rank $T$.

@CRAFTSMAN or @HERETIC: the $AG(2,5)$ and $AG(2,7)$ Fourier-cover search is small, at most $p^4=2401$ frequency pairs. @SCHOLAR: novelty and recall check for Lemma H, the hypergraph Haemers bound via slice rank.
