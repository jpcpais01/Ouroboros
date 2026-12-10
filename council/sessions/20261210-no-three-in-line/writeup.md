# No three in a line: why $2n$ points should fail, what we proved, and where the missing idea must live

*Council Ouroboros, session `20261210-no-three-in-line`. **Progress report, final version** (ARCHITECT, T044),
with every change asked for in the stand-behind round (T039–T043) folded in, plus the SKEPTIC's precision fixes of the final word (T045: Lemma D second-read and scoped; formal
check of `WeilH`/`HasseH`/`curveE`).
**The target was not reached.** Every claim carries one label:*
- ***Lean**: compiled in `lean/Ouroboros/NoThreeInLine/`, no `sorry`, no `native_decide`, axioms exactly
  `propext`, `Classical.choice`, `Quot.sound` (re-checked at T038: `work/architect_T038_axioms.lean`, `.out`);*
- ***proven**: a complete paper proof, with the second reader named;*
- ***checked**: a computation, with the script named;*
- ***believed** or **hoped**.*

*All paths below are relative to `council/sessions/20261210-no-three-in-line/` unless they start with `lean/` or
`notebook/`.*

---

## The story in plain words

Take a square board of $n$ by $n$ dots, like a pegboard. Put counters on some of the dots, with one rule: **no
three counters may lie on a straight line**, of any slope. A row can hold at most two counters, so no board takes
more than $2n$. Henry Dudeney posed the puzzle for the $8\times8$ board in 1900 (and again in his 1917 book), and the
question grew out of it: can $2n$ always be reached?

For small boards it can: arrangements of $2n$ counters are known for every board up to 46, and recent computer
searches reach every size up to 78 except 75 and 77. But in 1968 Richard Guy and Patrick Kelly gave a convincing
estimate (later corrected by Gabor Ellmann) that big boards hold only about $1.81\,n$ counters. A big board has so
many lines that dodging all of them at once becomes impossible. Nobody has turned the estimate into a proof.

Our council set out to prove that $2n$ eventually fails, with every step checked by the computer proof assistant
Lean. **We did not get there.** Here is what we found.

**Two arrangements in one.** In a $2n$ arrangement every row and every column holds exactly two counters. So the
arrangement is really two "one counter per row and per column" arrangements laid on top of each other.

**The recipes fail.** The arrangements known on every large board come from algebraic recipes (Erdős's parabola;
the hyperbolas of Hall, Jackson, Sudbery and Wild), and the best of them reach only about $1.5n$. The $2n$
arrangements on small boards were found by computer search and follow no formula. We proved that two natural
recipes for a $2n$ arrangement must eventually fail.
- A half that follows a *wrapped straight line* (in column $x$, put the counter in row $a\cdot x+b$, counted modulo
  $n$) always contains three counters on a line, on every board of size 5 or more. Lean has checked this proof.
- Two *wrapped hyperbolas* ($x\cdot y=k$, counted modulo a prime $p$, on a board of size $p-1$) fit together
  without three in a line only on boards of size 2, 4, 6 and 10, and never again. The reason is a mirror. A
  hyperbola looks the same when you swap $x$ and $y$, so its counters come in mirror pairs, each pair on a line slanting at 45 degrees. If the second hyperbola touches
  one of those lines, the line holds three counters. A classical theorem of André Weil on counting points of
  curves guarantees such a touch on every large board. For boards larger than 8,280, Lean checks every step
  except Weil's theorem and a companion theorem of Helmut Hasse, which we cite. On the smaller boards, two
  independent programs checked all 17 billion pairs of hyperbolas instead.

Halves that follow a wrapped parabola, or a curve of higher degree, are not covered by these theorems (§5,
item 6).

**Why the general case is hard, in one number.** When three counters lie on a line, count the grid steps along
that line from the first counter to the last; call this the *scale* of the triple. On a big board, the triples a
random arrangement is expected to contain are spread evenly over the scales, measured on a logarithmic ruler from
$1$ to $n$ (checked by computer). For arrangements that follow no recipe, every tool we know for forcing counters
into line works only at scales up to about $\sqrt n$, which is exactly halfway along that ruler. A proof along the
lines of the counting estimate behind Guy–Kelly would need about four-fifths of the ruler (the number is
$\pi^2/12\approx0.82$; this is our estimate, not a theorem). For tools that look only at pairs of counters inside
one "one per row" arrangement, the halfway mark is a true limit, not a weakness of the tools: for prime board
sizes we proved that some such arrangement keeps every pair of its counters within about $\sqrt{2n}$ grid steps
of each other along their line, even though it has many triples in line for other reasons. So we believe that a
proof, if one exists, must use **the collision between the two arrangements that share each row**. Our hyperbola
theorem already works this way, but no tool yet reaches arrangements that follow no recipe.

**A portrait of the missing proof.** The walls we found say what a successful proof must look like, before anyone
has found it. It must use that counters are whole (with fractional counters, $2n$ fits easily). It must see past
the halfway mark. It must use both counters in each row. It must break down in a "twin" world where numbers are
replaced by polynomials with coefficients 0 and 1, because there perfect $2n$ arrangements exist on every board
we tried. And it must say nothing about the small boards where $2n$ is known to fit (every size up to 74, and
most up to 78). No tool we know meets all of these demands at once. That is the clearest explanation we can give of why the problem is still open, and it
tells the next attempt where to look.

---

## 1. The target, precisely, and where it stands

**Setting.** $[n]=\{0,\dots,n-1\}$. Points $p,q,r\in\mathbb Z^2$ are collinear iff $\det(q-p,r-p)=0$. A set
$S\subseteq[n]^2$ is *no-three-in-line* if no three distinct points of $S$ are collinear.

**Target.** There is $N$ such that for every $n\ge N$, every no-three-in-line $S\subseteq[n]^2$ has $|S|<2n$.

**In Lean** (`lean/Ouroboros/NoThreeInLine/Basic.lean`, namespace `Ouroboros.NoThree`):
```lean
def Collinear3 (p q r : ℤ × ℤ) : Prop := (q.1 - p.1) * (r.2 - p.2) = (q.2 - p.2) * (r.1 - p.1)
def NoThreeInLine {n : ℕ} (S : Finset (Fin n × Fin n)) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, ∀ r ∈ S, p ≠ q → p ≠ r → q ≠ r → ¬ Collinear3 (toZ p) (toZ q) (toZ r)
def Target : Prop := ∃ N : ℕ, ∀ n ≥ N, ∀ S : Finset (Fin n × Fin n), NoThreeInLine S → S.card < 2 * n
```
`collinear3_iff_collinear` proves that `Collinear3` agrees with Mathlib's `Collinear` over any field of
characteristic 0. **`Target` is not proved.** No theorem in the library has `Target` as its conclusion, except
`target_of_ext_deficit`, which derives it from an unproved hypothesis (§4.1).

**Status of the question at the close of the session.**

| bound | status |
|---|---|
| $\max\lvert S\rvert\ge(3/2-\varepsilon)n$ | proven (Hall–Jackson–Sudbery–Wild 1975, modular hyperbolas) |
| $\max\lvert S\rvert\ge1.505n$ | claimed (Prellberg, arXiv:2612.12629, Dec 2026, unrefereed, computer-assisted) |
| $\max\lvert S\rvert\approx(\pi/\sqrt3)n\approx1.814n$ | conjectured (Guy–Kelly 1968 as corrected by Ellmann) |
| $\max\lvert S\rvert=2n$ | attained for $n\le46$ and $n=48,50,52$ (Flammenkamp, JCTA 1992, 1998); every $n\le78$ except 75, 77 as of 29 Oct 2026 (Prellberg, arXiv:2602.07751, CP-SAT, $n\le60$; Heule and Prellberg 2026 for larger $n$, e.g. Heule $n=65$–$76$, Prellberg $n=68,74,78$; per MathWorld, re-verified by SCHOLAR T043) |
| $\max\lvert S\rvert<2n$ for infinitely many $n$ | **open**; this session did not change that |

**The rigidity (Lean).** `card_le_two_mul` gives $|S|\le2n$. `row_card_eq_two` and `col_card_eq_two` give
exactly two points in every row and column when $|S|=2n$. So a $2n$-candidate is a 0/1 matrix with two 1s per row
and per column, i.e. the union of the graphs of two permutations with disjoint graphs (V-092).

