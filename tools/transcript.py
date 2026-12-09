#!/usr/bin/env python3
"""transcript: the council's shared conversation, one file per session.

  transcript.py new SESSION --problem FILE|TEXT [--mode rediscovery|research|target]
        creates council/sessions/SESSION/ with problem.md, transcript.md, state.json, work/, members/
  transcript.py append SESSION SPEAKER [--kind KIND] < body.md      (or --text "...", or --file body.md)
        appends one turn. SPEAKER: any seat in council/members/ (VISIONARY, CRAFTSMAN, ...) or COORDINATOR
        KIND (free, short): proposal, computation, critique, literature, synthesis, breakout-result, lean, report ...
  transcript.py tail SESSION [-n 6]      the last n turns
  transcript.py since SESSION TURN       every turn after turn number TURN (what a member missed)
  transcript.py status SESSION           turn count, who spoke when, who has been quiet longest, open addresses
  transcript.py list                     all sessions and their state

Turn header format (stable, machine-readable):
  ### [T007] SKEPTIC · critique · 2026-12-09 17:02 UTC
Addressing someone: write "@CRAFTSMAN" in the body; `status` lists the open addresses.
"""
import argparse, fcntl, json, re, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESS = ROOT / "council" / "sessions"
# The council's seats: one file per member in council/members/ (move a file to members/reserve/ to retire a seat).
ORDER = ["VISIONARY", "INTUITIONIST", "HERETIC", "CRAFTSMAN", "SCHOLAR", "SKEPTIC", "ARCHITECT"]
MEMBERS = sorted((p.stem.upper() for p in (ROOT / "council" / "members").glob("*.md")),
                 key=lambda m: ORDER.index(m) if m in ORDER else len(ORDER))
HDR = re.compile(r"^### \[T(\d+)\] ([A-Z]+)(?: · ([^·]+))? · (.+)$", re.M)


def sdir(name):
    d = SESS / name
    if not d.exists():
        sys.exit(f"no session '{name}' (have: {', '.join(p.name for p in SESS.iterdir() if p.is_dir())})")
    return d


def turns(d):
    text = (d / "transcript.md").read_text()
    ms = list(HDR.finditer(text))
    out = []
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        out.append({"n": int(m[1]), "who": m[2], "kind": (m[3] or "").strip(), "at": m[4].strip(),
                    "body": text[m.end():end].strip(), "raw": text[m.start():end].rstrip()})
    return out


def state(d):
    p = d / "state.json"
    return json.loads(p.read_text()) if p.exists() else {}


def save_state(d, s):
    (d / "state.json").write_text(json.dumps(s, indent=2) + "\n")


def cmd_new(a):
    d = SESS / a.session
    if d.exists():
        sys.exit(f"session {a.session} already exists")
    (d / "work").mkdir(parents=True)
    (d / "members").mkdir()
    prob = Path(a.problem).read_text() if Path(a.problem).exists() else a.problem
    (d / "problem.md").write_text(prob.strip() + "\n")
    now = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    (d / "transcript.md").write_text(
        f"# OUROBOROS · Session `{a.session}`\n\nStarted {now} · mode: {a.mode}\n\n## The problem\n\n{prob.strip()}\n\n"
        "## The conversation\n\n")
    for m in MEMBERS:
        (d / "members" / f"{m.lower()}_notes.md").write_text(
            f"# {m} private notes · session {a.session}\n\n(Scratch memory for this member across turns. "
            "Read it at the start of every turn; append what you want to remember.)\n")
    save_state(d, {"session": a.session, "mode": a.mode, "status": "running", "started": now, "turns": 0,
                   "members": MEMBERS, "agents": {}, "phase": "opening", "notes": ""})
    print(f"created {d.relative_to(ROOT)}")


def cmd_append(a):
    d = sdir(a.session)
    who = a.speaker.upper()
    if who not in MEMBERS + ["COORDINATOR"]:
        sys.exit(f"unknown speaker {who}")
    body = a.text if a.text is not None else (Path(a.file).read_text() if a.file else sys.stdin.read())
    if not body.strip():
        sys.exit("empty turn: nothing appended")
    with (d / ".lock").open("w") as lk:  # members in a parallel round append at the same time
        fcntl.flock(lk, fcntl.LOCK_EX)
        ts = turns(d)
        n = (ts[-1]["n"] if ts else 0) + 1
        now = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
        kind = f" · {a.kind}" if a.kind else ""
        with (d / "transcript.md").open("a") as f:
            f.write(f"### [T{n:03d}] {who}{kind} · {now}\n\n{body.strip()}\n\n")
        s = state(d); s["turns"] = n; s["last_speaker"] = who; save_state(d, s)
    print(f"appended T{n:03d} ({who}{kind})")


def cmd_tail(a):
    for t in turns(sdir(a.session))[-a.n:]:
        print(t["raw"] + "\n")


def cmd_since(a):
    for t in turns(sdir(a.session)):
        if t["n"] > a.turn:
            print(t["raw"] + "\n")


def cmd_status(a):
    d = sdir(a.session)
    ts, s = turns(d), state(d)
    print(f"Session {a.session}: {s.get('status')} · mode {s.get('mode')} · phase {s.get('phase')} · {len(ts)} turns")
    last = ts[-1]["n"] if ts else 0
    for m in MEMBERS:
        mine = [t["n"] for t in ts if t["who"] == m]
        quiet = last - mine[-1] if mine else last
        print(f"  {m:12s} spoke {len(mine):3d}x, last at T{mine[-1]:03d} ({quiet} turns ago)" if mine else
              f"  {m:12s} has not spoken yet")
    # open addresses: @NAME in a turn after which NAME has not spoken
    opened = []
    for t in ts:
        for m in set(re.findall(r"@([A-Z]{6,})", t["body"])):
            if m in MEMBERS and not any(u["who"] == m and u["n"] > t["n"] for u in ts):
                opened.append((m, t["n"], t["who"]))
    if opened:
        print("Open addresses (addressed, not yet answered):")
        for m, n, by in opened:
            print(f"  @{m} by {by} at T{n:03d}")
    if ts:
        print(f"Last turn: T{last:03d} {ts[-1]['who']} ({ts[-1]['kind']})")
    agents = s.get("agents") or {}
    if agents:
        print("Agents: " + ", ".join(f"{k}={v}" for k, v in agents.items()))


def cmd_list(a):
    for d in sorted(p for p in SESS.iterdir() if p.is_dir()):
        s = state(d)
        print(f"{d.name:40s} {s.get('status', '?'):10s} {s.get('turns', 0):4d} turns  started {s.get('started', '?')}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new"); p.add_argument("session"); p.add_argument("--problem", required=True)
    p.add_argument("--mode", default="research", choices=["rediscovery", "research", "target"])
    p = sub.add_parser("append"); p.add_argument("session"); p.add_argument("speaker")
    p.add_argument("--kind"); p.add_argument("--text"); p.add_argument("--file")
    p = sub.add_parser("tail"); p.add_argument("session"); p.add_argument("-n", type=int, default=6)
    p = sub.add_parser("since"); p.add_argument("session"); p.add_argument("turn", type=int)
    p = sub.add_parser("status"); p.add_argument("session")
    sub.add_parser("list")
    a = ap.parse_args()
    SESS.mkdir(parents=True, exist_ok=True)
    {"new": cmd_new, "append": cmd_append, "tail": cmd_tail, "since": cmd_since, "status": cmd_status, "list": cmd_list}[a.cmd](a)


if __name__ == "__main__":
    main()
