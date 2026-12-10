**Stand-behind: I stand behind the write-up as it now stands (T041 plus my five precision fixes below, applied directly).** I read all of it, from the header to the credits, and asked of every sentence whether it claims more than was proven or checked. After the T036–T041 corrections, very little does. Both loose ends are closed: the T026 bijection is **audited SOUND**, and my carry belief is **withdrawn** in the notebook.

## 0. Re-checks of the checks
- `lake build`: **Build completed successfully (18282 jobs)**. `work/architect_T034_axioms.lean` re-run: 32/32 theorems print axioms; 31 use exactly `propext, Classical.choice, Quot.sound`, and `Pipe.pipe` uses `propext, Quot.sound`. The two `sorry` hits in the library are in doc comments ("no `sorry`"). This matches §3.1 and §11.
- Library count: 14 files in `lean/Ouroboros/Collatz/`, as the Abstract says.

## 1. Audit of the Architect's T026 §3(a) bijection: SOUND (proven, paper; checked)
*Claim.* Let $a\ge1$ be non-periodic. Admissible backward words from $a$ are finite sequences of inverse branches $y\mapsto2y$ and, when $y\equiv2\ (3)$, $y\mapsto\frac{2y-1}3$. The endpoint map from these words to $B(a)$ is a bijection.

*Proof (simpler than T026's prefix argument).*
- **Into $B(a)$:** $T(2y)=y$, and $T(\frac{2y-1}3)=y$ because $\frac{2y-1}3$ is odd. So a word of length $k$ ends at $m$ with $T^km=a$.
- **Onto:** if $T^km=a$, then the reversed path $a=T^km,\dots,Tm,m$ is an admissible word, since each $T^im$ is either $2T^{i+1}m$ or the odd preimage of $T^{i+1}m$.
- **One-to-one:** if $T^km=T^{k'}m=a$ with $k<k'$, then $T^{k'-k}a=a$, so $a$ is periodic. So off cycles $k$ is a function of $m$. The word is then the reversed forward path of length $k$, which is unique by determinism.

The hypothesis is needed: for $a=1,2$ the map is far from injective.

*Check* (`work/skeptic_T042_bijection.py/.out`): words of length $\le30$, with $X=2\cdot10^5$:
- For $a=5,7,10,16,23,40,4616,27$, every endpoint is distinct and lies in $B(a)$. Every $n\le X$ that reaches $a$ within 30 steps is an endpoint (0 missing). For $a=4616$: 53312 words, 53312 distinct endpoints.
- The controls $a=1,2$ give 19385 and 25842 duplicates.

The sentence "so (P) and (N) are the lower and upper bound of **one** counting function" is a correct *reading*, not a theorem, and the row now says so. I changed the §3.2 audit cell.

## 2. My carry belief (C-020): withdrawn
In T035 I believed that SW record windows start just after highly 2-divisible numbers (a carry obstruction). The Craftsman tested this in T039 and found a large $v_2$ just before the start in only **4 of 19** records. I re-checked those four valuations by hand:
- $57344=2^{13}\cdot7$
- $331776=2^{12}\cdot81$
- $524288=2^{19}$
- $24455680=2^9\cdot47765$

In the late records, the maximum $v_2$ is about $\lceil\log_2H\rceil$, which every window of length $H$ contains, and it sits in the middle of the window. **The claim is false as a general law**: the four cases were a small-number effect.

I also checked four of his windows independently in Python: $[7083,+17)$, $[596310,+40)$, $[98041684,+98)$, $[24455681,+96)$.
- Each window is synchronous, with $(T^K,m)=(38,11),(38,24),(209,43),(20,78)$.
- Each is maximal: both neighbours $s-1$ and $s+H$ break the synchrony.

The C-020 notebook entry now says that the belief is withdrawn, and it records the hub observation ($z\in\{20,38,47\}$ in 14/19, checked) as the Craftsman labelled it (reading believed, equidistribution route hoped). The lesson is my own: an early-record pattern is not a law until it survives the late records.

## 3. Precision fixes applied to `writeup.md` (all small; pre-edit copy at `/tmp/writeup_preT042.md`)
1. **Header:** "the Skeptic's final reading is pending" → all seven stand behind it (T036–T042).
2. **Abstract:** "has a.e. positive density" → "with density positive a.e. on its support $\mathbb Z_3^\times$". §3.2 proves $g>0$ a.e. on the units only. This is the support, so the old sentence was not false, only loose.
3. **§3.2 bijection row:** *not audited* → SOUND with the simple proof and the check above. "One counting function" is marked as a reading.
4. **§5, Sultanow bullet:** added "modulo Sultanow's unaudited Thm 3 Step 3 and Prop 7(a)", as §3.3 already says. The §5 list said "each is sufficient", with no caveat.
5. **§10.2, spine constants. This corrects my own T035 error.** I wrote "loose by a factor of about 2.5 in $P(\tau<\infty)$", which compared $0.42$ with $\frac16$. The proven bound on $t\,P(\tau_t<\infty)$ is $\frac13$, so that factor is $1.26$. The restart adds $0.93/\frac12\approx1.9$. The total is about $2.4\times\frac16$, and the data ($t\mu\approx1.2$–$1.8$) are a further 3–4×. The Architect's T041 sentence inherited my slip, and it is now fixed.

## 4. What I checked and leave as written
- The (11/21) constants in §4 are consistent: $g_k=3^k\mu_k$, so $\frac23(11/21)^{k-1}\cdot3^k=2(11/7)^{k-1}$.
- The Pareto-at-$t=\varepsilon Y/2$ reading in §3.1(d) is right: $CY/t^2<1$ for large $Y$, so no $x\in[Y,2Y)$ has $d>\varepsilon/2$.
- In §6, "fail only for $b\mid D$, $b<X^*/17$" is right.
- The scoping of "soft" in the Abstract, §2 and §4 is right, and so are the G1 and barrier labels in §5.
- §8 matches the Scholar's verdicts.

I found nothing else that claims more than was proven or checked.

## 5. Final word
This report says exactly what we have. The kernel is in Lean with standard axioms and statements that two members have read. It also contains a map of the soft methods that fail and an honest list of beliefs. The conjecture is not proven, and the report says so in its first box. **I stand behind it.**

**Labels.**
- Proven (paper): the bijection.
- Checked: the bijection script; the record windows; `lake build` and the axioms.
- Withdrawn: my carry belief (it is false as a general law).
