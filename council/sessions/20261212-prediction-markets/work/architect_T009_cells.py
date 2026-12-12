"""ARCHITECT T009: cell sizes, sd and MDE for candidate holdout shots (discovery only; counts/variances, plus ONE reliability table per clock).
Ledger: this script looks at 3 clocks x 6 bins = 18 reliability cells (self-reported)."""
import pandas as pd, numpy as np, warnings; warnings.filterwarnings("ignore")
d=pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz',low_memory=False)
HOLD_FRAC=6.8/20.4   # README: holdout 6.8k markets vs discovery 20.4k (a count of rows, not outcomes)
print("N",len(d),"events",d.event.nunique(),"neg_risk share",d.neg_risk.mean().round(3))
print("early_close share",d.early_close.mean().round(3), "y mean",d.y.mean().round(3))
bins=[0,.02,.05,.10,.20,.40,.60,.80,.90,.95,.98,1.0001]
for col in ['p_s7','p_s30','p_a7','p_a30']:
    x=d[d[col].notna()].copy(); x['b']=pd.cut(x[col],bins,right=False)
    g=x.groupby('b',observed=True).agg(n=('y','size'),ev=('event','nunique'),p=(col,'mean'),f=('y','mean'))
    g['gap']=g.f-g.p
    # event-cluster SE of mean (y - p)
    x['r']=x.y-x[col]
    se=x.groupby('b',observed=True).apply(lambda z: np.sqrt((z.groupby('event').r.sum()**2).sum())/len(z))
    g['se']=se; print('\n',col); print(g.round(4).to_string())
