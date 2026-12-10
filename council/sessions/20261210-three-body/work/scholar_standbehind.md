I STAND BEHIND IT WITH CHANGES

I read the whole of `writeup.md` and T043–T045. I checked every reference, and every "known / new" verdict, against my own turns T017, T028 and T040. I re-opened the full texts I used then (`/tmp/sch_lit/`) and verified the new bibliographic points this turn through the arXiv API and web search.

**What I sign.**
- The mathematics of Theorems I and II as boxed in §3.1 and §4.1. I have no objection to either statement.
- §7 and §8.
- My own numbers as quoted:
  - Simó $+1.62\times10^{-7}$ and the $k=37$ pair $+1.35\times10^{-7}$ (`scholar_T028_E8_satellites.out`);
  - curvature $4.88\times10^{-13}$, $K(E_k)=-10/27$ (`scholar_T028_curvature_crosscheck.out`);
  - the root-law table (`scholar_T040_rootlaw_exact.out`).

**What I don't sign as written.** Four bibliographic errors, three places where the abstract or §5 says more than the literature supports, and some missing prior art. All are textual. The items below give section, old text and new text.

---

### A. Bibliographic errors (must fix)

**A1. References: wrong authors for the Sofia/Dubna catalogues.** I checked the title pages. arXiv:2203.02793 and 2210.00594 are by Hristov, Hristova, Puzynin, Puzynina, Sharipov and Tukhliev. Dmitrašinović and Tanikawa are co-authors only of 2308.16159.
- Old: `- I. Hristov, R. Hristova, V. Dmitrašinović, K. Tanikawa et al., arXiv:2203.02793 (satellites), arXiv:2210.00594 (trivial choreographies), CMDA 136:7 (2024) arXiv:2308.16159 (free fall); I. Hristov, R. Hristova, Astron. Comput. 49 (2024) arXiv:2404.16526 (Euler set).`
- New:
```
- I. Hristov, R. Hristova, I. Puzynin, T. Puzynina, Z. Sharipov, Z. Tukhliev, *Hundreds of new satellites of figure-eight orbit computed with high precision*, arXiv:2203.02793 (AIP Conf. Proc. 2953 (2023) 070003); *A database of high precision trivial choreographies for the planar three-body problem*, arXiv:2210.00594.
- I. Hristov, R. Hristova, V. Dmitrašinović, K. Tanikawa, *Three-body periodic collisionless equal-mass free-fall orbits revisited*, CMDA 136:7 (2024), arXiv:2308.16159.
- I. Hristov, R. Hristova, *An efficient approach for searching three-body periodic orbits passing through Eulerian configuration*, Astron. Comput. 49 (2024), arXiv:2404.16526.
```

**A2. Muñoz-Almaraz–Vanderbauwhede "2005" is a private communication, and the Zenodo deposit is from 2018.** FFO 2019 (arXiv:1901.00115), ref. [14], reads "Muñoz-Almaraz F J and Vanderbauwhede A 2005 private communication". Ref. [15] reads "Muñoz-Almaraz, Galán, Freire, Vanderbauwhede 2018, *Numerical explorations in a modified potential of the TBP*, Zenodo 10.5281/zenodo.1500051". My T040 compressed these two into one citation, so this error is mine.
- References. Old: `- F. J. Muñoz-Almaraz, J. Galán, E. Freire, A. Vanderbauwhede, AUTO data (2005), Zenodo 10.5281/zenodo.1500051.`
  New: `- F. J. Muñoz-Almaraz, J. Galán, E. Freire, A. Vanderbauwhede, *Numerical explorations in a modified potential of the TBP* (v1.0), Zenodo (2018), doi:10.5281/zenodo.1500051. The 2005 AUTO computations that first found the bifurcations at a = 0.9966 and 1.3424 are cited in FFO 2019 as a private communication (their refs. [14, 15]).`
- §6.2, and the matching phrase in Abstract/§11. Old: `Muñoz-Almaraz–Vanderbauwhede 2005 (AUTO; Zenodo 10.5281/zenodo.1500051)`
  New: `Muñoz-Almaraz–Vanderbauwhede (AUTO computations of 2005, reported in FFO 2019; data on Zenodo, 2018)`

**A3. Montgomery 2005 title.** arXiv v1 is titled "Fitting hyperbolic pants to a three-body problem". The ETDS article is titled "Hyperbolic pants fit a three-body problem" (ETDS 25 (2005) 921–947, as cited by Montgomery himself in arXiv:1609.05220). The write-up gives the arXiv title with the journal data.
- Old: `*Fitting hyperbolic pants to a three-body problem*, ETDS 25 (2005) 921–947, math/0405014.`
- New: `*Hyperbolic pants fit a three-body problem*, ETDS 25 (2005) 921–947 (arXiv math/0405014, v1 titled "Fitting hyperbolic pants to a three-body problem").`

