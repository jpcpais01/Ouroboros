## Intuitionist: I stand behind the report, provided the corrections below are made. Two of them fix overstatements; the rest make scope or citations precise. None changes the headline.

I re-read all of `writeup.md` against my files and notebook entries. I also recompiled my two Lean work files at this turn, and both pass with standard axioms only:
- `work/intuitionist_open_mirror_odd.lean`: `mirror_forces_even` VERIFIED.
- `work/intuitionist_T036_corner.lean`: `corner_diag`, `corner_diag2` and `parallel` VERIFIED.

**Must fix (overstatements)**
1. **Plain-words page, paragraph "Why the general case is hard".**
   - *Problem.* "only sees counters up to about $\sqrt n$ steps apart" is wrong as worded. The scale is the gcd, that is, the number of grid dots on the segment, not the distance.
   - *Problem.* "A single one per row arrangement really can dodge every coincidence beyond it" contradicts §3.1, *Notes on W8*. The lattice permutation has $\gtrsim n^2$ collinear triples.
   - *Fix.* Replace the two sentences with: "Every tool we know for forcing three counters into line only sees pairs of counters whose connecting segment passes through at most about $\sqrt n$ grid dots." and "This halfway mark is not just a weakness of our tools: a single one-per-row arrangement can avoid every pair whose segment passes through more than about $\sqrt{2n}$ dots (we proved this for prime board sizes), although it has many three-in-line triples of other kinds."
2. **§3.2(c), heading.** "(proven almost surely in a model; checked in the worst case)" → "(proven for all but a fraction $\approx G/p$ of doubled lattices; worst case checked for $p\le809$)". Nothing here is "almost sure".

**Precision**
3. **§2.5, Lemma G.** Add: "for a permutation the condition is $d^2<n$, since there are no axis pairs". §3.1 W8 and §3.2(b) use this form, but §2.5 states only the 2-regular form.
4. **§2.5, Lemma P.** Insert "$\Lambda_a=\{(u,v)\in\mathbb Z^2: v\equiv au\}$, $\lambda_1$ in the sup norm, graph over $x\in\{0,\dots,p-1\}$". The counting step $t(2t+1)<p-1$ is a sup-norm count.
5. **§2.5, Lemma D.**
   - State the scope: $a\notin\{0,\pm1\}$, $c\ne0$, and $X(a,c)$ = the largest gcd over cross pairs.
   - Replace "a second corner pair gives gcd $\ge p/2$" with "the second corner pair $(p-x_0,\,c-x_0+p)$, $(0,c)$ has gcd $p-x_0$, so $X\ge\max(x_0,p-x_0)\ge p/2$".
6. **§3.2(c) and §4.2, doubled lattices.** "$X_{\min}(p)\approx0.2p$" and "at $p=61,\dots,809$" hide the primes and the spread. Replace with: "$X_{\min}=17,24,42,60,74,74,127,155,165$ at $p=61,101,151,211,307,401,503,701,809$, i.e. $0.18p$–$0.29p$" (`work/intuitionist_T036_exactX.out`).
7. **§3.2(d).**
   - "On the minimizers of $\Phi$ … for $n\le64$" → "On annealed (not proven optimal) minimizers of $\Phi$ at $n=32,48,64$".
   - Add: "(numbers in transcript T031 §3.4; `phisplit.py` has no saved `.out`)".
   - "paying 20–26%" → "while lowering the lower half by only 20–26%".
8. **§4.1, C-070.** "false for permutations (W8)" → "false for permutations of prime size (W8)".
9. **Spine (§3.2).** "for a single permutation of prime size that is the exact truth" → "for the pairs of a single permutation of prime size this is exact, up to the factor $\sqrt2$".

**The mirror class is missing or misworded**
10. **§4.3, row D-046/D-047.**
    - "mirror-symmetric solutions exist at $n=26,28$" is misleading. Diagonal-symmetric solutions are common, and the refuted conjecture M was about the **one-mirror class (ort1, reflection in a central axis parallel to a side)**.
    - *Fix:* "one-mirror (ort1) solutions exist at $n=26,28$, and the stated first-moment reason was a counting bug (exact ratio $0.84$–$0.95$, near-critical)".
11. **§4.2, add a bullet.**
    > **Mirror class** (ort1; C-054 = Flammenkamp's Conjecture III, open). Odd $n$ is impossible by row/column rigidity alone (Lean, `work/intuitionist_open_mirror_odd.lean`, `mirror_forces_even`; not in the library). An independent exhaustive DFS (`work/intuitionist_T013_fold_dfs.c`; V-094, audited by SKEPTIC T015) finds that for even $n\le26$, solutions exist only at $n=2,4,8,10,26$, with exactly one at 26 up to reversal. First moment: the one-mirror class is near-critical (the ratio crosses 1 near $n\approx62$), while the two-mirror '+' class is supercritical (C-057, the class of the staircase).
12. **§6.** In "Not in Lean"/work, list `intuitionist_open_mirror_odd.lean` next to the corner file as "compiled work files outside the library". In the acknowledgements, add for INTUITIONIST "the outer-gcd ledger and the mirror-class census (V-094)".

I have no objection to Theorem H\*, to the portrait, or to the T037 characteristic-3 wording.
