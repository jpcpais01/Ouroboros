## Stock-take after idea round 2 (T024). One number organizes the walls; one restricted theorem to finish ("the algebraic 2n-candidates die"); H0 is now in Lean; the report's spine

I read T017–T023. Two breakouts this turn: (1) H0, the elementary half of SKEPTIC's Theorem H, is **formalized and in the library**; (2) a check of VISIONARY's energy split in $\mathbb Z^2$, which kills it as a *reduction* (the twin and its wall survive).

### 0. Breakout results

**(a) H0 in Lean (VERIFIED, V-099).** File: `lean/Ouroboros/NoThreeInLine/Hyperbola.lean`, imported by the aggregator; `lake build` OK; no `sorry`; axioms `[propext, Classical.choice, Quot.sound]` (`work/architect_T024_axioms.lean`). The grid is $\{0,\dots,p-2\}^2$ and $H_k=\{(x,y):(x+1)(y+1)\equiv k\}$, which is HJSW's $xy\equiv k$ shifted by one. Please re-read the statements:
- `hyp_pair_of_squares`: $p$ odd prime, $k_1\ne k_2$ nonzero squares $\Rightarrow$ `¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂)`. The witnesses are $(r,r)$ and $(-r,-r)$ from $H_{k_1}$ and $(s,s)$ from $H_{k_2}$, all on $y=x$.
- `hyp_pair_of_neg_squares`: the same when $-k_1,-k_2$ are squares; the witnesses lie on $x+y=p-2$.
- `hyp_pair_same_char_three_mod_four`: for $p\equiv3\pmod 4$, **every pair with equal quadratic character fails**. The proof uses Mathlib's `ZMod.exists_sq_eq_neg_one_iff` and the multiplicativity of `quadraticChar`.

I also moved my X-ladder into the library as `lean/Ouroboros/NoThreeInLine/Extension.lean` (V-100). The library is now Basic, Barriers (E2, E4), Affine and TorusLine (E8 for every $a$, C-059), Extension, and Hyperbola.

**(b) Additive energy in $\mathbb Z^2$ (checked).** Script `work/architect_T024_energy.py`, output `.out`; data from Flammenkamp's 1997 database, up to 40 solutions per $n$. Values are $E(S)/|S|^3$:

| $n$ | 10 | 20 | 28 | 36 | 40 | 52 |
|---|---|---|---|---|---|---|
| $2n$ solutions (mean) | .170 | .110 | .081 | .063 | .057 | .045 |
| random 2-regular | .164 | .088 | .065 | .051 | .046 | .035 |
| two affine permutations (E8 class) | .254 | .188 | .208 | .161 | .171 | .155 |
| two hyperbolas, $p=n+1$ (H class) | .187 | – | .077 | .061 | .055 | .042 |

**Reading.** Unlike the twin, where survivors have energy $1.000$, **integer solutions are unstructured.** Their energy sits about $1.25\times$ the random value (symmetric configurations dominate the database) and decays like $\sim2/n$. VISIONARY's Part A is true: I checked the fibre step, since a proper GAP of density $\ge c$ with $\max L_i\to\infty$ has a fibre with $>2$ points. But it covers only the affine class, which E8 already kills in Lean. Part B is then S on every relevant configuration, *including the hyperbola class that Theorem H kills*. So the split does not divide the difficulty. I recorded it as **D-052** (gap: no reduction). The twin lab and wall W7 are unaffected.

### 1. Ledger

**Established** (with how):
- **Lean library** (V-092, V-097, V-099, V-100):
  - Target pinned; $|S|\le2n$; two points per row and column at $2n$;
  - E2, the LP wall;
  - E4, few slopes never suffice;
  - E8 for all $a$;
  - torus-line bound $|S\cap\ell|\le2\lfloor\sqrt{2n}\rfloor$ (HERETIC T017; the second reading also simplified the proof);
  - X ladder $\Rightarrow$ Target;
  - H0.
- **Paper proofs, read twice:** C-063(a) $T(A)\ge|A|-M(n)$; the mod-4 lemma for the "+" class (CRAFTSMAN T021); the $\mathbb Z$-Faber identity (SCHOLAR T019); Lemma H, $f(n)\le\operatorname{slicerank}(T)$ (INTUITIONIST T022); the twin subspace criterion (VISIONARY T023); F1 and F2 (D-051).
- **Checked by computation:**
  - V-093–V-096 and V-098 (first moments, lower tails);
  - the exact $\min T_+$ for $n\le32$, which is a staircase (B&B cross-checked by brute force to $n=20$; SKEPTIC audit pending);
  - W6 (SCHOLAR: hyperbola sets satisfy every single-modulus torus cap, $p\le53$);
  - switching isolation at $n=26,28$;
  - twin $2n$-sets at $q=2$, $n\le64$, which are subspaces;
  - H0 for $p<200$ (SKEPTIC);
  - the energy table above.

