# HERETIC private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Opening idea turn (idea round)
- Proposed TRANSFER THEOREM: forward-invariant S (TS⊆S): dbar(S) <= inf_t [U(t) + C t dbar_log(S)], given (UI) = uniform integrability
  of fixed-length full-depth register law h_{k,m} (r = T^k a mod 3^m, a uniform word len k, m odd). Proof: pipe T^k(a+2^k t)=T^k a+3^m t,
  progressions in initial segments, average k in [K/2,(1-eta)K] -> log-window of scales [2^{0.79K},2^{0.9K}], Abel sum.
- Corollary: natural-density Tao (mod UI). Trees: dbar(B(x)) <= phi(dbar_log B(x)) -> move G1 to log density.
- Heresy: Tao Rem 1.16 says "mixing" needed; mixing is false at full depth (g nonconstant); only non-concentration needed.
- Data: work/heretic_T00x_ui*.py/.out. Uncond f_m: t*U(t) ~ 1.6 stable (m<=14). Conditioned h_{k,m}: less concentrated, rising slowly.
- TODO: (1) prove UI conditioned on S_m (decouple last sqrt(m) gaps) w/ Visionary's L1 result; (2) Lean: transfer lemma on Pipe.lean with UI hyp;
  (3) check weak points: ceiling edge a>=2^{k-1}; bounded log-scale density of averaged weights; (4) breakout: log-fat rays vs Tao TV stabilization + antichain.
- Flags raised: (P) at a=1 = positive density reaching 1 (believed open; Scholar to confirm). Cycle half: expected #solutions <1 => counting can't work.

## T015 (UI attack) — done
- My T003 decoupling route is FALSE (D-013): given S_m gaps exchangeable; residue r=3^m a/2^s + c_w/2^s sees tilt; ||g_{m,s}-f_m||_1 ~0.6 flat in m.
  Also T003 U-table decrease was mostly discreteness (lambda=(4/3)^m growth), not evidence.
- Correct: (UI') averaged over s suffices (stopping-time transfer: stop at m-th odd step, average m in [th1 K, th2 K]).
  UI' <= V-019 + (LA) [rho=P(S|Y)/P(S) tight]; Lean tail_mul_le VERIFIED (V-045). (LA) = C-027, checked m<=13.
- Exact: G_m(x,s)<=G_m(x,s+2) (last-gap peeling). y_{a+2}=4y_a+1. Tilted tail index q_c(p): 3^{q-1}p^q/(1-(1-p)^q)=1.
- Route to LA (hoped): LCLT for length functional of Doob f-transformed backward chain; need TV overlap of futures from y vs 4y+1.
- Context: Scholar T012 (Mazur Thm 3.1 + Prop N) and Craftsman T014 remove UI from trees/RP/M. UI only for merely forward-invariant S + sqrt comparison.
  Proposed: at most one more turn on LA; move to (D).
- Next ideas for (D): ?? (think: heresy on divergence — counterexample shape: what would a divergent orbit's tree look like vs Theorem M/feeders)

## T022 (idea round on (D)) — done
- SURGERY TEST: fake = T except 1->3, 3^k->3^{k+1}. Lean VERIFIED (work/heretic_T019_surgery.lean, V-055). Robust inputs
  (first passage/Tao, Lemma A, C, M, R, Prop N, (P), S1, equidistribution, drift) transfer to fake; fake has positive-density
  divergent class => G1 at large height NOT derivable from robust inputs (D-016). Cycle surgery f(11)=11: classes .446/.554 (V-056).
- Killed Architect's D' (fake's class density 1, nu-mass = counting mass).
- Confinement (mod Tao, from Thm M): eta-fat points lie on orbits of m <= M(eta)=exp((K/eta)^{1/c}); divergent class dens <= K(log min G)^{-c}.
- (D*) window rigidity = (D) pointwise; equivalent, not easier. Verdict: spend rest on real exponent (robust, attainable) + write-up.
- Asked Skeptic to audit robustness list (esp. Prop N / Mazur 3.1). Asked Scholar re folklore/Barina bound (2^68 vs 2^71).
- Next: if council agrees, help with FE exponent b^{-gamma}; or formalize confinement in Lean (needs only theoremM_rate + orbit membership).

## T030 (PFI test fakes) — done
- Built SLOW (4->6,9,12,18,..), COMB (no root, stays in 3N, basin in S={3*2^i,9*2^i}), ZIGZAG (M round trips per scale),
  HURDLER (trunk in (1.5*2^s,2^{s+1}), jumps over windows). Lean work/heretic_T027_fakes.lean VERIFIED (V-067):
  generic exit gates for any f with 2f(v)<=3v+1; slow fat gate at every X>=6; comb thin+equal to T off S; T_orbit_leaves_mult3.
- Data (heretic_T027_fakes.c/.out): SLOW r_{L/2} 7.6->9.1 (PFI fails); ZIGZAG M=4L r=0.13-0.30 (ratio-PFI fooled, flux~M).
  Gate mass GM_{L/2}: T .119/.099/.085 at L=18/20/24; fat fakes >=2.08.
- Verdict: ratio PFI = D-020 (gap); proposed PFI* = absolute gate mass (C-041); reduction PFI*+(P) => no divergence,
  each pointwise input (growth bound / leave 3N / absolute form) necessary, witnessed by HURDLER/COMB/ZIGZAG.
- Heuristic: NFG (max gate A = o(X)) is (D) restated mod (P); PFI* gain = computable twin-blind quantity, not weaker target.
- Asked Craftsman: late-past share of GM. Offered Architect: four-fake table + fat_exit_gate_gen to replace V-057 in library.
- Zigzag M=4L at L=24 too slow (orbits walk whole trunk); memoize if needed later.

## T033 (stand-behind on writeup.md) — done
- Stand-behind: YES conditional on A1-A3, B1-B3 + Skeptic T032 fixes.
- A1: surgery fake does NOT refute sequence-PFI*: trunk 3^k in W_X only on ~37% of dyadic scales; elsewhere GM_fake <= GM_T + O(log^2X/X);
  fake escapes reduction via growth bound (like HURDLER). SLOW is the real PFI* refuter.
- A2: my T030 "every fat fake GM>=2.08" FALSE (HURDLER fat, GM .085). Correct: fat fakes obeying growth bound.
- A3: fake class "density one" is unproven (needs d B_T(1)=1 = open); >0 mod (P), ~1 checked.
- B: no-go is about surgery-robust inputs, not "density methods" (G1, Pareto-2, PFI* are density stmts). Title/abstract/§4 heading.
  Moral d(G)<=d above(min G): above(y) is not robust; rephrase as F(min G) with robust rates. Comb moral: explicit S, not "almost all".
- (P) for surgery fake re-checked: B_fake(1) still everything (only image of 1 changes). OK.
