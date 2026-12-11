# SKEPTIC T034: independent check of ARCHITECT's Theorem M (T027).
# (i) F_N Eulerian always, tour iff H-(N cap F) connected; (iii) "no matching cut inside F" => all N good; is the converse true?
import itertools, random, networkx as nx
from fractions import Fraction as Fr
def pms(n, edges):
    adj={v:[] for v in range(n)}
    for i,(u,v) in enumerate(edges): adj[u].append(i); adj[v].append(i)
    out=[]
    def rec(used, cur):
        v=next((w for w in range(n) if w not in used), None)
        if v is None: out.append(frozenset(cur)); return
        for i in adj[v]:
            a,b=edges[i]; o=b if a==v else a
            if o in used or o==v: continue
            rec(used|{v,o}, cur+[i])
    rec(frozenset(), []); return out
def conn(n, es):
    p=list(range(n))
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for u,v in es: p[f(u)]=f(v)
    return len({f(v) for v in range(n)})==1
def run(name, G, stats):
    n=G.number_of_nodes(); edges=[tuple(e) for e in G.edges()]
    P=pms(n, edges)
    for M in P:
        F=[i for i in range(len(edges)) if i not in M]
        x=[Fr(1) if i in M else Fr(1,2) for i in range(len(edges))]
        # subtour + matching cuts inside F, brute force over S containing vertex 0
        sub=True; mcut=False
        for mask in range(1, 1<<(n-1)):
            S=(mask<<1)|1
            if S==(1<<n)-1: continue
            cut=[i for i,(u,v) in enumerate(edges) if ((S>>u)&1)!=((S>>v)&1)]
            if sum(x[i] for i in cut)<2: sub=False; break
            if all(i not in M for i in cut):
                vs=[w for i in cut for w in edges[i]]
                if len(vs)==len(set(vs)): mcut=True
        if not sub: continue
        stats['cores']+=1
        bad=0
        for N in P:
            mult=[ (2 if i in N else 1) if i in M else (0 if i in N else 1) for i in range(len(edges))]
            deg=[0]*n
            for i,(u,v) in enumerate(edges): deg[u]+=mult[i]; deg[v]+=mult[i]
            assert all(d in (2,4) for d in deg)
            for v in range(n):
                mi=[i for i in M if v in edges[i]][0]
                assert deg[v]==(4 if mi in N else 2)
            tour=conn(n,[edges[i] for i in range(len(edges)) if mult[i]>0])
            good=conn(n,[edges[i] for i in range(len(edges)) if not (i in N and i not in M)])
            assert tour==good
            bad+= (not good)
        stats['N']+=len(P)
        if mcut and bad==0: stats['mcut_but_all_good']+=1; stats.setdefault('ex',(name,sorted(edges[i] for i in M)))
        if (not mcut) and bad>0: stats['VIOLATION_iii']+=1
        if not mcut: stats['no_mcut']+=1
        if bad: stats['some_bad']+=1
        if name in('petersen','wagner','K33','prism'): print(name,'M=',sorted(edges[i] for i in M),'#PM',len(P),'bad',bad,'mcut',mcut)
stats=dict(cores=0,N=0,mcut_but_all_good=0,VIOLATION_iii=0,no_mcut=0,some_bad=0)
W=nx.cycle_graph(8); W.add_edges_from([(i,i+4) for i in range(4)])
named={'K4':nx.complete_graph(4),'prism':nx.circular_ladder_graph(3),'K33':nx.complete_bipartite_graph(3,3),'petersen':nx.petersen_graph(),'wagner':W,'cube':nx.hypercube_graph(3)}
for k,G in named.items(): run(k, nx.convert_node_labels_to_integers(G), stats)
random.seed(7)
for n in (6,8,10,12):
    for t in range(12 if n<12 else 6):
        G=nx.random_regular_graph(3,n,seed=random.randrange(10**9))
        if nx.is_connected(G): run('rand',G,stats)
print(stats)
