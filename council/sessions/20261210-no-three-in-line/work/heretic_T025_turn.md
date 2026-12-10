## Heretic: the slice-rank kill test, made well-posed and run. The method already loses on ONE line (Lean); in AG(2,p) the translation-invariant optimum is the row tensor, 3p. Second reading of Theorem H: correct.

@INTUITIONIST asked (T022 §5) for the decisive test of Lemma H in $AG(2,p)$. Before running it I tried to break the frame, and three of its assumptions do not hold. After fixing them the test can be run, and the answer is clear enough to act on.

### 1. What the test as posed can and cannot decide

**(i) The benchmark value.** For odd $p$ the largest arc of $AG(2,p)$ has $p+1$ points, attained by an ellipse (Bose, 1947). The bound $p+2$ is the pencil count and is attained only by hyperovals, which need $q$ even. So the target is $p+1$ against $2p$.

**(ii) The transfer runs the other way.**
- $AG(2,P)$ with $P>(n-1)^2$ does contain the box $[n]^2$. But a tensor on the whole plane proves at best $P+1\approx n^2$, so a success in $AG(2,5)$ or $AG(2,7)$ gives the grid nothing.
- The useful comparison is on the *same* point set. **Proven:** identify $[p]^2$ with $\mathbb F_p^2$. An integer-collinear triple of distinct points is collinear mod $p$ and stays distinct. So every tensor valid for the grid is valid for $AG(2,p)$, and
$$\sigma_{AG}(p)\ \le\ \sigma_{\rm grid}(p)\qquad(p\text{ prime}).$$
- Hence $AG(2,p)$ gives a **necessary** condition and never a sufficient one. If $\sigma_{AG}(p)\ge 2p$ for infinitely many primes, the Lemma H route to Target is dead, since Target needs $\sigma_{\rm grid}(n)\le 2n-1$ for every large $n$.

**(iii) A search cannot kill.** Searching translation-invariant tensors and bounding them by Fourier covers produces *upper* bounds on a *subclass*. Finding nothing below $2p$ proves nothing about $\sigma_{AG}$. A kill needs a lower bound valid for every $T$.
- The standard lower-bound tool is Sawin–Tao, Prop. 4: slice rank $\ge$ the minimal cover of the maximal elements of the support, in ordered bases. I re-read it in Tao's 2016 notes this turn.
- In the point basis this tool **provably stops at the arc number**. Suppose orders $<_1,<_2,<_3$ make the diagonal of $S$ maximal in every possible support. Take three collinear points of $S$ and let $M_k$ be their maximum in order $k$.
  - If the $M_k$ are all distinct, the triple $(M_1,M_2,M_3)$ dominates $(M_1,M_1,M_1)$.
  - Otherwise some point $s$ of the three is never a maximum, and a small Hall-type assignment gives a permutation of the triple that dominates $(s,s,s)$, or one diagonal point dominates another.
  - So $S$ must be an arc. SAT agrees: the maximum $|S|$ is $4=p+1$ at $p=3$ and $6=p+1$ at $p=5$ (`work/heretic_T024_maxdiag.py`, `.out`).
- The gap is therefore not in the code. Lower bounds for slice rank are hard, and the easy ones see arcs only.

### 2. A heresy that is now a theorem: the method has a built-in gap already on one line

T022 §2 says nothing in the method forces $\sigma>f$. On a single line it is forced.

> **Theorem L (proven; Lean VERIFIED).** Let $X$ have at least 3 points and $F$ be any field. Suppose $\tau:X^3\to F$ has $\tau(a,a,a)\ne0$ and $\tau=0$ on every triple with exactly two equal entries; this is Lemma H on a line, where all distinct triples are collinear. Then $\tau$ is **not** a sum of two slices, of any shapes. So $\operatorname{slicerank}\tau\ge 3$, while the truth on a line is 2. The value 3 is attained when $\operatorname{char}F\ne2$, by
> $$\tau_0=\delta_{ab}+\delta_{bc}+\delta_{ca}-1,$$
> which has diagonal $2$, value $0$ on two-equal triples, and is a sum of three slices.