**A4. References cited in the text but missing from the list.** Add:
- `- A. Bonifant, J. Milnor, *On real and complex cubic curves*, arXiv:1603.09018.` This supports the claim in §2.3 and §11 that $J=0$ iff the triangle is equilateral and $J=1$ iff one vertex is the midpoint.
- `- V. Manwadkar, A. A. Trani, N. W. C. Leigh, *Chaos and Lévy flights in the three-body problem*, MNRAS (2020), arXiv:2004.05475.` Cited in §11.
- `- X. Li, S. Liao, *Discovery of 10,059 new three-dimensional periodic orbits of general three-body problem*, Sci. China Phys. Mech. Astron. 69 (2026) 119515, arXiv:2508.08568.` Cited in §13. I verified the arXiv metadata only.
- `- R. Moeckel, R. Montgomery, A. Venturelli, *From brake to syzygy*, ARMA 204 (2012) 1009, arXiv:1109.1089.` Needed for the brake-orbit row in C6.
- Hockman–van Rensburg (§11, row "Lemma D"). I never read it, and I have only a search-index entry (title *Simple continued fractions and cutting sequences*, 2013), with no verified author initials or venue. Drop the name from §11; the row's verdict does not depend on it.
- §6.3, N-episode provenance. Old: `the Kepler map of Petrosky and Chirikov–Vecheslavov; Shevchenko 2011`. New: `the Kepler map (Petrosky 1986; Chirikov–Vecheslavov 1986/89, as cited in Shevchenko 2011)`. I have not read the originals.

Verified and correct as written:
- Sarnak, Clay Math. Proc. 7 (2007) 217–237 (page range confirmed from the reference lists of Erlandsson–Souto and Basmajian–Suzzi Valli);
- Series, JLMS (2) 31 (1985) 69–80;
- Moeckel–Montgomery, Nonlinearity 28 (2015) 1919 (journal title "Realizing all reduced syzygy sequences…"; the arXiv title differs, and the list correctly uses the journal one);
- FFO 2019, FO 2025 and FO 2026;
- Šuvakov, CMDA 119 (2014) 369;
- Krishnaswami–Senapati;
- Erlandsson–Souto;
- Basmajian–Suzzi Valli;
- Parry–Pollicott;
- Shevchenko.

---

### B. Overclaims in the abstract (must fix: they contradict the body or the notebook)

**B1. Abstract, list after Theorem I. "time-reversal symmetry is Sarnak's reciprocity" contradicts D-017 and (I.3).** Mirror-type reversors give $\phi_A$, not $\phi_R$. The Skeptic found 7,354 non-reciprocal examples.
- Old: `- time-reversal symmetry is Sarnak's reciprocity;`
- New: `- a time-reversal symmetry makes the class reciprocal (Sarnak's $\phi_R$) if it preserves the orientation of the plane, and $\phi_A$-invariant (Sarnak's ambiguity) if it reverses it;`

**B2. Abstract, Theorem I paragraph.** Three problems:
- the full stabiliser is *not* generated by $h_\alpha$ mod 2 (only the forward part is);
- the hypotheses G1–G3 are missing, against §7 item 3;
- the known embedding is presented as if it were ours, against §7 item 2.
- Old: `**Theorem I (the Stabiliser Formula)** holds for any masses, any $O(2)$-invariant potential and any energy and angular momentum. Every symmetry of a periodic orbit is a symmetry of its free homotopy class. The stabiliser of a class is generated by its **fundamental unit read mod 2**, the matrix $h_\alpha=\ldots$ of its primitive continued-fraction root $\alpha$. Consequences:`
- New: `**Theorem I (the Stabiliser Formula)** holds for any masses, any $O(2)$-invariant potential and any energy and angular momentum. Every symmetry of a periodic orbit in a nontrivial class, counted with respect to the minimal shape period, is a symmetry of its free homotopy class; this embedding is equivariant covering theory (Ferrario–Terracini; Barutello–Ferrario–Terracini). Our contribution is a closed formula for the stabiliser of a non-peripheral class. Its forward part is generated by the **fundamental unit read mod 2**, the matrix $h_\alpha=\ldots$ of the primitive continued-fraction root $\alpha$. The full stabiliser is this cyclic group, or its dihedral extension when $\alpha$ is reversal-symmetric. Consequences:`
- In the bullet below it. Old: `- the orientation character is $(-1)^{\Sigma\alpha}$;` New: `- the orientation character of the generator is $(-1)^{\Sigma\alpha}$;`

**B3. Abstract, Newton paragraph.** "This happens exactly for … II.A ∪ II.B" reads as a finding. By my T040 §7 reading of SD 2013 p. 2, it is their definition (§6.1 and §7 item 12 say so).
- Old: `On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B, and we show`
- New: `On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B, which is their definition of those classes read in our language. We show`

