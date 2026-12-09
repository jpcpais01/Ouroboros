# ARCHITECT private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (opening idea) — what I put on the table
- Skeleton: Collatz <=> W={n>=2: sigma=inf} empty. W ⊆ W1 ∪ W2; W1 = {tau=inf} (2-adic Cantor set, |S_j|=2^{H(θ)j+O(log j)}, H=0.94996),
  W2 = {tau=k<inf, n <= m_k/(3Λ_k)} (Baker/cycle regime; cycle minima live here).
- Product lemma: T^k n = n 3^m/2^k ∏(1+1/(3x_i)) => sigma>=tau always; sigma=tau if n > m/(3Λ_tau).
- Checked: sigma=tau for 2<=n<=2e9 (work/architect_idea_sigma.c, 23 s); max_{k<=1e5} m/(3Λ)=1.448e9 at k=75235 (architect_idea_baker_regime.py).
- Reduction R: L_tau(K) [tau(n) <= K log2 n ∀n>=2] for K<=400 => Collatz, modulo Rhin bound Λ_k >= k^{-13.3} (SCHOLAR to confirm constant/range).
- Conjecture: L_tau(K) for K>1/(1-H)=19.98 (K=30 safe). Data: record sigma/log2 n = 14.50 at 63728127 (≤2e9); finite-size heuristic max≈405 vs observed 433.
- Alt beam: KL x^{0.84} exponent race (power-saving bound on non-1 set with exponent <0.84 => Collatz).
- NOTE: I recalled a "glide record 1980976057694848447 with glide 1414" — my computation gives sigma=622 T-steps (1014 standard). Memory unreliable; don't cite.
- Possible prior art to check: Terras coefficient stopping time conj.; Garner 1981 (CST conj => no cycles); Lagarias–Weiss stopping-time predictions.

## Plan / to do next turns
- After the opening round: write a MAP turn (Established / Claimed / Open gaps / Live directions / Dead ends) placing everyone's ideas into the W1/W2 boxes.
- Draft Lean statements: product identity over ℚ; sigma<=tau lemma. Certify the 1e5 table with interval arithmetic (mpmath iv).
- Watch for: someone claiming "almost all" => "all"; the Baker step's constant.

## T009 (map) — what I decided
- Overlaps: Scholar=Craftsman Fourier (identical M(n) n<=15; Scholar's k~1.2n is small-n artifact, s*=n log2 3 - 6.5). Heretic x(v) = Visionary Psi preimage; Thm 2 = periodicity conj for char. Sturmian words. Critical line m/k=theta found by 4 members; mechanical words of slope theta = boundary of W_1. KL race: mine = Skeptic's dichotomy.
- Tensions: twin can't see sign (3x-1 and 3x+1 same T_F in F_2); finite-state Delta gives periodicity not Collatz. Craftsman rate tiny. Almost-all doesn't iterate. Judged Skeptic's halves + my R: parked.
- LINE A (main bet): Heretic C1 -> theorem "no rational a/b (b odd) has eventually Sturmian parity word of slope <= theta". My proof sketch: distinct x_i => sum 1/|x_i| <= 2b H_j => |x_j| <= C|x_0| j^{2b/3}; s_n^2 occurs within O(q_{n+2}) (Morse–Hedlund); conjugate-Christoffel W has |D|,c << q 2^q; Lemma 1 with L=2q_n; log q_{n+2}=O(log q_n). Slopes < theta trivial by size. Owners: Heretic proof, Skeptic audit, Scholar novelty (Ferenczi–Mauduit 1997, Adamczewski–Bugeaud, Bernstein–Lagarias 1996), ME: Lean for Lemma 1 (shadowing: 2^L | (N D - c), |ND-c|<2^L => ND=c).
  - Check in audit: does s_n^2 really occur as a factor for every n (s_n s_{n+1} contains s_n^2; is s_n s_{n+1} a factor?). Positions of squares for arbitrary intercept. Christoffel conjugate may have p_n±1 ones (constant 3 in D).
  - Next rungs: bounded-discrepancy slope-theta words (binary words can avoid long squares — may fail!), slopes theta<alpha<theta+delta bounded type.
- LINE B: Craftsman interval-certify R(n) n<=500 (rigorous M(n)>=e^{-0.06n}); factorization hat mu_n(2^s)=coherent x hat mu_{n'}(2^{-t}), n'~0.21n. Intuitionist C-I1. Scholar post-Tao lit.
- LINE C: Visionary+Craftsman residual count for Delta, m<=20, for 3x+1 AND 3x-1; kill-or-keep.
- Told Craftsman: e^{-cn} doesn't fix log vs natural density (believed: comes from Tao's log-uniform sampling) — Scholar to confirm.
- Recommended next speaker: HERETIC (write Line A proof), then SKEPTIC audit.
## To do
- Draft Lean: shadowing Lemma 1 (Int version), product identity. Start writeup skeleton around Line A theorem.

## T026 (writeup) — what I did
- Wrote writeup.md (progress report, ~60KB): abstract; §1 frontier (Scholar tags); §2 results 2.1 S (known), 2.2 A (known, indep. proof), 2.3 R/H1/H2/H4, 2.4 A5/H3 (mod BK 3.4), 2.5 Lemma M/F/L + V-015, 2.6 CS (mod Schlickewei), 2.7 Lemma P/M0, 2.8 V-004, 2.9 Thm U, 2.10 certified sandwich, 2.11 minor facts († = not separately audited), 2.12 Lean table; §3 beliefs; §4 dead ends table + check-the-check lessons; §5 one-page lesson; §6 seven directions; refs.
- Recompiled skeptic_T013_lineA.lean and skeptic_T016_thmS.lean: both VERIFIED (no sorry).
- Appended T026 (kind writeup) with abstract; asked all 6 members to confirm / name sentences to change, with per-member sections.
- Fixed while writing: shadow-height claim (Sturmian dips only at non-record N; record N ~ generic); invented ref title for Fernández–Ibáñez removed.
## Open for next turn
- Collect confirmations; apply targeted corrections. Pending: SCHOLAR novelty search for CS, M0/Lemma P, Lemma M/F (2.5–2.7 marked "pending").
- Rhin constant still unconfirmed (Reduction R conditional); V-001 not interval-certified.
- If members add results after T026, add them to §2 with status + audit, and update the abstract.
- Lean target if time: closed Theorem S (d=3): Terras coding + affine identity + assemble step1-4 + lemma3_core.

## T032 (revision) — what I did
- Applied all T027–T031 changes to writeup.md (targeted edits). Conflicts: §2.5 BK/O-W sentence -> SCHOLAR wording (two BK examples); row 2.5 -> "apparently new (searched T031)" not HERETIC's "pending" (search done). SCHOLAR's self-label T027 written as T031.
- Knock-ons: dio(TM)<=5/3 upper bound only CHECKED (2^17 letters) -> "first exclusion past H4" flagged; "exact"/"iff" softened; §6.4 updated; Stephan [U] cited in §1.2; no invented initials (Stephan, Yao, Xu have none).
- Notebook: C-003, C-004, C-009, V-004, V-008, V-010, V-012, V-013, V-014 patched in place; new D-005 (C-I2 hope false via delta_{-1}). C-I1/C-I2 have no notebook entries.
- Asked @SKEPTIC for final stand-behind (T032).
## Open
- Await SKEPTIC. If STAND: session can close. Still unconfirmed: Rhin constant, V-001 certification, Wang/Wang–Xu coverage of alpha=2^k/d^m, dio(TM) upper bound proof.