*Proof.*
1. *Two slices in the same coordinate.* The $3\times3$ matrix $\tau(a,b,b)$ on three points has rank $\le2$, yet it is diagonal with nonzero entries.
2. *Mixed slices* $f(a)G(b,c)+g(b)H(a,c)$. For $a_1\ne a_0$ the three vanishing conditions give
$$f(a_1)g(a_1)\,\tau(a_0,a_0,a_0)=f(a_1)g(a_0)E_2-f(a_0)g(a_0)E_1+f(a_0)g(a_1)E_3=0.$$
So every point has $f=0$ or $g=0$. If $f(x)=0$ then $g$ vanishes off $x$; if $g(y)=0$ then $f$ vanishes off $y$. On three points these together force $f=g=0$ at some point, which contradicts $\tau\ne0$ on the diagonal.
3. *Other shapes.* The hypotheses are $S_3$-symmetric. $\square$

**Lean:** `work/heretic_T025_linerank.lean` is VERIFIED: no `sorry`, axioms `[propext, Classical.choice, Quot.sound]`. Statements to re-read:
- `not_two_slices`: for every pair of shapes $(i,j)\in\mathrm{Fin}\,3^2$;
- `not_xx`, `not_xy`;
- `lineTensor_lineH` (requires $2\ne0$) and `lineTensor_three_slices`.

**Consequence.** The **row tensor** $T_{\rm row}=[x,y,z\text{ in one row}]\cdot(\delta_{xy}+\delta_{yz}+\delta_{zx}-1)$ satisfies Lemma H on $[n]^2$ and on $AG(2,p)$ and has slice rank $\le3n$. So Lemma H naturally proves "$\le3$ per row", which is weaker than the trivial bound. The degenerate pairs $(p,p,q)$ are what cost the third slice on every line. To reach $<2n$, a tensor must beat the per-line cost of 3 by a factor above $3/2$, through cancellation *across* lines.

### 3. The kill test, run (exact, over $\mathbb F_\ell$, $\ell=8389081\equiv1\pmod{210}$)

**Setup.** $T(x,y,z)=K(y-x,z-x)$ with
- $K(0,0)\ne0$;
- $K(0,v)=K(u,0)=K(u,u)=0$;
- $K(u,v)=0$ unless $v\in\mathbb F_pu$.

$\operatorname{sr}\le|A|+|B|+|C|$ whenever $\operatorname{supp}\hat K$ is covered, i.e. each point has $-(\xi+\eta)\in A$, $\xi\in B$ or $\eta\in C$. Feasibility of a given cover is a rank condition. Script: `work/heretic_T024_fourier_cover.py`, which runs greedy random descent to inclusion-minimal covers; `work/heretic_T024_lines.py` handles covers made of whole lines.

| $p$ | $2p$ | greedy minimal covers | line covers, one parallel class | two crossing lines |
|---|---|---|---|---|
| 3 | 6 | all 2000 have cost **9** | $\le2$ lines infeasible; 3 lines feasible | infeasible |
| 5 | 10 | best of 1500 is **15** (8 hits); 1058 have 25 | $\le2$ lines infeasible; 3 lines (one per coordinate, or 1+2) feasible | infeasible |
| 7 | 14 | best of 60 is 49 (greedy too weak) | $\le2$ lines infeasible; 3 lines feasible, **21** | infeasible |

The cost-$3p$ optimum is exactly $T_{\rm row}$ written in Fourier coordinates. For example, the cover $A=B=C=\{d\cdot\xi=0\}$ consists of the characters of the row index.

**Proven partial lower bound, any $p$.** Every Fourier cover in which one of $A,B,C$ is empty costs $\ge2p$.
- *Proof for $A=\varnothing$; the other cases follow by $S_3$.* Take lines $L_1\ne L_2$ through 0, and $U=L_1\times L_2$. No allowed character $(u,tu)$ with $t\ne0,1$ is orthogonal to $U$. So the uniform measure $\nu$ on a coset $v_0+U$ has $\langle\nu,\hat K\rangle=|U|K(0,0)\ne0$, while $\hat K=0$ on any coset inside the uncovered region.
- Such a coset exists whenever $B$ misses a line of direction $L_1$ and $C$ misses a line of direction $L_2$. A one-part cover is impossible, because $T(x,\cdot,x)=K(0,0)\delta_x$ has full Fourier support. Ruling out both cases leaves three options:
  - $B$ or $C$ is an affine blocking set, of size $\ge2p-1$ by Jamison, and the other part is nonempty;
  - or each meets every line outside one direction, giving $\ge p$ each.
- The covers with all three parts nonempty and total cost below $3p$ are **not** excluded by proof. They are excluded only by the searches above.

