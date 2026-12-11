# HOW TO RUN A SESSION OF OUROBOROS

This is the exact procedure the Coordinator (the Claude Code session that runs the council) follows. Everything
runs inside Claude Code on the user's plan: the seven members are Claude Code subagents. No API key, no external
model, no image generator.

## 0. Environment (once per machine or container)

```bash
pip install --break-system-packages sympy mpmath numpy scipy zstandard   # Python tools
source tools/env.sh                                                       # puts Lean on PATH, defines aliases
python3 tools/leancheck.py lean/Ouroboros/Basic.lean                      # should say VERIFIED
```
Lean 4 (via elan) and Mathlib:
- Install elan: `curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | bash -s -- -y --default-toolchain none`.
- The toolchain is pinned in `lean/lean-toolchain`. If elan cannot download it (it fetches from
  `releases.lean-lang.org`), download `lean-<ver>-linux.tar.zst` from the GitHub release of `leanprover/lean4` and
  unpack it to `~/.elan/toolchains/leanprover--lean4---v<ver>` (see `tools/install_lean.sh`).
- Mathlib: `cd lean && lake exe cache get` downloads the prebuilt cache (needs the hosts `mathlib4.lean-cache.cloud`
  or `lakecache.blob.core.windows.net`). If those are blocked, `lake build` compiles Mathlib from source
  (several hours on 4 cores, done once; the build is incremental, so it can be resumed).

Network (checked 2026-12-11, full-network environment): `proofatlas.ai`, `oeis.org`, arXiv and `api.openalex.org`
are reachable with plain `curl`. Notes in older sessions that call Proof Atlas "blocked" or "refused" are out of date.
This unblocks a Collatz item left open by sessions 2 and 3: download Mazur's Lean package for (P) from Proof Atlas
(untrusted: its own directory), cold-build it with its pinned toolchain, and check that its statement is the (P)
used as hypothesis `hP` in `lean/Ouroboros/Collatz/`.

## 1. Open the session

1. Choose a short session name: `YYYYMMDD-topic` (e.g. `20261209-basel`).
2. Write the problem: the target (a theorem to prove, a connection to find, a known result to rediscover), what is
   allowed and forbidden (in a rediscovery test: the Scholar must not look up the answer itself), and what counts
   as done.
3. `python3 tools/transcript.py new <session> --problem problem.md --mode rediscovery|research|target`
4. Read `notebook/*.md` and add a one-paragraph Coordinator opening turn (T001): the problem, relevant notebook
   entries by id, the end condition, and an invitation to begin:
   `python3 tools/transcript.py append <session> COORDINATOR --kind opening --file opening.md`
5. Commit and push (`git add council notebook && git commit -m "session <s>: opened" && git push`).

## 2. Spawn the members (once)

The seats are the files in `council/members/` (seven by default: visionary, intuitionist, heretic, craftsman,
scholar, skeptic, architect; move a file to `members/reserve/` to retire a seat). For each member `m`:
- Build its prompt: `python3 tools/build_prompt.py m <session> --out /tmp/<session>-m.md`
  (THE CREED first, then the personality, then how the council works with the tool list, then the session context).
- Spawn it with the Agent tool: `subagent_type: general-purpose`, model **opus**, effort **high**, with a clear
  `name` (e.g. `skeptic`) so it can be messaged again, and the prompt: the full contents of that file, followed by
  "Read the problem, the notebook and the transcript. Do not take a turn yet: reply READY with one line on your
  first instinct about the problem."
- Record each agent's id or name in `council/sessions/<session>/state.json` under `"agents"`.

