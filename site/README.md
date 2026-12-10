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

## Updating

- New painting: add a `.webp` to `assets/` and a `<figure class="painting">` in the gallery section.
- New result: add a card under "Also from session …" and tag it with one of `t-proven`, `t-checked`, `t-believed`, `t-hoped`, `t-open`.
- Session status lives in the `#now` section; it is static text, so update it when a session closes.
