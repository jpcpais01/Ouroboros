"""skeptic_T017_gates: G2-G4,G7,G10 for F1/F2/C1 on DISCOVERY only (never sealed). Uses tools/pm_holdout.py functions."""
import json, importlib.util, numpy as np, pandas as pd
spec_=importlib.util.spec_from_file_location('pmh','/home/user/Ouroboros/tools/pm_holdout.py'); pmh=importlib.util.module_from_spec(spec_); spec_.loader.exec_module(pmh)
D='/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/pm_specs_final/'
df=pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz',low_memory=False)
dd=pmh.derived(df)
def sel(spec):
    d=pmh.select(dd,spec); T=pmh.trade_table(d,spec); ok=T['ok']; return d[ok],{k:v[ok] for k,v in T.items()}
def stat(d,T,mode,qty,key):
    inv=pmh.cluster_codes(d,key); G=inv.max()+1; u=1/T['cap']; v=u*T[qty+'_'+mode]
    r,S,W=pmh.ratio_stats(v,u*T['cap'],inv,G,B=500,flips=20000,seed=5); return r,G
for nm in ['F1_young-markets-overpriced-all','F2_young-standalone-overpriced','C1_old-market-placebo']:
    spec=json.load(open(D+nm+'.json')); d,T=sel(spec); print('=====',nm,'n',len(d))
    modes=['res']+(['exit'] if spec['exit']!='resolution' else [])
    for mode in modes:
        for key in ['end_day','end_week','event','start_week' if False else 'start_day']:
            r,G=stat(d,T,mode,'gross',key); print(f"  {mode:4s} gross cluster={key:9s} G={G:5d} est={r['est']:+.4f} se={r['se']:.4f} t={r['t']:.2f} p_flip={r['p_signflip_one_sided']:.5f}")
    # thirds by scheduled end, by era (D1/D2 by t_end median)
    q=d['end_sched'].rank(pct=True).values
    for lab,m in [('third1',q<=1/3),('third2',(q>1/3)&(q<=2/3)),('third3',q>2/3)]:
        u=1/T['cap'][m]; print(f"  {lab}: n={m.sum()} gross res={ (u*T['gross_res'][m]).sum()/(u*T['cap'][m]).sum():+.4f}")
    # composition: gross by YES-price bins (dollar stake)
    p=d[spec['price_col']].values
    for lo,hi in [(.35,.5),(.5,.65),(.65,.8),(.8,.95)]:
        m=(p>=lo)&(p<hi)
        if m.sum()>20:
            u=1/T['cap'][m]; print(f"  YES band [{lo},{hi}): n={m.sum()} gross res={(u*T['gross_res'][m]).sum()/(u*T['cap'][m]).sum():+.4f}   contract-stake mean(win-pside)={np.mean(T['gross_res'][m]):+.4f}")
    # contract stake alt estimand
    inv=pmh.cluster_codes(d,'end_day'); G=inv.max()+1
    r,_,_=pmh.ratio_stats(T['gross_res'],T['pside'],inv,G,B=300,flips=2000,seed=6); print(f"  contract-stake gross/premium (ratio of sums) {r['est']:+.4f} se {r['se']:.4f} t {r['t']:.2f}")
    # neg_risk dtype / counts
    print('  neg_risk values:',d['neg_risk'].value_counts(dropna=False).to_dict())
    print('  mean life_sched_days',d['life_sched_days'].mean().round(1),' share lead<7d',(d['life_sched_days']<7).mean().round(3))
# lag-1 stress: decide at p_a3 band, execute at p_a4 (is p_a4 present?)
print('cols with p_a:',[c for c in df.columns if c.startswith('p_a')])
