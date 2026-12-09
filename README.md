# OUROBOROS

*The serpent that eats its own tail: ideas that fail feed the next ones, and everything connects back to everything else.*

OUROBOROS is a council of seven Claude Opus agents that works like a group of brilliant mathematicians and
physicists. Its purpose is real research: prove theorems, find new connections between areas of mathematics and
physics, or reach a given target result. There is no custom model and no external AI: the council itself is the
system, run inside Claude Code. Its quality comes from three things:

- **Who the members are**: [the creed](council/creed.md) and [seven temperaments](council/members/),
  every one of them a thinker: the Visionary, the Intuitionist, the Heretic, the Craftsman, the Scholar, the Skeptic and
  the Architect.
- **How they talk**: a free conversation among peers in one shared transcript, lightly moderated
  ([how the council works](council/protocol.md)).
- **What they can reach**: Python, SymPy, mpmath, dimensional analysis, literature search, Lean 4 + Mathlib, and a
  lab notebook that survives across sessions. Every check reports *what* failed, *where*, and *by how much*.

## Layout

```
council/
  creed.md            THE CREED: every member reads it first
  members/            the seven personalities (one file per seat)
  protocol.md         how the council works + the tool list (part of every member's prompt)
  HOW_TO_RUN.md       the Coordinator's exact procedure: spawn, choose speakers, save, close, resume
  painter.md          the court painter: an SVG painting of each session (not a council member)
  paintings/          the filed paintings + styles.jsonl (style rotation)
  sessions/<name>/    problem.md, transcript.md, state.json, members/*_notes.md, work/, writeup.md
notebook/
  verified.md         checked facts, with HOW they were checked
  conjectures.md      open claims and their evidence
  dead_ends.md        what failed and WHY (maps, not trash)
tools/
  numcheck.py         high-precision identity testing with failure diagnosis (mpmath)
  symcheck.py         symbolic checks: residuals, series, limits, solve, integrate (SymPy)
  dimcheck.py         dimensional analysis with per-term diagnostics
  leancheck.py        Lean compile with exact line, unsolved goal, sorry and axiom report
  notebook.py         read/write the lab notebook (refuses unchecked "verified" entries)
  transcript.py       the shared conversation: new, append, tail, since, status
  build_prompt.py     assemble a member's prompt (creed + personality + protocol + session)
  painter.py          art direction, preview, filing for the session painting
  env.sh, install_lean.sh
lean/                 Lean 4 + Mathlib project (Ouroboros library)
```

## Running a session

See [council/HOW_TO_RUN.md](council/HOW_TO_RUN.md).

*Bold, beautiful, rigorous: a council that believes it can do what has never been done, and is honest enough to
know when it has.*
