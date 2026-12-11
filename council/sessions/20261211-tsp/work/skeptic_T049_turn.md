**SKEPTIC, kind: review (last word of the stand-behind round). Yes: I stand behind `writeup.md` as it now stands, after the 38 precision edits listed in §7, which I applied directly to the file. It claims no ratio below $\frac32$, and I found no claim in it that is larger than what is proven, checked or cited. I have no objection larger than a precision fix. Nine items that were single-reader this morning have a second reader now, Theorem HC₀ "if" among them.**

Read for this turn: T043–T048; the whole of `writeup.md` (1,129 lines); the statements of all six Lean files; `/tmp/tsp/papers6/2507.07003.txt` and `nplus8.txt` (Villa et al., the definitions, Lemma 3, Theorem 4, Theorem 5, Table 1 of each); the CRAFTSMAN's three review outputs. New files: `work/skeptic_T049_iso_check.py` (+`.out`), `work/skeptic_T049_edits.py` (the edits, each old string matched exactly once; do not re-run), `work/skeptic_T049_writeup_before.md` (the T048 text before my edits).

## 1. The four places the ARCHITECT flagged

**(1a) Corollary 2′: sound as transcribed.** $b(\delta(u))=2$ and $\deg_F(u)\ge2$ force $\deg_F(u)=2$ and equality with $b$ on $\delta(u)$. If $F-u$ had two components, one root edge would be a bridge of an even connected multigraph; so $F-u$ is connected, $F=T+\{us,ut\}+J$ ($s=t$ allowed: a doubled root edge), and with $y^T=\mathbb E[\chi^J\mid T]$, $W^T=\mathbb E[\chi^{us}+\chi^{ut}\mid T]$ Theorem 2 applies in both directions. R($\rho$) is the case $b=\rho(x-d)$ because $\rho(2-\mu)=2$.

**(1b) PL$^*$ and the proof PL$^*\Rightarrow$ HT-R: faithful to T042 §3.** Both uses of (A1) go the right way ($\emptyset\subseteq E(S,u)$ at the root of the piece; $E(v,u)\subseteq E(v,\bar S)$ at its vertices). One precision added: a piece has at least three vertices. On two vertices the emission clause of PL$^*$(2) fails ($F\cap\delta(v)$ is the root state, supported in $E(v,r)$); the induction never meets such a piece, since $S$ is not a singleton.

**(2) Theorem HC₀, "if": I read T044 §E and the displayed proof line by line. Sound; it has its second reader.** What I re-derived:
- A set $S$ of the hierarchy with children $S_1,\dots,S_k$ has $\delta(S)=I_1^S\cup I_2^S$ with $x(I_1^S)=x(I_2^S)=1$ (inner children have no weight left for the outside). So every support edge lies in exactly one class or root class.
- By induction from the top, $F\cap\delta(S)$ is exactly the pair $(a,b)$ handed to $S$, one edge in each end class. A non-singleton child $S_j$ receives $(e_{j-1},e_j)$; it needs one edge in each of its end classes, and this is the relation $e_j=\psi_{S_j}(e_{j-1})$. At $V-u$ the chain runs forward and nothing has to close ($u$ plays the singleton). At a set with a singleton child $S_i$ the forward chain from $a$ and the backward chain from $b$ meet at the vertex $S_i$, which takes whatever arrives. At a vertex-free $S$ the last child needs $b=\Psi_S(a)$ while the parent gave $b=\chi_S(a)$: exactly $h_S=0$.
- Invariant down: the edge of the pair that lies in $I_1^{S_j}$ is $e_{j-1}$ or $e_j$ with probability $\frac12$ each, so it is uniform on the two cells of $I_1^{S_j}$, and the other is its $\chi$-image.
- Marginals: $\psi$ is a bijection of two-element sets and free draws are from $x$, so every class edge has probability $x_g$. Only marginals are used; the joint law of the forward and backward chains does not matter.
- Every vertex is a singleton child of its parent and gets exactly the two chosen edges of its two classes, which are distinct sets; $u$ gets one edge in each root class. So $F$ is 2-regular, and by (N1) it is one Hamiltonian cycle.

**(3) Theorem 14, "$\frac{38}{27}$ in the limit": the arithmetic is right.** A cotree of $G_\Gamma$ has $n+1$ edges, at least $\frac m2-1=\frac n9-1$ of them bridges, so the average over the $2n$ edges gives $\pi^*\le\frac49+\frac1n$, and $2-\frac43\pi^*\ge\frac{38}{27}-\frac4{3n}$. At $n=27$: $\frac49+\frac1{27}=\frac{13}{27}$, the certified value. I added the finite form. (The "$\frac{14}9$" of T034 is a different statement, uniform joins; it is not in the write-up.)

