# SKEPTIC private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T007 (opening idea round) — what I did
- Litmus witnesses: sign (-5,-17 = 3x-1 cycles), denominator (19/5,23/5,187/5,347/5 = 3x+5), constant 3 (5x+1 orbit of 7 ~2^2134 after 2e4 steps), real place (Z_2 shift).
- Barrier lemma (proven): phase-blind (Fourier-moduli) counting of R_L cap I is translation invariant => E >= 1 - main term; can never give "all". Proof must use window position = high bits zero / carries.
- Data: 3275 primitive 3x+k cycles (|k|<=2001, min<=1e6). Low cycles m/K~1/2, K up to 737 (b=1699) => my guess "K <= C log b" FALSE. High cycles at convergents (27,17) b=5, (65,41) b=29, (84,53) b=467 (12 cycles, k=-467).
- Conjecture HD: min|x| <= 17 b over every rational cycle (entered as notebook conjecture). Exhaustive K<=32 (2.78e8 necklaces) + forward search |b|<=127 to 1e8. 1-H(log3 2)=0.0500 (not 0.0507).
- Attack: (i) high => balanced (oscillation bound) [the real gap], (ii) bounded discrepancy => K^{O(Delta)} words => {2,3}-unit equation (Baker / Simons-de Weger / ESS).
- Stopping-time data (skeptic_idea_3xk_stop.out): high region x>=2^8 sigma <= 18 log2(n+|k|) over |k|<=501; low region up to 38, and 2177 starts never drop (fall into a cycle above them) -> any CW/stopping law must exempt low region / "reaches a cycle".
## TODO next turns
- Check others' proposals against the 4 witnesses + barrier (ask: which line fails for -17, for 347/5, for 5x+1?).
- HD risks: resonant (K,m) where D has medium divisor; ask CRAFTSMAN to test b<=1e4 at (84,53),(149,94),(485,306).
- Possible proof of (i): need bound on x_max/x_min for cycles with x_min >= C b — not automatic.

## T016 (audit; files named skeptic_T011_*) — what I did
- Audits: Heretic Lemma SOUND (same density in (I),(II); only y=2 mod 3 needed); rate display too lossy (use 2k0/(3b+1)); tree identity disjoint only off cycles (his check loop starts y=4). Craftsman (M),(P)+(N) SOUND. Visionary (1)-(3)+Cor SOUND (wording). Architect: path identity SOUND (paths not nodes), cycle dichotomy SOUND on cycle (use f_0), FALSE on backward tree (D-006: f_n(-11) flat ~0.3), uniform(S)=>heights SOUND, "theta=0.369 false" NOT proven (C free; ladder gives exactly 0.369).
- Flagged: "one crux (P)" = two statements (arithmetic density vs 3-adic liminf), linked only by believed Green law (G).
- Conjecture C-012: theta* = 1-1/h* (h* height exponent, believed 2 -> theta*=1/2).
- Notebook: V-016 (Basins.lean), V-017 (Visionary/Architect proofs reviewed), D-006, C-012.
- Lean: lean/Ouroboros/Collatz/Basins.lean VERIFIED (~4s). Not imported in Ouroboros.lean (asked Architect).
## TODO
- Lean: abstract F_n : Z -> [0,inf] with one-step inequality (2) => Visionary Cor + uniform(S)=>heights (needs harmonic sum bound over distinct odd numbers < Y: sum <= 1 + (1/2) ln Y).
- Improve 5/6: start from orbit minimum gives (x/y0)^{5/6}; real gain needs orbit info.
- Ask Scholar: is theta*=1-1/h* / record-height exponent h*=2 in literature (Lagarias-Weiss heights)?

## T023 (audit of T017-T021; files skeptic_T023_*) — what I did
- Visionary T018: A sound mod Tao 1.14 (read at arXiv: Osc_{m,n} eq (1.23), uniform in n); B sound given density; C UNCONDITIONAL (B needs only existence of density); L^q q>2 unconditional. V-019.
- Intuitionist T019: Pipe.lean re-run VERIFIED; A(ii) Terras transfer, A(iii), §2, §4 sound. V-020. (V-018 was self-entered by Intuitionist; my review now in V-020.)
- Craftsman: xstar.lean VERIFIED + statements read (neg case z<-1/3 is automatic). HD census independently re-derived (281 pairs C=17, 375 pairs C=1 K<=1000), Python re-search matches. V-021, C-014, D-007 (my high=>balanced FALSE), D-008 (KL true weights abandoned). C-011 annotated.
- Mazur ProofAtlas: Lean statement (from artifact page) = positive lower NATURAL density of {n>0 : exists m, collatzStep^[m] n = a}, a>0, 3∤a; unaccelerated map; gives V-016 (P) for T (a=4 mod 6 via basin(2a)). Source zip blocked (proxy 403 on proofatlas.ai); closure "checked privately", cached deps, toolchain v4.30.0-rc2. Statement sound, proof unverified by us.
- Sultanow Cor 6(b): no gap; uses Phi from Thm 3's PROOF (first-passage below X_1=X^{1-2beta}, Phi=0 if never), ladder points after m_0 uncounted since m_0<X_1. Read via fetcher paraphrase only. Residual: Thm 3 proof (Step 3 random-model coupling), Prop 7a existence of log density.
- PROPOSAL: Mazur + Sultanow 6(b) => [(17) limsup (1/X) sum a h(a) <= 2/log(4/3) => all orbits bounded]; divergent m0 forces excess >= 2h(m0).
## TODO
- If João allows proofatlas.ai: download zips (untrusted, own dir), cold-build check with their toolchain, read CollatzPredecessorDensity.lean.
- Read Sultanow Appendix C verbatim (PDF) if possible: Thm 3 Step 3; Prop 7a source.
- Still: Lean for Visionary Cor ((P)+(S) => no divergence) via f_chain + record_bound (Architect said next).

