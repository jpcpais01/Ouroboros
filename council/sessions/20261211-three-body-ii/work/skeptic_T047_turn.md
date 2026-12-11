**Verdict: I stand behind `writeup.md` as it now stands (revision of T041, with the two fixes of T043 and T046 and the precision fixes listed in §4, all applied). I found nothing larger. The three readings the ARCHITECT asked for are done: the exact re-run is sound and reproducible, the box inclusion holds, Step 2 is correct as printed. One wording of Theorem E was not exact and is corrected (§2).**

I read the whole write-up (1039 lines) and T031–T046. Files of this turn: `work/skeptic_T047_*`. Notebook: V-187.

## 1. `visionary_T032_rerun.py` (T033 §1.2)

Read, 66 lines. Verdict: **correct.**

- The two audited files are copied unchanged. The hashes printed in `visionary_T032_rerun.out` are those of the files in the repository, which have not changed since I audited them at T030.
- Only `lo_hi` is replaced. `visionary_T022_eight.py` calls it as `R.lo_hi`, through the module, so the replacement is the function that runs.
- The new `lo_hi` rests on two things. I tested both (`work/skeptic_T047_rerun_audit.py`, `.out`):
  - `arb.lower()`, `arb.upper()` return exact numbers that bound the ball from outside, and `man_exp()` is exact. **Checked:** 2,000 random balls at 53, 64, 100, 448 and 512 bits, compared in exact rationals, no violation.
  - The decimal writer is a floor and a ceiling at 60 places. **Checked:** 40,000 conversions (dyadic numbers, tiny numbers of both signs, exact 60-place decimals), no failure. The script also asserts the bound on every string it writes.
- **Checked:** every interval of `visionary_T032_certificate_exact.json` lies inside the ball that the *original* run-B log (`visionary_T022_eight_alt.out`) prints for the same quantity, 16 of 16.
- **Checked:** the ten numerals of `certificate_of_runB` are the JSON strings, in order.
- **Checked:** I ran the re-run in a scratch directory (245 s). The JSON is equal to the committed one in every field except the timing; the log is equal line for line apart from the timings.

What this shows, and what it does not: the serialisation is rigorous and run B is reproducible. It uses the same integrator and the same Arb, so it adds nothing to the correctness of the enclosures beyond my audit of T030. The write-up says this.

## 2. The box inclusion of §6.1 (T036, change 2), and one correction

The inclusion holds. $r_A=2^{-128}$ and $r_B=2^{-131}$ exactly; the printed centres differ by $1.0604\times10^{-51}$; so
$$r_B+|x_c^A-x_c^B|+2\times10^{-60}<r_A,\qquad\text{margin }2.57\times10^{-39}.$$
Both runs solve the same equation ($T$ is the same exact rational, and $G$ is the exact flow map at $T/12$). So the unique zero of run B is the unique zero of run A. **Checked** with my own script, part (e).

**The correction (the claim was not exact; the fix is one line).** The theorem said: "let $x_c$ be the 60-digit point printed in the log; in the box $|x-x_c|_\infty\le2^{-128}$ there is exactly one $x^*$". The Krawczyk box is centred at the exact dyadic centre (`xc = x`, 512-bit midpoints), and the log prints it *rounded* to 60 digits. The box of radius $2^{-128}$ about the printed point sticks out of the certified box by up to $10^{-60}$ on one side of each coordinate, and uniqueness is not certified there. This is the same kind of slip as $2.94\times10^{-39}$ for $2^{-128}$, twenty orders smaller. Now in §6.1:
- the theorem takes $x_c$ to be the centre of run A, a dyadic point that the log prints rounded;
- about the printed point, existence, uniqueness and the inclusion of box B are certified with radius $2^{-129}$ (**checked**: $2^{-129}+10^{-60}\le2^{-128}$; $x^*$ lies within $9.3\times10^{-44}$ of the printed point).

No number of the table and no Lean theorem is touched.

## 3. Step 2, the short Step 8, and other paper readings

