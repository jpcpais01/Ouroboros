#!/usr/bin/env python3
"""pm_holdout v3.1 (CRAFTSMAN T018: T017 fixes 3.1-3.4 applied; v3 = T016): consolidated tool of record = Craftsman rewrite (T009) + Architect v2 (T009) + fixes for SKEPTIC T015 2.3-2.4.
The ONLY sanctioned way to touch the sealed holdout. Every `run` is logged BEFORE anything is printed (the shot count is the multiple-testing budget).

  python3 tools/pm_holdout.py spec-example                 # print an example spec
  python3 tools/pm_holdout.py hash  <spec.json>            # sha256 of the canonical spec (quote it in the registration turn)
  python3 tools/pm_holdout.py check <spec.json>            # look-ahead gate + schema only; opens NO data
  python3 tools/pm_holdout.py dry   <spec.json> [--show-leak]   # SAME spec on DISCOVERY (free, unlimited, not logged) + discovery-only diagnostics
  python3 tools/pm_holdout.py run   <spec.json> --session S --hash H   # SEALED holdout; logs first, prints only the fixed report

SPEC (JSON; unknown keys are an ERROR, so a typo cannot silently change the test).  One rule, evaluated per market, you pay the ask of the side bought:
  name, hypothesis, venue ("polymarket" only: other venues have no ex-ante lead clock),
  price_col   TRADING price = column p_s{N} (N days before the SCHEDULED end), p_a{N} (age N days) or p_first (age 0). Nothing else.
  query       pandas query. LOOK-AHEAD GATE (checked by `check`, `dry`, `run`; whitelist, not blacklist): every column in the query must be
              static ex-ante (id,event,category,neg_risk,fees_enabled,fee_bps,question,t_start,end_sched,life_sched_days) or a price column
              OBSERVED AT OR BEFORE the trading price: same clock family as price_col and not later (p_s{M}: M >= N for price_col p_s{N};
              p_a{M}: M <= N for p_a{N}); p_first always. Later columns, the other clock family (order unknown per market), y, t_end, volume,
              life_days, n_obs, early_close, p_d*, p_f*, p_last, and any unknown name are REFUSED; '@' and backticks are not allowed.
  side        "yes" | "no".   half_spread (default 0.01), spread_rel (default 0): ask = price_side + half_spread + spread_rel*price_side.
  untradable  markets whose ask >= 1 are DROPPED from every statistic (entry or exit), and their number is reported (n_dropped_untradable).
  fee         {"mode":"flat","rate":r}: fee = r*ask*(1-ask) per contract, every trade (taker), exits included;
              {"mode":"schedule","preset":"conservative"|"official_2026"|"v2_secondary","rates":{class:rate,...},"active":A}: rate by market CLASS
              (keyword classifier on the question text: crypto, sports, politics_election, geopolitics, economics, finance_tech,
              culture_mentions, other; `category` is empty in the data) and by DATE: A = "flag" (market's own fees_enabled), "always", "never",
              "flag_or_date:YYYY-MM-DD" (fees_enabled OR t_start >= date; the Polymarket fee applies only to markets deployed after activation).
              Default {"mode":"flat","rate":0}. The fee_bps column is a legacy field (1434 old markets, all fees_enabled False): not used.
  resolution_haircut  probability a winning contract pays nothing (default 0).
  exit        "resolution" (default: hold to settlement) or a later price column of the SAME family (trade p_a3, exit p_a7): sell at the bid
              (price - exit_half_spread, default = half_spread) and pay the taker fee again; if the market has stopped trading before the exit
              column (NaN) it settles at 1/0 (no exit spread, no fee).  The report ALWAYS carries both: `hold_to_resolution` and `exit` blocks.
  tested      {"mode":"resolution"|"exit","quantity":"gross"|"net"}: the pre-registered claim; its sign-flip p-value is in `headline`.
  stake       "dollar" (default; $1 of capital per market, return = mean of net_i/cap_i) | "contract" (one contract per market, ratio of sums).
  hold_days   "auto" (default): lock-up = realised end (or the exit date) minus the entry time, floor 0.5 d; or a number.   rf (default 0.04).
  cluster     EX-ANTE cluster key, REQUIRED and honoured (unknown key = error): "end_day" = floor(end_sched / 86400) (SCHEDULED end day, UTC),
              "end_week" = floor(end_sched / 604800), "start_day", "event", "id".  (alias sched_day = end_day).  The realised-end keys
              "real_end_day" / "real_end_week" (floor(t_end/86400), outcome-dependent for early-resolving markets) are DISCOVERY-ONLY diagnostics:
              `dry` allows them, `run` refuses them.   also_cluster: optional list of further ex-ante keys whose se/t are reported.
  alpha       REQUIRED one-sided level used for the lower confidence bound and the Holm decision; it must equal the weight-adjusted level written
              in the registration turn.   report_spreads: half-spreads for the cost table (default [0.01,0.02,0.04]).
PREFLIGHT in `run` (all refusals spend NO shot): --session must have council/sessions/S/transcript.md and the 16-hex spec hash must appear in it (registered in a turn);
  a spec hash with a `started` record in the log is never re-fired (checked again under the log lock); the sealed header must contain every column the spec touches
  (header-only read); id, neg_risk, t_start, t_end, end_sched, life_sched_days must have no nulls (null counts only; y and prices are not read).
DECISION FIELDS: `headline.reject_end_day_and_end_week` (gross or net as `tested`), `headline.reject_all_clusters` (primary + every also_cluster key), `headline.p_by_cluster_key`;
  per block `gross_p_by_cluster_key`, `reject_gross_end_day_and_end_week`; `also_cluster[k][block]` = gross and net se/t/p for BOTH blocks.
REPORT (identical keys in dry and run; computed ONLY from the selected, tradable markets; `run` prints nothing else, no baseline, no matched null):
  n, clusters, cluster_key, n_eff (capital-weighted, by cluster), per block (hold_to_resolution, exit): return per $ (net, gross), cluster-robust
  se, 95% CI (cluster bootstrap), lower bound at alpha, studentised sign-flip one-sided p (H0: mean <= 0) for net and for gross, break-even
  half-spread (entry+exit, fee kept) with bootstrap lower bound, net at report_spreads, cost x2, capital-day annualised (sum profit / sum capital*days * 365)
  and excess over rf, hit rate, mean ask, top-5 cluster share, positive-cluster share, median cluster return, halves by scheduled end.
`dry` adds `discovery_diagnostics` (baseline of all markets, matched null, realised-end clusters): never in `run`.
"""
import json, os, re, sys, time, ast, hashlib, argparse
import numpy as np, pandas as pd

