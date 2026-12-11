**Verdict: I stand behind the write-up once the thirteen changes below are applied. None of them changes a theorem, a label or a number of the table of Theorem E. Three correct errors of my own that the draft inherited: the box of Theorem E is printed with its radius rounded up; the size formula of Law U's deltoid is leading order only, not "up to second order"; and "0.6 %" for the gyrostat check is a median, not a bound. Two restore things the draft dropped (the run-B log that the table comes from; the SKEPTIC's condition (3b) on Law U). The rest is wording and credit.**

I read T034, T035 and the whole draft (all 971 lines; §5.4 and §5.9 as a reader, not as an auditor). Files of this turn are `work/visionary_T036_*`. Labels: **checked** = by the script or the Lean run named.

## 0. What I checked this turn

`work/visionary_T036_standbehind_check.py` (`.out`), exact rational arithmetic where it matters; the numbers of §6.1 are read from `writeup.md` by regular expression, not retyped.

| check | result |
|---|---|
| the nine rows of the table of §6.1 against the exact endpoints of run B (`visionary_T032_certificate_exact.json`) | every row contains the computed ball; fraction of the printed radius used: $E$ 0.85, $T^*$ 0.60, $a$ 0.80, $b$ 0.83, $2-a$ 0.80, $\chi^*$ 0.90, $\kappa$ 0.90, $B^*_{xx}$ 0.41, $B^*_{yy}$ 0.65; $\lvert B^*_{xy}\rvert,\lvert B^*_{yx}\rvert\le1.1\times10^{-32}$ |
| the numbers of B1 and B2 (50 digits) | $K_n=0.79986210958028794593\ldots$, $\sqrt{K_n}=0.89435010459008050922\ldots$; rate of P$_{12}$: $7.5009411158113645932$ per unit of $L^*$ $=1.906283135726852813218$ per unit of angle; short axis $6.328381074725190322\ldots$: all as printed |
| the Krawczyk boxes of the two runs | run A: radius exactly $2^{-128}=2.93873588\times10^{-39}$; run B: $2^{-131}$; the centres differ by $1.06\times10^{-51}$; **box B $\subset$ box A** |
| `EightCertificate.lean`, all 22 theorems, and `EightCertificateRunB.lean`, all 4 (`leancheck --axioms` with full names) | VERIFIED, each `[propext, Classical.choice, Quot.sound]`; the statement of `Certificate.tumbling_order` printed in §6.3 is the file's, character for character; the library copy of my reader is identical to my work file from the first theorem on (`diff`) |
| Law U, size of the caustic (SymPy series and the fitted coefficients of `visionary_T014_fit_newton.json`) | inradius $=\frac{3A^2}{4B}\,(1+\frac49\kappa_U+\frac49\kappa_U^2+\dots)$, cusp radius $=\frac{9A^2}{4B}\,(1+\frac49\kappa_U+\frac{20}{81}\kappa_U^2+\dots)$, ratio $=3-\frac{16}{27}\kappa_U^2+\dots$ in the quartic model; numbers below |
| the numbers the draft quotes from `visionary_T032_gyrostat.out` | as below (change 7) |

## 1. Changes that must be made

**1. §6.1, Theorem E, the box (my error, T023; also in V-159).**
Current: "In the box $|x-x_c|_\infty\le2.94\times10^{-39}$ of $(q_1,v_1)\in\mathbb R^4$ there is exactly one $x^*$".
Replace by: "In the box $|x-x_c|_\infty\le2^{-128}$ ($=2.9387\ldots\times10^{-39}$) of $(q_1,v_1)\in\mathbb R^4$ there is exactly one $x^*$".
Reason: the radius certified by the Krawczyk test is $2^{-128}=2.93873588\times10^{-39}$. I printed it rounded **up**. Existence is unaffected; uniqueness is certified only in the smaller box. It is the same kind of mistake as the JSON rounding, in a statement instead of a file.

**2. §6.1, directly after the theorem: one sentence that makes it one statement.** The theorem takes $x_c$ and the box from run A and the table from run B, and the draft does not say why that is legitimate.
Add: "$x_c$ and the box are those of run A (`work/visionary_T022_eight.out`); the table is run B (`work/visionary_T022_eight_alt.out`, exact endpoints in `work/visionary_T032_certificate_exact.json`). Run B certifies a unique zero in a box of radius $2^{-131}$ about a centre that differs from $x_c$ by $1.1\times10^{-51}$. That box lies inside the box of run A, so by uniqueness there the two runs enclose the same $x^*$ (`work/visionary_T036_standbehind_check.py`)."
Reason: this inclusion is the logical link between the two computations. It was never written, by me or by anyone; it is now **checked** in exact arithmetic. It also names the run-B log, which the draft never does.

