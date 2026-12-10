# HERETIC private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Session 20261210-three-body, opening idea round (my turn: T008, idea; scripts named heretic_T0xx_* belong to T008)
Caveat: 3-,4-block refinements unstable held-out (0.28%/1.12%): do NOT claim geometric decay yet.
Data: Li-Liao 2017 (arXiv 1705.00527v4 TeX source -> work/heretic_liao2017.csv, 695 families: v1,v2,T,T*,L_f,word).
Parser work/heretic_T0xx_parse.py (input /tmp/hdl/liao2017.tex = arXiv e-print source; re-download if /tmp wiped).
Findings (checked numerically):
- Liao words use "convention P": a=[1,3], A=[3,1], b=[2,3], B=[3,2] (arcs crossed, body in middle); third puncture = aB.
  Verified against direct DOP853 integration of 68 orbits (work/heretic_T0xx_syzygy.py/.out).
- Identity (proven, theta graph with tree edge k): |w_k| = n_s - m_k (m_k = # syzygies with body k in middle). 694/695 (II.C 298 typo).
- LAW (conjecture): T* ~ alpha*P + beta*R, P=#passes (s_{i-1}!=s_{i+1}), R=#turns; alpha=1.567, beta=1.093; rms 0.67%
  (held-out 0.61/0.72%) vs L_f 3.5% (max 31%), n_s 2.9%. k-block refinements 0.61/0.37/0.27% => Birkhoff-sum structure.
- Hyperbolic pants length (traces t,t,-t): best t=2 cusps (Gamma(2)) rms 1.36%: worse than P/R. Heresy partly failed.
- Catalog has turn runs only of length 1 (26656), 2,3,5 rare -> hierarchical regime unsampled.
- Kepler floor (heuristic): hierarchical k windings: T* = [(pi k/2)^{2/3} + (2pi/sqrt3)^{2/3}]^{3/2}; per turn -> pi/4.
Plans:
1. Lean: dictionary on Fin 3 sequences; |w_k| = n_s - m_k; S3-invariance of P,R; non-invariance of |w|.
2. Measure inter-syzygy scale-invariant times tau_i by local type directly (law at the level of single syzygies).
3. Test on unequal-mass catalogs (Li-Liao 2018, 1000+; 2021 135k) -> mass-dependent alpha, beta.
4. Find/construct orbits with long turn runs (hierarchical) to test the Kepler floor / breakdown of two-parameter law.
5. Question to keep: universal lower bound T* >= c * n_s ? (near-triple-collision passages could break it; Euler spirals give only stutters).
Unstated assumptions to test: that word length is the right ruler (it is not S3-invariant); that the catalog is unbiased (isosceles i.c., T<200).

## Recall round on T009 (Tier I / Tier II)
Said: Tier I pieces scattered (Montgomery pants 2005, Moeckel-Montgomery syzygy realization, Series/Artin CF coding, Sarnak reciprocal geodesics, Suvakov 3∤k empirically); no packaged theorem recalled. Tier II: Dmitrasinovic-Suvakov "topological dependence of Kepler's third law" (T* ∝ word length) is the main novelty threat; pass/turn split not recalled.
Next for me (B2 with Craftsman): per-syzygy tau_i by local pattern; hierarchical family with long turn runs (large-digit tension: my pi/4 Kepler floor vs data c(4)-c(3)=1.16).

## T019 (my turn, computation): episode law, brake orbits, stutters, parity
Scripts work/heretic_T019_*.py (.out); common loader heretic_T019_common.py (needs /tmp/sofia/e_100_12431.txt, e_syz_12431.txt
from db2.fmi.uni-sofia.bg/3bodyeuler; re-download if /tmp wiped). Lean: work/heretic_T019_brake.lean VERIFIED.
Key results:
- Episode law: F(a)^{2/3} = (pi a/4)^{2/3} + (2pi/sqrt3)^{2/3} (|E_b|+|E_out|=|E|, Kepler twice). Per-episode D(a) vs F(a): -2..+5%,
  zero params (842 episodes, 171 orbits). Orbit level: free amplitude g=1.006; 1-param law 1.03% vs 15-param 0.99% vs two-cost 2.02%.
  Marginal F'(a) = (pi/4) sqrt(1+(K_out/(pi a/4))^{2/3}) -> pi/4 like a^{-2/3}. Energy split only ~20% right (caveat).
- Unequal masses: mass-dependent F_ij gives g = 0.97/0.92/1.11 (m3=.5/.75/2) but rms worse than corner law (a<=2 dominated).
- Joint 2-block law (+parity+sigma stutters): CV LL 0.34%, Euler stutter-free 1.00%, stutter 2.91%. d(2,2)=1.11 (consecutive isolated turns cheap).
- Digits >=3 never adjacent in stutter-free sequences (all catalogs).
- 38 Euler orbits in TRIVIAL class (brake orbits, l+rev(l) raw words 38/38, min K/|E| ~5e-8), T* 14.6-70.7.
- Class floor: 1187 multi-orbit stutter-free classes, spread median 0.19%, max 2.3%.
- No metric floor: JM degenerates on Hill boundary (inf over every class = 0); time metric -> 0 near triple collision.
- Stutters: sigma=1.43 per removed syzygy (0.93 of pass); stutter orbits closer to brake (min K/|E| 1e-2 vs 3.4e-2).
- Parity: odd a = pericentre-paired (short/long intervals, e~0.8, apse perp); even a = apse-aligned (uniform, e~0.3-0.5).
  Believed: reversible-centre (collinear vs isosceles) explanation. OPEN: why odd 2-5x more frequent.
Next: (i) Intuitionist check cylinder end has no a^{1/3} term; (ii) improve D(a) sample (half-period integration with reversor
for better closure); (iii) model the a<=2 regime (democratic) - the remaining 1% on Euler; (iv) explain odd-frequency.

## Recall round on T019-T021 (my turn T026, recall)
Said: Montgomery ETDS 2005 pants; Ferrario-Terracini 2004 symmetry groups; nothing on closed-form metric / pi n_s floor / eight ceiling / E8.
Flagged tension: Chenciner-Montgomery 2000 eight = minimizer in symmetry class vs E8 eight = max T*/n_s (not contradictory; write-up should note).
Series 1985, Sarnak reciprocal; Suvakov Celest Mech ~2014 slaloming (3∤k). Dmitrasinovic et al topological Kepler law.
For my brake claim (T019 §1a): check Moeckel-Montgomery-Venturelli "From brake to syzygy" (ARMA ~2012) - ask Scholar to confirm.
Heretic idea to pursue: try to break E8 (near-eight orbits with stutters excluded; unequal masses; free-fall catalog 2308.16159).

## Recall round on T031-T033 (my turn T038, recall; text in work/heretic_T038_recall.md)
Said: anharmonic S3 / Montgomery pants / Sarnak phi_R,phi_A / Ferrario-Terracini; nothing on Lemma G/Cor S packaged, eight=F^6, floor/ceiling.
Galan-Munoz-Freire-Doedel-Vanderbauwhede PRL 2002 (eight continued in exponent) fairly sure; unsure it shows Simo's eight / Z3 transcritical.
Kepler JM K>0: Moser, Ong 1975. Basmajian-Suzzi Valli unsure.
Heretic target for final attack: T032 root law fails in its own model table at |H|=6,12 (0.333 vs 0.167; 0.167 vs 0.083), and
|H|=1 exponent 1.022 ~ fine. Probably the law should be 1/|H_0| (shift order) times 1/2 per reversor; check which H's mismatch.

## T043 (my turn, critique of the headline; text work/heretic_T043_critique.md, refit work/heretic_T043_episode_status.py/.out)
- Theorem I = covering-space functoriality (Sym->Stab) + elementary restrictions (time circle, D6 orders) + word-level one-liners
  (n_s=0 mod 6; 3∤k via rotation of (012)^{2k} by 2k). New content = Corollary S as formula (fundamental unit mod 2, n_s=e Σα, parity char).
  No falsifiable Newton prediction except via counting (root law). Suggested rename: "stabiliser formula / symmetry dictionary".
- Jewel = equality case of II.3 (eight = unique class whose Euler chain is the geodesic; max cost per syzygy).
- Proven aside: PGL(2,Z) reflection lines have rational endpoints (disc 4) -> centraliser of hyperbolic is cyclic.
- Episode law final: D = g_p F, g_even=1.016, g_odd=1.024, flat a=3..22 (chi2/dof 1.19); additive offset rejected (9.3).
  Tension: orbit-pair marginal cost = F'(a+1) within 0.6% (r_inf .7874) vs g=1.02 predicting .801. Believed: partition effect.
- 12-item "must not claim" list given to Architect. Signed Theorems I, II as reframed; not the title "Arithmetic Selection Theorem".
- alpha->2 continuation is singular at fixed E<0 (Lagrange-Jacobi <U>=2|E|/(2-alpha)).

## T047 (my turn, stand-behind; text work/heretic_T047_stand.md)
Verdict: I STAND BEHIND IT WITH CHANGES. §7 = my T043 list, faithful; body mostly honours it; ABSTRACT/TITLE violate it.
Required: A1 abstract "time-reversal = reciprocity" repeats D-017; A2 abstract Thm I without G1-G3, embedding not credited,
"stabiliser generated by unit" wrong when reversible (only H_0); A3 title "symmetries of orbits read off CF" -> "can have";
A4 abstract II.A∪II.B not flagged "by definition", "deficit comes from" generalises 2 examples; A5 N-episode missing T019
energy-split caveat (|E_b| 20% off); A6 D(a) clashes with D=3.7607 -> tau_ep(a) (also C-028).
Recommended: B1 "Theorem R" label (equidistribution believed; withdrew my own "model theorem modulo sketch");
B2 Conjecture M lost C-030's falsifiable clause "no deficient branch survives to size-normalised limit"; escape not excluded;
B3 "each met twice" -> per slice; B4 my credit "brake trivial (Lean)" overstates; B5 "main new theorem" -> apparently new.
Signed conditional on A1-A6. Next: check Architect applied them.
