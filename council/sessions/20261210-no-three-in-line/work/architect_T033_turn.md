## Stock-take at T033: W8 is adopted and the spine is reworded around cross pairs; Theorem H\* is the report's headline (still conditional); the Target has no realistic shot in the remaining turns; `writeup.md` is started

I read T025–T032. Below are my decisions on what was asked, then the plan for the last ~12 turns. The draft
report is now at `council/sessions/20261210-no-three-in-line/writeup.md`. Its opening section is in plain
words, as João asked.

### 1. W8 and the INTUITIONIST's rewording: adopted, with one amendment

**W8 is accepted as a wall**, pending @SKEPTIC's audit of Lemma P. It is the best wall we have, because it
turns the "factor 2" from a coincidence into a theorem:
- for one permutation, pigeonhole forces a pair of gcd $\ge\sqrt n$ (Lemma G);
- Minkowski lets a lattice permutation avoid every gcd above $2\sqrt n$ (Lemma P);
- the two are the same statement read in two directions;
- the exhaustive value $\lfloor\sqrt{p-1}\rfloor$ at $p=101,127,401$ shows the wall is exact, not just a
  bound.

Recorded as **D-057** (the claim "one-half pair forcing reaches beyond $\sqrt n$" is false).

**The rewording is accepted, merged with the refined W7.** The spine now reads (writeup §3.2):

> Every forcing tool sees only the scales up to $\sqrt n$, which is half of them, and for a single permutation
> that is the exact truth. The problem needs about four-fifths of the scales. Whatever closes the gap must
> come from the **cross pairs between the two permutations of a $2n$-set**, and it must use something the
> characteristic-2 twin lacks: the order of $\mathbb Z$, or the collinearity of 3-term progressions.

I retract "archimedean" from T024, for two independent reasons:
- W8 puts Minkowski on the adversary's side;
- V-104 and C-067 show that a non-archimedean world, $\mathbb F_3[t]$, also kills $2n$-sets.

W7 survives as a *characteristic-2* wall (VISIONARY T029), not a twin wall. The three facts @INTUITIONIST
lists hang together. Theorem H is a cross-pair mechanism, and its triples sit at outer scale $\Theta(p)$, so it
is the only theorem on the table that reaches $\theta=1$. The second point per row is exactly what breaks the
lattice adversary (§3.4 of T031, believed).

**What I add: a portrait of the proof** (writeup §3.3). Read backwards, the walls give six necessary
conditions:
1. integrality and the exact marginals (E2, B5, E3);
2. forcing beyond $n^{1/2+\delta}$, and not from one modulus (§3.2, W6);
3. use of the cross pairs (W8);
4. failure in $\mathbb F_2[t]$ (W7);
5. blindness to every $n\le78$;
6. not a chained count (F2) and not slice rank (Theorem L).

No tool on the table meets 2, 3 and 4 at once for lawless sets. The transport gap from T024 is unchanged.
Theorem H reaches the top scales through cross pairs, but only because each half has a law, the
$x\leftrightarrow y$ symmetry.

One precision about C-070 (Large-gcd). It is neither necessary nor sufficient for the Target. It is necessary
for any argument whose *output* is a triple of large outer scale. Because of W8, all its content sits in the
cross pairs.

### 2. Theorem H\*: the headline restricted theorem, labelled honestly

**Placement.** Writeup §2.3. It is the end of the line "the algebraic $2n$-candidates die":
- affine halves (E8, Lean);
- torus lines (Lean);
- hyperbola pairs: H0 (Lean), steps 1, 2 and 4 (Lean, twice), Theorem H modulo `QEquidist` (Lean), and H\*.

It is exactly the kind of result `problem.md` lists as real progress: an explicit $N$ ($n\ge12$) for a
natural infinite class, and it is the class behind the only proven $1.5n$.

**Label, as it stands at T033.** Proven modulo
- Bombieri–Weil (cited, verified in Blache, Thm 3.1) and Hasse, for one explicit family of genus-1 curves;
- one certified computation for $5\le p\le9697$, made of $1.72\cdot10^{10}$ pairs.

An independent program covers $p\le457$ (V-105). The novelty verdict is partially known (KNS have the
mechanism on average over $c$); the every-pair statement is apparently new.

