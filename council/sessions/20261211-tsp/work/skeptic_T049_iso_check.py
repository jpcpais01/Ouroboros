# SKEPTIC T049: independent check of "three rigid cores up to isomorphism (six census entries)" and
# "one k=7 core (three entries)".  Own method: subdivide every edge by a coloured vertex (F / M), then simple-graph
# isomorphism with node colours (handles parallel edges).  Reads the CRAFTSMAN's census certificates.
import gzip, json, glob, itertools, collections
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher, categorical_node_match
W='/home/user/Ouroboros/council/sessions/20261211-tsp/work/'
def S(r):
    g=nx.Graph()
    for v in range(r['n']): g.add_node(('v',v),c='v')
    k=0
    for col,key in (('F','half'),('M','one')):
        for a,b in r[key]:
            g.add_node(('e',k),c=col); g.add_edge(('v',a),('e',k)); g.add_edge(('v',b),('e',k)); k+=1
    return g
nm=categorical_node_match('c',None)
rows=[]
for f in sorted(glob.glob(W+'craftsman_T034_match_*.jsonl.gz')):
    for l in gzip.open(f,'rt'):
        r=json.loads(l); r['fam']=f.split('match_')[1].split('.')[0]; rows.append(r)
print('entries',len(rows), 'keys',sorted(rows[0].keys()))
def cyc(r):
    Fg=nx.MultiGraph(); Fg.add_nodes_from(range(r['n'])); Fg.add_edges_from(map(tuple,r['half']))
    return sorted(len(c) for c in nx.connected_components(Fg))
def classes(sel):
    reps=[]
    for r in sel:
        g=S(r)
        for cl in reps:
            if GraphMatcher(cl[0][1],g,node_match=nm).is_isomorphic(): cl.append((r,g)); break
        else: reps.append([(r,g)])
    return reps
rig=[r for r in rows if r['rho_inf']=='4/3' and r['t']!='1/3']
print('rigid entries',len(rig))
for cl in classes(rig):
    r=cl[0][0]; print('  class size',len(cl),'N',r['n'],'F cycles',cyc(r),'t',r['t'],{k:r[k] for k in r if k.startswith('rho')}, [x[0]['fam'] for x in cl])
k7=[r for r in rows if r['rho_inf']=='20/17' and r['n']==14 and cyc(r)==[7,7]]
print('N=14, F=7+7, rho_inf=20/17 entries',len(k7),'classes',len(classes(k7)))
al=[r for r in rows if r['rho_inf']=='20/17']
print('all entries with rho_inf=20/17:',len(al), collections.Counter((r['n'],tuple(cyc(r))) for r in al))
print('fail entries',sum(r['t']!='1/3' for r in rows),' at 4/3:',sum(r['rho_inf']=='4/3' for r in rows))