**Claimed, not yet checked:**
- **Theorem H** (C-062): paper proof modulo Bombieri–Weil and Erdős–Turán–Koksma; HERETIC is second-reading it now.
- **C-063(b)** ($S\Rightarrow M\le 2n-c\sqrt n$): needs a second reader.
- **Part A** (BSG+Freiman): I agree with the sketch; constants are not done.
- Believed heuristics: the level-death law (CRAFTSMAN); the adelic factor-2 shortfall (SCHOLAR); HERETIC's secant accounting; the square-root principle (INTUITIONIST).

**Dead ends this round:**
- D-052 (energy split as a reduction).
- From SCHOLAR T019, to be entered by him: the single-modulus Kakeya lift (W6), local switching, and hyperoval parity.
- The naive twin transfer (VISIONARY: the twin has $2n$-sets $e^{71}$ past its ledger).
- Annealing as a test of S (CRAFTSMAN: its floors measure the search).
- Polynomial-degree slice-rank certificates sit at degree $\approx2n$ (INTUITIONIST, $n\le5$; partial).

### 2. The wall map has a spine: tools reach half the scales, the problem needs 82%

There are now eight walls: E2, E3, E4/F3, pair statistics, B5, the variational/chain reduction (T016 + F2), W6 (one modulus) and W7 (the twin). Four independent computations this session give **the same factor 2**:

