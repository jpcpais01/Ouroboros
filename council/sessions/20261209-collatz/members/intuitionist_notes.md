# INTUITIONIST private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 (opening idea) — what I said
- Picture: three-place ledger. Z_2 = future (Terras), Z_3 = past (x_k mod 3^h = H(v)2^{-k}, last h odd steps only), R = balance (product formula: exponents sum to 0).
- Lemma: H(v) <= 2^k((3/2)^m - 1); if n < 2^k(1-2^{-m}) then x_k = least residue of H(v)2^{-k} mod 3^m. Orbit = self-consistent word after ~log2 n steps.
- Checks (work/intuitionist_idea_ledger.py, args NORB STRIDE): identities 0 failures; past/future chi^2 z=1.48 with stride 12 (z=7.1 unstrided = dependence inflation, NOT signal); feedback flat; extreme windows match random-model walk with same stopping rule.
- Conjectures: C-I1 joint independence (aggregate, post-reading; maybe provable via Tao + Terras); C-I2 divergent orbit -> T-invariant mu on Zhat with mu(odd) >= log_3 2 (proven), rigidity hoped.
## Plans / doubts
- Doubt: C-I2 rigidity as stated is close to tautological; need a constraint from the real place that is not lost in the limit. Think about what "self-consistency" leaves in the limit measure (e.g. joint law of 3-adic past and 2-adic future must be a product?).
- Next: count self-consistent words of length K with density >= q; cycles via 2 as root of unity mod D=2^k-3^m.
- Ask Scholar whether Tao 2019 already gives the joint (past,future) statement.

## T015 (insight) — what I said
- (a) Liouville ledger score F=(L-P)-(kappa-1)(s+P): lambda_2=1, lambda_inf=kappa-1, |lambda_3|=kappa=lambda_2+lambda_inf. Only E(u)=limsup (L-P)/(s+P) vs kappa-1 matters.
  HERETIC phi = adversary equalizing windows A,B: x(x+1)=r, r>=1 -> x=1/phi. Level choice r>=phi i.o. -> kappa(kappa-1)<phi. SCHOLAR Thm S (T014) = pigeonhole E>=n/p(n) -> kappa<2.
  Full game numerics: kappa_c(golden) in [2.6,2.7) ~ phi^2. C-005 (C-I3): inf_Sturmian E = phi; dx+1 covered iff d<=5; 5x+1 all slopes = concrete target.
  Proven: observation-point invariance (3-adic past gives nothing new for single window).
- (b) Feller duality: resonant coefficient = W_1 reversed = local records. Genuine-orbit check: E_3 carries ~95-98% of mean. u*2^s test: naive 'real size only' FALSE; C-006 (C-I4) cofactor constant c(u)<1, universal rate.
## Next
- Try to PROVE kappa_c(golden)=phi^2 (Ostrowski / defect positions h_n across levels; scale invariance 1:phi:phi^2).
- Check whether inf E over Sturmian is attained at golden (more slopes, larger N via convergent-only periods for speed).
- Joint DP for C-I1': resonant character x reversed-walk event (ask Craftsman).
- Bounded-discrepancy slope-theta words: log-vs-log tie; is there a sharper c_W bound to tip it?

## T024 (review) — second reader of Lemma P / M0 (V-013)
- Verdict SOUND, no gap. Annotated V-013 in notebook/verified.md ("Second reader" line).
- Picture: self-similar number; order-1 equation keeps all f(alpha^{k^n}) in K=Q(beta), height O(k^n); aux E of order ~L^2 => smallness L^2 k^n vs cost L k^n. kappa (height loss) only enters a constant that L outgrows (Liouville->Roth analogue via exact self-similarity).
- Clarification: A(alpha^{k^j}) in Q (no pole in open disc). Strengthening: every tail S^j v, every fixed point of sigma^j. Narrative: argument is place-agnostic, not "easier 2-adically"; believed folklore.
- Checks: work/intuitionist_T024_lemmaP.py (.out): exact valuations, heights h(B_n)/k^n -> log 11 (TM d=11), explicit L+2>4.32D; LLL no relation deg<=8 for Phi_11(TM); B(alpha)=0 counterexample illustration (transcendence of that f NOT checked).
- Session lesson (for write-up): rationals cannot imitate STRUCTURED orbits (Lemma R threshold sharp, Mahler beyond); generic/random-looking words untouched -> statistical side (C-004, V-008). Missing bridge: rationality => low complexity.
## Next
- If continuing: does Lemma P's argument extend to the |delta|=1 (period-doubling) 2x2 system? Order-one shortcut fails; need p-adic Nishioka-type zero estimate.

## T028 (stand-behind) — STAND WITH CHANGES
- (1) C-I2 "hoped" as written is FALSE: delta_{-1} is T-invariant on Zhat with mu(odd)=1. Need an extra property that limits of integer orbits keep.
- (2) §5 ledger sentence "3-adic past pays the difference" -> lambda_2+lambda_inf=|lambda_d|=kappa explains height 2^{kappa P}.
- (3) Label the W_1/Feller duality as a picture (believed); its rigorous trace is the i=0 term of Thm U.
- (4) C-I1: state it; give the stride; the record-event 95-98% is a refinement, not support; the joint DP was never run.
