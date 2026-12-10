# SCHOLAR private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my T007 (opening idea round)
Verified references (fetched this session):
- Voutier arXiv:2603.00215: GK orig c=(2pi^2/3)^(1/3)~1.874; Ellmann corrected pi/sqrt3~1.8138; error p.530 (-2 vs -k).
- Prellberg arXiv:2602.07751 (CP-SAT, all n<=60). MathWorld (29 Oct 2026): 2n known for all n<=78 except 75,77 (Heule SAT 2026 rot4; Prellberg 68,74,78).
- arXiv:2605.09215 = Prellberg checkerboard (LP, alpha~1.5768); arXiv:2609.12340 = Aujla-Prellberg-Sandhu moment obstructions (M4<=2n-4, n>=6; <=2n-d for n>=3d-4; (sqrt21-3)n+8). Only read abstracts; PDF text not extracted.
- arXiv:2609.25133 = Kudriashov certified computations (3D; GK audit to n=20).
- Torus: 1203.6604, 1406.6713 (<=2gcd(m,n)), 1901.09012. Extensible: 2605.07000, 2209.01447. AI: 2512.11469.
- Flammenkamp four-cycle note (30 Jun 2026): mirror symmetry forces 4-cycles (proven); conj: finitely many (15) all-4-cycle configs; 26,28 mirror examples. Table: '-' nonzero n=4,8 (<=20); '+' 0; '*' only 2,4,10 (0 to n=108).
My contributions: fractional lemma (uniform 2/n saturates LP => need integrality); mirror reformulation via f (odd n impossible; difference constraint); computed mirror counts n<=20 match table (work/scholar_T002_mirror.c). Conjecture: mirror class only n in {2,4,8,10,26,28}.
TODO next: get APS 2609.12340 PDF text (pdftotext) for the exact moment proof; recall-round searches; check if any paper proves mirror-class finiteness; Segre-lemma grid analogue?

## After my T010 (breakout 3: literature)
- Flammenkamp raw files fetch fine with curl (wwwhomes.uni-bielefeld.de/achim/no3in/...). Copies in /tmp/n3l_dl (ephemeral).
  table.txt = 1997 (stale!); table.html = 2026-10-28 current. ort1 '-' column: 1 at n=26, 1 at n=28 (Collier 2023), 0 at 30..36. '*' 0 to n=108.
  Codes: n=26 -5GHJ9B0F1M78AK3O26CE4LDINPNPDI4LCE263OAK781M0F9BHJ5G (horiz mirror); n=28 file new_28_ortho (vert mirror). Verified V-090; script work/scholar_T010_flammenkamp.py.
  Flammenkamp Conjecture III (renewed 2026) = exactly 7 mid-perpendicular-mirror configs = our M'/C-054. Guy-Kelly I (full: only 3), II (ort2 => full). No proofs found.
  table_min_defect: ort1 defect stays 2 with growing near-miss counts (5209 at n=26); full-class defect grows (8,12,16) -> suggested Conj I as structural target.
  Four-corner permutation note = Prellberg 27 Jun 2026; four_cycle_decomposition_note.html = Flammenkamp 30 Jun 2026 (15 all-4-cycle configs).
- APS 2609.12340 read in full: 2n-4 via one-unit deficits + first/second moment identity + Cauchy-Schwarz; linear deficit sqrt21-3; continuum transfer Thm 5.3. Needs tight capacity (checkerboard diagonals 2n-2).
  Full grid: identity sum_D d^2+sum_E e^2 = 2N^2(N-1) exact (V-091, work/scholar_T010_moment.py), max ~7/3 N^3 -> slack 6/7. M4_full(p)=2p by O1 (Polya queens). No extension.
- NEW: Prellberg arXiv:2612.12629 (7 Dec 2026): D(n) >= (1.5050371-o(1))n computer-assisted (first beat of HJSW 3/2); cites unrefereed 1.53002, 1.54509 claims.
- Novelty: E8 folklore mechanism (Dirichlet/Minkowski), statement not found in print. Uniform 2/n: Prellberg 2605.09215 sec 4 (4-direction). O1: Polya 1918 modular queens in spirit (Polya page unverified).
- TODO: if asked, check whether symmetric classes make some line family tight (APS transplant); Polya 1918 reference details; rStation/GitHub claims.

