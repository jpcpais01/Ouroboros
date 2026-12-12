"""E4: one-interval price jumps, then drift or reversal? signal known at time N (both prices ex-ante), trade at p_s{N}. Net with 2c half spread, end-day clusters."""
import sys; sys.path.insert(0,'.')
from heretic_T012_lib import *
d=load()
pairs=[("p_s14","p_s7"),("p_s7","p_s3"),("p_s3","p_s1"),("p_s30","p_s14"),("p_a14","p_a30"),("p_a7","p_a14"),("p_a3","p_a7")]
for a_,b_ in pairs:
    # signal: jump = later price - earlier price; trade at the later price (b_) if it is later in calendar (s: smaller N is later; a: larger N is later)
    s=d.dropna(subset=[a_,b_]).copy(); s["jump"]=s[b_]-s[a_]
    print(f"\n== jump {a_}->{b_}  n={len(s)}")
    for lo,hi,nm in [(-1,-0.2,"big down"),(-0.2,-0.05,"down"),(-0.05,0.05,"flat"),(0.05,0.2,"up"),(0.2,1,"big up")]:
        t=s[(s.jump>=lo)&(s.jump<hi)&(s[b_]>0.03)&(s[b_]<0.97)]
        if len(t)<60: continue
        gap_m,gap_se=se_cluster((t.y-t[b_]).values,cl(t))
        ry=evaluate(t,b_,"yes"); rn=evaluate(t,b_,"no")
        print(f"  {nm:9s} n={len(t):5d} meanp={t[b_].mean():.3f} gap y-p={gap_m:+.4f} (se {gap_se:.4f})  YES net={ry['net']:+.4f} t={ry['t']:+.2f} | NO net={rn['net']:+.4f} t={rn['t']:+.2f}")
        log(id=f"E4_{a_}_{b_}_{nm}",family="E4_jump",desc=f"jump {a_}->{b_} {nm}: gap y-p",n=len(t),ncl=ry['ncl'],net=gap_m,se=gap_se,t=gap_m/gap_se,note=f"YES net {ry['net']:+.4f} NO net {rn['net']:+.4f}")
    # regression of y-p on jump (slope) controlling for price decile? simple: gap on jump, cluster endday
    t=s[(s[b_]>0.03)&(s[b_]<0.97)]; X=t.jump.values; Y=(t.y-t[b_]).values
    b=np.polyfit(X,Y,1)[0]; e=Y-np.polyval(np.polyfit(X,Y,1),X); c=cl(t); G=c.max()+1
    Sx=np.bincount(c,(X-X.mean())*e,G); se=np.sqrt((Sx**2).sum())/((X-X.mean())**2).sum()
    print(f"  regression gap on jump: slope={b:+.4f} se={se:.4f} t={b/se:+.2f}   (negative = reversal, positive = momentum/under-reaction)")
    log(id=f"E4reg_{a_}_{b_}",family="E4_jump",desc=f"slope of y-p on jump {a_}->{b_}",n=len(t),ncl=int(G),net=b,se=se,t=b/se)