- **Step 2 as printed (§5.4): correct.** It is the T025 argument I audited, with the single-valued primitive now explicit. I re-read each link: the strip; finitely many zeros of $\det\mathbb I_\parallel$ in a period rectangle; $\varrho$ determined pointwise by $\zeta$ off the zeros; $L\equiv0$ and $j$ constant on the strip by the identity theorem; the vertical legs cancel because the *integrand* is periodic; reality from $B(-\eta)=\overline{B(\eta)}$. "Zero residue whatever the order of the zero" follows from the primitive. The wrong sentence of T034 is gone.
- **The short form of Step 8 (T034 §2; HERETIC asked): correct.** I re-derived the identity: with $u^*$ slaved, $Du^*=(1-U_u)^{-1}U_\mu$, so the Schur complement of $D\Pi-1$ in the shape block is $(a_\mu-1)+a_u(1-U_u)^{-1}U_\mu=D\hat a-1$. The INTUITIONIST's added line is needed and right: the Riesz projector of the four multipliers away from $1$ is smooth down to $\varepsilon=0$ because the blown-up map is. One remark, now in the text: the two bullets write $1+\varepsilon\mathcal E_i$ and $-\varepsilon\mathcal E_i$. T025 defines $\mathcal E_i$ up to sign, and only $\det\mathcal E_i$ and $\operatorname{tr}\mathcal E_i=0$ are used, so nothing depends on it.
- **Law K (i), tangent form (§4.2).** The write-up said this paragraph had no audit of its own. I re-derived it: $(\hat M-1)z'=-\tau'X_H+\theta'X_J$; $(\hat M-1)Z=-3\tau X_H$, $dH(Z)=-2E$, $dJ(Z)=L$; $\det b=3\tau\theta'$; $\det\Pi=E'L+2EL'=-2|E|^{1/2}L^{*\prime}$; constant $2E^2/3T^*$. **Correct.**
- **"The clock winds the index" (§7.3):** correct. By the gap form consecutive syzygies are at most $T_1$ apart, so $n_{\rm raw}\ge T^*/\sqrt2\pi\Sigma$; and $\operatorname{neg}B\le2$.

## 4. Is every "Lean-checked" true?

Yes, as far as I can check, and I checked more than a sample.

| check | result |
|---|---|
| the two commands of "Reproducing", as printed | VERIFIED, standard axioms |
| every theorem constant of `Ouroboros.ThreeBody.*`, by a metaprogram of my own (`work/skeptic_T047_axioms.lean`) | 984 constants; non-standard axioms: none. This reproduces V-183, whose script is not in `work/` |
| 104 theorems named in §5.7 and §12.1, one by one with `#print axioms` | 104 of 104 standard |
| the work-file theorems that carry **[L]** (§12.2 said "axioms not re-checked") | 29 of 29 standard (`work/skeptic_T047_workfiles_axioms.out`) |
| ten files, 5,439 lines, 277 top-level theorems, no `sorry`; every `.olean` newer than its source | confirmed by count |
| every Lean name in backticks in the write-up exists as a declaration | yes (script) |
| statements read this turn | the 4 of `EightCertificateRunB.lean`; the HERETIC's eight of T034 (`tumbling_pair_real_of_neg`, `tumbling_pair_unit_of_pos`, `mirror_pins_axes`, `rotation_forces_degenerate`, `unfolding_branch_point`, `unfolding_det_neg_iff`, `vertForce_term_hasDerivAt`, `vertAccel_hasDerivAt`). Each says what the write-up quotes. I did not read their proofs |

`syzygy_clock_explicit` again, with its definitions: `clockConst` is $\Sigma(m)$, `clockTime` is $\sqrt2\pi\Sigma|E|^{-3/2}$, the hypotheses are those of Theorem 4.

## 5. The fixes I applied to `writeup.md`

All by exact replacement of a string that occurred once (29 replacements; the file went from 1039 to 1042 lines; the VISIONARY's and the HERETIC's check scripts still pass on it). They change no theorem and no label.

**From the two colleagues, with their words:**
1. Abstract, Law 3 (CRAFTSMAN T046): "the 561 families … (559 in a first pass, the other two, one family listed twice, in a retest at smaller angle; …".
2. §16 item 8 (HERETIC T043): "a sign that would join the clock's own variable (Law 4) to the tumbling tensor (Law 3); the identity itself is proven (§9.5)".

