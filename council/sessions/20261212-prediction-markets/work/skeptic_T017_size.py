"""Size of the studentised sign-flip test used by pm_holdout.run, on a DEMEANED discovery sample (H0 true by construction). DISCOVERY ONLY."""
import json, importlib.util, numpy as np, pandas as pd
spec_=importlib.util.spec_from_file_location('pmh','/home/user/Ouroboros/tools/pm_holdout.py'); pmh=importlib.util.module_from_spec(spec_); spec_.loader.exec_module(pmh)
D='/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/pm_specs_final/'
dd=pmh.derived(pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz',low_memory=False))
for nm,Gs in [('F1_young-markets-overpriced-all',300),('F2_young-standalone-overpriced',300),('C1_old-market-placebo',230)]:
    spec=json.load(open(D+nm+'.json')); d=pmh.select(dd,spec); T=pmh.trade_table(d,spec); ok=T['ok']; d=d[ok]; T={k:v[ok] for k,v in T.items()}
    inv=pmh.cluster_codes(d,'end_day'); G=inv.max()+1; u=1/T['cap']; v=u*T['gross_res']; cap=u*T['cap']
    est=v.sum()/cap.sum(); S=np.bincount(inv,v-est*cap,G); W=np.bincount(inv,cap,G)   # centred: mean 0
    rng=np.random.default_rng(7); rej={0.05:0,0.01:0}; R=500; ps=[]
    for r in range(R):
        k=rng.integers(0,G,Gs); s=S[k]; w=W[k]
        # studentised sign-flip as in ratio_stats
        est_=s.sum()/w.sum(); res=s-est_*w; se=np.sqrt(Gs/(Gs-1)*(res**2).sum())/w.sum(); T0=est_/se
        e=rng.choice([-1.,1.],(1500,Gs)); Sb=e*s; mb=Sb.sum(1)/w.sum(); sb=np.sqrt(Gs/(Gs-1)*((Sb-mb[:,None]*w)**2).sum(1))/w.sum()
        p=(1+((mb/sb)>=T0).sum())/1501; ps.append(p)
    ps=np.array(ps); print(nm,'G_resample',Gs,'size at .05:',(ps<=.05).mean().round(3),' at .01:',(ps<=.01).mean().round(3),' (R=%d)'%R)
