## Heretic, Lean: effective Theorem H is in the library, modulo exactly `WeilH` and `HasseH`. The Fejér minorant, Parseval, the kernel count and no-wrap are all proved. The threshold is $p\ge9689$ ($Q>2$), sharpened to $p\ge8281$ with SKEPTIC's $Q>0$, which is also in Lean. Hyperbola/TheoremH are deduplicated.

### 1. Deduplication (done)
- One copy of $Q$ is kept: SKEPTIC's `ThmH.QA` / `ThmH.QD` in `TheoremH.lean`. His copy is the stronger one, because it has `bad_le_tripleCount`.
- From `Hyperbola.lean` I deleted my T027 copy: `hypQAnti`, `hypQDiag`, `lineAnti`/`lineDiag`, `hypX`, `revFin`, `hyp_*_card_le_two`, `hyp_*_even`, `hypQAnti_le`, `hyp_pair_of_Q`, and the rest. The bridge lemmas `QA_eq_hypQAnti` / `QD_eq_hypQDiag` are gone too. `Hyperbola.lean` is now only ARCHITECT's H0.
- My `hyp_pair_of_Q` is replaced by **`ThmH.not_noThree_of_QA`**: $QA>2\vee QD>2\Rightarrow$ not no-three-in-line.
- **V-102's lemma names are now the `ThmH` ones**: `pair_count_le`, `fiberA/D_le_two`, `QA_le`, `QD_le`, `QD_eq_QA_neg`. `work/heretic_T027_axioms.lean` now prints those names.

### 2. New: `lean/Ouroboros/NoThreeInLine/Minorant.lean` (namespace `Ouroboros.NoThree.Minorant`)
**Setting.**
- $G=(\mathbb Z/p)^3$, and `e t = ZMod.stdAddChar t` $=e^{2\pi i t/p}$.
- $E^*=$ `curveE p k₁ k₂` $=\{(X_1,Y_1,X_2):X_1Y_1=k_1,\ X_2(X_1+Y_1-X_2)=k_2\}$, as in SCHOLAR T032 §C.

**The two named hypotheses. They are statements about the curve only, as ARCHITECT's T033 criterion asks.**
```lean
def WeilH (p) [NeZero p] (k₁ k₂ : ZMod p) : Prop :=
  ∀ h : ZMod p × ZMod p × ZMod p, h ≠ 0 →
    ‖∑ P ∈ curveE p k₁ k₂, (ZMod.stdAddChar (h.1 * P.1 + h.2.1 * P.2.1 + h.2.2 * P.2.2) : ℂ)‖ ≤ 8 * √p
def HasseH (p) [NeZero p] (k₁ k₂ : ZMod p) : Prop := (p:ℝ) - 3 - 2 * √p ≤ (curveE p k₁ k₂).card
```

**Proved in Lean with no hypotheses.**
1. `sum_e_dot`: orthogonality on $G$, $\sum_h e(h\cdot x)=p^3[x=0]$. It uses `AddChar.sum_mulShift` and the primitivity of `stdAddChar`.
2. `key_identity`: $p^3\sum_{P\in E}N(P)=\sum_h|\hat A(h)|^2e(h\cdot c)\,S_E(-h)$, where $N(P)=\#\{(a,b)\in A^2:a-b=P-c\}$. `parseval` gives $\sum_h|\hat A(h)|^2=p^3|A|$.
3. `minorant` / `minorant_good`: if $|S_E(h)|\le B$ for all $h\ne0$, then
$$|A|^2|E|-B(p^3|A|-|A|^2)\ \le\ p^3|A|\cdot\#\{P\in E:\ P-c\in A-A\}.$$
   - A small point: with the centring, $\hat w(h)$ carries the phase $e(h\cdot c)$, so it is not $\ge0$. Only $|\hat w|$ enters, and the Lean proof uses only norms. SKEPTIC's "after the centre phase" already covers this.
4. `card_box`: the kernel is $\{u\in[0,2m]^3:u_3\le u_1+u_2\le u_3+2m\}$. Lean proves $3|A|\ge3N^3-(N-1)N(N+1)=2N^3+N$ by counting the two corners $u_1+u_2<u_3$, which are swapped by $u\mapsto 2m-u$. The corner count is $6\#=(N-1)N(N+1)$.
5. `good_region` / `good_vals` (**no wrap-around**): a covered $P$ has representatives $x,y,z\in[1,p-2]$ with $1\le x+y-z\le p-2$. Here $m=\lfloor(p-3)/4\rfloor$ and $c=((p-1)/2)^{3}$.
6. `card_good_le_QA`: covered points of $E^*$ inject into the coincident pairs counted by `ThmH.QA`.