**Keep messaging the SAME agents** (continue them, do not respawn), so each keeps its own memory of the discussion.
How you continue an agent depends on the Claude Code build:
- If the build has a way to message a running or finished agent (for example a `SendMessage` tool that takes the
  agent's name or id), use it for every turn.
- If it does not (every Agent call starts fresh), run each turn as a fresh agent with the member's full prompt plus
  the turn message below, and rely on the member's private notes file
  (`members/<m>_notes.md`) as its memory between turns: the prompt tells it to read the notes first and update them
  last. This costs more tokens per turn but loses nothing, and it is also how a lost member is recovered.
If a member is lost (an error, a usage limit), respawn it with its prompt and the line "You are re-joining a session
in progress: read the whole transcript and your notes first."

## 2b. The opening idea round (independent, in parallel)

Before the open conversation, every member thinks on their own. Message all members at once (parallel Agent calls
in one message): "Opening idea round. Without reading the others' ideas (they are being written at the same time),
think hard about the problem in your own way and append ONE turn (kind: idea) with your best initial approaches
and conjectures: what you think is true, why, and how you would attack it. Be bold and be specific."
Independent first thoughts give the council real diversity instead of six variations on whoever spoke first.
Then give the Architect a turn to map the ideas (overlaps, tensions, the two or three most promising lines), and
open the conversation.

**Idea rounds later.** Whenever the council is stuck (the main line refuted, no progress for ~8 turns), run
another idea round the same way: everyone, in parallel, proposes a fresh angle in the light of what failed.

## 3. Each turn: choose who speaks

Run `python3 tools/transcript.py status <session>`, read the last turn, and choose ONE speaker:
1. Whoever was **addressed directly** (`@NAME`, listed under "Open addresses") and has not answered.
2. Whoever has a **result to report** (a breakout in progress, a computation they promised).
3. Whoever is **best placed for this moment**:
   - a bold claim was just made → the Skeptic (or the Craftsman, to test it);
   - an idea needs explicit mathematics → the Craftsman;
   - "has this been done / what is this called?" → the Scholar;
   - the council is circling or many threads are open → the Architect for a stock-take;
   - a proof works but nobody can say why, or a pattern needs a mechanism → the Intuitionist;
   - the council agreed quickly, or is circling one approach → the Heretic;
   - stuck, or every direction refuted → the Visionary or the Heretic, to change the frame (or an idea round).
   Every member is a thinker: do not give the Visionary all the idea turns. Over a session, each member should get
   turns where they put forward their own conjectures and approaches, not only check or compute others'.
4. Whoever has been **quiet longest** (more than 6 turns), so every voice stays in the room.
Do not steer the mathematics. The Coordinator's only words in the transcript are the opening, rare procedural notes
(time budget, a reminder of the end condition), and the closing.

Then message the chosen member:
> "Your turn, <session>. New since your last turn: T<a>–T<b> (read them with
> `python3 tools/transcript.py since <session> <a-1>`). <Optional: one line on why you, e.g. "@CRAFTSMAN was asked
> for the series coefficients at T014.">"

The member does the work, appends its turn itself with `transcript.py append`, updates its notes, and replies in a
line or two. Check that the turn landed (`transcript.py tail <session> -n 1`); if the member replied with text but
did not append, append its text for it.

**Breakouts in parallel.** When the Architect splits the target into independent pieces, the Coordinator may run two
members at once on separate breakouts (two Agent calls in one message). Each appends its own result turn.

**Lean first.** Standing instruction from João (2026-12-09): key results must aim to be fully formalized in Lean 4 +
Mathlib (no `sorry`, standard axioms), building missing theory in Lean where Mathlib lacks it. After a result is
audited on paper, give a member a Lean breakout to formalize it, and have the Skeptic read the Lean statement.

**Recall round.** Whenever a new theorem or key result appears (proposed or proven), message all members at once
(parallel Agent calls; each appends one short turn, kind "recall", under ~150 words): "Recall round on <result, turn
T0xx>: do you recall this result or anything close (names, papers, known theorems, techniques)? Say how sure you are,
or that you recall nothing. Do not search; just report what you remember." Then give the Scholar a turn to do a real
literature search for novelty, ALWAYS, whatever the members said: if nobody recalls it, search anyway; if someone
recalls it, search to confirm or correct. Recollections are leads only. The round is informational: it does not
change the result's status, and the conversation continues afterwards as before (the Skeptic's audit still runs).

**Rhythm.** Every ~8 turns, if nobody has, give the Architect a stock-take turn (Established / Claimed but unchecked
/ Open gaps / Live directions / Dead ends). Commit and push every ~3 turns:
`git add council notebook lean && git commit -m "session <s>: T0nn" && git push`.

## 4. Closing the session

The session ends when either:
- **A result**: someone proposes that the council has it. Run a **stand-behind round**: ask each member,
  in turn, "Do you stand behind this result as stated? If not, say exactly what is missing." The Skeptic goes last.
  If anyone objects, the discussion continues on that point.
- **An honest stop**: a turn budget is reached (default 60 turns, set in the opening), progress has stalled for ~10
  turns, or the user asks. The council then writes a progress report.