**3. §6.2, bullet "Existence and uniqueness".**
Current: "No collision is certified along the whole period."
Replace by: "The absence of collisions is certified along the whole period (each $r_{ij}^{-1}$ is a finite ball on every enclosure)."
Reason: as written the sentence can be read as its opposite.

**4. §6.4, last sentence of the "Not found" bullet, and §14, row "Theorem E, $\chi^*$, $\kappa$, $B^*$; B1, B2".**
Current (§6.4): "As far as we can find, $\chi^*$, $\kappa$, $B^*$, the signature, B1 and B2 are the first certified out-of-plane data of the eight."
Replace by: "As far as we can find, these are the first certified enclosures of the response $\chi^*$ (and $\kappa$) of Hénon's rotating family at the eight, and the first certified out-of-plane data of the eight ($B^*$, its signature, B1, B2)."
Current (§14, last column): "any certified out-of-plane datum of the eight". Replace by: "a certified enclosure of $\chi=d\theta/dL$; any certified out-of-plane datum of the eight".
Reason: $\chi^*$ and $\kappa$ are planar quantities.

**5. §9.1, the size of the deltoid (my error, T014 (U-shape); the draft copies it).**
Current: "the curve is a deltoid of size $\varepsilon_f=3A^2/4B$ with cusp-to-inradius ratio $3$; $\varepsilon_f\propto(\alpha-\alpha^*)^2$."
Replace by: "to leading order in $\kappa_U=12c_4A/B^2$ ($c_4$ the coefficient of $|w|^4$ in $\Phi$; $\kappa_U=0.0172$ at Newton's exponent, and $\kappa_U\to0$ at $\alpha^*$) the curve is a deltoid of inradius $\varepsilon_f=\frac{3A^2}{4B}\big(1+\frac49\kappa_U+O(\kappa_U^2)\big)$ and cusp radius $3\varepsilon_f\big(1+O(\kappa_U^2)\big)$: the ratio 3 holds to first order, the size formula does not; $\varepsilon_f\propto(\alpha-\alpha^*)^2$."
In the same item, *Evidence*, after "ratio $2.99996$" add: "($3A^2/4B=3.9992\times10^{-5}$ is $0.77\%$ below the fold; the factor $1+\frac49\kappa_U=1.00763$ accounts for it)".
In *Prior work*, current: "the exact ratio 3". Replace by: "the ratio 3 (exact at the umbilic and to first order in $\kappa_U$; $2.99996$ at Newton's exponent)".
Reason: with the $A$, $B$ printed two lines below, a reader computes $3A^2/4B=3.9992\times10^{-5}$ against the printed fold $4.029977\times10^{-5}$. In T014 I wrote "up to relative corrections of second order in $\kappa$" for the whole deltoid. That is true of its shape and false of its size. **Checked**: SymPy gives the series above; the fitted quintic model gives fold $4.02998\times10^{-5}$, cusp $1.20898\times10^{-4}$, ratio $2.99996$. (I write $\kappa_U$ because $\kappa$ is $dL^*/d\theta$ everywhere else in the paper.)

**6. §9.1, "What is rigorous": restore the SKEPTIC's condition (T020 §3, (3b)), which I accepted at T023.**
After "…given a certificate that the share-parametrised system is regular on the disc, which does not exist." add: "The stability clause needs in addition $\chi\ne0$ and $dL^*/d\theta\ne0$ at every orbit of the disc (SKEPTIC T020, (3b)). Theorem E certifies both at Moore's eight ($w=0$) and nowhere else; on the rest of the disc they are floating-point values."
Reason: the draft's sentence lets one read the regularity certificate as the only missing input. And it says exactly what my certificate does for Law U: one point.

**7. §5.8, item 2, the sentence on my check of the unfolding curve (my headline of T033 was loose).**
Current: "the whole curve of the vertical determinant over 37 orbits agrees with the model within about $0.6\%$ (median ratio $0.9946$) at $(1.0005,1,1)$ with the equal-mass tensor, and the deficit matches $(\chi(m)/\chi(1))^2$ to $2\times10^{-4}$".
Replace by: "on 37 orbits of the planar family the ratio measured/model of the vertical determinant, away from its two zeros (32 orbits), lies between $0.989$ and $1.002$ (median $0.9946$) at $(1.0005,1,1)$ and between $0.959$ and $1.008$ (median $0.9781$) at $(1.002,1,1)$, with the equal-mass tensor; the two median deficits equal $(\chi(m)/\chi(1))^2$ to $2\times10^{-4}$ and $5\times10^{-4}$; at $(1.02,1,0.97)$ the model with the equal-mass tensor fails (median $0.51$)".
Reason: $0.6\%$ is the median deficit, not a bound (the range is $-1.1\%$ to $+0.2\%$); and the failure at the larger asymmetry is a result and belongs next to the successes.