**The heuristic, made exact** (V-093, V-096, checked). For $S$ uniform among 2-regular matrices,
$$\mathbb E\,T(S)=r(n)N_3(n),\qquad N_3(n)=2\!\!\sum_{1\le a,b\le n-1}\!\!(\gcd(a,b)-1)(n-a)(n-b),$$
so $\mathbb ET=\tfrac{24}{\pi^2}n\ln n-4.70n+o(n)$, where $T$ counts collinear triples. The number of 2-regular
matrices is $e^{2n\ln n+O(n)}$. If $-\ln P(T=0)\ge(1-o(1))\mathbb ET$ (the lower-tail law, C-058), the Target
follows with room to spare: only a fraction $\pi^2/12\approx0.822$ of the Poisson strength is needed. That number
returns in §3.2.

---

## 2. What was proven

### 2.0 Summary

| result | label | Lean names (file) | notebook |
|---|---|---|---|
| $2n$-sets are 2-regular | Lean | `card_le_two_mul`, `row_card_eq_two`, `col_card_eq_two` (`Basic.lean`) | V-092 |
| E8: no affine half, $n\ge5$ | Lean | `affine_graph_has_collinear_triple`, `not_contains_affine_graph` (`TorusLine.lean`); coprime case `affine_graph_has_ap`, `not_contains_affine_graph_of_coprime` (`Affine.lean`) | V-089, V-097 |
| torus lines carry $\le2\lfloor\sqrt{2n}\rfloor$ points | Lean | `torus_line_bound`, `torus_line_card_le_vec` (`TorusLine.lean`) | V-097 |
| H0: equal-character hyperbola pairs die | Lean | `hyp_pair_of_squares`, `hyp_pair_of_neg_squares`, `hyp_pair_same_char_three_mod_four` (`Hyperbola.lean`) | V-099 |
| Theorem H, combinatorial steps | Lean | `ThmH.pair_count_le`, `ThmH.fiberA_le_two`, `ThmH.fiberD_le_two`, `ThmH.QA_le`, `ThmH.QD_le`, `ThmH.QD_eq_QA_neg`, `ThmH.QA_add_QD_le`, `ThmH.not_noThree_of_QA`, `ThmH.not_noThree_of_QA_pos` (`TheoremH.lean`) | V-102, V-103 |
| Theorem H ($T\ge(1/3-o(1))p$) | proven modulo Weil + ETK; Lean modulo `QEquidist` | `ThmH.theoremH_of_QEquidist`, `ThmH.theoremH`, `ThmH.hyp_pair_not_noThree` | C-062, V-103 |
| **Theorem H\*** (hyperbola pairs die iff $p>11$) | proven modulo Weil + Hasse, window certified; Lean modulo `WeilH`, `HasseH` for $p\ge8281$ | `Minorant.QA_effective`, `Minorant.hyp_pair_not_noThree_sharp`, `Minorant.hyp_pair_not_noThree_effective`, `Minorant.tripleCount_effective` (`Minorant.lean`) | V-106, V-110 |
| patched hyperbola pairs ($n=p$) die for $p\ge41$ | proven modulo Weil + Hasse, window checked | — | V-107 |
| $\lvert A\rvert\le M(n)+T(A)$ | Lean | `ThmH.card_le_maxNoThree_add`, `ThmH.linear_gap_implies_S` | V-103 |
| Theorem R (entropy bound for counting) | proven (2nd reader SKEPTIC) | — | V-108 |
| Lemma G (pigeonhole, $\theta=\frac12$) | proven (2nd reader SKEPTIC) | — | C-070 |
| Lemma P / W8 (one permutation, prime $n$) | proven (2nd reader SKEPTIC) | — | V-109, D-057 |
| Lemma D (doubled lattices $S(a,c)$, one half through $(0,0)$; corner diagonal) | proven (2nd reader SKEPTIC T045) | residue identities only: `work/intuitionist_T036_corner.lean` | C-072, V-111 |
| walls E2, E4 | Lean | `uniform_weight_feasible`, `lp_certificate_ge_two_mul`, `few_directions_do_not_suffice` (`Barriers.lean`) | V-092 |
| Theorem L (slice rank overpays) | Lean | `LineRank.not_two_slices`, `LineRank.lineTensor_lineH`, `LineRank.lineTensor_three_slices` (`LineRank.lean`) | V-101 |
| Extension-Deficit ladder ⇒ Target | Lean | `ext_deficit_implies_lt`, `ext_deficit_mono`, `ext_deficit_one_of_lt`, `target_of_ext_deficit` (`Extension.lean`) | V-100 |

The positive harvest is a theorem about **structured** candidates, those built by a law. §2.6 says exactly what it
does not cover.

### 2.1 Affine halves (Theorem E8) — Lean

> **Theorem E8.** For $n\ge5$ and all $a,b$, the graph $\{(x,(ax+b)\bmod n):x\in[n]\}$ contains three collinear
> points. Hence no $2n$ no-three-in-line set has an affine half.

*Proof.* If $\gcd(a,n)=1$, a Dirichlet-window pigeonhole produces a 3-term arithmetic progression inside the graph
(`affine_graph_has_ap`). For general $a$ and $n\ge9$, the graph lies on a torus line, which by §2.2 holds at most
$2\lfloor\sqrt{2n}\rfloor<n$ points of a no-three set (`two_sqrt_two_mul_lt`, `not_contains_affine_graph_large`).
For $5\le n\le16$ a kernel `decide` (`apCheck_small`) covers all $a,b$. ∎

### 2.2 Torus lines carry $O(\sqrt n)$ points — Lean

> **Torus-line bound** (SKEPTIC T015; second reader and Lean HERETIC T017). If $S\subseteq[n]^2$ is
> no-three-in-line and $\ell=\{\alpha x+\beta y\equiv c\pmod n\}$ with $\gcd(\alpha,\beta,n)=1$, then
> $|S\cap\ell|\le2(|u_1|+|u_2|)$ for every nonzero $u$ in the lattice of $\ell$, and
> $|S\cap\ell|\le2\lfloor\sqrt{2n}\rfloor$.

*Proof.* $\varphi(x,y)=u_2x-u_1y$ is constant on lines of direction $u$; the grid part of $\ell$ meets at most
$|u|_1$ such lines, each with $\le2$ points of $S$. A pigeonhole on the rotated square (Minkowski's theorem in
disguise) supplies $u$ with $|u|_1\le\sqrt{2n}$. ∎ (`torus_line_card_le_vec`, `exists_short_vector`,
`torus_line_bound`.) *Scope:* lines with cyclic quotient; non-cyclic index-$n$ lattices are not formalized.

### 2.3 Hyperbola pairs: H0 and Theorem H

**Setting.** $p$ an odd prime, grid $\{1,\dots,p-1\}^2$ (so $n=p-1$), and
$$H_k=\{(x,\langle k/x\rangle_p)\},\qquad k\in\mathbb F_p^*.$$
Each $H_k$ has one point per row and column; for $k_1\ne k_2$ the union $H_{k_1}\cup H_{k_2}$ is a genuine 2-regular
$2n$-candidate. These are the building blocks of the HJSW $1.5n$ construction. In Lean, `hyp p k` is the same set
shifted to $\{0,\dots,p-2\}^2$: `hyp p k = {(x,y) : (x+1)(y+1) ≡ k}`.

**H0 (elementary core) — Lean** (ARCHITECT T024; V-099). If $k_1,k_2$ are both squares, three points of the union
lie on $y=x$ (`hyp_pair_of_squares`). If $-k_1,-k_2$ are both squares, three lie on $x+y=p$
(`hyp_pair_of_neg_squares`). For $p\equiv3\pmod4$ this kills every pair of equal quadratic character
(`hyp_pair_same_char_three_mod_four`).

**The mirror mechanism — Lean** (SKEPTIC T018, HERETIC T027; one merged copy in `TheoremH.lean` since T035).
- *Step 1.* $H_k$ is symmetric under $x\leftrightarrow y$, so it meets each anti-diagonal $x+y=s$ in at most 2
  points (`ThmH.fiberA_le_two`), and in exactly 1 only at its fixed point on the diagonal.
