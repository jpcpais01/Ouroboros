# INTUITIONIST private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (opening idea) -- "the number is a pipe"
- Proven, elementary: AP-to-AP (T^k_w: class mod 2^k -> class c_w 2^-k mod 3^m); ternary ceiling (m>=1, n<2^{k-1} => T^k n<3^m,
  since c_w/3^m<2^{k-m}); register: for k>=L+1, e_k = F(w_k) = parity of least residue <c_w 2^-k>_{3^m}; negatives obey 1 xor F.
- MY OWN DEAD END (not in notebook, 10 min): 'disagreement bit' e_k xor F(w_k) looked like a new archimedean coordinate; it is
  exactly bit k of x (T^k(a+2^k b)=T^k a+3^m b). D(x)=x. Lesson: positivity = boundary condition, not a force.
- Proposal: split Collatz into sign-AWARE cycles (Baker+computation) and sign-BLIND no-escape (NE): no orbit on Z\{0} escapes.
  Filter for mechanisms: a no-escape argument must not use the sign; a no-cycle argument must.
- Escape <=> R_k/3^{m_k} in window ~2^{-(k-L)} at 0 (or at 1 for negatives) every step while heavy: shrinking target along one path.
- Checks: work/intuitionist_idea_pipe.py(.out), _shadow_exact.py, _D.py, _register.py, _signblind.py (all .out).
  Self-generated density 0.5003 (2.29M steps); heavy-past conditioning 0.5011 vs 0.5006; no restoring force in F (K=20);
  sign-blind at height >2^64: 0.5000 vs 0.4998, fall time/L 4.669 vs 4.654 (pred 4.665).
- Doubts: the register is a restatement (Q(N) = words eventually obeying F); its value is the picture + the NE split, not a theorem.
  NE is still as hard as divergence half. Need a real mechanism for the shrinking-target along one path.
- Next: see if any other member's idea is sign-blind; look for a monotone quantity in the (R_k/3^m, heaviness) plane.
