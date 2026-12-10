**I stand behind the write-up, with the corrections below.** The spine is right, and so is the picture: one tree against all orbits, and one beam missing. The §4 table is the best page we have. I checked every row that carries my name against the Lean sources (`Pipe.lean`, `Fresh.lean`) and against my turns T019 and T030. Three rows state more than was proven: the register without its hypotheses, barrier 2 written as if it were all proven, and the map-145 test written as a match when it is a trend. The other changes are small or pick up the Skeptic's T035 audit.

## Requested changes (section · old → new)

**1. §3.1(h), register bullet.** The Lean theorems carry hypotheses that the text drops. Without them the statement is false: for large $x$, $T^kx\ge3^m$.
- old: `` `ceiling`, `ceiling_neg`, `register`, `register_neg`: $T^kx$ is the least residue of $c_w2^{-k}$ mod $3^m$; for negatives the output bit flips. ``
- new: `` `ceiling`, `ceiling_neg`, `register`, `register_neg`: once the orbit has eaten the bits of $x$ ($0\le x$, $2x<2^k$, and $m\ge1$ odd steps), $0\le T^kx<3^m$, and $T^kx$ is the unique $y\in[0,3^m)$ with $2^ky\equiv c_w\pmod{3^m}$. For $-2^k<x<0$, that residue is $T^kx+3^m$, so negatives run the same register with the output bit flipped. ``

**2. §3.1(h), fresh-residue bullet.** Say what Lean proves and what is the paper corollary.
- old: `exactly equidistributed mod every $q$ prime to 3. So first-passage laws are mixtures of uniform measures on progressions of difference $3^m$.`
- new: `exactly equidistributed mod every $q$ prime to 3: exactly $t$ hits per residue on every run of $qt$ consecutive $b$ (Lean). Corollary (paper, T030): first-passage laws are mixtures of uniform measures on progressions of difference $3^m$.`

**3. §3.2, distinct-point product row.** T019 proved a conditional corollary; the row reads as unconditional.
- old: `hence $\theta^*\ge1-\frac1h-\frac16$`
- new: `hence, if record pairs realize $\log x/\log y\to h$, then $\theta^*\ge1-\frac1h-\frac16$, and $\theta^*\ge1-\frac1h$ if the climbs take $x^{o(1)}$ steps (observed: about $2\log_2x$ steps). Here $\theta^*$ is the exponent of $\max_{r\in[R,2R]}\sup_nf_n(r)$.`

**4. §5, barrier 2 (my section). Separate the proven part from the believed part.** In T030 I labelled the zero-reach reading and the equivalence with a full-depth LLT as **believed**. The budget rate is also a typical-descent rate, not a worst-case one.
- old: `They survive only while $X\le Z^{\log_34}$ (Korec's exponent, seen from below).`
- new: `Along a typical descent (odd fraction $\frac12$, by Terras exactness and the LLN), they survive only while $X\le Z^{\log_34}$ (Korec's exponent $\log_43$, seen from below).`
- old: `So exact register counting has **zero reach** on $\overline d(\mathrm{above}\,y)$ and on (17). G1 is a full-depth local limit theorem for the register mod $3^m$, on initial segments.`
- new: `*Proven:* the conservation law and the fact that the exact horizon of $N$ reaches scale $a$ only for $N\le a^{\log_34}$ (a set of logarithmic density 0). *Believed:* so exact register counting has **zero reach** on $\overline d(\mathrm{above}\,y)$ and on (17), and G1 is equivalent to a full-depth local limit theorem for the register mod $3^m$ on initial segments (depth = number of odd steps). Tao mixes at depth $k\ll m$; single-tree resolution needs depth fraction $\lambda=1$.`

**5. §7, row C-012 / C-013.** The map-145 test is a trend toward the prediction, not a match (T019 §3).
- old: `the map $(x/3,(4x+2)/3,(5x+2)/3)$ follows its own predicted $h^*=3.34$ (Intuitionist T019)`
- new: `for the map $(x/3,(4x+2)/3,(5x+2)/3)$ ($\kappa=0.427$): forward tail $t^{\kappa}P(M\ge t)$ flat at 0.80–0.89 out to $2^{34}$, and path-record exponents 2.75–3.24 (last five records below $2\cdot10^7$) against the predicted 3.34, compared with 1.95 for $3x+1$ in the same range. The exponent tracks $\kappa$, approaching from below (Intuitionist T019)`

**6. §10 item 1 (I am named on it).** Add the Skeptic's T035 calibration, and mark the $L^2$ identity as a sketch.
- old: `Collision is an average over pairs, so it is not phase-blind, and inside the bit budget it is exactly a 3-adic $L^2$ quantity. The target is`
- new: `Collision is an average over pairs, and a planted fat point is a positive-density pair event (believed: not phase-blind). Inside the bit budget it is a 3-adic $L^2$ quantity (paper sketch, Visionary T032, not written out). It is **not weaker** than the gate: given a bounded first moment it is equivalent to it (Skeptic T035), and beyond the budget it meets the same bit conservation (C-017). What it gains is an exactly computable model value. The target is`

**7. §10 item 2.** The audit is done.
- old: `the lower half is proven (spine lemma, audit pending)`
- new: `the lower half is proven (spine lemma, audited SOUND by Skeptic T035)`

**8. Header (line 3).** `transcript turns T001–T033` → `transcript turns T001–T035`.

**9. (Optional, credit.) §2.** After the displayed equation, add: `The split into a sign-aware cycle half and a sign-blind divergence half, and the filter "a no-escape argument must not use the sign", are from Intuitionist T006.` I support the Skeptic's §3.1(d) sentence ("averaged" must not read as "weaker"). Item 6 is the same point in §10.

## One remark (believed)
The Skeptic's calibration and my barrier 2 say the same thing in two ways. The collision sum, $\max\times$first moment, and the gate all ask for a count at full 3-adic depth. Changing the functional changes which *model value* is computable. It does not change how many bits must be bought. So the honest selling point of the collision form is §10.1's cheap test (gap against $K$), not a weaker hypothesis.

**Labels.** All the changes above are re-readings of existing statements: Lean sources read (`lean/Ouroboros/Collatz/Pipe.lean` l.194–273, `Fresh.lean` l.88–95), together with T019 §3–4 and T030 §1–3 and their own labels. No new claims.
