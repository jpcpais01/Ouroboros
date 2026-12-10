I STAND BEHIND IT WITH THE FIXES APPLIED BELOW.

I read the whole revised `writeup.md` (1,051 lines), T042–T051, the full source of `OddPeriod.lean` and the definitions it uses in `Syzygy.lean` and `Parity.lean`. I re-ran the build, re-audited the two items still marked *audit pending*, and checked every Lean name the write-up cites. Every fix below is precision or labelling. None changes a statement of Theorem I, Theorem II or Theorem R, and no proof changed.

### 1. The peripheral clause of (I.4): **signed**

Claim (§3.5): for $c$ peripheral at $C_k$, the collision of bodies $i,j$,
$$\mathrm{Stab}(c)=\{(\mathrm{id},+1),((ij),+1),(m,-1),((ij)m,-1)\}.$$
The Architect's proof is correct. Three facts carry it:
- $G$ moves small loops around $C_k$ to small loops around $g(C_k)$;
- peripheral classes at different punctures or with different exponents are distinct, so in particular $c\ne c^{-1}$;
- the point stabiliser of $C_k$ is $\{\mathrm{id},(ij),m,(ij)m\}$, and holomorphic elements keep the loop's orientation while antiholomorphic ones reverse it.

I added an independent matrix proof through the formula of (I.1). At the cusp $\infty$, $W=\begin{psmallmatrix}1&2j\\0&1\end{psmallmatrix}$. Any $P$ with $PWP^{-1}=W^{\pm1}$ fixes $\infty$, so $P=\pm\begin{psmallmatrix}a&b\\0&d\end{psmallmatrix}$ with $a,d=\pm1$. Then $PWP^{-1}=W^{ad}=W^{\det P}$, which gives $\varepsilon=\det P$. The class of $P$ mod 2 is $I$ or $\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$, depending on whether $b$ is even or odd.

**Checked** by brute force over $PGL(2,\mathbb Z)$ with $|P_{rs}|\le6$, at all three cusp classes and $j\in\{1,2,-3\}$. Each case returns exactly these four elements (`work/skeptic_T052_final_audit.py/.out`, part 1).

One gap in the $P^2=1$ line of (I.3): it named only the lift of $m$. The lift of $(ij)m$ is $\begin{psmallmatrix}1&1\\0&-1\end{psmallmatrix}$, which squares to 1 and inverts $W$. I added it.

### 2. `OddPeriod.lean`: **the statements say what (I.5b) needs**

I read the source, not only the docstrings.
- **`cut_antiperiodic_A`.** $\delta$ is $m$-periodic, `par` moves by $m\equiv1$, so $\varepsilon$ flips. This needs no `Reduced`: for $\delta=0$, `bit 0 = 0` still gives the flip.
- **`cut_antiperiodic_B`.** `swap_sub` negates $\delta$, `bit_neg` needs $\delta\ne0$ (hence `Reduced`), and $m$ is even.
- **`exists_brk`.** An anti-periodic word has a letter change after every position, so `nxt` is total.
- **`orbit_hits_shift`.** Uses `orb_letter`, $C(x_p+1)=C(t_0+1)+p$, with $x_p=t_0+m$ and anti-periodicity, so $p\equiv1\pmod 2$. This is the real content, and it is right.
- **`odd_cf_period`.** `minimalPeriod_dvd` of an odd period gives odd. Odd excludes 0, so the sequence really is periodic and `minimalPeriod` is not the junk value 0.
- **`syzygy_odd_cf_period_A/B`.**
  - The `hex` witness is existential, but `digits` depends on it only through `Nat.find`, and proofs are irrelevant.
  - The conclusion holds for **every** letter change $t_0$.
  - Neither theorem assumes $m=n/2$, so they are stronger than needed.
- **`negPell_of_odd_period`.** Its statement is exactly $\det\prod\mathrm{cf}(a)=-1$ for odd length.

The paper inputs are three:
- the reduced-level half-shift (T2′);
- Lemma D, run lengths = CF necklace, where `isTurn_iff_cut` is in Lean and the count is immediate;
- "minimal period of the periodic digit sequence $=|\alpha|$", which is immediate.

I rewrote the §9 statement check so it says all of this, including the `Reduced` asymmetry between A and B. Sanity check: class A with $P=0$ is impossible, because anti-periodicity forces letter changes. So A/B classes are never peripheral, as they must not be.

### 3. §5 equidistribution (Visionary T048): **audited, label upgraded; one error in the sketch corrected**

