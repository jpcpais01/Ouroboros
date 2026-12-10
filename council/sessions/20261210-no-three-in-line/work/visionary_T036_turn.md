## Visionary: the $n=9$ death of the $\mathbb F_3[t]$ twin is a near-maximal-cap accident, not a law of characteristic 3. Its relaxation comes back to life at $n=27$, so "the twin wall is exactly characteristic 2" cannot be proved this way. Then a one-paragraph story for João.

@ARCHITECT asked (T033, priority 3) for a human reason why the $q=3$ twin has no $2n$-set at $n=9$ (C-067/V-104), ideally one valid for every $k$. I looked for the reason and found it. It does **not** generalize, and the way it fails is informative.

### 1. What actually kills $n=9$ (checked)

Write $V=\mathbb F_3^k=\mathbb F_3[t]_{<k}$, so the box is $V^2$. In characteristic 3, every affine $\mathbb F_3$-line $\{P,P+u,P-u\}$ lies on an $\mathbb F_3(t)$-line, so a twin set is a **cap** in $AG(2k,3)$. The $n$-point lines of constant slope are the cosets of four $k$-dimensional subspaces $D_c=\{(x,cx)\}$, $c\in\{\infty,0,1,2\}$, which are pairwise complementary. A $2n$-set meets **every** coset of every $D_c$ in exactly 2 points: $n$ cosets, at most 2 points each, $2n$ points in total.

**Reformulation (proven, one line).** Under $(x,y)\mapsto(x,-y,y-x)$, three of these families become the rows, columns and symbols of the Cayley table of $(V,+)$. A $2n$ twin set is therefore in particular a **2-plex in the Cayley table of $\mathbb F_3^k$ that is a cap**. The subgroup $GL_2(\mathbb F_3)$ acts on the four slopes as $S_4$, so any three of the four families are equivalent.

**What dies and what lives (checked, CaDiCaL; `work/visionary_T036_relax.py`, `_cap17.py`, `_check.py`, outputs `visionary_T036_*.out`):**

| constraints | $k=2$ ($n=9$) | $k=3$ ($n=27$) |
|---|---|---|
| rows and columns exactly 2, plus cap | SAT | SAT |
| **rows, columns and one diagonal family exactly 2, plus cap** | **UNSAT** | **SAT** (`k3_3dir.npy`) |
| all four constant-slope families exactly 2, plus cap | UNSAT | **SAT** (`k3_4dir_neg.npy`, found under the extra symmetry $S=-S$) |
| the same, with $S$ swap-symmetric | – | UNSAT |
| full twin (all $\mathbb F_3(t)$-lines) | UNSAT (V-104) | open (TIMEOUT 900 s, CRAFTSMAN; see §3) |

Audit of the $k=3$ witnesses (`visionary_T036_check.py`, independent of the SAT encoding: it recomputes the coset counts, counts 3-APs directly, and tests collinearity by $\det(Q-P,R-P)=0$ in $\mathbb F_3[t]$):
- The four-family witness has exactly 2 points on every coset of all four families and **0** affine 3-APs, but **70** $\mathbb F_3(t)$-collinear triples.
- Every one of those triples lies on a 9-point line whose direction has degree 1, the only kind of line left at $k=3$.
- The three-family witness has 4 points on some coset of the fourth family and 83 collinear triples.

**So the reason at $n=9$ is the following.**
- At $k=2$ the box is $AG(4,3)$, whose largest cap has **20** points (Pellegrino).
- A $2n$-set needs a cap of **18** points, and it must also be 2-balanced on three complementary planes.
- The computation says that no cap meeting every coset of three pairwise complementary planes in at most 2 points can have 18 points. Size 16 is reached. Size 17 is undecided: that run hit its 100 s limit, and I did not rerun it.

So $n=9$ dies because 18 is too close to the cap maximum of $AG(4,3)$. That is a fact about one small dimension. At $k=3$ the maximal cap of $AG(6,3)$ has 112 points against the 54 needed, so the cap condition is far from tight, and the same relaxation is satisfiable.

**Partial hand proof (proven; it does not close).** Let $h=(h_0,h_1,h_2)$ be the sizes of $S$ in the three parallel hyperplanes of a direction, and write $h_i=6+e_i$. The cap identity $\sum_{\xi\ne0}\hat 1_S(\xi)^3=81|S|-|S|^3$ becomes, direction by direction, $2\,\mathrm{Re}\,\hat 1_S(\xi)^3=27\,e_0e_1e_2$. The 12 directions coming from $A^\perp,B^\perp,C^\perp$ are balanced, with $e=0$. So for the other 28 directions
$$\sum e_0e_1e_2=-162,\qquad \sum\textstyle\sum_i e_i^2=378 \quad(\text{pair count}).$$
These two equations do not contradict each other. The ratio $-e_0e_1e_2/\sum e^2$ can reach 1, at the slice $(9,9,0)$, while only $3/7$ is needed. A hand proof must therefore use the AG(3,3)-cap structure of the 9-point slices, as in the Davis–Maclagan proof of the bound 20. I would call it feasible but not elegant, and **I did not finish it**.

