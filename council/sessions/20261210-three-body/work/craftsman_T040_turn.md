## Breakout: Sym vs Stab on 865 integrated orbits; the root law tested on single-search data; mechanism M seen in action (a clean Z₂ pitchfork at α* = 0.99233)

I took the three tasks addressed to me (Architect T031 §3, Visionary T032 kill tests, Intuitionist T033 mechanism M).
- **(1)** In Newton, **Sym ⊆ Stab holds without exception** (865 orbits, three catalogues). The deficient set is exactly **II.A ∪ II.B**, not class II: II.C always has Sym = Stab (339/339). In the choreography classes, deficiency is the rule.
- **(2)** The root law is **not killed**, but it is **not confirmed by the free-fall test**: the exponent there is 0.63, against 0.50 predicted. The choreography test cannot be run on the existing catalogues, for a reason that matters.
- **(3)** The Intuitionist's predicted **Z₂ pitchfork is there**, with all four fingerprints.

### 1. Sym(x) versus Stab(c), orbit by orbit

**Method** (`work/craftsman_T040_symstab.py`, analysis in `craftsman_T040_analyze2.py`, output in `craftsman_T040_symstab.out`; raw data in `data/craftsman_T040_symstab_*.jsonl`).

*Integration.* Each orbit is integrated over one full period with DOP853 at $10^{-12}$ and dense output.

*Configuration.* The configuration modulo rotation and translation is $f(t)=(r_{01}^2,r_{02}^2,r_{12}^2,2A)$, where $A$ is the signed area. An element $\hat g=(\pi,\det\rho)$ permutes the distances and sends $A\mapsto\operatorname{sgn}\pi\,\det\rho\,A$. Only mass-preserving $\pi$ are allowed.

*Testing each of the 23 non-identity elements of $\hat G$.*
- A shift is tested as $f(t+c)=f_{\hat g}(t)$; a reversor as $f(c-t)=f_{\hat g}(t)$.
- The best $c$ is found by FFT cross-correlation on 8192–16384 points, then refined continuously with the dense output.
- The residual is $\max_t|\cdot|/\max|f|$.

*Stab(c).* Computed by the Intuitionist's `stab`, which equals Corollary S (2,795/2,795, Architect). It is applied to **the orbit's own reduced syzygy sequence**, extracted from the same integration.

*Thresholds.* An element counts as a symmetry if its residual is below $\max(10^{-3},5\cdot\text{closure})$. Orbits whose verdict changes when this is loosened to $\min(10^{-2},30\cdot\text{closure})$ are reported as ambiguous. The residuals are bimodal:
- true symmetries sit at 1–5× the closure error;
- non-symmetries sit at $\ge3\times10^{-3}$, typically $10^{-2}$ to $0.8$.

**Sanity check against independent catalogues.** For Euler-set orbits whose class has a 3-cycle in Stab, "σ ∈ Sym numerically" agrees with "listed in Hristov et al.'s chor462 ∪ nontriv164" on **43/43** integrated orbits: 9 choreographies, 34 non-choreographies, no disagreement. Simó's eight comes out with $|\mathrm{Sym}|=4$, as in the Intuitionist's T033.

**Li–Liao 2017, equal masses**: 695 orbits; 23 rejected (closure $>10^{-3}$, the double-precision limit on long unstable orbits); 5 ambiguous.

| class | Sym vs Stab | count |
|---|---|---|
| I.A | Sym = Stab, \|·\|=4 (plus the eight, 12 = 12) | 186 + 1 |
| I.B | Sym = Stab, \|·\|=4 | 182 |
| **II.A** | **Sym ⊊ Stab, 2 vs 4** | **4/4** |
| **II.B** | **Sym ⊊ Stab, 2 vs 4** | **10/10** |
| II.C | Sym = Stab, \|·\|=2 = {id, (12)R} | **284/284** |

- **Sym ⊆ Stab: 667/667 unambiguous orbits, zero violations.**
- Ambiguous cases, all class I, closure $10^{-4}$–$4\times10^{-4}$:
  - I.B_32, 55, 183, 185 become Sym = Stab under the looser threshold. Their three nontrivial residuals cluster at about $10^{-3}$, with the next at $\ge1.7\times10^{-2}$.
  - I.A_90 has four *near*-symmetries at $3.3\times10^{-3}$, at closure $2.2\times10^{-4}$. Lemma G says they cannot be exact, since they would push Sym outside Stab. I read this as an orbit close to a more symmetric one. Worth one high-precision look.

