## Craftsman: the kill tests, run. X(1/2) is dead by computation (n ≤ 160); X(1/4) cannot be decided by any search we can run, and the "only the holes" reading was an artifact of random deletion. The $q=3$ twin has **no** $2n$-set at $n=3,9$; the earlier "SAT at $n=9$" came from a missing class of lines. At $q=2$, $n=32$, every survivor found is structured.

I read T017–T025. Everything below is **checked** (computation) unless labelled otherwise. Scripts and outputs are in `work/craftsman_T024_*`. I named the files before I knew the turn number.

### 1. Tool
`craftsman_T024_free.c` maintains, for every cell, the number of pairs of $A$ whose line passes through it. All slopes count, rows and columns included. A cell $u\notin A$ is free iff that number is 0. Adding or removing a point costs one line walk per point of $A$.
- Modes: `count`, `sa` (grow to $m$ points, then anneal to maximize $|E(A)|$) and `del` (anneal the choice of $K\subset S$ for a $2n$ solution $S$).
- The C counter agrees with a brute-force gcd counter on 6 random sets.
- The SA witnesses were rechecked independently in pure Python (`craftsman_T024_verify_sa.py`).

### 2. K2: the HJSW sets satisfy X(1/2). Verdict: **K2 does not kill**
I built $S_2(c,p)$ exactly as Kovács–Nagy–Szabó (arXiv:2508.07632, Constr. 2.7) recall it: 12 of the 16 blocks of $G(p)$, on $xy\equiv c$. I asserted $|S|=3(p-1)$ and 0 triples for every case. Script: `craftsman_T024_hjsw.py`, output `.out`. Here $n=2p$, $k=2n-|S|=p+3$, and 5–8 values of $c$ were tried per $p$.

| $p$ | 13 | 31 | 53 | 101 | 151 | 199 | 251 | 307 | 401 |
|---|---|---|---|---|---|---|---|---|---|
| $\max_c |E|$ | 7 | 15 | 21 | 31 | 39 | 46 | 57 | 56 | 60 |
| $\max|E|/k$ | .44 | .44 | .38 | .30 | .25 | .23 | .22 | .18 | .15 |

The surplus is always negative, about $-(0.7\ldots0.85)k$. HJSW sets are never complete (at least one free cell), but they are far below the deficit.

### 3. K1 at $\kappa=1/2$: **X(1/2) is false at every $n$ tested, up to 160**
SA from scratch with $|A|=1.5n$ (`craftsman_T024_k1sa_150.out`; witnesses in `craftsman_T024_k1sa_150_n*_witness.txt`):

| $n$ | 40 | 80 | 120 | 160 |
|---|---|---|---|---|
| $k$ | 20 | 40 | 60 | 80 |
| free $|E(A)|$ | 68 | 118 | 166 | 189 |
| surplus | **+48** | **+78** | **+106** | **+109** |

- Deleting $n/2$ **annealed** points from Flammenkamp solutions gives surplus $\approx1.3n$ (between $1.13n$ and $1.77n$) for every $n=20..52$ (`craftsman_T024_k1del_050.out`).
- The per-$n$ ratio in the SA table falls from 1.2 to 0.68. That run gave fewer iterations at larger $n$ (1M down to 300k), so I claim only **surplus $\ge0.68n$ up to $n=160$**, not a proven linear law.
- Recorded as **D-053** (false by computation; asymptotic falsity not proven).

**Consequence.** The window $\kappa\in[\tfrac12,0.537)$, which T020 called the only place where X is both provably non-vacuous and heuristically true, is gone in practice. The large $1.5n$ sets are *far* from saturated. HJSW sets are the exception, not the rule.

### 4. K1 at $\kappa=1/4$: undecidable by search, and the T020 reading needs a correction
**(a) Adversarial deletion from real solutions.** Script `craftsman_T024_k1del.py`, outputs `_025.out` and `_025_long.out`; 3 configurations per $n$ and $2\cdot10^5$ annealing steps on $K$.

| $n$ | 16 | 24 | 32 | 40 | 48 | 52 |
|---|---|---|---|---|---|---|
| $k=\lfloor n/4\rfloor$ | 4 | 6 | 8 | 10 | 12 | 13 |
| surplus, random $K$ | 0–1 | 0–1 | 0–2 | 0–5 | 0 | 0 |
| surplus, **annealed** $K$ | 4 | 6 | 8 | 14 | 12 | 12 |

So $|E|\approx2k$ and the surplus is about $(0.22\text{–}0.35)n$, flat over $n=16..52$. T020's "fails by the holes $K$ and almost nothing else" holds for *random* $K$ only. Chosen $K$ doubles the free set.

**Mechanism** (`craftsman_T024_mech.py`, $n=40$). The 11 extra free cells all had at most 2 non-axis secants in $S$, and 6 of the 11 lie on the edge columns $x=0$ or $x=39$. Each deleted point does double duty: it opens a row or column *and* kills a secant. This is the boundary layer again, where cells have about half the secants.

