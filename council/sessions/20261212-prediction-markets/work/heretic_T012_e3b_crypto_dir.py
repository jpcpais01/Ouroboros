"""E3b: is the crypto favourite overpricing a directional bet on the crypto drawdown (beta) or symmetric (vol)?"""
import sys,re; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load(); q=d.question.fillna("")
c=d[q.str.contains(r"bitcoin|ethereum|solana| xrp|price of",case=False,regex=True)&q.str.contains(r"price of",case=False)].copy()
ql=c.question.str.lower()
c["dir"]=np.select([ql.str.contains("above|greater|more than|higher"),ql.str.contains("less than|below|under|lower"),ql.str.contains("between")],["above","below","between"],"other")
c["month"]=pd.to_datetime(c.t_end,unit="s").dt.strftime("%Y-%m")
print(c.dir.value_counts().to_dict()); print(c.month.value_counts().sort_index().to_dict())
c["ym"]=c.month
for col in ["p_s2","p_s3"]:
    s=c[c[col].notna()]
    for dr in ["above","below","between"]:
        for lo,hi in [(0.5,0.97),(0.2,0.5),(0.03,0.2)]:
            t=s[(s.dir==dr)&(s[col]>=lo)&(s[col]<hi)]
            if len(t)<60: continue
            side="no"; r=evaluate(t,col,side)
            print(f"{col} {dr:8s} NO [{lo},{hi}) n={r['n']:4d} ncl={r['ncl']:3d} net={r['net']:+.4f} se={r['se']:.4f} t={r['t']:+.2f} gross={r['gross']:+.4f} h1={r.get('net_h1',np.nan):+.3f} h2={r.get('net_h2',np.nan):+.3f}")
            log(id=f"E3b_{col}_{dr}_{lo}",family="E3b_crypto_dir",desc=f"crypto {dr} NO {col} [{lo},{hi})",n=r['n'],ncl=r['ncl'],net=r['net'],se=r['se'],t=r['t'],net_h1=r.get('net_h1'),net_h2=r.get('net_h2'))
t=c[(c.p_s3.notna())&(c.p_s3>=0.5)&(c.p_s3<0.97)]
print("\nby month, NO p_s3 in [0.5,0.97):")
for m,g in t.groupby("ym"):
    if len(g)>=25:
        r=evaluate(g,"p_s3","no"); print(f"  {m} n={r['n']:4d} ncl={r['ncl']:3d} net={r['net']:+.4f} se={r['se']:.4f}")
# asset
t=t.assign(asset=np.select([t.question.str.contains("Bitcoin",case=False),t.question.str.contains("Ethereum",case=False),t.question.str.contains("Solana",case=False),t.question.str.contains("XRP",case=False)],["BTC","ETH","SOL","XRP"],"other"))
print("by asset:")
for m,g in t.groupby("asset"):
    if len(g)>=25:
        r=evaluate(g,"p_s3","no"); print(f"  {m} n={r['n']:4d} ncl={r['ncl']:3d} net={r['net']:+.4f} se={r['se']:.4f}")
