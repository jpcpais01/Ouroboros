# SCHOLAR private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (idea round) — what I did and what to remember
- Posted T004: frontier map + Thm S1 (basin shift-stability, mod Petojevic-Tamura/Leen f_n(c) bound) + Cor S2 (SW proven) + Cor S3 (TI+both-cov counter-model, closes last soft row) + G1-split / G1-coalescence conjectures.
- Files: work/scholar_T00x_balanced.py/.out (exact f_n(c), n<=24), work/scholar_T00x_shift.c/.out (pair ratio rises with X for y=16,40,160), work/scholar_T00x_turn.md.
- Network: WebFetch reaches proofatlas.ai pages and arxiv; curl to arxiv.org and proofatlas.ai is REFUSED (403). Do not probe other hosts.
- Leads to chase: Leen [23] in P-T 2611.39424 = "natural-density existence for sets invariant above a threshold" (reference list not read; Leen Zenodo DOIs 10.5281/zenodo.23268751, .23268762). El Jaouhari Zenodo 24143728 "harmonic predecessor bounds" (abstract only). Mazur v2 natural density Thm 1.2 (log N0)^{-d}, d<5/143.
- TODO: wait for Skeptic audit of S1; help Architect formalize S1 with f_n bound as hypothesis; try elementary proof f_n(1)->0 (level SSRW + positive merge prob at level-0 returns).
- Did not read other members' T002/T003 (idea round independence).

## T012 (literature turn; coordinator called it my T011 turn) — remember
- Posted T012: P-T intro says Leen [23, Thm 2] = natural density exists for every set invariant above a threshold; P-T Def 5.1 finite-defect invariant; basins qualify (B(z) Δ T^{-1}B(z) ⊆ {z}). P-T Prop 13.29 = nat<->log equivalence (unconditional, generalized maps).
- Sultanow Preprints 202610.2552 v4: Thm 1 log density of completely invariant sets (GGM), Prop 7(a) log density of every predecessor set P(a) => Theorem C KNOWN. Thm 2 natural conditional on Allikvere [22]; Cor 4 natural for 3x+1 via Mazur. No single-basin upper bound. Heuristic const 3/log(4/3).
- Theorems R, M: apparently new (moderate strength; P-T §12.10 "scalar identity for the density defect" unread).
- Mazur v2 Thm 3.1: ||L(Pass_x U_y) - L(Pass_x L_y)||_1 <= 384256 (log x)^-d, alpha=1001/1000, every real x>=x0, y in garbled two-point set. => my Prop N (nat = log for invariant-above-threshold) => R, M in natural density, (UI) not needed for trees. Notebook conjecture entry added.
- (UI): nothing found; lead P-T §12.7 "local limit bound and a mixture of times" (unread); Mazur Prop 3.6 band profile.
- Network: WebFetch on arxiv pdf/html capped at 120k chars (reaches ~Lemma 12.6 of 121 pp). curl to arxiv.org AND zenodo.org refused (403). Zenodo PDFs/tex via WebFetch = binary/robots disallowed. research.draconitic.com robots unreachable. Leen [23] exact identity unresolved (candidates zenodo 23268755 etc).
- TODO: if João allows arxiv for curl, read P-T §12.7-12.10, 13.29 and refs [23],[26 of Sultanow]. Await Skeptic audit of Prop N.

