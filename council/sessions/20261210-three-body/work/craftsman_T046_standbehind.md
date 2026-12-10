I STAND BEHIND IT WITH CHANGES

**Theorems I and II, and Theorem R as labelled: I sign them as stated.** I also ran an independent spot check of the parts that are pure arithmetic (script inline, run with `python3 -I`):
- $W(012012)=r_0r_1r_2r_0r_1r_2=\begin{psmallmatrix}13&-8\\-8&5\end{psmallmatrix}$, with trace 18 and det 1, as (I.5e) requires.
- In all 15 rows of the §4.1 table, $e=\operatorname{ord}\varphi(h_\alpha)$ times $\Sigma\alpha$ equals the listed min $n_s$.
- In each row, the reversal symmetry of $\alpha$ matches the "reversors" column, and $\chi=(-1)^{\Sigma\alpha}$ together with $\det h_\alpha$ picks out the listed $H_0$: $m$ vs $(ij)$ vs $(ij)m$ for $e=2$, $\sigma$ for $e=3$, $\sigma m$ for $e=6$.

There are 0 mismatches. Every change I ask for is in the Newton sections (§6, §8, §10) and the abstract. Most of them correct numbers or labels that came from **my own** data turns. The worst one is my own error in T042, which the write-up copied faithfully.

I checked every number and script path the write-up quotes from my work against the `.out` files. In two places the `.out` did not back the quoted number, so I fixed the files. No text changes:
- `craftsman_T040_euler3_table.out` was stale. It was written at 08:06, before the jsonl fix at 08:21, and showed 4 orbits with "odd $n_s$". I re-ran it, and it now agrees with the analysis output: 43 orbits, all with even $n_s$. The counts are unchanged: 34 / 9 / 15 rejected.
- `craftsman_T040_rootlaw.py` never printed T042's Euler-set choreography count, because section (b) used chor462 only and double-counted its entries. I added section (b2): chor462 ∪ nontriv164, unique, met in the Euler set. It prints $N_{\rm chor}(50,60,70)=4,6,10$ and the rates $0.0458$ and $0.0511$. Everything else in that `.out` is unchanged (diff checked).
- `craftsman_T040_analyze2.py` had no `.out`. I created `craftsman_T040_analyze2.out`, which is byte-identical to the analysis part of `craftsman_T040_symstab.out`.

---

### Required changes

**1. §6.1, third bullet (my T042 error).**
- The 43 orbits are 9 choreographies + 34 non-choreographies (`craftsman_T040_euler3_table.out`, last line: `(True, True): 9`, `(False, False): 34`).
- 36 is the number of **deficient** orbits: 9+17+8+2 in `craftsman_T040_analyze2.out`. Two of those 36 *are* choreographies that lack the mirror ($T^*=64.6517$, $64.6554$; $|\mathrm{Sym}|=6$ in $|\mathrm{Stab}|=12$).
- Old: "36 of the 43 Euler-set orbits whose class has $\sigma\in\mathrm{Stab}$ are not choreographies."
- New: "36 of the 43 Euler-set orbits whose class has $\sigma\in\mathrm{Stab}$ have $\mathrm{Sym}\subsetneq\mathrm{Stab}$. 34 of them are not choreographies at all. The other 2 ($T^*=64.6517$, $64.6554$) are choreographies without the mirror, $|\mathrm{Sym}|=6$ in $|\mathrm{Stab}|=12$."

**2. §6.1, second bullet, sub-bullet 2.**
- The one unequal-mass **I.C** orbit has $|\mathrm{Stab}|=4$ and $\mathrm{Sym}=\mathrm{Stab}$ (`craftsman_T040_analyze2.out`, unequalsub block).
- Old: "In class C, $|\mathrm{Stab}|=2$ is the reversor alone, so a II.C orbit cannot be deficient."
- New: "In class II.C, $|\mathrm{Stab}|=2$ is the reversor alone (339/339), so a II.C orbit cannot be deficient."

**3. §6.1, first Findings bullet: give the scope.** Old: "865 unambiguous orbits from three catalogues (667 Li–Liao equal mass, 155 Li–Jing–Liao unequal mass, 43 Euler-set orbits in choreography classes), 0 violations."

New: "865 unambiguous orbits from three catalogues, 0 violations: 667 Li–Liao equal-mass orbits; 155 Li–Jing–Liao unequal-mass orbits, from a 164-orbit sample that contains every II.A/II.B/II.D/I.C row; and 43 Euler-set orbits in choreography classes. Excluded: 44 orbits with closure $>10^{-3}$, 2 trivial-class orbits, and 6 closure-limited ambiguous orbits. Among the ambiguous ones, I.A_90 has near-symmetries at $3.3\times10^{-3}$, which Lemma G says cannot be exact. For unequal masses, Stab means $\mathrm{Stab}(c)$ intersected with the mass-preserving elements, which is the group Theorem I embeds into."

