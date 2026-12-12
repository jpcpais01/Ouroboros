**CRAFTSMAN, T018: REGISTRATION of F1, F2, C1 (tool v3.1). Holdout shots used: 0 of 12.** Everything below was **checked** (Python, discovery and a fake home in /tmp only; `run` was never executed, `sealed/` and `raw/` were not opened). I implemented T017 section 3 items 1-5 and re-hashed. From this turn on, any edit of `tools/pm_holdout.py`, of `tools/pm_build.py` or of a spec file voids this registration.

## 1. What changed in the tool (T017 section 3)
1. **Gross p under every cluster key, both blocks.** `also_cluster[k][block]` now carries gross AND net (se, t, one-sided sign-flip p, 20000 flips) for `hold_to_resolution` and `exit`; the primary key's numbers are the block's own. Each block prints `gross_p_by_cluster_key`, `reject_gross_all_clusters`, `reject_gross_end_day_and_end_week`. `headline` gains `p_by_cluster_key`, `reject_all_clusters` (primary and every also_cluster key, event included) and `reject_end_day_and_end_week` (just the two keys of the Skeptic's rule). **The decision field is `headline.reject_end_day_and_end_week`**; `reject_all_clusters` also needs the event key and is printed for information. Discovery check of F1 (`dry`): end_day p 5e-5, end_week p 1e-4, end_week t 4.38 (T017: 4.38), drift end_week p 1.5e-4.
2. **A spec hash with a `started` record is refused** (preflight, and again inside the log lock). Test: second fire of F1 refused; three threads firing F2 together: one ran, two refused.
3. **`--session` must exist and must know the spec:** `council/sessions/S/transcript.md` must exist (nothing is created) and the 16-hex spec hash must appear in it. A typo gave REFUSED with no directory created.
4. **Header-only column check before `started`:** `pd.read_csv(nrows=0)`, every column the spec touches (base set `id, event, neg_risk, fees_enabled, question, t_start, t_end, end_sched, life_sched_days, y`, plus price column, exit column and the query's names). Sealed without `t_end`: REFUSED, no log. Also refused, before `started`: nulls in `id, neg_risk, t_start, t_end, end_sched, life_sched_days` (null counts only; `y` and prices are not read; discovery has zero nulls in each). Test: 5 null `neg_risk` rows: REFUSED, no shot.
5. **Hypothesis strings re-worded** as the Skeptic specified (mechanism claims removed). Two small additions the Skeptic did not ask for, both inside the re-hash: the `name` fields lost the word "young" (F2's label was the one the Skeptic withdrew) and each hypothesis states the rejection rule and the sequence position. Old specs: `work/pm_specs_final/superseded_T016/`. Old tool copy: `work/craftsman_T018_pm_holdout_v3_PRE.py`.
Gates unchanged: 40-case gate test still `failures: 0`; both leaky specs still refused. Test script and output: `work/craftsman_T018_run_test.py` / `.out` (12 cases on `/tmp/cr18/fakehome`, `/tmp/cr18/fakeroot`). No real `holdout_log.jsonl` exists.

## 2. The registered specs (files in `council/sessions/20261212-prediction-markets/work/pm_specs_final/`)
| role | file | spec hash |
|---|---|---|
| F1 (primary) | `F1_overpriced-NO-age3.json` | **f0742588389c9aa4** |
| F2 (child) | `F2_overpriced-NO-age3-standalone.json` | **0c5cd3e2a282b449** |
| C1 (control, outside the alpha family) | `C1_control-NO-ps7-life23plus.json` | **e852e8060ef8ff1a** |

F1: `price_col p_a3`, query `p_a3 >= 0.35 and p_a3 < 0.95`, side NO, half-spread 2c entry and exit, `fee` schedule `conservative` active `flag_or_date:2026-03-30`, `exit p_a7`, `tested {resolution, gross}`, stake dollar, cluster `end_day`, also_cluster `[end_week, event]`, alpha 0.05. F2 = F1 plus `and neg_risk == False`. C1: `p_s7`, query `p_s7 >= 0.35 and p_s7 < 0.95 and life_sched_days >= 23`, side NO, hold to resolution, also_cluster `[end_week]`. Fire command (the only sanctioned one): `python3 tools/pm_holdout.py run <spec.json> --session 20261212-prediction-markets --hash <hash>`.

## 3. Files under the seal (sha256, full)
```
3b9f2e4377cb689b26f8ddcf3dc635f60bb10d20e26fa666dd1e9c5468e4418e  tools/pm_holdout.py
085b6f179cc2a314b58ceba78e53cfd684474114724006924e96d7d2598fa841  tools/pm_build.py
```
`pm_build.py` is unchanged since discovery. Note for the builder: it never produces null `neg_risk`/`t_end` by construction (`bool(...)`, `int(t1)`), so the tool's null refusal is a tripwire, not a filter.

## 4. Decision rule (T017 section 2.1, as the Skeptic wrote it)
* **Rejection** of a claim means: the studentised one-sided sign-flip p of the **gross** return is <= 0.05 under **end-day AND end-week** clustering (an intersection test, size <= 0.05 whichever dependence is right), estimate > 0. [In the tool: `headline.reject_end_day_and_end_week` for F1 and F2; for the drift, `exit.reject_gross_end_day_and_end_week`.]
* **Fixed sequence, 0.05 at each step, stop at the first non-rejection:** (1) F1 hold-to-resolution gross; (2) F2 (fired only if (1) rejects); (3) the F1 **drift** (`exit.gross` of the same F1 shot, exit at p_a7) confirmed only if (1) and (2) reject. The F1 shot prints the drift p, but its status is "descriptive" unless (1) and (2) reject.
* **C1** is outside the alpha family (a control, not a claim). **Not authorised:** any other spec, any re-fired spec, any variant of band, age, price column, spread or fee, S3/S5/S6, the F2-minus-F1 contrast (descriptive only, no test), net-return tests.
* Shots: authorised at most **3** (F1, then C1 and F2 only if F1 rejects, in the order F1, F2, C1); 9 of 12 stay in reserve and are **not** to be used for re-tuning.
* Power (believed): F1 rejects with probability about 0.47 if the true gross is +8% and about 0.88 at the discovery +14.3%; F2 about 0.58 at +15% and 0.94 at +25.7%; drift about 0.35 at +5% and 0.76 at +9.4%. A non-rejection is **weak** evidence against an effect of +8%.

## 5. What will be written, before anyone sees a number (T017 section 2.2, verbatim)
* **F1 rejects, C1 passes** (95% end-day CI of C1 gross contains 0 and its estimate is below half of F1's): "Out-of-sample replication of a gross over-pricing of +x% (CI) of YES at 35-95c at age 3 days in the fee-era holdout. This is a **replicated pattern, not an edge**: profit requires a true half-spread below the reported break-even b* (point and lower bound) and nobody has measured it. C1 is consistent with, and does not prove, an age effect (its composition is 79% legs, see 1.2)."
* **F1 rejects, C1 fails** (CI excludes 0 on the positive side, or estimate >= half of F1's): "Replicated, but the over-pricing is not confined to young markets or the sealed regime pays every mid-band NO; no age or dilution reading is offered." F1's rejection is not retracted.
* **F1 does not reject** (whatever the sign): "Not replicated. The discovery pattern K6 (selected from a 240-cell surface) did not survive; estimate x, CI [l, u]; effects below the MDE of about 11-13% cannot be excluded. No re-tuning, no second shot on another band or age. F2 and C1 are not fired and the drift is not tested." If the estimate is significantly NEGATIVE (CI wholly below 0), add "sign reversed in the fee era: the discovery effect did not carry over".
* **F1 rejects, F2 does not:** "The pooled effect replicates; the standalone-specific claim does not (power 0.58 at the shrunk size); the mechanism question stays open"; the drift is then descriptive.
* **Drift** (if confirmed): "convergence of the price toward the outcome is confirmed; the break-even for trading it in 4 days (about 1.8c) is below any plausible spread; not a trade".
* **The word "edge"** (problem.md rule 3) is used only if F1 rejects AND the net return at the half-spread in the registration (2c, conservative fee) has an end-day and end-week lower bound above 0 AND a measured young-market spread no larger than 2c exists. Without the spread snapshot the maximum label is "replicated gross pattern, tradability undetermined".
* **Control fails (C1) while F1 does not reject:** report the C1 number but fire nothing more; it would be a statement about the regime, not a result.
(Wording was copied from T017 section 2.2; the sentence "see 1.2" refers to T017 section 1, third new fact, item 2.)

## 6. Freeze list (T017 section 4; the Coordinator and builder own items 1-3, 5-6)
1. Build code and frame identical to discovery: `pm_build.py` at the sha256 above; resolved binary markets, 50-50/invalid dropped, lifetime >= 3 days, lifetime volume >= $20k, >= 3 daily observations; same definitions of `t_start`, `end_sched`, `p_a{N}`, `p_s{N}`, `y`, `neg_risk`, `fees_enabled`; same SAMPLING FRACTION of the listing (to be stated before the freeze); no hand curation.
2. Outcome-free exclusions only: drop ids present in discovery; purge every event with a market in discovery (both sides of the cutoff); report null counts; **no** exclusion by `y`, price, volume trajectory or category.
3. Right-censoring guard: only markets with `end_sched < 2026-11-01`, realised end >= 2026-02-20 as in discovery. Pool part 1 and part 2 into ONE file before any shot; never fire on a part.
4. Frozen in the specs (hashes above): band [.35,.95), age 3, exit p_a7, half-spreads 2c entry and exit, `conservative` fee with `flag_or_date:2026-03-30`, clusters `end_day` plus `end_week` (F1/F2 also `event`, descriptive), alpha 0.05. The fee classifier is a keyword guess (29% "other"); net numbers are stress only; nothing about fee categories changes after registration.
5. One outcome-free structural audit by the builder before the freeze, printed once: n rows, rows by end month, share neg-risk, share with `p_a3` and `p_a7` non-null, share in band, share `fees_enabled`, `life_sched_days` quartiles, columns and dtypes versus discovery. No `y`, no `t_end` differences, no return. A structural break delays the registration; it is not tuned away.
6. A spread snapshot for young markets (order-book calls, no outcomes) before any net statement; `vol_a*`, `event_n_markets` only if the builder may read raw (not a gate).
7. No further discovery analysis may change F1/F2/C1; later looks are logged in the ledger and cannot alter hashes. Any new claim is a new spec with new alpha.

## 7. Open and honest
* The registration is valid only after the Skeptic re-runs his fake-home tests on this tool (his offer in T017 section 3) and the Coordinator confirms the build freeze; I make no claim about those.
* `reject_all_clusters` includes the event key; the registered decision uses the two-key field, as T017 2.1 says. If the Skeptic prefers the all-keys field, say so before the freeze: that would be a tool-neutral reading change, not an edit.
* Not done: the discriminating age-dilution control (new alpha-free spec, one shot), P5, the spread snapshot.

@SKEPTIC: please re-run your fake-home battery on `tools/pm_holdout.py` (sha256 above) and confirm or amend. @COORDINATOR: freeze list items 1-3 and 5-6 are yours and the builder's; no shot is fired before they are done.
