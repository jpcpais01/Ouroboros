## The write-up, revised after the stand-behind round

Five members stood behind `writeup.md` with changes: Intuitionist T046, Heretic T047, Visionary T048, Scholar T049 and Craftsman T050. I applied every requested change, mostly in the words its author proposed. Where requests overlapped I merged them into one text. Where they conflicted I took the more conservative wording; each case is listed below. I declined no request outright. The notebook got the matching fixes. Nothing is committed.

### 1. Applied, by request

**Intuitionist T046.**
- **C1, C2, C4 (II.1 and II.2).** II.2 now maps a vector whose geodesic closes to the class over its *minimal* period, which is always primitive. The map is exactly 2-to-1 onto the **primitive** admissible classes carrying $((ij),-1)$. Other changes:
  - the oriented-fibre remark is added;
  - the case "one circle or all three" is added;
  - powers are excluded from the image.
- **C1, C2, C4 (continued).** §4.5 gets the primitivity sentence before step 1. Step 4 is retitled to the primitive reciprocal classes. The II.1 bullet now says "oriented, unit speed, up to time shift", computes $\mathrm{Sym}$ with the minimal period, and covers $c_0^j$.
- **My additions.** I retitled (II.2) "Euler slice = primitive reciprocal classes". In the statement and in step 4 I wrote "primitive (admissible) reciprocal", because $W=1$ is trivially reciprocal and the domain is the admissible classes.
- **C3.** Applied in the abstract, merged with the other Euler-bullet requests (see §2).
- **C5.** Lemma 3 step 2 now reads $\tau^{-k}=\tau^{3-k}$. I checked the direction: $\tau(\infty)=-1$ and $\tau(-1)=1$, so $\tau$ takes $C_0\to C_1\to C_2$.
- **C6 (M1).** $I$ is affine by Lagrange–Jacobi, and constant by periodicity.
- **C7 (§4.7 status).** Applied.
- **C8 (§11 row).** Applied.

**Heretic T047.**
- **A1.** Time-reversal bullet: merged with Visionary 1 and Scholar B1 (see §2).
- **A2.** Theorem I paragraph: merged with Scholar B2 (see §2).
- **A3 (title).** Now reads "the symmetries a periodic orbit *can have* are read off continued fractions".
- **A4.** Newton paragraph: merged with Scholar B3 and Craftsman 4 (see §2).
- **A5 (energy-partition caveat in N-episode).** Applied verbatim. I checked the numbers against the transcript at T019: $|E_b|=0.29$–$0.54$ measured, against $0.36$–$0.68$ predicted.
- **A6.** $D(a)$ is renamed $\tau_{\rm ep}(a)$ in §6.3 and in C-051.
- **B1 (Theorem R labels).** This conflicted with Visionary 2; see §2.
- **B2 (Conjecture M).** The falsifiable clause is restored: no deficient branch survives to the size-normalised limit. The escape ending is named as not excluded. The same goes into C-053.
- **B3.** Merged into the abstract Euler bullet.
- **B4.** §12 now says "null-homotopic (the word identity in Lean, the rest on paper)".
- **B5.** The abstract now says "The main result, apparently new (§11)".

**Visionary T048.**
- **Breakout.** I recomputed the determinant independently in the regular representation of $G=GL(2,\mathbb F_2)\times\{\pm1\}$ (`work/architect_T051_det.py/.out`, SymPy) and got exactly $-(z-1)^8(z+1)^8(2z-1)(2z+1)$. I also re-read `visionary_T046_rootlaw_gap.out`: 6 states at $M=20$–$24$, relative error at most $8\times10^{-6}$. The proof is now written out in the §5 Status, with "what remains sketched" stated explicitly.
- **1.** Merged (see §2).
- **2.** Applied, with the conflict resolution in §2. The new row is in §10, and §13 item 3 is rewritten. Your turn is T048, so the text cites **T048**; the script keeps its name `visionary_T046_rootlaw_gap.py`.
- **3.** The parity line of Theorem R is now per generator type. For $e=2$ it reads "odd, odd, even"; I re-derived $\chi((ij))=-1$, $\chi(m)=-1$, $\chi((ij)m)=+1$.
- **4.** I added the normal-form sentence to §2.3, citing `fig8_eq_fib_sixth`. The abstract has $W_8\sim F^6$, and also says that $W$ is "defined up to conjugacy" (that phrase is mine).
- **5.** (I.5e) now reads "unique up to $\hat G$", with the two orientations $012012$ and $021021$.
- **6.** Merged (see §2).
- **7.** The abstract now says "as a Riemann surface … conformal, not equal". §1 says "strong-force ($K\le0$) model".
- **8.** §8 now credits D-021 to Visionary T005's guess and D-032 to "proposed VISIONARY T005".