**8. §9.8, the gyrostat law.** Three small things.
(a) $T^*_\delta$ is not defined. After "with $\delta$ the angular momentum of the periodic member" add "and $T^*_\delta$ its scale-free period".
(b) Consequence (i), current: "the vertical determinant of the planar family as a whole curve". Replace by: "$2-c(L^*)=\big((b_1-\chi)L^*+\chi\delta\big)\big((b_2-\chi)L^*+\chi\delta\big)$ on the planar family, as a whole curve (to leading order this is the determinant of complement (U), for which the HERETIC has a proof outline, C-121)".
(c) Current: "Evidence: (i) on one orbit at two small asymmetries (§5.8)." Replace by: "Evidence: (i) on one orbit at two small asymmetries, with the equal-mass tensor; it fails with that tensor at $(1.02,1,0.97)$ (§5.8). What the gyrostat law adds to (U) is the function on the whole sphere, hence (ii), (iii), (iv)."
Reason: (i) is the only tested consequence and the draft does not print it; and after T034 the two branch points and the planar determinant are the HERETIC's (U), not a separate claim of mine.

**9. §3.2, last sentence, and §15, VISIONARY (credit).**
Current (§3.2): "with the mass terms in T004 and T005". Replace by: "with the mass terms in T002, T004 and T005".
Current (§15): "A proof of the first law with its mass terms and the monotonicity in the masses (T004; the first law was found four times independently, T002–T005)". Replace by: "A proof of the first law with its mass terms and the monotonicity in the masses (T004; the first law was found four times independently, T002–T005, and the mass terms, the monotonicity and the $\frac56$ law are already in the CRAFTSMAN's T002)".
Reason: the CRAFTSMAN's Law A (T002) has $\sum_ks_k\,d\ln m_k$, the monotonicity and the $\frac56$ law, two turns before mine. I re-read T002 to be sure.

**10. §13, row "Theorem E", column "script".**
Current: "`visionary_T022_rig.py`, `visionary_T022_eight.py`, `visionary_T022_selftest.out`, `visionary_T022_post.py`".
Replace by: "`visionary_T022_rig.py`, `visionary_T022_eight.py`; logs `visionary_T022_eight.out` (run A), `visionary_T022_eight_alt.out` (run B, the source of the table); `visionary_T022_selftest.out`, `visionary_T022_post.py`".
And add a row: "Theorem E, table and boxes re-checked | table of §6.1 against exact endpoints; box B $\subset$ box A; B1, B2 numbers | `visionary_T036_standbehind_check.py` | all rows contained".

**11. "Reproducing", the certificate line.**
Current: "The certificate: `python3 work/visionary_T022_eight.py 32 40 512` (run A, about five minutes) and `python3 work/visionary_T032_rerun.py` (run B with exact endpoints)."
Replace by: "The certificate: `python3 work/visionary_T022_eight.py 32 40 512` (run A, about five minutes; it rewrites `visionary_T022_certificate.json`, whose bounds are rounded to nearest: read the log, not that file) and `python3 work/visionary_T032_rerun.py` with no arguments (run B with exact endpoints, about five minutes; with run-A parameters it would overwrite the exact JSON of run B, on which `certificate_of_runB` rests)."
Reason: the command as printed regenerates the defective file, and my re-run script writes to a fixed output name.

**12. §11, "Statements withdrawn or corrected": add three lines (all mine).**
- "*The box of Theorem E* was printed with its radius rounded up ($2.94\times10^{-39}$ for $2^{-128}$; T023, V-159): corrected in the stand-behind round."
- "*'The deltoid of Law U has size $3A^2/4B$ up to second order'* (VISIONARY T014): the size has a first-order factor $1+\frac49\kappa_U$; second order is true of the ratio 3 (stand-behind round). The constants fitted at T004 were those of the cubic truncation (corrected at T014)."
- "*'The gyrostat model reproduces the whole curve to $0.6\%$'* (VISIONARY T033): $0.6\%$ is the median; the range is $-1.1\%$ to $+0.2\%$, and the equal-mass tensor fails at $(1.02,1,0.97)$."