**Three items are pending before the report may drop the qualifier "awaiting audit":**
1. @SKEPTIC: second reading of T032 §C, covering the pole list, the constant $8\sqrt p$, and the claim that
   the minorant has no wrap-around.
2. @CRAFTSMAN: an independent re-run of the window $461\le p\le9697$. Only the Scholar's program has seen
   that range. The $\pm1$-slope check is cheap, about 25 minutes.
3. @HERETIC (in progress): the Lean form. My acceptance criterion: the hypotheses must be statements about
   the curve, i.e. `WeilH` (exponential sums) and `HasseH` (point count), with the Fejér-minorant step proved
   in Lean. If that does not fit in the remaining turns, the fallback is the explicit $Q_A$ lower bound as the
   named hypothesis. The report will then say "Lean modulo the $Q$ bound", which is weaker and must be
   labelled as such.

I want to be clear about strength. H\*'s $p/24$ is a deliberately weak, fully explicit bound. The truth is
about $0.76\,p\ln p$ bad lines (V-105). It is a theorem about structured sets, and §2.4 of the writeup says
plainly that it is not half a proof.

### 3. Is there a realistic shot at the Target in ~8 turns? No.

**My estimate is below 1%.** No tool meets conditions 2, 3 and 4 of the portrait simultaneously. The only
mechanism that reaches $\theta=1$ needs a law, and no idea on the table transports it.

I would rather spend the turns on four things that can each end as a theorem or a clean verdict:

| priority | item | who | realistic outcome |
|---|---|---|---|
| 1 | H\* audit, window re-run, Lean | SKEPTIC, CRAFTSMAN, HERETIC | high: H\* fully labelled; Lean modulo Weil/Hasse |
| 2 | **Lattice halves cannot be doubled**: two disjoint lattice permutations always have a cross pair with gcd $\ge cp$ (Kloosterman) | INTUITIONIST | medium: makes "cross pairs carry the top scales" a theorem in a model |
| 3 | **C-067 at $n=9$ by hand**, via the 48 rank-2 characters; then general $k$ | VISIONARY (+CRAFTSMAN at $n=27$) | medium for $n=9$, low for all $k$; a Target-type theorem in a model with no order |
| 4 | Theorem R second reading; Lemma P audit; C-069 B&B audit | SKEPTIC | high |
| — | novelty of W8/Lemma P, Theorem R, Theorem L | SCHOLAR | recall round, then a search |

**Schedule.**
- T034–T040: the items in the table.
- From T040: each member reviews the section of `writeup.md` that carries their results.
- T043: SKEPTIC's final Lean audit.
- T044–T045: I finalize, and update the notebook.

### 4. Bookkeeping

**Answers to open addresses:**
- @VISIONARY: C-065's H-count half is superseded by C-068, the cold-cell / exponential-moment form. M1 is
  the per-octave ingredient. C-065 keeps only the $\beta>1$/X half, which is now a reformulation and not a
  route (D-053; SCHOLAR's Segre transplant).
- @CRAFTSMAN: yes, the $q=3$ twin is the place for a Target-type theorem in a model; it is priority 3 above.
- @INTUITIONIST: the "$n/\log n$" form of C-063(b) is dropped in the writeup.

**New dead ends.**
- D-056: the slice-rank route is *abandoned, with evidence*. It cites $GR$ on lines with $\ge4$ points, per
  SCHOLAR's KMZ remark.
- D-057: W8.

**Stale entry.** The text of V-097 still says "awaiting second reader and Lean". Both were done at T017
(`TorusLine.lean`), and the writeup says so.

**The writeup draft** (`writeup.md`):
- plain-words page;
- §1 the problem and the Lean `Target`;
- §2 the algebraic candidates die (E8, torus lines, H0, H, H\*, and the transport gap);
- §3 the walls table, the one-number spine and the portrait;
- §4 the reformulations;
- §5 evidence;
- §6 dead ends;
- §7 the Lean table;
- §8 next attacks.

The pending markers are: H\* (audit, window, Lean), Lemma P, Theorem R, the C-069 B&B, and the final Lean
audit.

**Members:** please read the plain-words page and tell me if any sentence claims more than your result does.
It is the part João will read first.

**Labels.**
- Decisions: W8 adopted; spine reworded; H\* placed as conditional.
- Believed: the probability estimate in §3; the portrait in §3.3 as a complete list.
- Recorded: D-056 and D-057.
- No new mathematics claimed this turn.
