# Independent check (q=2): collinearity in F_2(t)^2 via the determinant over F_2[t] (carry-less products).
import itertools, sys, ast
def clmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def check(n,P):
    rows=[sum(1 for p in P if p[1]==y) for y in range(n)]; cols=[sum(1 for p in P if p[0]==x) for x in range(n)]
    bad=sum(1 for a,b,c in itertools.combinations(P,3) if clmul(b[0]^a[0],c[1]^a[1])==clmul(b[1]^a[1],c[0]^a[0]))
    return set(rows),set(cols),bad
P16=[(0, 0), (0, 8), (1, 4), (1, 12), (2, 6), (2, 14), (3, 2), (3, 10), (4, 6), (4, 14), (5, 2), (5, 10), (6, 0), (6, 8), (7, 4), (7, 12), (8, 5), (8, 15), (9, 1), (9, 11), (10, 1), (10, 11), (11, 5), (11, 15), (12, 3), (12, 9), (13, 7), (13, 13), (14, 7), (14, 13), (15, 3), (15, 9)]
print("k=4 twin solution: rows",*check(16,P16)[:2],"collinear triples",check(16,P16)[2])
for line in open(sys.argv[1]) if len(sys.argv)>1 else []:
    if line.startswith('points:'):
        P=ast.literal_eval(line[7:].strip()); n=int(max(max(p) for p in P))+1
        print("file solution n=",n,check(n,P))
