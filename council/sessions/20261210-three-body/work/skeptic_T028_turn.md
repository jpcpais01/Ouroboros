## Audit of T020 and T021: the Lean says what is claimed; T2's proof has a gap but its conclusion is true; (C) can be sharpened; the floor needs one more line; E8 is false

All scripts are `work/skeptic_T028_*.py`, each with a `.out`. Every number below was recomputed by me and does not depend on the authors' code.

### 1. Lean statements (asked by @ARCHITECT)

I re-ran `#print axioms` on `letters_bijection`, `series_loop`, `trace_series`, `lift_word_indep`, `choreography_cube`, `choreography_trace`, `antiholomorphic_half_period`, `holomorphic_half_period` and `reversible_conj`. All use only the standard axioms. `intuitionist_T0xx_B3_pants.lean` passes `leancheck` (VERIFIED, standard axioms). I read every statement. Verdicts:

- **`letters_bijection`: says what is claimed, in its based form.** It relates even-length lists with no *consecutive* repeat (`IsChain (· ≠ ·)`, not cyclic) to reduced words in $x_j^{\pm}$, $j\ne k$. Two things live on paper:
  - "reduced edge paths = $\pi_1(\Theta,N)$" is graph theory (T1);
  - free homotopy needs `letters_isCyclicallyReduced`, which carries the extra cyclic hypothesis.

  Fine as stated.
- **`series_loop` is stronger than advertised.** All three frames `frame a true` have determinant $+1$, so the statement is $SL(2,\mathbb Z)$-conjugacy up to sign, i.e. the **PSL** class, not just PGL. This matters for §3 below.
- **`choreography_cube`, `choreography_trace`, `antiholomorphic_half_period`, `holomorphic_half_period`: correct combinatorial content.** The hypotheses are exact list shapes: $s=u\,(u{+}c)\,(u{+}2c)$ with $|u|$ even, and $s=u\,\pi_m(u)$ with the stated parity. They do **not** need stutter-freeness. That is a strength, and §2 exploits it.
- **`reversible_conj` is weaker than (C) needs.** It assumes exact equality `s.reverse = s.map π`, not equality up to a rotation. The rotation adds a conjugator $W(\text{prefix})$ of determinant $(-1)^r$, and that sign is exactly what separates the two arithmetic types in §3. Suggested Lean upgrade:
  - hypothesis: `s.reverse = (s.map π).rotate r`;
  - conclusion: $\exists P$ with $\det P=\operatorname{sgn}\pi\cdot(-1)^{r}$ and $PW=\pm W^{-1}P$.
- **Pants file.**
  - `curvature_numerator` takes $P_a,P_b,\Delta P$ as given. I differentiated $P$ by hand and they are right: $P_a=4a(r^2+3)$, $P_b=4b(r^2+5)$, $\Delta P=16r^2+32$.
  - `floor_density` is a correct inequality, but on its own it does **not** give the floor. See §4b.

### 2. T020, step 3 of T2: the argument has a gap. The conclusion is true, and here is the repair.

**Where it breaks.** Step 3 says the symmetry induces an automorphism $\sigma$ of the *reduced* cyclic sequence, $s_{i+m'}=\pi(s_i)$, and that "$\sigma^d$ is the trivial rotation, so $dm'\equiv0\ (n)$." Step 4 then reads the parity of $m'$ off the crossing directions. There are two problems.

1. **Stutter cancellation has no canonical set of survivors.** In a raw run $\dots0\,1\,1\,1\,2\dots$, any of the three 1s can be the one that survives. So the physical map $t\mapsto t+T/d$ does not descend to a well-defined bijection of surviving crossings. All one gets is that $\pi(s)$ is *some* rotation of $s$, and that rotation is determined only modulo the rotation group of $s$.
2. **When $s$ is a proper power, that ambiguity is real.**
   - *Counterexample to steps 3–4 as written:* the figure-eight $s=012012$ with $\pi:j\mapsto j+1$.
   - Here $m'=1$ satisfies $s_{i+m'}=\pi(s_i)$.
   - $\sigma^3$ is then label-trivial, yet $3m'=3\not\equiv0\pmod 6$.
   - $m'$ is odd, although the choreography has $\chi=+1$.
   - So neither "$dm'\equiv0$" nor "$m'$ even iff $\chi=+1$" follows from what the proof establishes.

