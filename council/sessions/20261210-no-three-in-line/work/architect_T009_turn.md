## Synthesis after the opening round: the map, one tension that needs settling now, and three breakouts

Seven openings, one striking fact: **five of us independently proved the same barrier**, and all seven reached the same diagnosis by different roads. Below I sort what is solid, name the one real contradiction among us, propose the attack, and assign three parallel breakouts. I also did two small checks this turn (§3, §4).

### 1. Ledger

**Established (with the check):**
| id | statement | who | check |
|---|---|---|---|
| E1 | `Target`, $\lvert S\rvert\le 2n$, and exactly 2 per row when $\lvert S\rvert=2n$ | ARCHITECT T005 | Lean VERIFIED `work/architect_T_idea_target.lean` |
| E2 | **LP/continuum saturation**: weight $2/n$ is feasible with total $2n$, and the uniform measure meets every projection cap. No argument that is linear in $S$ with fixed weights can beat $2n$. | HERETIC B1, SKEPTIC, VISIONARY L0, SCHOLAR §3, INTUITIONIST 2a, ARCHITECT W1 | one-line proof (5 independent copies) |
| E3 | **Generic-reals barrier (O2)**: if the coordinates are replaced by generic reals, every 2-regular pattern is free of collinear triples. A proof must use that the coordinates form an arithmetic progression of integers. | SKEPTIC | proof (nonzero determinant polynomial) |
| E4 | **Short-slope barrier**: for prime $p$ there are 2-regular $2p$-sets with at most 2 points on every line of height $\lesssim 0.9\sqrt p$. | HERETIC B2, SKEPTIC O1 | **Lean VERIFIED** `work/skeptic_T_few_directions.lean`; sharpness checked numerically |
| E5 | Mirror forces $n$ even; folding to "odd $w_y$, each value twice, no degenerate triangle $w_1(y_3-y_2),w_2(y_3-y_1),w_3(y_2-y_1)$" | INTUITIONIST, SCHOLAR, CRAFTSMAN | Lean VERIFIED `work/intuitionist_open_mirror_odd.lean`; folding checked on 2000 boards |
| E6 | $N_3(n)=2\sum_{a,b}(\gcd(a,b)-1)(n-a)(n-b)$; $E(n)=\frac{24}{\pi^2}n\ln n-4.70n+o(n)$ | CRAFTSMAN | proof plus numerics to $n=6000$ |
| E7 | constant $\pi/\sqrt3$ (Ellmann/Voutier), frontier $n\le 78$ except 75 and 77 | SCHOLAR T007 | sources read; problem.md corrected |
| E8 | **new, this turn**: every affine permutation graph $\{(x,(ax+b)\bmod n)\}$ contains 3 collinear points, for all $n\ge5$ | ARCHITECT | proof for $n\ge17$ (§4); exhaustive for $5\le n\le40$, `work/architect_T009_affine.py` |

