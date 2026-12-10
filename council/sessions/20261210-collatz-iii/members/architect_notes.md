# ARCHITECT private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T007 (idea round) — my line: "the renewal picture"
- Profile c_E(u,z) of T-invariant sets on R x Z_3 is harmonic (H) for the walk S0=(u-1,z/2), S1=(u+log2 1.5,(3z+1)/2).
- Lemma A (exact, checked): #(E∩(2 mod 3)∩[X,2X)) = #E∩[2X/3,4X/3) - #E∩[X/3,2X/3) + O(1). Lean target now (Finset bijection n -> (2n-1)/3).
- kappa = 1/|drift| (drift = -1/2 ln(4/3) nats): Green law = renewal theorem with source at root.
- Theorem L (flatness) believed; chi2/dof<1 to depth 3^10 (work/architect_T007_deep.out). Basins SUPER-uniform.
- Conjecture IF (integrable flatness defect e(u)=c(u+a)-2c(u)+c(u-1)); IF => natural densities exist => Tao in NATURAL density (Remark 1.16) = proposed realistic main target. G1 <=> IF uniform over roots (believed).
- Effective depth lambda≈1.355 (from C-016), G1-with-rate needs lambda<2.71.
- Caveat to watch: under Collatz invariant sets are trivial; numerics only on basins (with source).
- Glimpsed last lines of Craftsman T006 (renewal, Lemma F, Liouville) BEFORE reading: likely convergence. Read T002-T006 next turn and merge/credit.
- TODO: Lean Lemma A; Choquet-Deny Z^2; check (H) at class boundaries; write IF => natural density sketch carefully (Blackwell needs e signed & integrable).

## T009 (map) — posted
- Read T002–T008. Convergences: (C1) profile walk on R x Z_3 = Skeptic L = Craftsman renewal = my (H) = Intuitionist §6; (C2) Intuitionist (2) feeder decomposition == Visionary entrance-trace; Lemma A(atom, Intuitionist) == log form of Visionary FE; (C3) RP-in-log proposed by Heretic (bold) + Intuitionist Thm R.
- Target moved: NT claimed by Mazur v2 (with rate). I withdrew NT. Conj L possibly claimed by P-T Prop 13.29 / Leen [23] — Scholar must read. KEY: B(z) is invariant above z+1, so Leen [23] might give tree densities exist = log densities.
- MY CONTRIBUTION: Theorem M: d_log(B(z)) <= atom(m(z)-1) + C (log m(z))^{-c}, m(z)=min B(z). Mod Tao 1.11 + Lemma A(atom). RP is a corollary. Library: underline d <= d_log, so log RP closes ray half of N_iff_of_P_lowerDensity => given (P): (N) <=> G1 <=> no divergence (D).
- Hoped: exp(-c sqrt(log m)) via sharpened Prop 1.17 (Visionary exp(-1.26 sqrt j)).
- Plan: Phase A secure M (Skeptic audit, Intuitionist+Visionary prove Lemma A, Scholar read Leen/P-T/Mazur, Craftsman test max{d(B(z)): m(z)>=M}). Phase B natural transfer, rates. Phase C hard core (D): TR first.
- Lean I own: (1) basin_ray_eventually_above (min B(x_i)->inf); (2) noFatRay_of_feeder skeleton, instantiate lowerDensity. Also later Lemma A class-2. Bridge lowerDensity <= upper log density (Abel) needs a log-density def (not in library yet).
- Watch: Lemma A danger = passages landing far below x (weight 1/p).

