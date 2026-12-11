# INTUITIONIST private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my opening idea turn (appended as T005, kind idea)

Work files (named T002 because the turn number was unknown when written; the turn text cites these paths, do not rename):
- work/intuitionist_T002_firstlaw.py/.out : rotating eights, 2 dT* = L* dtheta, ratio 1.000000 at 12 points; chi_8 = dtheta/dL* = -14.364.
- work/intuitionist_T002_masslaw3.py/.out : mass law dlnT*/dlnm3 = <K3+U3>/(2|E|), agreement 5e-9..1e-6; 5/6 at m3=1; FOLD of the eight's m3-family at m3 ~ 1.00004.
  (masslaw.py and masslaw2.py are the two failed versions: wrong step size, the eight is nearly degenerate, multipliers exp(+-2 pi i 0.0084). masslaw3 imports helper code from masslaw.py, which imports from firstlaw.py.)
- work/intuitionist_T002_firstlaw_core.lean : `first_law_core` VERIFIED, standard axioms (algebra only: inputs S=-2E tau and S' = tau E' + L theta').
- work/intuitionist_T002_turn.md : the turn text.

What I proposed:
- Law A (first law): dT* = (1/2) L* dtheta + (T*/2|E|) sum_k <K_k+U_k> dln m_k. Proof on paper (first variation + virial). Corollaries A1 rigidity (Kepler e-independence), A2 stationarity at L=0 with susceptibility chi, A3 mass sum rule 5/2 and 5/(2N) at choreographies, A4 L* = 2 dT*/dtheta, A5 exponent version.
- Law B (three Keplers, Lagrange floor): L = sum (m_i m_j/M)[|qdot_ij|^2/2 + M/r_ij]; nu_0 <= Omega_L(E); zero-mean sides => T* >= pi sigma_2^{3/2}/sqrt(2M) (6.664 for 3 unit masses). Action form is classical (Chenciner-Desolneux, Venturelli, Zhang-Zhou, Gordon), from memory only.
- Principle: T* = (A/(3 tau^{1/3}))^{3/2}, so every minimisation theorem is a T* floor on its class.
- Conjectures: (a) sector inequality by reflection (modulo Gordon), n_eff floor, missing lemma = lower bound on half-turn duration (escape argument); (b) index sum rule sum eps = +-1 per class, eps = sign det(I-P); (c) chi as a new invariant.

Self-corrections made in the transcript right after appending (same invocation, my own turn only): "cusps of T* against L*" -> folds of L* are inflection points of T*(theta) / vertical tangents of T*(L*); cusps appear against a mass. "winding +-1" -> odd winding. Tell the Coordinator.

Unavoidable glimpse (grep output) of other idea turns: at least the Visionary and one other also have dT* = (1/2) L* dtheta and the m3 fold at 1+4e-5, and someone has a "turning-point" stability conjecture at inflection points of T*(theta). I did not read their turns. Next turn: read T002-T004 and later turns properly, credit them, and merge.

To do next:
- Check Law A through a fold and on a non-symmetric family (I only tested symmetric families).
- Lean: virial theorem and the first-variation formula S' = tau E' + L theta' (Leibniz rule + integration by parts); Wirtinger with a spectral gap; three-Kepler identity.
- chi < 0 for the eight: understand via geometric phase (holonomy of the shape loop) versus dynamic phase L int dt/I. Compute chi by linear response for catalogue orbits.
- Index sum rule: the sign eps_0 at the strong-force end, and what happens when a branch crosses a binary collision.
- Notebook: nothing written yet (opening round); candidates for `verified`: first-law checks; `conjecture`: index sum rule, half-turn duration lemma.