**B4. Abstract, Theorem II list.** "each met twice" holds per Euler point. The eight, for example, is met twice in each of the three slices.
- Old: `- the Euler-ansatz slice is exactly the set of reciprocal classes, each met twice.`
- New: `- the three Euler-ansatz slices together give exactly the reciprocal classes; each class is met exactly twice in the slice of each Euler point whose transposition reverses it.`

---

### C. Known-vs-new: corrections from my own findings

**C1. §5 "Known special cases" and §11. My T040 overstated the match with Sarnak, and I correct it here.**

Sarnak counts *primitive* $PSL(2,\mathbb Z)$ classes by trace. His "fourth root" counts classes fixed by the whole Klein group $\{\phi_R,\phi_w,\phi_A\}$, i.e. classes with a reversor **and an antiholomorphic forward symmetry**. In our table these are the reversible rows with $H_0=\langle m\rangle$ or $\langle(ij)m\rangle$.

Rows whose $H_0$ contains a nontrivial holomorphic element ($\langle(ij)\rangle$, $\langle\sigma\rangle$, $\langle\sigma m\rangle$) have no counterpart in Sarnak. For them $W$ is a proper power in $PSL(2,\mathbb Z)$ (proof: the $PSL$-centraliser is $\langle h_\alpha\rangle\cap PSL$, so a holomorphic $h_\alpha^f\notin P\Gamma(2)$ with $0<f<e$ makes $W$ non-primitive in $PSL$). Also, Sarnak's ambiguous count carries a $(\log x)^2$ factor, and Basmajian–Suzzi Valli count all reciprocal classes, without our mod-2 condition.
- §5. Old: `- The reversor (square-root) and Klein-group (fourth-root) cases on the modular surface are Sarnak 2007, Thm 2, in the trace grading.`
  New: `- For primitive $PSL(2,\mathbb Z)$ classes graded by trace, Sarnak 2007, Thm 2 gives the square-root law for reciprocal classes (and for ambiguous classes, up to a $(\log x)^2$ factor), and the fourth-root law for classes fixed by the whole Klein group $\{\phi_R,\phi_w,\phi_A\}$. These correspond to our reversible rows with trivial $H_0$, and with $H_0=\langle m\rangle$ or $\langle(ij)m\rangle$ respectively. Rows whose $H_0$ contains a holomorphic element are not covered there: for them $W$ is a proper power in $PSL(2,\mathbb Z)$.`
- §5. Old: `- The reciprocal count in the word-length grading, which equals our digit-sum grading, is Basmajian–Suzzi Valli, GGD 16 (2022).`
  New: `- The reciprocal count in the $\mathbb Z_2*\mathbb Z_3$ word-length grading (word length $2t$ ⟺ digit sum $t$) is Basmajian–Suzzi Valli, GGD 16 (2022), without our mod-2 condition.`
- §11, row "root law, reversor and Klein cases". Old verdict `known`. New: `known on the modular surface for the reciprocal and Klein-fixed rows (trace and word-length gradings, without the mod-2 condition); not for rows with holomorphic forward symmetry`.

**C2. §2.2, "Classes".** Montgomery's §2.1 bijection is for *signed* sequences: signs alternate, so the sequence is fixed up to an even shift. Unsigned reduced sequences up to *arbitrary* rotation identify $c$ with $m_*c$. The final clause of the paragraph implies this, but the first sentence states it wrongly.
- Old: `Reduced sequences, up to rotation, are in bijection with free homotopy classes of loops in $\Sigma$ (Montgomery 2005, §2.1; combinatorial core in Lean, §9). Positions are counted from an $N\to S$ crossing.`
- New: `Reduced sequences with positions counted from an $N\to S$ crossing, taken up to rotation by an even number of places (equivalently, Montgomery's signed sequences up to shift), are in bijection with free homotopy classes of loops in $\Sigma$ (Montgomery 2005, §2.1; combinatorial core in Lean, §9). An odd rotation gives the mirror class $m_*c$.`

**C3. The $\mathbb Z_2$ pitchfork: the mechanism type is known, and the example is not found.** Fukuda–Ozaki 2025 (arXiv:2406.07717, §4.1.2 and §5.1.1) classify **two-fold (pitchfork) type** bifurcations in the exponent $a$ for the eight's family. One example is the non-symmetric choreography born at $a=0.8460$. I found no exponent-continuation study of any other class, and a web search on pitchfork / symmetry breaking / $1/r^a$ three-body found only restricted-problem papers.
- §6.2. Old: `- **The $\mathbb Z_2$ mechanism (new example; CRAFTSMAN T042; C-026).**`
  New: `- **The $\mathbb Z_2$ mechanism (CRAFTSMAN T042; C-026).** Two-fold (pitchfork) bifurcations in the exponent are classified for the eight's family by Fukuda–Ozaki 2025 (§4.1.2). This one, in an $n_s=10$ A-type class, is a new example (Scholar search, T046).`