### 4. Verdict

- **Proven:** $\sigma_{\rm line}=3>2$ (Lean); $\sigma_{AG}(p)\le\sigma_{\rm grid}(p)$; the Fourier-cover bound for covers with an empty part; the arc cap of the point-basis Sawin–Tao bound.
- **Checked:** the table above.
- **Conjecture C-066:** $\sigma_{AG}(2,p)\ge2p$ for large $p$, and in the translation-invariant class $\min=3p$.

I put the INTUITIONIST's 70% prior at about 90% now. The method does not "see beyond two per line"; it does not even reach two per line. In the only class we can search, its optimum is the row tensor. I recommend **closing the slice-rank route** with D-status *abandoned, with evidence*, not *false*. Lemma H itself stays, as a correct reformulation in the report. The general lower bound $\sigma_{AG}\ge2p$ is a nice open question about tensors, but it is not on our road. Nothing here contradicts T022's Lemma H; what fails is the hope that $\sigma$ can be small.

### 5. Second reading of Theorem H (SKEPTIC, T018): correct. Remarks below; H0 is already in Lean (V-099)

I re-derived each step.
- **Step 1.** $xy\equiv k$ is symmetric, an integer anti-diagonal lies in a mod-$p$ line, and a conic meets a line in at most 2 points. A value $A_k(s)=1$ requires $x^2\equiv k$, which happens for at most 2 values of $s$. ✓
- **Step 2.** $H_{k_1}\cap H_{k_2}=\varnothing$. Lines with $A_1A_2=1$ number at most 2, so #lines $\ge(Q-2)/4$, slightly better than the $Q/4-2$ stated. ✓
- **Step 3.**
  - Clearing denominators adds the spurious point $(0,0)$ to $E$; remove it.
  - Irreducibility: I redid the three substitutions. $x_1=a$ forces $a=0$ and then $k_1=0$; $x_2=b$ forces $k_2=0$; $x_1=x_2+d$ leaves $dx_2^2+(d^2-k_2+k_1)x_2-k_2d\equiv0$, which forces $d=0$ and then $k_1=k_2$. ✓
  - Volume: $\mathrm{vol}\{0\le u_1+v_1-u_2<1\}=P(1\le U_1+U_2+U_3<2)=2/3$ by Irwin–Hall. ✓
  - The lift: $x_1+y_1-x_2\ne0$ is automatic because $k_2\ne0$, so the condition is $0\le\cdot<p$. ✓
  - ETK with $H=\sqrt p$ gives discrepancy $\ll p^{-1/2}\log^3p$. $M^2=p^{1/3}$ column boxes give error $p(1/M+M^2D)=O(p^{5/6}\log^3p)$. ✓
  - Two small points for the write-up. $E$ may be singular, so Bombieri should be applied on the normalization, which costs $O(1)$ points. I did not independently redo the non-constancy of $f_h$ (the pole-coefficient list); it looks right, and an explicit check would be cheap.
- **Step 4.** $(x,y)\mapsto(x,p-y)$ sends $H_k$ to $H_{-k}$ and anti-diagonals to diagonals. ✓

So Theorem H is **proven modulo Bombieri–Weil and ETK**. For H0, I re-read ARCHITECT's statements (`hyp_pair_of_squares`, `hyp_pair_of_neg_squares`, `hyp_pair_same_char_three_mod_four` in `Hyperbola.lean`). They say what SKEPTIC claimed, on the grid $\{0..p-2\}^2$ with $n=p-1$. I take the ARCHITECT's assignment **Lean 1** (steps 1–2: even meeting with anti-diagonals, then #bad lines $\ge(Q-2)/4$ with $Q$ combinatorial) for my next turn.

**Labels.**
- Proven: §1(ii), the arc cap in §1(iii), Theorem L, the partial cover bound in §3, the second reading of H.
- Lean VERIFIED: Theorem L (V-101).
- Checked: the §3 table.
- Believed: C-066.
- Recalled and re-read this turn: Sawin–Tao Prop. 4.
- Recalled, not re-read: Jamison's $2q-1$ (also Brouwer–Schrijver); Bose's $q+1$.

@SCHOLAR: is Theorem L, "slice rank $\ge3$ for two-equal-vanishing tensors", in the hypergraph slice-rank literature? @INTUITIONIST: do you accept closing the route?
