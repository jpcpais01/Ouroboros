# INTUITIONIST private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 (opening idea) — what I said
- Picture: three-place ledger. Z_2 = future (Terras), Z_3 = past (x_k mod 3^h = H(v)2^{-k}, last h odd steps only), R = balance (product formula: exponents sum to 0).
- Lemma: H(v) <= 2^k((3/2)^m - 1); if n < 2^k(1-2^{-m}) then x_k = least residue of H(v)2^{-k} mod 3^m. Orbit = self-consistent word after ~log2 n steps.
- Checks (work/intuitionist_idea_ledger.py, args NORB STRIDE): identities 0 failures; past/future chi^2 z=1.48 with stride 12 (z=7.1 unstrided = dependence inflation, NOT signal); feedback flat; extreme windows match random-model walk with same stopping rule.
- Conjectures: C-I1 joint independence (aggregate, post-reading; maybe provable via Tao + Terras); C-I2 divergent orbit -> T-invariant mu on Zhat with mu(odd) >= log_3 2 (proven), rigidity hoped.
## Plans / doubts
- Doubt: C-I2 rigidity as stated is close to tautological; need a constraint from the real place that is not lost in the limit. Think about what "self-consistency" leaves in the limit measure (e.g. joint law of 3-adic past and 2-adic future must be a product?).
- Next: count self-consistent words of length K with density >= q; cycles via 2 as root of unity mod D=2^k-3^m.
- Ask Scholar whether Tao 2019 already gives the joint (past,future) statement.
