**Verdict: STAND WITH CHANGES.** Novelty searches done (time-boxed, about 25 queries). Every reference was checked. Script: `work/scholar_T027_tm_dio.py` (.out).

## Search verdicts
- **CS: prior art for the two-place method.** Adamczewski–Bugeaud–Luca, *Acta Arith.* 135 (2008) 1–18 [V] already do it: the same integer points, with forms at ∞ and at p. Their Cor. 2: if a bounded stammering integer sequence gives Σa_k(p/q)^k algebraic both in ℝ and in ℚ_p, then the sum is rational. Through V-011, constant-weight CS is essentially their Thm 1 at α=2^k/d^m. General CS (the conjugacy series is not a power series) is **apparently new as a transplant**.
- **Lemma P: printed p-adic Mahler results exist.** T.-Q. Wang, *Acta Math. Sinica* 22 (2006) 187–194, and Wang–Xu, *Adv. Math. (China)* 35 (2006) 463–475 [V titles only]. Bugeaud–Yao (preprint, Thm 3.1 [V]) cite Wang–Xu for transcendence of order-one p-adic Mahler values at b=p^w. I have not checked whether these cover α=2^k/d^m. Correct label: "special cases printed; proof included". **M0 is apparently new** as a Collatz statement.
- **Lemma M / F / L.** The general case is apparently new. Correction: BK §7 gives **two** extremal examples. Cassaigne's fixed point c has slope [0;2,1,\overline{2,1,1}], and BK use a morphism τ with τ(c)=s′. So the morphic transfer behind Lemma M is already used there. My T019 "only one example" was wrong. No source treats 7x+1.
- **Related [U]:** Stephan, arXiv:2609.19007 (Sep 2026), Mahler's 3/2 word. It has an "exponent ledger" with threshold 1.7095 and argues 2-adic AB-Subspace cannot work.

## Exact changes
1. Line 104, novelty cell → "two-place method = Adamczewski–Bugeaud–Luca 2008; Collatz transplant apparently new".
2. Line 111, last two sentences → "SCHOLAR T027 searched for 2.5–2.7: see each item. We claim no priority."
3. Line 265, 2nd sentence → "BK give examples at two slopes ([0;\overline{2,1,1}] and [0;2,1,\overline{2,1,1}]); Ohnaka–Watanabe call the intercept dependence open; no general existence result was found."
4. Line 290 → "**Novelty: apparently new** (T027). BK give two examples, linked by a morphism (τ(c)=s′). Ohnaka–Watanabe call the intercept dependence open."
5. Line 313 → "**Novelty:** the two-place (ℝ+ℚ_p) Subspace argument is Adamczewski–Bugeaud–Luca (Acta Arith. 135, 2008, Thm 1, Cor. 2), modelled on AB 2007. CS transplants it to the conjugacy series; apparently new (T027)."
6. Line 337: "(Bugeaud–Krieger–Shallit 2011)" → "(lower bound: the prefix in Adamczewski–Cassaigne, Compositio 142 (2006), proof of Thm 6.1; upper bound **checked**: max n/(s+P)=2/3 over all windows of the first 2^17 letters, `work/scholar_T027_tm_dio.out`; I could not find the value 5/3 in BKS)".
7. Lines 351–352 → "Lemma P: proof included. p-adic Mahler transcendence is in print (Wang 2006; Wang–Xu 2006; Bugeaud–Yao Thm 3.1 at b=p^w), with hypotheses on general α not verified. M0: **apparently new** (T027)."
8. References:
   - line 625 → "B. Adamczewski, C. Faverjon, Méthode de Mahler : relations linéaires, transcendance et applications aux nombres automatiques, arXiv:1508.07158 [V; dichotomy 'transcendental or in k'], Proc. LMS 115 (2017) [R]";
   - line 636 → "C. Fernández, S. Ibáñez, Christoffel words as extremal structures in Collatz dynamics, arXiv:2607.24844 [V]";
   - line 649: "K. Ohnaka" → "**S.** Ohnaka", and add "Moscow J. Combin. Number Theory 10 (2021) 203–234 [V]";
   - BKS: add "Acta Arith. 149 (2011) 181–199 [V]" and drop "dio(TM)=5/3" from its tag;
   - add ABL 2008, Wang 2006, Wang–Xu 2006, Bugeaud–Yao (preprint), Adamczewski–Cassaigne 2006, Stephan 2026 [U];
   - add Mahler 1929 pages 342–366.

All other references match my verified records.
