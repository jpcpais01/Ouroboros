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