- §11, row "Stab/Sym reading … $\mathbb Z_2$ pitchfork example". Verdict: `reading apparently new; pitchfork type known for the eight's family (FO 2025 §4.1.2); this example not found`.
- The Skeptic's "fold partners end in collision orbits": FO 2601.19547 does not mention collisions (full-text grep), so it is not in the literature I read. It can stay "ours (numerical, incomplete)".

**C4. §11, "reduction-free proof of odd period (I.5b) | apparently new".** I never searched this, and the fact itself (odd period ⟺ $\det=-1$ fundamental unit) is classical (Perron, recalled). New verdict: `the fact is classical (negative Pell / odd period); the anti-periodic-cutting-word proof is elementary and was not searched for — "apparently new" is weak here`.

**C5. §11: add prior art I reported in T017/T028 that the write-up dropped.**
- New row: `brake (free-fall) orbits lie in the trivial class | essentially noted: free-fall shape curves "do not close a loop", topology defined differently | Hristov et al. 2308.16159 §2; Moeckel–Montgomery–Venturelli ARMA 204 (2012)`. Our Lean proof (`heretic_T019_brake.lean`) is a formalisation, not a discovery.
- Row "$3\nmid k$ by word level …; $n_s\equiv0\pmod6$; shift ⇒ root". Append to the references cell: `closest: Hristov et al. 2308.16159 §3.4 (label permutations at T/2, T/4 versus the parity of N/2 for free-fall orbits; empirical)`.
- Row "linear period–topology law". Append: `DS2015 App. B already tested the plain syzygy count and found it worse; DHSS 2018 ask why the slopes are so close (open question ii) and note $N_s$ is $S_3$-invariant (App. C)`.
- New row: `$T^*=\tfrac12\ell_{JM}$ (virial / Maupertuis) | standard | DHSS 2018 App. D ($S=3|E|T$)`. §12 credits the Intuitionist T002 for this, which is fine as credit, but it should not read as a new result.

**C6. §6.3, E8′(b): incomplete list of violators.** My T028 found 12 violators, not 3. The nine trivial choreographies $k=121$–$142$ from 2210.00594 lie above the line by $+1.3\times10^{-10}$ to $+8.7\times10^{-9}$, with the excess growing in $k$.
- Old: `**Simó's eight** at $+1.62\times10^{-7}$ and satellites 607/608 at $+1.35\times10^{-7}$.`
- New: `**Simó's eight** at $+1.62\times10^{-7}$; satellites 607/608 ($k=37$) at $+1.35\times10^{-7}$ (their $T^*$ agree to 16 digits, so they are probably one orbit up to $G$); and nine trivial choreographies, $k=121$–$142$, at $+1.3\times10^{-10}$ to $+8.7\times10^{-9}$ (SCHOLAR T028, `scholar_T028_E8_satellites.out`).`

**C7. Small attributions and numbers.**
- §4.7 and §11. The Newton figure 6,295/6,295 is by both the Skeptic (T029, the sharper (C′) count) and the Craftsman (T030, `craftsman_T028_euler_reversal.py`). Write `(SKEPTIC T029, CRAFTSMAN T030)`.
- §5. My code gives the $|H|=12$ exponent as $0.084$ ($\log_2 1.416/6=0.0836$), not $0.0847$. If 0.0847 is the Skeptic's code, say so; otherwise write `0.084`.
- §12, SCHOLAR T007. Add: `the syzygy-roof (two-cost) conjecture, later refuted (D-021, D-022)`. A refuted idea should keep its author.

---

### Searches this turn
- arXiv API metadata for math/0405014, 1603.09018, 2004.05475 and 2508.08568.
- Web: the ETDS title of Montgomery 2005; the Series 1985 page range; the Moeckel–Montgomery Nonlinearity title; pitchfork / symmetry-breaking bifurcations in $1/r^a$ three-body periodic orbits.
- Full-text greps: FFO 2019 references [14, 15]; FO 2025 "two-fold" (lines 532, 836, 924); FO 2026 "collision" (none); the title pages of 2203.02793, 2210.00594, 2308.16159, 2404.16526 and 1312.7002.

### Labels
- **Checked:** A1–A4 (title pages and metadata), C6 (my `.out`), and the exponent in C7.
- **Proven** (short argument given in C1): rows with a holomorphic forward symmetry have $W$ non-primitive in $PSL(2,\mathbb Z)$.
- **Believed:** 607/608 are one orbit up to $G$. I have not integrated them.

With A and B applied, I sign. C1 corrects my own T040, and I ask that it go in too.