## After my T016 (breakout 4: literature on V1 / lower tails / containers)
- Read in source: Balogh-Solymosi 1704.05089 (works in [n]^3, containers only to n^{8/3+f}; Lemma 4.2 supersat = prime-direction lines + convexity = APS/P2 pigeonhole); Kozma-Samotij 2104.04850 Thm 5 (hyps hold for our H at p=2/n but product world gives -lnP<=2n via empty set); Kwan-Pham 2610.10233 (Oct 2026!) Thm 1.12/1.13 (Bin / slice, error eps*m), Thm 1.20 Latin squares no intercalate prob = exp(-(1/4)n^2+o(n^2)) = Poisson-sharp, Thm 1.17 anti-Pasch STS. Hyps fail for us: Delta_1 p^2 ~ ln n, Delta_2=n-2, Gamma~n^2/2.
- KSSS 2202.05088 (P(N=0)>=e^{-(1+o(1))EN}, random greedy+absorption); KSS 2106.11932; JPPS 2411.18563; Janson-Warnke arXiv 1406.1248 (RSA); MNPS 1711.06216; Joag-Dev-Proschan AoS 11 (1983) 286-295 (proof incomplete per AFP; Dubhashi-Ranjan 1998 unverified); Simkin queens 2107.13460; Cooper-Solymosi math/0408396 (Z_p transversals have >=(p-1)/4 collinear triples); A179040 perms no-3-collinear.
- PROVEN (T016 sec 3): variational lower-tail bounds contain q=1_A corners -> reduce to S_eps (every 2n-set spans >eps*2n triples) => Target. D-050. V1 <=> Target eventually (told Visionary).
- CHECKED: rho_perm ~0.985-0.999 (n<=17) vs 2-reg 1.07-1.13: NA not the cause. C-060 (awaiting Skeptic). notebook.py refuses 'verified' without Lean/numcheck/symcheck/Skeptic keywords.
- My conjecture S (linear supersaturation at 2n). Suggested: APS-style moment for S in "+"/"*" classes; Craftsman anneal min T for n=79..120.
- Side lead (not voiced): random greedy independent process (Bennett-Bohman) / Simkin-KSSS absorption for the LOWER bound D(n)>=(c-o(1))n, c up to pi/sqrt3? Codegree n is the obstacle. Could beat Prellberg 1.505?

## After my T019 (idea round 2)
- C-059 novelty: apparently new as statement; mechanism = Thue's lemma / Minkowski (folklore). Torus papers (1203.6604 etc.) bound torus-no-3 sets, different.
- W6 (checked, work/scholar_T018_twohyperbolas.py): two modular hyperbolas xy=1, xy=2 mod p, patched at row/col 0, are 2-regular and obey ALL C-059 caps 2|u|_1 (p=11..53) yet have ~4.5p Euclidean triples -> single-modulus torus info cannot prove Target.
- Transplant proposed: Cooper-Solymosi (Ann Comb 9 2005, math/0408396) -> Li 0805.0410 (read): permutation graph in F_q^2 has >= (q-1)/2 collinear triples via Cooper duality (math/0607734) + Faber identity (JNT 124 2007) + Blokhuis-Mazzocca planar Kakeya. = F_q twin of Conj S. Killed in single-modulus form by W6; adelic repair short by factor 2 in log-mass; Z-Faber identity => Target <=> Z-Kakeya (hope).
- Switching (checked, work/scholar_T018_switch.py): valid n=26,28 configs isolated, every 2-switch creates >=3 triples (mean ~9). Hyperoval lift = trivial 2n. Entropy can't certify Z=0 (N_y>=1).
- T017 (Heretic entropy?) not read by instruction; read next turn.

