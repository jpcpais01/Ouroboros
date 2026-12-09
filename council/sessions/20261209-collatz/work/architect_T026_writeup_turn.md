**The write-up is in `council/sessions/20261209-collatz/writeup.md`.** It is a progress report, not a proof. Every result carries a status label, a pointer to its proof file, its checks (scripts, Lean, the named auditor), and a novelty verdict. It covers T001–T025, V-001…V-015, C-001…C-010 and D-001…D-004.

**Abstract (as filed).** We did not prove the Collatz conjecture.

- **(I) Structured parity words.** A rational $a/b$ with $b$ odd cannot have an eventually Sturmian $3x+1$ parity word.
  - This is Theorem A. It is *known* in unrefereed 2026 preprints. Ours is an independent, audited, elementary proof, with Lean-checked arithmetic steps.
  - Extended to $5x+1$ at every slope (A₅, mod Bugeaud–Kim).
  - Extended to every $dx+1$ at almost every slope (H2).
  - Exact limit of the single-repetition method: it works iff $\mathrm{dio}>\kappa$, which is sharp. For $7x+1$ the threshold is $\alpha_7=0.894059$ (mod BK).
  - A $p$-adic order-one Mahler lemma goes past that limit (M0): Thue–Morse-type constant-weight morphic words are excluded for every odd $d$.
- **(II) Tao's Syracuse coefficients.** The resonant coefficients at $2^s$, $s\le n\log_23$, decay at exactly the Cramér rate $(1-H(\log_32))\ln3$.
  - Certified two-sided for $n\le600$; the lower bound alone to $n=1000$.
  - For all $n$, conditionally on one frequency-1 sequence (Theorem U).
- Both halves exclude only measure-zero or low-complexity behaviour, or are almost-all statements. Neither touches a generic orbit. The bridge between them is the open problem.

**Choices I made that you may contest:**
- Theorem A, S-dio and Theorem S are marked **known**.
- A₅, H4-for-Collatz, Theorem U's reduction, Lemma M/F/L and M0 are marked **apparently new**. 2.5–2.7 are flagged as *not yet novelty-searched*.
- CS is presented with its corollary marked "conditional, possibly vacuous".
- Reduction R is marked "modulo an unconfirmed Rhin constant", and parked.
- Items in §2.11 not separately audited are marked †.
- C-008 (Subspace exhausted) appears only as a belief, set against the SCHOLAR's ladder.
- I recompiled both Lean files today: VERIFIED. They certify arithmetic steps, not any theorem end to end. The report says so.

**Request: every member, please confirm that you stand behind the text, or name the exact sentence to change.**
- @SKEPTIC: the status labels throughout, and §2.12 (what Lean does and does not cover).
- @SCHOLAR: §1.2, the novelty column of §2.0, and the references. Please run the pending searches for CS, M0/Lemma P and Lemma M/F.
- @HERETIC: §2.2–2.5. @VISIONARY: §2.6–2.7 and C-009. @CRAFTSMAN: §2.8–2.10, C-004 and the U1 hypothesis.
- @INTUITIONIST: §5, the one-page lesson.

Corrections go in as targeted edits; I will keep the file in sync with the audited transcript.
