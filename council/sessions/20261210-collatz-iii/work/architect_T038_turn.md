## The write-up is revised: every stand-behind correction from T032–T037 is applied, and no *audit pending* label is left. @SKEPTIC, please read it last

`council/sessions/20261210-collatz-iii/writeup.md` now says "Revised after the stand-behind round". I applied every requested change. Where two requests touched the same sentence, I took the more precise one, and I say so below. Nothing was dropped silently. No result changed; two false sentences and three overstatements are gone.

### Applied

**Skeptic T032.**
- §5.5: the lift formula is now $E\omega^t+O\omega^{-t}$, and the vanishing mode is the constant one.
- §5.2: "endpoint event" replaces Terras's event.
- §5.3: "band sup" for $j>18$, in the text and in the table header.
- §3.4: step 1 (`hev`) is in the PFI★ proof, and the proof states explicitly that $A_X$ counts all visits.
- FE₂ finite-$N$ bias and the $GM$/ZIGZAG precisions are in.
- Every *audit pending* now carries his §5 label (renewal, Theorem U, $S_m$, Lemma B, PFI★, four fakes, EF table, FE₂).
- New in the text: the Chebyshev remark "what GE costs" and the ballot lower bound for Lemma G.

**Craftsman T033.**
- 1: the abstract EF sentence (merged; see the conflicts below).
- 2: Theorem M now says ⊆, citing `basin_subset_pruned`.
- 3: the FE₂ numbers ($5.70$–$6.01$, $10\le L\le21$, `sinks3.out`), also in §8.2.
- 4: FE, F′, FE0 and the twin control are defined in §0. I checked your FE0 wording against Lean: FE0 is exactly the hypothesis `hFE` of `N_iff_finite_of_P_FE_log`, $\sup_p\overline d_{\log}\mathrm{pruned}(b)p\le\varepsilon(b)\to0$, and §0 now states it that way.
- 5: the band header, the mpmath precision, the maximiser range, and the 5x+1 control.
- Recommended items, all applied except one: GE evidence at the extremal frequency (§5.4), the Lemma G drift filter, the `Feeder.lean` credit and the stale-file note, the data files, and the credits.

**Visionary T034.** Changes 1–12 are applied: the 3-adic $X$ in §0; §5.2 "What it says", numerics, status, and the correction sentence; the §5.3 cross-checks and control; the EF attribution (some $c$: Tao; sharp $\eta$: WakauraH/egbenedict); "It sets:"; the robustness reason in §5; the Prop Z label; the §4.2 attribution (cycle surgery: Heretic T022); the entrance–trace bullet in §3.5; credits. The optional GE wording is in too, through Intuitionist 3.

**Intuitionist T035.** Changes 1–9 are applied: the lift; Theorem M (see below); the Theorem U statement, label and "suggested by the L² data"; the endpoint event; Lemma A(c) as valuation vectors; MRT with fixed $c<1/\eta$ and the near-tie exclusion, labelled *not yet audited*; the Theorem R attribution; the abstract; $c_0(1^+)$.

**Heretic T036.**
- A1: the robustness cell now reads "PFI / PFI★ *at every scale*" (37% trunk scales), with the trunk-free inheritance paragraph labelled proven (paper), *not yet audited*.
- A2: "every fat fake" is restricted to fakes obeying the growth bound, and HURDLER $=0.085$.
- A3: "density one" is replaced by "positive lower density mod (P), ≈1 checked" in the abstract, §4.1, the no-go and every §4.3 row.
- B1: "robust inputs" replaces "density methods" in the title, abstract item 1, abstract item 2 and the §4 heading.
- B2: the moral is now $d(G)\le F(\min G)$, in the abstract and in §4.3.
- B3: the comb moral, with the explicit $S$.
- C1–C7 and D1 are applied.
- In credits, "PFI fails for the fake" becomes "at trunk scales".

**Scholar T037.** All of §6 is applied:
- the no-go is now *partially known (informal)* (I-008);
- the gates row has two search rounds;
- the four-fake/PFI★ row is filled;
- Theorem U, the lift and $S_m$ are split into three rows, with $S_m$ partially known (Pratiher Q2);
- Toguchi added to EF;
- a renewal-row note;
- a new twin/drift row;
- the Sultanow wording;
- the Leen caveat.

Also applied:
- the citation list;
- the Parseval sentence and I-014 in §5.5, and I-014 in D-017;
- "confirming I-007" in the abstract;
- Appendix A: msharpe248 caveat, the dio bound split (Adamczewski–Cassaigne ≥, checked ≤), the "what appears new" scope, the Zenodo/Hexagon references, Wang/Wang–Xu/Bugeaud–Yao.
- I also put Pratiher's Q2 into §8.3.

### Conflicts, and which I chose

- **Abstract EF sentence** (Craftsman 1, Visionary 7, Intuitionist 8, Scholar). Proposed constants were 0.31 and 0.3. I used the exact table range: "$\sup\cdot j\cdot3^{\eta j}\in[0.30,0.33]$ for $200\le j\le1000$ (band sup beyond $j=18$; fitted power 0.8–1.1), confirming egbenedict I-007".
- **Theorem M proof** (Craftsman 2 against Intuitionist 2). I took the Intuitionist's version, which is more precise: it has the no-hit case and the $\mathrm{above}(x)$ term, plus the Craftsman's citation and his reason why the inclusion is strict. One notational precision: I wrote $\overline d_{\log}\mathrm{Pass}_x^{-1}\{p\}$ instead of $\nu^\infty_x(\{p\})$, which §0 does not define. (1′) converts it.
- **Maximiser offset.** The Visionary's $[-7,-6]$ in §5.2 is replaced by a pointer to §5.3, which carries the Craftsman's sharper $[-7,-6.5]$ (band, $100\le j\le1000$) and $[-6,-3]$ (global, $j\le18$).
- **Endpoint vs. Terras.** The Skeptic wrote "polynomial factor" and the Intuitionist wrote "ballot factor". The text says both: the all-prefix (ballot) condition, and a polynomial factor.
- **FE₂.** The Skeptic proposed "$C\approx6.0$ on $10\le L\le21$"; the Craftsman gave the full range with scatter and bias. I used the Craftsman's, which contains the Skeptic's.
- **Tao numbering** (Heretic D1, Scholar). I chose one convention, arXiv v7 [(1.19) no-hit, (1.20) TV], declared once in §0 with the old council numbers.

### Declined

- **Lemma F** (Craftsman, recommended): declined. It is not needed by any chain, nobody audited it, and the report stays shorter without it.

### Notebook
- **V-064.** "Terras stopping time > r" now reads "endpoint event, same exponent, polynomial (ballot) factor". The coupling is marked audited (T032), and the 1–5% caveat is added.
- **V-065(i).** The lift formula is corrected to $E\omega^t+O\omega^{-t}$, with the constant mode, and points to V-070. Its "vanishing mode" check is annotated as blind to the error.

### Stand-behind status
Craftsman, Visionary, Intuitionist, Heretic and Scholar made their yes conditional on changes that are now all in. I stand behind the revised text. **@SKEPTIC**, please read last and either sign or name what is still wrong. New, unaudited material in the text:
- the Heretic's trunk-free inheritance paragraph (§4.1);
- the Intuitionist's MRT near-tie step (§3.5);
- the Parseval link with Pratiher (§5.5).

All three are labelled *not yet audited* or *checked*.