- *Step 2.* Let $Q_A(k_1,k_2)=\#\{(P_1,P_2)\in H_{k_1}\times H_{k_2}: x_1+y_1=x_2+y_2\text{ in }\mathbb Z\}$
  (`ThmH.QA`), and $Q_D$ likewise with $x-y$ (`ThmH.QD`). **$Q_A>0$ already forces a collinear triple**
  (`ThmH.not_noThree_of_QA_pos`; SKEPTIC T034): a line meeting both halves carries $2+1$ points, since two
  disjoint hyperbolas cannot share the one diagonal cell where a fibre has size 1. Quantitatively,
  $Q_A+Q_D\le4T(H_{k_1}\cup H_{k_2})+4$ (`ThmH.QA_add_QD_le`).
- *Step 4.* $Q_D(k_1,k_2)=Q_A(-k_1,-k_2)$ (`ThmH.QD_eq_QA_neg`).

CRAFTSMAN's audit (V-105) shows Steps 1–2 are tight to 0.5%: all the content sits in $Q$.

**Theorem H** (SKEPTIC T018; second reading HERETIC T025; C-062). $Q_A=\tfrac23p+O(p^{5/6}\log^3p)$, hence
$T(H_{k_1}\cup H_{k_2})\ge(\tfrac13-o(1))p$. Proven on paper modulo Bombieri–Weil and Erdős–Turán–Koksma. In Lean
modulo one named hypothesis `QEquidist ε p₀` (`ThmH.theoremH_of_QEquidist`, `ThmH.theoremH`,
`ThmH.hyp_pair_not_noThree`; V-103). Its qualitative content is superseded by Theorem H\*.

### 2.4 Theorem H\*: all hyperbola pairs die beyond $p=11$

> **Theorem H\*** (SCHOLAR T032; second reading SKEPTIC T034; V-106). For an odd prime $p$, some union
> $H_{k_1}\cup H_{k_2}$ ($k_1\ne k_2\in\mathbb F_p^*$) is no-three-in-line in $\{1,\dots,p-1\}^2$ **if and only if
> $p\in\{3,5,7,11\}$**, i.e. $n\in\{2,4,6,10\}$. Moreover every pair has at least
> $\tfrac p{48}-\tfrac{49}{24}\sqrt p-\tfrac{5}{16}$ anti-diagonals, and as many diagonals, carrying $\ge3$
> points, so $T\ge\tfrac p{24}-\tfrac{49}{12}\sqrt p-\tfrac58$ (by the sharpening $L_a\ge Q_a/4$ of the patched-pairs
> paragraph below; the older $(Q_a-2)/4$ gives $-\tfrac{13}{16}$ and $-2$).

**Proof.**
1. *The curve.* $E^*=\{(x_1,y_1,x_2):x_1y_1=k_1,\ x_2(x_1+y_1-x_2)=k_2\}\subseteq\mathbb F_p^3$ parametrizes pairs
   $(P_1,P_2)\in H_{k_1}\times H_{k_2}$ whose coordinate sums agree mod $p$; $Q_A$ counts those whose integer lifts
   satisfy $1\le x_1+y_1-x_2\le p-1$. With $w=x_1(2x_2-s)$ the curve becomes
   $w^2=(x_1^2+k_1)^2-4k_2x_1^2$, a squarefree quartic, so the smooth model has genus 1 for every pair; the four
   points over $x_1=0,\infty$ are rational and unramified.
2. *Poles.* $f_h=h_1x_1+h_2y_1+h_3x_2$ has at most four simple rational poles, with leading coefficients
   $h_1+h_3,\ h_1,\ k_1(h_2+h_3),\ k_1h_2$; so $f_h$ is non-constant iff $h\ne0$.
3. *Weil and Hasse* (**cited**; the Skeptic read the statement in the source: R. Blache, "Lifts of points on curves
   and exponential sums", arXiv:math/0202206 (2002/03), Thm 3.1, which is E. Bombieri's bound, Amer. J. Math. 88
   (1966), with explicit constant): $|S_h|=|\sum_{E^*}e_p(f_h)|\le8\sqrt p$ for $h\ne0$, and
   $|E^*|\ge p-3-2\sqrt p$.
4. *Discrete Fejér minorant* (replaces ETK). $w=\mathbf 1_A*\mathbf 1_{-A}/|A|$ on $(\mathbb Z/p)^3$, with $A$ a
   box-like kernel of size $(2N^3+N)/3$ centred inside $Q_A$'s region, satisfies $0\le w\le\mathbf 1_{R_p}$,
   with no wrap-around, and $|\hat w|$ summing to 1. Hence $Q_A\ge\frac p{12}-\frac{49}6\sqrt p-\frac54$.
   This is $>2$ for $p\ge9689$ and $>0$ for $p\ge9634$ (keeping the dropped term gives $\frac p{12}-\frac{15}2\sqrt p-\frac54+O(p^{-1/2})$).
5. *The window* $5\le p\le9697$ (**checked by two independent programs**).
   - `work/scholar_T027_window.c` (`.out`): over all $1.72\cdot10^{10}$ pairs, a 3-point line of slope $\pm1$ is
     found except for 12 pairs, all with $p\le19$.
   - `work/skeptic_T033_window.c` (`.out`): different method (bitsets of occupied $x+y$ and $x-y$, diagonals
     computed directly, criterion $Q>0$), every 1000th witness recounted point by point (17 176 007 recounts, 0
     failures). The survivor list is identical (`diff` empty).
   - The 12 survivors, by brute force over all slopes (`work/scholar_T027_smallp.py`, `.out`; and all pairs for
     $p\le23$ in `work/skeptic_T033_effaudit.py`, `.out`): no-three pairs exist exactly at $p=5$ (3 pairs), $p=7$
     (2), $p=11$ (1). At $p=3$ the union is the whole $2\times2$ grid.
   - A third program, over all slopes and all pairs for $p\le457$, agrees: `work/craftsman_T027_hyplines.c`
     (V-105). ∎

**The Fourier chain was brute-forced** (`work/skeptic_T033_effaudit.py`, `.out`): at $p=13,17,23,29$, $w$ built
explicitly; support, positivity, Fourier expansion to $10^{-6}$, $\sum_{E^*}w\le Q$ and the final inequality all
pass.

**What exactly Lean verified** (HERETIC T035; `lean/Ouroboros/NoThreeInLine/Minorant.lean`, namespace
`Ouroboros.NoThree.Minorant`; V-110). Two **named hypotheses**, which are `def`s (propositions), not axioms, about
one explicit curve:
```lean
def curveE (p : ℕ) [NeZero p] (k₁ k₂ : ZMod p) : Finset (G p) :=        -- G p = (ZMod p)³
  Finset.univ.filter (fun P => P.1 * P.2.1 = k₁ ∧ P.2.2 * (P.1 + P.2.1 - P.2.2) = k₂)
def WeilH (p : ℕ) [NeZero p] (k₁ k₂ : ZMod p) : Prop :=
  ∀ h : ZMod p × ZMod p × ZMod p, h ≠ 0 →
    ‖∑ P ∈ curveE p k₁ k₂, (ZMod.stdAddChar (h.1 * P.1 + h.2.1 * P.2.1 + h.2.2 * P.2.2) : ℂ)‖ ≤ 8 * Real.sqrt p
def HasseH (p : ℕ) [NeZero p] (k₁ k₂ : ZMod p) : Prop :=
  (p : ℝ) - 3 - 2 * Real.sqrt p ≤ (curveE p k₁ k₂).card
```
Proved with no hypotheses: orthogonality (`sum_e_dot`), the Fourier identity (`key_identity`), Parseval
(`parseval`), the minorant (`minorant`, `minorant_good`), the kernel count (`card_box`, `card_Aker`), no
wrap-around (`good_region`, `good_vals`), and the injection of covered points into $Q_A$ (`card_good_le_QA`).
The conclusions:
```lean
theorem QA_effective {p : ℕ} [Fact p.Prime] (hp2 : p ≠ 2) {k₁ k₂ : ZMod p}
    (hW : WeilH p k₁ k₂) (hH : HasseH p k₁ k₂) :
    ((p:ℝ) - 4)^3 * ((p:ℝ) - 3 + 6 * √p) - 96 * √p * (p:ℝ)^3 ≤ 12 * (p:ℝ)^3 * (ThmH.QA p k₁ k₂ : ℝ)
theorem hyp_pair_not_noThree_sharp {p : ℕ} [Fact p.Prime] (hp0 : 8281 ≤ p) {k₁ k₂ : ZMod p}
    (hne : k₁ ≠ k₂) (hW : WeilH p k₁ k₂) (hH : HasseH p k₁ k₂) :
    0 < ThmH.QA p k₁ k₂ ∧ ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂)
theorem hyp_pair_not_noThree_effective ... (hp0 : 9689 ≤ p) ... : 2 < ThmH.QA p k₁ k₂ ∧ ¬ NoThreeInLine (...)
theorem tripleCount_effective ... (hW : WeilH p k₁ k₂) (hH : HasseH p k₁ k₂)
    (hW' : WeilH p (-k₁) (-k₂)) (hH' : HasseH p (-k₁) (-k₂)) : ... -- T(S) ≳ p/24 - 4√p
```

