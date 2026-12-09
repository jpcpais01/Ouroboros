#!/usr/bin/env python3
"""leancheck: compile a Lean 4 + Mathlib file and report EXACTLY what failed and where.

  leancheck.py FILE.lean                 check a file (anywhere; it is compiled inside the lean/ project)
  leancheck.py - --name my_lemma         read the Lean source from stdin, save it as lean/Ouroboros/Scratch/my_lemma.lean
  leancheck.py FILE.lean --axioms thm    also print the axioms `thm` depends on (catches sorry / unsound axioms)

Report:
  * every error with its line:column, the source line, and the full message. For a failed tactic proof the message
    contains the UNSOLVED GOAL: the precise statement still missing, which is often exactly the lemma to find
    (search Mathlib for it, or prove it as a separate step).
  * every `sorry` (the proof is INCOMPLETE, not proven) and other warnings
  * the statements of the theorems in the file, so a reader can check they say what was meant
    (a compiled theorem with the wrong statement proves the wrong thing; watch for ℕ subtraction and division,
    `/` by zero being 0, coercions, and missing or extra hypotheses)
Verdict: VERIFIED (no errors, no sorry, standard axioms only) | INCOMPLETE (sorry) | ERRORS | ENVIRONMENT PROBLEM.
"""
import argparse, os, re, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEAN = ROOT / "lean"
SCRATCH = LEAN / "Ouroboros" / "Scratch"
STD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
MSG = re.compile(r"^(?P<file>[^\n:]+\.lean):(?P<line>\d+):(?P<col>\d+): (?P<sev>error|warning|info)(?:\([^)]*\))?: ?(?P<msg>.*)$")


def lake():
    for c in [shutil.which("lake"), str(Path.home() / ".elan/bin/lake")]:
        if c and Path(c).exists():
            return c
    return None


def parse(out):
    msgs, cur = [], None
    for line in out.splitlines():
        m = MSG.match(line)
        if re.match(r"^'[^']+' (depends on axioms|does not depend on any axioms)", line):
            cur = {"file": "", "line": 0, "col": 0, "sev": "info", "msg": [line]}
            msgs.append(cur)
        elif m:
            cur = {**m.groupdict(), "line": int(m["line"]), "col": int(m["col"]), "msg": [m["msg"]] if m["msg"] else []}
            msgs.append(cur)
        elif cur is not None:
            cur["msg"].append(line)
    return msgs


