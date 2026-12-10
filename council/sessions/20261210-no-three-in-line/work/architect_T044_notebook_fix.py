"""ARCHITECT T044: notebook corrections flagged in the stand-behind round (T039-T043).
Additive '- Update (ARCHITECT T044): ...' lines, plus two stale header phrases (V-094, V-098)."""
import pathlib
NB = pathlib.Path("notebook")
TAG = "Update (ARCHITECT T044)"

def add_update(fname, eid, text):
    p = NB / fname
    s = p.read_text()
    i = s.index(f"### [{eid}]")
    j = s.find("\n### [", i + 1)
    if j == -1: j = len(s)
    block = s[i:j].rstrip("\n")
    if TAG in block:
        return
    block += f"\n- {TAG}: {text}\n"
    s = s[:i] + block + ("\n" if j < len(s) else "") + s[j:]
    p.write_text(s)

def replace_once(fname, old, new):
    p = NB / fname
    s = p.read_text()
    if old in s:
        assert s.count(old) == 1, (fname, old)
        p.write_text(s.replace(old, new))

add_update("verified.md", "V-105",
  "CORRECTION (CRAFTSMAN T042): the sub-claim 'for p>=47, min_pair L >= p' is FALSE: L_min = 50, 62, 66 at p = 53, 67, 73 "
  "(work/craftsman_T027_table.out; re-read by ARCHITECT T044). What holds: min L >= p for 79 <= p <= 457 (and at p=47,59,61,71). "
  "All other statements of this entry stand.")

replace_once("verified.md",
  "### [V-098] No-three-in-line (SCHOLAR T016, computational fact awaiting SKEPTIC audit):",
  "### [V-098] No-three-in-line (SCHOLAR T016, computational fact; audited SKEPTIC T018, see Checked by):")

replace_once("verified.md",
  "(computationally checked; awaiting SKEPTIC audit before promotion)",
  "(computationally checked; audited SKEPTIC T015, see Checked by)")

add_update("dead_ends.md", "D-049",
  "Unit fix (CRAFTSMAN T042): 6/pi^2 = 0.608 is the coefficient c in Phi >= c n^2 ln n, not a fraction of E Phi. As a fraction of "
  "E Phi, pigeonhole gives B_Phi/E Phi -> 1/2 (V-095): 0.30, 0.36, 0.40, 0.45 at n = 16, 32, 64, 1024 (work/craftsman_T012_BPhi.out). "
  "Annealed 2-regular sets reach 0.45-0.67 E Phi (n = 16..80; T031 and the witnesses above). Conclusion unchanged: below 0.822.")

add_update("dead_ends.md", "D-046",
  "Scope (INTUITIONIST T040): 'mirror-symmetric' here means the ONE-mirror class ort1 (reflection in a central axis parallel to a side); "
  "diagonal-symmetric solutions are common and were never in question. Status of the ort1 class: C-054 (Flammenkamp's Conjecture III).")

add_update("conjectures.md", "C-064",
  "Kill tests were run (CRAFTSMAN T024): X(1/2) is false by computation at n=40,80,120,160 (D-053; not proven false for all large n); "
  "HJSW 1.5n sets satisfy it (free 0.15-0.3 of the deficit, p<=401), so K2 did not kill. X(1/4): no search we can run decides it. "
  "The Lean ladder now lives in lean/Ouroboros/NoThreeInLine/Extension.lean (V-100).")

add_update("conjectures.md", "C-072",
  "Exact worst case (INTUITIONIST T040): Xmin = 17,24,42,60,74,74,127,155,165 at p = 61,101,151,211,307,401,503,701,809, i.e. 0.18p-0.29p. "
  "Lemma D scope: a not in {0,+-1}, c != 0; second corner pair (p-x0, c-x0+p),(0,c) has gcd p-x0, so X >= max(x0,p-x0) >= p/2 when x0>c. "
  "Lemma D still has no second reader. Literature (SCHOLAR T043): statement apparently new; energy bounds (Bourgain-Garaev, arXiv:1211.4184) "
  "cannot exclude one short 2-D progression in the reciprocal set of a density-1/ln p interval; Cilleruelo-Garaev (arXiv:1007.1526) covers only "
  "small balanced boxes; Garaev-Shparlinski (arXiv:2304.07953) show inverses of 1..(log p)^A can concentrate for special p (same smooth-number "
  "mechanism as lcm(1..K)<=p), so the difference-only p/ln p is likely sharp and a cp bound needs the corners.")
print("ok")
