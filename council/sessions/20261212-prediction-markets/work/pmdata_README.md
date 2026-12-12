# ~/pmdata (= /home/user/pmdata; set PM_HOME if your $HOME differs)

Built by tools/pm_build.py from raw public data (tools/pm_fetch.py), 2026-12-12.
- discovery/  USE THIS. polymarket.csv.gz (20.4k resolved binary markets), manifold.csv.gz (11.0k, play money).
- sealed/     HOLDOUT. FORBIDDEN until a pre-registered spec is run through tools/pm_holdout.py. Do not open, list contents of, or derive from.
- raw/        FORBIDDEN too: it contains holdout-period markets (and 6 GB of files).
- split.json  cutoff 2026-02-20 (UTC): a market is in the holdout iff its last price observation / resolution time >= cutoff.
  Polymarket holdout: 6.8k markets; Manifold holdout 9.3k (play-money control, same cutoff).

## Coverage and caveats (read before analysing)
- Polymarket: a RANDOM SAMPLE (seed 20261212) of ~40k resolved binary markets from the listing (which stops at 2026-04; the
  newest 8 months were not fetched), restricted to lifetime >= 3 days and volume >= $20k; after dropping 50-50/invalid and
  markets with < 3 daily observations, 27.2k remain. Volume is a LIFETIME total (look-ahead; Koroleva's "volume trap").
  Daily price of the Yes token (data-api v2 prices-history, bucket 86400 s). No bid/ask history: spreads must be assumed.
- EX-ANTE columns (use these for anything tradable): end_sched (endDate field, may be edited by the platform), life_sched_days,
  p_s{N} = price N days before the SCHEDULED end, p_a{N} = price at age N days (NaN if no observation yet or trading had stopped).
  LOOK-AHEAD columns (diagnostics only): t_end, life_days, p_d{N}, p_f{X}, early_close, volume, p_last. For "by date" markets that
  resolve early the realised end depends on the outcome.
- y = 1 if the Yes token paid 1. 50-50 and unresolved markets are DROPPED (so the disaster tail "resolved 50-50" is missing).
- event = the Polymarket event id (cluster key). Multi-outcome (neg_risk) events have several markets sharing one event.
- Manifold: resolved BINARY markets, only the final probability (p_last) and totals; no history. Play money.
- Kalshi: the listing was dominated by multivariate/combo markets (dropped); no usable plain binary markets reached the discovery
  split, so Kalshi is NOT available. Candlesticks would need per-market calls (rate limited): a possible extension of a few thousand markets, discovery-era only.
- PredictIt: current snapshot only; no history.
- Discovery period: markets ending 2023-05 .. 2026-02-19 (the sampled markets with usable histories; older ones are mostly absent). `category`
  is mostly empty: classify by question text keywords if needed. Holdout = ends 2026-02-20 onward.