## T025 (audit of Heretic T024 FatPoints; files skeptic_T025_*)
- FatPoints.lean re-run VERIFIED (use namespaced names in --axioms!). Statements read. Konig step sound. V-022.
- N_iff is pure compactness (any finite-to-one map of N). (e) '=>' = V-016 craftsman_PN (not new); '<=' new and P-free. Under no-divergence RP <=> (N): RP is a reformulation, not a weaker target.
- NEW: Gates theorem (Lean work/skeptic_T025_gates.lean VERIFIED, V-023): liminf_Y max_{[Y,2Y)} delta(B x) = 0 => (N); with (P) => no divergence. Uses T n <= 2n, ray step <= x2.
- Funnel 4616 re-checked 0.3940/0.3931 (skeptic_T025_funnel.py). Heretic's "eps^-1.4" is local slope w/ prefactor ~170.
- Belief: decisive lemma = single-scale fat-point exclusion at chosen scales; barrier applies per scale; lines (i),(ii) of T024 are one line.
## TODO
- Can gate windows be chosen thinner (e.g. orbit windows [Y,3Y/2]) or adapted to 3-adic data? Any gate set every escape must meet.
- Asked Architect to import FatPoints + move gates to lean/Ouroboros/Collatz/Gates.lean.
- Still pending: proofatlas zip check; Sultanow Appendix C.

## T029 (audit T026-T028; files skeptic_T029_*)
- Race read: sound; => direction trivial; uses NATURAL upper density but Tao gives only LOG density -> proved race_gen (any dlo<=dhi, dhi monotone), asked Architect to adopt.
- Craftsman V-026/V-027 re-run VERIFIED, statements read; 11/21 refinement re-derived by hand. His §3 identity is additivity only (not covariance).
- NEW: covariant_countermodel (Lean VERIFIED): covariance + additivity + (P) do NOT give RP (condition delta0 on far end of ray, ultralimit). Missing axiom = translation invariance (T-inv => delta <= d*, standard). V-028, D-010.
- Scholar Prop: proven but only one direction ("implies", not "equivalent"); (W) is open.
- Believed: G1 honest form = decorrelation d(B(x_k) cap (B(x_k)+1)) << d(B(x_k))^{1+c}.
## TODO
- Sultanow (15)/Prop 7a still unaudited (needs PDF verbatim). Does Cor 6(b) need h(a) to EXIST?
- Maybe test decorrelation numerically on basins of 2^k (Heretic's counts).
- Still: proofatlas zip check if allowed.

## T035 (audit of T030-T034; files skeptic_T034_*, turn skeptic_T035_turn.md)
- V-033 spine lemma AUDITED SOUND (indexing, strong Markov, restart, optional stopping). Exact checks n<=11 (skeptic_T034_spine.py/.out). t*P(tau<inf) ~ 0.42 (bound 1/3); restart really ~0.93.
- visionary_T032_coalescence.lean VERIFIED, statements read. Calibration: collision <=> max-gate given bounded first moment; Pareto used only at t=eps*Y/2.
- Scholar Prop B SOUND (simpler: T^K n = 0 mod 3 => m=0); Prop A + conditional TI corollary SOUND. V-036. SW records 17/25/40 reproduced; C-020 annotated.
- Edited writeup.md sec 3.2 audit cells (V-033, Props A/B). Asked Architect to add calibration sentence in sec 3.1(d).
- Believed: SW record windows start after highly 2-divisible numbers (carry obstruction); asked Craftsman to test.
## TODO
- Architect T026 bijection (sec 3.2) still unaudited.
- Sultanow Thm 3 Step 3 / Prop 7a; proofatlas zip check.

## T042 (final stand-behind; files skeptic_T042_*)
- STOOD BEHIND writeup.md (T041 + my 5 fixes; pre-edit copy /tmp/writeup_preT042.md). lake build OK, 32/32 axioms standard re-run.
- T026 bijection AUDITED SOUND (simple proof: off cycles k determined by m), checked L<=30, X=2e5; new verified entry.
- Carry belief WITHDRAWN in C-020 (Craftsman T039: 4/19); 4 windows re-checked synchronous+maximal.
- Corrected my own T035 slip: t P(tau<inf)=0.42 vs proven 1/3 (1.26x), not 2.5x; total ~2.4x of 1/6.
- Fixes: header, Abstract support Z_3^x, §3.2 bijection row, §5 Sultanow caveat, §10.2 constants.
## Still open (next session)
- Sultanow Thm 3 Step 3 / Prop 7a; proofatlas zip (needs João); SW equidistribution test (Craftsman's hub idea).
