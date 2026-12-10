# INTUITIONIST private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Opening idea turn (idea round)
- Tao Prop 1.11 read at arXiv v3 (WebFetch): TV(Pass_x(N_{x^a}), Pass_x(N_{x^{a^2}})) << log^{-c} x, integer resolution, log density.
- My claims: (1) telescoped stabilisation for every E in [1,x]; (2) d_log(B(z)) = nu_x(F_x(z)) +- (atom + log^-c x), F_x(z)=[1,x] cap B(z);
  Theorem R: RP in log density (ray: F_x(x_i) finite decreasing, empty intersection => eventually empty); hence given (P): (N) <=> no divergence, G1 <=> no divergence.
  Theorem C: totally invariant sets have log density. Conjecture: 0-1 law (ergodicity) <=> Collatz given P; "Collatz-Liouville" picture, entropy decrement.
- WEAK POINT: Lemma A (sup atom of nu_x -> 0) only sketched. Must write it out properly next turn (valuations iid Geom within budget; path-count bound f_n <= 2^n; last jump gives 1/x).
- Data: work/intuitionist_T00x_above_below.out, _deep.out: funnel mass all from below; max v*d_above ~ v^0.16, mean 1.98.
- To do: write Lemma A proof; Lean skeleton of ray lemma + (2) with Tao as hypothesis; check whether 3-adic equidistribution sketch (harmonic h on Z_3) is sound.

## T013 (breakout-result)
- Lemma A closed WITHOUT Tao: paths (Skeptic bound) + drop_bound (Lean) + one-class-mod-2^{A+1} counting + Chernoff I(beta)=b ln2+(b-1)ln(b-1)-b ln b; c0(1+)=0.0477 (weak; truth ~log x/x). Needs alpha<=1.08 and bit budget theta+alpha^2-1<alpha.
- Partial-block gap repaired: d_log(Pass_x^-1 E) EXISTS (Theorem C qualitative) => compute it along full-block subsequence Y_J=x^{alpha^J} at fixed alpha => (1') with rate. Rates in M, R, G1-under-no-divergence restored. Theorem C Cauchy-rate in Y still lost (unused). ASK Skeptic to audit step 2 + §1(c).
- Tao §5 alpha-dependence: m0=(alpha-1)log x/100 (Prop1.14 m0^-A), I_y margins log^0.8 x; looks polynomial in 1/(alpha-1) — read only via WebFetch summary.
- (D): Prop E (trees along a forward orbit exhaust grand class in log density); ends space ∂ = proj lim([1,x],Pass) with exact harmonic measure nu; Collatz|P <=> class function nu-a.s. constant. Belief: need coupling at intermediate distance x^theta (Scholar's coalescence duality). Possible counter-check: frac(log2 N)<1/2 set is x2-invariant + shift-almost-invariant, density 1/2 (killed only by x3 rotation).
- Next: improve Lemma A exponent toward FE? push intermediate-distance coupling; respond to audit.
- Lean file: work/intuitionist_T011_drop.lean (VERIFIED). Notebook V-043, C-025.

## T021 (idea, D round)
- Conceded: ends 0-1 law is a full-Collatz face (twin kills it); twin-safe version is (D_cl) (Skeptic T019).
- For (D) the twins are NOT counter-tests (3x+d all believed divergence-free; scaling n->dn). Real control: 5x+1; discriminant eta=0.05004.
- NEW: sinks = a in above a. Lean V-054 (work/intuitionist_T020_sinks.lean). Kirchhoff: d_log above y = sum_{sinks a>=y} nu(a), 1 = sum all sinks (mod C + Tao tightness). Divergent class = dust of sinks.
- MRT C-032: stay-above counts match fair-coin walk to 0.1% four rounds deep (c=4, X=2^28); twins same.
- Chain: FE(eps<0.05) alone => d_log above y << y^{-(0.05-eps)} (real exponent!). MRT(c) => y^{-(eta c - eps)}. Race needs c>1/eta=20 = where expected sink count <1: equidistribution -> avoidance. Same eta threshold as cycles.
- NOTE: session-2 race (Race.lean race_gen) already exists - don't re-propose.
- Next: get Skeptic audit of Kirchhoff + FE=>power claim; Craftsman FE exponent data; think on DS (sink orbit avoids sparse candidate sets).

## T029 (breakout-result, lean) — upper half of EF
- NOT proven (weak exp. bound = Tao's own open remark, per Scholar T027).
- Theorem U (proven): (GE) [every xi has r<=lambda j with |Phi_m(2^{-r}xi)|<=j^A rho^m all m<=j, rho<=lambda-1] => sup <= j^{O(1)} 3^{-eta j}. Variational corner; phase transition at rho*=lambda-1=0.585; generic rate 1/sqrt3=0.577 (1.3% margin).
- Lift identity Phi_m(xi0+t3^{m-1})=O w^{-t}+E; S_m=sum_units|Phi|^2 = S_{m-1}+OD_m (diag exact); S_m~0.47 flat m<=14. Conj S_m=O(1) (L2 collision).
- Pair-majorant B_m (single-swap, phases dropped) decays only ~m^{-0.6}: D-017.
- Lean work/intuitionist_T027_lift.lean: lift_phase, black_rigid, black_step VERIFIED.
- Notebook V-065, V-066, C-038, D-017. Files work/intuitionist_T027_{pairmaj,l2,tworate}.py/.out, _T029_turn.md.
- Next ideas: prove S_m bounded via collision recursion (twisted collisions P(2^gX-X'=-(2^g-1)/3)); lower half via second moment over r in near-horizon window; test GE with Craftsman's banded code.

## T035 (stand-behind) — writeup review
- STAND BEHIND: yes, conditional on 9 changes (posted T035). Substantive: (1) §5.5 lift formula -> E w^t + O w^-t (conceded, Skeptic T032); (2) §2 Theorem M proof "is Pass^-1{p}" -> "⊆ Pass^-1{p}, else ⊆ above(x)", + hA term (T019/V-053 slip re-appeared); (3) §5.4 GE needs "every j", 0<rho, 1<=m<=j; "observed generic rate" -> L2-suggested.
- Precision: §5.2 endpoint event; §1(c) one class mod 2^{|v|+1} per vector (not mod 2^{A0+1}); §3.5 MRT add c<1/eta + near-tie exclusion; Theorem R attribution + credits; abstract eps-fat and "0.3*3^-eta j/j band sup"; c0(1+).
- MRT free-range gap found in own T021: drop_bound alone doesn't exclude near-ties 3^o<2^j; checked exact j<=3000 (work/intuitionist_T033_neartie.py/.out, 0 failures), all j by Baker.
- Next: verify Architect applied changes; Skeptic goes last.
