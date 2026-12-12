"""E1c: do sampled-sibling overrounds persist across clocks (real quotes) or vanish (stale prints)? pairwise availability."""
import sys; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load(); nr=d[d.neg_risk]
def S(col,legs=None):
    x=nr[nr[col].notna()]; g=x.groupby("event"); return pd.DataFrame({"S":g[col].sum(),"k":g.size()})
for a_,b_ in [("p_s14","p_s7"),("p_s7","p_s3"),("p_s7","p_s1"),("p_s3","p_s1"),("p_a7","p_s3")]:
    x=nr.dropna(subset=[a_,b_]); g=x.groupby("event")
    e=pd.DataFrame({"Sa":g[a_].sum(),"Sb":g[b_].sum(),"k":g.size(),"Sy":g.y.sum()}); e=e[e.k>=2]
    hi=e[e.Sa>1+e.k*HS]; mid=e[(e.Sa>0.9)&(e.Sa<1.05)]
    print(f"{a_}->{b_}: events {len(e)}; high-S (>1+k*hs) n={len(hi)}: S_a={hi.Sa.mean():.3f} S_b={hi.Sb.mean():.3f}  ({(hi.Sb>1+hi.k*HS).mean():.2f} still above)   mid-S n={len(mid)}: S_a={mid.Sa.mean():.3f} S_b={mid.Sb.mean():.3f}")
    # profit at b of the basket selected at a
    hi=hi.assign(real_b=hi.Sb-hi.Sy-hi.k*HS)
    print(f"      realised basket profit if entered at {b_} given selected at {a_}: {hi.real_b.mean():+.3f} per event ({hi.real_b.sum()/ (hi.k-hi.Sb+hi.k*HS).sum():+.3f} per $cap)")
