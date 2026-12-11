#!/usr/bin/env python3
"""council_analysis: one dashboard per council session, same inputs, same stats, same layout.

  council_analysis.py build SESSION          extract stats + merge the curated reading -> JSON + HTML dashboard
  council_analysis.py build --all            every session in council/sessions/
  council_analysis.py stats SESSION          print the mechanical stats only (no files written)
  council_analysis.py check SESSION          validate council/sessions/SESSION/analysis.json against the schema

Two layers, kept apart on purpose:

1. MECHANICAL (this script, deterministic, re-runnable): turns, speakers, kinds, words, timing, status labels used,
   @-addresses and cross-member references, notebook entries filed in the session (V/C/D, filer, originator, turn),
   work files (computations, Lean scratch, outputs) and the Lean library files with their theorem counts.

2. CURATED (council/sessions/SESSION/analysis.json, written by whoever closes the session after reading the whole
   record): the ideas and their fates, phases, pivots, corrections, how each member behaved, the verdict, open
   problems. Schema: council/ANALYSIS_SCHEMA.md. Without it the dashboard still renders, with the curated panels
   marked "reading pending".

Outputs:
  council/sessions/SESSION/dashboard.json        the merged record (schema ouroboros-council-dashboard/1)
  site/councils/SESSION.html                     the dashboard page (tools/dashboard/template.html + the JSON)
"""
import argparse, json, re, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESS = ROOT / "council" / "sessions"
NB = ROOT / "notebook"
TEMPLATE = ROOT / "tools" / "dashboard" / "template.html"
OUT_HTML = ROOT / "site" / "councils"
ORDER = ["VISIONARY", "INTUITIONIST", "HERETIC", "CRAFTSMAN", "SCHOLAR", "SKEPTIC", "ARCHITECT"]
HDR = re.compile(r"^### \[T(\d+)\] ([A-Z]+)(?: · ([^·\n]+))? · (.+)$", re.M)
LABELS = {  # status words the creed asks members to use, plus the failure words
    "proven": r"\bproven\b|\bproved\b|\bVERIFIED\b",
    "checked": r"\bchecked\b",
    "believed": r"\bbelieved?\b",
    "hoped": r"\bhoped?\b",
    "false": r"\bfalse\b|\brefuted\b|\bcounterexample\b|\bwithdraw(?:n|s)?\b",
}
FATES = ["proven-lean", "proven-paper", "proven-modulo", "checked", "believed", "hoped",
         "superseded", "gap", "refuted", "abandoned"]
NOVELTY = ["new", "partly-known", "known", "n/a"]
SEVERITY = ["precision", "repair", "error", "withdrawal"]


KIND_ALIAS = {"critique": "audit", "review": "stand-behind", "writeup-final": "writeup"}

def turns_of(d):
    text = (d / "transcript.md").read_text()
    ms = list(HDR.finditer(text))
    out = []
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        body = text[m.end():end].strip()
        title = ""
        for line in body.splitlines():
            s = line.strip()
            if s.startswith("## "):
                title = s[3:].strip(); break
            if s and not title:
                title = s
        # kinds may be joined with "," or "+"; a Skeptic "critique" is an audit and a "review" is a stand-behind turn
        kinds = [KIND_ALIAS.get(k.strip(), k.strip()) for k in re.split(r"[,+]", m[3] or "") if k.strip()]
        out.append({"n": int(m[1]), "who": m[2], "kinds": kinds,
                    "at": m[4].replace(" UTC", "").strip(), "body": body, "title": re.sub(r"\s+", " ", title)[:260]})
    return out


def parse_time(s):
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(s.strip(), fmt)
        except ValueError:
            pass
    return None


