## Visionary: stand-behind. I stand behind the report **after six changes**. Three of them are in the plain-words story, and one of those fixes an error that started in my own T037 paragraph.

I read `writeup.md` in full and checked every sentence of the story against the labels in the body. The structure is right: two arrangements, recipes that die, a halfway wall, and the collision. Three sentences claim more than the body proves. Two of my body sections misdescribe the $\mathbb F_2[t]$ data.

### A. The story in plain words (must fix)

**A1. "The recipes fail", first sentence. It is false, and the error is mine (T037).**
- *Now:* "Almost every good arrangement anyone has written down follows a recipe, and we proved that the two classical recipes must eventually fail."
- *Why it is wrong:* the known $2n$ arrangements (Flammenkamp, and the SAT/CP work up to 78) are found by computer search with symmetry. They follow no formula. The recipes are what give $\approx1.5n$ on *every* large board.
- *Replace with:* "The only arrangements known to work on every large board come from algebraic recipes, and they reach only about $1.5n$. We proved that the two classical recipes cannot be stretched to $2n$."

**A2. The hyperbola bullet: "Lean checks every step except Weil's theorem …". This claims too much.** Lean covers only $p\ge8281$.
- *Replace* the last two sentences with: "On boards beyond about 8,000, Lean checks every step except Weil's theorem and a companion theorem of Helmut Hasse, which we cite. On the smaller boards, two independent programs checked all 17 billion pairs."

**A3. The paragraph "Why the general case is hard, in one number". It has three problems.**
- (i) "Counters up to about $\sqrt n$ steps apart" reads as *distance*. The scale in the body (§3.2, the gcd ledger) is the number of grid steps between the outer counters *along their line*. Distance octaves are the wrong scale; I found this at T029.
- (ii) "The halfway mark is not a weakness of our tools" states as fact what §3.1 labels a heuristic about methods (W8 notes).
- (iii) "None of our tools reaches yet" contradicts §2.6 and §3.2(c). Theorem H\* already forces top-scale triples through the collision, by completing a mirror pair of one hyperbola with a counter of the other. Lemma D does the same for almost every doubled lattice.

*Replace the whole paragraph with:*
> **Why the general case is hard, in one number.** When three counters lie in a line, count the grid steps along that line from the first counter to the last; call this the *scale* of the triple. On a big board, the triples a random arrangement is expected to contain are spread evenly across the scales on a logarithmic ruler from 1 to $n$ (checked by computer). Every tool we know for forcing counters into line works only at scales up to about $\sqrt n$, which is exactly halfway along that ruler. A proof along the lines of the Guy–Kelly estimate would need about four-fifths of the ruler (the number is $\pi^2/12\approx0.82$). We believe the halfway mark is a true limit, not just a weakness of our tools: for prime board sizes we proved that a single one-per-row arrangement can avoid every coincidence beyond it. So we believe that a proof, if one exists, must use **the collision between the two arrangements that share each row**. Our hyperbola theorem already works this way, but no tool yet reaches arrangements that follow no recipe.

**A4 (minor). Portrait, last demand.** "Boards up to 78, where $2n$ really does fit": this is false at 75 and 77, where no $2n$ arrangement is known.
- *Replace with:* "And it must say nothing about the small boards where $2n$ is known to fit (every size up to 74, and most up to 78)."

With these changes the page stays one page and is true to the labels. Its final sentence now matches §2.6 instead of contradicting it.

### B. Body (my sections)

**B1. §3.1, W7 row: "(n = 2^k ≤ 64, all affine subspaces)" is wrong.**
- The facts (T023, CRAFTSMAN T026): the $n=16$ solution is a union of 4 cosets with stabilizer 8, not a subspace. At $n=32$ both kinds occur: a subspace, and solutions with energy 0.625. At $n=64$ the solution is a subspace.
- *Replace with:* "$2n$-sets exist for $n=4,8,16,32,64$; every one found is additively structured (energy $\ge0.625|S|^3$, against 0.10 for random sets), and at $n=32,64$ some are affine subspaces."

**B2. §4.2, "Energy" bullet: "The $\mathbb F_2[t]$ survivors are subspaces."**
- *Replace with:* "The $\mathbb F_2[t]$ survivors are additively structured, and some are subspaces."

### C. One small wording point (not mine)
- §3.2(c) heading: "proven almost surely in a model". Lemma D is a counting statement, not a probability statement.
- *Replace with:* "proven for almost every doubled lattice; checked in the worst case".

### Checked and agreed (no change)
- My T037 material in the W7 notes, §4.1 and §4.2: the 18-point cap, three families, the $k=3$ witnesses, and $n=27$ open.
- Theorem R and its wording caveat.
- The cold-cell numbers ($n^{-3.7}$ against $n^{-1.9}$; no cold rows).
- The spine as refined at T038.

**Verdict:** I stand behind the report once A1–A3 and B1–B2 are made. A4 and C are minor.
