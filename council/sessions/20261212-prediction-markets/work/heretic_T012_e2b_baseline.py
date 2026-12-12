"""E2b: is the text-model NO profit just 'NO on crypto-price markets' / 'NO at mid prices'? Compare to price-matched unselected markets (test half)."""
import sys,re; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load(); col="p_s3"
x=d[d[col].notna()].copy()
x["crypto"]=x.question.str.contains(r"price of|bitcoin|ethereum|solana|xrp|btc|eth",case=False,regex=True)
for nm,s in [("all",x),("crypto-price",x[x.crypto]),("non-crypto",x[~x.crypto])]:
    for lo,hi in [(0.05,0.2),(0.2,0.5),(0.5,0.8),(0.8,0.97)]:
        t=s[(s[col]>=lo)&(s[col]<hi)]
        r=evaluate(t,col,"no")
        print(f"{nm:13s} NO p_s3 in [{lo},{hi}): n={r['n']:5d} ncl={r['ncl']:4d} net={r['net']:+.4f} se={r['se']:.4f} t={r['t']:+.2f} h1={r.get('net_h1',np.nan):+.4f} h2={r.get('net_h2',np.nan):+.4f}")
        log(id=f"E2b_{nm}_{lo}_{hi}",family="E2b_baseline",desc=f"NO {nm} {col} [{lo},{hi})",n=r['n'],ncl=r['ncl'],net=r['net'],se=r['se'],t=r['t'],net_h1=r.get('net_h1'),net_h2=r.get('net_h2'))
