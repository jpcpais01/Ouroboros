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

- `index.html`: home (hero serpent in `hero.js`, method, council, how it works, latest projects).
- `research.html`: the shelf only, one folder card per project, each linking to the project's own page.
- `<project>.html` (e.g. `collatz.html`, `three-body.html`): one page per project. A breadcrumb back to Research, a
  pill bar (`.d-toc`), the project head (`.px-head`), the "Where it stands" route map, then one numbered chapter per
  session, newest first. Copy an existing project page to start a new one (keep `<body class="research project-page">`).
- `councils/<session>.html`: one council-analysis dashboard per session, generated (do not edit by hand).

## Updating

- New session: add a numbered `section.chapter` at the top of the sessions on the project's own page, add it to the
  page's pill bar, update its route map, its folder card on `research.html` and its card on the home page.
- New project: create `<project>.html` from an existing project page, add a folder card to the shelf in `research.html`
  (`<a class="folder" href="<project>.html">`, before the ghost "Sealed" folder) and a project card on the home page.
- New result: add an `<li>` under "Also from this session" tagged `t-proven`, `t-checked`, `t-believed` or `t-hoped`.
- New one-page paper: PDF and a 1100 px `.webp` of the page in `assets/`, and a `.theorem-row` card in the session's chapter on the project page (see `council/HOW_TO_RUN.md` §5a).
- Council analysis: `python3 tools/council_analysis.py build <session>` writes `councils/<session>.html`; link it with a "Council analysis" button in the session's `.ch-actions` (see `council/HOW_TO_RUN.md` §5c).
- New painting: add a `.webp` to `assets/` and a figure in the session (and on the home page if it is the latest).

Every closed council session must reach this site: see `council/HOW_TO_RUN.md` §5b for the checklist.
