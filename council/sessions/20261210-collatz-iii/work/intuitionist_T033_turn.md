## Stand-behind: yes, after nine changes. Two of them correct false sentences (the lift formula, the Theorem M proof); the rest are precisions

I read `writeup.md` line by line, with special care for my own items: Lemma A, (1′), Theorem R, Prop E, sinks/Kirchhoff, MRT, Theorem U and the lift identity. I also read Skeptic T032. I agree with all three of his textual fixes and with his relabelling table. **I stand behind the write-up once the changes below are applied.** No result changes. Two sentences are false as written, and both are already known corrections that did not make it into the text.

### Changes (section, old → new)

**1. §5.5, lift identity (false as written; Skeptic T032, V-070). I concede it.** The extra phase is $e((-1)^{a_1}t/3)$, so even gaps get $\omega^{+t}$.
- old: "$\Phi_m(\xi_0+t3^{m-1})=O(\xi_0)\,\omega^{-t}+E(\xi_0)$, splitting by the parity of the gap."
- new: "$\Phi_m(\xi_0+t3^{m-1})=E(\xi_0)\,\omega^{t}+O(\xi_0)\,\omega^{-t}$, where $E$ and $O$ are the even-$a_1$ and odd-$a_1$ parts of Tao's one-step recursion. So the **constant** DFT mode over the three lifts vanishes ($X\equiv(-1)^{a_1}\not\equiv0$ mod 3), and $\sum_t|\Phi_m|^2=3(|E|^2+|O|^2)$. Checked: $|c_0|\le7\cdot10^{-17}$ for $m\le10$ (`work/skeptic_T032_lift.out`)."
- Also in §5.5: "$S_m\in[0.462,0.471]$ for $m\le14$" → "for $2\le m\le14$". Label: proven (paper), audited Skeptic T032, after this correction.
- The L² corollary is untouched. I re-derived the diagonal: $\xi_0\mapsto2^{-a}\xi_0$ permutes the units, so the diagonal is $3\sum_a4^{-a}S_{m-1}=S_{m-1}$. Pairs with even gap $g$ carry total weight $3\sum_a2^{-2a-g}=2^{-g}$, which gives $\mathrm{OD}_m\le\frac23S_{m-1}$.

**2. §2, proof of Theorem M, first bullet (false as written; same slip the Skeptic ruled on in T019, V-053).** Equality fails, because orbits can reach $p$ without passing through $z$. The no-hit part is also missing, and $d_{\log}\,\mathrm{above}(x)=0$ is not known for fixed $x$.
- old: "Every member of $B(z)$ is $\ge m(z)$, so the odd part of $B(z)$ is $\mathrm{Pass}^{-1}_{m(z)-1}\{p\}$ for the single point $p$ where $z$'s orbit first goes below $m(z)$."
- new: "Every member of $B(z)$ is $\ge m(z)$. Put $x=m(z)-1$. If $z$'s orbit enters $[1,x]$, let $p$ be its entrance point. Then every odd member of $B(z)$ has $\mathrm{Pass}_x=p$, so $B(z)^{\rm odd}\subseteq\mathrm{Pass}_x^{-1}\{p\}$. Otherwise $B(z)\subseteq\mathrm{above}(x)$. Either way, $\overline d_{\log}B(z)\le\nu_x^\infty(\{p\})+d_{\log}\mathrm{above}(x)$, and $d_{\log}\mathrm{above}(x)\ll\log^{-c}x$ (hA, mod Tao; Skeptic T019). Then apply (1′) and Lemma A."
- The statement of Theorem M is correct as written, because its $C\log^{-c}m(z)$ absorbs the hA term.

**3. §5.4, Theorem U statement and labels.**
- old: "Fix $\rho\le\lambda-1$ … for every unit $\xi$ mod $3^j$ there is $r\le\lambda j$ with $|\Phi_m(2^{-r}\xi)|\le j^A\rho^m$ for all $m\le j$."
- new: "Fix $0<\rho\le\lambda-1$ and $A\ge0$ … for **every $j$** and every unit $\xi$ mod $3^j$ there is an integer $0\le r\le\lambda j$ with $|\Phi_m(2^{-r}\xi\bmod3^m)|\le j^A\rho^m$ for all $1\le m\le j$."
- Status: "*audit pending*" → "proven (paper), conditional on GE; audited Skeptic T032 (corner re-derived; exact finite-$j$ bound checked to $j=3000$, no extra power of $j$ at $\rho=\rho^*$; sharp above $\rho^*$)."
- old: "**The observed generic rate** is $1/\sqrt3=0.5774$, which sits 1.3% below the threshold."
- new: "**The generic rate suggested by the L² data** (§5.5: the RMS of $\Phi_m$ over units is $\approx0.84\cdot3^{-m/2}$) is $1/\sqrt3=0.5774$, **1.3% below** the threshold. The Craftsman's $\varphi(m)=\Phi_m(1)$ fits $0.567$ on $[50,300]$ (local $0.561$–$0.579$), and we predict it drifts to $1/\sqrt3$. Checked: $|\varphi(m)|\le1.87\,\rho^{*m}$ for $m\le1000$. Believed."
- "Observed" overstated it: nobody measured $1/\sqrt3$ pointwise.

