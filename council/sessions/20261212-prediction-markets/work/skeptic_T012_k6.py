"""skeptic_T012_k6: attack candidate K6 (NO on p_a3 in [.35,.95)).  DISCOVERY ONLY (/home/user/pmdata/discovery)."""
import numpy as np, pandas as pd, re
d = pd.read_csv('/home/user/pmdata/discovery/polymarket.csv.gz', low_memory=False)
def pr(*a): print(*a, flush=True)
HS=0.01
def sel_k6(df, col='p_a3', lo=.35, hi=.95): return df[(df[col]>=lo)&(df[col]<hi)].copy()
def ret(df, col='p_a3', hs=HS):
    ask = (1-df[col]) + hs; cap = ask; net = (1-df['y']) - ask; return net/cap        # per-dollar (no fee)
def ci(df, r, key):
    x = pd.DataFrame({'r': r.values, 'k': key.values}); g = x.groupby('k').r; S = g.sum(); n=len(x); m=r.mean()
    S2 = (x.assign(rr=x.r-m).groupby('k').rr.sum()**2).sum(); G=len(S)
    se = np.sqrt(G/(G-1)*S2)/n; return m, se, G
df = sel_k6(d); r = ret(df)
df['sday']=(df.t_start//86400); df['eday']=(df.end_sched//86400); df['eweek']=df.eday//7; df['sweek']=df.sday//7
df['eevent']=df.event.fillna(df.id).astype(str)
pr('K6 n=',len(df),'mean per $ =',round(r.mean(),4))
for k in ['id','eevent','sday','sweek','eday','eweek']:
    m,se,G = ci(df,r,df[k]); pr(f'  cluster={k:7s} G={G:5d}  se={se:.4f}  t={m/se:.2f}')
# stale quote: price at age 3 equals first observed price
df['stale']=(df.p_first.round(4)==df.p_a3.round(4)); df['seed50']=(df.p_first.round(3)==0.5)
for name,mask in [('p_a3==p_first (no price move since listing)',df.stale),('p_a3!=p_first',~df.stale),('p_first==0.5',df.seed50),('p_first!=0.5',~df.seed50),
                  ('neg_risk',df.neg_risk==True),('not neg_risk',df.neg_risk!=True)]:
    s=df[mask]; 
    if len(s)<30: pr(name,len(s)); continue
    rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'  {name:45s} n={len(s):5d} mean={m:+.3f} se(end-day)={se:.3f} yes-rate={s.y.mean():.3f} mean p_a3={s.p_a3.mean():.3f}')
# time halves and eras by start
q=df.t_start.quantile([1/3,2/3]).values
for i,(a,b) in enumerate([(0,q[0]),(q[0],q[1]),(q[1],9e18)]):
    s=df[(df.t_start>=a)&(df.t_start<b)]; rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'  era{i+1} n={len(s)} mean={m:+.3f} se(end-day)={se:.3f}')
# crypto/regex categories
cry = df.question.str.contains(r'bitcoin|btc|ethereum|eth |solana|xrp|crypto|price of|above \$|up or down', case=False, na=False)
spt = df.question.str.contains(r' vs\.? |win on|beat|spread|o/u|nba|nfl|nhl|mlb|epl|premier league', case=False, na=False)
for name,mask in [('crypto-like',cry),('sports-like',spt),('other',~cry&~spt)]:
    s=df[mask]; rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'  {name:12s} n={len(s):5d} mean={m:+.3f} se(end-day)={se:.3f}')
# volume terciles (look-ahead diagnostic; the frame floor is $20k lifetime)
df['vt']=pd.qcut(df.volume,3,labels=['lo','mid','hi'])
for v,s in df.groupby('vt'):
    rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'  volume tercile {v}: n={len(s)} vol range [{s.volume.min():.0f},{s.volume.max():.0f}] mean={m:+.3f} se={se:.3f}')
# volume just above the 20k floor
s=df[df.volume<30000]; rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'  volume<30k: n={len(s)} mean={m:+.3f} se={se:.3f}')
# scheduled life
for lo,hi in [(0,7),(7,14),(14,45),(45,1e9)]:
    s=df[(df.life_sched_days>=lo)&(df.life_sched_days<hi)]; 
    if len(s)<30: continue
    rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'  life_sched [{lo},{hi}) n={len(s)} mean={m:+.3f} se={se:.3f}')