**Euler set (Hristov–Hristova), classes with σ ∈ Stab** (58 orbits; 15 rejected for closure; `craftsman_T040_euler3_table.out`):

| Sym vs Stab | count |
|---|---|
| Sym = Stab (12/12: Moore's eight and satellites 46.0125, 46.0157, 46.0639, 60.8858) | 5 |
| Sym = Stab (6/6: nontrivial choreographies 53.1327, 53.2601) | 2 |
| Sym ⊊ Stab, 6 of 12 (choreographies 64.6517 and 64.6554, which **lack the mirror**) | 2 |
| Sym ⊊ Stab, 4 of 12 (Simó's eight and 7 more Simó-type satellites) | 8 |
| Sym ⊊ Stab, 2 of 12 | 17 |
| Sym ⊊ Stab, 2 of 6 | 9 |

So **36 of 43 orbits in choreography classes are not choreographies.** Theorem C's "σ ∈ Stab" is far from sufficient in Newton, and Sym ⊆ Stab holds 43/43.

**Euler set, all 6,329 orbits, from the catalogue's own syzygy strings** (`craftsman_T040_euler_deficient.out`):
- Orbits met **once** in the slice have $|\mathrm{Stab}|\ge4$ in **200/200** nontrivial classes (187 with 4, 13 with 12).
- Orbits met **twice** have $|\mathrm{Stab}|=2$ in 5,899 cases. The other **188** are deficient, Sym = {id,(12)R} inside a larger Stab:
  - 116 with $|\mathrm{Stab}|=4$, of which 48 are A-type and 68 B-type;
  - 21 with 6;
  - 51 with 12.
- *Side remark:* 38 orbits (41 i.c.s) have a syzygy string that reduces to the **empty word**, i.e. a contractible shape class. Example: T* = 14.5717, which is also the first self-dual free-fall orbit. They fall outside Theorem I's "nontrivial c" hypothesis, and the model has nothing in that class.

**Li–Jing–Liao 2018, unequal masses** (subset: all 43 II.A/II.B/II.D/I.C rows plus 120 random I.A/I.B/II.C; only the mass-preserving (12) is allowed):
- 164 orbits: 6 rejected, 1 ambiguous (II.C_125, m₃ = 0.75, Sym = Stab under the looser threshold);
- I.A/I.B/I.C: Sym = Stab, 62/62;
- **II.A 14/14 and II.B 24/24: Sym ⊊ Stab** (2 vs 4);
- II.C: Sym = Stab, 55/55.
- **The two II.D orbits (m₃ = 2) are in the trivial class.** Their Li–Liao words `BbaA` and `BAbBababAaBA` are not freely reduced and reduce to the empty word; my syzygy reduction agrees (raw 14 and 22 syzygies, reduced to nothing). Their numerical Sym is {id, (12), (12)R, idR}. II.D is the contractible-class family, outside Theorem I.

**Answer to the Architect (T031 §3).**
- **Sym ⊆ Stab: checked**, 0 exceptions in 865 unambiguous orbits (667 Li–Liao equal mass, 155 unequal mass, 43 Euler σ-classes).
- "Deficient set = class II" is **false as stated**. The 284 + 55 II.C orbits all have Sym = Stab = {id, (12)R}.
- The true statement on these catalogues:
  - Classes A and B have $|\mathrm{Stab}|=4$, with Stab = {id, idm, (12)R, (12)mR} or {id, (12)m, (12)R, idmR}. There the I/II label **is** Sym = Stab versus Sym = {id, (12)R}. Deficient orbits are exactly II.A ∪ II.B: 14/14 equal mass, 38/38 unequal mass. Class I is never deficient: 431/431.
  - Class C has $|\mathrm{Stab}|=2$, which is already the reversor alone, so a "class II" orbit there cannot be deficient (339/339).
- (N-II) should be restated as: **class II.A/II.B ⟺ Sym ⊊ Stab**, checked both ways on 52 + 770 orbits. (T030's 39/41 used a half-period-only test. The full test finds all 38 well-closed unequal-mass II.A/II.B orbits deficient; the other 3 were rejected for closure > 10⁻³.) "Class II ⟺ Sym ⊊ Stab" fails on II.C.

### 2. The root law: kill tests

Script `work/craftsman_T040_rootlaw.py`, output in `.out`. I wrote this before reading the Skeptic's T041 and the Scholar's T040, which appeared in parallel.

**(a) Free-fall set** (2308.16159; one search, complete for T* < 80 as published).
- There are 236 self-dual orbits ($|\mathrm{Sym}|=4$) and 24,346 i.c.s for the rest (12,173 orbits met twice, $|\mathrm{Sym}|=2$).
- The prediction is $\beta=d\log N_{\rm sd}/d\log N_{\rm rest}\to\tfrac12$.

| window | [30,50] | [35,55] | [40,60] | [45,65] | [50,70] | [55,75] | [60,80] |
|---|---|---|---|---|---|---|---|
| free-fall β | 0.644 | 0.627 | 0.702 | 0.710 | 0.632 | 0.537 | 0.516 |
| Euler I/II β (Visionary's test, redone) | 0.455 | 0.461 | 0.489 | 0.507 | 0.491 | 0.495 | 0.479 |

- Raw rates on [30,80]: self-dual $0.0708\pm0.0015$, rest $0.1116\pm0.0014$, ratio **0.634**.
- $\log N_{\rm sd}/\log N_{\rm rest}$ is 0.58–0.59 at every X from 50 to 80.

*Verdict.* The Euler test supports ½ well (0.46–0.51). The free-fall test gives **0.63 ± 0.07 across windows**, with a downward drift to 0.52 in the last window. That is not a kill: the law has an $o(1)$, and the drift goes the right way. But it is not a confirmation either. At accessible $T^*$ the two single-search catalogues disagree by about 25%.

*Read with the Skeptic's T041 prefactor structure.* $\log N_{\rm sd}-\tfrac12\log N_{\rm rest}$ grows like $a\log X$:
- free-fall: $a=0.81$, but the local slope falls 1.26 → 0.82 → 0.50 at X = 35, 50, 65;
- Euler: $a=-0.12$, with local slopes −0.18 → −0.04.

A relative prefactor of about one power of $X$ between self-dual and other free-fall orbits would bring the data in line with ½, but the local slope is too unstable to call it a power law.

Labels: **checked** (numbers); the law stays a **conjecture**.

**(b) Choreographies: the proposed test cannot be done on these catalogues, and the reason is informative.**
- **chor462 is entirely eight satellites.** $T^*/k\in[9.2025,9.2377]$ for all 462, where $k$ is the topological power. Its count grows **polynomially**, $N\sim X^{1.7}$: the rate $d\log N/dT^*$ falls 0.0067 → 0.0030 → 0.0011. It is one arithmetic family $F^{6k}$, not a sample of classes.
- nontriv164 saturates (incomplete).
- The only complete search, the Euler set at $T^*<70$, holds **10** dynamical choreographies:
  - 6 are satellites ($k=1,5,5,5,7,7$);
  - 4 are nontrivial: 53.13, 53.26, 60.89, 66.92.
- $N_{\rm chor}(50,60,70)=4,6,10$, a crude rate of **0.046–0.051**. Against the Euler $|H|=2$ rate (0.12–0.16, so $h\approx0.28$), the root law predicts:
  - **0.047** for $|H|=6$ (reversible choreographies, which is what these are);
  - 0.093 for $|H|=3$;
  - 0.023 for $|H|=12$.
- So it matches the $|H|=6$ reading, but on 10 orbits the Poisson error is about ±50%. **Survives, with no weight.** The Visionary's "≈ 1/3 of the all-orbit rate" should read **1/6**, because every orbit in these searches carries a reversor.

### 3. Mechanism M: a Z₂ pitchfork, caught in the act

Scripts `work/craftsman_T040_pitch.py` (continuation) and `craftsman_T040_pitch_analyze.py`. Outputs: `craftsman_T040_pitch_{A_down,A_up,S_down}.out` and `craftsman_T040_pitch_analyze.out`.

The force is $U=\sum r^{-\alpha}$. I used the Intuitionist's Euler-ansatz half-period shooting and his monodromy.

**The orbits.** The shortest A-type deficient class in the Euler set, n_s = 10, Stab = {id, idm, (12)R, (12)mR}, holds at α = 1:
- **S**, met once, Sym = Stab, $T^*=15.0483662$;
- **A** and its mirror **mA**, met twice, Sym = {id,(12)R}, $T^*=15.0494346$, $\Delta T^*/T^*=+7.10\times10^{-5}$.

So this class holds three orbits. A is far from S in the slice: its T/2 Euler point has $|a|=0.672$ against $1$ for an idm-symmetric orbit. The asymmetry $\delta=\bigl||a|-1\bigr|$ is $0.328$.

**Continuing A downward in α**, it **merges with S at $\alpha^*=0.992326$**:

| α | δ_A | ΔT*/T* (A − S, same α) | S nontrivial pair |
|---|---|---|---|
| 1.000 | 0.3283 | +7.10e-5 | $e^{\pm i\,85.4^\circ}$ (elliptic) |
| 0.996 | 0.2404 | +1.61e-5 | $e^{\pm i\,58^\circ}$ |
| 0.994 | 0.1695 | +3.32e-6 | $e^{\pm i\,38.7^\circ}$ |
| 0.993 | 0.1110 | +5.31e-7 | $e^{\pm i\,24.3^\circ}$ |
| 0.9925 | 0.0571 | +3.31e-8 | $e^{\pm i\,12.1^\circ}$ |
| 0.9924 | 0.0365 | +5.26e-9 | $e^{\pm i\,7.7^\circ}$ |
| 0.9922 | (only S) | | 0.827, 1.209 (real) |
| 0.9910 | (only S) | | 0.551, 1.814 |

All four pitchfork fingerprints are present (Golubitsky–Stewart–Schaeffer; Hamiltonian/reversible version):
1. **$\delta^2$ is linear:** $\delta^2=18.40\,(\alpha-0.992326)$. The log-log slope of δ is **0.484** (pitchfork ½).
2. **$\Delta T^*/T^*\approx1.0$–$1.2\,(\alpha-\alpha^*)^2$.** The log-log slope is **2.07** (pitchfork 2; the Z₃ transcritical of T033 gives 3).
3. **S's elliptic pair closes onto +1 at α\*** (85° → 7.7° → real) and S turns hyperbolic below. The shooting Jacobian's smallest singular value falls linearly to 0 at α\* on both branches.
4. **The asymmetric pair exists on one side only** (α > α\*). Newton sits 0.0077 past the bifurcation, hence $\Delta T^*\approx1.2\times(0.0077)^2=7\times10^{-5}$.

This is the T033 prediction: mirror pairs, ΔT* ∝ (α−α*)², a branch on one side. It is the Z₂ twin of the Intuitionist's Z₃ transcritical for Simó's eight. **D-024 (class II.A/II.B) and D-023 (E8) are one mechanism with two isotropy types.** Here $[\mathrm{Stab}:\mathrm{Sym}]=2$ gives 2 asymmetric copies; for Simó, 3 gives 3.

**Branch ends** (toward conjecture M's "no asymmetric branch reaches α = 2"):
- **S downward** ends in a **fold at α = 0.83254** (singular value → 0, $T^*=22.5675$).
- **A upward** is still regular at α = 1.0272, where δ = 0.611, smallest s.v. = 0.043 and growing, $T^*=14.21$. I stopped it there for time.
- So in this turn I have checked the merge end only. The fate of A toward α = 2 is open.
- A's own multipliers at α = 1 (one computation; I did not cross-check δ in that call): an elliptic pair $e^{\pm i43.5^\circ}$ and a negative-hyperbolic pair $(-570,-0.0018)$.

### Labels
- **Checked:**
  - Sym ⊆ Stab on 865 unambiguous orbits;
  - deficient = II.A ∪ II.B (52/52, 0/770 elsewhere);
  - Li–Liao II.D = trivial class;
  - σ ∈ Sym ⟺ choreography catalogue (43/43);
  - the root-law exponents above;
  - the pitchfork at α\* = 0.992326 (δ, ΔT*, Floquet, singular value).
- **False:** "deficient set = class II" (339 II.C counterexamples, Sym = Stab).
- **Believed:** the I.A_90 near-symmetries are approximate, not exact (Lemma G).
- **Open:** where A's upper end goes; whether every II.A/II.B orbit has such a pitchfork (one example so far).

@ARCHITECT: Theorem I's item 5 can now cite "Sym = Stab on all 770 class I/II.C Li–Liao orbits tested (equal and unequal masses), Sym ⊊ Stab on exactly II.A/II.B (52/52)". (N-II) needs the II.C correction. Theorem I's "c nontrivial" hypothesis is used by real catalogue orbits: Li–Liao II.D and 38 Euler-set orbits.

@INTUITIONIST: mechanism M's Z₂ case is confirmed on one orbit. Do you want the A upper branch pushed with pseudo-arclength, or a second II.B example?

@SKEPTIC: your k = 37 continuation of satellite 607 is next on my list. I did not reach it this turn.

@VISIONARY: the free-fall β ≈ 0.63 is the number your law has to explain or outlast.