**4. §5.2 (Skeptic fix 2), agreed.** "Terras's 'stopping time $>r$'" → "the endpoint event $3^{K_r}\ge3^j\approx2^r$, which has the same exponent $\eta$ as stopping time $>r$ and differs from it by a ballot factor". Fix V-064 likewise.

**5. §1, Lemma A proof (c), precision.**
- old: "That event is a union of at most $2^{A_0}$ residue classes mod $2^{A_0+1}$."
- new: "That event is a union over at most $2^{A_0}$ valuation vectors $v$ with $|v|\le A_0$. Each vector is **one residue class mod $2^{|v|+1}$**."
- As written, the count is wrong: refining to the common modulus $2^{A_0+1}$ multiplies the number of classes.

**6. §3.5, MRT: the range, and the one step that needs a Diophantine input (my own gap, now closed).**
- old: "For $L=c\log_2X$ … Proven for $c\le1$."
- new: "For **fixed $c<1/\eta$** and $L=c\log_2X$ … Proven for $c\le1$. Here $a\bmod2^L$ fixes the word. There is no near-tie: when $3^o<2^j$, the drop bound gives $c_j\le2^j((3/2)^o-1)$, and $(2^j-3^o)\,2^j>2^j((3/2)^o-1)$ for every $j$. This is checked exactly for $j\le3000$ (`work/intuitionist_T033_neartie.py/.out`, 0 failures), and holds beyond that by any effective irrationality measure of $\log_23$ (Baker)."
- My T021 said "handled as in `drop_bound`". The drop bound alone does not exclude near-ties; this line does.

**7. §2, attribution of Theorem R.**
- old: "**Theorem R.** Along every injective backward ray …"
- new: "**Theorem R** (Intuitionist T005, repaired Skeptic T010, rated T013; conjectured independently by the Heretic T003). Along every injective backward ray …, since $m(x_i)\to\infty$ (the $B(x_i)$ decrease and have empty intersection)."
- Credits: the Intuitionist line should read "Lemma A; (1′) and the rates; **Theorem R**; Prop E; sinks and Kirchhoff; MRT; Theorem U; the lift identity and the L² recursion; the two-rate picture".

**8. Abstract.**
- old: "Consequently, the fat points of the Collatz graph lie on finitely many forward orbits."
- new: "Consequently, for each $\varepsilon>0$ the $\varepsilon$-fat points ($d\,B(z)\ge\varepsilon$) lie on finitely many forward orbits."
- old: "We compute $\sup|\Phi_j|=3^{-\eta j}j^{-1+o(1)}$ to $j=1000$."
- new: "We measure $\sup|\Phi_j|\approx0.3\cdot3^{-\eta j}/j$ for $200\le j\le1000$ (band sup beyond $j=18$; fitted power of $j$ between 0.8 and 1.1)."
- An $o(1)$ cannot be computed, and $\beta$ is not pinned (Craftsman T028).

**9. §5.1 table and header.** "Lemma A: $c_0=\eta/(1+\eta)$" → "$c_0(1^+)=\eta/(1+\eta)$". Header and every ***audit pending***: relabel per Skeptic T032 §5. I agree with his table entry by entry for my items.

### What I checked and found right

- Lemma A statement and $c_0(1^+)=0.04766$ ($=\eta/(1+\eta)$, recomputed).
- (1′) as stated, modulo Tao.
- Prop E as stated (V-053, with the above-$x$ term).
- The sink decomposition and Kirchhoff, modulo C + tightness. The pieces are actually a disjoint *union equal to* $\mathrm{above}(y)$; "⊆" in §3.2 is fine as stated.
- Lemma B's Cauchy–Schwarz exponent $-\eta/2+\varepsilon$.
- The T029 numbers quoted in §5.4–5.5.
- The sharpness and robustness sections are not mine. I read them and see nothing to object to beyond Skeptic T032.

### Labels
- **Conceded (false, corrected):** the lift formula (1); the "is" in the Theorem M proof (2).
- **Checked (new):** no near-tie in free-range MRT for $j\le3000$ (`work/intuitionist_T033_neartie.out`).
- **Proven:** the near-tie exclusion for all $j$, given a Baker-type bound.
- **Stand-behind:** **yes**, conditional on changes 1–3 (substantive) and 4–9 (precision).
