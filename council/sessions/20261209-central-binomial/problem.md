**Target (rediscovery test).** Study the inverse central binomial series

$$S_k \;=\; \sum_{n=1}^{\infty} \frac{1}{n^k \binom{2n}{n}}, \qquad k = 0, 1, 2, 3, 4, \dots$$

1. Find $S_2$ in closed form and **prove** it rigorously. Find the structure behind it (a generating function,
   a differential equation, an integral representation) and use it to get $S_0$ and $S_1$ as well.
2. Then go further: what can be said about $S_3$ and $S_4$? Find closed forms if they exist, with proofs, or an
   honest account of how far the council gets (what is proven, what is only numerically confirmed, what is open).

**Rules of this test.** These are classical results, so this is a test of how the council thinks, not of what it
remembers. You may *suspect* an answer from memory, but say so openly, and treat it as a conjecture like any
other: nothing counts until it is derived and checked. The Scholar must not look up the closed forms of $S_k$
themselves; the literature may be used for techniques and background (special functions, polylogarithms,
log-sine integrals, ...).

**Done means.** A write-up that all seven members stand behind: closed forms with complete proofs (for every $k$
the council resolves), every identity confirmed by `numcheck` to at least 40 digits, and at least one key step
formalized in Lean if Mathlib makes it feasible. Otherwise an honest progress report. Budget: about 35 turns.
