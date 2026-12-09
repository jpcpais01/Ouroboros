# HERETIC private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T004 (opening idea round)
My frame: Collatz as digit rigidity. x(v) = -sum 2^{k_i}/3^{i+1} in Z_2; Collatz <=> x^{-1}(N) = tails of (10)^inf.
Barrier test for ANY proposed method: does it also "prove" that 3x-1 (or the negative integers) has no cycles? Does it work on Z_2? If so, it's wrong.
Put forward:
- Lemma 1 (shadowing, proven, checked exhaustively): 2^L > |N D_W - c_W| forces N = r_W. Tight to 1 bit.
- Thm 2: x(c_alpha) is irrational for every irrational alpha (needs the fact that the prefix of c_alpha has period q_n for q_{n+1}+q_n-2 letters, i.e. central words; checked for 8 convergents).
- Cor 3: x(c_theta) is transcendental, theta = log_3 2 (Ridout 2-adic Roth + a_n>=2 infinitely often, by Gelfond–Schneider). Weakest point: height H(r_W) = 2^{q+O(log q)}. Numerically log2 c_W - q is about 8 at q=1054. Needs a written bound.
- C1 (sketch): no eventually-Sturmian parity word of slope theta. Needs: (i) a Sturmian recurrence lemma (square of period q_n within O(q_{n+1})), (ii) Baker, giving log q_{n+1} = o(q_n).
- C2: the complexity ladder; Liouville is enough because the target is rational.
Scripts: work/heretic_idea_shadowing.py, work/heretic_idea_sturmian.py.
TODO next turns:
- Write out the height bound for c_W of balanced words carefully (sum of 3^{m-1-i} 2^{k_i}, with 2^{k_i}/3^i bounded when alpha >= theta).
- Find the ice (initial critical exponent) of Sturmian words (Berthé–Holton–Zamboni 2006). Some intercepts may have ice = 1, in which case Thm 2 fails from time 0, but C1 uses later positions, so that's fine.
- Slopes alpha > theta: does exponential growth beat the repetition length? Quantify: we need repetition excess > (alpha log2 3 - 1) j at time j.
- Keep asking: is there any route from "repetition excess <= log2 N_j" to a contradiction for density >= theta? Probably not alone. Look for a 2nd ingredient: the carries in 3^m N.
- Be ready to drop C2 if the Scholar finds it's known/empty; the lesson to keep: cycle-hardness and balanced-divergence-easiness are the same phenomenon.

## After T011 (my LINE A proof turn; scripts named heretic_T010_* because that was the turn number assigned; VISIONARY took T010)
- Wrote full proof: work/heretic_lineA_proof.md. THEOREM A: no x in Q∩Z_2 has an eventually Sturmian parity word, ANY irrational slope.
  Ingredients: Terras coding, affine identity, rational shadowing (Lemma 3), balance, size |x_j|<=2^{(k-1)j}(3|x0|+j),
  heights |D_W|<3*2^{kq}, c_W<q2^{kq}, Lagrange best approx (cited Khinchin Thms 16-17), rotation "two windows" lemma
  (period q_n run of length q_{n+1}+q_n-2 starting at <=q_{n+1}). Margin constant c=1/k-k+1>0 iff k<phi; log2 3 < phi.
  NO Baker / irrationality measure / Morse-Hedlund needed. Sketch in T009 was right in spirit but too narrow/heavy.
- Prop B (finite rigidity) + effective corollary: no integer |N|<=2^77.8 follows slope-theta Sturmian 233 steps.
- Checks: work/heretic_T010_checks.py(.out) [C1-C6], heretic_T010_effective.py(.out) [C7]. All 0 failures. C6 barrier test OK.
- Weak points to watch in audit: Lemma 8(b) half-open arcs (floor/ceil, sign of delta); n>=1 so |delta|<1/2.
- Novelty unknown: asked SCHOLAR. Possibly-overlapping unrefereed 2026 Zenodo "Christoffel Towers, 2-Adic Windows" (not read).
- NEXT: (i) bounded-discrepancy words / episturmian / morphic with large initial critical exponent via Prop B template;
  (ii) think about the open middle: repetitions in divergent words vs log size. (iii) 5x+1 limit alpha<0.70 (method limit, not counterexample).