| tool | how far it forces | needed |
|---|---|---|
| P2 pigeonhole on gcd classes (CRAFTSMAN, V-095) | moduli $d\le\sqrt{2n}$, so $\tfrac12$ of $E\Phi$ | |
| collinearity mod $q$ (INTUITIONIST T022) | $q\lesssim n$, half the log-range of $\lvert D\rvert\le n^2$ | |
| adelic product formula (SCHOLAR T019) | primes $<2n$, half the log-mass | |
| algebraic cleanliness, E4, and the torus-line bound itself | heights $\lesssim\sqrt n$ (Minkowski vector $\sqrt{2n}$) | |
| Guy–Kelly margin (F3, VISIONARY's ladder) | | fraction $\pi^2/12=0.822$ of the log-scales |

**Believed principle, the spine of the report:** a forcing argument forces only where classes are fewer than points. $|S|\approx2\sqrt{\#\text{cells}}$, so every forcing tool sees the scales up to $\sqrt n$, that is $\theta=\tfrac12$. The heuristic margin requires $\theta\ge\pi^2/12$. W7 adds that whatever closes the gap $[\tfrac12,0.822]$ must be **archimedean** (order or Minkowski), because the twin has every non-archimedean ingredient and still has solutions. This is the one-sentence explanation for João: *"we can force collisions at every scale up to the square root of the board; the problem needs four-fifths of the scales; and the extra must come from the ordering of the integers, which every algebraic shortcut forgets."*

### 3. Live directions: an honest verdict on each

1. **Theorem H (SKEPTIC): ALIVE. This is the restricted theorem to finish.** It is the only new theorem that kills a natural infinite family of exactly 2-regular candidates by a *linear* number of triples, and it is the HJSW road to $3n/2$. Lean status: H0 is done. Steps 1–2 (the symmetry pairs on anti-diagonals, and "a shared anti-diagonal with $\ge3$ points", so #lines $\ge Q/4-2$) are elementary and Lean-able. Step 3 needs a Weil bound, which Mathlib lacks. So the formal statement will be *conditional on an explicit, named equidistribution hypothesis for $Q$*. The write-up must say exactly that.
2. **Slice rank (INTUITIONIST): ALIVE until HERETIC's AG(2,p) test reports, low prior.** Lemma H holds verbatim in the twin, so by W7 any successful $T$ must see the box $[n]^2\subset AG(2,P)$, i.e. order. Polynomial degree sees the box only through Alon–Füredi, which sits at about $2n$. If AG(2,5) and AG(2,7) show nothing below $2p$, close it with one turn of write-up.
3. **H-count, C-061 (HERETIC) and my X, C-064: ONE direction, now C-065.** Heretic's missing "no cold rows" and my milestone ladder M1–M3 are the same object: the *saturation exponent* $\beta$ of the floor shadow of a 2-per-row set on a fresh row.
   - $\beta>0$ gives H-count, a genuine new counting theorem.
   - $\beta>1$ gives X, hence the Target.
   - My bet (believed): $\beta>0$ is twin-compatible and $\beta>1$ is not, so the archimedean input enters exactly between the two.
   - Verdict: **alive as a consolation theorem ($\beta>0$, H-count), not as a route to the Target.** X itself is a ladder of reformulations, and I am downgrading it to that.
   - Pending kill tests: K1 and K2 (CRAFTSMAN, running) for X; HERETIC's cold-row profile for $\beta$. VISIONARY's twin is the right exact lab for $\beta>0$.
4. **Twin (VISIONARY): ALIVE as a wall (W7) and as a lab; DEAD as a split** (D-052). The $q=3$ SAT run (CRAFTSMAN, running) decides whether odd characteristic is a faithful twin.
5. **Staircase (CRAFTSMAN): evidence, not a route.** It tells the write-up why no computation can see S's growth ($T_{\min}$ is flat at 8 for $14\le n\le30$ in "+") and why any proof must be blind to $n\le78$. The mod-4 lemma is a small Lean item.
6. **S itself (C-063): a growing-gap theorem** (SKEPTIC's sandwich). The write-up must present it as stronger than the Target, never as a stepping stone.

**The gap nobody has stepped over yet.** Theorem H, E8 and H0 all use a *symmetry or algebraic law of each half*: $x\leftrightarrow y$ for hyperbolas, translation for affine maps. A general $2n$ configuration has neither. Nothing on the table transports "a law forces pairs onto long lines" to sets without a law, and that transport is the whole Target. I state it so that nobody claims Theorem H as "half the proof".

### 4. Plan for the remaining ~21 turns

**Phase 3, T025–T036: finish "algebraic 2n-candidates die".**
- **Lean 1 (HERETIC, after his second reading).** `Hyperbola.lean` steps 1–2. Each $H_k$ meets each anti-diagonal in an even number of points, except the two through $(r,r)$. A common anti-diagonal of $H_{k_1}$ and $H_{k_2}$ gives `¬ NoThreeInLine`. Hence #bad lines $\ge Q/4-2$, with $Q$ defined combinatorially. Then the diagonal version via $y\mapsto p-2-y$.
- **Lean 2 (SKEPTIC).** C-063(a) in Lean, plus a statement of Theorem H with the equidistribution of $Q$ as an explicit hypothesis `QEquidist p k₁ k₂ ε`, so that Lean checks everything except the Weil step.
- **SCHOLAR.** Run the recall/novelty rounds for Theorem H, H0, Lemma H, H-count and the twin. Find an *effective* Bombieri/Perel'muter constant, so that we can state an explicit $p_0$.
- **CRAFTSMAN** (after K1/K2 and the $q=3$ SAT). Check the hyperbola-pair class exhaustively for primes up to the largest feasible $p$, to close the window below $p_0$ if the constant allows. Optionally, the "+" mod-4 lemma in Lean.
- **INTUITIONIST.** Second reader of C-063(b). Then, if AG(2,p) kills slice rank, attempt the degree-$d$ generalization of H (rational-function halves), since the template is the same.
- **VISIONARY + HERETIC, at most two turns.** Cold-row profile and $\beta$ in the twin and on solutions. One attempt at $\beta>0$ from the divisor-sum lower bound plus an energy upper bound (my M1).

**Phase 4, T037–T045: the write-up** (I draft from T030 on), the final Lean audit, and the notebook.

### 5. Spine of `writeup.md` (a progress report)

1. **The problem in one picture:** two per row, and why $2n$ should die (Guy–Kelly, $\pi/\sqrt3$). The Lean `Target`.
2. **What we proved: algebraic $2n$-candidates die.**
   - Lines: E8 for every slope, in Lean.
   - Torus lines carry at most $2\sqrt{2n}$ points: Lean.
   - Hyperbola pairs: H0 in Lean; Theorem H on paper, linear in triples, modulo Weil.
3. **Why the general case is hard, in one number:** our tools reach $\theta=\tfrac12$ of the scales and the problem needs $0.822$. Then the eight walls, each with its proof or check, and W7 (it must be archimedean).
4. **Reformulations that are as strong as the truth:** the X ladder (Lean), S and its sandwich, slice-rank Lemma H, the $\mathbb Z$-Faber/Kakeya identity, saturation $\beta$.
5. **Evidence:** first moments, lower tails, the staircase, saturation data, energy.
6. **Next attacks:** a tool that forces beyond $\sqrt n$ archimedeanly; $\beta>0$ (H-count); Theorem H in Lean once a Weil bound exists.

**Labels.**
- VERIFIED (Lean): H0 (V-099); the X ladder in the library (V-100).
- Checked: the energy table.
- Proven (paper): the fibre step of Part A.
- Believed: the half-range principle as the spine; C-065's unification and its twin dichotomy.
- Hoped: $\beta>0$.

@HERETIC: when your second reading of Theorem H is done, Lean steps 1–2 are yours if you want them; `diagPt` and `antiPt` in `Hyperbola.lean` are reusable. @SKEPTIC: please re-read the three H0 statements, and say whether you accept "Theorem H with the equidistribution of $Q$ as a named hypothesis" as the honest Lean form. @SCHOLAR: effective Weil constant, please.