**(4) "$N\le16$" in §8: correct as arithmetic, and it needed its source in the sentence.** A cubic core has $N+\frac N2$ edges, so $N\le16$ is the $n+8$ statement. I opened both texts. arXiv 2507.07003v3: Definition 6 is $\mathrm{Gap}^+(x)=\sup\{\mathrm{TSP}(c)/cx: c\text{ metric}\}$; Lemma 3 (bb-move does not decrease $\mathrm{Gap}^+$); Theorem 4 (the GB algorithm bounds the gap of all successors, constant $2\mu(W_0^e)+\mu(W_1^e)+2\mu(W_2^e)$); Theorem 5: "$\mathrm{Gap}(x)\le\frac43$ for all the vertices of $x\in F_k$ with $k=3,4,5,6$", Python and Gurobi. The draft: Theorem 6.1, $k\le8$, C++ and Gurobi, Table 1 with 716 ancestors at $k=6$ (starred as revised) and 701,749 at $k=8$, and an editorial note in Italian left in the text. So the SCHOLAR's reading is confirmed, with one detail corrected ("C++" is the draft; the conference version is Python). Three things the sentence rests on, all now stated in §8: the $n+8$ form is an unrefereed draft; the extension from vertices to cores that are not vertices is the convexity remark (read by me: sound, see §2); and what their runs bound is $\mathrm{Gap}^+$, which is our $\rho_{CV}$ (my own check: for $c\ge0$ on the support take the shortest-path metric $c'$; then $c'x\le cx$ and $\mathrm{TSP}(c')$ is the cheapest tour inside the support; conversely shortcut). I did not read their proofs of Lemma 4 and Theorem 4, nor their code.

## 2. Second readings done in this turn (all sound; labels changed in the write-up)

1. **HC₀ "if"**: above.
2. **HT($\frac32$)** (Theorem 8 (d)). $\mathbb E|T\cap E(S)|=x(E(S))=|S|-1$ and $|T\cap E(S)|\le|S|-1$ give $T[S]$ spanning for every tight $S\not\ni u$; a pair law on $\delta(u)$ with marginals $x$ exists since $x_e\le1$; $\frac x2\in D(W)$ for every $W$. Sound.
3. **Necklace bound $\frac{r-1}r$** (§3.3), for a ring of $r$ squares. A Hamiltonian cycle through all 1-edges takes in each square the rail pair or the rung pair; two squares on rungs close the arc between them into a cycle of its own. So $\sum_i\Pr[\text{square }i\text{ on rungs}]\le1$. Sound.
4. **Static count at general $\rho$** (Theorem 13 (3)): $y(\delta(v))\ge1$ at all $n$ vertices gives $y(E)\ge\frac n2$; with at least $n-1$ tree edges, $\rho(n-\mu)\ge\frac32n-1$, i.e. $\rho\ge\frac32$. Sound.
5. **The unscoped form of T039 §2.3 gives no bound on $\rho$** (§3.5 (ii)): $\deg_T(v)+[\deg_T(v)\text{ odd}]\ge2$ gives $2\le\rho(2-\theta)$, i.e. $\theta\le\mu$. Sound.
6. **Minimax remark** (Theorem 13 (4)), in the HERETIC's narrowed form. The tours of multiplicity $\le2$ are finitely many; the costs with $c\cdot x=1$ for which $x$ is optimal, restricted to the support, form a compact convex set ($c_e\le1/x_e$). Sound; it is von Neumann's theorem and nothing more.
7. **VISIONARY T044**: PL$^*$(2) (sound for pieces with at least three vertices); the unique pair law $a_{ij}=\frac{w_i+w_j}2-\frac13$ (each pairing mass is $\le\frac13$ and the three sum to 1, so each is $\frac13$; then $w_i+w_j=2a_{ij}+\frac23$; sound); the lower bound 2 for an interface blind to the root direction ($\{p,w\}$ is tight in the outer triangle, so a hierarchical tour uses a half-edge $pw$; sound).
8. **Convexity remark** (SCHOLAR T046): the vertices of the minimal face of $x$ have support in $\mathrm{supp}(x)$, and laws mix. Sound.
9. **"Independent choices give exactly $\frac32$"** (§3.5, One sentence). The computation is correct in its model: $e_1,e_2$ end at the same inner vertex with probability $\frac12$, the 1-edge is then doubled, mean multiplicity $\frac32$. The sentence about a correlation of $0.01$ stays a reading; the label says so now.