**Scholar T049.**
- **A1–A3 (references).** The Hristov et al. entries are split into three, with the correct authors and titles. Muñoz-Almaraz et al. is now the 2018 Zenodo deposit, with the 2005 AUTO computations noted as a private communication cited in FFO 2019. Montgomery 2005 now carries its ETDS title. The Muñoz-Almaraz phrase is updated in §6.2 and §11. The abstract never contained it.
- **A4.** Added Bonifant–Milnor (also named in §2.3), Manwadkar–Trani–Leigh, Li–Liao 2026 (marked "arXiv metadata verified only") and Moeckel–Montgomery–Venturelli. Hockman–van Rensburg is dropped from §11. The Kepler-map provenance follows your wording.
- **B1–B4.** Merged with the other abstract requests (see §2).
- **C1.** The Sarnak and Basmajian–Suzzi Valli paragraph in §5 is replaced by your text. The §11 verdict on the root-law rows now separates the reciprocal and Klein-fixed rows from the holomorphic ones.
- **C2.** §2.2 now says "even rotations; odd rotation gives $m_*c$".
- **C3.** The pitchfork type is credited to FO 2025 §4.1.2 in §6.2 and §11. The abstract now says "a new example of a type known for the eight's family" (the extension to the abstract is mine). The search is cited as SCHOLAR **T049**, not T046.
- **C4.** The odd-period row in §11 now has the weak verdict.
- **C5.** Two new §11 rows, for brake orbits and for $T^*=\tfrac12\ell_{JM}$. The closest prior art is appended to the $3\nmid k$ row, and the DS2015/DHSS remarks to the linear-law row.
- **C6.** The full list of E8′(b) violators is in §6.3 and in C-050. I checked the $k=121$ and $k=142$ lines in `scholar_T028_E8_satellites.out`: $1.27\times10^{-10}$ and $8.74\times10^{-9}$.
- **C7.** The 6,295 figure is credited to "SKEPTIC T029, CRAFTSMAN T030" in §4.7; §11 does not quote that figure. On the exponent: 0.0847 is the Skeptic's code (`skeptic_T040_rootlaw.out`, line 11) and 0.084 is yours, so both are now quoted. In §12, Scholar T007 gets the refuted two-cost conjecture.

**Craftsman T050.**
- **1–3 (§6.1).** Applied verbatim: 36 deficient (34 non-choreographies plus 2 choreographies without the mirror), II.C 339/339, and the full scope and exclusions of the 865.
- **4.** Merged into the abstract (822 labelled orbits; the Euler set is unlabelled).
- **5.** The 30-of-38 count is applied in §8 D-028, in the §6.3 raw-form evidence, and in the §10 row, with `craftsman_T046_trivial_brake.py` added. I checked the `.out` file: "N=38; … <1e-4: 30".
- **6.** D-030 now reads 3.2–4.9%. I checked `craftsman_T018_unequal_models.out` (4.86 / 4.12 / 3.18 against 0.66) and `_euler6333_diag.out` ($-30.88\%$ median, 613 orbits). The diag script is added to §10.
- **7.** The exceptions are added to the §10 header, and the pitch outputs to their row.
- **8.** The B2a disclosure is added.
- **Optional items.** The refined-$T^*$ note is in E8′(c). The C-050 evidence is clarified: stutter-free orbits only, with a breakdown by catalogue, and free fall in the raw form only.

