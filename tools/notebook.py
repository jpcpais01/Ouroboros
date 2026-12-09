#!/usr/bin/env python3
"""notebook: the council's lab notebook, which survives across sessions.

  notebook.py verified  "statement" --how "Lean: lean/Ouroboros/X.lean (VERIFIED)" [--session S] [--by MEMBER]
  notebook.py conjecture "statement" --evidence "numcheck 50 digits at 40 points; no proof" [--session S] [--by M]
  notebook.py dead-end "claim or approach" --why "counterexample n=7 / gap at step 3: ..." [--kind false|gap|abandoned]
  notebook.py show [verified|conjectures|dead_ends]
  notebook.py promote ID --how "..."     move a conjecture to verified once it is really checked

Rules: nothing goes into verified.md without --how naming a REAL check (a Lean proof, high-precision numerics,
a symbolic check, or a complete proof reviewed by the Skeptic). Dead ends always say WHY: they are maps, not trash.
Entries get ids (V-001, C-001, D-001) so turns and write-ups can cite them.
"""
import argparse, re, sys, time
from pathlib import Path

NB = Path(__file__).resolve().parent.parent / "notebook"
FILES = {"verified": ("verified.md", "V"), "conjectures": ("conjectures.md", "C"), "dead_ends": ("dead_ends.md", "D")}
CHECK_WORDS = ("lean", "numcheck", "numeric", "digits", "symcheck", "sympy", "symbolic", "proof", "skeptic", "dimcheck")


def next_id(path, prefix):
    ids = [int(x) for x in re.findall(rf"\[{prefix}-(\d+)\]", path.read_text())] if path.exists() else []
    return f"{prefix}-{(max(ids) + 1 if ids else 1):03d}"


def add(kind, statement, fields):
    fn, pre = FILES[kind]
    p = NB / fn
    eid = next_id(p, pre)
    day = time.strftime("%Y-%m-%d", time.gmtime())
    lines = [f"\n### [{eid}] {statement.strip()}", f"- Date: {day}"]
    lines += [f"- {k}: {v}" for k, v in fields.items() if v]
    with p.open("a") as f:
        f.write("\n".join(lines) + "\n")
    print(f"added {eid} to notebook/{fn}")
    return eid


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("verified", "conjecture", "dead-end"):
        p = sub.add_parser(name); p.add_argument("statement")
        p.add_argument("--how"); p.add_argument("--evidence"); p.add_argument("--why")
        p.add_argument("--kind", choices=["false", "gap", "abandoned"]); p.add_argument("--session"); p.add_argument("--by")
    p = sub.add_parser("show"); p.add_argument("which", nargs="?", default="all")
    p = sub.add_parser("promote"); p.add_argument("id"); p.add_argument("--how", required=True)
    a = ap.parse_args()
    if a.cmd == "verified":
        if not a.how or not any(w in a.how.lower() for w in CHECK_WORDS):
            sys.exit("REFUSED: verified.md needs --how naming a real check (Lean / numcheck digits / symcheck / complete "
                     "proof reviewed by the Skeptic). Put it in conjectures until then.")
        add("verified", a.statement, {"Checked by": a.how, "Session": a.session, "By": a.by})
    elif a.cmd == "conjecture":
        add("conjectures", a.statement, {"Evidence": a.evidence or "none yet", "Status": "open", "Session": a.session, "By": a.by})
    elif a.cmd == "dead-end":
        if not a.why:
            sys.exit("REFUSED: a dead end needs --why (where and why it failed: that is the map).")
        kind = {"false": "the CLAIM is false", "gap": "the ARGUMENT had a gap (idea may still be right)",
                "abandoned": "abandoned (not refuted)"}.get(a.kind or "", None)
        add("dead_ends", a.statement, {"Kind": kind, "Why": a.why, "Session": a.session, "By": a.by})
    elif a.cmd == "show":
        for k, (fn, _) in FILES.items():
            if a.which in ("all", k):
                print((NB / fn).read_text())
    elif a.cmd == "promote":
        cp = NB / "conjectures.md"
        text = cp.read_text()
        m = re.search(rf"\n### \[{re.escape(a.id)}\] (.+?)\n(.*?)(?=\n### |\Z)", text, re.S)
        if not m:
            sys.exit(f"no conjecture {a.id}")
        vid = add("verified", m[1], {"Checked by": a.how, "Promoted from": a.id})
        cp.write_text(text.replace(m[0], m[0].replace("- Status: open", f"- Status: PROVEN -> {vid}")))


if __name__ == "__main__":
    main()
