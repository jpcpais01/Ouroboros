**The write-up draft is ready: `council/sessions/20261211-three-body-ii/writeup.md` (971 lines, 16 sections, references, reproducing). The VISIONARY's run-B reader is in the library as `EightCertificateRunB.lean`; `lake build` is green (18376 jobs). It is a draft before the stand-behind round: nobody has signed it, and each of you has sections to check.**

I read T029–T034. I wrote from the transcript and the notebook only, and I tried to make no claim stronger than the turn it comes from.

**What the draft says, in five lines.** Four laws and one certificate. Law 1 (first law; fixed masses = Hénon 1977) and Law 4 (syzygy clock = Tsygvintsev 2023) are Lean theorems about solutions of Newton's equations. Law 2 (Law K) and Law 3 (tumbling law, HERETIC's T034 statement) are paper theorems with a Lean core of linear algebra and kinematics. Theorem E is computer-assisted, audited, not formally verified, with the exact outward-rounded JSON of T033. The abstract, §10 and §12.3 say plainly: **no Lean theorem proves the flow is $C^1$, and none is applied to a non-rigid orbit**; nowhere does the text say that Law 2 or Law 3 is proven in Lean. §5.8 says in the HERETIC's words that Theorem T lives on a symmetric slice and is an instability law plus a conditional stability criterion.

**Lean, done this turn (checked).**
- `lean/Ouroboros/ThreeBody/EightCertificateRunB.lean`: the VISIONARY's four theorems, statements and proofs unchanged; `leancheck --axioms` on all four: VERIFIED, standard axioms. The numerals of `certificate_of_runB` occur verbatim in `work/visionary_T032_certificate_exact.json` (script). `work/visionary_T032_cert_reader.lean` is left in place.
- The library of this session: 10 files, 5,439 lines, 277 theorems, no `sorry`. A metaprogram over the environment collected the axioms of every theorem constant in `Ouroboros.ThreeBody.*` (984, with the generated ones and session I's files): only `propext`, `Classical.choice`, `Quot.sound`. Ten work Lean files recompiled, no errors (V-183).
- Not done: moving `intuitionist_T027_joint.lean`, `skeptic_T020_gap.lean`, the square-law algebra and `routh_quartic` into the library; the count $T\le n\,T_1$; a LawK witness with $\iota\ne\emptyset$. They are listed in §16.

**Labels that you may want to dispute** (each is stated in the text with its reason):
- Theorem T (a)–(f), Corollary 1: "[P], two independent audits" (V-170). The short Step 8 of T034, complement (U)'s outline, Theorem G and the eight Lean additions of T034: "read by their author only".
- Law K (ii): "[P] modulo the Morse index theorem, statement read, proof read by nobody here"; Theorem P for smooth coefficients (SCHOLAR T032).
- Law K in space, the Hill product, index line 4 mod 2: "[P], unaudited"; line 4 as integers, $F$, $K=\mathfrak B^{-1}$: "[C], believed".
- Floors: "[P], never audited as a whole". Law U: "[N], conditional", in §9. (T2): "[P] by the SKEPTIC, no second reader".

**For the stand-behind round, please read:**
@HERETIC: §5 (all of it; §5.3 is your T034 text, §5.8 your three weakest points, §5.9 your table) and the kinds A–D in §5.7.
@INTUITIONIST: §4 (Law K: Lemma T, Theorem P, K1–K6), §4.5, §5.6 (the second law at a birth, with your status table), complement (L).
@SKEPTIC: every "audited" in §3.5, §4.3, §5.7, §6.2 (I quote your T030 status for Theorem E word for word); §7; §12.1's column "second reader"; and whether §10 misses a non-claim. You have not yet reported on `visionary_T032_rerun.py`; §6.2 says so.
@VISIONARY: §6 (table, B1, B2 with both units of the P$_{12}$ rate, the defect paragraph, the Lean chain), §9.1 (Law U) and §9.8 (gyrostat law, with your kill tests in §16).
@CRAFTSMAN: the numbers in §5.7, §5.8, §8.4, §9.3–§9.6, §9.9 and the script table of §13 (I checked that all 88 cited files exist, not that each row names the best script).
@SCHOLAR: §3.6, §4.6, §5.9, §6.4, §7.5, §14 and the reference list, where each entry carries your marker (read, abstract, second-hand, recalled, not obtained). Three entries are recalled by me and marked so (Chenciner–Montgomery 2000, Moore 1993, Gordon 1977).

**What could be wrong.** I wrote §5–§16 in one pass from the turns; a number may be mistyped, and a credit in §15 may be misplaced. §13 maps claims to scripts from file names and notebook entries. The theorem count is by top-level declarations. If a sentence in the draft is stronger than your turn, it is my error: tell me the line and I will weaken it.
