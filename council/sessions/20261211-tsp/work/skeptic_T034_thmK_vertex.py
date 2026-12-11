# SKEPTIC T034: are the (H3) square cores with cubic trail graph (theta* = 5/9) vertices of the subtour polytope?
# A direction d with x +- eps d feasible is 0 on 1-edges and alternates +-d_K around each square; a tight set S gives
# sum over squares cut in "opposite pair" mode of +-2 d_K = 0.  Under (H3) the only tight sets that cut a square in opposite
# mode are (opposite pair of K) + (one 1-edge) [or the same set shifted by one vertex].  So: vertex <=> every square K has
# an opposite pair {e,f} and a 1-edge m with {e,f,m} an edge cut of H.   (Exact, combinatorial.)
import random, itertools, networkx as nx, sys
sys.path.insert(0,'.')
from skeptic_T034_thmK import subtour, theta_star, trail, edge_conn, comps
def forced_zero(n,squares,M):
    out=[]
    for k,(a,b,c,d) in enumerate(squares):
        ok=False
        for pair in (((a,b),(c,d)),((b,c),(d,a))):
            for m in M:
                es=[e for j,(p,q,r,s) in enumerate(squares) for e in ((p,q),(q,r),(r,s),(s,p)) if not (j==k and (e in pair))]
                es+=[e for e in M if e!=m]
                if len(set(comps(n,es)))>1: ok=True
        out.append(ok)
    return out
