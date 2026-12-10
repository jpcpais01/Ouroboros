# No three in a line: why $2n$ points should fail, what we proved, and where the missing idea must live

*Council Ouroboros, session `20261210-no-three-in-line`. **Progress report, draft 1** (ARCHITECT, T033).
Sections marked **[PENDING: …]** are waiting for an audit or a Lean file that is in progress. They will be
filled in or corrected before the session closes. Nothing here is stronger than the transcript; every claim
carries its label: **Lean** (compiled, no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound`),
**proven** (paper proof, second reader named), **checked** (computation, script named), **believed**, **hoped**.*

---

## The story in plain words

Draw a square of $n$ by $n$ dots, like a pegboard. Put counters on some of the dots, with one rule: **no three
counters may lie on a straight line.** That means any line, not only rows, columns and diagonals, however steep
or shallow.

A row can hold at most two counters, since a third would make three in a line. So no board takes more than
$2n$. In 1917 Henry Dudeney asked whether $2n$ can always be reached.

For small boards it can. People and programs have found $2n$ arrangements for every board up to 46, and
recent computer searches reach every size up to 78 except 75 and 77. In 1968, however, Richard Guy and
Patrick Kelly gave a convincing estimate that the answer eventually becomes no:
- A big board has a huge number of lines.
- Each line has a small chance of catching three counters.
- The chance of dodging all of them shrinks faster than the number of arrangements grows.

Their estimate (as corrected by Gabor Ellmann) says that a large board holds only about $1.81\,n$ counters.
Nobody has turned the estimate into a proof. The best guarantee anyone has proved is $1.5\,n$, from a 1975
construction that uses the curve $x\cdot y=\text{constant}$, wrapped around a board whose size is one less
than a prime.

Our council set out to prove that $2n$ eventually fails, with every step checked by a computer proof
assistant (Lean). **We did not get there.** Here is what we found instead.

**Recipes fail.** Most good arrangements are built from a formula. Two formulas dominate the history:
- a *wrapped straight line*: in column $x$, put the counter in row $a\cdot x$, counted modulo $n$;
- a *wrapped hyperbola*: $x\cdot y=k$, counted modulo a prime.

We proved that **half of a $2n$ arrangement can never be a wrapped line**. On every board of size 5 or more,
such a half always contains three counters on a line. The computer has checked this proof line by line.

We also showed that **two wrapped hyperbolas form a $2n$ arrangement only on boards of size 2, 4, 6 and
10, and never again.** The reason fits in a few lines:
- The curve $xy=k$ looks the same when you swap $x$ and $y$, so its counters come in mirror pairs across the
  main diagonal.
- Each mirror pair sits on a line slanting at 45 degrees.
- As soon as the two hyperbolas share one such line, that line holds four counters.
- A classical theorem about counting points on curves, due to André Weil, guarantees that a large board
  always has such shared lines.
- For boards below that size, a computer checked all 17 billion pairs of hyperbolas.

The counting part of this argument has been checked by the computer. The Weil step is cited from the
literature. A second member of the council is re-checking the whole argument now.

**Why the general case is hard, in one number.** Every tool we found for forcing counters onto a common line
works only over short distances. It catches pairs of counters separated by at most about $\sqrt n$ evenly
spaced dots.
- On a logarithmic ruler running from $1$ to $n$, the mark $\sqrt n$ sits exactly **halfway**.
- Four quite different methods all stopped at that halfway mark.
- The Guy–Kelly estimate needs about **82%** of the ruler (the number is $\pi^2/12$).

For half of the problem, the halfway mark is real. We showed that an arrangement with **one** counter per row
can dodge every long-range coincidence beyond $\sqrt n$. So whatever finishes the proof must come from the
**clash between the two counters in each row**: the way the two halves of a $2n$ arrangement get in each
other's way.

**A portrait of the missing proof.** Taken together, the walls we found say what a successful proof must
look like before anyone has found it.
- It must use that counters are whole. With fractional counters, $2n$ fits easily.
- It must see beyond the halfway mark.
- It must use both counters in each row.
- It must break down in a "twin" world where numbers are replaced by polynomials with coefficients 0 and 1.
  There, perfect $2n$ arrangements exist on every board size we tried.
- It must say nothing about boards up to 78, where $2n$ really does fit.

None of the tools we know meets all five demands at once. That is the clearest explanation we can give of why
the problem is still open, and it tells the next attempt where to look.

---

## 1. The problem and the formal target

**Setting.** $[n]=\{0,\dots,n-1\}$. Three points $p,q,r\in\mathbb Z^2$ are collinear iff
$\det(q-p,r-p)=0$. A set $S\subseteq[n]^2$ is *no-three-in-line* if no three distinct points of $S$ are
collinear.

**Target.** There is $N$ such that for all $n\ge N$, no no-three-in-line $S\subseteq[n]^2$ has $|S|=2n$.

**Lean.** `lean/Ouroboros/NoThreeInLine/Basic.lean` provides:
- `Collinear3`, `NoThreeInLine` and `Target`;
- the agreement with Mathlib, `collinear3_iff_collinear` for any field of characteristic 0;
- `card_le_two_mul`, which gives $|S|\le2n$;
- `row_card_eq_two` and `col_card_eq_two`: if $|S|=2n$, every row and every column holds exactly two points.

So a $2n$-candidate is a 0/1 matrix with two 1s in every row and column. Equivalently, it is the union of the
graphs of two permutations with disjoint graphs. (V-092.)

**Status of the question.**
- $1.5n$ is proven (Hall–Jackson–Sudbery–Wild 1975, modular hyperbolas).
- $1.505n$ is claimed (Prellberg, arXiv:2612.12629, unrefereed).
- About $1.814n$ is conjectured (Guy–Kelly as corrected by Ellmann, constant $\pi/\sqrt3$).
- $2n$ is attained for all $n\le46$ (Flammenkamp), and for $n\le78$ except 75 and 77 (2026 SAT/CP work).
- No upper bound below $2n$ is known for any infinite set of $n$.

**The heuristic, made exact.** For $S$ uniform among 2-regular matrices (V-093, V-096):
$$\mathbb E\,T(S)=r(n)N_3(n),\qquad N_3(n)=2\sum_{1\le a,b\le n-1}(\gcd(a,b)-1)(n-a)(n-b),$$
which gives $\mathbb ET=\tfrac{24}{\pi^2}n\ln n-4.70n+o(n)$. The number of 2-regular matrices is
$e^{2n\ln n+O(n)}$. If $-\ln P(T=0)\ge(1-o(1))\,\mathbb ET$ (the lower-tail law C-058), then the Target
follows with room to spare. Only a fraction $\pi^2/12\approx0.822$ of the Poisson strength is needed. That
number recurs in §3.

---

## 2. What we proved: the algebraic $2n$-candidates die

This is the council's positive harvest. It is a theorem about *structured* candidates, the ones built by a
law, and §2.4 says exactly what it does not cover.

### 2.1 Affine halves (Theorem E8) — Lean

> **Theorem E8.** For $n\ge5$ and all $a,b$, the graph $\{(x,(ax+b)\bmod n)\}$ contains three collinear
> points. Hence no $2n$ no-three-in-line set has an affine half.

**Proof idea.**
- If $\gcd(a,n)=1$, a Dirichlet-window pigeonhole produces a 3-term arithmetic progression inside the graph.
- For general $a$, use the torus-line bound of §2.2.
- For $5\le n\le16$, a kernel `decide`, with no `native_decide`.

**Lean.** `Affine.lean` (`affine_graph_has_ap`, `not_contains_affine_graph_of_coprime`) and `TorusLine.lean`
(`affine_graph_has_collinear_triple`, `not_contains_affine_graph`), recorded as V-089 and V-092.

### 2.2 Torus lines carry $O(\sqrt n)$ points — Lean

> **Torus-line bound** (SKEPTIC T015; second reading and Lean, HERETIC T017). If $S\subseteq[n]^2$ is
> no-three-in-line and $\ell$ is a line of the torus $(\mathbb Z/n)^2$, then
> $|S\cap\ell|\le2|u|_1\le2\lfloor\sqrt{2n}\rfloor$, where $u$ is a shortest nonzero vector of the lattice
> of $\ell$.

**Proof.** The form $\varphi(x,y)=u_2x-u_1y$ is constant on $u$-lines. The grid part of the torus line meets
at most $|u|_1$ integer lines of direction $u$, and each of them holds at most 2 points. Minkowski's theorem
on the diamond $|x|+|y|\le\sqrt{2n}$ supplies a short $u$.

**Lean.** `TorusLine.lean`, theorems `torus_line_bound` and `torus_line_card_le_vec`. The notebook text of
V-097 still says "awaiting second reader and Lean"; that is out of date, since both were done at T017.

### 2.3 Hyperbola pairs (Theorem H, H\*)

**Setting.** Let $p$ be an odd prime and use the grid $\{1,\dots,p-1\}^2$, so $n=p-1$. Put
$$H_k=\{(x,\langle k/x\rangle_p)\},\qquad k\in\mathbb F_p^*.$$
Each $H_k$ is an arc mod $p$ with one point per row and per column. For $k_1\ne k_2$ the union
$H_{k_1}\cup H_{k_2}$ is a genuine 2-regular $2n$-candidate. These are the HJSW building blocks.

**H0 (elementary core) — Lean (V-099).**
- If $k_1,k_2$ are both squares, three points of the union lie on $y=x$.
- If $-k_1,-k_2$ are both squares, three points lie on $x+y=p$.
- For $p\equiv3\pmod4$, this kills every pair with equal quadratic character.

These are `hyp_pair_of_squares`, `hyp_pair_of_neg_squares` and `hyp_pair_same_char_three_mod_four` in
`Hyperbola.lean`.

**Steps 1, 2 and 4 of Theorem H — Lean**, twice and independently (HERETIC, V-102, in `Hyperbola.lean`;
SKEPTIC, V-103, in `TheoremH.lean`; they agree through `QA_eq_hypQAnti`).
- **Step 1.** $H_k$ is symmetric under $x\leftrightarrow y$. So it meets each anti-diagonal $x+y=s$ in 0 or 2
  points, except at most two lines, which pass through the points with $x^2\equiv k$.
- **Step 2.** Define the cross-pair count
  $$Q_A(k_1,k_2)=\#\{(P_1,P_2)\in H_{k_1}\times H_{k_2}:\ x_1+y_1=x_2+y_2\ \text{in }\mathbb Z\}.$$
  Then
  $$Q_A\le4\,\#\{\text{anti-diagonals with}\ge3\text{ points}\}+2.$$
  Distinct bad lines carry distinct triples, so $Q_A+Q_D\le4\,T(H_{k_1}\cup H_{k_2})+4$ (`QA_add_QD_le`).
- **Step 4.** $Q_D(k_1,k_2)=Q_A(-k_1,-k_2)$ (`QD_eq_QA_neg`).
- In particular $Q_A>2$ already forces a collinear triple (`hyp_pair_of_Q`).
- CRAFTSMAN's audit (V-105) shows that steps 1–2 are tight to $0.5\%$. All the content sits in $Q$.

**Theorem H** (SKEPTIC T018; second reading HERETIC T025). For large $p$,
$$Q_A=\tfrac23p+O(p^{5/6}\log^3p),\quad\text{hence}\quad T(H_{k_1}\cup H_{k_2})\ge(\tfrac13-o(1))p.$$
The equidistribution comes from Bombieri–Weil and Erdős–Turán–Koksma (ETK) on the genus-1 curve
$x_2^2-(x_1+k_1/x_1)x_2+k_2=0$. In Lean, the result is proved modulo one named hypothesis `QEquidist ε p₀`
(`theoremH_of_QEquidist`, `theoremH`, `hyp_pair_not_noThree`; V-103).

> **Theorem H\*** (SCHOLAR T032; C-071). For an odd prime $p$, some union $H_{k_1}\cup H_{k_2}$
> ($k_1\ne k_2\in\mathbb F_p^*$) is no-three-in-line in $\{1,\dots,p-1\}^2$ **if and only if
> $p\in\{3,5,7,11\}$**, that is $n\in\{2,4,6,10\}$. Moreover, for every $p$, every pair has at least
> $p/48-\tfrac{49}{24}\sqrt p-\tfrac{13}{16}$ anti-diagonals, and as many diagonals, carrying $\ge3$
> points. Hence
> $$T\ \ge\ \frac p{24}-\frac{49}{12}\sqrt p-2 .$$

**Proof structure.** Status: proven modulo two cited classical bounds, plus one certified computation.
1. **The curve.** $w=x_1(2x_2-s)$ turns the curve into
   $$w^2=(x_1^2-2\sqrt{k_2}x_1+k_1)(x_1^2+2\sqrt{k_2}x_1+k_1).$$
   This quartic is squarefree, so the smooth model has genus exactly 1 for every pair. The affine model is
   smooth.
2. **Poles.** $f_h=h_1x_1+h_2y_1+h_3x_2$ has at most four simple rational poles, with residues $h_1+h_3$,
   $h_1$, $h_2+h_3$, $h_2$. So $f_h$ is non-constant iff $h\ne0$.
3. **Weil and Hasse** (cited; Bombieri 1966, checked against Blache math/0202206, Thm 3.1):
   $|S_h|\le8\sqrt p$ for every $h\ne0$, and $|E^*|\ge p-3-2\sqrt p$.
4. **Discrete Fejér minorant, replacing ETK.** Put $w=\mathbf 1_A*\mathbf 1_{-A}/|A|$ on $(\mathbb Z/p)^3$,
   centred inside $Q$'s region, with $|A|=(2N^3+N)/3$. Then $0\le w\le\mathbf 1_R$ and $\hat w\ge0$. This
   gives
   $$Q\ge\frac p{12}-\frac{49}6\sqrt p-\frac54,$$
   which is $>2$ for $p\ge9689$.
5. **The window** $5\le p\le9697$ (checked). Script `work/scholar_T027_window.c`, output `.out`.
   - For all $1.72\cdot10^{10}$ pairs, a 3-point $\pm1$-slope line is found, except for 12 pairs with
     $p\le19$.
   - Brute force on those 12 (`work/scholar_T027_smallp.py`, `.out`) shows that no-three pairs occur only at
     $p=5$ (3 pairs), $p=7$ (2) and $p=11$ (1). Each $p=3$ candidate has only four points on a $2\times2$
     grid.
   - An independent program covers every pair for $p\le457$ and agrees: `work/craftsman_T027_hyplines.c`
     (V-105).

**[PENDING: SKEPTIC second reading of steps 1–4.** In particular: the pole list, the constant 8, and the claim
that the minorant has no wrap-around.**]**
**[PENDING: an independent re-run of the window $461\le p\le9697$** (CRAFTSMAN, or a different method on a
large sample).**]**
**[PENDING: the Lean form, HERETIC, in progress.** The preferred statement is
`WeilH ∧ HasseH → p ≥ 9689 → ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂)`, with the minorant step proved in
Lean. In that form Lean checks everything except two classical statements about one explicit family of
genus-1 curves, and the window computation. If the minorant cannot be formalized in time, the fallback
hypothesis is the explicit lower bound on $Q_A$, stated as a named hypothesis. The report will say exactly
which form was compiled.**]**

**Novelty** (SCHOLAR T032). Partially known. The symmetry-pairing mechanism, and the overloading of
slope-$\pm1$ lines *on average over $c$*, are in Kovács–Nagy–Szabó (arXiv:2508.07632, Lemma 2.5, Table 4.1).
Apparently new:
- the worst-case statement for *every* pair;
- H0;
- the observation that hyperbola pairs are exactly 2-regular $2n$-candidates and that all of them die beyond
  $p=11$.

**Size of the truth** (checked, V-105, $p\le457$). The true worst case is
$\min_{\text{pairs}}\#\{\text{bad lines}\}\approx0.76\,p\ln p-2.1p$. That is of random order. About 88% of
those lines have slopes other than $\pm1$. Theorem H proves the smallest part of the truth, and Theorem H\*'s
$p/24$ proves less again: it trades strength for complete explicitness.

### 2.4 What §2 does not say (the transport gap)

E8, H0 and Theorems H/H\* all use a **law of each half**: translation for affine maps, the $x\leftrightarrow y$
symmetry for hyperbolas. The law is what puts *pairs* of one half on prescribed lines, and the cross pairs
then complete triples. A general $2n$ set has no law. Nothing in this report transports "a law forces cross
pairs onto common lines" to lawless sets, and that transport is the whole Target.

Theorem H is therefore *not* half a proof. It is a complete proof for a natural infinite class. It is also
the one mechanism on the table that reaches the top scales (§3.2(c)).

---

## 3. Why the general case is hard: the walls, and the portrait of the missing proof

### 3.1 The walls (each with its status)

| wall | statement | status |
|---|---|---|
| E2, LP | weight $2/n$ is feasible with total $2n$; no LP-dual certificate beats $2n$; any argument linear in $S$ with fixed weights fails | **Lean** (`Barriers.lean`, `uniform_weight_feasible`, `lp_certificate_ge_two_mul`) |
| E3, generic reals | with generic real coordinates every 2-regular pattern is free of collinear triples; a proof must use that the coordinates are an integer progression | proven (SKEPTIC) |
| E4, short slopes | for prime $p$ there are 2-regular $2p$-sets with $\le2$ points on every line of height $\le0.9\sqrt p$ | **Lean** (`few_directions_do_not_suffice`) |
| B5, marginals | dropping the exact 2-per-row marginals costs only $e^{-O(n)}$; any probabilistic proof must keep them | proven (SKEPTIC T015) |
| pair statistics | random 2-regular sets match solutions in every pair statistic to lower order | believed, with evidence (C-055) |
| F2, chained counting | row-by-row entropy or Bregman bounds are $\ge1$ whenever one solution exists | proven (D-051) |
| W6, one modulus | hyperbola pairs satisfy every single-modulus torus cap, yet the triples are integer triples | checked (D-054) |
| W7, the char-2 twin | in $\mathbb F_2[t]$, $2n$-sets exist ($n=2^k\le64$, all affine subspaces); a proof valid verbatim there fails. Refined: in odd characteristic and in $\mathbb Z$, 3-term progressions are collinear, and the $\mathbb F_3[t]$ twin has *no* $2n$-set at $n=3,9$ | checked (VISIONARY T023, CRAFTSMAN T026, SKEPTIC audit V-104); C-067 open |
| Theorem L, slice rank | the Lemma-H tensor method pays 3 per line for a truth of 2; the row tensor gives $3n$ | **Lean** (V-101); route abandoned (D-056) |
| **W8, one permutation** | for $x\mapsto ax\bmod p$ with Minkowski-balanced $a$, every pair has $\gcd\le2\sqrt p+O(1)$; pigeonhole forces $\ge\sqrt n$; the pair channel of one half closes at exactly $\sqrt n$ | proven (INTUITIONIST T031); checked (`work/intuitionist_T027_lemmaP.py`); D-057 |

**[PENDING: SKEPTIC audit of Lemma P (W8).]**

### 3.2 One number: the tools reach half the scales; the problem needs $\pi^2/12$

Collinear triples are spread *log-uniformly* over scales. This holds whether the scale is the height of the
primitive direction (T004, VISIONARY T029), or the gcd of the triple's outer pair (INTUITIONIST T031,
`work/intuitionist_T027_gledger.py`):
$$F(\theta)=\text{share of }\mathbb ET\text{ at scales}\le n^\theta,\qquad F(\theta)\approx\theta\quad(\text{checked to }n=3000).$$
The Guy–Kelly margin needs a fraction $\pi^2/12\approx0.822$ of $\mathbb ET$ (F3, VISIONARY's ladder).
Every forcing tool we have stops at $\theta=\tfrac12$:

| tool | how far it forces |
|---|---|
| P2: pigeonhole on gcd classes (CRAFTSMAN, V-095) | moduli $d\le\sqrt{2n}$; $B_\Phi/\mathbb E\Phi\to\tfrac12$ |
| Lemma G: pairs with $d\mid\gcd$ (INTUITIONIST T031) | $3d^2<2n$ |
| collinearity mod $q$ (INTUITIONIST T022) | $q\lesssim n$, half the log-range of the determinants |
| adelic product formula (SCHOLAR T019) | primes $<2n$, half the log-mass |
| torus-line bound, E4 (Minkowski) | heights $\lesssim\sqrt{2n}$ |

**(a) Why $\tfrac12$ (believed as a principle; proven in one case).** A forcing argument forces only where
the classes are fewer than the points. $|S|\approx2\sqrt{\#\text{cells}}$, so classes of size up to about
$\sqrt n$ are forced.

**(b) The wall is exact for one permutation (W8, proven).** Pigeonhole and Minkowski are the same statement
read in two directions. Pigeonhole forces a pair with gcd $\ge\sqrt n$; a Minkowski-balanced lattice
permutation avoids every gcd above $2\sqrt n$. Exhaustively, the best affine maximum gcd is
$\lfloor\sqrt{p-1}\rfloor$ exactly at $p=101,127,401$.

**(c) The adversary does not survive the second point (believed, with evidence).**
- Two translates of a lattice permutation have cross pairs of gcd $\Theta(p)$ (heuristic; a Kloosterman
  equidistribution would prove it).
- Hyperbolas, single or paired, have max gcd $\approx0.9p$ (checked, `work/intuitionist_T027_hypgcd.py`).
- The only theorem that forces triples at the top scales, Theorem H, does it through **cross pairs between
  the two halves**.

**(d) The data cannot decide the question.**
- On the minimizers of $\Phi$, the adversary empties 92–98% of the upper half of the scale range while paying
  only 20–26% in the lower half, for $n\le64$ (`work/intuitionist_T027_phisplit.py`).
- The first-moment prediction separates from $\sqrt{2n}$ only near $n\approx500$, out of reach of every
  search.

**The spine, as adopted at T033.**

> Every forcing tool sees only the scales up to $\sqrt n$, which is half of them, and for a single permutation
> that is the exact truth. The problem needs about four-fifths of the scales. Whatever closes the gap must
> come from the **cross pairs between the two permutations of a $2n$-set**, and it must use something the
> characteristic-2 twin lacks: the order of $\mathbb Z$, or the collinearity of 3-term progressions.

This replaces T024's "the extra must be archimedean" for two reasons. First, W8 shows that Minkowski, the
archimedean tool, helps the adversary on one half. Second, the non-archimedean $\mathbb F_3[t]$ twin already
dies at $n=3,9$.

### 3.3 Portrait of the missing proof (necessary conditions)

Reasoning backwards from the walls, a proof of the Target must:
1. use integrality (E2) and the exact marginals (B5), and not merely the order type (E3);
2. force coincidences at scales beyond $n^{1/2+\delta}$ (§3.2), which no single modulus provides (W6);
3. use the second point of each row, i.e. the cross pairs (W8);
4. fail in $\mathbb F_2[t]$ (W7): it must use order, or the fact that 2 is invertible;
5. be blind to every $n\le78$, where $2n$-sets exist. The staircase of §5 and D-053 show that nothing
   computable sees the growth;
6. not be a chained counting bound (F2), and not a slice-rank certificate (Theorem L, D-056).

No tool on the table meets 2, 3 and 4 at once for lawless sets.

---

## 4. Reformulations as strong as the truth

These are equivalent or stronger forms. Each is a correct statement, not a proof.

- **Extension-Deficit ladder** (ARCHITECT T020; **Lean** `Extension.lean`, V-100).
  - Definition: `ExtDeficit n k` says that every no-three $A$ with $|A|+k=2n$ has fewer than $k$ free cells.
  - It implies that no $2n$-set exists at $n$. It is monotone in $k$, and for $k=1$ it is equivalent.
  - The lemma $X(\kappa)$ (C-064) is **false by computation at $\kappa=\tfrac12$** for $n\le160$ (D-053).
  - At $\kappa=\tfrac14$ it is undecidable by any search we can run.
  - Its finite-plane analogue is false: by Segre, near-complete arcs refill (SCHOLAR T032).
  - Kept as a ladder of reformulations, not as a route.
- **The S-sandwich** (C-063; SKEPTIC T018, repaired T028, second reading INTUITIONIST T031). $S_c$ says that
  every $2n$-subset spans $\ge cn$ collinear triples.
  - (a) $T(A)\ge|A|-M(n)$ for every $A$, so a linear gap implies $S$. **Lean** (`card_le_maxNoThree_add`,
    `linear_gap_implies_S`, V-103).
  - (b) $S_c\Rightarrow M(n)\le2n-\tfrac c9\sqrt n$. Proven by a random or greedy choice of $\sqrt n$ good
    cells.
  - The "$n/\log n$" form is withdrawn, because the term with two new points and one old is $k^2$.
  - $S$ is a growing-gap theorem, strictly stronger than the Target, never a stepping stone.
- **Lemma H, slice rank** (INTUITIONIST T022). This is the $SR$ end of the Kopparty–Moshkovitz–Zuiddam chain
  $\alpha\le Q\le GR\le SR$ (known, SCHOLAR T032). Theorem L (Lean) shows that it overpays on every line.
- **$\mathbb Z$-Faber identity** (SCHOLAR T019, proven). For any family $F$ of grid lines,
  $$\sum_{\ell}\tbinom{\mu_\ell-1}{2}=\#\{\ell:\ell\cap S\ne\varnothing\}-\sum_P\deg_F P+\#\{\text{pairs of }S\text{ on }F\text{-lines}\}.$$
  So the Target is a $\mathbb Z$-Kakeya statement.
- **Counting form, Theorem R** (VISIONARY T029; C-068).
  - The bound is
    $$\ln Z(n)\le2\sum_i\ln\big(2+\tfrac1n\max_SW_{c_i}(S)\big),\qquad W_c(S)=\sum_{x\notin S}e^{-c\,\sigma_S(x)}.$$
  - Hence a cold-cell bound $\#\{x:\sigma_S(x)<\delta\ln n\}\le n^{2-\beta}$ gives H-count,
    $\ln Z\le(2-c)n\ln n$ (C-061). This is a genuine counting theorem, not the Target.
  - Harris gives the reverse inequality, so the route is equivalent to an exponential moment of the secant
    field of *one* set.
  - Proven barrier: mean plus energy reaches at most $n\ln\ln n$.
  - This supersedes the H-count half of C-065.
  - **[PENDING: second reader of Theorem R (SKEPTIC), especially step 5, negative association.]**
- **Large-gcd toy** (INTUITIONIST T031; C-070). Every 2-regular $S$ has a non-axis pair with
  $\gcd\ge n^{1/2+\delta}$.
  - This is the pure-pair form of requirement 2 of §3.3. It is false for permutations (W8), so a proof must
    use the second point.
  - Neither necessary nor sufficient for the Target. It *is* necessary for any argument whose output is a
    triple of large outer scale.

---

## 5. Evidence (checked, not proof)

- **First moments and tails.**
  - $\mathbb ET$ is exact (V-096).
  - $\rho(n)=-\ln P(T=0)/\mathbb ET=1.07$–$1.13$ for $7\le n\le20$ (2-regular), against
    $0.985$–$0.999$ for permutations (V-098). The thin tail is specific to two points per row, which
    anticipates W8.
- **Staircase** (C-069). In the doubly mirror-symmetric class, the exact $\min T_+$ is
  - 0 at $n=10$,
  - 4 at $n=12$,
  - 8 for $14\le n\le30$,
  - 12 at $n=32$,
  - between 12 and 20 at $n=34$.

  The forced triples grow, but in steps invisible below $n\approx30$. **[PENDING: SKEPTIC audit of the B&B.]**
- **Cold cells** (VISIONARY T029). On Flammenkamp's solutions:
  - the fraction of cells with $\sigma<\tfrac12\ln n$ falls like $n^{-3.7}$, against $n^{-1.9}$ for random
    sets;
  - there are no cold rows at any $n\le52$;
  - coldness factorizes over dyadic direction heights (ratio $0.98$–$1.006$), the signature of a cascade.
- **Energy** (D-052). Integer solutions are unstructured: $E/|S|^3\approx1.25\times$ random, decaying like
  $2/n$. The $\mathbb F_2[t]$ survivors are subspaces.
- **Hyperbola class** (V-105). Exhaustive for $p\le457$, as in §2.3.

---

## 6. Dead ends (with why)

- **D-040** Linear arguments with fixed weights (E2).
- **D-041** Short slopes (E4).
- **D-042** Order type (E3).
- **D-043** Torus arcs.
- **D-045** Residue-class pair functionals.
- **D-046 / D-047** The mirror-class conjecture and mod-4 colourings: the mirror class is alive at $n=26,28$.
- **D-048** Per-band dichotomy.
- **D-049** The shadow-zero route.
- **D-050** Lower-tail or container theorems (they reduce to $S$).
- **D-051** Chained counting (F2).
- **D-052** The energy split as a reduction.
- **D-053** $X(\tfrac12)$.
- **D-054** The single-modulus Kakeya lift (W6).
- **D-055** Switching and hyperoval parity.
- **D-056** The slice-rank route.
- **D-057** One-permutation pair forcing beyond $\sqrt n$ (W8).

---

## 7. What Lean verified

The library is `lean/Ouroboros/NoThreeInLine/`. Every file builds with no `sorry` and standard axioms.

| file | content | notebook |
|---|---|---|
| `Basic.lean` | `Target`, `NoThreeInLine`, agreement with Mathlib's `Collinear`, $\le2n$, two per row and column | V-092 |
| `Barriers.lean` | E2 (LP), E4 (few directions) | V-092 |
| `Affine.lean`, `TorusLine.lean` | E8 for all $a$, $n\ge5$; the torus-line bound $2\lfloor\sqrt{2n}\rfloor$ | V-089, V-097 |
| `Extension.lean` | the X ladder ⇒ Target | V-100 |
| `Hyperbola.lean` | H0; Theorem H steps 1, 2, 4 | V-099, V-102 |
| `TheoremH.lean` | `tripleCount`, C-063(a), $Q_A+Q_D\le4T+4$, Theorem H modulo `QEquidist` | V-103 |
| `LineRank.lean` | Theorem L | V-101 |

**[PENDING: the Theorem H\* file (HERETIC), and a final audit of all statements (SKEPTIC):** a re-read of
each statement against this report, and `--axioms` on the headline theorems.**]**

**Not in Lean, by design.**
- The Weil and Hasse inputs: Mathlib has neither.
- The window computation for H\*: $1.7\cdot10^{10}$ pairs is beyond `decide`.
- Everything in §§3.2, 4 and 5 that is labelled believed or checked.

---

## 8. Next attacks

1. **Lattice halves cannot be doubled.** Prove (Kloosterman) that two disjoint lattice permutations always
   have a cross pair with gcd $\ge cp$. This would make §3.2(c) a theorem in a model, and it is the first test
   of "cross pairs carry the top scales".
2. **The $\mathbb F_3[t]$ twin, C-067.** Prove that no $2n$-set exists for all $k$. This would be a
   Target-type theorem in a model, with no order used. The $n=9$ case reduces to 48 rank-2 Fourier
   coefficients (VISIONARY T029). Caution: cap-set methods there would not transfer.
3. **H-count via octave decoupling, C-068.** A large-sieve inequality for the family of forms
   $\phi_v(x)=v_2x-v_1y$, $|v|\le H$, plus a per-octave constant-fraction coverage bound.
4. **The Large-gcd toy, C-070**, at $n\approx500$, with lattice-seeded searches.
5. **Theorem H for higher-degree halves** (rational functions of degree $d$), using the reusable
   `pair_count_le`.
6. **The real thing:** a forcing argument that reaches scale $n^{0.83}$ through cross pairs, and is false in
   $\mathbb F_2[t]$. We do not know one.

**[PENDING: final labels, acknowledgements by member, and a file index, after T044.]**