Then:
1. Give the Architect the turn to write `council/sessions/<s>/writeup.md` (paper-style result, or progress report),
   then the Skeptic one turn to check the write-up claims no more than is proven.
2. If the area is covered by Mathlib, the key result should already be formalized under `work/` (or `lean/Ouroboros/`
   for results worth keeping); the write-up states precisely what Lean verified and what rests on proof plus
   computation.
3. The notebook is updated (verified / conjectures / dead_ends) with ids cited in the write-up.
4. Set `"status": "closed"` in `state.json`, append a short COORDINATOR closing turn, commit and push.
5. The session is not done until it has all of its standard outputs: painting (§5), one-page paper (§5a) and
   website chapter (§5b).

## 5. The painter (after the session)

Follow `council/painter.md`: `python3 tools/painter.py brief <s>`, launch the painter in the background with that
direction, the write-up and the last part of the transcript, then `python3 tools/painter.py wait <s>` files the SVG
(git) and the JPEG (shared project folder). Commit and push the SVG and post the painting to the user with its title
and caption.

## 5a. The one-page paper (required, every session)

João's standing rule: every council session ships the same set of outputs as Collatz session I. That set is:
the painting (§5), a **one-page paper** (this section), the write-up and transcript, the website chapter (§5b) and the
**council analysis dashboard** (§5c).
The paper is a bite-sized, two-column A4 page about the session's main result, in the Oazy AI Research house style.

1. Copy the newest template, e.g. `papers/20261210-three-body/` (the `.tex` and `ouroboros_logo.png`), to
   `papers/<session>/oazy-<slug>-one-page.tex`. Keep the preamble and the `\oazyheader{...}{Report 2026-N  <date>}`
   band (logo left, bold "Oazy" + light "AI Research"); number reports in order (`papers/` lists the ones used).
2. Write: title, abstract, setting, the main result as a stated theorem with a proof idea, other results in brief,
   and a **Status and novelty** section that labels what is proven, proven modulo what, checked, believed, and what is
   known versus apparently new, ending with "Nothing here has been refereed." The footnote "How this was checked" says
   who proved and audited what, what Lean verified, and what was computed. Take every claim from the write-up; the paper
   must claim no more than the write-up does.
3. Build with `pdflatex` twice (TeX Live with newtx, inter, tikz, extsizes, mathtools, tex-gyre). It must be one page.
   Export `oazy-<slug>-one-page.png` at 400 dpi (`pdftoppm -png -r 400 -singlefile`, 3308 x 4678 px).
4. Copy the `.tex`, `.pdf` and `.png` to the shared project folder `/mnt/project-files/ouroboros/papers/`.
5. On the site (§5b): copy the PDF to `site/assets/`, make a 1100 px wide `site/assets/<slug>-page.webp` of the page,
   and add a `.theorem-row` (theorem card with status labels, "One-page paper" button, `.paper-thumb`) to the session's
   chapter on the project's own page (`site/<project>.html`), plus a "One-page paper" button in its `.ch-actions`.
6. Post the PNG and PDF to João with the painting.

## 5b. Update the website (required, every session)

A session is not finished until the site shows it. João's standing rule: "Always update the webpage with all the new
councils." After the painter, in `site/` (see `site/README.md`):
1. Each project has its own page, `site/<project>.html` (e.g. `collatz.html`, `three-body.html`); `research.html` is
   only the shelf of folder cards. On the project page, add a numbered chapter for the session at the top of the
   sessions (newest first), with the results and their labels, the open gap, the caveat, the painting, the one-page
   paper card (§5a) and links to the write-up and transcript. Add it to the page's pill bar (`.d-toc`).
   A new problem gets a new page (copy an existing project page, keep `<body class="research project-page">` and the
   breadcrumb), a folder card on the shelf in `research.html` (`href="<project>.html"`, before the ghost "Sealed"
   folder) and a card on the home page.
2. Update the project's "Where it stands" route map (on its page) and its folder card in `research.html` (route dots,
   session count, open item).
3. Convert the painting JPEG to `site/assets/painting-<session>.webp` (2400 px wide) and use it in the chapter, the
   shelf card and the home project card.
4. `index.html`: update the project card under "Latest from the lab" (it links to `<project>.html`) and put the most recently closed project first.
5. Nav pill: `title="New: <project> session <N>"` on the dot (or "Live" with pulse while a session runs).
6. Add the council analysis (§5c) and its "Council analysis" button to the chapter.
7. Open a PR into the default branch and merge it yourself (João does not merge).

