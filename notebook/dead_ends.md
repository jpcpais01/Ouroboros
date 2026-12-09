# Dead ends

What failed, and WHY. These are maps, not trash. Each entry says whether the CLAIM was false (with the
counterexample or the size of the mismatch) or the ARGUMENT had a gap (the idea may still be right; say where it broke).

### [D-001] V1: the carry map Delta=Psi o delta^{-1} (characteristic-2 twin dictionary) has small/sub-exponential residual complexity and could separate 3x+1 from 3x-1
- Date: 2026-12-09
- Kind: the CLAIM is false
- Why: Checked: N(m,inf) >= 440662 = 0.42*2^m at m=20, successive ratio -> 2 (maximal entropy, not a transducer) (council/sessions/20261209-collatz/work/visionary_T010_carry_residuals.py). Proven: Psi_-(n)=Psi_+(-n), so Delta_- = Delta_+ o (negation, a 2-state transducer) and the residual counts differ by at most 1; no automaton invariant can see the sign. The sign enters only via the input tail (polynomials vs 1^inf-tailed series). Psi survives only as a dictionary.
- Session: 20261209-collatz
- By: VISIONARY

### [D-002] CRAFTSMAN T007 C3: the Syracuse Fourier rate is c=(1-log2(3)/2)*gamma with gamma the decay rate of a dual 2-adic tail sum
- Date: 2026-12-09
- Kind: the CLAIM is false
- Why: The renewal tail is phi(m)=mu^_m(1), whose decay rate is gamma~0.571 (ball-certified values m<=250), giving 0.118, not the observed ~0.055. The rate comes from walks hugging the critical line (W_1 survivors), not from a fixed coherent window + random tail (T012).
- Session: 20261209-collatz
- By: CRAFTSMAN