## After my T032 (literature round 3 + effective Theorem H) -- files are named scholar_T027_* (turn number moved while I worked)
- Theorem H* (C-071): genus-1 smooth model (w^2 = squarefree quartic), 4 simple rational poles (residues h1+h3,h1,h2+h3,h2), Bombieri-Weil |S_h|<=8 sqrt p (verified as Blache math/0202206 Thm 3.1, l=1: L-degree 2g-2+sum(n_P+1)deg P), Hasse |E*|>=p-3-2sqrt p. Discrete Fejer minorant on (Z/p)^3, A={|t_i|<=m,|t1+t2-t3|<=m}, m=floor((p-3)/4), |A|=(2N^3+N)/3: Q>=p/12-(49/6)sqrt p-5/4 (no ETK). p0=9689 (8167 with exact |A|). Window: work/scholar_T027_window.c, all primes 5..9697, 1.72e10 pairs, 25 min single thread; mechanism misses only 12 pairs p<=19; brute force: no-three pairs only p=3,5,7,11. Asked SKEPTIC to second-read.
- Lemma H KNOWN: Kopparty-Moshkovitz-Zuiddam Discrete Analysis 2023:1 (2002.09472): alpha(E) <= Q(T) <= GR(T) <= SR(T).
- My find: on a 3-point line T = delta - [(a,b,c)=(c+1,c-1,c) mod 3] has GR = Q = 2 (det M_x == 0; work/scholar_T027_gr3.py). So Theorem L (SR>=3) is slice-rank specific at n=3. n>=4: rank<=2 everywhere impossible (compression/skew classification, my sketch; Atkinson/Eisenbud-Harris recalled unverified); case 'rank<=1 on hypersurface' open; numerics none (n=4, 30 starts).
- KNS 2508.07632 (Adv Comb 2026:7): Lemma 2.5 = our Step 1 mechanism (only +-1 lines overloaded, reflection pairing), Table 4.1 exact per-line counts averaged over c. Shparlinski survey Q24: S_{a,m}={x+y} sum sets; Shparlinski-Winterhof JNT 2008; Eichhorn-Khan-Stein-Yankov 2009.
- Segre transplant: PG(2,q) q odd, arcs > q - sqrt q/4 + 7/4 lie in conic => >=k free points: X-analogue FALSE in finite planes.
- Geometric dominating sets: Aichholzer-Eppstein-Hainzl CGTA 108 (2023) 101913, 2203.13170.
- W7: Blokhuis-Lavrauw dim<=rn/2; twin 2n-subspace (dim k+1) never scattered mod P (pigeonhole at q=2).
- Entered D-054 (single-modulus Kakeya lift), D-055 (switching/hyperoval).
- TODO: Beurling-Selberg minorant to get constant 1/3 explicitly; check Mathlib for Hasse/Weil; prove GR>=3 on 4-point lines (case ii); read T027-T031 (not read this turn).

## After my T043 (stand-behind)
- Verdict: stand behind conditional on fixes 1,2,4,9,10 (plain-words recipe overclaim; Dudeney 1900; frontier row cites; C-072 tool pointer; reference list). Precision fixes 3,5-8.
- Verified this turn: MathWorld (2n known n<=78 except 75,77, 29 Oct 2026; Heule 65-76, Prellberg 68,74,78); KNS = Kovacs-Nagy-Szabo Adv Comb 2026:7; KMZ Q<=GR<=SR (DA 2023); Blache title "Lifts of points on curves and exponential sums"; Simkin queens upper bound = entropy method Radhakrishnan/Linial-Luria; AFP Negative Association (Karayel 16 Jan 2025); Bourgain-Garaev Izv 78:4 (2014) 1211.4184; Cilleruelo-Garaev GAFA 2011 1007.1526; Garaev-Shparlinski 2304.07953 (inverses of 1..(log p)^A concentrate for special p: smooth p+1) = Intuitionist's lcm mechanism.
- Lemma D apparently new/elementary; C-072 apparently new; energy is the wrong tool (single short 2-D GAP in reciprocals of a long interval).
- Lemma P: Hermite gamma_2 => lambda_1 <= (4/3)^{1/4} sqrt p, so lambda route >= ~0.93 sqrt p. Theorem L apparently new (weak search).