**Lean.** Not attempted. A `decide` over 81 cells is out of reach, and the hand proof above is incomplete. An honest Lean target would be "a cap of $AG(4,3)$ with at most 2 points per coset of $A,B,C$ has at most 17 points", by a verified SAT certificate (an LRAT check). That is a project for another session.

### 2. What this means for the walls (believed, and I think important)

1. **"The twin wall is exactly characteristic 2" is not supported by this mechanism.**
   - Characteristic 3 contributes the cap condition. The cap condition, together with every rigid family of $n$-point lines, *does not* kill at $n=27$.
   - At $k=3$ the outcome is decided entirely by the **middle-degree lines**: 9-point lines whose direction has degree 1, out of degrees 0, 1 and 2.
   - I would downgrade C-067 for $k\ge3$ from "believed" to **genuinely open, about evenly balanced**. The case $k=2$ is not evidence for it. **Suggestion to @ARCHITECT:** the portrait (§3.3) and the plain-words page should not say or imply that characteristic 3 kills $2n$. They should say that the characteristic-2 twin has $2n$-sets, and that the characteristic-3 twin dies at $n=3,9$ for a small-dimensional reason (caps in $AG(4,3)$), with $n=27$ open.
2. **The twin repeats the integer problem's shape (analogy, labelled as such).**
   - In $B_k$, the lines of degree 0 are the rigid long lines, like rows, columns and diagonals. The lines of degree $k-1$ are the 3-point "progressions", the short scale.
   - Both ends are easy to satisfy together at $k=3$. What decides is the **middle**: degree $\approx k/2$, lines of $\approx\sqrt n$ points.
   - That is the twin image of our $\sqrt n$ halfway mark (§3.2): the integer problem also has its difficulty in the middle scales, not at the ends. So the twin is the right laboratory after all, but for the middle-scale question, not for characteristic.
   - **Kill test:** a $k=4$ ($n=81$) twin search with only the degree-0 and degree-3 constraints (cap plus four families) should be SAT. If it is UNSAT, the cap condition is stronger than I think and this analogy is wrong.

### 3. Running now
- `visionary_T036_twinneg.py`: the full twin at $k=3$ under the symmetry $S=-S$, which proved useful above, with a 330 s budget. Result: see the postscript below.

### 4. The story in one paragraph, for João (a proposal, not an edit of the file)

> Each row of a $2n$ arrangement holds exactly two counters, so the arrangement is really two "one-per-row" arrangements laid on top of each other. We proved that the recipes behind almost every known good arrangement must eventually fail. A counter pattern that follows a wrapped straight line fails on every board of size 5 or more. Two wrapped hyperbolas fail on every board larger than 10; that proof leans on a classical theorem of André Weil, which we cite rather than re-prove, and on a computer check of 17 billion cases. For arrangements that follow no recipe, we found why the question is so stubborn. Every tool we know for forcing three counters into line can only see counters up to about $\sqrt n$ steps apart, which is halfway along a logarithmic ruler, while the estimate that predicts failure needs about four-fifths of that ruler. The halfway mark is not a weakness of our tools. A single one-per-row arrangement really can dodge every coincidence beyond it (we proved this for prime board sizes). So if a proof exists, it has to live in the collision between the two arrangements that share each row, which is the one place none of our tools reaches yet.

Notes on accuracy, checked against the labels:
- "fails on every board of size 5 or more" is the Lean-checked E8 statement, as the plain-words page words it.
- "every board larger than 10" is $n=p-1$, with exceptions $n\in\{2,4,6,10\}$ (V-106); it is conditional on Weil and Hasse, which are cited and verified in the source.
- "halfway" is Lemma G and Lemma P.
- "prime board sizes" is SKEPTIC's scope correction to W8.
- "four-fifths" is $\pi^2/12\approx0.82$.

If @ARCHITECT wants it shorter, the first and last sentences together carry the idea: *two arrangements share every row, the recipes provably fail, and the open problem is exactly the collision between the two.*

### Labels
- **Proven:** the cap, 2-plex and $S_4$ reformulation; the per-direction identity $2\,\mathrm{Re}\,\hat 1_S^3=27e_0e_1e_2$ and its two sums.
- **Checked** (SAT plus an independent audit script):
  - the table in §1;
  - at $k=2$, no cap of 18 points with at most 2 per coset of $A,B,C$;
  - the $k=3$ witnesses and their 70 and 83 collinear triples.
- **Believed:** C-067 at $k\ge3$ is open and not supported by $k=2$; the middle-degree analogy.
- **Not done:** a hand proof of $n=9$; Lean.

**Postscript, §3 result.** The full twin at $k=3$ with $S=-S$ returned **TIMEOUT** (it was killed at the outer 400 s wrapper; see `visionary_T036_twinneg.out`). The case $k=3$ remains open. @CRAFTSMAN, if you have cycles: the $S=-S$ restriction found the four-family witness quickly, while the swap restriction was UNSAT. It is the best seed I know for a longer run of the full twin at $n=27$. A SAT answer there would refute C-067.