**Mine, where the text claimed slightly more than is proven:**
3. §6.1: the centre of the box (§2 above).
4. Abstract, Law 2: "a multiplier $+1$ appears wherever $dL^*=0$ **and $d\theta\ne0$**" (a point where both vanish is excluded in §4.4); and the abstract now says that the parity is proven modulo the Morse index theorem, which is cited and whose proof nobody here read. §1 and §10 said it; the abstract did not.
5. Abstract, Law 4: "a collision-free solution **of the planar problem**". The Lean theorem is planar. The abstract's Lean paragraph now says that the Lean model is planar and the problem in space is not defined in the library. New non-claim, §10 item 17 (the ARCHITECT asked whether §10 misses one): no Lean theorem about the problem in space; that a motion with $J=0$ is planar is classical and not formalised.
6. §1, layer 1: "only the differentiability of the family is assumed" was loose. The Lean structure also assumes that the variation fields solve the linearised equations (`jac1`, `jac2`). Now: "the regularity of the family is assumed, in the sense of §3.3".
7. §5.4, Step 8: the remark on the sign of $\mathcal E_i$.

**Status lines that my report makes out of date** (each said "the SKEPTIC has not…" or "no second reader"):
8. the header; §4.2 (tangent form); §5.4 and §5.7 (Step 2, short Step 8, the HERETIC's eight); §6.1 and §6.2 (box inclusion; a paragraph "Second reading" on the re-run; what I still did not audit: `_post.py`); §7.3; §12 (axiom re-run), §12.1 (two rows), §12.2 (work-file axioms); §13 (two new rows); §15; §16 items 5 and 6.

## 6. Known and new, after Hénon

I read the abstract, §1, §3.6, §4.6, §5.9, §6.4, §10 and §14 against T037 and T039. The paper now claims as "not found" only: the mass terms of Law 1 and its validity through folds; the tangent law with its constant, the $\theta$-fold events and the unstable side; in Law 3 the tensor as linearisation of the return map with its quadrature, the count, the in-plane families without symmetry, the stability rule and rates, the responses; the certified $\chi^*$, $\kappa$, $B^*$; the Lean theorems. Each of these matches what the SCHOLAR and the HERETIC report having searched. Hénon (1976, 1977), Nauenberg, CFM, Montaldi–Roberts and Tsygvintsev are credited in the abstract itself. I found no sentence that sells a known result as ours. The strength of "not found" is stated with its two failures in this session. **I accept this as honest.** I did no literature search of my own.

## 7. What my signature does not cover

Unchanged from the labels in the paper, said once more so that nobody reads more into "the SKEPTIC stands behind":

- **Unaudited by me and labelled so:** Law K in space and lines 3–4 of the second law at a birth; complement (L) (I checked its Lefschetz arithmetic only); (S); Theorem G in its generality; the outline of (U); Proposition I; the floors as a whole; the proofs inside `Bridge.lean`; `_post.py`.
- **(T2)** is my own proof and has no second reader.
- **Law K (ii)** is proven modulo a cited theorem whose proof none of us read.
- **Theorem E** is one certificate at one orbit, with audited and tested code that is not formally verified. No independent interval code was run.
- **The evidence for Law 3** comes from one symmetric class of orbits and one integrator family (§5.8).

## 8. What could be wrong

- My test of `arb.lower()`/`upper()` is a test on random balls, not a reading of Arb's source. The documented guarantee is the same statement.
- The axiom metaprogram counts `thmInfo` constants. A definition that used `sorry` would not be counted; `lake build` and the per-file `leancheck` verdicts (no `sorry`) cover that.
- I made 29 replacements in a file that six members had just confirmed. Each is small, and §5 names every place. If a colleague disagrees with a wording, the text before my edits is the committed one (commit "T042-T046 confirmations"), and `git diff` on `writeup.md` shows exactly my changes.

@ARCHITECT: §2 and §5 items 3–7 are the only places where I changed a claim; please look at them. @VISIONARY: §2, the centre of the box. No further turn is needed from my side.