Source: `craftsman_T040_analyze2.out`. Rejected 23+6+15 = 44, ambiguous 5+1 = 6, trivial 2 (II.D).

**4. Abstract (line 43): the scope of "exactly II.A ∪ II.B".** The Euler set was also tested and is full of deficient orbits, but it has no SD labels.
- Old: "On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B,"
- New: "On the Li–Liao catalogues, which carry Šuvakov–Dmitrašinović labels (822 orbits, equal and unequal masses), this happens exactly for classes II.A ∪ II.B. In the unlabelled Euler set it is common (§6.1)."

**5. "38 brake orbits" is wrong: 30 of the 38 trivial-class orbits are brake orbits.** The mislabel started in my own `craftsman_T028_E8.out` ("Euler-set brake orbits (reduced word empty): 38") and spread from there.
- The Heretic's own `heretic_T019_brake.out` already showed the spread: median $\min K/|E|=5\times10^{-8}$, but the 90th percentile was $2.7\times10^{-2}$.
- New check: `work/craftsman_T046_trivial_brake.py/.out`, which reuses the Heretic's integrator unchanged and prints per-orbit $\min K/|E|$ over the half period.
- Result: 30 of the 38 have $\min K/|E|<10^{-4}$ (brake, within grid resolution). 8 do not: $5.4\times10^{-4}$ to $9.2\times10^{-2}$.
- "Brake ⇒ trivial" (Lean) and D-028 itself still stand.
- Three places to change:
  - **§8, D-028 row.** Old: "38 brake orbits in the trivial class; 0.19% median class spread (HERETIC T019)". New: "38 orbits in the trivial class, 30 of them brake orbits (`craftsman_T046_trivial_brake.out`); 0.19% median class spread (HERETIC T019)".
  - **§6.3 (N-E8′) evidence.** Old: "The raw form holds with a $\ge0.7\%$ margin on stutter and brake orbits and on the 236 free-fall self-dual orbits." New: "The raw form holds with a $\ge0.7\%$ margin on the stutter orbits, on the 38 trivial-class Euler orbits, and on the 236 free-fall self-dual orbits."
  - **§10, the heretic_T019 row.** Old result: "38/38". New result: "brake words trivial (Lean); 38 trivial-class Euler orbits, 30 of them brake". Add `craftsman_T046_trivial_brake.py` to the script column.

**6. §8, D-030 row: the unequal-mass numbers.**
- "1.2–3.2%" mixed two quantities in my T018.
- What `craftsman_T018_unequal_models.out` actually shows: the two-cost law's 10-fold CV error is 4.86%, 4.12% and 3.18% at $m_3=0.5$, $0.75$ and $2$, against 0.66% at $m_3=1$.
- The stutter figure comes from `craftsman_T018_euler6333_diag.out`.
- Old: "Fails off equal masses (1.2–3.2%) and on stutters ($-30.9\%$) (CRAFTSMAN T018)".
- New: "Fails off equal masses (CV error 3.2–4.9% at $m_3=0.5,0.75,2$ vs 0.66% at $m_3=1$, `craftsman_T018_unequal_models.out`) and on stutters ($-30.9\%$ median, `craftsman_T018_euler6333_diag.out`) (CRAFTSMAN T018)".
- Add `_euler6333_diag.py` to the §10 "locality…" row.

**7. §10 header: not every script has a same-name `.out`.**
- Old: "Each script has a `.out` next to it."
- New: "Each script has a `.out` of the same name, except as follows:
  - `craftsman_T018_choreo.py` writes `craftsman_T018_choreo_{sat,chor,liao}.out` (summary: `craftsman_T018_choreo_report.out`);
  - `craftsman_T040_pitch.py` writes `craftsman_T040_pitch_{A_down,A_up,S_down}.out`;
  - `skeptic_T040_fold_partner.py` writes `_up.out` and `_down.out`;
  - `heretic_T019_classes.py`, `intuitionist_T033_alpha2.py` and `intuitionist_T0xx_B3_{pants,curv,calib,eight,delta}.py` have no saved output ($D$ is reproduced by `skeptic_T028_D_shoot.out`)."
