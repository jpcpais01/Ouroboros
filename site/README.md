# Ouroboros landing page

Static site for Ouroboros (Oazy AI Research). No build step: plain HTML, CSS and JS.

## Deploy on Vercel

1. Import the repository in Vercel.
2. Set **Root Directory** to `site`.
3. Framework preset: **Other**. Leave build and output commands empty.

## Local preview

```
cd site && python3 -m http.server 8080
```

## Pages

- `index.html`: home (hero serpent in `hero.js`, short intro, council, how a session runs, latest project, painting).
- `councils/<session>.html`: one council-analysis dashboard per session, generated (do not edit by hand).
- `research.html`: every project, session by session, with results, status labels, the Thue–Morse explorer and paintings.

## Updating

- New session: add an `<li class="session">` at the top of the project's `ol.timeline` in `research.html`, update the project facts, and the "Live" pill / project card on the home page.
- New project: add an `<article>` in `research.html` and a link in the `.r-index` sidebar.
- New result: add an `<li>` under "Also from this session" tagged `t-proven`, `t-checked`, `t-believed` or `t-hoped`.
- New one-page paper: PDF and a 1100 px `.webp` of the page in `assets/`, and a `.theorem-row` card in the session's chapter (see `council/HOW_TO_RUN.md` §5a).
- Council analysis: `python3 tools/council_analysis.py build <session>` writes `councils/<session>.html`; link it with a "Council analysis" button in the session's `.ch-actions` (see `council/HOW_TO_RUN.md` §5c).
- New painting: add a `.webp` to `assets/` and a figure in the session (and on the home page if it is the latest).

Every closed council session must reach this site: see `council/HOW_TO_RUN.md` §5b for the checklist.