HOME = os.environ.get("PM_HOME", "/home/user/pmdata")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EX = {"name": "example-longshot-no", "hypothesis": "YES at <5c one week before the scheduled end is overpriced; buy NO.",
      "venue": "polymarket", "price_col": "p_s7", "query": "p_s7 < 0.05 and life_sched_days > 14", "side": "no", "half_spread": 0.01,
      "fee": {"mode": "schedule", "preset": "conservative", "active": "flag_or_date:2026-03-30"}, "exit": "resolution",
      "tested": {"mode": "resolution", "quantity": "gross"}, "cluster": "end_day", "also_cluster": ["end_week", "event"], "alpha": 0.05}
KEYS = {"name", "hypothesis", "venue", "price_col", "query", "side", "half_spread", "spread_rel", "exit_half_spread", "fee", "resolution_haircut", "exit", "tested",
        "stake", "hold_days", "rf", "cluster", "also_cluster", "alpha", "report_spreads", "lead_days_unused"}
STATIC_OK = {"id", "event", "category", "neg_risk", "fees_enabled", "fee_bps", "question", "t_start", "end_sched", "life_sched_days", "venue"}
EXANTE_CLUSTERS = {"end_day", "sched_day", "end_week", "start_day", "event", "id"}
DIAG_CLUSTERS = {"real_end_day", "real_end_week"}
SAFE_FUNCS = {"abs", "log", "exp", "sqrt"}
SAFE_ATTRS = {"str", "contains", "startswith", "endswith", "lower", "upper", "match", "isin", "notna", "isna", "between", "abs"}

# ---------------------------------------------------------------- clocks and the look-ahead gate
def clock(col):
    """(family, N): p_s{N} -> ('s', N) observed at end_sched - N d ; p_a{N} -> ('a', N) observed at t_start + N d ; p_first -> ('a', 0)."""
    m = re.fullmatch(r"p_([sa])(\d+)", col or "")
    if m: return (m.group(1), int(m.group(2)))
    if col == "p_first": return ("a", 0)
    return None

def earlier_or_equal(q, c):
    """True if clock q is observed at or before clock c for EVERY market; False if it may be later; None if unknown."""
    if q[0] != c[0]: return False if q != ("a", 0) else True          # other family: order depends on the market (only age 0 is always first)
    return q[1] >= c[1] if q[0] == "s" else q[1] <= c[1]

def _names(expr):
    e = expr.replace("`", "")
    tree = ast.parse(e, mode="eval"); names, attrs, funcs, bad = set(), set(), set(), []
    for n in ast.walk(tree):
        if isinstance(n, ast.Name): names.add(n.id)
        elif isinstance(n, ast.Attribute): attrs.add(n.attr)
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name): funcs.add(n.func.id)
    return names - funcs, attrs, funcs

def gate(spec):
    """returns a list of refusal reasons ([] = clean). Pure function of the spec: opens no data."""
    why = []
    pc = spec.get("price_col"); c = clock(pc)
    if c is None: why.append(f"price_col {pc!r} is not p_s{{N}}, p_a{{N}} or p_first")
    q = spec.get("query") or ""
    if "@" in q: why.append("'@' variables are not allowed in the query")
    try: names, attrs, funcs = _names(q) if q.strip() else (set(), set(), set())
    except SyntaxError as ex: why.append(f"query does not parse: {ex}"); names, attrs, funcs = set(), set(), set()
    for f in funcs - SAFE_FUNCS: why.append(f"function {f!r} not allowed in the query")
    for a in attrs - SAFE_ATTRS: why.append(f"attribute/method {a!r} not allowed in the query")
    for t in sorted(names):
        if t in ("True", "False", "None") or t in STATIC_OK: continue
        k = clock(t)
        if k is None: why.append(f"column {t!r}: look-ahead (realised end / outcome / lifetime total) or unknown to the gate"); continue
        if c is not None and not earlier_or_equal(k, c):
            why.append(f"price column {t!r} is LATER than (or not comparable with) the trading price {pc!r}" if k[0] == c[0] else
                       f"price column {t!r} is on the {'scheduled-end' if k[0]=='s' else 'age'} clock; the trading price {pc!r} is on the other clock (time order depends on the market)")
    ex = spec.get("exit", "resolution")
    if ex != "resolution":
        k = clock(ex)
        if k is None or c is None or k[0] != c[0] or (k[0] == "s" and not k[1] < c[1]) or (k[0] == "a" and not k[1] > c[1]) or ex == "p_first":
            why.append(f"exit {ex!r} must be 'resolution' or a STRICTLY LATER column of the same clock family as {pc!r}")
    ck = spec.get("cluster")
    return why

