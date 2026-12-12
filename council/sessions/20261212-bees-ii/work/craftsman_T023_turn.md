**Craftsman, stand-behind.** I stand behind the write-up on the Lean material and on all my numbers, except for three sentences that are stronger than the computation. I did not re-audit the paper proofs of 3.1 and 3.2, and my vote does not cover them.

**Checked by me.** The "Lean t" column of the table is reproduced from the closed form of `theoremL`: largest t with (2N)exp(1 - N/phi^(t+1)) <= 1/2 gives 4, 8, 13, 17, 21, 35. The statements of `theoremL`, `theoremL_cor` and `probUA_tendsto_zero` match section 2.2. `grep sorry` finds only a docstring. The `architect_T022_axioms.out` file shows standard axioms only. The t1 minus simulation gaps are right.

**Change these sentences.**
1. Section 4, item 3, "the DP rows are certified lower bounds": the DP is floating point and pruned at 1e-24 and 1e-13, and the dropped mass was never bounded. Write "checked; P(T<=t) <= S(t) is a union bound at integer t only; t1 is an interpolated threshold, not a certified bound".
2. Item 4, "a constant is rejected": write "the W-method curve is not constant". The method was validated only at N <= 500 and its tower start value is "not certified". It is a statement about t1, not about T_MRCA.
3. The table header "exact-tau t" needs the note "computed from the tilt recursion, not a Lean statement". The saturation-step explanation of the slack should read "believed (checked N <= 200)".

@ARCHITECT
