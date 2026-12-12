"""E3: 'volatility smile' conjecture: threshold-on-a-continuous-variable markets (crypto price ladders, tweet counts) price tails too thin
=> NO on favourites pays, YES on longshots does not (after spread). Test by family x lead x half, end-day clusters, 2c and 4c half-spread."""
import sys,re; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load()
q=d.question.fillna("")
d["crypto"]=q.str.contains(r"price of (?:bitcoin|ethereum|solana|xrp|btc|eth|dogecoin|bnb|sol)|bitcoin|ethereum|solana| xrp",case=False,regex=True)
d["tweets"]=q.str.contains(r"tweets|posts",case=False,regex=True)&q.str.contains(r"\d")
d["numeric"]=q.str.contains(r"\d")&~d.crypto&~d.tweets&q.str.contains(r"above|below|between|less than|more than|at least|reach|hit|exceed|range|price|%",case=False,regex=True)
fam={"crypto":d.crypto,"tweets":d.tweets,"other-numeric":d.numeric,"rest":~(d.crypto|d.tweets|d.numeric)}
print({k:int(v.sum()) for k,v in fam.items()})
for hs in [0.02,0.04]:
  print("\n##### half-spread",hs)
  for fn,m in fam.items():
    for N in [1,2,3,7,14]:
        col=f"p_s{N}"
        s=d[m&d[col].notna()]
        for side,lo,hi in [("no",0.8,0.97),("no",0.5,0.8),("yes",0.03,0.2)]:
            t=s[(s[col]>=lo)&(s[col]<hi)]
            if len(t)<80: continue
            r=evaluate(t,col,side,hs=hs)
            print(f"{fn:13s} {col:6s} {side.upper():3s} [{lo},{hi}): n={r['n']:5d} ncl={r['ncl']:4d} net={r['net']:+.4f} se={r['se']:.4f} t={r['t']:+.2f} h1={r.get('net_h1',np.nan):+.4f} h2={r.get('net_h2',np.nan):+.4f}")
            if hs==0.02: log(id=f"E3_{fn}_{col}_{side}_{lo}_{hi}",family="E3_vol",desc=f"{fn} {col} {side} [{lo},{hi}) hs2c",n=r['n'],ncl=r['ncl'],net=r['net'],se=r['se'],t=r['t'],net_h1=r.get('net_h1'),net_h2=r.get('net_h2'))