def cluster_gate(spec, allow_diag):
    ck = spec.get("cluster"); why = []
    ok = EXANTE_CLUSTERS | (DIAG_CLUSTERS if allow_diag else set())
    for k in [ck] + list(spec.get("also_cluster") or []):
        if k not in ok:
            why.append(f"cluster key {k!r} " + ("is a realised-end key: discovery-only (`dry`); `run` refuses it" if k in DIAG_CLUSTERS else "is unknown") + f" (allowed: {sorted(ok)})")
    return why

def check_schema(spec):
    err = []
    for k in set(spec) - KEYS: err.append(f"unknown spec key {k!r}")
    for k in ("name", "hypothesis", "venue", "price_col", "side", "cluster", "alpha"):
        if k not in spec: err.append(f"spec key {k!r} is required")
    if spec.get("venue") != "polymarket": err.append("venue must be 'polymarket'")
    if spec.get("side") not in ("yes", "no"): err.append("side must be 'yes' or 'no'")
    if "alpha" in spec and not (0 < spec["alpha"] < 1): err.append("alpha must be in (0,1)")
    f = spec.get("fee", {"mode": "flat", "rate": 0})
    if f.get("mode") not in ("flat", "schedule"): err.append("fee.mode must be 'flat' or 'schedule'")
    if f.get("mode") == "schedule":
        if f.get("preset", "conservative") not in PRESETS: err.append(f"fee.preset must be one of {sorted(PRESETS)}")
        for k in f.get("rates", {}):
            if k not in CLASSES: err.append(f"fee.rates class {k!r} unknown; classes: {CLASSES}")
        if not re.fullmatch(r"flag|always|never|flag_or_date:\d{4}-\d{2}-\d{2}", f.get("active", "flag")): err.append("fee.active must be flag|always|never|flag_or_date:YYYY-MM-DD")
    t = spec.get("tested")
    if t is not None and (t.get("mode") not in ("resolution", "exit") or t.get("quantity") not in ("gross", "net")): err.append("tested must be {mode: resolution|exit, quantity: gross|net}")
    if t is not None and t.get("mode") == "exit" and spec.get("exit", "resolution") == "resolution": err.append("tested.mode 'exit' needs spec.exit = a later price column")
    return err

