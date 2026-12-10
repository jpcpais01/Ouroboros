import Ouroboros
open Ouroboros.Collatz

-- ARCHITECT T031: axiom audit of the three library files added this turn (+ regressions).
#print axioms Ouroboros.Collatz.Renewal.sX_append
#print axioms Ouroboros.Collatz.Renewal.sX_split
#print axioms Ouroboros.Collatz.Renewal.sX_int
#print axioms Ouroboros.Collatz.Renewal.renewal
#print axioms Ouroboros.Collatz.Renewal.geom_memoryless
#print axioms Ouroboros.Collatz.Renewal.lift_phase
#print axioms Ouroboros.Collatz.Renewal.black_rigid
#print axioms Ouroboros.Collatz.Renewal.black_step
#print axioms Ouroboros.Collatz.Fakes.exit_gate_gen
#print axioms Ouroboros.Collatz.Fakes.fat_exit_gate_gen
#print axioms Ouroboros.Collatz.Fakes.slow_growth
#print axioms Ouroboros.Collatz.Fakes.slow_diverges
#print axioms Ouroboros.Collatz.Fakes.tS_in_window
#print axioms Ouroboros.Collatz.Fakes.slow_fat_gate_every_scale
#print axioms Ouroboros.Collatz.Fakes.comb_growth
#print axioms Ouroboros.Collatz.Fakes.comb_diverges
#print axioms Ouroboros.Collatz.Fakes.comb_basin_sparse
#print axioms Ouroboros.Collatz.Fakes.comb_iter_eq_T
#print axioms Ouroboros.Collatz.Fakes.comb_orbit_mult3
#print axioms Ouroboros.Collatz.Fakes.T_orbit_leaves_mult3
#print axioms Ouroboros.Collatz.Fakes.tH_avoids_windows
#print axioms Ouroboros.Collatz.Fakes.hurd_diverges
#print axioms Ouroboros.Collatz.Fakes.hurd_orbit_avoids
#print axioms Ouroboros.Collatz.confinement_rate
#print axioms Ouroboros.Collatz.N_iff_finite_of_P_FE_log
#print axioms Ouroboros.Collatz.fat_exit_gate
#print axioms Ouroboros.Collatz.Surgery.collatz_fake
