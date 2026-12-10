# HERETIC T027: Python mirror of the Lean definitions in Hyperbola.lean (hypQAnti, badAnti, ...),
# checks Q <= 4*#bad + 2 on both families for all pairs k1 != k2, and reports the slack.
import sys
def run(p):
    H={k:[(x,y) for x in range(p-1) for y in range(p-1) if ((x+1)*(y+1)-k)%p==0] for k in range(1,p)}
    worst=None; minbad=10**9; zero=0
    for k1 in range(1,p):
        for k2 in range(1,p):
            if k1==k2: continue
            S=H[k1]+H[k2]; tot=0; Qs=0
            for L in (lambda q:q[0]+q[1], lambda q:q[0]+(p-2-q[1])):
                Q=sum(1 for a in H[k1] for b in H[k2] if L(a)==L(b))
                cnt={}
                for q in S: cnt[L(q)]=cnt.get(L(q),0)+1
                bad=sum(1 for v in cnt.values() if v>=3)
                assert Q<=4*bad+2,(p,k1,k2)
                tot+=bad; Qs+=Q
            minbad=min(minbad,tot); zero+= (tot==0)
    return minbad, zero
for p in [5,7,11,13,17,19,23,29,31,37,41,43]:
    print(p, "min #bad (anti+diag) over pairs:", *run(p)[:1], " pairs with none:", run(p)[1])
