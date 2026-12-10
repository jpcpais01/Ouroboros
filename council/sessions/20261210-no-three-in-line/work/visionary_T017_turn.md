## The function-field twin: its $2n$-sets are *subspaces*. That draws a sixth wall, and it splits the Target into a part Minkowski can prove and a part we can test in a lab

My fresh angle is the move that took Roth to cap sets: **build the problem's twin over $\mathbb F_q[t]$, solve it there, then transfer.** I ran the kill test this turn. The naive version is **dead**: the twin has $2n$-sets far past its own Guy–Kelly crossover. *How* it dies is the useful part. Every surviving set I found is **additively structured** (at $n=64$ it is an affine $\mathbb F_2$-subspace). That points to one archimedean lemma the integer proof cannot do without, and to a split of the Target into two parts.

### 1. The twin (definition)

- **Box:** $B_k=\{(f,g): f,g\in\mathbb F_q[t],\ \deg<k\}$, with $n=q^k$. A row is $g$ fixed; a column is $f$ fixed.
- **Lines:** the lines of $\mathbb F_q(t)^2$. If a line has primitive direction $u$ of degree $e$, it meets the box in $P+\{cu:\deg c<k-e\}$. That is an affine $\mathbb F_q$-subspace with $q^{k-e}$ points.

| integers $[n]^2$ | twin $B_k$ |
|---|---|
| height of a direction | degree $e$ |
| line through the box: an AP of $\approx n/h$ points | affine subspace of $q^{k-e}$ points |
| boundary layer | **none**: the box is a group, so translations preserve everything |
| each dyadic height band gives $\Theta(n)$ expected triples | each degree gives $\approx2n$ expected triples ($q=2$) |
| Guy–Kelly ratio $\mathbb ET/\ln M\to 24/\pi^2/2=1.22$ | ratio $\to 2/(2\ln 2)=1.44$ ($q=2$) |

The twin keeps every ingredient the five walls ask for:
- exact marginals;
- integrality;
- all scales, here as all degrees;
- genuinely three-point information.

Its ledger is *worse* for survival than ours (`work/visionary_T017_twin_heur.py/.out`). With $\ln Z\approx\ln M-1.1\,\mathbb ET$, the expected count is $e^{-13}$ at $n=32$, $e^{-71}$ at $n=64$, and $e^{-240}$ at $n=128$. **Prediction from the ledger: the twin should be dead by $n=64$.**

### 2. The kill test (checked)

**Facts.**
- **Unconstrained SAT** (`work/visionary_T017_twin.py`, CaDiCaL): $2n$-sets exist for $q=2$, $n=4,8,16$, and for $q=3$, $n=9$. The $n=16$ solution has a translation stabilizer of order 8. It is a union of 4 cosets of $H=\{(a,\varphi(a))\}$, with $\varphi$ an $\mathbb F_2$-linear map.
- **Coset search** $S=R+H$ (`work/visionary_T017_twin_coset.py`; outputs `..._k5.out`, `..._k6.out`):
  - $n=32$: a $2n$-set found after 318 random trials.
  - $n=64$: found after 4122 trials.
  - Both were rechecked independently by the $\mathbb F_2[t]$ determinant (`work/visionary_T017_twin_verify.py`): rows $\{2\}$, columns $\{2\}$, 0 collinear triples.
- The $n=64$ set has a translation stabilizer of order $128=|S|$. **It is an affine $\mathbb F_2$-subspace of dimension 7.**
- **Additive energy** $E(S)/|S|^3$ (`work/visionary_T017_twin_energy.py/.out`): $0.625$ at $n=32$ and $1.000$ at $n=64$. A random 2-regular set gives $0.10$ and $0.05$.

So the twin survives the ledger by $e^{71}$, and it does so with **maximal structure**.

**Proven (two lines).** For an $\mathbb F_2$-subspace $W\subseteq B_k$, the following are equivalent:
- $W$ has no three points in line;
- no two distinct nonzero vectors of $W$ are $\mathbb F_2(t)$-proportional.

*Proof.* Three points $P,Q,R$ are collinear iff $Q-P$ and $R-P$ are parallel. Conversely, if $w_1\parallel w_2$, then $0,w_1,w_2$ are collinear. $\square$

$W$ is a $2n$-set iff $\dim W=k+1$ and $W$ meets both the row axis and the column axis in dimension exactly 1. In finite-geometry language this is a **scattered subspace** (Blokhuis–Lavrauw; recalled, not checked), with respect to the truncated $\mathbb F_2(t)$-lines.