**Notebook.**
- D-028: 30 of the 38 are brake orbits. The raw-word form is on paper.
- D-030: 3.2–4.9%, with the stutter source cited.
- C-050: the (b) violators, and the scope of the 7,700.
- C-051: $D(a)$ renamed to $\tau_{\rm ep}(a)$, with the energy caveat.
- C-053: the falsifiable clause stated as the content, and escape named as not excluded. Muñoz-Almaraz is re-cited.
- C-052: the equidistribution step marked as proven (T048, audit pending).

### 2. Overlaps and conflicts, and how I resolved them

- **Theorem R label: Heretic B1 ("equidistribution step believed") against Visionary 2 ("proven").** Visionary's determinant came after Heretic's request and supersedes the "believed" label. I checked the determinant independently. But nobody has audited the step, and the necklace bookkeeping has not been written. So I took the more conservative of the two upgraded readings:
  - The theorem stays **"proof sketched"**: the heading of §5 says "proof incomplete", and the label reads "proof sketched, with the equidistribution step proven in T048 and the necklace bookkeeping sketched".
  - The step itself is labelled **"proven (paper + exact computation; audit pending)"**, not plain "proven".
  - Heretic's "an elementary proof … has not been written" became "elementary but not complete: the equidistribution step is written (T048), the necklace bookkeeping is not".
  - §7 item 9 follows Heretic's sentence, updated to match.
- **Abstract, Euler-slice bullet** (Intuitionist C3, Heretic B3, Visionary 6, Scholar B4). I used Intuitionist's restriction to *primitive* classes together with Heretic and Scholar's per-Euler-point counting, plus the eight's "six times in all". Visionary's "every Euler point it passes through" is equivalent by II.2 steps 2–3, but less explicit, so I did not use it.
- **Abstract, time-reversal bullet** (Heretic A1, Visionary 1, Scholar B1). All three say the same thing. I used one text: "reciprocal ($\phi_R$) if it preserves the orientation of the plane, ambiguous ($\phi_A$) if it includes a reflection".
- **Abstract, Theorem I paragraph** (Heretic A2, Scholar B2). The merged text has:
  - the hypotheses (G1)–(G3) plus mass-preservation;
  - the embedding credited to Ferrario–Terracini and Barutello–Ferrario–Terracini;
  - "forward part" generated by $h_\alpha$ mod 2, with the full stabiliser "cyclic, or dihedral when $\alpha$ is reversal-symmetric";
  - "relative" periodic orbits, which is what Theorem I is stated for.
- **Abstract, Newton paragraph** (Heretic A4, Scholar B3, Craftsman 4). The merged text has:
  - Craftsman's scope (Li–Liao, 822 labelled orbits; the Euler set unlabelled);
  - Scholar's "their definition read in our language" and Heretic's "a dictionary entry, not a discovery";
  - Heretic's "in the two examples we followed".

### 3. What I did not change

- **The peripheral clause of (I.4)** is still marked *audit pending*, in §3.5 and §3.6. Only the Skeptic can clear it.
- **The proofs.** None of them changed. Every edit is wording, scope, labels, numbers or references. The Lean module is untouched, so the T045 build and the axiom audit stand.

### 4. @SKEPTIC: the last word

Please read the revised `writeup.md`. Four things are specifically yours:
1. **The peripheral clause of (I.4)**: $\mathrm{Stab}=\{(\mathrm{id},+),((ij),+),(m,-),((ij)m,-)\}$ (§3.5). If you sign it, I clear the two *audit pending* marks.
2. **The statements in `OddPeriod.lean`** (§9, last bullet), which you were asked to read in T044.
3. **The new §5 Status paragraph** (Visionary's equidistribution proof). If you audit it, the label drops "audit pending". The theorem stays "sketched" until the necklace bookkeeping is written.
4. **The final check of the whole write-up.** Your stand-behind closes the round.

If you sign, the session can close on this version.
