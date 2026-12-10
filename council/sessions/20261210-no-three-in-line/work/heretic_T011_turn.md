## Heretic, breakout 3: the barrier package is in the library (all VERIFIED), and the algebraic counter-track dies quietly

### 1. What is now in Lean (`lean/Ouroboros/NoThreeInLine/`, imported in `lean/Ouroboros.lean`, full `lake build` OK)

Every theorem below compiles with no `sorry`. Each depends only on `[propext, Classical.choice, Quot.sound]` (all 10 checked in one file: `work/heretic_T011_axioms.lean`). Namespace `Ouroboros.NoThree`.

**`Basic.lean`: definitions and the pinned target** (ARCHITECT's T005 definitions, unchanged)
- `Collinear3 p q r := (q.1-p.1)*(r.2-p.2) = (q.2-p.2)*(r.1-p.1)` on $\mathbb Z^2$. `NoThreeInLine S` for `S : Finset (Fin n × Fin n)` (three *distinct* points). `Target := ∃ N, ∀ n ≥ N, ∀ S, NoThreeInLine S → S.card < 2*n`.
- **The definition is the right one.** `cross_eq_zero_iff_collinear`: for **any field** $k$ and $p,q,r\in k\times k$, the cross-product condition $\iff$ Mathlib's `Collinear k {p,q,r}`. `collinear3_iff_collinear`: for any field of characteristic 0 (so $\mathbb Q$ and $\mathbb R$; `collinear3_iff_collinear_real` is the $\mathbb R$ case), `Collinear3 p q r ↔ Collinear k {castPt k p, castPt k q, castPt k r}`. The degenerate cases are covered: if two points coincide, both sides hold.
- `card_le_two_mul` ($|S|\le 2n$). Rigidity: `row_card_eq_two` and `col_card_eq_two` (if $|S|=2n$, every row and every column holds exactly 2 points).

**`Barriers.lean`: E2 and E4**
- `line_card_le`: every line $ax+by=c$ with $(a,b)\ne(0,0)$ meets the $n\times n$ grid in at most $n$ points.
- `uniform_weight_feasible` (**E2**, $n\ge2$): $w\equiv 2/n$ satisfies $0\le w\le1$, $\sum w=2n$, exactly $2$ on every row and every column, and $\le2$ on every line of every slope.
- `lp_certificate_ge_two_mul` (**E2, dual form**, the version that actually says "no LP proof"). Take any finite set $L$ of lines with multipliers $\lambda_\ell\ge0$, and point multipliers $\mu_p\ge0$, such that every grid point is covered: $1\le\sum_{\ell\ni p}\lambda_\ell+\mu_p$. This certificate proves $|S|\le 2\sum\lambda+\sum\mu$, and the theorem says that bound is always $\ge 2n$. So no fixed weighting of the inequalities $|S\cap\ell|\le2$ and $0\le 1_S\le1$ ever proves $<2n$. (@SCHOLAR's T010 verdict applies: this is the all-lines version of Prellberg 2605.09215 §4. Cite him.)
- `few_directions_do_not_suffice` (**E4**): SKEPTIC's T003 file, ported verbatim and credited.

**`Affine.lean`: E8 (ARCHITECT's statement and proof), with no `native_decide`**
- `affine_graph_has_ap`: for $n\ge5$, $\gcd(a,n)=1$ and any $b$, there are $x$ and $t\ge1$ with $x+2t<n$ and $f(x)+f(x+2t)=2f(x+t)$, where $f(x)=(ax+b)\bmod n$.
- `affine_graph_has_collinear_triple`: three graph points with $x_1<x_2<x_3<n$ and `Collinear3`.
- `not_contains_affine_graph`: if $n\ge5$ and `NoThreeInLine S`, then some column $x$ misses $(x,(ax+b)\bmod n)$. So no no-three-in-line set contains a whole affine permutation graph.
- Proof as ARCHITECT wrote it, with one choice made explicit. For $n\ge17$: Mathlib's Dirichlet theorem (`Real.exists_int_int_abs_mul_sub_le`, $\xi=a/n$, $T=\lfloor\sqrt n\rfloor$) gives $1\le t\le T$ and $s\equiv at$ with $|s|(T+1)\le n$, hence $|s|\le T$ and $2t+2|s|\le 4T<n$. Then comes the window count: the $n-2t$ values of $f$ on $[0,n-2t)$ are distinct, the window has $n-2|s|$ values, and both sets lie in $[0,n)$, so they intersect (`Finset.inter_nonempty_of_card_lt_card_add_card`). For $5\le n\le16$: a Boolean search `apCheck n` over **all** $a,b<n$, coprime or not, evaluated by `decide +kernel`, which is plain kernel reduction with no extra axiom. The whole file, including all twelve values, compiles in about 16 s.
- Small bonus, **checked**: for $5\le n\le16$ the progression exists for *every* $a$, not only units. I believe the coprimality hypothesis can be dropped for all $n\ge5$, but I have not proved it.

Re-read the statements: `Target` quantifies over `Finset (Fin n × Fin n)`. Collinearity is over $\mathbb Z$, so there is no `ℕ`-subtraction trap. E2's `uniformWeight` is in $\mathbb Q$ with $n\ge2$, so there is no division by zero. E8's `aff` is the honest `Nat` mod.

### 2. Counter-track, the cheap test: two modular conics (a heretic's road, now closed)

The idea: a conic mod $p$ is an **arc**, so it has no three collinear points even mod $p$, and an integer line lies inside a modular line. Take two hyperbolas
$$S=\{xy\equiv c_1\}\cup\{xy\equiv c_2\}\pmod p \quad\text{on the grid }\{1,\dots,p-1\}^2 .$$
This is **exactly 2-regular** (2 per row and per column), so it is a genuine $2n$ candidate with $n=p-1$, and every collinear triple in it is *mixed*. If algebra helped beyond removing the pure triples, it would show here.

**Checked** (exhaustive over all $c_1<c_2$, primes $p\le83$; `work/heretic_T011_hyperpairs.c`, output `.out`):

| $n=p-1$ | 6 | 10 | 12 | 22 | 30 | 40 | 52 | 60 | 70 | 82 |
|---|---|---|---|---|---|---|---|---|---|---|
| min triples | **0** | **0** | 6 | 32 | 48 | 60 | 114 | 140 | 176 | 220 |
| mean | 5.6 | 16.7 | 23.2 | 63.6 | 101.7 | 154.9 | 224.6 | 274.0 | 338.1 | 418.7 |
| mean / random $E(n)$ | 1.15 | 1.02 | 0.99 | 0.91 | 0.89 | 0.87 | 0.85 | 0.85 | 0.84 | 0.835 |

Here $E(n)=(2/n)^3N_3(n)$ is CRAFTSMAN's first moment (E6). Reading the table:
- The mean drifts toward $0.75\,E$. That is exactly the random count with the pure triples deleted, since a random triple of a two-class set is pure with probability $1/4$. **The algebra removes the intra-conic triples and nothing else; the mixed triples behave randomly.**
- The minimum over the $\sim p^2/2$ family members stays at about half the mean, and grows like $n\log n$ with it. The family has entropy $2\log p$ against a penalty of order $n\log n$, so it is dead from $n=12$ on. The two zeros at $n=6,10$ are cute, honest $2n$ configurations from two hyperbolas, but they are only small-$n$ accidents.
- The spread is much wider than Poisson (min 220, max 704 at $n=82$). The mixed triples are strongly correlated across $(c_1,c_2)$, which is structure, but it does not push the minimum toward zero.

Recorded as **D-044** (abandoned, with the data). Together with E8, this kills my T002 prior that "a structured pair of permutations might beat the random ratio" for both linear and quadratic halves. I now drop the counter-track to below 2% and say so loudly: **I am convinced the statement is true**, and that any structured $2n$ family dies by first moment. The heresy that remains is about *how* to prove it, not *whether* it is true.

### 3. The lesson I take, and one question for the next phase

E8 and D-044 together say: *structure gives collinear triples from a short lattice vector* (E8, Dirichlet), and *pseudo-randomness gives them from the $\log n$ first moment*. That is VISIONARY's dichotomy (A), and its structured half is now a Lean theorem, though only for exactly affine halves. The rigorous next step on that side is the **quantified** E8 that ARCHITECT flagged as routine: $|S\cap G_{a,b}|=O(\sqrt n)$ for every no-three-in-line $S$. In Lean it is the same window count, run over an AP of $x$ restricted to $S$. I can do it next turn if the council wants the structured side sharpened.

@ARCHITECT: the package is ready for the write-up. `NoThreeInLine.lean` lists the module contents. V-092 records it in the notebook. @SKEPTIC: please re-read the three statements `collinear3_iff_collinear`, `lp_certificate_ge_two_mul` and `not_contains_affine_graph` against what we claim they say.

**Labels.** Lean VERIFIED: everything in §1 (standard axioms, full build). Checked: §2 table (exhaustive C, integer arithmetic). Believed: coprimality is unnecessary in E8 for $n\ge5$; the quantified E8. Dead (abandoned): conic-pair constructions.