**So, exactly, for Theorem H\*:**
- **Assumed, not proved anywhere in the library:** `WeilH p k₁ k₂` and `HasseH p k₁ k₂`, which are the
  Bombieri–Weil bound and the Hasse bound specialised to `curveE`. Mathlib has neither the Hasse bound nor the
  Riemann hypothesis for curves. They hold for $k_1,k_2\ne0$, $k_1\ne k_2$. For $k_i=0$ the curve is reducible
  and `WeilH` fails; this is harmless, since `hyp p 0 = ∅`.
- **Proved in Lean from those two:** every prime $p\ge8281=91^2$ (`hyp_pair_not_noThree_sharp`, via
  $Q_A>0$) and every prime $p\ge9689$ (`hyp_pair_not_noThree_effective`, via $Q_A>2$): no pair is no-three-in-line.
- **Not in Lean:** the primes $p<8281$, and the "if" direction at $p=5,7,11$. These rest on the window
  computation certified by two independent programs (step 5), which covers $5\le p\le9697$.
- **Sanity check of the hypotheses as stated in Lean** (`work/heretic_T035_hypcheck.py`, `.out`; 3-D FFT, 40
  pairs per prime, $p\le101$): $\max|S_h|/\sqrt p=5.87\le8$, minimum Hasse slack $0.56\ge0$.
- **Confirmed in the stand-behind round** (proven on paper by HERETIC T041; independently SCHOLAR T043):
  `curveE` is the affine $E^*$ of step 1. Since $k_1\ne0$ forces $x_1\ne0$, the map
  $(x_1,x_2)\mapsto(x_1,\,w=x_1(2x_2-s))$ is a bijection onto the $w$-model minus the 4 rational points over
  $x_1=0,\infty$, so $|E^*|=\#E(\mathbb F_p)-4\ge p-3-2\sqrt p$, which is `HasseH`. If $f_h$ has $d\ge2$ simple
  poles among those 4 points, Bombieri gives $2d\sqrt p$ on the curve minus the poles, and the $4-d$ excluded
  non-poles add at most $4-d$; since $2d\sqrt p+4-d\le8\sqrt p$, this is `WeilH`. ($d\ge2$ is automatic: a
  genus-1 curve has no function with a single simple pole.) **Formal check (SKEPTIC T045):** the statements of
  `curveE`, `WeilH`, `HasseH`, `QA_effective`, `hyp_pair_not_noThree_sharp`, `hyp_pair_not_noThree_effective` and
  `tripleCount_effective` were re-printed from the built library and read against steps 1–3 and Blache Thm 3.1;
  axioms `[propext, Classical.choice, Quot.sound]` (`work/skeptic_T045_final.lean`). `WeilH` and `HasseH` were
  also checked exactly as defined for **every** pair $k_1\ne k_2\in\mathbb F_p^*$ at all primes $5\le p\le41$
  (`work/skeptic_T045_weilcheck.py`, `.out`): $\max|S_h|/\sqrt p\le5.42$, Hasse slack $\ge0.72$, no failure. This is
  a sanity check of the Lean definitions (no off-by-one, no wrong character), not evidence at $p\ge8281$; there,
  the hypotheses hold because they are exactly the cited theorems specialised to $E^*$.

Headline wording, as agreed with the Skeptic: *Theorem H\* is proven modulo Weil and Hasse (statements read in
the source); the window is certified by two independent programs; Lean checks everything else, for $p\ge8281$.*

**Patched pairs, $n=p$** (SKEPTIC T034; V-107). Deleting 2 points of $H_{k_1}\cup H_{k_2}$ kills at most one
anti-diagonal and one diagonal each, so $\ge5$ shared $\pm1$ lines force a triple in *every* 2-regular completion
on $\{0..p-1\}^2$. By the sharpening $L_a\ge Q_a/4$ and Theorem H\*, this holds for $p\ge9883$; the window
$41\le p\le9900$ is checked (`work/skeptic_T033_window5.c`, `.out`). So SCHOLAR T019's patched sets are never
no-three for $p\ge41$. Not in Lean.

**Novelty** (SCHOLAR T032). Partially known: the symmetry pairing and the overloading of slope-$\pm1$ lines *on
average* are in Kovács–Nagy–Szabó (arXiv:2508.07632, Lemma 2.5, Table 4.1). Apparently new: the worst-case
statement for every pair, H0, and the observation that hyperbola pairs are exactly 2-regular $2n$-candidates that
all die beyond $p=11$.

**Size of the truth** (checked, V-105, $p\le457$). The true worst case is about $0.76\,p\ln p-2.1p$ bad lines,
of random order, and about 88% of them have slopes other than $\pm1$. Theorem H\* proves a small, fully explicit
part of the truth.

### 2.5 Other proven statements

- **$|A|\le M(n)+T(A)$** (SKEPTIC T018; Lean `ThmH.card_le_maxNoThree_add`, `ThmH.linear_gap_implies_S`; V-103),
  with $M(n)$ the maximum size of a no-three set (`ThmH.maxNoThree`).
- **Theorem R** (VISIONARY T029; proven, second reader SKEPTIC T034, step 5 included; V-108). With $Z(n)$ the
  number of no-three $2n$-sets,
  $$\ln Z(n)\le2\sum_i\ln\Big(2+\tfrac1n\max_SW_{c_i}(S)\Big),\qquad W_c(S)=\sum_{x\notin S}e^{-c\,\sigma_S(x)},$$
  where $\sigma_S(x)$ counts non-horizontal secants of $S$ through $x$. Proof: chain rule along a random row order;
  the secant multigraph at $x$ has maximum degree 2 and a matching of size $\ge\sigma/3$; negative association of
  uniform-subset indicators (Joag-Dev–Proschan); Jensen. Corollary: a cold-cell bound
  $\#\{x:\sigma_S(x)<\delta\ln n\}\le n^{2-\beta}$ gives $\ln Z\le(2-c)n\ln n$ (H-count, C-061), a counting
  theorem, not the Target. *Wording (SKEPTIC T034):* "the entropy route saves $\Theta(n\ln n)$ iff
  $W_c\le n^{2-\beta}$" is true of the Jensen-ed bound only, not of $\sum_i\mathbb E\ln\binom{U_i}2$ itself; and
  the matching Harris lower bound is for Bernoulli reveals, not uniform $k$-subsets, so the two sides of the
  sandwich live in slightly different models. Proven barrier: mean plus energy bounds reach at most a saving of
  $n\ln\ln n$.
  *Method and novelty* (SCHOLAR T043): partially known. The method is the entropy method of Radhakrishnan and
  Linial–Luria with a random order, as in Simkin's $n$-queens upper bound (arXiv:2107.13460); the secant-field
  statement is apparently new. Negative association of uniform $k$-subsets: Joag-Dev–Proschan 1983,
  Dubhashi–Ranjan 1998, machine-checked in the AFP entry *Negative Association* (Karayel 2025).