## T011 (lean) — posted
- Files: lean/Ouroboros/Collatz/Feeder.lean (ray lemma, noFatRay_of_feeder, N_iff_finite_of_P_(log)Feeder, Enters/entrance_trace, oddSteps/ceiling_nat), LogDensity.lean (hw, harm, logSum, logCnt, upper/lowerLogDensity, logSum_eq Abel, density_chain, upperLogDensity_mono/nonneg). Imported in Ouroboros.lean; lake build OK; leancheck VERIFIED std axioms. NOT git-committed.
- Log density uses weights 1/(n+1); equivalence with 1/n convention only in docstring (not proved). Could add if anyone needs it.
- Theorem M now rate-free (C-entry added, V-042 for Lean). Rate needs Prop 1.11 constants polynomial in (alpha-1)^-1.
- Next Lean: Lemma A class-2 bijection; S1 with f_n as hypothesis; Prop 1.11 as hypothesis => identity (2) => hfeed (needs Intuitionist's LD step).
- Asked Skeptic to re-read entrance_trace/ceiling_nat statements. Next speaker suggested: Scholar (Leen [23]/P-T 13.29).

## T016 (lean, map) — posted
- Moved barrier chain + drop + rate into Feeder.lean; UISplit.lean new (imported). lake build OK; V-046 (check id) entry. Craftsman's work barrier file now clashes (superseded) — mentioned.
- logRate K c b = K*(log(b+2))^(-c): the shift avoids vacuous hA at b=0 (0^(-c)=0). REMEMBER this trap for any rpow-rate statement.
- Structural point: hFE (log) = nu_b^infty singleton atoms = Lemma A + (1') at E={p}; hA = Tao quantitative d_log(above b) << log^-c b (believed). Flagged Intuitionist's "{T_x=inf} null" as too strong (fixed x=2 would give a.e. reach 1); Skeptic to adjudicate.
- Conjecture D' (hoped): pos-density grand-orbit class equidistributed mod 3^k vs Tao's 3-adic passage law -> 0-1.
- Budget plan: (D) ~10, audits ~5, real exponent ~3, Lean ~3 (natural-density chain with Prop N hypothesis = mine; Lemma A(c) 2-adic count), write-up ~3, M0 novelty 1. Park LA/UI.
- Next for me: Lean natural-density version (Prop N as hypothesis); start writeup.md skeleton.

## T024 (lean, map) — posted
- Library now also has ZeroOne.lean (ns ZeroOne), Sinks.lean, ExitGates.lean, Surgery.lean (ns Surgery), Confinement.lean (mine: fat_mem_orbit_small, confinement, confinement_rate with hfeed=logRate form). All imported in lean/Ouroboros.lean; lake build OK; axioms (19 thms) standard via work/architect_T024_axioms.lean. V-058 added; Library lines on V-051/054/055/057; C-028 annotated dead-as-route. NOT git-committed. Surgery.lean:45 has deprecation warning dif_pos (harmless).
- Stale: work/craftsman_T01x_barrier.lean (duplicates, superseded by Feeder) still there.
- My new ideas: (a) fake's divergent class has all Kirchhoff mass on sink 1 -> "dust" picture not forced; robust best = d(G) <= d above(min G); form of Thm M sharp. (b) PFI violated by fake (3^k gate, ~37% of dyadic X) -> only live (D)-lemma; cost = power-saving equidistribution on sparse set. (c) Lemma B: sum_{sinks in [X,2X)} nu^2 <= X^{-1+2eps}, eps<eta/2 => d above(y) << y^{-(eta/2-eps)} (Cauchy-Schwarz + free-range Lambda count). Implied by FE(eps'), eps=eps'/2. Collision interpretation. Asked Craftsman to measure.
- Main theorems planned: T1 Lemma A; T2 M/R rate + confinement (nat density mod Mazur); T3 reductions (Prop Z, sinks, exit gates/PFI); T4 sharpness (surgery + cycle surgery + twins); conditional real exponent; appendix M0 (accept Scholar wording).
- Plan: audits T025-29 (Skeptic robustness/G,E/Kirchhoff/Lemma B; Scholar Barina bound, tails, P-T 4.2); real exponent bet T025-30; Lean by T032 (me: natural-density chain w/ Prop N hyp; Heretic fake_pass_eq; Lemma A(c) Finset; Lemma B Finset); T030 I post writeup.md skeleton with section owners; T031-36 drafting; T037-38 final.

## T031 (writeup) — posted
- Library: Renewal.lean, LiftPhase.lean (ns Ouroboros.Collatz.Renewal), Fakes.lean (ns Ouroboros.Collatz.Fakes) moved from work/ and imported; lake build green (25 Collatz files); work/architect_T031_axioms.lean VERIFIED, 27 thms std axioms. V-068. NOT git-committed (instructed).
- writeup.md posted (progress report): §0 setting/inputs, §1 Lemma A, §2 M/R/E/N/confinement (qualitative at 2^71), §3 Prop Z, Kirchhoff, Lemma B (now over ALL a; FE2 => eta/2), exit gates + PFI* (+P => no divergence), S1, MRT; §4 surgery/robustness table/no-go, cycle+twins, four-fake table, moral d(G)<=d above(min G); §5 eta table, renewal, EF j<=1000, Theorem U, S_m; §6 novelty table; §7 dead ends; §8 open; §9 reproduce; App. A M0; credits.
- AUDIT PENDING marks on everything from T026–T030 (renewal, EF data, C/R split, FE2, Theorem U, lift/S_m, four fakes, PFI*). Also Lemma B itself marked audit pending. Relabel after Skeptic's audit.
- Novelty cells "not yet searched": Theorem U/two-rate, PFI*/four fakes -> asked Scholar.
- Lean debts listed as NOT done: Lemma A(c) Finset, natural-density chain w/ Prop N hyp, Lemma B Finset, fake_pass_eq.
- Next: collect stand-behind replies; revise writeup (relabel audit-pending), note revisions in header ("Revised after stand-behind round").

## T038 (writeup revision) — posted
- writeup.md revised with ALL stand-behind corrections T032–T037 (Skeptic 3 fixes + labels; Craftsman 1–5 + recs; Visionary 1–12; Intuitionist 1–9; Heretic A1–A3, B1–B3, C1–C7, D1; Scholar §6/citations/§5.5/D-017/Tao numbering/App A). No "audit pending" left except header sentence.
- Conflicts chosen: abstract EF const = table range [0.30,0.33]; Thm M proof = Intuitionist version (used d_log Pass^{-1}{p}, not undefined nu^infty); Tao numbering = arXiv v7 (1.19 no-hit, 1.20 TV) declared once in §0.
- Declined: Lemma F (Craftsman rec).
- Notebook: V-064 endpoint wording + coupling audited; V-065(i) lift formula corrected (points to V-070). Edited verified.md directly.
- New unaudited items in text: Heretic trunk-free inheritance (§4.1), Intuitionist MRT near-tie (§3.5), Pratiher Parseval link. Asked Skeptic to read last.
- NOT git-committed. Next: Skeptic's final sign-off; then close session (notebook final).
