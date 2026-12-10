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