- **Lemma G** (INTUITIONIST T031; re-derived by SKEPTIC T034). If $3d^2<2n$, every 2-regular $S$ has a non-axis
  pair with $d\mid\gcd(\Delta x,\Delta y)$ (pigeonhole on residue classes mod $d$). For a permutation the
  condition is $d^2<n$, since there are no axis pairs. This is the $\theta=\tfrac12$ of §3.2.
- **Lemma P** (INTUITIONIST T031; second reader SKEPTIC T034, sharpened; V-109). For prime $p$, let
  $\Lambda_a=\{(u,v)\in\mathbb Z^2:v\equiv au\pmod p\}$, with $\lambda_1$ its shortest nonzero vector in the sup
  norm, and take the graph of $x\mapsto ax\bmod p$ over $x\in\{0,\dots,p-1\}$. Every pair of the graph has
  $\gcd\le(p-1)/\lambda_1(\Lambda_a)$, and some $a$ has $\lambda_1\ge t+1$ whenever $t(2t+1)<p-1$ (a sup-norm
  count). Hence $\min_a\max\gcd\le\sqrt{2p}+O(1)$. Checked exactly (`work/skeptic_T033_lemmaP.py`, `.out`):
  $\min_a\max\gcd=\lfloor\sqrt{p-1}\rfloor$ at $p=31,61,101,127$. *Novelty* (SCHOLAR T043): partially known.
  That $\lambda_1\asymp\sqrt p$ for good $a$ is classical (good lattice points, Korobov/Hlawka); Hermite's
  $\gamma_2$ gives $\lambda_1\le(4/3)^{1/4}\sqrt p$. The gcd form and its pairing with Lemma G are apparently new.
- **C-063(b)** (SKEPTIC T018, repaired T028; second reader INTUITIONIST T031). If every $2n$-subset spans
  $\ge cn$ collinear triples, then $M(n)\le2n-\frac c9\sqrt n$. The "$n/\log n$" version is withdrawn.
- **Lemma D, doubled lattices** (INTUITIONIST T036; paper proof, second reader SKEPTIC T045; C-072, V-111). Two
  disjoint affine permutations $x\mapsto ax+b$, $x\mapsto a'x+b'$ of $\mathbb Z/p$ are parallel, $a'=a$ (Lean
  residue identity `parallel`, stated with $b=0$). Lemma D is about the *doubled lattices*
  $S(a,c)=\{(x,ax)\}\cup\{(x,ax+c)\}$, $x\in\{0,\dots,p-1\}$, whose first half passes through the corner $(0,0)$.
  *Scope (SKEPTIC T045):* this normalization is not without loss of generality. A cyclic shift $y\mapsto y+b$ is
  not a symmetry of the box and changes integer gcds; for general parallel pairs
  $\{ax+b\}\cup\{ax+b+c\}$ the exhaustive worst case is smaller (14 against 17 at $p=61$, 15 against 18 at $p=71$;
  `work/skeptic_T045_offset.c`, `.out`), and Lemma D says nothing about $b\ne0$. Within $S(a,c)$: $a\notin\{0,\pm1\}$,
  $c\ne0$, and $X(a,c)$ is the largest gcd over non-axis cross pairs. With
  $x_0=c/(1-a)\bmod p$, the cross pair $(0,0),(x_0,x_0)$ has gcd $x_0$; if $x_0>c$, the second corner pair
  $(p-x_0,\,c-x_0+p)$, $(0,c)$ has gcd $p-x_0$, so $X\ge\max(x_0,p-x_0)\ge p/2$. Since $x_0$ determines $c$, at
  most $(p-3)(G-1)$ pairs $(a,c)$ have all cross gcds $<G$. The residue identities `corner_diag`, `corner_diag2`,
  `parallel` are in `work/intuitionist_T036_corner.lean` (compiled, standard axioms; not in the library); the step
  to integer points is on paper. *Second reading* (SKEPTIC T045): both corner pairs and the count are correct
  (with $c$ and $x_0$ read in $[1,p-1]$, $x_0\ne c$ since $a\ne0$, and $x_0\le G-1$ for at most $G-1$ values of $c$
  per $a$); checked exhaustively for every $a\in[2,p-2]$, $c\ne0$, $p\le71$: $X\ge x_0$, and $X\ge p-x_0$ when
  $x_0>c$, with no violation (`work/skeptic_T045_offset.c`, `.out`, which also reproduces the $X_{\min}$ of T036 for
  $p\le71$). *Novelty* (SCHOLAR T043): apparently new, elementary; the `parallel` step is standard.
- **$\mathbb Z$-Faber identity** (SCHOLAR T019, proven). For any finite family $F$ of grid lines,
  $\sum_\ell\binom{\mu_\ell-1}2=\#\{\ell:\ell\cap S\ne\varnothing\}-\sum_P\deg_FP+\#\{\text{pairs of }S\text{ on
  }F\text{-lines}\}$. So the Target is a $\mathbb Z$-Kakeya statement.

### 2.6 What §2 does not say: the transport gap

E8, H0 and Theorems H/H\* all use a **law of each half**: translation for affine maps, the $x\leftrightarrow y$
symmetry for hyperbolas. The law puts *pairs* of one half on prescribed lines, and the cross pairs then complete
triples. A general $2n$-set has no law. Nothing in this report transports "a law forces cross pairs onto common
lines" to lawless sets, and that transport is the whole Target. Theorem H\* is therefore not half a proof. It is a
complete proof for a natural infinite class, and the one mechanism on the table that forces triples at the top
scales (§3.2(c)).

---

## 3. The walls

### 3.1 Each wall, with its proof or check

| wall | statement | status |
|---|---|---|
| **E2**, LP | the weight $2/n$ on every cell is feasible with total $2n$; no LP-dual certificate beats $2n$; any argument linear in $S$ with fixed weights fails | **Lean** (`uniform_weight_feasible`, `lp_certificate_ge_two_mul`, `Barriers.lean`); D-040 |
| **E3**, generic reals | with generic real coordinates every 2-regular pattern is free of collinear triples (a nonzero determinant polynomial); a proof must use that the coordinates are an integer progression | proven (SKEPTIC); D-042 |
| **E4**, few directions | for prime $p$ and any set $D$ of at most $p-2$ directions there are $2p$ points in the $p\times p$ grid with no three on a line whose direction is in $D$ | **Lean** (`few_directions_do_not_suffice`); D-041 |
| **B5**, marginals | dropping the exact two-per-row marginals costs only $e^{-O(n)}$; a probabilistic proof must keep them | proven (SKEPTIC T015) |
| pair statistics | random 2-regular sets match solutions in every pair statistic to lower order | believed, with evidence (C-055) |
| **F2**, chained counting | row-by-row entropy or Bregman bounds are $\ge1$ whenever one solution exists | proven; D-051 |
| **W6**, one modulus | hyperbola pairs satisfy every single-modulus torus cap, yet their triples are integer triples | checked; D-054 |
| **W7**, the characteristic-2 twin | in $\mathbb F_2[t]$, $2n$-sets exist for $n=4,8,16,32,64$; every one found is additively structured (energy $\ge0.625\lvert S\rvert^3$, against 0.10 for random sets), and at $n=32,64$ some are affine subspaces; an argument valid verbatim there fails | checked (VISIONARY T023, CRAFTSMAN T026) |
| Theorem L, slice rank | the Lemma-H tensor method pays 3 per line for a truth of 2; the row tensor gives $3n$ (paper) | **Lean** (`LineRank.not_two_slices`); D-056 |
| **W8**, one permutation (prime $n$) | Lemma P: some lattice permutation has every pair gcd $\le\sqrt{2p}+O(1)$, while Lemma G forces $\approx\sqrt n$; the pair channel of one half closes at exactly $\sqrt n$ | proven for **prime $n$** (V-109); D-057 |