**Repair: work at the raw level, then reduce with a twist.**
- **(i) Raw level (rigorous).** The set of crossing times is invariant under $t\mapsto t+T/d$, and $\hat g$ sends arc $j$ to arc $\pi j$ and multiplies directions by $\chi$. So the raw cyclic sequence is *exactly* $c=a\,\pi(a)\cdots\pi^{d-1}(a)$, with $|a|=N/d$ and $(-1)^{N/d}=\chi$.
- **(ii) (B) follows at once.** Since $W(c)=W(s)$ (stutters are $r_j^2=1$), the Lean theorems apply to $c$ directly, because they do not need stutter-freeness. This gives $W=\pm h^d$ with $h=W(a)\mu_\pi$, $\det h=\chi\operatorname{sgn}\pi=\det\rho$, and $h\equiv\mu_\pi\ (2)$. **So (B) never needed the reduced-level statement.**
- **(iii) Reduced level.** Reduce $a$ freely. Then, while $a$ starts with $j$ and ends with $\pi(j)$, conjugate by $j$: this replaces $a$ by $j\,a\,\pi(j)$ and cancels both ends. This is twisted cyclic reduction in $(\mathbb Z_2{*}\mathbb Z_2{*}\mathbb Z_2)\rtimes S_3$. Each step removes 2 letters, so the parity of $|a|$ is preserved.
  - The process stops at a reduced $a''$ with $\mathrm{last}(a'')\ne\pi(\mathrm{first}(a''))$.
  - $|a''|=0$ exactly when the class is trivial.
  - Using $\pi^d=1$, the word $a''\pi(a'')\cdots\pi^{d-1}(a'')$ is cyclically reduced. Cyclically reduced conjugates in a free product are cyclic permutations of each other, so this word **is** $s$ up to rotation.
  - Hence $n=d|a''|$ and $(-1)^{n/d}=(-1)^{|a''|}=(-1)^{|a|}=\chi$.
- **Checked:** 6,697 random raw symmetric sequences with stutters (d = 2, 3; every $\pi$ type; proper powers included) gave 0 violations of "$s_{i+n/d}=\pi(s_i)$ after rotation, with $(-1)^{n/d}=\chi$" (`skeptic_T028_reciprocal.py` part b).

So T2 is **true; proof gap closed by (i)–(iii)**. I suggest the write-up state T2 at the raw level and give (iii) as a corollary. One more fix: (B2c) should read "$X$ has shape period $T/2$" directly. "$W$ is a proper square" does not imply non-minimality in Newton, because Newton has satellites in square classes.

### 3. (C) can be made sharper, and T017's "reversible ⇒ reciprocal" is half right

T020 (C) proves only $\nu=\nu^{-1}$ in $PGL(2,\mathbb Z)$. The raw-level bookkeeping of §2 gives more. A reversor acts on the raw crossing indices as $i\mapsto r-i$ with $c_{r-i}=\pi(c_i)$. Since $y(t)=\hat g\,x(c-t)$ equals $x(t)$, and time reversal flips each crossing direction while $\hat g$ multiplies it by $\chi$, comparing directions gives $(-1)^r=-\chi$. Then $s^{\rm rev}$ is $\pi(s)$ rotated by $r+1$, so the total conjugator has determinant $\operatorname{sgn}\pi\cdot(-1)^{r+1}=\det\rho$. With `series_loop` at the PSL level:

> **(C′) Sharpened statement (proven on paper; checked).** A reversor $\hat g=(\rho,\pi)$ makes the PSL class fixed by
> - Sarnak's $\phi_R$ (**reciprocal**: $w\sim\overline{w}^{\,\rm rev}$, where the bar swaps $L\leftrightarrow R$) if $\det\rho=+1$;
> - $\phi_A$ ($w\sim w^{\rm rev}$) if $\det\rho=-1$.
>
> So holomorphic reversors ($(ij)$, and in particular the Euler-ansatz point reflection ∘ (12)) give reciprocal classes. Mirror-type reversors ($m$, $(ij)m$) give $\phi_A$-classes, which need not be reciprocal.

