"""HERETIC T020: the 'ladder envelope' LE(L): two half-triangles A,B; corner alpha_k (beta_k) joined by two 1/2-edges to
the first (last) rung of ladder k; ladder = L rungs of weight 1, rails of weight 1/2.  Checks (exact, small L):
 (i) x is a subtour point (degrees 2, global min cut 2 by Stoer-Wagner on 2x),
 (ii) the 1/2-edges form a connected spanning subgraph => no vertex set has a boundary made only of 1-edges
      => every blossom (2-matching) inequality holds (characterisation in the turn text; also brute-forced for L=1),
 (iii) cost c=1 on rails, 0 elsewhere: c.x = 3(L-1); every tour costs >= 4(L-1)-2 (parity argument in the turn text)."""
import networkx as nx, itertools
from fractions import Fraction as Fr
def LE(L):
    G=nx.Graph()
    def add(a,b,w): G.add_edge(a,b,weight=w)
    for side in 'AB':
        for k in range(3): add((side,k),(side,(k+1)%3),1)          # weights are 2x: half-edge -> 1
    for k in range(3):
        for i in range(L):
            add(('a',k,i),('b',k,i),2)                                # rung, x=1
            if i<L-1:
                add(('a',k,i),('a',k,i+1),1); add(('b',k,i),('b',k,i+1),1)
        add(('A',k),('a',k,0),1); add(('A',k),('b',k,0),1)
        add(('B',k),('a',k,L-1),1); add(('B',k),('b',k,L-1),1)
    return G
for L in (1,2,3,5):
    G=LE(L)
    degs={sum(d['weight'] for _,_,d in G.edges(v,data=True)) for v in G}
    cut,_=nx.stoer_wagner(G)
    half=nx.Graph([(a,b) for a,b,d in G.edges(data=True) if d['weight']==1]); half.add_nodes_from(G)
    print(f"L={L}: n={G.number_of_nodes()} 2x-degrees={degs} min cut of 2x={cut} (need 4); half-edge graph connected: {nx.is_connected(half)}")
# brute-force blossom check for L=1 (n=12): handle H, F subset of delta(H) odd: x(delta(H)\F)+|F|-x(F)>=1
G=LE(1); V=list(G); idx={v:i for i,v in enumerate(V)}
E=[(idx[a],idx[b],Fr(d['weight'],2)) for a,b,d in G.edges(data=True)]
worst=None
for mask in range(1,2**(len(V)-1)):
    cutE=[w for a,b,w in E if ((mask>>a)&1)!=((mask>>b)&1)]
    # best F: take edges with x>1/2 into F (gain), parity fix costs min |1-2x|
    base=sum(min(w,1-w) for w in cutE); k=sum(1 for w in cutE if w>Fr(1,2))
    # edges with w==1/2 are indifferent: parity can be fixed for free if any exists
    if k%2==1 or any(w==Fr(1,2) for w in cutE): val=base
    else: val=base+min(abs(1-2*w) for w in cutE)
    if worst is None or val<worst: worst=val
print("L=1: min over all handles of the blossom LHS =",worst,"(inequality needs >= 1)")
