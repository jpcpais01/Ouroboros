"""SCHOLAR T010: decode and verify Flammenkamp's mirror-symmetric (ort1) no-three-in-line
configurations (from https://wwwhomes.uni-bielefeld.de/achim/no3in/data_1997/known_solutions
and .../new_28_ortho, fetched 2026-12-10), and print their folded sequences w_y.
Encoding: first char = symmetry class; then 2 column chars per row, rows top to bottom."""
from itertools import combinations
A="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
CONF={
 "ort1 n=4 ":"-02131302",
 "ort1 n=8 ":"-1357240606245713",
 "full n=10":"*45271836090936182745",
 "ort1 n=26":"-5GHJ9B0F1M78AK3O26CE4LDINPNPDI4LCE263OAK781M0F9BHJ5G",
 "ort1 n=28":"-4NBG8JCF4NCF5M1Q3O7KDE2P0R7KBG0R9I1Q6L3O2PAH8JDE5M6L9IAH",
}
def decode(s):
    b=s[1:]; n=len(b)//2
    return n,[(A.index(b[i]),i//2) for i in range(len(b))]   # (x,y)
def ok(n,P):
    S=set(P)
    if len(S)!=2*n: return False,"dup"
    for k in range(n):
        if sum(1 for p in P if p[0]==k)!=2 or sum(1 for p in P if p[1]==k)!=2: return False,"rowcol"
    for a,b,c in combinations(P,3):
        if (b[0]-a[0])*(c[1]-a[1])==(b[1]-a[1])*(c[0]-a[0]): return False,(a,b,c)
    return True,""
for name,s in CONF.items():
    n,P=decode(s); S=set(P)
    v=all((n-1-x,y) in S for x,y in P); h=all((x,n-1-y) in S for x,y in P)
    if not v and h: P=[(y,x) for x,y in P]; S=set(P)   # transpose so the mirror is vertical
    good,why=ok(n,P)
    w=[None]*n
    for x,y in P: w[y]=abs(2*x-(n-1))
    print(name,"valid" if good else ("INVALID",why),"vert-mirror" if v else "",
          "horiz-mirror" if h else "", "w =",w)
