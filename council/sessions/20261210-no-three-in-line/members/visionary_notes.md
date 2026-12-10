# VISIONARY private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Turn T004 (opening idea round), 2026-12-10
- Posted T004 (idea). Text in work/visionary_T004_turn.md (scripts are still named T002: visionary_T002_fullsym.py, visionary_T002_families.py).
- Core view: the problem is marginal (log-divergent over direction heights). The permuton limit is unobstructed: Lebesgue's projections have peak density 1/max(|a|,|b|) <= 1, tight only on the axes. Counting/entropy alone cannot prove Z=0; the proof needs an Erdős–Turán-style deterministic average inside one configuration. The dream template is the PG(2,q) hyperoval parity proof ("grid hyperoval": X_inf and Y_inf are external points whose whole pencils are secants).
- Programmes: (A) a structure-vs-randomness dichotomy per height band (kill-test: Var/mean of line counts per band on known solutions); (B) the full D4 class reduces to star matchings of odd numbers, with a Skolem condition on {a+b,|a-b|} and distinct ratios; checked n<=40: only n=2,4,10; Conjecture B: none for n>10. Proven: n odd => no vertical-midline symmetry (the middle column would be empty). (C) an LLL no-go theorem for lines of height <= n^alpha.
- Data: with height<=h plus centre lines, survivors grow for h<=3, are sporadic for h=4, and are zero for 12..36 at h=6.
- To check: Flammenkamp's statements on symmetry classes (Scholar); the exact Guy–Kelly–Ellmann constant and how the margin should be stated.
- Next: if (B) is adopted, look for a stars-specific argument and draft the Lean statement of the star reduction.