def spec_hash(spec): return hashlib.sha256(json.dumps(spec, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:16]

# ---------------------------------------------------------------- fee model: category x date
CLASSES = ["crypto", "sports", "politics_election", "geopolitics", "economics", "finance_tech", "culture_mentions", "other"]
PRESETS = {  # taker coefficient r in fee = r*p*(1-p) per contract; official table read by SCHOLAR T012 (docs.polymarket.com/trading/fees) vs secondary pages for V2 (30 Mar 2026)
    "official_2026": dict(crypto=0.01, sports=0.05, politics_election=0.05, geopolitics=0.0, economics=0.01, finance_tech=0.05, culture_mentions=0.01, other=0.05),
    "v2_secondary":  dict(crypto=0.07, sports=0.03, politics_election=0.04, geopolitics=0.0, economics=0.05, finance_tech=0.04, culture_mentions=0.05, other=0.05),
}
PRESETS["conservative"] = {k: max(PRESETS["official_2026"][k], PRESETS["v2_secondary"][k]) for k in CLASSES}
_CLS_RX = [  # first match wins (order matters); approximate: the category field is empty in the data
    ("crypto", r"\b(bitcoin|btc|ethereum|eth|solana|sol|xrp|ripple|dogecoin|doge|crypto|cardano|bnb|memecoin|airdrop|token|stablecoin|coinbase|binance|microstrategy|hyperliquid|pump\.fun|fdv|nft|usdt|usdc|defi|altcoin|\$[a-z]{2,6})\b"),
    ("geopolitics", r"(ukraine|russia|putin|zelensk|israel|gaza|hamas|hezbollah|iran|taiwan|china|north korea|ceasefire|nato|invade|invasion|missile|nuclear|\bwar\b|strike|syria|venezuela|maduro|greenland|houthi|yemen|military|regime|annex|sanction|peace deal)"),
    ("sports", r"\b(nba|nfl|nhl|mlb|ufc|wnba|fifa|world cup|champions league|premier league|la liga|serie a|bundesliga|europa league|super bowl|stanley cup|world series|finals|playoffs?|grand slam|wimbledon|us open|french open|australian open|masters|f1|formula 1|grand prix|olympics?|mvp|vs\.?|ncaa|march madness|tennis|golf|cricket|rugby|boxing|nascar|epl|mls|copa|relegated|draft pick|heisman|ballon)\b"),
    ("politics_election", r"\b(elect|election|president|presidential|nomination|nominee|senate|house of rep|governor|gubernatorial|primary|mayor|prime minister|parliament|ballot|vote|poll|democrat|republican|gop|midterm|trump|biden|harris|vance|newsom|mamdani|speaker)\b"),
    ("economics", r"\b(fed|fomc|interest rate|rate cut|rate hike|inflation|cpi|pce|gdp|recession|unemployment|jobs report|payroll|tariff|treasury|yield|debt ceiling|shutdown|bankruptcy)\b"),
    ("finance_tech", r"\b(stock|s&p|nasdaq|dow|ipo|market cap|earnings|apple|nvidia|tesla|microsoft|google|alphabet|meta|amazon|openai|gpt|chatgpt|anthropic|grok|ai model|spacex|starship|largest company|etf|deepseek|gemini)\b"),
    ("culture_mentions", r"\b(oscar|grammy|emmy|album|movie|box office|tweet|tweets|say|mention|spotify|netflix|taylor swift|kanye|youtube|tiktok|mrbeast|elon musk|truth social|post)\b"),
]
def classify(q):
    ql = (q or "").lower() if isinstance(q, str) else ""
    for k, rx in _CLS_RX:
        if re.search(rx, ql): return k
    return "other"

def fee_rate_vector(df, spec):
    """taker fee coefficient per market (fee = rate*p*(1-p)); a function of category (keyword class), date and the market's own fee flag"""
    f = spec.get("fee", {"mode": "flat", "rate": 0.0})
    if f["mode"] == "flat": return np.full(len(df), float(f.get("rate", 0.0)))
    tab = dict(PRESETS[f.get("preset", "conservative")]); tab.update(f.get("rates", {}))
    cls = df["question"].map(classify).values; rate = np.array([tab[c] for c in cls], float)
    act = f.get("active", "flag"); flag = df["fees_enabled"].fillna(False).astype(bool).values if "fees_enabled" in df else np.zeros(len(df), bool)
    if act == "always": on = np.ones(len(df), bool)
    elif act == "never": on = np.zeros(len(df), bool)
    elif act == "flag": on = flag
    else:
        d0 = pd.Timestamp(act.split(":")[1], tz="UTC").timestamp(); on = flag | (df["t_start"].values >= d0)
    return np.where(on, rate, 0.0)

# ---------------------------------------------------------------- trade arithmetic
def derived(df):
    df = df.copy()
    df["end_day"] = np.floor(df["end_sched"] / 86400).astype("Int64"); df["sched_day"] = df["end_day"]
    df["end_week"] = np.floor(df["end_sched"] / 604800).astype("Int64"); df["start_day"] = np.floor(df["t_start"] / 86400).astype("Int64")
    if "t_end" in df: df["real_end_day"] = np.floor(df["t_end"] / 86400).astype(int); df["real_end_week"] = np.floor(df["t_end"] / 604800).astype(int)
    return df

def signal_time(df, col):
    c = clock(col)
    if c is None: return pd.Series(np.nan, index=df.index)
    return (df["end_sched"] - c[1] * 86400) if c[0] == "s" else (df["t_start"] + c[1] * 86400)

def trade_table(df, spec, mult=1.0, hs=None):
    """per-market arithmetic. mult scales spread+fee (stress); hs overrides the half-spread on entry AND exit (break-even / cost table).
    Returns arrays for BOTH modes: net_res/gross_res (hold to resolution) and net_exit/gross_exit (sell at the later price column; settle if it is NaN)."""
    pc = spec["price_col"]; yes = spec["side"] == "yes"; h = spec.get("resolution_haircut", 0.0)
    p = df[pc].values.astype(float); y = df["y"].values.astype(float)
    pside = p if yes else 1 - p; win = (y if yes else 1 - y) * (1 - h)
    hs0 = spec.get("half_spread", 0.01) if hs is None else hs; rel = spec.get("spread_rel", 0.0)
    hs_x = (spec.get("exit_half_spread", spec.get("half_spread", 0.01)) if hs is None else hs)
    rate = fee_rate_vector(df, spec)
    ask = pside + mult * (hs0 + rel * pside); ok = ask < 1.0; ask = np.minimum(ask, 0.9999)
    cap = ask + mult * rate * ask * (1 - ask)
    out = dict(ask=ask, cap=cap, pside=pside, win=win, ok=ok, gross_res=win - pside, net_res=win - cap)
    ex = spec.get("exit", "resolution"); t0 = signal_time(df, pc).values
    if ex != "resolution":
        pe = df[ex].values.astype(float); alive = ~np.isnan(pe); pxs = pe if yes else 1 - pe
        bid = np.clip(np.where(alive, pxs, 0.0) - mult * (hs_x + rel * np.where(alive, pxs, 0.0)), 0, 1)
        proceeds = np.where(alive, bid - mult * rate * bid * (1 - bid), win)
        out["gross_exit"] = np.where(alive, pxs, win) - pside; out["net_exit"] = proceeds - cap; out["exit_alive"] = alive
        te = signal_time(df, ex).values; tend = df["t_end"].values
        t_out = np.where(alive, te, np.maximum(tend, t0))
    else: t_out = df["t_end"].values
    hd = spec.get("hold_days", "auto")
    out["hold_res"] = np.full(len(df), float(hd)) if hd != "auto" else np.clip((df["t_end"].values - t0) / 86400, 0.5, None)
    out["hold_exit"] = np.full(len(df), float(hd)) if hd != "auto" else np.clip((t_out - t0) / 86400, 0.5, None)
    return out

# ---------------------------------------------------------------- statistics
def cluster_codes(df, key):
    c = df[key] if key in df else None
    if c is None: raise SystemExit(f"cluster key {key!r} missing from the data")
    return pd.factorize(c.astype(object).where(c.notna(), df["id"].astype(object)).astype(str))[0]

def ratio_stats(num, den, inv, G, B=4000, seed=1, alpha=0.05, flips=20000):
    """ratio estimator sum(num)/sum(den) with cluster-robust se (CR1), pairs-bootstrap CI and a studentised one-sided SIGN-FLIP p (H0: mean<=0)."""
    S = np.bincount(inv, num, G); W = np.bincount(inv, den, G); est = S.sum() / W.sum()
    r = S - est * W; se = float(np.sqrt((G / max(G - 1, 1)) * (r ** 2).sum()) / W.sum())
    rng = np.random.default_rng(seed); bs = np.empty(B)
    for s in range(0, B, 500):
        k = rng.integers(0, G, (min(500, B - s), G)); bs[s:s + 500] = S[k].sum(1) / np.maximum(W[k].sum(1), 1e-12)
    # studentised statistic of the data; flip distribution: signs of cluster totals S_g (centre 0 under H0)
    Tobs = est / max(se, 1e-12); cnt = 0; done = 0
    while done < flips:
        m = min(2000, flips - done); e = rng.choice([-1.0, 1.0], (m, G)); Sb = e * S; mb = Sb.sum(1) / W.sum()
        sb = np.sqrt((G / max(G - 1, 1)) * ((Sb - mb[:, None] * W) ** 2).sum(1)) / W.sum(); cnt += int(((mb / np.maximum(sb, 1e-12)) >= Tobs).sum()); done += m
    p = (1 + cnt) / (flips + 1)
    return dict(est=float(est), se=se, t=float(Tobs), ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                lower_at_alpha=float(np.percentile(bs, 100 * alpha)), p_signflip_one_sided=float(p)), S, W

def block(T, mode, d, inv, G, spec, alpha):
    """one reporting block (mode = 'res' or 'exit') on the selected tradable rows"""
    stake = spec.get("stake", "dollar"); rf = spec.get("rf", 0.04)
    net = T["net_" + mode]; gross = T["gross_" + mode]; hold = T["hold_" + mode]
    u = 1.0 / T["cap"] if stake == "dollar" else np.ones(len(net))
    cap = u * T["cap"]; prof = u * net; gr = u * gross
    rn, Sn, Wn = ratio_stats(prof, cap, inv, G, alpha=alpha, seed=11); rg, _, _ = ratio_stats(gr, cap, inv, G, alpha=alpha, seed=12)
    cd = cap * hold / 365.0
    ra, _, _ = ratio_stats(prof, cd, inv, G, B=1000, flips=200, alpha=alpha, seed=13); rx, _, _ = ratio_stats(prof - rf * cd, cd, inv, G, B=1000, flips=200, alpha=alpha, seed=14)
    ret = Sn / Wn; top5 = float(np.sort(np.abs(Sn))[::-1][:5].sum() / max(np.abs(Sn).sum(), 1e-12))
    # break-even half-spread: entry and (if exit) exit spread both equal hs; fee kept; bootstrap lower bound
    grid = np.arange(-0.02, 0.2001, 0.0025); SS = np.empty((len(grid), G)); WW = np.empty((len(grid), G))
    for i, hs in enumerate(grid):
        Th = trade_table(d, spec, hs=hs); uh = 1.0 / Th["cap"] if stake == "dollar" else np.ones(len(d)); ph = uh * Th["net_" + mode]; ch = uh * Th["cap"]
        SS[i] = np.bincount(inv, ph, G); WW[i] = np.bincount(inv, ch, G)
    def be(Sg, Wg):
        r = Sg.sum(-1) / Wg.sum(-1)
        if r[0] <= 0: return np.nan
        j = np.where(r <= 0)[0]
        if len(j) == 0: return np.inf
        j = j[0]; return float(grid[j - 1] + (grid[j] - grid[j - 1]) * r[j - 1] / (r[j - 1] - r[j]))
    be_pt = be(SS, WW)
    rng = np.random.default_rng(15); bes = []
    for _ in range(400):
        k = rng.integers(0, G, G); bes.append(be(SS[:, k], WW[:, k]))
    bes = np.array(bes, float); bes[np.isinf(bes)] = grid[-1]
    cost_tab = {}
    for hs in spec.get("report_spreads", [0.01, 0.02, 0.04]):
        Th = trade_table(d, spec, hs=hs); uh = 1.0 / Th["cap"] if stake == "dollar" else np.ones(len(d)); ph = uh * Th["net_" + mode]; ch = uh * Th["cap"]
        rr, _, _ = ratio_stats(ph, ch, inv, G, B=800, flips=200, alpha=alpha, seed=16); cost_tab[f"{hs:g}"] = dict(net=rr["est"], se=rr["se"], ci95=rr["ci95"])
    T2 = trade_table(d, spec, mult=2.0); u2 = 1.0 / T2["cap"] if stake == "dollar" else np.ones(len(d)); r2, _, _ = ratio_stats(u2 * T2["net_" + mode], u2 * T2["cap"], inv, G, B=800, flips=200, alpha=alpha, seed=17)
    half = d["end_sched"].values <= np.median(d["end_sched"].values)
    def ratio(m): return float(prof[m].sum() / cap[m].sum()) if m.sum() else None
    return dict(net_per_dollar=rn["est"], net_se=rn["se"], net_t=rn["t"], net_ci95=rn["ci95"], net_lower_at_alpha=rn["lower_at_alpha"], net_p_signflip_one_sided=rn["p_signflip_one_sided"],
                gross_per_dollar=rg["est"], gross_se=rg["se"], gross_t=rg["t"], gross_ci95=rg["ci95"], gross_lower_at_alpha=rg["lower_at_alpha"], gross_p_signflip_one_sided=rg["p_signflip_one_sided"],
                breakeven_half_spread=be_pt, breakeven_half_spread_lower_at_alpha=float(np.nanpercentile(bes, 100 * alpha)) if np.isfinite(bes).any() else None,
                net_at_half_spread=cost_tab, stress_cost_x2=dict(net=r2["est"], ci95=r2["ci95"]),
                capital_day_annualised=ra["est"], capital_day_ci95=ra["ci95"], capital_day_excess_over_rf=rx["est"], capital_day_excess_ci95=rx["ci95"],
                mean_lockup_days=float(hold.mean()), hit_rate=float(T["win"].mean()), mean_ask=float(T["ask"].mean()),
                top5_cluster_abs_share=top5, share_clusters_positive=float((ret > 0).mean()), median_cluster_return=float(np.median(ret)),
                first_half_net=ratio(half), second_half_net=ratio(~half), stake=stake)

def select(df, spec):
    pc = spec["price_col"]; d = df[df[pc].notna()]
    if spec.get("query"): d = d[d.index.isin(d.query(spec["query"].replace("`", ""), engine="python").index)]
    return d

def report(df, spec, alpha):
    """THE fixed report: a function of the selected markets only (`df` is the full table, used only to SELECT)."""
    d = select(derived(df), spec); out = {"spec_hash": spec_hash(spec)}
    if len(d) == 0: out["n"] = 0; return out
    T = trade_table(d, spec); ok = T["ok"]; out["n_selected"] = int(len(d)); out["n_dropped_untradable"] = int((~ok).sum())
    d = d[ok]; T = {k: v[ok] for k, v in T.items()}; out["n"] = int(len(d))
    if len(d) < 2: return out
    inv = cluster_codes(d, spec["cluster"]); G = int(inv.max() + 1); w = np.bincount(inv, 1.0 / T["cap"] if spec.get("stake", "dollar") == "dollar" else T["cap"], G)
    out.update(clusters=G, cluster_key=spec["cluster"], n_eff_by_cluster=float(w.sum() ** 2 / (w ** 2).sum()), largest_cluster_share_of_capital=float(w.max() / w.sum()),
               alpha=alpha, mean_price_side=float(T["pside"].mean()))
    out["hold_to_resolution"] = block(T, "res", d, inv, G, spec, alpha)
    if spec.get("exit", "resolution") != "resolution":
        out["exit"] = dict(exit_col=spec["exit"], share_settled_before_exit=float((~T["exit_alive"]).mean()), **block(T, "exit", d, inv, G, spec, alpha))
    ts = spec.get("tested")
    if ts:
        b = out["hold_to_resolution"] if ts["mode"] == "resolution" else out["exit"]; q = ts["quantity"]
        out["headline"] = dict(tested=ts, estimate=b[f"{q}_per_dollar"], p_signflip_one_sided=b[f"{q}_p_signflip_one_sided"], alpha=alpha, reject_at_alpha=bool(b[f"{q}_p_signflip_one_sided"] <= alpha),
                               lower_bound_at_alpha=b[f"{q}_lower_at_alpha"], breakeven_half_spread=b["breakeven_half_spread"])
    # gross AND net, BOTH blocks, under the primary key and every also_cluster key (T017 3.1): the decision uses the GROSS p under end_day AND end_week
    stake = spec.get("stake", "dollar"); u = 1.0 / T["cap"] if stake == "dollar" else np.ones(len(d)); blocks = ["res"] + (["exit"] if "exit" in out else [])
    keys = [spec["cluster"]] + [k for k in (spec.get("also_cluster") or []) if k != spec["cluster"]]
    bname = {"res": "hold_to_resolution", "exit": "exit"}; byk = {b: {} for b in blocks}
    for k in keys:
        if k != spec["cluster"]: iv = cluster_codes(d, k); g = int(iv.max() + 1)
        for b in blocks:
            if k == spec["cluster"]:  # the primary key: exactly the numbers of the block (same p as `headline`)
                B_ = out[bname[b]]; byk[b][k] = {"clusters": G, **{f"{q}_{x}": B_[f"{q}_{y_}"] for q in ("gross", "net") for x, y_ in (("se", "se"), ("t", "t"), ("p_signflip_one_sided", "p_signflip_one_sided"))}}; continue
            row = {"clusters": g}
            for q in ("gross", "net"):
                r, _, _ = ratio_stats(u * T[f"{q}_{b}"], u * T["cap"], iv, g, B=800, flips=20000, alpha=alpha, seed=21)
                row.update({f"{q}_se": r["se"], f"{q}_t": r["t"], f"{q}_p_signflip_one_sided": r["p_signflip_one_sided"]})
            byk[b][k] = row
        if k != spec["cluster"]: out.setdefault("also_cluster", {})[k] = {bname[b]: byk[b][k] for b in blocks}
    for b in blocks:
        out[bname[b]]["gross_p_by_cluster_key"] = {k: byk[b][k]["gross_p_signflip_one_sided"] for k in keys}
        out[bname[b]]["reject_gross_all_clusters"] = bool(all(v <= alpha for v in out[bname[b]]["gross_p_by_cluster_key"].values()))
        out[bname[b]]["reject_gross_end_day_and_end_week"] = (bool(all(byk[b][k]["gross_p_signflip_one_sided"] <= alpha for k in ("end_day", "end_week"))) if all(k in byk[b] for k in ("end_day", "end_week")) else None)
    if ts:
        hb = out[bname["res" if ts["mode"] == "resolution" else "exit"]]; q = ts["quantity"]
        tb = byk["res" if ts["mode"] == "resolution" else "exit"]
        pk = {k: tb[k][f"{q}_p_signflip_one_sided"] for k in keys}
        out["headline"].update(p_by_cluster_key=pk, reject_all_clusters=bool(all(v <= alpha for v in pk.values())),
                               reject_end_day_and_end_week=(bool(all(pk[k] <= alpha for k in ("end_day", "end_week"))) if all(k in pk for k in ("end_day", "end_week")) else None))
    return out

def diagnostics(df, spec, alpha):
    """DISCOVERY-ONLY (called by `dry`, never by `run`): all-market baseline, matched null, realised-end clusters."""
    dd = derived(df); pc = spec["price_col"]; d0 = dd[dd[pc].notna()]; T0 = trade_table(d0, spec); okm = T0["ok"]
    sel = d0.index.isin(select(dd, spec).index); res = {}
    stake = spec.get("stake", "dollar"); u = 1.0 / T0["cap"] if stake == "dollar" else np.ones(len(d0))
    inv_b = cluster_codes(d0[okm], spec["cluster"]); G = int(inv_b.max() + 1)
    rb, _, _ = ratio_stats((u * T0["net_res"])[okm], (u * T0["cap"])[okm], inv_b, G, B=800, flips=200, alpha=alpha, seed=31)
    res["baseline_all_markets_same_side_hold_to_resolution"] = dict(n=int(okm.sum()), net_per_dollar=rb["est"], ci95=rb["ci95"], note="NOT the null; reference only")
    # matched null: non-selected markets of the same side-price bin x quarter, same costs
    edges = [0, .02, .05, .10, .20, .35, .50, .65, .80, .90, .95, .98, .99, 1.0001]; pbin = np.digitize(T0["pside"], edges)
    quarter = pd.to_datetime(d0["t_start"], unit="s").dt.to_period("Q").astype(str).values; cell = np.array([f"{a}|{b}" for a, b in zip(pbin, quarter)])
    perd = T0["net_res"] / T0["cap"]; uns = (~sel) & okm; s_ok = sel & okm
    g = pd.DataFrame({"cell": cell[uns], "r": perd[uns]}).groupby("cell").r.agg(["mean", "size"])
    nsel = pd.Series(cell[s_ok]).value_counts(); g = g[(g["size"] >= 10) & (g["size"] >= 0.5 * nsel.reindex(g.index).fillna(1).values)]
    m_emp = pd.Series(cell[s_ok]).map(g["mean"]).values; fb = np.isnan(m_emp); m_null = (T0["pside"] * 1.0 - T0["cap"])[s_ok] / T0["cap"][s_ok]
    m = np.where(fb, m_null, m_emp); inv_s = cluster_codes(d0[s_ok], spec["cluster"]); Gs = int(inv_s.max() + 1)
    capl = (u * T0["cap"])[s_ok]; prof = (u * T0["net_res"])[s_ok]
    rm, _, _ = ratio_stats(prof - m * capl, capl, inv_s, Gs, B=800, flips=200, alpha=alpha, seed=32)
    res["matched_null_excess_hold_to_resolution"] = dict(excess=rm["est"], ci95=rm["ci95"], share_model_fallback=float(fb.mean()))
    d = d0[s_ok]; Tt = trade_table(d, spec)
    mode = "exit" if (spec.get("tested") or {}).get("mode") == "exit" else "res"
    alt = {}
    for k in sorted((EXANTE_CLUSTERS | DIAG_CLUSTERS) - {spec["cluster"], "sched_day"}):
        iv = cluster_codes(d, k); gg = int(iv.max() + 1); uu = 1.0 / Tt["cap"] if stake == "dollar" else np.ones(len(d))
        r, _, _ = ratio_stats(uu * Tt["net_" + mode], uu * Tt["cap"], iv, gg, B=500, flips=2000, alpha=alpha, seed=33)
        alt[k] = dict(clusters=gg, net_se=r["se"], net_t=r["t"], p_signflip=r["p_signflip_one_sided"])
    res["net_se_under_other_cluster_keys"] = alt
    return res

# ---------------------------------------------------------------- run (logged, fixed output)
def load(where, venue, home=None):
    return pd.read_csv(f"{home or HOME}/{where}/{venue}.csv.gz", low_memory=False)

def log_append(path, rec):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a") as f:
        try:
            import fcntl; fcntl.flock(f, fcntl.LOCK_EX)
        except Exception: pass
        f.write(json.dumps(rec) + "\n"); f.flush(); os.fsync(f.fileno())

def next_shot(path):
    if not os.path.exists(path): return 1
    n = 0
    for l in open(path):
        try: r = json.loads(l)
        except Exception: continue
        if r.get("status", "started") == "started": n += 1
    return n + 1

BASE_COLS = ["id", "event", "neg_risk", "fees_enabled", "question", "t_start", "t_end", "end_sched", "life_sched_days", "y"]
NONNULL_COLS = ["id", "neg_risk", "t_start", "t_end", "end_sched", "life_sched_days"]   # discovery has 0 nulls in each; the outcome column is never read here

def needed_columns(spec):
    """every column the spec can touch: base + price column + exit column + every column named in the query"""
    cols = set(BASE_COLS) | {spec["price_col"]}
    if spec.get("exit", "resolution") != "resolution": cols.add(spec["exit"])
    q = spec.get("query") or ""
    if q.strip():
        names, _, _ = _names(q); cols |= {n for n in names if n not in ("True", "False", "None")}
    return sorted(cols)

def preflight(spec, session, h, home=None, root=None):
    """everything that can be refused BEFORE a shot is spent. Reads only the file HEADER and the null counts of structural columns (never y or a price)."""
    why = []; root = root or ROOT; sdir = f"{root}/council/sessions/{session}"
    if not os.path.isfile(f"{sdir}/transcript.md"): why.append(f"session {session!r}: {sdir}/transcript.md does not exist (typo in --session? nothing was created)")
    else:
        if h not in open(f"{sdir}/transcript.md", errors="ignore").read(): why.append(f"spec hash {h} does not appear in the session transcript: register it in a turn first")
        log = f"{sdir}/holdout_log.jsonl"
        if os.path.exists(log):
            for l in open(log):
                try: r = json.loads(l)
                except Exception: continue
                if r.get("status") == "started" and r.get("spec_hash") == h: why.append(f"spec hash {h} was already fired (shot {r.get('shot')}, {r.get('utc')}): a spec is never re-fired")
    path = f"{home or HOME}/sealed/{spec['venue']}.csv.gz"
    if not os.path.isfile(path): why.append(f"sealed file {path} not found")
    else:
        try: hdr = list(pd.read_csv(path, nrows=0).columns)
        except Exception as ex: hdr = None; why.append(f"sealed file header unreadable: {ex!r}")
        if hdr is not None:
            miss = [c for c in needed_columns(spec) if c not in hdr]
            if miss: why.append(f"sealed file lacks columns {miss} (header-only check; no shot spent)")
            else:
                nn = pd.read_csv(path, usecols=NONNULL_COLS, low_memory=False).isna().sum(); nn = nn[nn > 0]
                if len(nn): why.append(f"sealed file has nulls in structural columns {nn.to_dict()} (discovery has none): the builder must fix this, no shot spent")
    return why

def run_shot(spec, session, hsh, home=None, root=None, printer=print):
    """validate -> preflight (header, session, registration, no re-fire) -> LOG 'started' (shot spent, fsync) -> read sealed -> evaluate -> LOG result -> PRINT the fixed report. Nothing is printed before the first log write."""
    bad = check_schema(spec) + gate(spec) + cluster_gate(spec, allow_diag=False)
    if bad: raise SystemExit("REFUSED (no shot spent):\n  - " + "\n  - ".join(bad))
    h = spec_hash(spec)
    if hsh != h: raise SystemExit(f"REFUSED (no shot spent): --hash {hsh} does not match the spec hash {h}; quote the registered hash")
    bad = preflight(spec, session, h, home, root)
    if bad: raise SystemExit("REFUSED (no shot spent):\n  - " + "\n  - ".join(bad))
    log = f"{root or ROOT}/council/sessions/{session}/holdout_log.jsonl"
    with open(log, "a") as lk:   # the lock covers numbering AND the already-fired check AND the write of `started`
        try:
            import fcntl; fcntl.flock(lk, fcntl.LOCK_EX)
        except Exception: pass
        if any(r.get("status") == "started" and r.get("spec_hash") == h for r in map(_j, open(log))): raise SystemExit(f"REFUSED (no shot spent): spec hash {h} was already fired")
        shot = next_shot(log)
        lk.write(json.dumps({"shot": shot, "status": "started", "utc": time.strftime("%Y-%m-%d %H:%M:%S"), "spec_hash": h, "spec": spec}) + "\n"); lk.flush(); os.fsync(lk.fileno())
    try:
        res = report(load("sealed", spec["venue"], home), spec, spec["alpha"])
    except BaseException as ex:
        log_append(log, {"shot": shot, "status": "crashed", "error": repr(ex)}); raise
    log_append(log, {"shot": shot, "status": "result", "spec_hash": h, "result": res})
    printer(f"HOLDOUT SHOT #{shot} (logged before printing) spec_hash={h}"); printer(json.dumps(res, indent=1))
    return res

def _j(l):
    try: return json.loads(l)
    except Exception: return {}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["spec-example", "hash", "check", "dry", "run"]); ap.add_argument("spec", nargs="?")
    ap.add_argument("--session"); ap.add_argument("--hash"); ap.add_argument("--show-leak", action="store_true"); ap.add_argument("--no-diagnostics", action="store_true"); a = ap.parse_args()
    if a.cmd == "spec-example": print(json.dumps(EX, indent=1)); return
    spec = json.load(open(a.spec))
    if a.cmd == "hash": print(spec_hash(spec)); return
    if a.cmd == "run":
        if not a.session or not a.hash: sys.exit("run needs --session S and --hash H (the hash quoted in the registration turn)")
        run_shot(spec, a.session, a.hash); return
    bad = check_schema(spec) + gate(spec) + cluster_gate(spec, allow_diag=(a.cmd == "dry"))
    if a.cmd == "check":
        print(json.dumps({"status": "REFUSED" if bad else "CLEAN", "reasons": bad, "spec_hash": spec_hash(spec)}, indent=1)); sys.exit(2 if bad else 0)
    if bad and not a.show_leak:
        print(json.dumps({"status": "REFUSED (`run` would refuse this spec; add --show-leak to see the size of the leak on discovery)", "reasons": bad}, indent=1)); sys.exit(2)
    df = load("discovery", spec["venue"]); out = {"gate": {"status": "REFUSED" if bad else "CLEAN", "reasons": bad}, "report": report(df, spec, spec["alpha"])}
    if not a.no_diagnostics: out["discovery_diagnostics"] = diagnostics(df, spec, spec["alpha"])
    print(json.dumps(out, indent=1))

if __name__ == "__main__": main()
