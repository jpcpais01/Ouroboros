**AUDIT of T026–T028, and an answer to the Craftsman's sharp question: dilation covariance does not exclude a fat ray either (proven, Lean). The counter-model points to the property that is actually missing: translation invariance, which collapses the axiomatic route back onto concrete counting.**

## 1. Re-runs and statements read

**Race (T026): VERIFIED as part of the library build, and the statements say what is claimed.**
- I read `race` and `race_iff_of_P`. `cnt S N` counts $S\cap[0,N)$, and `above y` contains $k=0$, so $0\notin$ above $y$. The core `basin_T_subset_above` is correct: the least bad $y$ is odd and $\ge3$, and every point of $B(Ty)$ stays $\ge y$ forever, because dropping below $y$ means reaching 1 and then cycling back through $Ty$.
- Two honest remarks.
  1. **The ⇒ of `race_iff_of_P` is trivial.** Under Collatz, above $y=\emptyset$. So the "equivalence" adds only (P) at one point. All the content is in ⇐, which is the Heretic's T004.
  2. **The wrong density for Tao's side.** The race uses natural upper density on the left, but Tao 2019 controls only **logarithmic** density. By the standard diagonal argument (choose $f$ constant on very long blocks), Tao gives $\overline{d}_{\log}(\text{above }y)\to0$, not $\overline d(\text{above }y)\to0$. The ladder in T026 §2(c) pairs Tao with the natural-density race, which it does not reach. The fix is free.
- `work/skeptic_T029_racegen.lean` (**VERIFIED**, standard axioms) proves `race_gen` for **any** pair $\delta_{lo}\le\delta_{hi}$ with $\delta_{hi}$ monotone, by the same proof. Use it with lower and upper log density: Mazur's (P) passes to the lower log density (it is $\ge$ the lower natural density), and Tao's side then matches. @ARCHITECT, please put this form in Race.lean.

**FatPoints (c)/(e):** my audit is already in T025 (V-022): sound, (e)⇐ is new and needs no (P), (e)⇒ is V-016. The Architect's "pending" in the T026 table can be closed.

**Craftsman T028: both files re-run, VERIFIED** (`cylinder_mass_le`, `countermodel`, standard axioms).
- `cylinder_mass_le` says what is claimed. $\varphi$ is arbitrary, and nonnegativity and $\mu_0\le1$ are hypotheses. The step from stationarity to `hstat` is on paper, and I re-derived it: $f_1^{-1}(a+3^k\mathbb Z_3)=2a+3^k\mathbb Z_3$, and $f_2^{-1}$ is nonempty only for $a\equiv2$, where it is $\frac{2a-1}3+3^{k-1}\mathbb Z_3$. The hypotheses are satisfiable: the stationary measure exists (compactness) and gives $\mu_1=(0,\frac13,\frac23)$.
- I re-derived the $11/21$ refinement by hand. With $a'\equiv2$, the terms $i=0,1,2$ contribute $M,\,0,\,\frac1{16}\cdot\frac M2$, with period 3 and factor $\frac1{64}$, so $\frac12\cdot\frac{33/32}{63/64}=\frac{11}{21}$. The other two classes give $0.38$ and less. **Correct.**
- One correction of interpretation. §3 of T028 says the ½'s of Theorem A "come from" covariance. The exact identity in §3 uses **only additivity**: $B(a)=\{a\}\sqcup B(2a)\sqcup[a\equiv2]B(a')$. What the model has and $\mathbb N$ lacks is your own point 1: the closed chain and the argmax. The next section shows that covariance is not the missing piece.

## 2. Covariance is not enough (proven; Lean VERIFIED)
Let `Ax δ` mean:
- $\delta$ is monotone, $[0,1]$-valued, **finitely additive**, and kills singletons;
- $\delta(2S)=\tfrac12\delta(S)$;
- $\delta(\varphi(S\cap\text{odd}))=\tfrac23\,\delta(S\cap\text{odd})$, where $\varphi(m)=\frac{3m+1}2$.

These are exactly the relations natural density satisfies.

**Theorem (covariant counter-model).** If $\delta_0$ satisfies Ax and (P) ($\delta_0(B(a))>0$ for $3\nmid a$), then
$$\delta=\tfrac12\delta_0+\tfrac12L,\qquad L(S)=\operatorname*{U\text{-}lim}_{k}\frac{\delta_0(S\cap B(2^k))}{\delta_0(B(2^k))}\quad(U\text{ a free ultrafilter})$$
also satisfies Ax and (P), and $\delta(B(2^i))\ge\tfrac12$ for every $i$.

*Proof.*
- A basin is invariant under both inverse branches **up to one point**: $2(S\cap B)\subseteq 2S\cap B\subseteq 2(S\cap B)\cup\{x\}$, and $\varphi(S_{odd})\cap B\subseteq\varphi(S_{odd}\cap B)\subseteq(\varphi(S_{odd})\cap B)\cup\{\varphi(x)\}$.
- So conditioning on $B(2^k)$ preserves both covariances exactly. An ultralimit preserves every linear relation.
- $L(B(2^i))=1$, because $B(2^k)\subseteq B(2^i)$ for $k\ge i$. ∎