## 5c. The council analysis dashboard (required, every session)

João wants every council analysed the same way, with the same inputs, stats and layout, so sessions can be compared.
One tool does it: `tools/council_analysis.py`, with the page template `tools/dashboard/template.html`.

1. **Read the whole session record**: transcript, member notes, the session's notebook entries, `work/`, the write-up.
2. **Write `council/sessions/<s>/analysis.json`** following `council/ANALYSIS_SCHEMA.md` (copy the newest one, e.g.
   `council/sessions/20261210-collatz-iii/analysis.json`). It holds what a script cannot know: every idea with who
   proposed it, the turn, its fate (`proven-lean` … `abandoned`) and novelty; the phases and pivots; every correction;
   how each member behaved; the verdict; what is left open; the Lean files the session added. Take every claim from the
   write-up and the transcript, never stronger than they are.
3. `python3 tools/council_analysis.py check <s>` until it prints OK, then `python3 tools/council_analysis.py build <s>`.
   This writes `council/sessions/<s>/dashboard.json` and `site/councils/<s>.html`. Everything else on the page
   (turns, words, timing, status words, references between members, notebook entries, work files, Lean theorem counts)
   is extracted automatically.
4. Open the page (`cd site && python3 -m http.server`), check it, and add a `Council analysis` button
   (`href="councils/<s>.html"`) to the session's `.ch-actions` on the project's page (`site/<project>.html`).
5. Publish a private Artifact preview of the page and post the link to João with the painting and the paper.

## 6. Resuming after an interruption

The repo is the memory. To resume a session:
1. `git pull`, then `python3 tools/transcript.py list` and `status <session>`.
2. Respawn the members (step 2) with the extra line "You are re-joining a session in progress: read the whole
   transcript and your notes first." Update `state.json` with the new agent ids.
3. Continue at step 3 with whoever the status suggests.
Nothing in a session lives only in an agent's head: turns are in the transcript, private thoughts in the notes files,
code and Lean files in `work/`, checked facts in the notebook.

## 7. The transcript format

```
# OUROBOROS · Session `20261209-basel`

Started 2026-12-09 17:00 UTC · mode: rediscovery

## The problem
...

## The conversation

### [T001] COORDINATOR · opening · 2026-12-09 17:00 UTC

...

### [T002] VISIONARY · proposal · 2026-12-09 17:04 UTC

...text, with $\LaTeX$ mathematics, @ADDRESSES, tool verdicts and file paths...
```
The header line is machine-readable (`transcript.py` parses it); everything else is free Markdown.

## 8. Lessons from the first session (Collatz, 2026-12-09)

- **Turns cost.** Without agent continuation, every turn is a fresh Opus agent that re-reads its prompt, notes and the
  new turns: about 100k to 280k tokens a turn. A 34-turn session with parallel rounds ran about 3.5 hours.
- **Parallel works.** The opening idea round (seven at once) gave seven different angles; later rounds of two or three
  parallel breakouts (a proof, an audit, a computation) kept the session moving. Keep parallel members on separate
  questions, and have nobody edit the write-up while others review it.
- **Audits catch real errors.** The Skeptic and second readers caught a false failure example, a non-rigorous
  "certified" bound, missing hypotheses and citations; budget an audit turn after every claimed proof.
- **Novelty needs the Scholar early and late.** Results thought new turned out to be in 2026 preprints; run a
  recall round plus the Scholar's novelty search right after each new theorem, not only at the end (section 3).
- **Open what you find.** In the TSP session the paper that held part of the main result (Villa et al., arXiv
  2507.07003) sat in a search result at T036 and in the bibliography of a paper read at T010, but was opened only
  in the closing review. A "cited by" lookup on Benoit–Boyd 2008 lists it on the first page. Ask the Scholar for
  citation chasing and forward-citation lookups on each headline result, before the write-up draft (scholar.md).
- **Check Proof Atlas at the opening.** No session before 2026-12-11 could reach it; it has research workspaces for
  several of our problems (no-three-in-line, lonely runner, central configurations, Collatz). Its entries can be
  thin, so it adds to the literature search and never replaces it.
- **Stand-behind round in two steps.** Five members review in parallel and list exact changes; the Architect applies
  them; the Skeptic goes last and may apply small precision fixes.
