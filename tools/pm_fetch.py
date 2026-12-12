#!/usr/bin/env python3
"""pm_fetch: read-only public data collection for the prediction-market council.
Polymarket (gamma + data-api v2), Manifold, Kalshi (public market-data endpoints). No accounts, no trading.
Polite: <= ~6 req/s overall, retry with backoff on 429/5xx.
Usage: pm_fetch.py poly-meta | poly-hist | manifold | kalshi   (writes JSONL under $PM_DATA, default ~/pmdata/raw)
"""
import json, os, sys, time, urllib.request, urllib.error, threading
from concurrent.futures import ThreadPoolExecutor
RAW = os.path.expanduser(os.environ.get("PM_DATA", "~/pmdata/raw")); os.makedirs(RAW, exist_ok=True)
UA = {"User-Agent": "ouroboros-research/0.1 (read-only public data)"}
_lock = threading.Lock(); _last = [0.0]
def get(url, gap=0.06, tries=6):
    for k in range(tries):
        with _lock:
            w = _last[0] + gap - time.time()
            if w > 0: time.sleep(w)
            _last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504): time.sleep(2 ** k); continue
            if e.code in (404, 410, 400): return None
            raise
        except Exception: time.sleep(2 ** k)
    return None

def poly_meta():
    extra = os.environ.get("PM_META_QS", ""); fn = os.environ.get("PM_META_FILE", "poly_markets.jsonl")
    out = open(f"{RAW}/{fn}", "a"); cur = None; tot = 0
    while True:
        d = get("https://gamma-api.polymarket.com/markets/keyset?closed=true&limit=100" + extra + (f"&after_cursor={cur}" if cur else ""))
        if not d or not d.get("markets"): break
        for m in d["markets"]:
            keep = {k: m.get(k) for k in ("id","question","slug","conditionId","startDate","endDate","closedTime","createdAt","volumeNum","liquidityNum","outcomes","outcomePrices","clobTokenIds","fee","feesEnabled","category","groupItemTitle","negRisk","marketType","umaResolutionStatus","events","tags","lastTradePrice","bestBid","bestAsk","spread","resolutionSource")}
            out.write(json.dumps(keep) + "\n"); tot += 1
        out.flush(); print("poly-meta", tot, flush=True)
        cur = d.get("next_cursor")
        if not cur: break
    print("poly-meta done", tot)

def poly_hist(min_vol=20000):
    seen = set()
    if os.path.exists(f"{RAW}/{os.environ.get("PM_HIST_FILE","poly_hist.jsonl")}"):
        for l in open(f"{RAW}/{os.environ.get("PM_HIST_FILE","poly_hist.jsonl")}"): seen.add(json.loads(l)["id"])
    ms = []
    for l in open(f"{RAW}/{os.environ.get("PM_META_FILE","poly_markets.jsonl")}"):
        m = json.loads(l)
        try:
            from datetime import datetime as D
            f = lambda x: D.fromisoformat(x.replace("Z", "+00:00")).timestamp()
            life = f(m["endDate"]) - f(m.get("startDate") or m["createdAt"])
        except Exception: continue
        if (m.get("volumeNum") or 0) >= min_vol and life >= 3 * 86400 and m["id"] not in seen: ms.append(m)
    import random; random.seed(20261212); random.shuffle(ms); ms = ms[:int(os.environ.get("PM_HIST_N", "40000"))]
    print("poly-hist todo", len(ms), flush=True)
    out = open(f"{RAW}/{os.environ.get("PM_HIST_FILE","poly_hist.jsonl")}", "a"); n = [0]
    def one(m):
        try: toks = json.loads(m["clobTokenIds"] or "[]")
        except Exception: return
        if not toks: return
        d = get(f"https://data-api.polymarket.com/v2/prices-history?tokenId={toks[0]}&interval=max&bucketSeconds=86400&limit=1000")
        if d is None: return
        pts = [(p["timestamp"], p["price"]) for p in d.get("data", [])]
        with _lock:
            out.write(json.dumps({"id": m["id"], "h": pts}) + "\n"); n[0] += 1
            if n[0] % 500 == 0: out.flush(); print("poly-hist", n[0], flush=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(one, ms))
    out.flush(); print("poly-hist done", n[0])

def manifold(max_pages=60):
    out = open(f"{RAW}/manifold_markets.jsonl", "a"); before = None; tot = 0
    for _ in range(max_pages):
        u = "https://api.manifold.markets/v0/markets?limit=1000" + (f"&before={before}" if before else "")
        d = get(u)
        if not d: break
        for m in d:
            if m.get("isResolved") and m.get("outcomeType") == "BINARY" and m.get("resolution") in ("YES", "NO"):
                out.write(json.dumps({k: m.get(k) for k in ("id","question","createdTime","closeTime","resolutionTime","resolution","probability","volume","totalLiquidity","uniqueBettorCount","mechanism","groupSlugs","creatorUsername")}) + "\n"); tot += 1
        before = d[-1]["id"]; out.flush(); print("manifold", tot, flush=True)
        if len(d) < 1000: break

def kalshi(max_pages=2000):
    out = open(f"{RAW}/kalshi_markets.jsonl", "a"); cur = None; tot = 0
    for _ in range(max_pages):
        u = "https://api.elections.kalshi.com/trade-api/v2/markets?status=settled&limit=1000" + (f"&cursor={cur}" if cur else "")
        d = get(u, gap=1.0, tries=10)
        if not d: break
        for m in d.get("markets", []): out.write(json.dumps(m) + "\n"); tot += 1
        out.flush(); print("kalshi", tot, flush=True)
        cur = d.get("cursor")
        if not cur: break

if __name__ == "__main__":
    {"poly-meta": poly_meta, "poly-hist": poly_hist, "manifold": manifold, "kalshi": kalshi}[sys.argv[1]]()
