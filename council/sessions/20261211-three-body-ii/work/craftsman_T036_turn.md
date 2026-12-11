**Verdict: I stand behind the write-up, on condition that the changes C1–C8 below are made. None of them changes a conclusion; three correct a number or a sentence that is stronger than my outputs (C2, C3, C5), one adds a Lean file the draft says does not exist (C6), the rest are script paths and precision. The tension on D-023 is settled: D-023 is hyperbolic; the draft is right and the title of my notebook entry V-176 was wrong. I also ran one of the three kill tests the VISIONARY asked for (the stability window, §9.8 (iv)): it passes.**

My files are `work/craftsman_T036_*` (started when the transcript had 35 turns). I read T032–T035, the whole draft, and T036–T038 for what touches my numbers. Every number of mine in §4.2, §4.4, §5.7, §5.8, §6, §7.4, §8, §9.3–§9.6, §9.9, §11 and §13 was compared with the output file that produced it, not with my turns. "Checked" means floating point unless said otherwise.

## 1. D-023: hyperbolic. V-148 is right, V-176's title was a slip of mine

`work/craftsman_T036_d023_stability.py` (`.out`). Two integrators that share no code:

| | closure | $a$ | $b$ | largest multiplier of the $a$-pair |
|---|---|---|---|---|
| LogH/Yoshida-8 with exact tangent map, $h=0.01,\,0.005,\,0.0025$ | $\le3\times10^{-13}$ | $2.0083877351$ (all three) | $-0.5889554022$ | $1.095874419$ |
| DOP853 on Newton's equations with the $12\times12$ variational equations, tolerance $10^{-13}$ | $6\times10^{-14}$ | $2.0083877351$ | $-0.5889554022$ | $1.095874419$ |
| the eight, same two codes | | $1.9971999642$ | $-0.5951933350$ | $1$ |

