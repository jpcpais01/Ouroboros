"""ARCHITECT T009: draft holdout specs, discovery dry-runs (via tools/pm_holdout.evaluate on DISCOVERY only),
D1/D2 time halves, projected holdout size, MDE and power.  Writes work/pm_specs/*.json.
Ledger (self-reported): 7 draft rules x (full, D1, D2) dry-runs = 21 evaluations; 2 reliability tables + 3 small looks earlier (see turn)."""
import sys, json, os, math, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, "/home/user/Ouroboros/tools")
import numpy as np, pandas as pd
import pm_holdout as H
from scipy.stats import norm
OUT="/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/pm_specs"
HF=6.8/20.4   # README: holdout 6.8k vs discovery 20.4k Polymarket markets (row counts only)
FEE=0.04
specs=[
 dict(id="S1",name="mid-core-NO-age7",hypothesis="YES is over-priced at mid prices one week after listing (new markets start near 50% while the base rate of YES is ~27%); buy NO.",
      price_col="p_a7",query="p_a7 >= 0.4 and p_a7 < 0.6 and life_sched_days > 14",side="no",half_spread=0.015,fee={"rate":FEE},lead_days=0,hold_days=14),
 dict(id="S2",name="longlead-NO-age30",hypothesis="Same mechanism at long lead: YES over-priced at 10-60c thirty days after listing; buy NO.",
      price_col="p_a30",query="p_a30 >= 0.1 and p_a30 < 0.6 and life_sched_days > 45",side="no",half_spread=0.015,fee={"rate":FEE},lead_days=0,hold_days=30),
 dict(id="S3",name="FLB-longshot-NO-s7",hypothesis="Classic favourite-longshot bias: YES below 5c one week before the scheduled end is over-priced by more than costs; buy NO. (Expected: NOT an edge; shot buys an equivalence bound.)",
      price_col="p_s7",query="p_s7 < 0.05 and life_sched_days > 14",side="no",half_spread=0.01,fee={"rate":FEE},lead_days=7,hold_days=7),
 dict(id="S4",name="by-date-decay-NO-age14",hypothesis="'by <date>' markets: the price decays more slowly than a constant hazard implies; buy NO at 5-50c two weeks after listing.",
      price_col="p_a14",query="question.str.contains(' by ', case=False, na=False) and p_a14 >= 0.05 and p_a14 < 0.5 and life_sched_days > 30",side="no",half_spread=0.015,fee={"rate":FEE},lead_days=0,hold_days=16),
 dict(id="S5",name="favourite-convergence-YES-s1",hypothesis="One day before the scheduled end, 90-99c favourites are under-priced by more than costs (convergence); buy YES. Disaster tail (50-50/invalid dropped from data) makes this an UPPER bound.",
      price_col="p_s1",query="p_s1 >= 0.90 and p_s1 < 0.99",side="yes",half_spread=0.005,fee={"rate":FEE},lead_days=1,hold_days=1),
 dict(id="S6",name="favourite-carry-YES-s30",hypothesis="Time-value null: 85-98c favourites 30 days before the scheduled end earn a premium over cash ~ f*r*T; buy YES (expected: below costs).",
      price_col="p_s30",query="p_s30 >= 0.85 and p_s30 < 0.98 and life_sched_days > 30",side="yes",half_spread=0.01,fee={"rate":FEE},lead_days=30,hold_days=30),
 dict(id="S7",name="mid-core-NO-s7",hypothesis="Scheduled-end clock version of S1 (p_s7 in 40-60c); only fired if S1 passes (fixed sequence).",
      price_col="p_s7",query="p_s7 >= 0.4 and p_s7 < 0.6 and life_sched_days > 14",side="no",half_spread=0.015,fee={"rate":FEE},lead_days=7,hold_days=7),
]
d=pd.read_csv("/home/user/pmdata/discovery/polymarket.csv.gz",low_memory=False)
t1=d.t_end.quantile(0.5)
G_DISC=len(np.unique((d.t_end//86400).astype(int)))   # distinct end-days in discovery
G_HOLD=(45, 60)                                          # assumed end-days in the holdout window (Feb 20 .. listing stop ~Apr 2026)
def se_ratio(x,key,net,price):
    g=pd.DataFrame({"k":key,"S":net,"W":price}).groupby("k").sum(); est=net.sum()/price.sum()
    return len(g), est, float(np.sqrt(((g.S-est*g.W)**2).sum())/price.sum())
rows=[]
for sp in specs:
    pc=sp["price_col"]; x=d[d[pc].notna()].query(sp["query"],engine="python")
    p=x[pc].values; y=x.y.values; yes=sp["side"]=="yes"
    price=(p if yes else 1-p)+sp["half_spread"]; win=y if yes else 1-y
    net=win-price-sp["fee"]["rate"]*price*(1-price); gross=win-(p if yes else 1-p)
    ge,est,se_e=se_ratio(x,x.event.astype(str).values,net,price)
    gd,_,se_d=se_ratio(x,(x.t_end//86400).astype(int).values,net,price)
    gw,_,se_w=se_ratio(x,(x.t_end//(86400*7)).astype(int).values,net,price)
    D=[]
    for half in (x.t_end<=t1, x.t_end>t1):
        z=net[half.values]; w=price[half.values]; D.append((int(half.sum()), float(z.sum()/w.sum())))
    # projected holdout se: (a) clusters scale with n (x sqrt(1/HF)); (b) fixed number of end-days
    se_a=se_d*math.sqrt(1/HF); se_b=[se_d*math.sqrt(gd/g) for g in G_HOLD]
    rows.append(dict(id=sp["id"],n=len(x),ev=ge,days=gd,price=float(price.mean()),gross=float((gross).sum()/price.sum()),net=float(est),
        se_ev=se_e,se_day=se_d,se_wk=se_w,D1=D[0],D2=D[1],n_hold=int(len(x)*HF),se_a=se_a,se_b=se_b))
    json.dump({"venue":"polymarket",**{k:v for k,v in sp.items() if k!="id"},"cluster":"end_day","alpha":0.01},open(f"{OUT}/{sp['id']}_{sp['name']}.json","w"),indent=1)
W={"S1":.20,"S2":.20,"S3":.10,"S4":.15,"S5":.10,"S6":.05,"S7":0.0}
print("id    n   events days  px   gross    net   se_ev  se_day se_wk | D1 net(n) | D2 net(n) | n_hold | se_hold[a;b45;b60] | MDE(a_i)[a..b60] | power@net [a..b60]")
for r in rows:
    a=(W[r["id"]] or 0.0125)*0.05; z=norm.ppf(1-a)
    ses=[r["se_a"],*r["se_b"]]
    mde=[(z+norm.ppf(.8))*s for s in (ses[0],ses[2])]
    pw=[float(norm.cdf(max(r["net"],0)/s-z)) for s in (ses[0],ses[2])]
    print(f"{r['id']:3} {r['n']:5d} {r['ev']:5d} {r['days']:4d} {r['price']:4.2f} {r['gross']:+.4f} {r['net']:+.4f} {r['se_ev']:.4f} {r['se_day']:.4f} {r['se_wk']:.4f} | {r['D1'][1]:+.3f}({r['D1'][0]}) | {r['D2'][1]:+.3f}({r['D2'][0]}) | {r['n_hold']:5d} | {ses[0]:.4f};{ses[1]:.4f};{ses[2]:.4f} | {mde[0]:.3f}..{mde[1]:.3f} | {pw[0]:.2f}..{pw[1]:.2f}")