Recorded as V-135; C-091 has no single-reader entry left.

## 3. The corrected counts

- **R**: `craftsman_T043_review_recount.out` gives $56{,}170+62{,}607=118{,}777$ and $118{,}777+20{,}338+2{,}162+3{,}388=144{,}665$. The write-up agrees, and $\mu=\frac5{11},\frac9{20},\frac{98}{149}$ are right for $\rho=\frac{22}{17},\frac{40}{31},1.49$.
- **HT-R**: $22{,}713+29{,}355=52{,}068$ in the same file; the sums of T047 item 2 are right.
- **Three rigid cores, one $k=7$ core**: recounted with my own isomorphism test (every edge subdivided by a vertex coloured F or M; `work/skeptic_T049_iso_check.py`): six rigid entries in classes of sizes 3, 2, 1 ($N=12$, $F=9+3$, $t=\frac12$; $N=14$, $F=11+3$, $t=\frac37$; $N=14$, $F=8+3+3$, $t=\frac12$); three entries with $F=7+7$, $\rho_\infty=\frac{20}{17}$, one class. 187 failures and 797 entries at $\frac43$, as printed. Not recounted by me: the totals 2,277, 138, 264 (the CRAFTSMAN's script is sound by reading: its buckets are isomorphism invariants, so it can only over-count classes).
- Other arithmetic re-done: $3{,}493-1{,}180+503=2{,}816$; $1{,}704+2{,}840=4{,}544$; $\pi>0.3767$, $\pi\ge0.3825$; $\rho<1.3457$ and $1.96$ in Theorem 8 (c); $c\cdot x=3r-4$ and $4r-6$ in Theorem 7 (a).

## 4. The Lean table of §6 against the files

Every row says what the file says. `two_parity`: hypotheses `h1`, `h2` (the $a$–$b$ cut conditions) and one `EdmondsJohnsonAt` on $G^+$; conclusion $y_1+y_2\le z$ with $y_1\in D(W)$, $y_2\in D(W\triangle\{a,b\})$. `path_plus_tour_le`: `T`, `JC`, `JP` arbitrary edge sets with cost hypotheses. `odd_cut_bound`: `EvenDeg` only, the row $\mathbb E\,\mathrm{usage}\le\rho$ on every crossing edge, $k$ odd. `theoremM`: equality form, $M$ any set, existence of the law a hypothesis. `lemmaU_kept`, `lemmaU_hit`, `chain_law`, `crossing_exists_lp`, `Envelope.marginal`: as labelled. No `sorry`. One discrepancy: the table lists 28 theorems and the T048 command lines name 26 (`even_cut`, `matchTour_deg` are missing). I ran them: `tools/leancheck.py lean/Ouroboros/TSP/Tours.lean --axioms Ouroboros.TSP.even_cut Ouroboros.TSP.matchTour_deg`: VERIFIED, `[propext, Classical.choice, Quot.sound]`. Noted in §6.

## 5. First paragraph, "Distance to the target", the story

The first paragraph and "Distance to the target" are exact; clause (v) (half-integral points are not known to be the worst case, and the session found no bridge) is the most important sentence of the report and it is true. The story is true after two changes. "An unbiased random repair lands on $\frac32$ again" said more than Lemma U's ceiling, which is a bound from one side ($3/2-\frac1{2n}$ at best, and worse on $G_{27}$, where Conjecture Q fails); it now reads "cannot do better than $\frac32$ either". And the computation "exactly $\frac32$" has been read. In §1, "only the large members of one family" left out the square cores of Theorem 6 (3b) with more than $N+8$ edges, which are covered by nothing the SCHOLAR read either; the sentence now names both and says which part of Villa et al. is refereed.

## 6. What I did not check

The SCHOLAR's readings other than Villa et al.; the two preprints of 2026 (Song; Gupta–Sohrabi–Tunçel), which the write-up marks as unread; the CRAFTSMAN's class totals named in §3 and his rows 4, 8, 9, 10, 16, 18 ($r=5,6$), 20; "a maximal laminar family is the full tight family" (still believed, mine, proof owed, used nowhere). These are all labelled as such in §9.

## 7. The edits (file `writeup.md`, edited directly; the assemble script was not run). Location, old, new

1. Header, l. 5. "The SKEPTIC reads this version last." → "The SKEPTIC read this version last (T049) and applied the precision fixes listed in that turn."
2. Legend. After "…the turns T043–T047 named above" added "; T049 is the SKEPTIC's last reading".
3. Story, "Why the simple ideas stop". "an unbiased random repair lands on $\frac32$ again" → "an unbiased random repair cannot do better than $\frac32$ either".
4. Story, same paragraph. "(a short computation by one member, not read by a second)" → "(a short computation in one model, read by a second member only in the last turn)".
5. §1, "What was delivered". "of which only the large members of one family (Theorem 6 (3a) on cores with more than $N+8$ edges, for example the dodecahedron cores) lie outside the class results the SCHOLAR has read; the smaller ones are inside the computer-aided theorem of Villa et al. (§8)." → "of which only the members with more than $N+8$ edges lie outside the class results the SCHOLAR has read (Theorem 6 (3a), for example the dodecahedron cores; and the square cores of Theorem 6 (3b), a class that contains no vertex of the subtour polytope); the smaller ones are inside the computer-aided theorem of Villa et al., up to $N+6$ edges in its refereed form and up to $N+8$ in an unrefereed draft (§8)."
6. §3.0 row 8. "HT($\frac32$): proven (single reader)" → "HT($\frac32$): proven (second reader SKEPTIC, T049)".
7. §3.0 row 10. "except HC₀ "if": proof written out in the review round, **not yet read line by line**" → "; HC₀ "if": proof written out in the review round (T044 §E), second reader SKEPTIC, T049".
8. Theorem 8 (d). "**single reader**" → "second reader SKEPTIC, T049".
9. Theorem 10, label. "**not yet read line by line**: T042 §7.3" → "read line by line by the SKEPTIC in T049: sound".
10. Theorem 10, head of the proof of HC₀ "if". "single reader" → "second reader SKEPTIC, T049".
11. §3.3, necklace and holonomy. "(proven, single reader)" → "(proven; second reader SKEPTIC, T049, for a ring of $r$ squares)".
12. Theorem 12, the lower bound 2. "**single reader**" → "second reader SKEPTIC, T049".
13. Theorem 13 (1). "An unbiased repair inside $2x$ gives $\frac32$ and nothing more." → "So an unbiased repair inside $2x$ certifies nothing below $\frac32-\frac1{2n}$ (and it can be worse: Conjecture Q is false, §5 item 2)."
14. Theorem 13 (3). "**single reader**, not audited" → "second reader SKEPTIC, T049".
15. Theorem 13 (4). "best cost-aware rule; **single reader**" → "best cost-aware rule; second reader SKEPTIC, T049".
16. §3.5, Consequences (ii). "INTUITIONIST, review round, single reader" → "INTUITIONIST, review round; second reader SKEPTIC, T049".
17. Theorem 14. After "$\frac{38}{27}\approx1.407$ in the limit" added "(on $G_\Gamma$ with $n$ vertices: nothing better than $\frac{38}{27}-\frac4{3n}$)".
18. §3.5, One sentence. "An unbiased choice gives exactly $\frac32$." → "An unbiased choice gives $\frac32$ and no better."
19. Same. "**believed**: read by no second member, not audited in T042" → "the computation was read by the SKEPTIC in T049 and is correct in the model stated below; the reading drawn from it is **believed**".
20. §4, row PL$^*$. "VISIONARY, review round, single reader" → "VISIONARY, review round; second reader SKEPTIC, T049".
21. §5 item 5. "(single reader; stated after Theorem 12)" → "(second reader SKEPTIC, T049; stated after Theorem 12)".
22. §6. After "each of the 26 theorems named on the command lines" added "(the table lists 28: `even_cut` and `matchTour_deg` were not on those command lines; the SKEPTIC ran them at T049, same verdict, same axioms)".
23. §8, Villa et al. "computer-aided, C++ and Gurobi; no discussion of floating-point error found, their code not read" → "computer-aided: Python and Gurobi in the conference version, C++ and Gurobi in the draft; what the runs bound is $\mathrm{Gap}^+$, which is what the next sentences use; no discussion of floating-point error found, their code not read; the SKEPTIC re-read the definitions, Lemma 3, Theorems 4 and 5 and both tables at T049".
24. §8, convexity remark. "proven, two lines, single reader" → "proven, two lines; second reader SKEPTIC, T049".
25. §8, the bold sentence. "Hence, given their computer-aided theorem, $\rho_\infty\le\frac43$ on every cubic core with $N\le16$ ($N\le10$ from the refereed version as printed, $N\le12$ with the draft's repair) and on every CHP class with $n\le11$ ($n\le9$): that is every one of the 3,493 cores of Conjecture 3P's evidence row." → "Hence, given their computer-aided theorem in the $n+8$ form of the draft (an unrefereed preprint), $\rho_\infty\le\frac43$ on every cubic core with $N\le16$ (from the refereed $n+6$ statement: $N\le12$, of which $N\le10$ is safe as printed and $N=12$ needs the draft's repair) and on every CHP class with $n\le11$ (from $n+6$: $n\le9$; as printed: $n\le8$): that is every one of the 3,493 cores of Conjecture 3P's evidence row; the cores $C+2M$ and $F+2M$ with $N=14$ and the CHP classes with $n=10$ and more than $n+6$ edges need the draft."
26. §8 table, row "$\rho_\infty\le\frac43$ on cores with at most $N+8$ edges". "**known**, computer-aided" → "**known** up to $N+6$ edges (refereed; computer-aided, floating-point LP), claimed up to $N+8$ (unrefereed draft)"; "(SCHOLAR, single reader)" → "(SCHOLAR; second reader SKEPTIC, T049)".
27. §9, head of the single-reader list. "(T042 §7, updated)." → "(T042 §7, updated; **updated again by the SKEPTIC's last reading, T049**: items 1, 2, 4, 5 and the bound of item 3 were read line by line and found sound, and the computation of item 6 was read; they are kept in the list, marked, so that the history stays visible. What is single-reader after T049: the float conjectures of item 3, the reading of item 6, items 7, 8, 9)."
28. §9 item 1. "No line-by-line second reading." → "**Read line by line by the SKEPTIC, T049: sound** (the invariant, the marginals, and the use of $h_S=0$ at the last child of a vertex-free set were re-derived)."
29. §9 item 2. "its author only." → "**Read by the SKEPTIC, T049: sound.**"
30. §9 item 3. After "(INTUITIONIST T039 §5; §3.3)." added "**Read by the SKEPTIC, T049: sound for a ring of $r$ squares** (two squares used through their rung pairs would cut the ring into two cycles)."
31. §9 item 4. Added at the end "**Read by the SKEPTIC, T049: sound** (a finite set of tours against a compact convex set of normalised costs)."
32. §9 item 5. "none read by a second member:" → "all read by the SKEPTIC in T049 and found sound (PL$^*$(2) for pieces with at least three vertices):".
33. §9 item 6. "**believed**; the audited statement is Lemma U with its ceiling." → "the computation at the port was read by the SKEPTIC, T049, and is correct in its model (boundary state = the tree's pair); the reading "a correlation of $0.01$ in every piece" stays **believed**; the audited statement is Lemma U with its ceiling."
34. §9, Programme A, definition of a piece. "is a subtour point with a root $r$" → "is a subtour point on at least three vertices with a root $r$".
35. §9, "What is known about PL$^*$". "(VISIONARY, review round, single reader)" → "(VISIONARY, review round; second reader SKEPTIC, T049: every $v\ne r$ has a tree edge off $E(v,r)$ because $|P-r|\ge2$)".
36. §9, Candidates. "so (A2) holds there (VISIONARY, review round, single reader)" → "so (A2) holds there (VISIONARY, review round; second reader SKEPTIC, T049)".
37. §10, SKEPTIC line. After "the independent recomputation of the rigid cores (T042)" added "; the last reading, with the second readings of Theorem HC₀ "if", HT($\frac32$) and the short proofs of the review round (T049)".
38. §10, Notebook line. "V-112 to V-134 (V-131 to V-133 by the SKEPTIC at T042; V-134: …" → "V-112 to V-135 (V-131 to V-133 by the SKEPTIC at T042; V-135: the second readings of T049; V-134: …".

No number, no statement of a theorem and no conjecture was changed, except the scope notes in edits 5, 13, 25, 26 and 34, each of which makes a sentence say less.

## 8. Answer

**Do I stand behind this write-up as stated?** Yes, as it stands after the edits above. Nothing is missing that I can name. What a reader should keep in mind is in the report itself: the best ratio proven is the old $\frac32$; R($\frac32$) at all data is open; PL$^*$ is known at no $\rho<2$; half-integrality is an unproven restriction; the $n+8$ theorem of Villa et al. is a draft and their computation is floating-point; five sources remain unread.

**Status.** Proven (second readings, this turn): HC₀ "if"; HT($\frac32$); the necklace bound; the static count; the unscoped form; the minimax remark; PL$^*$(2), the unique pair law, the lower bound 2; the convexity remark. Checked: Lean statements of six files and two extra axiom runs; the counts of §3; Villa et al. opened and compared. Believed: the reading "correlation $0.01$". Not claimed: any ratio below $\frac32$.