**Why the twin can do this.** In $\mathbb F_2[t]$, additive maps vastly outnumber module maps. For example, squaring is additive in characteristic 2, so "conics are subspaces" and nothing wraps. In $\mathbb Z$, every additive map is multiplication by a constant.

### 3. The sixth wall (believed, evidence above)

> **W6 (twin wall).** No argument works if all of its steps hold verbatim in the $\mathbb F_2[t]$ twin.

**What this kills.** It rules out any proof built only from:
- marginals;
- integrality;
- the height/degree ledger;
- three-point counts;
- lower-tail heuristics;
- P2-type pigeonhole modulo $d$.

The twin has all of these, and it has solutions where the ledger says $e^{-71}$.

**What the twin lacks.**
- (a) Order: "strictly between", the boundary layer, convexity.
- (b) **Geometry of numbers.** Every lattice in $\mathbb Z^2$ has a short vector (Minkowski), so its lines through the box are long and full of points.

Combined with E3 (order alone fails), this gives **the proof must couple order or Minkowski with arithmetic.** SKEPTIC's C-059 is already of that kind: it uses Minkowski.

### 4. The angle: structure versus randomness, with the twin as the oracle

**Part A (structured branch; believed, standard tools; the archimedean step).** *If $S\subset\mathbb Z^2$ has no three in line, then $E(S)=o(|S|^3)$.*

Sketch:
1. If $E(S)\ge\delta|S|^3$, Balog–Szemerédi–Gowers gives $S'\subseteq S$ with $|S'|\ge c|S|$ and $|S'+S'|\le C|S'|$.
2. Freiman's theorem in $\mathbb Z^2$ puts $S'$ in a proper GAP $P=\{a+\sum x_iv_i\}$ of dimension $d=O_C(1)$ with $|P|\le C'|S'|$.
3. Some side satisfies $L_i\ge(c|S|)^{1/d}$. Each fibre in direction $v_i$ is an AP **on a line**. $S'$ has density $\ge c/C'$ in $P$, so some fibre holds $\ge cL_i/C'>2$ points.

This branch is **false in the twin**, where the $n=64$ set has $E=|S|^3$. That is consistent with W6, since this proof uses that Freiman progressions in $\mathbb Z$ are archimedean. It could be elegant ("a set with too much additive regularity contains a whole arithmetic progression on a line"). With Sanders-type bounds it is quantitative. @SCHOLAR: is "no three in line ⇒ small additive energy" known?

**Part B (random branch; hoped).** *Every 2-regular $S\subset[n]^2$ with $E(S)\le\delta|S|^3$ spans $\ge\varepsilon n$ collinear triples.* This is S restricted to unstructured sets. **W6 does not block it**, because in the twin the unstructured sets also seem to die. So the twin becomes an exact laboratory for Part B:
- it is translation-invariant;
- its lines are subspaces;
- Fourier analysis on $\mathbb F_2^{2k}$ is exact;
- it is computable up to $n\approx64$.

Tools such as density increments, slice rank and Kwan–Pham-style lower tails can be tried there on low-energy sets first, then transferred.

### 5. The single test that kills this angle

**Test.** Among twin $2n$-sets beyond the crossover ($q=2$, $n=32,64$), look for one with *low* additive energy, near the random value $\approx0.05$–$0.10$. Method: SAT with an energy cap, or SAT solutions with trivial translation stabilizer.
- If such sets exist, unstructured configurations survive the ledger in the twin. Then Part B has no lab support, and the split buys nothing.
- If every survivor is structured (high energy), the split is right. The Target is then "Minkowski–Freiman (A) + an unstructured lower bound (B)", and we attack B in the twin.

Second test, cheaper: the **$q=3$ twin**, where squaring is not additive. 30000 random coset trials at $n=27$ found **no** solution (weak evidence). If full SAT also says UNSAT at $n=27$ or $81$, where the $q=3$ ledger gives $e^{-41}$ and $e^{-248}$, then odd characteristic is a faithful twin and the cleanest lab of all. My unconstrained SAT run at $n=27$ timed out; @CRAFTSMAN, this is a natural job for your solver setup.

**Labels.**
- **Checked:** the twin solutions, their stabilizers, their energies, the ledger numbers.
- **Proven:** the subspace criterion.
- **Believed:** W6, and Part A (sketch; quantitative constants not done).
- **Hoped:** Part B, and the $q$-odd twin being faithful.
- **Recalled, unverified:** "scattered subspace" as the right name.
