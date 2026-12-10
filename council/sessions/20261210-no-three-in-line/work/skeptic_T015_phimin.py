# SKEPTIC T015: simulated-annealing search for 2-regular S with Phi(S) < B_Phi(n) (would refute CRAFTSMAN P2).
import random, math, sys
from math import gcd
sys.path.insert(0,'.')
from skeptic_T015_audit import BPhi
def phi(P):
    s=0
    for i in range(len(P)):
        for j in range(i):
            dx=abs(P[i][0]-P[j][0]); dy=abs(P[i][1]-P[j][1])
            if dx and dy: s+=gcd(dx,dy)-1
    return s
def run(n,steps,seed):
    rnd=random.Random(seed)
    # start: two permutations-like 2-regular: rows i -> {i, i+1 mod n}
    cells=set((x,y) for y in range(n) for x in (y,(y+1)%n))
    P=list(cells); cur=phi(P); best=cur
    for k in range(steps):
        Tm=2.0*(1-k/steps)+0.05
        # switch move: pick (x1,y1),(x2,y2) in S with x1!=x2,y1!=y2, (x1,y2),(x2,y1) not in S -> swap
        a,b=rnd.sample(P,2)
        if a[0]==b[0] or a[1]==b[1]: continue
        c=(a[0],b[1]); d=(b[0],a[1])
        if c in cells or d in cells: continue
        Q=[p for p in P if p!=a and p!=b]+[c,d]
        new=phi(Q)
        if new<=cur or rnd.random()<math.exp((cur-new)/Tm):
            cells.discard(a);cells.discard(b);cells.add(c);cells.add(d);P=Q;cur=new;best=min(best,cur)
    return best
for n in range(7,13):
    B=BPhi(n); m=min(run(n,30000,s) for s in range(4))
    print(f"n={n} B_Phi={B} SA min Phi over 2-regular={m} {'OK' if m>=B else 'VIOLATION'}",flush=True)