def statements(src):
    out, lines = [], src.splitlines()
    for i, l in enumerate(lines):
        if re.match(r"\s*(theorem|lemma|def|abbrev|instance)\b", l):
            stmt = [l.rstrip()]
            j = i + 1
            while ":=" not in " ".join(stmt) and j < len(lines) and j < i + 12:
                stmt.append(lines[j].rstrip()); j += 1
            s = " ".join(x.strip() for x in stmt)
            out.append((i + 1, s.split(":=")[0].strip()))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--name", default=None, help="name for a snippet read from stdin")
    ap.add_argument("--axioms", nargs="*", default=[], help="theorem names whose axioms to print")
    ap.add_argument("--timeout", type=int, default=900)
    a = ap.parse_args()
    lk = lake()
    if not lk:
        print("VERDICT: ENVIRONMENT PROBLEM: `lake` not found. Run `source tools/env.sh` (installs PATH to ~/.elan/bin).")
        return 3
    if a.file == "-":
        SCRATCH.mkdir(parents=True, exist_ok=True)
        path = SCRATCH / f"{a.name or 'snippet_' + time.strftime('%Y%m%d_%H%M%S')}.lean"
        path.write_text(sys.stdin.read())
    else:
        path = Path(a.file).resolve()
    src = path.read_text()
    run_path = path
    if a.axioms:
        run_path = path.with_name(path.stem + "__axioms.lean")
        run_path.write_text(src + "\n" + "\n".join(f"#print axioms {n}" for n in a.axioms) + "\n")
    t0 = time.time()
    try:
        r = subprocess.run([lk, "env", "lean", str(run_path)], cwd=LEAN, capture_output=True, text=True, timeout=a.timeout)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        print(f"VERDICT: TIMEOUT after {a.timeout}s (a tactic like simp/nlinarith/decide may be looping or too slow; "
              "split the proof or give the tactic explicit lemmas).")
        return 2
    finally:
        if run_path != path:
            run_path.unlink(missing_ok=True)
    dt = time.time() - t0
    print(f"File: {path}  ({dt:.1f}s)")
    if "object file" in out and "does not exist" in out or "unknown package" in out:
        print("VERDICT: ENVIRONMENT PROBLEM: Mathlib is not built/downloaded yet. See council/HOW_TO_RUN.md (Lean setup).")
        print(out[:1500])
        return 3
    msgs = parse(out)
    lines = src.splitlines()
    errors = [m for m in msgs if m["sev"] == "error"]
    sorries = [m for m in msgs if m["sev"] == "warning" and "sorry" in " ".join(m["msg"])]
    warns = [m for m in msgs if m["sev"] == "warning" and m not in sorries]
    infos = [m for m in msgs if m["sev"] == "info"]
    bad_axioms = []
    for m in infos:
        text = "\n".join(m["msg"])
        if "depends on axioms" in text or "does not depend on any axioms" in text:
            ax = re.findall(r"\[([^\]]*)\]", text)
            used = {x.strip() for x in (ax[0].split(",") if ax else []) if x.strip()}
            extra = used - STD_AXIOMS
            print(f"AXIOMS: {text.strip()}" + (f"   <- NON-STANDARD: {sorted(extra)}" if extra else "   (standard)"))
            bad_axioms += sorted(extra)
    for m in errors:
        src_line = lines[m["line"] - 1] if 0 < m["line"] <= len(lines) else ""
        print(f"\nERROR at line {m['line']}, col {m['col']}:\n  {m['line']:4d} | {src_line}\n       | {' ' * m['col']}^")
        body = "\n".join(m["msg"]).rstrip()
        print("  " + body.replace("\n", "\n  "))
        if "unsolved goals" in body:
            print("  HINT: the goal(s) above are exactly what remains to prove at this point. Is it a known Mathlib lemma "
                  "(try `exact?`, `apply?`, `simp?`), a missing hypothesis, or a real gap in the argument?")
        if "unknown identifier" in body or "unknown constant" in body:
            print("  HINT: a lemma name that does not exist (names change between Mathlib versions). Search with `exact?` "
                  "or `#check`, or grep lean/.lake/packages/mathlib/Mathlib.")
    for m in sorries:
        print(f"\nSORRY at line {m['line']}: {' '.join(m['msg'])}")
    for m in warns[:10]:
        print(f"\nwarning at line {m['line']}: {' '.join(m['msg'])[:300]}")
    other = [m for m in infos if not any("axioms" in x for x in m["msg"])]
    for m in other[:10]:
        print(f"\ninfo at line {m['line']}: " + "\n  ".join(m["msg"])[:1500])
    if not msgs and r.returncode != 0:
        print(out[:3000])
    print("\nSTATEMENTS in this file (check they say what was meant):")
    for ln, s in statements(src):
        print(f"  {ln:4d}: {s}")
    if errors or r.returncode != 0:
        print(f"\nVERDICT: ERRORS ({len(errors)}). The statement is NOT verified. Distinguish: wrong statement? missing lemma? "
              "tactic failure on a true step?")
        return 1
    if sorries or "sorryAx" in bad_axioms:
        print(f"\nVERDICT: INCOMPLETE: compiles, but uses sorry ({len(sorries)} place(s)). NOT a proof.")
        return 1
    if bad_axioms:
        print(f"\nVERDICT: COMPILES but depends on non-standard axioms {bad_axioms}. Not a clean proof.")
        return 1
    print("\nVERDICT: VERIFIED: compiles with no errors and no sorry" + (" and standard axioms only." if a.axioms else
          ". (Add --axioms <name> to confirm the axioms.)") + " Now check the STATEMENTS above mean what was claimed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
