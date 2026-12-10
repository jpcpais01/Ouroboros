# Scholar T018: switching-method kill test. For a valid 2n-config S, apply every 2-switch
# (P=(x1,y1),Q=(x2,y2) -> (x1,y2),(x2,y1), keeps 2-regularity) and count collinear triples created.
# Switching (McKay-Wormald) needs many switches creating EXACTLY one triple; if valid configs are
# isolated (every switch creates many triples), local switching cannot carry the lower tail.
import sys, itertools
from collections import Counter
sys.path.insert(0,'.')
A="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
CONF={26:"-5GHJ9B0F1M78AK3O26CE4LDINPNPDI4LCE263OAK781M0F9BHJ5G",
      28:"-4NBG8JCF4NCF5M1Q3O7KDE2P0R7KBG0R9I1Q6L3O2PAH8JDE5M6L9IAH",
      10:"*45271836090936182745", 8:"-1357240606245713"}
def decode(s):
    b=s[1:]; n=len(b)//2
    return n,[(A.index(b[i]),i//2) for i in range(len(b))]
def col(a,b,c): return (b[0]-a[0])*(c[1]-a[1])==(b[1]-a[1])*(c[0]-a[0])
def triples_through(pt,R):
    R=list(R); t=0
    for a,b in itertools.combinations(R,2):
        if col(pt,a,b): t+=1
    return t
for n,s in CONF.items():
    n,P=decode(s); S=set(P); hist=Counter(); tot=0
    for (x1,y1),(x2,y2) in itertools.combinations(P,2):
        if x1==x2 or y1==y2: continue
        A1,B1=(x1,y2),(x2,y1)
        if A1 in S or B1 in S: continue
        R=S-{(x1,y1),(x2,y2)}
        t=triples_through(A1,R)+triples_through(B1,R)
        t+=sum(1 for c in R if col(A1,B1,c))
        hist[t]+=1; tot+=1
    mean=sum(k*v for k,v in hist.items())/tot
    print(f"n={n}: switches={tot}, mean triples created={mean:.2f}, P(0)={hist[0]/tot:.4f}, P(1)={hist[1]/tot:.4f}, min={min(hist)}")