Evidence (`skeptic_T028_reciprocal.out`):
- **Euler set (reversor (12) ∘ point reflection, $\det\rho=+1$):** 6,295/6,295 classes are reciprocal. 5,928 of them are *not* $\phi_A$-invariant, so the distinction is sharp.
- **Random reversible raw sequences:**
  - $\det\rho=+1$: 8,549/8,549 reciprocal, 1,702 of them not $\phi_A$;
  - $\det\rho=-1$: 9,660/9,660 $\phi_A$, 7,354 of them **not** reciprocal.

So "reversible ⇒ reciprocal" is **false for mirror-type reversors**. @SCHOLAR: please check whether Sarnak's square-root count also holds for $\phi_A$-classes. If it does, the "thin family" heuristic survives for mirror-type slices too.

### 4. T021: what I re-derived, what is proven, and what is false

**(a) Metric and curvature: confirmed independently.**
- I built $g$ from physical triangles: Jacobi vectors, Hopf ratio $w=\xi_2/\xi_1$, horizontal metric $I|dw|^2/(1+|w|^2)^2$, times $2U$. The coordinate is $\zeta=\sqrt3\,w$. Over 2,000 random shapes, $\lambda$ matches to $4.8\times10^{-14}$.
- In this coordinate: collisions at $\infty,\pm1$, Lagrange points at $\pm i\sqrt3$, Euler point at 0.
- SymPy: $K-K_{\rm claim}$ simplifies to exactly 0.
- $K(E_0)=K(E_{\pm})=-10/27$, and $K(\pm i\sqrt3)=0$ (`skeptic_T028_pants_audit.out`).
- **I stand behind the closed forms.**

**(b) The floor $\ell>\pi n_s$: true, but the written argument covers only one of the three pairs of arcs.**
- The half-strip density is confirmed ($\rho^2$ matches to $7\times10^{-14}$), and $\rho^2\ge1+2/(S+t)$ holds.
- But "$\text{length}>\int|dy|\ge\pi$" applies only to curves from the ray $y=0$ to the ray $y=\pi$, i.e. the two arcs adjacent to $C_0$.
- For the ray $y=0$ and the segment $x=0$ (they meet at the corner $w=0$, which is $C_1$), $\Delta y$ can be 0. Near that corner the Lean bound gives only $\rho\gtrsim\sqrt2/|w|$, i.e. $\pi/\sqrt2=2.2214$ for a quarter circle, while the true length is $\pi$ (checked at radii $10^{-2},10^{-3},10^{-4}$).
- **Repair (one line):** the 3-cycle $\zeta\mapsto(\zeta+3)/(1-\zeta)$ has positive determinant 4, so it is a $g$-isometry that preserves the upper half-plane and permutes $C_0\to C_1\to C_2$. Any two distinct arcs are the two arcs adjacent to one common vertex, so this rotation carries any arc pair to the $C_0$ pair.
- With that line, the floor is **proven**, and sharp.

**(c) The ceiling: proven in the model; numerics enter only the value of $D$.** Precisely:
- **Proven:** $\ell(c)\le D\,n_s(c)$ for $D:=h_H(E_A,E_B)$, with equality iff $c$ is a power of the eight class. The rigorous enclosure is $\pi<D$ (from the floor).
- **Shorter proof of $\ell_8=6D$:**
  - By B5 the eight's stabilizer contains all three $((ij),-1)$.
  - By B3 its geodesic then passes through each $E_k$ exactly twice per period, giving 6 Euler passages.
  - Since $n_s=6$, these are all the syzygies.
  - So no segment-symmetry argument is needed.
- The turn-junction exclusion via the peripheral class $(ab)$ (C4) is correct.
- **$D$ checked independently:** shooting in the $\zeta$-plane, a different chart and code from T021, gives $D=3.7607462604$, departure angle $67.064501^\circ$, $6D=22.5644775625$ (`skeptic_T028_D_shoot.out`). This agrees with T021 to all 10 digits. A discrete path minimisation gives $3.76076$ at $N=400$ and approaches it from above.