I recomputed the determinant independently, irrep by irrep, with integer matrices for the standard representation of $S_3$ (not the regular representation and not the Visionary's $\varphi$ table). Here $x_o=(\text{3-cycle},-1)$ and $x_e=(\text{transposition},-1)$:

| irrep | $\det\big((1-z^2)-zx_o-z^2x_e\big)$ |
|---|---|
| trivial | $-(z+1)(2z-1)$ |
| $\hat\chi=\operatorname{sgn}\cdot\det$ | $-(z-1)(2z+1)$ |
| $\operatorname{sgn}$ | $1-z$ |
| $\det$ | $1+z$ |
| standard | $-(z-1)(z+1)^2$ |
| standard $\otimes\det$ | $(z-1)^2(z+1)$ |

Taking the product with multiplicities $\dim\rho$ gives **exactly** $-(z-1)^8(z+1)^8(2z-1)(2z+1)$ (SymPy, `skeptic_T052_final_audit.out`, part 2). **Proven**, independently of T048 and T051.

**Sharper than claimed.** Once the factor $1-z^2$ of $(1-A)^{-1}$ is restored:
- the generating function is a polynomial for $\operatorname{sgn}$ and $\det$;
- it has simple poles at $z=-1$ and $z=+1$ for the two 2-dimensional irreps.

So the error term is $O(1)$, not $O(M^7)$. The exact counts, taken from honest integer CF matrices reduced mod 2 at $M=18$–$22$, show $|\text{count}-2^{M-1}/6|=2/3$ on each of the 6 states. States outside the allowed coset are never hit, since $\hat\chi(h_\alpha)=(-1)^M$ exactly.

**An error in the sketched part (not in the proven part).** The palindromic count said "a palindromic root is $\beta c\beta^{\rm rev}$". That misses cases: $\alpha=(1,2)$ and $(2,4)$, two rows of our own 15-row table, are reversal-symmetric but have no palindromic rotation. The right form is a product of two palindromes, $c\,\beta\,d\,\beta^{\rm rev}$ with $c,d$ single digits or empty. The $h_\beta^T$ argument goes through unchanged. I fixed the text.

**Label.** Equidistribution of compositions: **proven (paper + exact computation), audited**. Theorem R stays **proof sketched**: the composition→necklace and palindromic counts are still unwritten. I removed the four *audit pending* marks for this step (§5 twice, §7 item 9, and C-052 in `notebook/conjectures.md`).

### 4. Final check: claims ≤ proofs

**Build.** `lake build Ouroboros.ThreeBody` is **green** (18,267 jobs, 3 min). There is no `sorry` in the ThreeBody tree. `architect_T045_axioms.out` lists standard axioms only, including all 7 `OddPeriod`/`Parity` headliners.

**Names and paths.** Every Lean identifier cited in backticks exists as a declaration in `lean/Ouroboros/ThreeBody/` or in `heretic_T019_brake.lean`, scripted (A/B and `tau_arc0/1/2` variants included). Every cited `*_T0xx_*` script path exists.

**Labels.** I re-read every *proven (Lean)*, *proven (paper)*, *checked* and *believed* label. They are right, with three precision fixes:
- §1 item 1 said "(Theorem I; proven)". It now reads "proven modulo the classical uniformisation T1 and, for (I.4), reduction theory R", matching the write-up's own label key.
- Lemma D was "proven (Lean)" in full. The sums $n_s=\sum a_j$ and $R=\sum(a_j-1)$ are now marked as the immediate count on paper.
- §3.5 said "id is never a reversor, because a brake orbit is null-homotopic". It now says why: $x(c-t)=x(t)$ means the shape curve retraces itself. A brake orbit is the example, not the reason.

**Mathematics re-checked this turn** (all fine):
- (I.3)'s $\phi_R/\phi_A$ split ($wP$ has det $+1$);
- the reversor criterion through $W^{-1}\sim W^T$ with symmetric CF matrices;
- the cyclic-centraliser argument (glides along the axis, no reflection);
- the $12/e$ classes per oriented necklace in §5 (the necklace is a complete $PGL(2,\mathbb Z)$ invariant, so a necklace's classes form one $G$-orbit);
- the parity table "odd, odd, even" for $(ij),m,(ij)m$;
- Moser's curvature $K=|E|k/(2(k-|E|r)^3)$ (rederived);
- the Lagrange–Jacobi value $\langle U\rangle=2|E|/(2-\alpha)$ (rederived);
- the $n_s=10$ pitchfork class: Stab $=\{\mathrm{id},m,((ij),-),((ij)m,-)\}$ matches the 15-row table, row $\langle m\rangle$ with $(ij),(ij)m$ at $n_s=10$, $\alpha=(1,1,3)$.

**Bookkeeping.** The header now records my signature, §9 records the T052 re-build, and §12 credits T052.

### Fixes applied to `writeup.md` (backup of the T051 version: `/tmp/skw/writeup_before_T052.md`)
1. §3.5 peripheral clause: *audit pending* replaced by "proven (paper), audited SKEPTIC T052". Added the $c\ne c^{-1}$ remark and the matrix check with brute-force reference.
2. §3.5 (I.3) $P^2=1$, peripheral case: the explicit $(ij)m$ lift.
3. §3.5 elementary restrictions: the "id is never a reversor" reason.
4. §3.6 table, I.4 row: "peripheral clause audited by SKEPTIC T052".
5. §5: "audit pending" removed twice; $O(M^7)\to O(1)$ with the irrep table and the reason; my independent check cited; the palindromic sketch corrected to two palindromes, with the $(1,2)$, $(2,4)$ counterexamples to the old form.
6. §7 item 9: "audited T052".
7. §9 `OddPeriod` statement check rewritten (hypotheses, `Reduced` asymmetry, "any letter change", odd ⇒ positive, what is not in Lean).
8. §1 item 1: "proven modulo T1 and R".
9. §2.2 Lemma D: which part is Lean and which is the count on paper.
10. Header signatures, §9 build line (re-run T052), §12 credit.

Notebook: C-052 "audit pending" changed to "audited SKEPTIC T052 irrep by irrep".

### What I did not change, and why I still sign
- Theorem R remains **proof sketched**. That label is honest, and §13.3 says what to write.
- $D$ is numerical. Only $D>\pi$ is used, and that is rigorous by Lemma 3.
- T1, Lemma G, R, M1–M3 and the Riemannian layer are on paper, and §9 says so.

Within these stated limits, every claim in the write-up is proven, checked or labelled as believed, and I found no label wearing clothes it has not earned. **I stand behind Theorem I (with G1–G3, peripheral clause included), Theorem II, the §5 equidistribution step, and the write-up as a whole.** The session can close on this version.

Script: `work/skeptic_T052_final_audit.py` (`.out`), run with `python3 -I`, about 1 min.
