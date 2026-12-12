"""C1 composition check, DISCOVERY only."""
import json, importlib.util, numpy as np, pandas as pd
spec_=importlib.util.spec_from_file_location('pmh','/home/user/Ouroboros/tools/pm_holdout.py'); pmh=importlib.util.module_from_spec(spec_); spec_.loader.exec_module(pmh)
D='/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/pm_specs_final/'
dd=pmh.derived(pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz',low_memory=False))
base=json.load(open(D+'C1_old-market-placebo.json'))
for lab,extra in [('all',''),('standalone',' and neg_risk == False'),('legs',' and neg_risk == True')]:
    s=dict(base); s['query']=base['query']+extra; d=pmh.select(dd,s); T=pmh.trade_table(d,s); ok=T['ok']; d=d[ok]; T={k:v[ok] for k,v in T.items()}
    inv=pmh.cluster_codes(d,'end_day'); G=inv.max()+1; u=1/T['cap']
    r,_,_=pmh.ratio_stats(u*T['gross_res'],u*T['cap'],inv,G,B=400,flips=2000,seed=3); print(f"C1 {lab:10s} n={len(d)} G={G} gross={r['est']:+.4f} se={r['se']:.4f} ci={np.round(r['ci95'],3)}")
# F1-style on age-clock at p_a14/p_a30 (old) for reference
for col,lo in [('p_a14',14),('p_a30',30)]:
  for lab,extra in [('all',''),('standalone',' and neg_risk == False')]:
    s=dict(base); s['price_col']=col; s['query']=f'{col} >= 0.35 and {col} < 0.95'+extra; d=pmh.select(dd,s); T=pmh.trade_table(d,s); ok=T['ok']; d=d[ok]; T={k:v[ok] for k,v in T.items()}
    inv=pmh.cluster_codes(d,'end_day'); G=inv.max()+1; u=1/T['cap']
    r,_,_=pmh.ratio_stats(u*T['gross_res'],u*T['cap'],inv,G,B=400,flips=2000,seed=3); print(f"{col} {lab:10s} n={len(d)} G={G} gross={r['est']:+.4f} se={r['se']:.4f}")