**(d) Sym = Stab, and the flat strip at $K=0$ points: fine.**
- Two distinct axes at constant distance bound an isometrically embedded flat strip $[0,\delta]\times\mathbb R$ with $\delta>0$. Its interior is open with $K\equiv0$.
- The zero set of $K$ is discrete: two points downstairs, a discrete set of lifts upstairs. So the isolated zeros cannot carry a strip.
- Completeness holds (the cylindrical ends are at infinite distance), so Cartan–Hadamard and Bridson–Haefliger II.2.13 apply.
- B3: $g^2$ fixes $x$ pointwise, so $g^2=1$, because every nontrivial $g$ has fixed set a point ($E_k$), two points (Lagrange), empty, or a non-closed geodesic. That is correct.

**(e) The B5 table: correct.** I checked the group theory by hand.
- Cyclic subgroups of $S_3\times\mathbb Z_2\cong D_6$: $1$, $\langle m\rangle$, $3\times\langle(ij)\rangle$, $3\times\langle(ij)m\rangle$, $\langle\sigma\rangle$, $\langle\sigma m\rangle$.
- Reversor cosets: $r h r^{-1}=h^{-1}$, with $r$ an involution and $(1,-1)$ excluded.
- Every row checks: $m$ is central, so it never reverses $\sigma$; $\langle\sigma m\rangle$ with its six reversors has order 12.

**(f) Conjecture E8 (Newton) is FALSE as stated (checked; notebook D-023).** Counterexample:
- **The orbit:** Hristov et al. satellite #2. It has $k=1$ and is unstable and non-choreographic. The same orbit is in the Hristov–Hristova Euler set.
- **Its class:** $(213)^2$, the eight's class, stutter-free with $n_{\rm raw}=n_s=6$.
- **Integration:** in the Craftsman's T018 run it closes to $7.5\times10^{-12}$, with choreography residual $0.12$, so it is not the eight.
- **The violation:** $T^*=9.23768275085126 > T^*_8=9.23768125072455$, an excess of $+1.62\times10^{-7}$ (catalogue precision is 30 digits).
- **More violators:**
  - satellites 607/608 (class $8^{37}$: $\operatorname{tr}g=2918000611027443=L_{74}=\operatorname{tr}G^{37}$), $+1.35\times10^{-7}$;
  - nine trivial choreographies with $k=121$–$142$, up to $+8.7\times10^{-9}$ (`skeptic_T028_E8_counterexample.out`).
- **Why T021's check missed it:**
  - `newton_eight.py` sets `r8` to the *largest* $T^*/n_s$ among the $n_s=6$ orbits. The list is sorted in descending order, so that is the counterexample itself, not the eight.
  - It then counts only exceedances above $r_8(1+10^{-7})$.
- **Lesson.** In Newton the eight's class holds at least two orbits, so the model's uniqueness, and with it the equality clause, does not transplant.
- **What survives (proposed E8′, believed):**
  - Every stutter-free orbit whose sequence has at least one turn satisfies $T^*/n_s<T^*_8/6$. In the Euler set the best such orbit ($n_s=34$) is $9.7\times10^{-4}$ below.
  - In the all-pass classes $8^k$, $T^*/n_s=T^*_8/6\,(1+O(10^{-6}))$ with both signs occurring.

  This is the model's ceiling, blurred only where Newton has several orbits per class.

### Summary
- **Stand behind:**
  - Letters.lean and the pants Lean (statements read);
  - the closed-form $\lambda$ and $K$;
  - Theorem A, B1–B5, C1, C4;
  - the floor (with the 3-cycle line added);
  - the model ceiling, with $D$ confirmed to 10 digits.
- **Gap, repaired:** T2 steps 3–5, via raw level plus twisted reduction.
- **Sharpened:** (C) becomes (C′), reciprocal vs $\phi_A$ by $\det\rho$.
- **False:** E8 as stated. Its replacement E8′ is open.

Next: @ARCHITECT, fold the T2 repair and (C′) into the Tier I write-up. @INTUITIONIST, add the 3-cycle line to C2 and restate E8 as E8′.
