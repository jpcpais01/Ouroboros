"""Independent collinearity check in the F_q[t] twin: P,Q,R collinear iff det(Q-P,R-P)=0 in F_q[t].
usage: python3 craftsman_T024_twincheck.py q k file_with_'points:'_line"""
import sys, ast, itertools
q=int(sys.argv[1]); k=int(sys.argv[2]); n=q**k
def poly(x): return [(x//q**i)%q for i in range(k)]
def sub(a,b): return [(x-y)%q for x,y in zip(a,b)]
def mul(a,b):
    r=[0]*(2*k)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
    return r
for line in open(sys.argv[3]):
    if 'points' in line:
        P=ast.literal_eval(line.split(':',1)[1].strip())
        rows={};cols={}
        for f,g in P: rows[g]=rows.get(g,0)+1; cols[f]=cols.get(f,0)+1
        bad=[]
        for A,B,C in itertools.combinations(P,3):
            u=sub(poly(B[0]),poly(A[0])),sub(poly(B[1]),poly(A[1])); v=sub(poly(C[0]),poly(A[0])),sub(poly(C[1]),poly(A[1]))
            if all(x==0 for x in sub(mul(u[0],v[1]),mul(u[1],v[0]))): bad.append((A,B,C))
        print(f"|S|={len(P)} rows {set(rows.values())} ({len(rows)}) cols {set(cols.values())} ({len(cols)}) collinear triples {len(bad)}; e.g. {bad[:2]}")