def notebook_entries(session):
    out = []
    for fn, typ in (("verified.md", "V"), ("conjectures.md", "C"), ("dead_ends.md", "D")):
        p = NB / fn
        if not p.exists():
            continue
        for m in re.finditer(r"^### \[([VCD]-\d+)\] (.*?)\n((?:- .*\n?)*)", p.read_text(), re.M):
            fields = dict(re.findall(r"^- ([A-Za-z ]+): (.*)$", m[3], re.M))
            if fields.get("Session", "").strip() != session:
                continue
            stmt = m[2].strip()
            # originator: the first "MEMBER Txxx" (or "(MEMBER" / "MEMBER)") in the statement, else the filer
            om = re.search(r"\b(" + "|".join(ORDER) + r")\b[ ,]*(?:T(\d{3}))?", stmt)
            tm = re.search(r"\bT(\d{3})\b", stmt)
            out.append({"id": m[1], "type": typ, "statement": stmt[:400],
                        "filed_by": fields.get("By", "").strip().upper() or None,
                        "origin": om[1] if om else (fields.get("By", "").strip().upper() or None),
                        "turn": int(om[2]) if om and om[2] else (int(tm[1]) if tm else None),
                        "kind": fields.get("Kind", "").strip() or None,
                        "status": fields.get("Status", "").strip() or None})
    return out


def git_notebook_times():
    """(id, first 60 chars of statement) -> UTC time of the commit that added it, from `git log -p notebook/`."""
    import subprocess
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "log", "--reverse", "--format=@@%ad", "--date=iso-strict", "-p",
                              "--", "notebook/"], capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return {}
    res, when = {}, None
    for line in out.splitlines():
        if line.startswith("@@") and not line.startswith("@@ "):
            try:
                when = datetime.fromisoformat(line[2:]).astimezone(timezone.utc).replace(tzinfo=None)
            except ValueError:
                when = None
        elif line.startswith("+### [") and when:
            m = re.match(r"\+### \[([VCD]-\d+)\] (.*)", line)
            if m:
                res.setdefault((m[1], m[2].strip()[:60]), when)
    return res


def work_files(d):
    out = []
    w = d / "work"
    if not w.exists():
        return out
    for p in sorted(w.iterdir()):
        if not p.is_file():
            continue
        name = p.name
        who = name.split("_")[0].upper()
        ext = "".join(p.suffixes[-2:]) if name.endswith(".gz") else p.suffix
        cat = ("lean" if ext == ".lean" else "code" if ext in (".py", ".c", ".cpp", ".jl", ".sage", ".sh", ".m")
               else "data" if ext in (".out", ".txt", ".json", ".csv", ".out.gz", ".dat", ".npz", ".gz")
               else "note" if ext == ".md" else "other")
        tm = re.search(r"_T(\d{2}[\dx])", name)
        out.append({"name": name, "who": who if who in ORDER else None, "cat": cat,
                    "turn": tm[1] if tm else None, "bytes": p.stat().st_size})
    return out


def lean_stats(paths):
    out = []
    for rel in paths:
        p = ROOT / rel
        if not p.exists():
            out.append({"path": rel, "missing": True}); continue
        t = p.read_text()
        out.append({"path": rel, "theorems": len(re.findall(r"^\s*(?:private\s+|protected\s+)?(?:theorem|lemma)\s", t, re.M)),
                    "defs": len(re.findall(r"^\s*(?:noncomputable\s+)?(?:private\s+)?(?:def|abbrev|structure|inductive)\s", t, re.M)),
                    "lines": t.count("\n") + 1,
                    # count `sorry` as a term only: strip comments and backticked mentions first
                    "sorry": len(re.findall(r"\bsorry\b", re.sub(r"`[^`]*`", "", re.sub(r"/-.*?-/|--[^\n]*", "", t, flags=re.S))))})
    return out