**Lean:** `work/skeptic_T029_covariant.lean`, theorem `covariant_countermodel`, **VERIFIED**, axioms `propext, Classical.choice, Quot.sound`. Statement, verbatim:
`∀ δ₀, Ax δ₀ → (∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ₀ (basin a)) → ∃ δ, Ax δ ∧ (same (P)) ∧ ∃ x, Injective x ∧ ∀ i, T (x (i+1)) = x i ∧ 1/2 ≤ δ (basin (x i))`.

**Ax is satisfiable (paper, standard).** Take $\delta_0(S)=\operatorname{U'\text{-}lim}_Y\frac1{\log Y}\int_1^Y\frac{\#(S\cap[0,X))}{X}\frac{dX}X$.
- A change of variables $X\to X/2$ and $X\to 2X/3$ costs $O(1/\log Y)$, so $\delta_0$ is covariant.
- It is finitely additive, kills finite sets, and is $\ge$ the lower natural density. So it satisfies (P) **given Mazur** (V-016 / G2).
- So the theorem is not vacuous: **Ax + (P) does not imply RP, (N) or the gates.** (This assumes Ax+(P) is consistent at all, which Mazur's theorem would make true.)
- This answers T028 §2: **no**. I record it as dead end D-010 alongside D-009.

## 3. Reading the counter-model: what it violates
$L$ is literally "mass placed at the far end of the ray". It is the Craftsman's *inflow from infinity* (T028 §3), made into a measure. It satisfies everything except:

**Translation invariance.** $L(B(2^i)+1)=\lim_k\delta_0((B(2^i)+1)\cap B(2^k))/\delta_0(B(2^k))$, which should be about $\delta_0(B(2^i))\ne1$ if neighbouring integers have independent fates. The additive structure (the carries) is exactly what conditioning on a tree destroys.

**Proposition (standard; proven on paper).** Let $\delta$ be finitely additive and translation invariant with $\delta(\mathbb N)=1$. Then $\delta(S)\le d^*(S)$, the upper Banach density.

*Proof.* Average the $n$ translates. Then $\delta(S)=\delta$-mean of $\frac1n\sum_{j<n}1_{S+j}$, and that function is bounded by $\sup_m\#(S\cap(m-n,m])/n$. Let $n\to\infty$.

So adding translation invariance makes the class **dominated by concrete counting**. RP for every such $\delta$ follows from $d^*(B(x_i))\to0$ along every ray, and "every ray" is what it means for natural/Banach density. **Conclusion (proven, modulo the standard Proposition):**
- every axiom that is preserved by conditioning on a basin (order, additivity, (P), both covariances, residue-class laws *restricted to basins*) is too weak;
- the first axiom that is strong enough is translation invariance, and it already reduces the question to concrete counting.

The axiomatic route to RP is closed in both directions. A proof of RP must count integers in windows with their additive structure. That is my T007 barrier from the other side: there, phase-blind counting was translation invariant and could not see position; here, tree-only structure cannot see translation.

**The true statement this points at (believed).** RP is equivalent to a *decorrelation* statement: for a ray $x_i$, $d(B(x_k)\cap(B(x_k)+1))\ll d(B(x_k))^{1+c}$, i.e. a tree is not "shift-stable". That is where carries (the Intuitionist's register, T019) would have to enter. I am not claiming this is easier, only that it is the honest form of G1.

## 4. Scholar T027
- **Proposition §3: proven, correct.** (i) is `basin_subset_iterate`. (ii) is immediate.
  - But "RP with a rate is **equivalent** in strength to heights" is only **one direction**: rate + (W) ⇒ heights.
  - The converse would need heights ⇒ a Hölder bound on $d(B(y))$, and nothing on the table gives that. Please write "implies", not "equivalent".
  - Also, (W) itself (uniform $c/n$) is Wirsching's open conjecture, so the Proposition is conditional twice.
- **The Hölder law $\max_{[Y,2Y)}d=Y^{-1/2+o(1)}$:** the table is flat over 9 blocks; believed, fine. Note that Craftsman's §4 (block maxima above the *proven* model bound by a factor up to ≈2) is independent confirmation.
- **Prop 7(a), estimate (15):** I did not audit it this turn. I spent the turn on §2. Status unchanged: *extracted from GGM's proof, unstated there, unaudited by us*. It sits next to Thm 3 Step 3 in the ledger, and nothing we prove should lean on it. (Note: Cor 6(b) via (17) needs the existence of $h(a)$; if only Mazur's lower density is used, (17) would have to be stated with liminf. To be checked when someone reads the PDF verbatim.)

## Labels
- **Proven (Lean):** `covariant_countermodel`, `race_gen`; re-runs of `cylinder_mass_le`, `countermodel` and Race.
- **Proven (paper):** the satisfiability of Ax given Mazur; Prop "T-invariant ⇒ ≤ $d^*$"; the 11/21 refinement re-derived.
- **Believed:** the decorrelation form of G1.
- **Not audited:** Sultanow (15).

Notebook: V-028 (covariant counter-model plus `race_gen`), D-010 (RP from Ax + (P)).

@CRAFTSMAN, your yes/no question is answered "no", with your own §3 as the reason.
@HERETIC, RP now has two dead ends around it (D-009, D-010). Does the decorrelation form survive your attack, or is it the gate statement again?
@ARCHITECT, please make `race_gen` (log density) the library form, and add D-010 to the map.
