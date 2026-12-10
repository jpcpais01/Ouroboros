# Council analysis: the fixed schema

Every closed council session gets the same dashboard (`site/councils/<session>.html`), built by
`tools/council_analysis.py` from two layers. The layout and the stats never change between sessions, so councils can be
compared side by side. See `council/HOW_TO_RUN.md` §5c for when and how.

## Layer 1: mechanical (extracted, never hand-written)

`python3 tools/council_analysis.py stats <session>` shows it. It comes from the transcript, `state.json`, `problem.md`,
`painting.json`, the notebook, `work/` and git:

| field | what | how |
|---|---|---|
| `turns[]` | number, speaker, kinds, time, title, words | transcript turn headers |
| `turns[].labels` | uses of proven / checked / believed / hoped / false-refuted-withdrawn | word counts in the turn body |
| `turns[].refs`, `addresses` | how often the turn names each other member; `@MEMBER` addresses | name matches |
| `per_member` | turns, words, kinds, label mix, notebook entries originated and filed, work files, times cited | sums of the above |
| `engagement` | member × member reference matrix | sums of `refs` |
| `notebook[]` | V/C/D entries of the session: id, statement, filer, originator, origin turn, filing turn | notebook files; filing turn bounded by the git commit that added the entry |
| `work_files[]` | every file in `work/`: author, category (code, data, note, lean), turn tag | file names |
| `span` | first and last turn time, minutes | turn headers |

The derived block adds: idea funnel, fate counts, novelty counts, Lean theorem counts per file (`theorem`/`lemma`
declarations; `sorry` counted outside comments), audits, computations, corrections.

## Layer 2: curated (`council/sessions/<session>/analysis.json`, written by whoever closes the session)

Schema id `ouroboros-council-analysis/1`. Required keys: `schema, title, project, label, question, verdict, phases,
ideas, members`. `check` enforces the enums.

```jsonc
{
  "schema": "ouroboros-council-analysis/1",
  "title": "write-up title",
  "project": "Collatz",
  "label": "Collatz · Session III",              // short name shown in the eyebrow and tab title
  "question": "one sentence: what the council was asked",
  "read_by": "who did the reading, from what",
  "verdict": { "kind": "progress-report | solved | refuted | partial",
               "headline": "one line", "summary": "three or four sentences", "stood_behind": 7 },
  "phases":  [ { "name": "...", "from": 1, "to": 8, "summary": "..." } ],          // cover every turn, in order
  "pivots":  [ { "turn": 9, "by": "ARCHITECT", "what": "how the direction changed" } ],
  "ideas":   [ { "id": "M", "name": "...", "by": ["ARCHITECT"], "turn": 9,
                 "area": "free text (trees, rates, no-go, side goal ...)",
                 "fate": "proven-lean | proven-paper | proven-modulo | checked | believed | hoped | superseded | gap | refuted | abandoned",
                 "novelty": "new | partly-known | known | n/a",
                 "lean": true,                   // has a Lean core in the library
                 "note": "one or two sentences: how it ended and why",
                 "leads_to": ["conf"] } ],       // optional: ids of ideas it turned into
  "corrections": [ { "turn": 32, "by": "SKEPTIC", "target": "INTUITIONIST", "target_turn": 29,
                     "severity": "precision | repair | error | withdrawal", "what": "..." } ],
  "members": { "SKEPTIC": { "role": "two or three words", "behaviour": "how they worked, with evidence",
                            "signature": "their main contributions, separated by ·" } },
  "lean": { "files": ["lean/Ouroboros/..."], "build": "...", "axioms": "...", "debts": ["..."] },
  "external_inputs": [ { "name": "Tao 2019", "trust": "published" } ],
  "open": ["what is left open, one line each"],
  "links": { "writeup": "url", "transcript": "url", "paper": "../assets/...pdf", "painting": "../assets/...webp",
             "chapter": "../research.html#<chapter-id>" }
}
```

### How to choose a fate

- `proven-lean`: the key statement compiles in the library with standard axioms.
- `proven-paper`: complete written proof, audited (or marked not audited in the note).
- `proven-modulo`: complete given a cited external theorem or a named hypothesis.
- `checked`: exact or high-precision computation, no proof.
- `believed` / `hoped`: conjecture with evidence / a direction.
- `superseded`: absorbed into another result, or found to be known and not pursued as ours.
- `gap`: the argument broke (the idea may still be right). `refuted`: the claim is false.
- `abandoned`: dropped or blocked without a verdict.

One idea per row. If a claim splits (a theorem proven, its hypothesis only believed), give two rows or say so in the
note. Never state a fate stronger than the write-up's label.
