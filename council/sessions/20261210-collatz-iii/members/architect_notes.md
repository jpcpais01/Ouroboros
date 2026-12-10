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