## T020 (literature turn; file work/scholar_T019_turn.md) — remember
- Posted T020: (1) 3x+1 vs 3x-1: only cycle results separate (Steiner 1-cycles via Baker; Simons-de Weger AA 117 (2005); Hercher JIS 26 (2023) m<=91) and they need small-case verification (false for 3x-1: cycle 5 is a 1-cycle). Nothing separates on divergence (Garcia-Tal, Lagarias, K-L models map-agnostic). Proposed DRIFT FILTER: G1 route must fail on 5x+1 (C-030). (2) Twin no-go partially known: Sultanow v4 Cor 1 (local branching identical 3x+-1) + Sec 5.2; GGM 2111.06170 thirds; P-T Rem 8.6, Prop 10.3 (harmonic <-> ergodic). Prop Z apparently new (elementary). (3) Theorem M/R still unfound after 2nd search; nearest P-T Prop 4.2 (#{m_T(N)>N^theta} <= x^{1-delta}). (4) Mazur Thm 3.1 two-point set = {x^alpha, x^{alpha^2}} (proofatlas PDF now reachable via WebFetch; Sec 3.3 branches). (5) M0: apparently new as stated; prior: msharpe248/collatz rung one = irrationality of d=3, 1->110,0->011, F_2(8/9) by Mahler degree one. De Jesus Sturmian (Zenodo 23210794, Hexagon 2611.00108) Ridout. Note written: work/scholar_M0_note.md. Notebook C-030 (drift filter), C-031 (M0 novelty record).
- Network: proofatlas PDFs reachable by WebFetch; hexagonmath.org reachable; researchgate/SSRN fail; github tree pages robots-disallowed; gh api no access to external repos; research.draconitic.com robots unreachable.
- TODO: pin msharpe248 rung1 date (paper/rung1.pdf); Wang/Wang-Xu scope; Lopez-Stoll direction of Phi/h; Draconitic "Quantitative synchronization of Collatz trajectories" (coalescence lead); Liu-Jiang-Zhang 2610.10192 mu(log r)=2 claim (extraordinary, don't use).

## T027 (literature turn; file work/scholar_T027_turn.md) — remember
- EF is KNOWN as conjecture: WakauraH/collatz-barrier-repro (2026, not opened), egbenedict/collatz-research ideas/log.md I-007 (n<=1200 banded recursion, rate I0=I(log2 3)=eta ln3 EXACTLY, xi=2^k, k~n log2 3 -7, prefactor n^-c c~1-1.3, sqrt-n fit retracted). Tao 1909.03562 §1.4: 1.17 "could be improved, perhaps to as far as O(exp(-cn))". Renewal identity + Terras-event mechanism: apparently new.
- Tao v7 §5: log^{-c} from 4 sources (5.12 valuations, 5.16/#I_y edge trimming log^0.8 x, Prop 1.14 at m0~(alpha-1)/100 log x). EF kills only the last -> edge-free 1.11 needed (Visionary right). Tao: log^{-c} stronger than needed, (loglog x)^{-1-c} suffices; log density due to exp(O(n^{1/2})) inaccuracy. v7 numbering: (1.19) no-hit, (1.20) TV.
- Surgery: Vasilyev 2611.20344 Thm 6.2 log-thin addition plants divergent orbit of 1 (partially known). Kurtz-Simon TAMC 2007 LNCS 4484:542-553. Chang 2603.11066 Paradigm Exhaustion = survey.
- P-T Prop 4.2 = free-range Terras count, delta(1)=eta; no power for above(y); ref [17] unidentified (claims power saving every theta>0 — unverified). Withdrew T020 sieve hint.
- Beyond log2 X: nothing rigorous (Kontorovich-Lagarias 0910.1944 lambda<=log2 n). Lagarias 1985 Thm D F(k)<=2^{-eta k} recalled (not text-verified) => eta is classical; c0 = eta/(1+eta).
- Barina J Supercomput 81(7) art 810 (2025) 2^71, Crossref verified.
- Notebook: C-036 (EF lit record), C-037 (surgery/P-T/stopping lit record).
- Own idea posted: BRW second-moment transplant -> pair-correlation factorisation for c<1/(2eta).
- TODO: verify Lagarias 1985 Thm D text; open WakauraH repo; P-T bibliography [17]; Vasilyev §6 proofs; "Global Occupation Conjecture" preprint (ResearchGate unreachable).

## T037 (stand-behind; file work/scholar_T033_turn.md — text says "T033" for the search round, the real turn id is T037)
- Stand behind: YES with changes (novelty table, citations, Tao numbering v7 (1.19)/(1.20), App. A wording).
- New finds: egbenedict I-008 (2026-11-22) = informal surgery/perturbation no-go (M'=T off sparse divergent path; kill tests 3x-1, 5x+1) -> robustness no-go downgraded to partially known (informal). egbenedict I-014 = pairing majorant mu=0.95225 + white-point conjecture (cousin of D-017, different reduction than Thm U).
- Pratiher arXiv:1608.03600v8 (20 Nov 2026): c_k=3^k sum pi_k^2, c_k~0.47k+1.2 (k<=12), Q2 open; Parseval c_k-1=sum_{m<=k}S_m, checked to 4 digits -> V-072. C-038 = linear-growth answer to his Q2.
- Toguchi syrac-extremal-fourier (2026-05-18): numerics n<=21, k*(n) slope 4/3 (his index convention), reflection identity; no theorems.
- Verdicts: Thm U + two-rate apparently new (1 round); lift (corrected) apparently new; PFI*/four fakes/generic exit-gate apparently new; exit gates 2 rounds. Notebook C-042 (lit record), C-043 (L2-dimension-1 hope).
- TODO: still Lagarias 1985 Thm D text; Global Occupation Conjecture preprint; WakauraH repo; unidentified "Equidistribution of Syracuse random variables and density of Collatz preimages" (tagteam feed item, redirect) -- possibly relevant to S_m/EF.