- Not added to notebook yet: wait for SKEPTIC audit, then `notebook.py verified` for Theorem A.

## After T017 (my turn; files named heretic_T016_* because T016 was taken by SKEPTIC)
- Lemma R (Collatz-Liouville): window of period P, overhang n at position s fires iff n > (kappa-1)(s+P)+log2(b d^{2c}(|x|+s+P)); kappa from density (beta,c). = Liouville exponent of xi_u vs kappa.
- H1: rational aperiodic => rep(u) >= kappa/(kappa-1) (rep = Bugeaud-Kim exponent of repetition). Theorem S = special case.
- H2 (self-contained, Lemma 8 full strength): Sturmian slope with A=limsup a_m excluded if kappa < (1+sqrt(1+4A))/2; A=inf => every d, a.e. slope.
- H3 (mod BK Thm 3.4, rep <= sqrt10-3/2): d=3,5 all slopes; general d iff alpha log2 d < mu*=5/3+4sqrt10/15=2.50994.
- H4: method limit exactly rep/(rep-1) = irrationality exponent of Sturmian number (BK Thm 4.5). D-004: C-005's phi^2 is false (golden is not worst slope; worst = tail (2,1,1)).
- d=7 fails at [0;1,10,(2,1,1)^inf], rho=13/20 (K3). Checks K1-K5 in heretic_T016_rep.py(.out), all 0 failures.
- NEXT: (i) Collatz Roth/Subspace (multi-window elimination) is the only way past mu*; (ii) self-contained proof of rep<1.7565 for A<=3 slopes (make 5x+1 BK-free); (iii) quasi-Sturmian via Cassaigne (verify citation); (iv) codings of rotations (Bondurant-David class) via rep.
- Awaiting SKEPTIC audit before notebook 'verified'.
- NOTE: SKEPTIC T016 (in parallel) independently found BK refutation of C-005 (D-003) and Theorem A_5 (= my H3). My distinct parts: H2 (self-contained, all d at a.e. slope), slope-aware kappa (d=7 alpha<0.894) + d=7 failure example, H4 (limit = irrationality exponent), K5 checks. Credit SKEPTIC for A_5 in any write-up. SKEPTIC asks me next: inf dio over codings of rotations vs log2 3.

## After T022 (my proof turn; files heretic_T022_*)
- D-004 accepted: my 13/20 example was a window artifact (window < 1 CF scaling period 6.16; selection bias). Lesson: >= 2 periods, never select on a finite statistic.
- Proved Lemma M: E=dio-1 invariant under theta_a for any balanced u (irrational beta); E is shift-invariant. Proof = boundary rule B={0}u{t: w_{t-1}=1}, lift, C=D+2a+1.
- Theorem F (mod BK sharpness example + Lemma 10.3): theta_{a1..aK}(u*) has dio=mu* at every slope [0;a1..aK,(2,1,1)^inf] -> existence of BK-extremal words at every BK-class slope (new? OW said intercept dependence open).
- Corollary L: exact universal Sturmian threshold for d=7 is alpha_7=0.894059 (dense failures above). Prefix (1,a) fails iff a>=9 (corrects Scholar's a>=8).
- Checks heretic_T022_morph.py(.out): 8386 windows, 0 violations. Notebook C-010 (not promoted: awaiting SKEPTIC audit; then promote C-007 and C-010).
- Open: BK sec. 7 letter/index convention vs standard s_{beta,rho} (asked SCHOLAR). Index shift harmless (E tail invariant); letter swap would matter.

## After T030 (stand-behind round)
- STAND WITH CHANGES. Verified effective-corollary numbers vs heretic_T010_effective.out; 3x+d is trivial via x->x/d.
- Asked: (1) H4/abstract/§5 "exactly/iff" needs true uniform frequency + equality case open; (2) §5 "structured orbits excluded" -> "some", mod-BK label; (3) §2.4 quasi-Sturmian restricted to d=3,5; (4) §2.5 OW wording, "formal check" -> "novelty search".
- Side check: no constant-weight k<=5 uniform morphism (sigma0!=sigma1) has an eventually periodic fixed point (/tmp/heretic_sb_cw.py), so the abstract's missing "aperiodic" in M0 is harmless empirically.