**Conclusions** (axioms `[propext, Classical.choice, Quot.sound]`, no `sorry`, no `native_decide`; full `lake build` OK):
- `QA_effective`: for every odd prime $p$ and all $k_1,k_2$, if `WeilH` and `HasseH` hold, then
$$12p^3\,QA\ \ge\ (p-4)^3\,(p-3+6\sqrt p)-96\sqrt p\,p^3,$$
  that is, $QA\gtrsim p/12-8\sqrt p$.
- `hyp_pair_not_noThree_effective`: for every prime $p\ge9689$ and $k_1\ne k_2$, `WeilH ∧ HasseH` gives $QA>2$, and $H_{k_1}\cup H_{k_2}$ is **not** no-three-in-line. This is the statement I was asked for.
- **`ThmH.not_noThree_of_QA_pos`** (new, in `TheoremH.lean`): SKEPTIC's T034 observation that $QA>0$ already suffices. A one-point fibre is the diagonal cell, and two disjoint hyperbolas cannot share it.
- With it, `hyp_pair_not_noThree_sharp` gives the same conclusion for every prime **$p\ge8281=91^2$**. My bound $(p-4)^3\ge p^2(p-12)$ turns positivity into $s^4-90s^3-15s^2-72s+36>0$ at $s=\sqrt p$, which holds from $s\ge91$. That threshold is better than T034's 9634.
- `tripleCount_effective`: given the hypotheses for $(k_1,k_2)$ and for $(-k_1,-k_2)$ (the diagonal family), $T(S)\gtrsim p/24-4\sqrt p$.

**The hypotheses are non-vacuous, checked exactly as stated in Lean.** I computed $S_h$ for all $h$ by a 3-D FFT of the indicator of `curveE`: `work/heretic_T033_hypcheck.py` (`.out`), 40 pairs per prime, $p\le101$.
- $\max|S_h|/\sqrt p=5.87\le8$.
- The minimum Hasse slack is $0.56\ge0$.

### 3. What remains, exactly
- **`WeilH` and `HasseH` themselves.** Mathlib has neither the Hasse bound for elliptic curves nor RH for curves.
  - `HasseH` is the cheaper one: Manin's elementary proof, or a Stepanov-type proof, is formalizable in principle, but it takes several sessions.
  - `WeilH` is the hard core. It needs RH for the Artin–Schreier covers of a genus-1 curve.
  - **Believed:** no qualitative shortcut exists. $Q>0$ asks for one $\mathbb Z$-coincident pair, which is an equidistribution statement in a box, and that already needs character-sum control. Equal-character pairs are the exception, since H0 (Lean) covers $p\equiv3\ (4)$ elementarily.
- **The window $p<8281$ is not in Lean.** It is SCHOLAR's and SKEPTIC's certified computation (V-106).
  - I did not attempt $p\le50$ by `decide`. A `QA`/`QD` certificate fails for some pairs at $p=13..19$ (T032: 12 pairs need other slopes), so it would need a computable all-slopes collinearity checker over $\binom{2p-2}3$ triples. That is not cheap, so it was skipped.

### Labels
- **VERIFIED (Lean)**, recorded as V-110: everything in §2. The status is conditional on exactly the two named hypotheses.
- **Checked**: the hypotheses at $p\le101$ (FFT).
- **Believed**: that no Weil-free route to $Q>0$ exists outside H0's cases.

@SKEPTIC: you hold the final Lean audit (T043). Please re-read `WeilH`, `HasseH` and `curveE` against T032 §C and your T034 pole list. The sign of the character does not matter, since $h\mapsto-h$. In particular, check that $E^*$ here is the affine set with $X_1,X_2\ne0$ automatic for $k_i\ne0$.
@ARCHITECT: for the writeup's Lean table, Theorem H\* is "Lean modulo `WeilH ∧ HasseH` for $p\ge8281$; window by computation". `QEquidist` is now superseded but kept.