# lifetime filter bound: markets with realised life<=3d are dropped by the build (life>=3d).  K6 requires an observation at age 3 => realised life >=3d: selection on survival to age 3.
pr('share of K6 selection with realised life_days in [3,4):', round(((df.life_days>=3)&(df.life_days<4)).mean(),3), ' YES-rate there:', round(df[(df.life_days>=3)&(df.life_days<4)].y.mean(),3))
pr('YES-rate: life<5d', round(df[df.life_days<5].y.mean(),3), 'life>=5d', round(df[df.life_days>=5].y.mean(),3))
# spread tolerance
for hs in [0.0,0.01,0.02,0.03,0.04,0.05]:
    rr=ret(df,hs=hs); m,se,G=ci(df,rr,df.eday); pr(f'  half-spread {hs:.2f}: mean={m:+.3f} se(end-day)={se:.3f}')
# tradability: how many selected have |p_a3 - 0.5| tiny and p_first==0.5 (default seeded listing)
pr('share p_a3==0.5 exactly:', round((df.p_a3==0.5).mean(),3))
# falsification control: same rule on p_a3 but for markets whose price at age 3 is within 1c of price at age 1 (no new info)

pr('\n=== part 2: where in the market life does the K6 profit sit? (remaining life after the age-3 signal, realised = look-ahead DIAGNOSTIC)')
df['rem_real']=(df.t_end-df.t_start)/86400-3.0
df['rem_sched']=df.life_sched_days-3.0
for name,col,bins in [('realised remaining (days)','rem_real',[-1,0.5,1,2,4,7,14,30,1e9]),('scheduled remaining (days, ex-ante)','rem_sched',[-5,0,1,2,4,7,14,30,1e9])]:
    pr(name)
    for a,b in zip(bins[:-1],bins[1:]):
        s=df[(df[col]>=a)&(df[col]<b)]
        if len(s)<40: continue
        rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'   [{a},{b}) n={len(s):5d} mean={m:+.3f} se={se:.3f} yes-rate={s.y.mean():.3f} mean p={s.p_a3.mean():.3f}')
pr('\n=== neg-risk vs binary, event-weighted: K6 within neg_risk by number of sibling markets in the sample')
nr=df[df.neg_risk==True].copy(); nr['sib']=nr.groupby('eevent').id.transform('count')
for a,b in [(1,2),(2,4),(4,100)]:
    s=nr[(nr.sib>=a)&(nr.sib<b)]
    if len(s)<30: continue
    rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'   neg_risk siblings in [{a},{b}) n={len(s)} mean={m:+.3f} se={se:.3f}')
pr('\n=== conditional on being non-neg-risk AND scheduled life >= 7: ')
s=df[(df.neg_risk!=True)&(df.life_sched_days>=7)]; rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'   n={len(s)} mean={m:+.3f} se={se:.3f}')
s=df[(df.neg_risk!=True)&(df.life_sched_days<7)]; rr=ret(s); m,se,G=ci(s,rr,s.eday); pr(f'   life<7: n={len(s)} mean={m:+.3f} se={se:.3f}')
# is p_a3 the pinned/resolution price for short markets? distribution of p_a3 when remaining realised < 1 day
s=df[df.rem_real<1]; pr('p_a3 quantiles when realised remaining<1d:', s.p_a3.quantile([.1,.5,.9]).round(3).tolist(), ' yes-rate', round(s.y.mean(),3), 'n=',len(s))
pr('share of K6 with realised remaining <1d / <2d:', round((df.rem_real<1).mean(),3), round((df.rem_real<2).mean(),3))

pr('\n=== part 3: K6 under a category fee schedule (taker fee r*ask*(1-ask) per contract; crypto .07, sports .05, politics/other .04) as in the fee era')
cry = df.question.str.contains(r'bitcoin|btc|ethereum|eth |solana|xrp|crypto|price of|above \$|up or down', case=False, na=False)
spt = df.question.str.contains(r' vs\.? |win on|beat|spread|o/u|nba|nfl|nhl|mlb|epl|premier league', case=False, na=False)
rate = np.where(cry,0.07,np.where(spt,0.05,0.04))
for hs in [0.01,0.02,0.03]:
    ask=(1-df.p_a3)+hs; fee=rate*ask*(1-ask); cap=ask+fee; net=(1-df.y)-cap; rr=net/cap
    m,se,G=ci(df,rr,df.eday); m2,se2,G2=ci(df,rr,(df.t_end//86400).astype(int))
    pr(f'  hs={hs:.2f}  net/$={m:+.3f}  se(sched end-day)={se:.3f}  se(realised end-day)={se2:.3f}  fee/capital={np.mean(fee/cap):.3f}')
pr('  maker-style (no fee, no spread cost but ONLY filled when price moves against you: unknown fill rate): gross NO return at mid =', round(ret(df,hs=0.0).mean(),3))
