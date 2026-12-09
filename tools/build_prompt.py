#!/usr/bin/env python3
"""build_prompt: assemble a council member's full prompt = THE CREED + their personality + how the council works
(with the tool list) + the session context.

  build_prompt.py MEMBER SESSION            print the spawn prompt (MEMBER: visionary craftsman skeptic scholar architect)
  build_prompt.py MEMBER SESSION --out F    write it to F
"""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build(member, session):
    c = ROOT / "council"
    creed = (c / "creed.md").read_text().strip()
    person = (c / "members" / f"{member}.md").read_text().strip()
    proto = (c / "protocol.md").read_text().strip()
    sd = f"council/sessions/{session}"
    ctx = f"""# THIS SESSION

- Session: `{session}`. Repository root: `{ROOT}` (run every command from there).
- The problem: `{sd}/problem.md`. The conversation: `{sd}/transcript.md`.
- Your private notes: `{sd}/members/{member}_notes.md`. Your work files: `{sd}/work/`.
- You are the **{member.upper()}**. Sign your turns as {member.upper()} (transcript.py does it for you).
- The Coordinator will message you each time it is your turn, saying which turns are new to you. Between turns,
  you keep your memory of the discussion; if you ever lose it, re-read the transcript and your notes.
"""
    return "\n\n---\n\n".join([creed, person, proto, ctx]) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("member", choices=["visionary", "craftsman", "skeptic", "scholar", "architect"])
    ap.add_argument("session")
    ap.add_argument("--out")
    a = ap.parse_args()
    txt = build(a.member, a.session)
    if a.out:
        Path(a.out).write_text(txt)
    else:
        print(txt)