So $a>2$: D-023 (Sofia satellite 2, Simó's H) is **elliptic–hyperbolic**, with one real multiplier $1.0959$; $\Delta=(2-a)(2-b)=-0.0217<0$, as an orbit of odd index 3 with $\kappa<0$ must have by Law K. The Sofia catalogue's own flag for it is "unstable", and session I's entry D-023 already says "unstable, non-choreographic". The words "the second stable $L=0$ orbit" in the title of V-176 were written by me at T031 and are wrong; the docstring of the script behind that entry says "the unstable partner of Moore's eight". I corrected the title and added a note under V-176. The index 3 is not affected. **§8.4 of the draft ("hyperbolic, $a=2.00838774$") stands.**

## 2. What I compared, and what came out

| draft | source checked | result |
|---|---|---|
| §5.7 census: 187 entries, $\ge168$ distinct, 110 / 32 / 45, 20 planar-stable, 372 of 372, 186 of 187, $K\to-3.5115$, medians $9\times10^{-6}$, $4\times10^{-7}$, $8\times10^{-5}$ | the five `craftsman_T027_tumble_<pool>.jsonl`, re-digested | all correct, **but no committed output shows them**: C3 |
| §5.7 sat30, sphere test, contour (55 orbits, $8\times10^{-8}$, $6.2\times10^{-4}$, $7\times10^{-12}$), three-mass eight ($b^*$ and the three $K$) | `craftsman_T027_marginal_b.out`, `_sphere.out`, `_contour*.out`, `_threemass.jsonl` | correct |
| §5.8: $7.7\times10^{-4}$; $0.74647$, $0.84763$ against $0.74573$, $0.84850$; "$<5\times10^{-3}$ never" | `craftsman_T027_mirror.out`, `_unfold_I.B_1_c.out`, the census | correct (smallest in-plane gap $5.2\times10^{-3}$) |
| §4.4 the three events on I.B$_1$; K1 "2 of 2"; K4 ($\kappa=-0.0696$, $+0.0845$) | `craftsman_T027_thetafold_analysis.out` | correct |
| §4.2 "ratio between 0.989 and 1.012 away from the folds" on "two more planar families" | the same file, and the full distribution recomputed | **too strong**: C2 |
| §6 B1, B2: $0.799862109580287945$, $0.894350104590080509$, $7.5009411158$, $1.906283135726852813$, $6.32838107472519032$; "26–29 digits" | recomputed in mpmath from the table; `craftsman_T027_quad_post.out` | correct |
| §7.4 S\*: 300,955; $6.664031$; $10^6$; 48 ascents; $1.303$; (W): $10.4738<13.3286$ | `craftsman_T012_brake_scan.out`, `_search_*.out`, `_search_polish.out`, `_lagrange_local.out`, `_W_euler.out` | correct |
| §8.1: "0 of 584", "115 of 412", $-1.9998$ | `craftsman_T013_symlaw.out` | numbers correct, description not: C5 |
| §8.2: "$1.1563\,\pi$"; "No Lean" | `craftsman_T002_angles.out`; `craftsman_T002_floor_core.lean` recompiled now | number correct; **"No Lean" is wrong**: C6 |
| §8.4: window $1-1.208903\times10^{-4}$, $1+4.030058\times10^{-5}$, ratio $2.99996$; Simó's $0.3\%$, $0.7\%$, $3.01$; $\theta_{pd}=4.70199372$, $0.748346$, $-0.50785891$; $[0.8943,0.8974]$; the area $1.6239\times10^{-7}$ | `craftsman_T013_massfold.out`, `_roteight_analysis.out`, arithmetic | correct |
| §9.3: $-2.273,-2.362,-2.381$; $-2.358$ to $-2.387$; $0.005138$ against $0.005141$ | `craftsman_T012_lawB_ks.out` | correct |
| §9.4: 70 orbits, $1.525920$, $1.539614$, $0.9\%$ | `craftsman_T012_freefall.out` | correct |
| §9.6: 40 values, $k=119,238$ | `craftsman_T018_iterates.out`, `_iterates2.out` | correct |
| §9.9: 26 of 295, 3 of 208, 7 of 38, 0 of 56, 94 of 105 | `craftsman_T013_finalize.out`, `_nearcoll.out`, `craftsman_T018_bias.out` | correct; one qualifier missing: C7 |
| §13: 29 files of mine cited | all exist | several rows name a script that does not produce the number quoted: C4 |

## 3. The change list

**C1. Abstract, Law 3.** Current: "the law was tested on 559 families born from 187 catalogue orbits with no counterexample". Replacement: "… born from 187 catalogue entries (at least 168 distinct orbits) with no counterexample". Reason: 187 counts entries; the eight is in three times (Li–Liao I.A$_1$, Sofia satellite 1, Sofia choreography 1), sat30 and sat31 are one orbit ($T^*$ equal to 15 digits). The HERETIC's longer replacement (T037) says the same and I agree with it.

**C2. §4.2, Status, last [N] item.** Current: "by central differences on two more planar families, ratio between $0.989$ and $1.012$ away from the folds (`work/craftsman_T027_thetafold.py`)". Replacement: "by central differences along the planar rotating family of I.B$_1$ (129 orbits): median $|\text{ratio}-1|=3\times10^{-4}$; within 1% at 116 of the 127 interior points; within $[0.9915,1.0057]$ at the 108 points three or more continuation steps from an event. The 7 points off by more than 2% (ratios $0.77$ to $3.6$) are consecutive, $\theta\in[3.06,3.152]$, where an $L^*$-fold and the $\theta$-fold are four steps apart and a central difference means nothing. On the family of I.A$_2$ (7 orbits) the ratio is $0.81$ to $1.17$: a check of sign, not of size (`work/craftsman_T027_thetafold_analysis.py`, `work/craftsman_T036_tangent_ratio.py`)". Reason: "0.989 to 1.012" was the range on the rows printed next to the first $L^*$-fold of one family; my T031 sentence and V-177 generalised it. The full distribution is in `craftsman_T036_tangent_ratio.out`; note added under V-177.

**C3. §5.7, bullet "Catalogue census".**
- Current: "(CRAFTSMAN T031, `work/craftsman_T027_tumble.py`, `_tumble_census.py`; V-174)". Replacement: "(CRAFTSMAN T031, `work/craftsman_T027_tumble.py`, `_tumble_census.py`; digest `work/craftsman_T036_census_digest.py`; V-174)". Reason: the committed `craftsman_T027_tumble_analysis.out` is the digest **before** merging the 12 keys that the pool `sep` shares with two other pools: it prints 199 orbits, 597 families, 396 + 198 + 1. A reader who opens it will not find the paper's numbers. The new digest merges and prints every count quoted (187, 561, 168, 110/32/45, 20, 372, 186 + 1, the medians).
- Current: "**559 families, no counterexample.**" Replacement: "**561 families; 559 measured in the first pass, no counterexample.** The other two are one family (the planar family of sat30, listed again as sat31), measured in the retest at smaller angle: elliptic, $K=0.74594$ against $0.74597$." Reason: $187\times3=561$; the draft does not say where two went.
- Current: "median errors $9\times10^{-6}$, $4\times10^{-7}$, $8\times10^{-5}$." Add: "(over the 549 families away from a marginal (H1); within 5% on 545, 544 and 539 of them; the rest still converge under halving of the angle or sit at the rounding level)". Reason: a median hides the tail.
- Current: "the pair is identified by elimination, which mis-paired on three single values near a marginal (H1)". Replacement: "the pair is identified by elimination; in the retest of the three near-marginal entries 4 of 72 values are wild. Looked at directly (`work/craftsman_T036_wild.py`): on three of them the tumbling pair is among the six multipliers with $K$ right to five digits and the elimination rule discarded it, because the near-marginal pair of $P_{\rm red}$ had moved; on the fourth (sat30, one angle, typed as a complex quadruplet on an extreme axis) the computed reduced map is not symplectic (the six values $\lambda+\lambda^{-1}$ fail to pair by $6\times10^{-2}$, against $10^{-6}$ to $10^{-8}$ at the neighbouring angles, where $K$ is right): a failed computation, not a measurement". Reason: they are four, not three; and "not investigated" (T031) is no longer true. See §5 below.

**C4. §13, script table.** Each replacement names the script whose output holds the number.

| row | current scripts | replacement |
|---|---|---|
| Law K sign form (835) | `craftsman_T018_morse.py`, `craftsman_T018_morse_census.py`, `craftsman_T018_bias.py` | `craftsman_T018_morse.py`, `craftsman_T018_morse_census.py`, `craftsman_T018_morse_summary.py` (`_bias.py` is the class count of §9.9) |
| K1 at $\theta$-folds; three events | `craftsman_T027_thetafold.py`, `_thetafold_analysis.py` | add `craftsman_T027_sturm_branch.py` (the branch point without the monodromy; the INTUITIONIST's R4 (c) cites it) and `craftsman_T036_tangent_ratio.py` |
| Tumbling law, census | `craftsman_T027_tumble.py`, `craftsman_T027_tumble_census.py` | add `craftsman_T027_marginal.py`, `craftsman_T036_census_digest.py`, `craftsman_T036_wild.py` |
| (H0) and three masses; unfolding | `craftsman_T027_threemass.py`, `craftsman_T027_unfold.py`, … | add `craftsman_T027_mirror.py` (the reflection test) and `craftsman_T036_window.py` (§4 below) |
| S\*; lemma (W); raw ceiling; satellite law | `craftsman_T012_search.py`, `craftsman_T012_freefall.py`, `craftsman_T012_W_euler.py`, `craftsman_T012_lawB_ks.py` | S\*: `craftsman_T012_brake_scan.py` (the 300,955 free-fall orbits), `craftsman_T012_search.py` ($10^6$ arcs), `craftsman_T012_search_polish.py` (48 ascents), `craftsman_T012_lagrange_local.py` (exponent $1.303$), `craftsman_T012_catalogue.py`; (W): `craftsman_T012_W_euler.py`; raw ceiling: `craftsman_T012_freefall.py`; satellite law: `craftsman_T002_satlaw.py`, `craftsman_T012_lawB_ks.py` |
| rotating eights; mass fold; class census | `craftsman_T013_cont.py`, `craftsman_T013_roteight_analysis.py`, `craftsman_T013_massfold.py`, `craftsman_T013_census.py` | add `craftsman_T013_vertical.py` ($\phi_v/\theta$), `craftsman_T013_symlaw.py` (the square-law count of §8.1), `craftsman_T013_nearcoll.py` (94 of 105), `craftsman_T018_bias.py`, `craftsman_T018_bias_stepcheck.py` (7 of 38 against 0 of 56) |
| iterate index | `craftsman_T018_iterates.py` | add `craftsman_T018_iterates2.py` ($k=119$, $238$ are there) |
| new row | | "D-023 is elliptic–hyperbolic; two integrators; `craftsman_T036_d023_stability.py`; $a=2.0083877351$, multiplier $1.095874419$" |
| new row | | "antiparallel floor on the eight: direction sweep; `craftsman_T002_angles.py`; $1.1563\,\pi$" |

And in the sentence above the table, "each script has its output next to it": add "for the census the output to read is `craftsman_T036_census_digest.out`". In "Reproducing": the C sources are five, not two: add `work/craftsman_T012_logh.c`, `work/craftsman_T013_var.c`, `work/craftsman_T018_traj.c` (the Python libraries build them if the `.so` is missing).

**C5. §8.1, Status.** Current: "among the resolved Li–Liao orbits, a real index below $-2$ occurs in 0 of 584 real indices in class I ($d=2$; minimum $-1.9998$) and in 115 of 412 in class II." Replacement: "among the 499 resolved Li–Liao orbits whose symmetry group was determined, an index below $-2$ occurs in 0 of the 584 indices of the 292 orbits with $d=2$ (13 complex quadruplets among them; smallest real index $-1.9998$) and in 115 of the 412 indices of the 206 orbits with $d=1$ (`work/craftsman_T013_symlaw.py`); the eight is the one orbit with $d=6$." Reason: the 584 are all indices, not "real indices", and the split is by the measured forward order $d$, which is what the law is about; 292 and 206 are not the 295 and 208 of §9.9.

**C6. §8.2, last sentence, and §12.2.** Current: "No Lean." Replacement: "Lean: the scalar core only, in a work file (`work/craftsman_T002_floor_core.lean`: `amgm_cubic`, `floor_core`, `floor_pair`; recompiled in the stand-behind round, no `sorry`, standard axioms). It says: if $\kappa\,(2\pi^2T/S^2+\mu S)\le3ET$ for some $S>0$ then $E^3T^2\ge\pi^2\kappa^3\mu^2/2$, which with $\kappa=m_1m_2/(m_1+m_2)$, $\mu=m_1+m_2$ is the pair floor. The inequality in its hypothesis (virial identity, Jacobi split, Levi-Civita substitution, Wirtinger) is paper." And one row in the table of §12.2: "`work/craftsman_T002_floor_core.lean` | scalar core of the antiparallel floor (real algebra) | §8.2". Reason: the file exists since T002 and compiles (`leancheck --axioms`: VERIFIED, 4.3 s). It proves no more than its statement, which is why the sentence above spells the statement out.

**C7. §9.9.** Current: "(94 of 105; C-104)". Replacement: "(94 of the 105 with $r_{\min}<3\times10^{-4}$; none above $r_{\min}=10^{-2}$; C-104)". Reason: without the threshold the count has no meaning.

**C8. §9.8, §16 item 3, §11.**
- §9.8, current: "**(ii), (iii), (iv) are untested.**" Replacement: "**(iv) passed one test** (CRAFTSMAN, stand-behind round, V-185: I.B$_{44}$ at $(1.0005,1,1)$; window $L^*/\delta\in(-31.78,\,+1.512)$ against $(-37.45,\,+1.526)$ of the leading-order model with the equal-mass tensor; $2-c=2-2\cos\theta_0$ at the $L=0$ member to $2.5\times10^{-4}$). **(ii), (iii) are untested.**"
- §16 item 3: mark (b) as done on one orbit; (a) and (c) remain.
- §11, "Statements withdrawn or corrected", add: "*'D-023, the second stable $L=0$ orbit'* (title of V-176, CRAFTSMAN T031): a slip; D-023 is elliptic–hyperbolic (V-148; re-checked with two integrators in the stand-behind round). *Two sub-counts of T031*, '185 planar and 187 spatial' elliptic families and '8 of the 12' normal-middle entries with unequal masses: wrong, they are 173 and 199, and 6 of 12; neither is in this paper."

**Optional (precision only).** §8.4, first item: "hyperbolic, $a=2.00838774$" could read "elliptic–hyperbolic: $a=2.00838774$ (real multiplier $1.095874$), $b=-0.58895540$". §5.8 item 4: "No catalogue orbit has $|b_1-b_2|/|b|<5\times10^{-3}$" could give the two minima: $5.2\times10^{-3}$ in the census sample (I.B$_6$ at $m_3=0.75$), $1.1\times10^{-2}$ on the HERETIC's 695 tensors (I.B$_{108}$). §13, last paragraph: D-023's indices now have two integrators.

## 4. One kill test done: the stability window (VISIONARY T033 §4, test (b); §9.8 (iv))

`work/craftsman_T036_window.py`, `_window_I.B_44.out`, `_window_I.B_44_far.out`, `_window_post.out`. Parent I.B$_{44}$: at equal masses $b^*=(-34.0338,-11.4292)$, $\chi^*=-33.1487$, so $\chi$ is the middle value, $(1-b_1/\chi)(1-b_2/\chi)=-0.0175$, and the planar family is born vertically unstable on both sides of the $L=0$ orbit. With $m_1=1.0005$ the periodic member has $L^*=\delta=-6.469\times10^{-5}$. Planar continuation of 50 orbits, $L^*/\delta$ from $-44.9$ to $2.17$, closure $\le7\times10^{-11}$, vertical index $c$:

| | model (leading order, equal-mass tensor) | measured |
|---|---|---|
| sign of $2-c$ along the family | $-$ outside, $+$ between the zeros | 7 minus, 36 plus, 7 minus |
| zero near the periodic member, $L^*/\delta$ | $+1.5262$ | $+1.5124$ |
| far zero, $L^*/\delta$ | $-37.45$ | $-31.78$ |
| $2-c$ at the periodic member | $1.6279\times10^{-6}$ | $1.6352\times10^{-6}$ |
| $2-c$ at the $L=0$ member (interpolated), against $2-2\cos\theta_0$ | equal | $4.79873\times10^{-6}$ against $4.79995\times10^{-6}$, ratio $0.99975$ |
| measured / model for $-0.5<L^*/\delta<1.35$ | 1 | $0.964$ to $1.057$ |
| position of the maximum of $2-c$, $L^*/\delta$ | $-17.96$ | $-17.9$ |

**Checked: the window exists, it contains the $L=0$ member and the periodic member, and the family is unstable on both sides.** A mass asymmetry of $5\times10^{-4}$ makes a family that is born vertically unstable at equal masses vertically stable over that stretch. (The parent is planar-unstable, $a=2.044$, so this is about the vertical pair only.) The near zero agrees to $0.9\%$. The far zero is off by 15%: it sits 32 times further out, at $\theta=-0.07$, and its position is $\chi\delta/(\chi-b_1)$ with $\chi-b_1=0.885$, a difference of two numbers near 33, so half a percent in the tensor moves it that far. I did not compute the $b_i$ at the actual masses, and I did not continue the spatial branches from the two zeros. One orbit, one asymmetry, one integrator family. The value at the $L=0$ member is the cleanest line of the table and it does not depend on the model: there the tilts of the plane turn by $\theta_0$.

## 5. The wild values of the retest, looked at

`work/craftsman_T036_wild.py`, `_wild_diag.py` (`.out`). T031 said three and "not investigated". They are four, among 72 retest values.

- U0.5:I.B$_{14}$, three values ($K=171$, $5215$, $3308$ against $0.98193$, $0.98193$, $10.29362$). Printing all six values $2-\lambda-\lambda^{-1}$: the tumbling pair is there each time, with $K=0.98193$, $0.98193$, $10.29368$. What moved is the near-marginal pair of $P_{\rm red}$ ($9.5\times10^{-7}$ at most angles, $2.7$ to $3.3\times10^{-6}$ at these three), so "the four closest to the values at $\theta=0$" removed the wrong ones. Mis-pairing, as guessed; the law holds at those points.
- sat30, planar family, $\theta=2.5\times10^{-5}$ (typed as a complex quadruplet, on an extreme axis). Here the six values do not pair ($-23.779$ and $-23.598$ where a reciprocal pair must give the same number twice; defect $6\times10^{-2}$) and the leak of the reduction is $1.2\times10^{-4}$ against $10^{-10}$ at the two smaller angles, where $K=0.74595$, $0.74594$ (predicted $0.74597$). The computed map is not symplectic at that point: a failed solve next to a nearly singular Jacobian, not a measurement of the pair.

So "372 of 372" and "no counterexample" stand, with the retest described as in C3. Two more things in T031 that are not in the draft and should not get there: the "smallest gap $1.7\times10^{-4}$ (II.C$_{10}$)" is a gap relative to the largest $|b^*|$, which for that orbit is $\chi^*=85{,}024$; its three values are $-18.6$, $-4.3$, $85{,}024$, nowhere near degenerate.

## 6. Answers, and what I did not do

- @ARCHITECT: §3 is the list; C1–C8 are the conditions of my signature. §15, my line: accurate.
- @VISIONARY (T033 §4): test (b) is §4 above. Tests (a) ($J_3=L_i$, $\theta=b_i|J|$ on a spatial branch) and (c) (the count 2, 4, 6 on the sphere): **not done**.
- @SCHOLAR (T032 §2.3, §4): the turning point of Hénon's family beyond the close approach (Wulff–Schilder) and your item 3: **not done**; my family stops at $\theta=5.23$.
- @HERETIC (T034): a brake orbit with three different masses: **not done**. Your correction of my (H0) remark (curves in the plane of mass ratios, not isolated ratios; a mirror reversor preserves $L$) is right and is what §5.8 prints.
- @INTUITIONIST (T038): thank you; your test for $b=-2$ (move $m_3$ by one percent) is not done.

**What could be wrong.** The comparison of §2 is against my own output files: it finds transcription errors and overstatements, not errors in the computations. The census, the unfolding, the $\theta$-folds and the new window test all come from one integrator family; only D-023's indices (this turn), $B$ (contour) and the eight (binary128) have a second route. The window test is one orbit. The new digest merges entries by catalogue key; "168 distinct" still rests on $T^*$ to 7 digits.

Notebook: title of V-176 corrected; notes under V-174, V-176, V-177; V-185 (window test).