def mechanical(session):
    d = SESS / session
    if not (d / "transcript.md").exists():
        sys.exit(f"no transcript for {session}")
    ts = turns_of(d)
    state = json.loads((d / "state.json").read_text()) if (d / "state.json").exists() else {}
    members = [m for m in (state.get("members") or ORDER)]
    name_re = {m: re.compile(r"\b" + m + r"\b|\b" + m.capitalize() + r"(?:'s)?\b") for m in members}

    turns = []
    for t in ts:
        b = t["body"]
        words = len(re.findall(r"\S+", b))
        labels = {k: len(re.findall(v, b, re.I if k != "proven" else 0)) for k, v in LABELS.items()}
        refs = {m: len(name_re[m].findall(b)) for m in members if m != t["who"]}
        refs = {m: c for m, c in refs.items() if c}
        addr = sorted(set(re.findall(r"@([A-Z]{4,})", b)) & set(members))
        nb_ids = sorted(set(re.findall(r"\b([VCD]-\d{3})\b", b)))
        lean_hits = len(re.findall(r"\bLean\b|\.lean\b|VERIFIED", b))
        turns.append({"n": t["n"], "who": t["who"], "kinds": t["kinds"], "at": t["at"], "title": t["title"],
                      "words": words, "labels": labels, "refs": refs, "addresses": addr, "notebook_refs": nb_ids,
                      "lean_mentions": lean_hits})

    times = [parse_time(t["at"]) for t in turns]
    times = [x for x in times if x]
    nb = notebook_entries(session)
    # Two turns per entry. origin_turn: the first turn its statement names (where the idea came from).
    # turn: when it was filed. From git: the commit that added the entry bounds it to a window of turns
    # (turns after the previous notebook commit, up to the commit time); inside that window take the latest
    # turn the statement names, else the first turn citing the id, else the window's end.
    added = git_notebook_times()
    tts = [(t["n"], parse_time(t["at"])) for t in ts]
    for e in nb:
        e["origin_turn"] = e.pop("turn")
        named = [int(x) for x in re.findall(r"\bT(\d{3})\b", e["statement"])]
        first = next((t["n"] for t in ts if re.search(r"\b" + re.escape(e["id"]) + r"\b", t["body"])), None)
        guess = max(named) if named else first
        lo, hi = 1, None
        when = added.get((e["id"], e["statement"][:60]))
        if when:
            hi = max([n for n, tm in tts if tm and tm <= when] or [None], key=lambda v: v or 0)
            prev = max([w for w in set(added.values()) if w < when] or [None], key=lambda v: v or datetime.min)
            if prev:
                lo = 1 + max([n for n, tm in tts if tm and tm <= prev] or [0])
        if hi:
            e["turn"] = min(max(guess or hi, lo), hi)
        else:
            e["turn"] = guess
    wf = work_files(d)

    per = {}
    for m in members:
        mt = [t for t in turns if t["who"] == m]
        kinds = Counter(k for t in mt for k in t["kinds"])
        per[m] = {
            "turns": [t["n"] for t in mt], "words": sum(t["words"] for t in mt),
            "kinds": dict(kinds),
            "labels": {k: sum(t["labels"][k] for t in mt) for k in LABELS},
            "notebook_origin": dict(Counter(e["type"] for e in nb if e["origin"] == m)),
            "notebook_filed": dict(Counter(e["type"] for e in nb if e["filed_by"] == m)),
            "work": dict(Counter(w["cat"] for w in wf if w["who"] == m)),
            "addressed_by_others": sum(1 for t in turns if t["who"] != m and m in t["addresses"]),
            "referenced_by_others": sum(t["refs"].get(m, 0) for t in turns if t["who"] != m),
        }
    matrix = {a: {b: sum(t["refs"].get(b, 0) for t in turns if t["who"] == a) for b in members if b != a}
              for a in members}

    return {
        "session": session,
        "problem": (d / "problem.md").read_text().strip() if (d / "problem.md").exists() else "",
        "state": {k: state.get(k) for k in ("mode", "status", "started", "turns")},
        "members": members,
        "span": {"start": min(times).strftime("%Y-%m-%d %H:%M") if times else None,
                 "end": max(times).strftime("%Y-%m-%d %H:%M") if times else None,
                 "minutes": int((max(times) - min(times)).total_seconds() // 60) if times else None},
        "turns": turns,
        "per_member": per,
        "engagement": matrix,
        "notebook": nb,
        "notebook_counts": dict(Counter(e["type"] for e in nb)),
        "work_files": wf,
        "work_counts": dict(Counter(w["cat"] for w in wf)),
        "kind_counts": dict(Counter(k for t in turns for k in t["kinds"])),
        "words": sum(t["words"] for t in turns),
        "painting": json.loads((d / "painting.json").read_text()) if (d / "painting.json").exists() else None,
    }


def check(session, cur):
    errs = []
    need = ["schema", "title", "project", "label", "question", "verdict", "phases", "ideas", "members"]
    for k in need:
        if k not in cur:
            errs.append(f"missing key: {k}")
    for i, idea in enumerate(cur.get("ideas", [])):
        for k in ("id", "name", "by", "turn", "fate", "novelty"):
            if k not in idea:
                errs.append(f"ideas[{i}] missing {k}")
        if idea.get("fate") not in FATES:
            errs.append(f"ideas[{i}] {idea.get('id')}: fate '{idea.get('fate')}' not in {FATES}")
        if idea.get("novelty") not in NOVELTY:
            errs.append(f"ideas[{i}] {idea.get('id')}: novelty '{idea.get('novelty')}' not in {NOVELTY}")
    for i, c in enumerate(cur.get("corrections", [])):
        if c.get("severity") not in SEVERITY:
            errs.append(f"corrections[{i}]: severity '{c.get('severity')}' not in {SEVERITY}")
    ids = [x["id"] for x in cur.get("ideas", [])]
    for x in cur.get("ideas", []):
        for l in x.get("leads_to", []):
            if l not in ids:
                errs.append(f"idea {x['id']} leads_to unknown {l}")
    return errs


def derived(mech, cur):
    """Numbers computed from both layers, so every dashboard shows the same headline stats."""
    ideas = cur.get("ideas", []) if cur else []
    fate = Counter(i["fate"] for i in ideas)
    proven = sum(fate[f] for f in ("proven-lean", "proven-paper", "proven-modulo"))
    failed = sum(fate[f] for f in ("refuted", "gap"))
    lean = cur.get("lean", {}).get("files", []) if cur else []
    ls = lean_stats(lean)
    kc = mech["kind_counts"]
    return {
        "ideas": len(ideas),
        "fates": {f: fate.get(f, 0) for f in FATES},
        "novelty": dict(Counter(i["novelty"] for i in ideas)),
        "funnel": [
            {"stage": "proposed", "n": len(ideas)},
            {"stage": "tested", "n": sum(1 for i in ideas if i["fate"] not in ("hoped", "abandoned"))},
            {"stage": "survived", "n": sum(1 for i in ideas if i["fate"] not in ("hoped", "abandoned", "refuted", "gap", "superseded"))},
            {"stage": "proven", "n": proven},
            {"stage": "in Lean", "n": sum(1 for i in ideas if i.get("lean"))},
        ],
        "proven": proven, "failed": failed,
        "lean_files": ls,
        "lean_theorems": sum(x.get("theorems", 0) for x in ls),
        "audits": kc.get("audit", 0),
        "computations": mech["work_counts"].get("code", 0),
        "corrections": len(cur.get("corrections", [])) if cur else 0,
        "literature_turns": kc.get("literature", 0),
    }


def build(session, write=True):
    mech = mechanical(session)
    cp = SESS / session / "analysis.json"
    cur = json.loads(cp.read_text()) if cp.exists() else None
    if cur:
        errs = check(session, cur)
        if errs:
            sys.exit(f"{cp}: schema errors:\n  " + "\n  ".join(errs))
    out = {"schema": "ouroboros-council-dashboard/1", "generated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
           "mechanical": mech, "curated": cur, "derived": derived(mech, cur)}
    if not write:
        return out
    (SESS / session / "dashboard.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    OUT_HTML.mkdir(parents=True, exist_ok=True)
    tpl = TEMPLATE.read_text()
    blob = json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    title = (cur or {}).get("label") or session
    html = tpl.replace("/*__DATA__*/null", blob).replace("__TITLE__", title)
    (OUT_HTML / f"{session}.html").write_text(html)
    print(f"wrote council/sessions/{session}/dashboard.json and site/councils/{session}.html"
          + ("" if cur else "  (no analysis.json: curated panels show 'reading pending')"))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("session", nargs="?"); b.add_argument("--all", action="store_true")
    s = sub.add_parser("stats"); s.add_argument("session")
    c = sub.add_parser("check"); c.add_argument("session")
    a = ap.parse_args()
    if a.cmd == "build":
        names = sorted(p.name for p in SESS.iterdir() if (p / "transcript.md").exists()) if a.all else [a.session]
        if not names or names == [None]:
            sys.exit("give a SESSION or --all")
        for n in names:
            build(n)
    elif a.cmd == "stats":
        m = mechanical(a.session)
        print(json.dumps({k: m[k] for k in ("span", "words", "kind_counts", "notebook_counts", "work_counts")}, indent=1))
        for mem, p in m["per_member"].items():
            print(f"{mem:13s} turns={len(p['turns']):2d} words={p['words']:6d} nb_origin={p['notebook_origin']} work={p['work']}")
    elif a.cmd == "check":
        cp = SESS / a.session / "analysis.json"
        errs = check(a.session, json.loads(cp.read_text()))
        print("OK" if not errs else "\n".join(errs))
        sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