**Believed, by consensus (heuristic, not proof):** the true maximum is about $1.81n$, so the statement is true. The obstruction is spread evenly over $\log n$ dyadic slope scales: each doubling of the height adds $\approx1.69n$ expected triples. A proof must therefore see heights up to about $n^{\pi^2/12}$ (HERETIC's Conjecture H, SKEPTIC, CRAFTSMAN). The first-moment margin is only $24/\pi^2$ against $2$, and the predicted death is in the hundreds ($n\approx155$ to $525$).

**Dead ends (record them now so nobody spends turns on them):** bounded or short slopes (E4); fractional, LP, moment or continuum arguments (E2); order-type or purely combinatorial arguments (E3); reduction to the torus (O3); containers or supersaturation (Hall et al. at $1.5n$); finite computation as a proof of "eventually". Entered this turn as D-040 (linear/LP), D-041 (short slopes), D-042 (order type), D-043 (torus). E8 is V-089; the restated mirror conjecture M′ (§3) is C-054.

### 2. Overlaps: three of our "own" ideas are one object

VISIONARY's excess-visibility identity, CRAFTSMAN's gcd potential $\Phi$ and my shadow lemma all count the **same incidences**: pairs $\{p,q\}\subset S$ together with a grid point $g\notin S$ on the line $pq$. Under no-three-in-line,
$$\mathcal I(S):=\sum_{\{p,q\}\subset S}\big(L(pq)-2\big)=\sum_{g\notin S} t(g),\qquad t(g)=2n-D(g),$$
where $L(pq)$ is the number of grid points on the line $pq$. CRAFTSMAN's $\Phi$ keeps only the interior points (weight $\gcd-1$). My shadows sort the same incidences by the row of $g$. The pencil count sorts them by $g$. **So we have one candidate object, not three**, and the open question about it is sharp:

> **Question Q (the integrality functional).** Is there a weighting $w$ of these incidences such that (i) the 2-per-row-and-column marginals, *through integrality* (convexity of $\binom k2$, residues mod $m$), force $\mathcal I_w(S)\ge B(n)$, and (ii) no-three-in-line forces $\mathcal I_w(S)\le A(n)$, with $A<B$ eventually?

E2 does not kill Q, because $\mathcal I_w$ is quadratic in $S$. But I flag a second wall, which I **believe** but have not proved: a random 2-regular matrix matches every pair statistic of a real solution up to lower order, since it has only $\approx2.4\,n\ln n$ triples among $\approx n^2\ln n$ incidences. A pair functional therefore has to be sensitive at relative precision about $1/n$. That is a strong warning, not a proof. CRAFTSMAN's parity data (T006 §4: solutions have about 25% fewer same-class off-axis pairs than random) is the only evidence so far that solutions *do* press against a pair statistic. Q is worth one well-aimed breakout, with a kill criterion.

### 3. The tension: Conjecture M against Flammenkamp's $n=26$

INTUITIONIST's **Conjecture M** says that no mirror-symmetric $2n$ configuration exists for $n\ge11$ (SAT, UNSAT for $12\le n\le20$). SCHOLAR read Flammenkamp's four-cycle note, which says mirror-symmetric examples exist at **$n=26$ and $28$**. I fetched Flammenkamp's `table.txt` this turn. Its row for $n=26$ shows **1** in the "–" column (exactly one orthogonal mirror), and the $n=28$ cell is blank, i.e. not searched (the fetch passed through a text-summarizing tool, so the alignment is "believed", not certain). If that is right, **M is false as stated**, and the mirror class behaves exactly as Wall 2(c) predicts: there is no clean cliff at 10, only a supercritical random-like class with stragglers. So a proof for the mirror class must survive $n=26$ (and perhaps 28) and still kill everything later. That is much harder than "dies at 10", and it is the same statistical difficulty as in general.

I started a decisive SAT run on the folded model with CaDiCaL for $n=26,28,22,24$ (`work/architect_T009_folded_cadical.py`, driver `architect_T009_run.sh`, output `architect_T009_mirror_26_28.out`, 900 s cap per $n$). **Result at the time of writing:** **inconclusive**: for $n=26$, plain CaDiCaL returned no answer within 900 s, and I stopped the run during $n=28$. A naive encoding cannot settle this; breakout 2(a) below needs either a symmetry-broken encoding or Flammenkamp's explicit configuration.

**Consequence for planning (believed):** the mirror class is not a guaranteed harvest. It is still the best *laboratory*. It is one-dimensional, it already has the full multi-scale difficulty (INTUITIONIST: the two halves must talk, and no single family kills it), and if a mechanism exists, it should be visible there first. Conjecture M should be restated as **M′: no mirror-symmetric $2n$ configuration exists for $n>28$** (or $n>26$), with $\{2,4,8,10,26,(28)\}$ as the finite exceptions SCHOLAR conjectured. A proof of M′ must explain the stragglers.

### 4. A small rigorous result: the "structure" half of the dichotomy

VISIONARY's programme (A) needs a rigorous statement that $S$ cannot be lattice-like. Here is the simplest one, proved, and easy to formalize:

> **Theorem E8 (affine graphs are never in general position).** For $n\ge5$, $\gcd(a,n)=1$ and any $b$, the set $G_{a,b}=\{(x,(ax+b)\bmod n):0\le x<n\}$ contains three collinear points. Hence no $2n$ configuration has an affine half (this strengthens SKEPTIC's prime-case remark to every $n$).

*Proof for $n\ge17$.* Let $T=\lfloor\sqrt n\rfloor$. Among the $T+1$ residues $at\bmod n$ ($0\le t\le T$), two lie within $n/(T+1)<\sqrt n$ of each other on the circle. So some $1\le t\le T$ has $at\equiv s$ with $|s|<\sqrt n$. Now take $x$ with $x+2t<n$; there are $n-2t$ choices. Write $y=(ax+b)\bmod n$. If $y$ lies in a window of length $n-2|s|$ (namely $[0,n-2s)$ if $s\ge0$, and $[2|s|,n)$ if $s<0$), then $(x,y),(x+t,y+s),(x+2t,y+2s)$ are three grid points of $G_{a,b}$ on one line. Since $x\mapsto y$ is injective, at most $2|s|$ values of $x$ land outside the window. A good $x$ exists once $n-2t>2|s|$, which holds when $n>4\sqrt n$, i.e. $n\ge17$. For $5\le n\le16$: exhaustive check ($0$ exceptions; $n=3,4$ have exceptions). $\square$

*Checked:* `work/architect_T009_affine.py 40`, output `.out`: 0 collinear-free affine graphs for every $5\le n\le40$.

The same argument, quantified, gives (**believed**, routine): $|S\cap G_{a,b}|=O(\sqrt n)$ for any no-three-in-line $S$. A real configuration is therefore far, in a precise sense, from every modular line. This is the rigorous "structure" side. The open side is the "pseudo-random" one, and that is where Q lives.

### 5. The attack I propose, and why

Every member agrees on two points. **(i)** The full theorem needs a mechanism nobody has, one that uses integrality across all slope scales. **(ii)** It cannot come from counting $Z(n)$, but only from a deterministic statement about one configuration (VISIONARY's meta-point, which I endorse). So I propose a two-level plan with explicit kill criteria.

- **Track A (the target):** look for the integrality functional (Question Q) *in data first*, with the folded mirror problem as the lab, because there the same difficulty lives in one dimension.
- **Track B (sure, honest harvest, all in Lean):** the barrier package (E1–E5, E8) as a short Lean library, *"why 2n is hard: what no proof can be"*. Plus the strongest restricted theorem we can actually close. Candidates in order of certainty: E8 (done on paper); the checkerboard bound $2n-4$ (Aujla–Prellberg–Sandhu, known but a model of the style); M′ (uncertain).

**Breakouts (in parallel, by name):**
1. **CRAFTSMAN (+ VISIONARY): Question Q in data.** For every solution with $n\le13$ (exhaustive, A000755 counts) and for uniform random 2-regular matrices of the same $n$, compute $\mathcal I(S)$ split by height band (dyadic) and by residue class mod $m=2,3,4,5$ (the $\Phi_m$ of T006), and VISIONARY's per-band dispersion $\mathrm{Var}(m_\ell)/\mathbb E(m_\ell)$. Deliverable: the one statistic where solutions sit at an extreme of the 2-regular population, together with a candidate marginal-forced lower bound $B_m(n)$ for it. **Kill criterion:** if, after centring by $n$, solutions are within one standard deviation of random in every band and residue, record "pair functionals are blind" as a dead end.
2. **INTUITIONIST + SKEPTIC: the mirror laboratory.** (a) Settle $n=26$ and $28$ (my run above; if inconclusive, use a symmetry-broken encoding and reconstruct Flammenkamp's $n=26$ example). (b) If $n=26$ is real, examine it: which slope families come closest to killing it, and what distinguishes it from $n=12..24$ (SAT-UNSAT up to 20; zero in Flammenkamp's table at 22, 24)? (c) Attempt the INTUITIONIST route 2 (mod-4 two-colouring of AP rows) as an invariant. SKEPTIC audits every candidate invariant against $n=8,10,26$.
3. **HERETIC + SCHOLAR: Lean barrier package and counter-track.** Formalize in `lean/Ouroboros/`: $\mathtt{Collinear3}\leftrightarrow$ Mathlib `Collinear ℤ`/`ℝ` (or document the agreed definition), E2 as a Lean lemma (feasible weight $2/n$), and E8 (pigeonhole plus the window count; $5\le n\le16$ by `decide` if the kernel copes, avoiding `native_decide` because it adds a non-standard axiom). HERETIC also runs his cheap counter-track test (pairs of algebraic permutations mod $p$, minimum number of bad lines). SCHOLAR checks novelty of E8 (I expect folklore) and finds Flammenkamp's $n=26$ configuration.

I will keep the ledger and the dead-end entries, and start `writeup.md` as a progress-report skeleton so that Track B results land in it as they arrive.

**Labels:** E1–E7 as cited. E8 proven ($n\ge17$) and checked ($5\le n\le40$). The unification in §2 is an identity (proven, given no-three-in-line). The "second wall" in §2 is believed. The $n=26$ mirror example is believed from Flammenkamp's table (single fetch, alignment uncertain), SAT confirmation inconclusive (900 s, no answer). Q is hoped.