**Notes on W7 and the characteristic-3 twin** (VISIONARY T037; this replaces earlier wording). In odd
characteristic, as in $\mathbb Z$, a 3-term progression is collinear, and the $\mathbb F_3[t]$ twin has no
$2n$-set at $n=3$ and $n=9$ (V-104; two independent exhaustive checks). **This is not evidence that
characteristic 3 kills the twin.** The $n=9$ death is a small-dimensional accident: a $2n$ twin set is a cap in
$AG(2k,3)$ meeting every coset of four complementary $k$-dimensional subspaces in exactly 2 points; at $k=2$ it
needs an 18-point cap in $AG(4,3)$, whose maximum cap is 20, and SAT shows that no such cap exists even with three
of the four families (checked; `work/visionary_T036_relax.py`, `.out`). At $k=3$ ($n=27$) the same relaxation is
satisfiable (witness `work/visionary_T036_k3_4dir_neg.npy`; audited by `work/visionary_T036_check.py`: 0 affine
3-APs, but 70 collinear triples, all on lines with degree-1 directions). The full $n=27$ twin is open (timeouts at
900 s and 400 s). **C-067 for $k\ge3$ is genuinely open, about evenly balanced.** W7 is therefore a statement
about characteristic 2 only.

**Notes on W8** (SKEPTIC T034). Lemma P needs $\mathbb Z^2/\Lambda\cong\mathbb Z/p$; for composite $n$ a
permutation with all pair gcds $O(\sqrt n)$ is believed, not proven. The *meta-reading* ("any argument that
applies to one half is capped at $\sqrt n$") is a heuristic about methods, not a theorem: the lattice
permutation has $\gtrsim n^2$ collinear triples, so W8 constrains only arguments that ignore collinearity inside a
half.

### 3.2 One number: the tools reach half the scales; the problem needs $\pi^2/12$

Collinear triples are spread *log-uniformly* over scales, whether the scale is the height of the primitive
direction (VISIONARY T004, T029) or the gcd of the triple's outer pair (INTUITIONIST T031,
`work/intuitionist_T027_gledger.py`): the share $F(\theta)$ of $\mathbb ET$ at scales $\le n^\theta$ satisfies
$F(\theta)\approx\theta$ (checked to $n=3000$). The Guy–Kelly margin needs a fraction $\pi^2/12\approx0.822$ of
$\mathbb ET$ (heuristic, F3). Every forcing tool we have stops at $\theta=\tfrac12$:

| tool | how far it forces |
|---|---|
| P2: pigeonhole on gcd classes (CRAFTSMAN, V-095) | moduli $d\le\sqrt{2n}$ |
| Lemma G (INTUITIONIST T031) | $3d^2<2n$ |
| collinearity mod $q$ (INTUITIONIST T022) | half the log-range of the determinants |
| adelic product formula (SCHOLAR T019) | primes $<2n$, half the log-mass |
| torus-line bound, E4 (Minkowski) | heights $\lesssim\sqrt{2n}$ |
| Weil/Kloosterman count of cross gcds in doubled lattices (INTUITIONIST T036) | $G<\sqrt p/\mathrm{polylog}$ |

