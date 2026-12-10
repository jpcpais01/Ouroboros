# ARCHITECT, idea round: which letter-automorphisms / reversals fix the Li-Liao words?
import itertools, collections
rows=[l.split() for l in open('architect_Tidea_liao_words.txt') if not l.startswith('#')]
inv={'a':'A','A':'a','b':'B','B':'b'}
def winv(w): return ''.join(inv[c] for c in reversed(w))
def free_reduce(w):
    st=[]
    for c in w:
        if st and st[-1]==inv[c]: st.pop()
        else: st.append(c)
    return ''.join(st)
def cyc_reduce(w):
    w=free_reduce(w)
    while len(w)>=2 and w[0]==inv[w[-1]]: w=w[1:-1]
    return w
def is_rot(u,v): return len(u)==len(v) and u in v+v
# signed permutations of {a,b}
auts=[]
for x,y in [('a','b'),('b','a')]:
    for sx in [0,1]:
        for sy in [0,1]:
            m={'a': x.upper() if sx else x, 'b': y.upper() if sy else y}
            m['A']=inv[m['a']]; m['B']=inv[m['b']]
            auts.append(m)
def name(m): return 'a->%s,b->%s'%(m['a'],m['b'])
def ap(m,w): return ''.join(m[c] for c in w)
cnt=collections.Counter(); cnt_lit=collections.Counter()
reduced_ok=0
for cl,ic,w in rows:
    if cyc_reduce(w)==w: reduced_ok+=1
    for m in auts:
        for rev in [False,True]:
            img=ap(m,winv(w) if rev else w)
            key=(cl,name(m),'rev' if rev else 'fwd')
            if img==w: cnt_lit[key]+=1
            if is_rot(img,w): cnt[key]+=1
print('words cyclically reduced:',reduced_ok,'/',len(rows))
classes=collections.Counter(r[0] for r in rows)
print('\nsymmetries holding for ALL words of a class (cyclic | literal):')
for cl in sorted(classes):
    for m in auts:
        for rev in ['fwd','rev']:
            k=(cl,name(m),rev); c=cnt[k]; cl_=cnt_lit[k]
            if c>0 and not (name(m)=='a->a,b->b' and rev=='fwd'):
                print(f'{cl:5s} n={classes[cl]:3d}  {name(m):12s} {rev}: cyclic {c:3d}  literal {cl_:3d}')
# lengths, exponent sums
L=[len(w) for _,_,w in rows]; print('\nlengths even:',all(l%2==0 for l in L),'min',min(L),'max',max(L))
es=collections.Counter((w.count('a')-w.count('A'), w.count('b')-w.count('B')) for _,_,w in rows)
print('exponent sums (a,b):',es.most_common(10))
# first/last letters
print('start/end:',collections.Counter((cl,w[:2],w[-2:]) for cl,_,w in rows).most_common(12))
