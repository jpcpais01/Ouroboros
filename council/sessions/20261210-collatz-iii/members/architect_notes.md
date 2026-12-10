# ARCHITECT private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T007 (idea round) — my line: "the renewal picture"
- Profile c_E(u,z) of T-invariant sets on R x Z_3 is harmonic (H) for the walk S0=(u-1,z/2), S1=(u+log2 1.5,(3z+1)/2).
- Lemma A (exact, checked): #(E∩(2 mod 3)∩[X,2X)) = #E∩[2X/3,4X/3) - #E∩[X/3,2X/3) + O(1). Lean target now (Finset bijection n -> (2n-1)/3).
- kappa = 1/|drift| (drift = -1/2 ln(4/3) nats): Green law = renewal theorem with source at root.
- Theorem L (flatness) believed; chi2/dof<1 to depth 3^10 (work/architect_T007_deep.out). Basins SUPER-uniform.
- Conjecture IF (integrable flatness defect e(u)=c(u+a)-2c(u)+c(u-1)); IF => natural densities exist => Tao in NATURAL density (Remark 1.16) = proposed realistic main target. G1 <=> IF uniform over roots (believed).
- Effective depth lambda≈1.355 (from C-016), G1-with-rate needs lambda<2.71.
- Caveat to watch: under Collatz invariant sets are trivial; numerics only on basins (with source).
- Glimpsed last lines of Craftsman T006 (renewal, Lemma F, Liouville) BEFORE reading: likely convergence. Read T002-T006 next turn and merge/credit.
- TODO: Lean Lemma A; Choquet-Deny Z^2; check (H) at class boundaries; write IF => natural density sketch carefully (Blackwell needs e signed & integrable).