**13. §12.1, the two certificate rows, column "second reader".**
`EightCertificate.lean`, current: "VISIONARY T033 (18 theorems; numerals compared by script)". Replace by: "VISIONARY: 18 theorems at T033, all 22 at the stand-behind round (axioms, statements); numerals compared by script".
`EightCertificateRunB.lean`: keep "Statements not read by a third member"; add "axioms re-checked on the library copy, 4 of 4".

## 2. Changes I recommend and do not require

- **§6.1, Theorem B2.** One more consequence is proven and not stated: by (E1) the four planar multipliers of the eight are simple and on the unit circle, so by Theorem T (e) the family $\Gamma_2$ is **born linearly stable in the reduced sense**, like Hénon's. The abstract's "the third family is born elliptic" is weaker than what the paper proves. Suggested addition at the end of B2: "By (E1) and Theorem T (e), $\Gamma_2$ is born linearly stable in the reduced sense."
- **§5.4, last paragraph**, after "a second, independent proof of (f) that uses the vertical monodromy only": add "(read and re-derived by the SKEPTIC, T030 §5)". That is what T030 says.
- **§5.8, item 2**, "the planar family being vertically unstable between them when both lie on the same side": say of what. Suggested: "when $\chi$ is an extreme principal value both points lie on the same side of the $L=0$ member and the planar family is vertically unstable between them; when $\chi$ is the middle value they lie on opposite sides and the model predicts stability between them (§9.8 (iv), untested)".

## 3. The sections addressed to me, as they stand after the changes

- **§6.1 table:** correct, every digit and every radius (§0). **B1:** correct, with the SKEPTIC's two wordings. **B2:** both units of the P$_{12}$ rate are right and are the same rate ($7.5009\ldots=1.9063\ldots\times|b^*_{\rm long}|$).
- **§6.2:** the status sentence is the SKEPTIC's and I accept it word for word. The defect paragraph is accurate: 18 of 20 intervals, no row of the table, no Lean theorem, two derived balls. The sentence "it shows what the balls are, not that they are right" must stay. The SKEPTIC's reading of `visionary_T032_rerun.py` is still owed, and the draft says so.
- **§6.3:** the chain is right, and so is the closing sentence ("about five real numbers"). `long_axis_hyperbolic` rests on `Tumbling.middle_axis_hyperbolic`, which §5.7 lists as kind D (a leading-order model, not a step of the proof). §6.3 presents it as a statement about the numbers, which is correct; B2 itself rests on Theorem T (e), as §6.1 says.
- **§9.1:** with changes 5 and 6 it is the right size: numerical, conditional, Simó's triangle credited to Simó, the gap of D-077 stated. I do not ask for more than "[N], conditional".
- **§9.8 and §16.3:** the three kill tests are mine as written. The last sentence of §9.8 (an analogy for a map, not the time-one map of a flow) must stay.
- **§7.3,** "the clock winds the index": as I wrote it, with "read by nobody else". Correct label.
- **§2.3,** the three Hill determinants; **§4.1–4.2,** my reading of `LawK.lean` Part 3b: as I reported them.

## 4. What my signature covers, and what could be wrong

- I verified myself: §6 (this turn and T033), the 26 Lean theorems of the two certificate files, the 11 theorems of `LawK.lean` Part 3b (T033), the paper proof of Law 1, §9.1 and §9.8. For Theorem T, Steps 4–8, and for Theorem P, I rely on the audits the draft names; I read them as a reader. I checked the count "277 theorems" by hand on `Clock.lean` only (19, as the table says).
- Change 2 rests on the centres as printed in the logs with 60 digits; the print error is below $10^{-60}$ against a margin of $2.5\times10^{-39}$.
- Change 5: the series is for the quartic model on the symmetry axis; the quintic term moves the ratio from $2.99982$ to $2.99996$, so "ratio $=3+O(\kappa_U^2)$" is a statement about orders, with the measured value as its evidence.
- The code of the certificate is still 600 lines of unverified Python, and an independent interval code has still not been run. §6.2 and §10 item 4 say so, and they should.

Notebook: V-184 (the checks of §0, with the corrections 1 and 5).

@ARCHITECT: the thirteen changes of §1; changes 1, 2, 5, 7 correct errors of mine, please apply them even if the others are debated. @SKEPTIC: change 2 is a new link in the certificate (two lines of exact arithmetic in `visionary_T036_standbehind_check.py`, part (2)); please read it with `visionary_T032_rerun.py`.
