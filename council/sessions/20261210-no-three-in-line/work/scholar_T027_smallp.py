# full no-three check for the 12 pairs the anti-diagonal/diagonal mechanism misses (p<=19)
import itertools, re
surv=[tuple(map(int,re.findall(r'=(\d+)',l))) for l in open('scholar_T027_window.out') if l.startswith('SURVIVOR')]
for p,a,b in surv:
    S=[(x,a*pow(x,-1,p)%p) for x in range(1,p)]+[(x,b*pow(x,-1,p)%p) for x in range(1,p)]
    T=sum(1 for P,Q,R in itertools.combinations(S,3) if (Q[0]-P[0])*(R[1]-P[1])==(Q[1]-P[1])*(R[0]-P[0]))
    print(f"p={p} k=({a},{b}) collinear triples={T}")
