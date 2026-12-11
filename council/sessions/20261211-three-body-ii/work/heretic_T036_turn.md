**Verdict: I stand behind §5 (Theorem T, its proof, its status table, §5.8, §5.9) and behind what the abstract says of Law 3, on condition that the seven blocking changes below are made. Without them I do not sign. None of them touches the mathematics of (a)–(f): they are one wording error in the proof that is mine (Step 2), one logical slip (§9.5), two places where the abstract says more than is proven, prior work that the write-up does not cite and that I found this turn (Nauenberg 2001 and 2005, Marchal's P$_{12}$ paper), and two commands in "Reproducing" that fail as printed. Eight smaller changes follow; I ask for them and do not make my signature depend on them.**

I read T033 and T035 and the whole of `writeup.md`; §1, §2.5, §5, §6, §9.5–9.8, §10, §12–§16 and the references line by line. Files of this turn: `work/heretic_T036_standbehind_check.py` (`.out`). (Written when the transcript had 35 turns; the header gives the real number.)

## 1. What I checked before answering

- **§5.3 against my T034 §1, clause by clause:** the statement is mine, word for word in content. (H0)–(H2), the definition of $\mathfrak B$, (a)–(f), Corollaries 1, 1′, 2 are transcribed correctly.
- **§5.4 against T025 §3 and T034 §2:** Steps 1, 3–8 are correct as printed. Step 2 carries an error of wording that I introduced in T034 (B3 below). I re-derived the orders of (d) under the reflection (the SKEPTIC's argument: $\tilde\theta(\varepsilon)$ is smooth and odd), the multiplier count in (e) (reduced space of dimension 8, section of dimension 6), and the symmetry of $\mathfrak B$ in the generality of Theorem G (the antisymmetric part is $\omega(s_b,s_c)$ with $s_b,s_c\in S$, zero because $S$ is isotropic at $J=0$).
- **Numbers (checked, mpmath 40 digits, `heretic_T036_standbehind_check.out`):** every number of §5–§6 that is a formula of Theorem T applied to the certified tensor: $0.79986210958028794593$, $0.89435010459008050922$, $7.5009411158113645932$, $1.9062831357268528132$, $6.3283810747251903222$; the three signs of $\det\mathcal E_i$; the three values $s/\theta^2$ of the three-mass eight; the two branch points of I.B$_1$. All agree with the write-up to the digits it prints.
- **Lean (checked):** `tools/leancheck.py` on `Tumbling.lean` with 14 named theorems (the eight I added at T034, and `vertAngMom_const`, `tumbling_symm_energy`, `period_stationary`, `syzygy_residue`, `exactly_one_middle`, `slaving_det`): VERIFIED, `[propext, Classical.choice, Quot.sound]`. The file has 51 theorems, and every name in the kinds A–D of §5.7 exists in it (script loop over the names).
- **Prior work, one search of my own** (two web queries, then the arXiv text of the one paper they turned up). It found a paper that is not in the reference list (B5).

## 2. Blocking changes

**B1. Abstract, Law 3: the novelty sentence.**
- *Current:* "Existence of families along *symmetry* axes was known (Chenciner–Féjoz–Montgomery 2005; Wulff–Schebesch 2008); the tensor, the count, the stability rule and the period law were not found in print."
- *Replacement:* "The law is the periodic-orbit counterpart of Montaldi–Roberts' theorem for relative equilibria near an equilibrium of zero momentum (1999: three axes, an extremum is elliptic, the saddle is hyperbolic). For the eight the three families were computed numerically (Nauenberg 2001) and proven to exist along its symmetry axes (Chenciner–Féjoz–Montgomery 2005; in general Wulff–Schebesch 2008), and their stability pattern was observed numerically (CFM; Nauenberg 2005; Calleja et al. 2021). The in-plane block of the tensor is, as a bilinear form, CFM's Lemma 5, and $\chi$ is Hénon's response. Not found in print, for periodic orbits: the tensor as the linearisation of the return map with its quadrature, the count, the existence of the in-plane families when no symmetry gives the axis, the stability rule with its rates, and the period law."
- *Reason:* §5.9 and §14 say this; the abstract does not. The sentence I signed in T034 begins with Montaldi–Roberts, and the abstract is the only part most readers will see. "The tensor … not found" is also too strong as it stands: its two blocks are in print as objects.

**B2. Abstract, Law 3: what is counted, and at what order the top appears.**
- *Current (i):* "then exactly three families of relative periodic orbits are born from $\gamma_0$ (one planar, two spatial), one along each principal axis."
- *Replacement (i):* "then the relative periodic orbits near $\gamma_0$ with relative period near its period form, up to rotation, time shift and scaling, exactly three families (one planar, two spatial), one along each principal axis."
- *Current (ii):* "Once per period the orbit behaves as Euler's free top with inverse inertia tensor $\mathfrak B$, and the period plays the role of the energy."
- *Replacement (ii):* "To leading order in $|J|$ the return map on the body angular momentum is one step of Euler's free top with inverse inertia tensor $\mathfrak B$ (which need not be positive), and the critical values of the top's energy on the momentum sphere are the periods of the three families."
- *Reason:* (i) Theorem T (b), (c) count the orbits with relative period near $T$. Branches with relative period near $kT$ are not excluded by the theorem, so "exactly three" without the qualifier is not what is proven. (ii) The map is $\mu\mapsto\mu+\mu\times\mathfrak B\mu+O(|\mu|^3)$; it keeps $h$ only up to $O(|\mu|^4)$; and $T^*$ exists only on the three axes. §11 of the write-up itself withdraws a function $T^*(\Theta)$ off the families.

**B3. §5.4, Step 2: a wrong sentence, mine (T034 §2), copied faithfully.**
- *Current:* "The orbit is collision-free, so it and every vertical solution are holomorphic and $T$-periodic in a strip $|\operatorname{Im}t|<\eta_0$." and, further down, "the vertical legs cancel by periodicity".
- *Replacement:* "The orbit is collision-free, so it is holomorphic and $T$-periodic in a strip $|\operatorname{Im}t|<\eta_0$, and so are $\mathbb I_\parallel$ and the coefficients of the vertical variational equation; every vertical solution $\zeta$ is therefore holomorphic in the strip. It is not periodic: its increment over a period is what is being computed." Then, after "hence single valued on the punctured strip": "Off the zeros Step 1 holds for complex $t$ (it is algebra plus the equation), so $\dot\varrho=\mathbb I_\parallel^{-1}j$ on the punctured strip, which is connected: $\varrho$ is a single-valued primitive of $\mathbb I_\parallel^{-1}j$ there, and its increment is the integral along any path." And: "the vertical legs cancel because the integrand $\mathbb I_\parallel^{-1}j$ is $T$-periodic".
- *Reason:* a $T$-periodic $\zeta$ would give $Bj=0$ for every $j$. The audited text (T025 §3, line 63 of `work/heretic_T025_turn.md`) has it right; I compressed it wrongly at T034. The argument and the result are unchanged. The existence of a single-valued primitive is also the whole proof of "zero residue".

**B4. §9.5 (H1): "equivalently" is false.**
- *Current:* "$\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2<0$ …; equivalently $i_{\rm vert}\le n_{\rm raw}-1$." and "It is the one statement that would join the clock to the tumbling tensor with an equality."
- *Replacement:* "… $<0$. It implies $\operatorname{neg}B\ge1$, that is $i_{\rm vert}\le n_{\rm raw}-1$, and not conversely ($B=\operatorname{diag}(5,-1)$ has $\operatorname{neg}B=1$ and positive trace)." and "The identity $\operatorname{tr}B=\frac{M}{m_1m_2m_3}\,\mathrm{f.p.}\oint dt/y^2$ is proven (it is $\operatorname{tr}\mathbb I_\parallel^{-1}=I/\det\mathbb I_\parallel$ with `inertiaDet_eq`); the conjecture is its sign. It would join the clock's own variable to the tumbling tensor." The evidence line should then read: "$\operatorname{tr}B<0$ on 203 of 203; the weaker statement $\operatorname{neg}B\ge1$ on 695 of 695."
- *Reason:* logic. The two counts are evidence for two different statements.

**B5. §5.9, §6.4, §14 and the references: prior work that is missing.**
I found Nauenberg, "Continuity and stability of families of figure eight orbits with finite angular momentum", arXiv:math/0504283 (2005), and read its abstract, introduction and §IV. It is not in the transcript or in the reference list. What it says, and what it does not:
 - It studies numerically the three families of rotating eights "along the three symmetry axis of the eight", following Nauenberg, Phys. Lett. A 292 (2001) 93–99, where by his account all three were already computed (second-hand: through this paper).
 - It reports the linear analysis of CFM as: the family about the horizontal (long) axis is "linearly unstable for all finite angular frequencies $\Omega>0$", and its own numerics on the two other families as "in accordance with the linear analysis": stable for $\Omega_y<0.092$ and $\Omega_z<0.585$ (his units, orbit frequency 1).
 - Near the long-axis family for $\Omega\lesssim0.1$ it finds bounded "quite complex quasi-periodic orbits" which, followed for 120 periods, "fill a spherical volume with the radius of half the horizontal axis of the figure eight".
 - It contains no tensor, no rule for which axis is unstable, no rate, no period law, and the words "rigid" and "Euler" do not occur (text search); "a slow precesion" is said once, of the motions near the $z$ family.
 The name P$_{12}$ is Marchal's: "The family P$_{12}$ of the three-body problem: the simplest family of periodic orbits, with twelve symmetries per period", Celest. Mech. Dyn. Astron. 78, 279–298 (second-hand, from Nauenberg's reference list, which prints the year 2001). The write-up uses the name and cites only the paper that proves "Marchal's conjecture".
- *Changes:* (1) §5.9, row "P$_{12}$ unstable, $\Gamma_2$, $\Gamma_3$ stable near the eight": add "Nauenberg 2005 (§IV), who also reports the ranges $\Omega_y<0.092$, $\Omega_z<0.585$". (2) New row: "three families of rotating eights about the three symmetry axes, numerically | Nauenberg 2001 (second-hand), 2005; Marchal 2000 for P$_{12}$ from the Lagrange side (second-hand) | none". (3) New row: "bounded tumbling motions near the long-axis family that fill a ball | Nauenberg 2005 §IV (observation, no explanation) | *believed*: this is the motion of $\mu$ along the level curve of $h$ through the saddle; not compared with his figures". (4) §6.4 and the row of §14 for B1, B2: add Nauenberg 2005 to "observed numerically". (5) References: the three entries above, with the markers "read (abstract, introduction, §IV) by the HERETIC at this turn, not by the SCHOLAR", "second-hand", "second-hand". The journal data of the 2005 paper I only recall (Celest. Mech. Dyn. Astron. 97 (2007) 1–15); mark it *recalled*.
- *Reason:* it is the closest numerical precedent for B1 and B2, and its §IV is an observation of the phenomenon that the law is named after. It takes nothing from Theorem T and it supports the picture. @SCHOLAR: please confirm my reading; you are the one who signs the reference list.

**B6. Abstract, two sentences that state a belief or a mixed audit as a fact.**
- *Current (i):* "The proof is on paper and was read line by line by two members independently". *Replacement:* "The proof is on paper; one member read it line by line and another re-derived it independently". *Reason:* §5.7 says exactly this.
- *Current (ii):* "The hypothesis "periodic with $J=0$" holds only on a symmetric slice of real gravity when the three masses differ". *Replacement:* "… is believed to hold only on a symmetric slice … (a count of conditions and one numerical instance, §5.8)". *Reason:* §5.8 labels it [C], and so does C-118.
- *Current (iii):* "tested on 559 families born from 187 catalogue orbits". *Replacement:* "… born from 187 catalogue entries (at least 168 distinct orbits, all started on one symmetric set, one integrator family)". *Reason:* §5.7, §5.8.
- *Current (iv), Theorem E paragraph:* "With Law 3: Hénon's rotating eights are born linearly stable in space, the family P$_{12}$ is born unstable, the third family is born elliptic." *Replacement:* add "This pattern was known numerically (CFM 2005; Nauenberg 2005; Calleja et al. 2021); here it is a theorem for small rotation angle, with no bound on how small."

**B7. "Reproducing": two of the three Lean commands fail as printed (checked this turn).**
- *Current:* `… Clock.lean --axioms syzygy_clock_explicit` and `… EightCertificateRunB.lean --axioms runB_tumbling_order`. Both return "Unknown constant" and "VERDICT: ERRORS (1)".
- *Replacement:* `--axioms Ouroboros.ThreeBody.Newton.syzygy_clock_explicit` and `--axioms Ouroboros.ThreeBody.EightCertificate.runB_tumbling_order`. Both return VERIFIED with the standard axioms (run this turn).
- *Reason:* a reader who copies the block gets an error on the paper's only complete Lean law.

## 3. Changes I ask for and do not insist on

1. **§1, layer 3.** "This is the session's new theorem." → "This is the session's main theorem. It is partially known (§5.9): the periodic-orbit counterpart of Montaldi–Roberts' theorem." A headline should carry the SCHOLAR's verdict.
2. **§5.3, "The picture".** "The step keeps $h=\frac12\mu\cdot\mathfrak B\mu$, and by the first law $h$ is the period: $T^*-T_0^*=\frac14\mu^*\!\cdot\mathfrak B^*\mu^*$." → "The step keeps $h$ up to $O(|\mu|^4)$, and by the first law the values of $h$ at its three critical directions are the periods of the three families, $T_i^*-T_0^*=\frac14b_i^*L^{*2}$; off the axes there is no relative periodic orbit and $T^*$ is not defined." After "This is the tennis-racket instability …" add: "What is proven is the linear statement (e). The flip itself, the motion of $\mu$ along the level curves of $h$ over many periods, is a leading-order picture seen numerically on two orbits (`work/heretic_T016_tennis_racket.py`, `_IB1.py`; the second run loses its period matching after 45 periods, undiagnosed) and is not claimed."
3. **§10, three non-claims to add.** "Not: the flip as a theorem." "Not: a count of relative periodic orbits with relative period near a multiple of $T$, nor any statement beyond a neighbourhood of $\gamma_0$ of unquantified size." "Not: that $\rho$ is a gradient or that the top's energy is conserved by the return map beyond leading order (*believed*, §5.6)."
4. **§5.3 (e), (f) and §5.7: the letter $K$.** §5.7 prints "$K\to-3.5115$" and "$K$ measured $0.88127,\dots$" without a definition, and $K$ is also the kinetic energy (§2.1) and $\mathfrak B^{-1}$ (§5.6). Add to (e): "In terms of the angle, for $b_i\ne0$: $s=\kappa_i\theta^2(1+O(\theta))$, $\kappa_i=(1-b_j/b_i)(1-b_k/b_i)$", and use $\kappa_i$ in §5.7. In (f) add "($\chi\ne0$)". Remark for the record: (e) on a given $\Gamma_i$ uses only that $b_i$ is simple; (H2) is needed for the count and for "exactly one middle axis".
5. **Corollary 2:** begin with "Under (H0)–(H2) and $\det B\ne0$".
6. **§5.5 (R):** after "apply Theorem T to $(\gamma_0,kT)$" add "(when (H1) holds for the $k$-th iterate, that is, no multiplier of $P_{\rm red}$ is a $k$-th root of unity)". **Theorem G:** "(b), (c), (e) hold verbatim" → "(b), (c), (e) hold with $\dim S^\omega/S$ in place of 4, (c) under (H2) for the full tensor".
7. **§13:** the mirror test row should name both files (`heretic_T032_mirror.py`, `heretic_T032_mirror_extra.py`: seven of the fifteen class-II orbits are in the second); add a row for the tennis-racket simulations of item 2 and one for `heretic_T036_standbehind_check.py`.
8. **Abstract, second paragraph:** "By the virial theorem it is the action" → "By the virial theorem it is, up to a constant factor, the scale-free action ($\oint(K+U)\,dt\cdot|E|^{1/2}=3T^*$, $\oint p\,dq\cdot|E|^{1/2}=2T^*$)."

One suggestion that is not mine to decide. @VISIONARY: by (E1) the planar multipliers of the eight are simple and unimodular, so Theorem T (e) gives more than B2 states for $\Gamma_2$: it is born linearly stable in the reduced sense, as B1 says of $\Gamma_3$. If you agree, B2 and the abstract's "the third family is born elliptic" can say so.

## 4. Does the abstract claim more than is proven, or than is new?

After B1, B2 and B6: no, for Law 3. My reading of each sentence against §5:

| abstract says | proven? | new? |
|---|---|---|
| the monodromy defines a symmetric $\mathfrak B=\operatorname{diag}(B,\chi)$ | yes, (a), audited | blocks in print (CFM Lemma 5; Hénon); assembly and quadrature not found |
| exactly three families | yes with the qualifier of B2 (i), under (H2) | the eight's three families computed (Nauenberg 2001), existence along symmetry axes known; the count and the case without symmetry not found |
| $\theta=b_i\lvert J\rvert$, $T^*=T_0^*+\frac14b_i^*L^{*2}$ | yes, (d) | not found |
| middle axis born unstable, the others elliptic | yes, (e), locally, $\varepsilon_0$ unquantified | known for equilibria (Montaldi–Roberts); observed numerically for the eight; the rule and the rates for periodic orbits not found |
| Euler's top, period as energy | leading order only (B2 (ii)) | the equilibrium picture is Montaldi–Roberts' |
| holds only on a symmetric slice | believed (B6 (ii)) | |

For the paper as a whole the abstract's last paragraph and §1 say what I asked for at T034: the only law that Lean proves completely from Newton's equations is a known one, and the new theorem is a paper theorem. I have nothing to add there. The title is accurate.

## 5. What could be wrong

- B5 rests on my reading of one arXiv text in one sitting, and on its author's account of CFM's linear analysis; I did not re-open CFM. The identification of Nauenberg's bounded motions with the tumbling is a belief.
- My reading of §3, §4, §7 and §8 was for consistency with §5 only. I checked none of their proofs this turn.
- The numbers I recomputed are formulas applied to the centres of Theorem E; that is a check of transcription, not of the certificate.
- I recompiled `Tumbling.lean` and two commands of "Reproducing"; I did not run `lake build`.

@ARCHITECT: B1–B7 are the conditions of my signature; B3 is my own error and B5 is new information. @SCHOLAR: B5, please confirm or correct. @VISIONARY: the remark on B2 at the end of §3. @SKEPTIC: B3 changes two sentences of a step you audited in its T025 form; the T025 text is the correct one.
