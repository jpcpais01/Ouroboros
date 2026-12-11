import gzip, json, glob, collections
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher
W='/home/user/Ouroboros/council/sessions/20261211-tsp/work/'
em=lambda a,b: sorted(d['c'] for d in a.values())==sorted(d['c'] for d in b.values())
def G(r):
    g=nx.MultiGraph(); g.add_nodes_from(range(r['n']))
    for a,b in r['half']: g.add_edge(a,b,c='F')
    for a,b in r['one']: g.add_edge(a,b,c='M')
    return g
def inv(r,g):
    Fg=nx.MultiGraph(); Fg.add_nodes_from(range(r['n'])); Fg.add_edges_from(map(tuple,r['half']))
    cyc=tuple(sorted(len(c) for c in nx.connected_components(Fg)))
    # cheap invariant: cycle type, rho_inf, t, sorted multiset of (F-distance profile)
    tri=sum(nx.triangles(nx.Graph(g)).values())
    return (r['n'],cyc,r['rho_inf'],r['t'],r['npm'],r['ngood'],tri)
allrows=[]
for f in sorted(glob.glob(W+'craftsman_T034_match_*.jsonl.gz')):
    fam=f.split('match_')[1].split('.')[0]
    for l in gzip.open(f,'rt'):
        r=json.loads(l); r['fam']=fam; allrows.append(r)
print('entries',len(allrows))
buckets=collections.defaultdict(list)
for r in allrows:
    g=G(r); buckets[inv(r,g)].append((r,g))
classes=[]  # list of lists
for key,items in buckets.items():
    reps=[]
    for r,g in items:
        for cl in reps:
            if GraphMatcher(cl[0][1],g,edge_match=em).is_isomorphic():
                cl.append((r,g)); break
        else:
            reps.append([(r,g)])
    classes+=reps
print('isomorphism classes of cores (F,M):',len(classes))
def cnt(pred): return sum(1 for cl in classes if pred(cl[0][0])), sum(1 for r in allrows if pred(r))
print('fail t>1/3 (classes, entries):',cnt(lambda r:r['t']!='1/3'))
print('rho_inf=4/3 (classes, entries):',cnt(lambda r:r['rho_inf']=='4/3'))
print('rho_inf=4/3 and t>1/3 (classes, entries):',cnt(lambda r:r['rho_inf']=='4/3' and r['t']!='1/3'))
byfam=collections.Counter()
for cl in classes:
    byfam[tuple(sorted(set(r['fam'][:2] for r,_ in cl)))]+=1
print(byfam)
# 2-factor family alone
for prefix in ('2f','cubic','cv'):
    sub=[cl for cl in classes if any(r['fam'].startswith(prefix) for r,_ in cl)]
    ent=[r for r in allrows if r['fam'].startswith(prefix)]
    print(prefix,'entries',len(ent),'classes',len(sub))
# k=7 20/17 entries in 2f14
x=[(r,g) for r in allrows if r['fam']=='2f14' and r['rho_inf']=='20/17' for g in [G(r)]]
print('2f14 entries with rho_inf=20/17:',len(x))
reps=[]
for r,g in x:
    for cl in reps:
        if GraphMatcher(cl[0][1],g,edge_match=em).is_isomorphic(): cl.append((r,g)); break
    else: reps.append([(r,g)])
print('  classes:',len(reps),[ (len(cl), sorted(len(c) for c in nx.connected_components(nx.Graph([tuple(e) for e in cl[0][0]['half']])))) for cl in reps])
print(x[0][0]['half'], x[0][0]['one'], x[0][0]['t'])
print([ (r['one']) for r,_ in x])