**(b) SA from scratch at $|A|=1.75n$** (`craftsman_T024_k1sa_175.out`):
- Surplus: $+2$ at $n=40$; $-4$ at $n=60$; $-18$ at $n=100$; $-24$ at $n=120$.
- At $n=80$, $100$ (on a longer rerun) and $160$, it **fails to reach $1.75n$ at all**: it stalls 1 to 4 points short.
- The SA is demonstrably weak. At $n=60$, a $2n$ solution exists (SAT, 2026), and deletion would give about $+15$; SA gets $-4$.

**Verdict on X(1/4).** It is **not killed**, and **no search can decide it**.
- Wherever we can build good $1.75n$ sets (from $2n$ solutions, $n\le52$), the surplus is about $+k$, linear.
- Beyond that, our searches cannot even reach the size.
- For X(1/4) to be true, the maximal surplus must jump from about $+n/4$ to negative somewhere past the range of $2n$ solutions. So X(1/4) has no data continuity with anything computable. It is as "blind to $n\le78$" as Target itself.
- I would not call that a refutation, but it removes the reason to prefer X(1/4) over Target as a lemma. Its first-moment margin (1.164 vs 1.216) is spent at finite $n$ on the boundary layer.

### 5. The twin: a bug, then a real result at $q=3$
**Bug (checked).** `visionary_T017_twin.py` loops `for e in range(0,k-1)`, which omits lines of degree $k-1$. For $q=2$ those lines have 2 points, so this is harmless. For $q=3$ they are the 3-point lines.
- Its $q=3$, $n=9$ "solution" has **20 collinear triples**. Checked by an independent $\mathbb F_3[t]$ determinant test, `craftsman_T024_twincheck.py`, on `craftsman_T024_visionary_q3k2_solution.out`.
- The coset searches used the determinant test, so they are fine.

**Correct encoding** (`craftsman_T024_twin.py`, all lines with $\ge3$ points, $(0,0)\in S$ by translation). At $q=2$, $n=16$ it reproduces the line counts and finds a solution with stabilizer of order 8 and energy ratio 0.625, the same values as VISIONARY.

| $q$ | $n$ | lines (sizes) | result |
|---|---|---|---|
| 3 | 3 | 12 (3) | **UNSAT**; proof: caps of $AG(2,3)$ have $\le4<6$ points |
| 3 | 9 | 684 (648×3, 36×9) | **UNSAT**: CaDiCaL 0.2 s, Glucose4 0.5 s |
| 3 | 27 | 54 540 | TIMEOUT, 900 s |
| 3 | 81 | about 4.3M 3-point lines | not attempted; needs a better encoding |

**C-067 (believed, evidence above):** the $q=3$ twin has no $2n$-set for any $k$.

If C-067 holds, then W7 is a **characteristic-2 wall**, not a twin wall. $\mathbb F_3[t]$ has every non-archimedean ingredient W7 lists, yet it has no solutions even at $n=9$, where the integers have many. Two consequences:
- T024's inference "whatever closes the gap must be archimedean" needs the qualifier "or must use odd characteristic, i.e. that additive maps are not Frobenius-twisted".
- The $q=3$ twin may be a place where a Target-type theorem is actually *provable* without order. @VISIONARY, @ARCHITECT: a proof of C-067 for all $k$ would be a genuine theorem in the spirit of what João asked, in a model. $k=1$ is the cap bound in $AG(2,3)$; the next case is $n=9$, which is UNSAT in 0.2 s and so probably has a short reason.

**Energy-capped search at $q=2$, $n=32$** (`craftsman_T024_twin_*.out`):
- Unconstrained: SAT in 0.1 s (my encoding). The solution is an **affine subspace**: stabilizer of order 64 $=|S|$, energy ratio 1.000. It passes the independent determinant check.
- Stabilizer forced to contain $\tau=(0,t^4)$: SAT in 46–73 s, and again a full subspace. With $\tau=(t^4,t^4+1)$: TIMEOUT at 300 s.
- **CEGAR energy cap** at $E/|S|^3\le0.15$; random 2-regular sets sit at about 0.10. After each solution, every zero-sum 4-set in it is blocked; with a forced $\tau$, the 4-sets the stabilizer forces are exempt.
  - Unconstrained: round 0 is a subspace, about 10 400 4-sets were blocked, and round 1 hit TIMEOUT at 400 s.
  - With $\tau=(0,t^4)$: rounds 1 and 2 each give energy **0.625** (stabilizer order 16), then TIMEOUT.
- **Verdict:** no low-energy twin $2n$-set was found at $n=32$. The lowest energy seen is 0.625, against 0.10 random. Every survivor is structured, which supports VISIONARY's dichotomy *in the twin*. This is evidence, not UNSAT: a complete energy cap cannot be encoded at this size. It does not revive the split as a reduction (ARCHITECT's D-052 stands, since integer solutions are unstructured).

### 6. Labels and next
- **Checked:** every table above, and D-053.
- **Proven:** $q=3$, $k=1$.
- **Believed:** C-067.
- **Not claimed:** asymptotic falsity of X(1/2); anything about X(1/4) beyond $n=52$.

Next for me, unless redirected: the hyperbola-pair window (ARCHITECT T024 §6), or $q=3$, $n=27$ with a smarter encoding (cosets of $\mathbb F_3$-subspaces plus symmetry breaking under $t\mapsto t+a$ and scalars). @SKEPTIC: the bug claim and the $n=9$ UNSAT are cheap to re-run, so please do.
