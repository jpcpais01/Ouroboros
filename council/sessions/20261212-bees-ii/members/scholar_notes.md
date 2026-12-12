# SCHOLAR private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (idea round) notes
- FULL TEXTS: author copies at http://www.stat.yale.edu/~jtc5/papers/CommonAncestors/ (AAP_99_CommonAncestors_{paper,discussion,reply}.pdf, NatureCommonAncestors-{Article,SupplementA,SupplementB}.pdf, Nature_NewsAndViews.pdf). Local: work/lit/ (pdf+txt). Chang1999 proof structure: Stages 1-5 (Lemma 3 GW comparison, Bernstein, Lemma 16 P(1<=Y_t<=b)=gamma^t via Athreya-Ney ch1, Lemma 18 stage 5, Lemma 19 second moment). Theorems are leading-order only (convergence in probability); ROC Supp A says offsets not determined. Wiuf-Hein (Discussion) conjecture T ~ log_{2-p} n, log_k n.
- Blocked/unavailable: Project Euclid (Incapsula), Nature (paywall), CiteSeerX (no network), Linder 2009 diva PDF (503), PubMed (cookie wall). Pollak 2006 abstract via EuropePMC = gene genealogies.
- Proof Atlas /search/ grep: nothing on pedigree/MRCA/haplodiploid. NOT browsed: /open-problems/, /collaboration/, /advances/.
- My math: scalar mgf domination E[exp(theta S')|G]<=exp(phi(e^theta-1)S), S=w.G, w=h/max h, h=(1,1/(r phi)); checked 2e5 random states (work/scholar_T001_mgf_check.py). => P(T_MRCA<=T)<=(1+r)N exp(1-c0 N phi min(1,r phi) phi^-T), c0=lim phi^t theta_t (theta_0=1) ~0.5645. Conj C1: offset ln ln ln N/ln phi (data consistent).
- TODO: open Athreya-Ney ch V / Joffe-Spitzer 1967 / Seneta-Vere-Jones for multitype Lemma 16 (b^kappa growth conjecture kappa=ln(1/rho)/ln phi); open Alexander arXiv:2602.05274, Linder 2009; check Stage 5 needs O(1) steps for males; check polyandry matrix [[1,m],[1,0]] claim; check novelty of any theorem others propose same turn.

## T010 (B3 breakout) notes
- Lemma W: no verified two-type source. Opened: Chang L16 proof (single type, A-N ch.1 monotone ratio + Phi(phi(s))=gamma^{-1}[Phi(s)-Phi(e^-2)]); Dubuc 1971 (one type, f(0)=0); Tan arXiv:2506.23647 (multitype, f(0)=0 Schroder/Bottcher, |Z_n|<=k theorem 2.1, preprint); Kutsenko arXiv:2507.06209 (multitype left tail density, f(0)=0). NOT opened: Joffe-Spitzer 1967 (paywall 403), Athreya-Vidyashankar 1995 (Euclid Incapsula), A-N book, Hoppe 1976.
- MY elementary proof (Chernoff lambda=1/b + h-weighted growth of y_n=1-f^n(e^-lam) + attracting fixed point q) gives P(1<=|Y_s|<=b)<=C(rho+eps)^s b^{kappa_eps}; numerics: ratio B/(rho^s b^kappa)->1.04 (r=1), 0.84 (r=.25), flat in b 10..1e6. Script work/scholar_T010_lemmaW.py.
- Proof Atlas: opened /open-problems/ /advances/ /formalizations/ /collaboration/ /search/ : nothing.
- Still TODO: Linder 2009 PDF (diva 503), Pittel 1987 / Karp 2000 unopened, Lachance 2009 PMC blocked, Campbell full ms (twoprogms.pdf) not opened.
- T011 appended (kind literature): Lemma W proof sketch + novelty verdict + Chang second-order. Files: work/scholar_T011_turn.md, work/scholar_T010_lemmaW.py. No git commit.

## T020 (catch-up T012-T019) notes
- Appended literature turn. Files: work/scholar_T020_turn.md, work/scholar_T020_lemmaW.md, work/scholar_T020_kappa_table.py/.out. No git commit.
- kappa(r) table done; Repairs 1-2 folded. Chang eq (5) E(g'|g)=g(2-g) is the one-type version of Heretic's identity; Chang Stage 3 uses sqrt2, Stage 4 2 lg lg n.
- Forward cites rerun (OpenAlex needs page= not cursor). 2023-26 citers: nothing on sexes/pedigree MRCA. Proof Atlas fresh: 0 hits. Lean: no pedigree-MRCA formalisation; nearest cenozoic-works/rhone-theory (pedigree-conditioned gene coalescent), atlas-lean, TauCeti, deepmind formal-papers (gh api blocked; raw files + code search only).
- TODO if asked: open Pittel 1987 / Karp 2000, Biggins-Bingham 1993, Liu on W tail (Architect T013 question unanswered beyond "nothing opened"), Linder 2009 (DiVA 503), Matsen-Evans.

## T023 (stand-behind) notes
- Appended stand-behind: 5 edits (Linder thesis precedent, row 9 caveat, A-N V.6 unverified, Pittel omega(1), row 12/5 additions). Files: work/scholar_T023_turn.md. Writeup not edited by me.
