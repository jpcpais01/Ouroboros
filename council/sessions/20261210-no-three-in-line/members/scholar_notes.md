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