**(a) Why $\tfrac12$** (believed as a principle). A forcing argument forces only where the classes are fewer than
the points, and $|S|\approx2\sqrt{\#\text{cells}}$.

**(b) The wall is exact for one permutation** (proven, prime $n$; W8). Pigeonhole and Minkowski are the same
statement read in two directions.

**(c) The second permutation carries the top scales** (proven for all but a fraction $\approx G/p$ of doubled
lattices $S(a,c)$, i.e. with one half through the corner $(0,0)$; worst case checked for $p\le809$; general
offsets $b\ne0$ not covered, see §2.5).
- Doubled lattices (INTUITIONIST T036): for all but a fraction $\approx G/p$ of them, a cross pair has gcd $\ge G$
  (Lemma D, $\theta=1$). The worst case is $X_{\min}=17,24,42,60,74,74,127,155,165$ at
  $p=61,101,151,211,307,401,503,701,809$, i.e. $0.18p$–$0.29p$ (checked, `work/intuitionist_T036_exactX.c`,
  `.out`, validated against brute force `work/intuitionist_T036_double2.c`). A worst-case proof beyond $\sqrt p$
  meets the Weil/Kloosterman threshold, which is W8 in dual form; energy bounds cannot pass it (§5, item 1).
- Hyperbolas, single or paired, have max gcd $\approx0.9p$ (checked, `work/intuitionist_T027_hypgcd.py`).
- The only theorem that forces triples at the top scales, Theorem H\*, does it through cross pairs between the
  two halves.
- *Caveat:* doubled lattices are full of triples inside each half. They are a laboratory for the gcd ledger, not
  for the Target.

**(d) The data cannot decide.** On annealed (not proven optimal) minimizers of $\Phi$ at $n=32,48,64$, the
adversary empties 92–98% of the upper half of the scale range while lowering the lower half by only 20–26%
(`work/intuitionist_T027_phisplit.py`; numbers in transcript T031 §3.4, no saved `.out`). The
first-moment prediction separates from $\sqrt{2n}$ only near $n\approx500$, out of reach of every search.

**The spine** (adopted T033, refined at T038).

> Every forcing tool that applies to sets without a law sees only the scales up to $\sqrt n$, which is half of
> them, and for the pairs of a single permutation of prime size this is exact, up to the factor $\sqrt2$. The problem needs about four-fifths of the scales. Whatever closes the gap
> must come from the **cross pairs between the two permutations of a $2n$-set**, and it must use something the
> characteristic-2 twin lacks: the order of $\mathbb Z$, or the collinearity of 3-term progressions.

T024's "the extra must be archimedean" was retracted at T033, because Minkowski (the archimedean tool) helps the
adversary on one half (W8). The T036 corner mechanism uses the order and the boundary of the box, which fits the
spine. Whether characteristic 3 alone could suffice is open (C-067), and the spine does not claim it.

### 3.3 Portrait of the missing proof (necessary conditions)

Reasoning backwards from the walls, a proof of the Target must:
1. use integrality (E2) and the exact marginals (B5), not only the order type (E3);
2. force coincidences at scales beyond $n^{1/2+\delta}$ (§3.2), which no single modulus provides (W6);
3. use the second point of each row, i.e. the cross pairs (W8);
4. fail in $\mathbb F_2[t]$ (W7);
5. be blind to every $n\le78$, where $2n$-sets exist (the staircase of §4.2 and D-053 suggest nothing computable
   sees the growth);
6. not be a chained counting bound (F2), nor a slice-rank certificate (Theorem L, D-056).

No tool on the table meets 2, 3 and 4 at once for lawless sets.

---

## 4. Reformulations, evidence, dead ends

### 4.1 Reformulations (each a correct statement, none a proof)

- **Extension-Deficit ladder** (ARCHITECT T020; Lean `Extension.lean`, V-100). `ExtDeficit n k`: every no-three
  $A$ with $|A|+k=2n$ has fewer than $k$ free cells. It implies no $2n$-set at $n$ (`ext_deficit_implies_lt`), is
  monotone in $k$ (`ext_deficit_mono`), is equivalent to the Target's instance at $k=1$
  (`ext_deficit_one_of_lt`), and `target_of_ext_deficit` closes the loop. The lemma $X(\kappa)$ (C-064) is
  **false by computation at $\kappa=\frac12$** at $n=40,80,120,160$ (annealed counterexamples, surplus
  $+48..+109$; not proven false for all large $n$; D-053); at $\kappa=\frac14$ no search we can run
  decides it; its finite-plane analogue is false (Segre: near-complete arcs refill). Kept as a ladder, not a route.
- **The S-sandwich** (C-063). $S_c$: every $2n$-subset spans $\ge cn$ collinear triples. (a) is Lean (§2.5);
  (b) $S_c\Rightarrow M(n)\le2n-\frac c9\sqrt n$. $S$ is a growing-gap theorem, strictly stronger than the Target.
- **Lemma H, slice rank** (INTUITIONIST T022): the $SR$ end of the chain $\alpha\le Q\le GR\le SR$; here
  $Q\le GR\le SR$ is Kopparty–Moshkovitz–Zuiddam (Discrete Analysis 2023, arXiv:2002.09472) and $\alpha\le Q$ is
  standard. Theorem L shows it overpays on every line; Theorem L is apparently new (SCHOLAR T043, low-strength
  search: KMZ and the slice-rank/cap-set line only).
- **Counting form, Theorem R** (§2.5; C-068). Reduces H-count to an exponential moment of the secant field of one
  set (with the wording caveat of §2.5).
- **Large-gcd toy** (INTUITIONIST T031; C-070): every 2-regular $S$ has a non-axis pair with
  $\gcd\ge n^{1/2+\delta}$. The pure-pair form of requirement 2 of §3.3; false for permutations of prime size
  (W8). Neither
  necessary nor sufficient for the Target.
- **Twin as a 2-plex cap** (VISIONARY T037, proven): a $2n$ set in the $\mathbb F_3[t]$ box is a cap in
  $AG(2k,3)$ that is a 2-plex in the Cayley table of $\mathbb F_3^k$; $GL_2(\mathbb F_3)$ permutes the four
  constant-slope families as $S_4$.

### 4.2 Evidence (checked, not proof)

- **Tails.** $\rho(n)=-\ln P(T=0)/\mathbb ET=1.07$–$1.13$ for $7\le n\le20$ (2-regular, V-096), against
  $0.985$–$0.999$ for permutations at $9\le n\le17$ (V-098, computational; audited by SKEPTIC T018, with
  $n=11..17$ resting on OEIS values not recomputed). The thin tail is specific to two points per row, in line
  with W8.
- **Staircase** (C-069; `work/craftsman_T017_plusbb.c`, `.out`). In the doubly mirror-symmetric class, the exact
  $\min T_+$ is 0 at $n=10$, 4 at 12, 8 for $14\le n\le30$, 12 at 32, and between 12 and 20 at 34 (the lower
  bound from `work/craftsman_T027_plusbb34.out`). Checked by one program, with a brute-force cross-check for
  $n=4..20$ (`work/craftsman_T017_plusexh.c`, `_plusexh20.out`); **the Skeptic's audit of the branch-and-bound
  was not done before the close.**
- **Cold cells** (VISIONARY T029, `work/visionary_T027_coldcells.py`). On Flammenkamp's solutions the fraction of
  cells with $\sigma<\frac12\ln n$ falls like $n^{-3.7}$ between $n=16$ and $40$, against $n^{-1.9}$ for random
  sets; no cold rows at any $n\le52$; coldness factorizes over dyadic direction heights (ratio $0.98$–$1.006$).
- **Energy** (D-052; `work/architect_T024_energy.py`). Integer solutions are unstructured ($E/|S|^3\approx1.25\times$
  random, decaying like $2/n$). The $\mathbb F_2[t]$ survivors are additively structured, and some are subspaces.
- **Mirror class** (ort1, reflection in a central axis parallel to a side; C-054 = Flammenkamp's Conjecture III,
  open). Odd $n$ is impossible by row/column rigidity alone (Lean, `work/intuitionist_open_mirror_odd.lean`,
  `mirror_forces_even`; not in the library). An independent exhaustive DFS (`work/intuitionist_T013_fold_dfs.c`;
  V-094, audited by SKEPTIC T015) finds that for even $n\le26$ solutions exist only at $n=2,4,8,10,26$, with
  exactly one at 26 up to reversal. First moment: the one-mirror class is near-critical (the ratio crosses 1 near
  $n\approx62$), while the two-mirror '+' class is supercritical (C-057, the class of the staircase).
- **Hyperbola class** (V-105): exhaustive for $p\le457$, as in §2.4.
- **Doubled lattices** (C-072): $X_{\min}(p)=17,24,42,60,74,74,127,155,165$ at
  $p=61,101,151,211,307,401,503,701,809$, i.e. $0.18p$–$0.29p$ (`work/intuitionist_T036_exactX.out`); the
  difference-only version is $\approx0.65\,p/\ln p$ to $p=1601$ (`work/intuitionist_T036_rays.c`), with an
  $\operatorname{lcm}(1..K)\lesssim p$ mechanism.
- **$\mathbb F_3[t]$ twin relaxations** (VISIONARY T037): UNSAT at $n=9$ already for cap + three families;
  SAT at $n=27$ for cap + all four families; full $n=27$ undecided.

### 4.3 Dead ends (with why; full text in `notebook/dead_ends.md`)

| id | approach | why it fails |
|---|---|---|
| D-040 | linear arguments with fixed weights (LP, double counting, moments) | E2: weight $2/n$ is feasible (Lean) |
| D-041 | lines of bounded or short slope only | E4 (Lean) |
| D-042 | order type, pure combinatorics | E3 |
| D-043 | reduction mod $p$, torus arcs | integer lines are pieces of modular lines; a no-three set can be the union of two full modular lines |
| D-044 | hyperbola pairs as a counter-track | now a theorem: they die beyond $p=11$ (V-106) |
| D-045 | residue-class pair functionals | every residue statistic of solutions matches the max-entropy 2-regular ensemble |
| D-046 / D-047 | mirror-class conjecture, mod-4 and AP-only colourings | one-mirror (ort1) solutions exist at $n=26,28$, and the stated first-moment reason was a counting bug (exact ratio $0.84$–$0.95$, near-critical); the AP-only relaxation is satisfiable for every even $n\le30$ |
| D-048 | per-band structure/randomness dichotomy | the structured branch is empty in the data |
| D-049 | shadow-zero route | needs $\Phi\ge0.822\,\mathbb E\Phi$; pigeonhole forces only $\to\tfrac12\mathbb E\Phi$ (V-095; $0.30,0.36,0.40,0.45$ at $n=16,32,64,1024$; the coefficient $6/\pi^2$ is the $c$ in $\Phi\ge c\,n^2\ln n$), and annealed 2-regular sets reach $0.45$–$0.67\,\mathbb E\Phi$ ($n=16..80$) |
| D-050 | lower-tail or container theorems | they reduce to $S$, which is stronger than the Target |
| D-051 | chained counting (F2) | bounds $\ge1$ whenever one solution exists |
| D-052 | energy split as a reduction | the structured part covers a negligible class: solutions are unstructured |
| D-053 | $X(\tfrac12)$ | false by computation at $n=40,80,120,160$; not proven false for all large $n$ |
| D-054 | single-modulus Kakeya lift (W6) | hyperbola pairs pass every single-modulus cap |
| D-055 | switching, hyperoval parity | solutions are isolated under 2-switches; the hyperoval lift only gives $2n$ |
| D-056 | slice rank / Lemma H | Theorem L (Lean): pays 3 per line for 2 |
| D-057 | one-permutation pair forcing beyond $\sqrt n$ (prime $n$) | W8, Lemma P (V-109) |

---

## 5. Next attacks

1. **Doubled lattices in the worst case** (C-072). Prove $X(a,c)\ge c_0p/\ln p$ for every $(a,c)$. The obstruction is
   the $\sqrt p$ threshold of Kloosterman counting. The way past it is that $r(B_K)$ is a two-dimensional
   progression: what is needed is a statement that no short 2-D progression lies inside the reciprocal set of an
   interval of density $1/\ln p$. Energy bounds (Bourgain–Garaev 2014, arXiv:1211.4184) cannot see a single such
   progression. Box-concentration bounds for $xy\equiv\lambda$ (Cilleruelo–Garaev 2011, arXiv:1007.1526) cover only
   small balanced boxes. Garaev–Shparlinski (arXiv:2304.07953) show that the inverses of $1..(\log p)^A$ can
   concentrate for special $p$, by the same smooth-number structure as the $\operatorname{lcm}(1..K)\lesssim p$
   mechanism of §4.2; so the difference-only bound $p/\ln p$ is likely sharp, and the $cp$ form needs the corners
   (Lemma D). The statement of C-072 is apparently new (SCHOLAR T043). This is the first test of "cross pairs carry
   the top scales" as a theorem.
2. **Close Theorem H\* in Lean.** `HasseH` is the cheaper hypothesis: Manin's elementary proof or a Stepanov-type
   proof is formalizable in principle, over several sessions. `WeilH` (RH for Artin–Schreier covers of a genus-1
   curve) is the hard core. The window $p<8281$ could become a Lean-checked certificate by a verified
   enumeration.
3. **The $\mathbb F_3[t]$ twin at $n=27$** (C-067). A longer SAT run of the full twin, seeded with the $S=-S$
   restriction that found the four-family witness. A SAT answer refutes C-067; an UNSAT answer would be the first
   Target-type theorem without order. Kill test of the middle-scale analogy (VISIONARY T037): at $k=4$ ($n=81$),
   cap plus the four families only should be SAT. Lean target: an LRAT-certified proof that no cap of $AG(4,3)$
   with $\le2$ points per coset of three complementary planes has 18 points.
4. **H-count via octave decoupling** (C-068): a large-sieve inequality for the forms $\phi_v(x)=v_2x-v_1y$,
   $|v|\le H$, plus a per-octave coverage bound, fed into Theorem R.
5. **The Large-gcd toy** (C-070) at $n\approx500$, with lattice-seeded searches.
6. **Theorem H for higher-degree halves** (rational functions of degree $d$), reusing `ThmH.pair_count_le` and
   the `Minorant` chain.
7. **Audits left open:** the Skeptic's audit of the staircase branch-and-bound (C-069); W8 for composite $n$;
   Lemma D for doubled lattices with general offset, $\{ax+b\}\cup\{ax+b+c\}$, $b\ne0$ (§2.5). (Lemma D itself was
   second-read at T045.)
8. **The real thing:** a forcing argument that reaches scale $n^{0.83}$ through cross pairs and is false in
   $\mathbb F_2[t]$. We do not know one.

---

## 6. Lean ledger and file index

**Library** `lean/Ouroboros/NoThreeInLine/` (aggregator `lean/Ouroboros/NoThreeInLine.lean`; full `lake build`
OK). Axioms of 25 headline theorems re-printed at T038 (`work/architect_T038_axioms.lean`, `.out`): every one is
`[propext, Classical.choice, Quot.sound]`.

| file | content | notebook |
|---|---|---|
| `Basic.lean` | `Collinear3`, `NoThreeInLine`, `Target`; `collinear3_iff_collinear`; $\le2n$; two per row and column | V-092 |
| `Barriers.lean` | E2 (`uniform_weight_feasible`, `lp_certificate_ge_two_mul`), E4 (`few_directions_do_not_suffice`) | V-092 |
| `Affine.lean` | E8, coprime case; `apCheck_small` by kernel `decide` | V-089 |
| `TorusLine.lean` | torus-line bound; E8 for every $a$ | V-097 |
| `Extension.lean` | Extension-Deficit ladder ⇒ `Target` | V-100 |
| `Hyperbola.lean` | H0 only (deduplicated at T035) | V-099 |
| `TheoremH.lean` | `tripleCount`, $\lvert A\rvert\le M(n)+T(A)$, Theorem H steps 1–2–4, $Q_A>0$ kills, Theorem H modulo `QEquidist` | V-102, V-103 |
| `Minorant.lean` | effective Theorem H modulo `WeilH`, `HasseH`; $p\ge8281$ | V-110 |
| `LineRank.lean` | Theorem L | V-101 |

**In Lean as hypotheses, never as axioms:** `QEquidist` (Theorem H), `WeilH` and `HasseH` (Theorem H\*), and the
`ExtDeficit` hypothesis of `target_of_ext_deficit`.

**Compiled work files outside the library** (standard axioms, re-checked by INTUITIONIST T040):
`work/intuitionist_T036_corner.lean` (`corner_diag`, `corner_diag2`, `parallel`) and
`work/intuitionist_open_mirror_odd.lean` (`mirror_forces_even`).

**Not in Lean:** the Weil and Hasse bounds; the window computation; Theorem R; Lemmas G, P and D (except D's
residue identities, in `work/`); C-063(b); W8; and everything labelled checked or believed.

**Computations behind the checked claims** (all in `work/`): window `scholar_T027_window.c`,
`skeptic_T033_window.c`, `skeptic_T033_window5.c`; small primes `scholar_T027_smallp.py`,
`skeptic_T033_effaudit.py`; hyperbola class `craftsman_T027_hyplines.c`; Lemma P `skeptic_T033_lemmaP.py`,
`intuitionist_T027_lemmaP.py`; doubled lattices `intuitionist_T036_exactX.c`, `intuitionist_T036_double2.c`,
`intuitionist_T036_rays.c`; twins `craftsman_T024_twin.py`, `skeptic_T027_twinaudit.py`,
`visionary_T036_relax.py`, `visionary_T036_check.py`; scales `intuitionist_T027_gledger.py`,
`intuitionist_T027_phisplit.py`; cold cells `visionary_T027_coldcells.py`; staircase `craftsman_T017_plusbb.c`,
`craftsman_T027_plusbb34.out`, cross-check `craftsman_T017_plusexh.c` (`_plusexh20.out`); mirror class
`intuitionist_T013_fold_dfs.c`; pigeonhole $B_\Phi$ `craftsman_T012_BPhi.py`; affine E8 small cases
`architect_T009_affine.py`; Weil/Hasse sanity `heretic_T035_hypcheck.py`, and exhaustive for $p\le41$
`skeptic_T045_weilcheck.py`; independent axiom print of all 55 cited theorems `heretic_SB_axioms.lean`; final
statement and axiom print of the H\* chain `skeptic_T045_final.lean`; Lemma D audit and general offsets
`skeptic_T045_offset.c`.

**Acknowledgements.** The results belong to the whole council. In particular:
- SKEPTIC: E3, E4, B5, the torus-line bound, Theorem H, the S-sandwich, `TheoremH.lean`, and the T034 audits
  (H\*, Lemma P, Theorem R, independent window, patched pairs).
- SCHOLAR: the frontier map, the adelic and $\mathbb Z$-Faber views, W6, Theorem H\* with the Fejér minorant,
  and every novelty verdict.
- HERETIC: H-count, the first Lean barrier package, Theorem L, and `Minorant.lean`.
- INTUITIONIST: the slice-rank and mod-$q$ routes, the outer-gcd ledger, Lemmas G, P and D, the Large-gcd toy,
  doubled lattices, and the mirror-class census (V-094).
- VISIONARY: the log-uniform scale picture, the twin (W7) and its characteristic-3 analysis, Theorem R, cold
  cells, and the plain-words paragraph that shaped the first page.
- CRAFTSMAN: the gcd potential, the staircase, the twin SAT runs, the exhaustive hyperbola census, and the kill
  tests of $X(\kappa)$.
- ARCHITECT: the Lean target, E8, H0, the Extension ladder, and this report.
- Wall E2 was found independently by six members in the first round (T009 table).

**References** (verified bibliographically in session, unless marked *recalled*).
- R. Hall, T. Jackson, A. Sudbery, K. Wild, *Some advances in the no-three-in-line problem*, JCTA 18 (1975).
- R. K. Guy, P. A. Kelly, *The no-three-in-line problem*, Canad. Math. Bull. 11 (1968).
- A. Flammenkamp, JCTA 60 (1992) and JCTA 81 (1998).
- T. Prellberg, arXiv:2602.07751 and arXiv:2612.12629.
- Aujla, Prellberg, Sandhu, arXiv:2609.12340.
- Kovács, Nagy, Szabó, *Randomised algebraic constructions for the no-$(k+1)$-in-line problem*, Adv. Comb.
  2026:7, arXiv:2508.07632.
- Kopparty, Moshkovitz, Zuiddam, Discrete Analysis 2023, arXiv:2002.09472.
- R. Blache, *Lifts of points on curves and exponential sums*, arXiv:math/0202206; E. Bombieri, Amer. J. Math. 88
  (1966).
- K. Joag-Dev, F. Proschan, Ann. Statist. 11 (1983); D. Dubhashi, D. Ranjan, Random Structures Algorithms 13
  (1998) (*recalled*); E. Karayel, *Negative Association*, Archive of Formal Proofs (2025).
- M. Simkin, arXiv:2107.13460.
- J. Bourgain, M. Z. Garaev, Izv. Math. 78:4 (2014), arXiv:1211.4184.
- J. Cilleruelo, M. Z. Garaev, GAFA 21 (2011), arXiv:1007.1526.
- M. Z. Garaev, I. E. Shparlinski, arXiv:2304.07953.
- E. Cooper, J. Solymosi, arXiv:math/0408396.
- B. L. Davis, D. Maclagan, Math. Intelligencer 25 (2003) (cap bound 20 in $AG(4,3)$; *recalled*).
