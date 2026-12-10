"""ARCHITECT T038: closing pass on notebook entries whose text went stale during the session.
Edits are additive ('- Update (ARCHITECT T038): ...') except V-097's header phrase and D-057's scope."""
import re, pathlib
NB = pathlib.Path("notebook")

def add_update(fname, eid, text):
    p = NB / fname
    s = p.read_text()
    head = f"### [{eid}]"
    i = s.index(head)
    j = s.find("\n### [", i + 1)
    if j == -1: j = len(s)
    block = s[i:j].rstrip("\n")
    if f"Update (ARCHITECT T038)" in block:
        return
    block += f"\n- Update (ARCHITECT T038): {text}\n"
    s = s[:i] + block + ("\n" if j < len(s) else "") + s[j:]
    p.write_text(s)

def replace_once(fname, old, new):
    p = NB / fname
    s = p.read_text()
    if old in s:
        assert s.count(old) == 1, (fname, old)
        p.write_text(s.replace(old, new))

# V-097: header still says 'awaiting a second reader and Lean' (done at T017)
replace_once("verified.md",
  "### [V-097] Torus-line bound (SKEPTIC T015, paper proof given, awaiting a second reader and Lean):",
  "### [V-097] Torus-line bound (SKEPTIC T015; second reader and Lean HERETIC T017):")

# V-102: lemma names changed when HERETIC merged the two copies at T035
add_update("verified.md", "V-102",
  "Hyperbola.lean was deduplicated at T035 (HERETIC). The lemmas above now live ONCE, in "
  "lean/Ouroboros/NoThreeInLine/TheoremH.lean, namespace Ouroboros.NoThree.ThmH: ThmH.pair_count_le, "
  "ThmH.fiberA_le_two, ThmH.fiberD_le_two, ThmH.QA_le, ThmH.QD_le, ThmH.QD_eq_QA_neg, ThmH.bad_le_tripleCount, "
  "ThmH.not_noThree_of_QA (QA>2 or QD>2 => not no-three) and ThmH.not_noThree_of_QA_pos (QA>0 suffices, SKEPTIC T034). "
  "The names hypQAnti, hypQDiag, hyp_pair_of_Q, QA_eq_hypQAnti no longer exist. Hyperbola.lean now holds only H0 (V-099). "
  "Axioms re-checked: work/heretic_T027_axioms.lean (updated names) and work/architect_T038_axioms.lean/.out.")

# V-106: 'NOT Lean beyond V-103' is stale
add_update("verified.md", "V-106",
  "Lean status changed at T035: the effective chain is in Lean modulo exactly WeilH and HasseH (V-110, Minorant.lean): "
  "hyp_pair_not_noThree_effective (p>=9689, QA>2) and hyp_pair_not_noThree_sharp (p>=8281, QA>0). "
  "Not in Lean: WeilH, HasseH (cited) and the window p<8281 (certified by scholar_T027_window.c and skeptic_T033_window.c).")

# C-062: Theorem H (asymptotic constant 2/3)
add_update("conjectures.md", "C-062",
  "Second reading HERETIC T025 (paper, modulo Bombieri-Weil + ETK). In Lean modulo the single hypothesis QEquidist (V-103). "
  "Its qualitative consequence (no hyperbola pair is no-three for large p) is now PROVEN in the explicit form Theorem H* "
  "(V-106; Lean modulo WeilH+HasseH, V-110), with the weaker constant p/24 in place of p/3. The 2p/3 asymptotic itself "
  "remains a paper proof modulo cited Weil+ETK.")

# D-044: the counter-track is now closed by a theorem
add_update("dead_ends.md", "D-044",
  "Now a theorem: Theorem H* (V-106) shows a hyperbola pair is no-three iff p in {3,5,7,11}; patched n=p variants die for p>=41 (V-107).")

# C-067: T037 reading of the n=9 death
add_update("conjectures.md", "C-067",
  "VISIONARY T037: the k=2 (n=9) death is a near-maximal-cap accident, not a law of characteristic 3. A 2n twin set is a cap in AG(2k,3) "
  "meeting every coset of the four constant-slope k-dim subspaces in exactly 2 points; at k=2 the cap must have 18 points while the "
  "max cap of AG(4,3) is 20, and SAT shows no such cap exists even with only three of the four families. At k=3 (n=27) the same relaxation "
  "(cap + all four constant-slope families) is SAT (witness work/visionary_T036_k3_4dir_neg.npy, 0 affine 3-APs but 70 F_3(t)-collinear "
  "triples, all on degree-1 lines); the full twin at k=3 is still TIMEOUT (900 s CRAFTSMAN; 400 s under S=-S, VISIONARY). "
  "So k=2 is NOT evidence for k>=3: status for k>=3 is genuinely open, about evenly balanced. Do not cite C-067 as 'characteristic 3 kills the twin'.")

# C-068: Theorem R proven
add_update("conjectures.md", "C-068",
  "Theorem R is PROVEN (SKEPTIC T034, V-108), step 5 (negative association) included. Wording: the 'iff' applies to the Jensen-ed bound "
  "2 sum ln(2+W/n) only, not to sum E ln binom(U_i,2); the Harris lower bound is for Bernoulli reveals, not uniform k-subsets. "
  "The hoped octave-decoupling mechanism remains open.")

# C-069: audit status at close
add_update("conjectures.md", "C-069",
  "At session close the SKEPTIC audit of the B&B (craftsman_T017_plusbb.c) had not been done; the staircase stays 'checked by one program "
  "(brute-force cross-check n<=20)'.")

# C-070: Lemma P audited
add_update("conjectures.md", "C-070",
  "Lemma P audited (SKEPTIC T034, V-109): sharper constant, max gcd <= sqrt(2p)+O(1), and P*(p)=floor(sqrt(p-1)) exactly also at p=31,61. "
  "Scope: prime n only. INTUITIONIST T036 (C-072): for doubled lattices (the 2-regular sets built from two lattice permutations) "
  "a cross pair of gcd >= p/2-ish exists for all but a G/p fraction (proven), worst case ~0.2p for p<=809 (checked).")

# D-057: scope and constant
replace_once("dead_ends.md",
  "### [D-057] Wall W8: a pair-coincidence (gcd/pigeonhole/Minkowski) argument that applies to one permutation half of a 2n-set as a way to force pairs, hence triples, at outer scale beyond n^{1/2+delta}",
  "### [D-057] Wall W8 (prime n): a pair-coincidence (gcd/pigeonhole/Minkowski) argument that applies to one permutation half of a 2n-set as a way to force pairs, hence triples, at outer scale beyond n^{1/2+delta}")
add_update("dead_ends.md", "D-057",
  "SKEPTIC T034 audit (V-109): Lemma P proven, with the sharper bound max gcd <= sqrt(2p)+O(1) (not 2 sqrt p), and min_a max gcd = "
  "floor(sqrt(p-1)) exactly at p=31,61,101,127. SCOPE: proven for PRIME n only (the class argument needs Z^2/Lambda = Z/p); for composite n "
  "a permutation with all pair gcds O(sqrt n) is believed, not proven. The meta-reading 'any argument applying to one half is capped at "
  "sqrt n' is a heuristic about methods, not a theorem: the lattice permutation has >~ n^2 collinear triples, so W8 constrains only "
  "arguments that ignore collinearity inside a half.")
print("done")
