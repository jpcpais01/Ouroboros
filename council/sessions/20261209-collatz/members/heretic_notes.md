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