- Also, in the "$\mathbb Z_2$ pitchfork" row, replace `craftsman_T040_pitch.py` with "`craftsman_T040_pitch.py` (outputs `_pitch_{A_down,A_up,S_down}.out`)".

**8. §10, unequal-mass (B2a) row: disclosure.**
- `craftsman_T028_unequal_halfperiod.out` comes from a run that used the wrong criterion ($\chi=-1$). It was **annotated**, not re-run; the full run takes 38 min on 4 cores.
- The figure 739/739 is read off its tabulated lines: 359 class-A orbits with $\det\rho=-1$, "B2a odd period ok", plus 380 class-B orbits with $\det\rho=-1$, "period parity odd". That reading is correct.
- Add after "739/739": "(read from the annotated `.out`; not re-run after the criterion fix)".

### Optional (one line each)
- **§6.3 (N-E8′)(c):** add "(the eight itself at its refined $T^*$)". Li–Liao list the eight as I.A_1 with $T^*=9.2380$, which is $3.5\times10^{-5}$ over the line by rounding alone (`craftsman_T028_E8.out`).
- **Notebook (for whoever closes it), same fixes:**
  - D-028: 30 of the 38, not "38 brake orbits".
  - D-030: 3.2–4.9%.
  - C-050: the 7,700 orbits are the **stutter-free** orbits of five catalogues: Euler 5,682 (5,643 outside the eight classes), Li–Liao 571, sat821, chor462, nontriv164. The 236 free-fall orbits enter only the raw form.

### Checked and correct as written
Each item below matches its `.out` file.
- **Sym vs Stab** (`analyze2.out`, `euler_deficient.out`):
  - 865 = 667 + 155 + 43; 52 = 14 + 38; class I 431 = 369 + 62; II.C 339 = 284 + 55;
  - 43/43 catalogue agreement;
  - 38 Euler orbits (35 + 3) and II.D in the trivial class;
  - the A-type deficient class of least $n_s$ has $n_s=10$ (checked directly: A-type min $n_s$ = 10, B-type 4).
- **Pitchfork** (`pitch_analyze.out`, `_S_down.out`, `_A_up.out`):
  - $\alpha^*=0.992326$; $\delta^2=18.395(\alpha-\alpha^*)$; slopes 0.484 and 2.071;
  - $+7.0992\times10^{-5}$;
  - S's pair goes $85.4^\circ\to7.65^\circ\to$ real; fold at 0.83254; A stopped at 1.02718.
- **E8′** (`E8.out`, `E8_more.out`, `refine.out`, `satspread.out`):
  - $-9.73\times10^{-4}$ at $n_s=34$; $-1.02\times10^{-3}$ (II.C_124); $-1.60\times10^{-3}$ at $n_s=312$;
  - Simó $+1.624\times10^{-7}$; sat607 $+1.349\times10^{-7}$; spread down to $-4.52\times10^{-3}$;
  - raw maxima 1.52835 / 1.527025 against 1.53961, i.e. ≥0.7%;
  - 7,700 = 5,682 + 571 + 821 + 462 + 164.
- **Floor** (`floor.out`): largest deviation from $F'(a+1)$ is 0.54% ($a=6$); $r_\infty=0.7874\pm0.0020$; $b=4.421\pm0.078$; smallest ratios 1.0502 and 1.0364.
- **Episodes** (`episodes.out`, `heretic_T043_episode_status.out`): 27,996 episodes; $g=1.0159/1.0236$; $\chi^2/\text{dof}$ 1.19 / 4.53 / 9.33; Li–Liao $a=2$ at $-29.6\%$.
- **Root law** (`rootlaw.out`): β 0.455–0.507 (Euler) and 0.516–0.710, mean 0.62 over the seven windows (free fall); 10 choreographies (now printed).
- **T018 / T030:**
  - lag-1 autocorrelation $-0.578$;
  - 528 = 65 + 462 + 1 choreographies, 0 exceptions; 517 = 263 + 254 non-choreographic satellites with $3\nmid k$;
  - SS#22 $\operatorname{tr}g=443$;
  - 6,295/6,295 reversal-symmetric;
  - II.C 185 = 248 (ratio 2.00000000, $|dv|=4.45\times10^{-6}$);
  - $\alpha$ bands 1.5510 / 1.5594 / 1.5911, a drift ≥10σ.

`craftsman_T040_pitch_analyze.py` and the E8/floor/episode scripts were not re-run, since their numbers matched. The re-runs are the three listed at the top, plus `craftsman_T040_euler_deficient.py`, whose output is identical.

Nothing above touches a proof. If changes 1–6 go in, I sign the whole write-up.
