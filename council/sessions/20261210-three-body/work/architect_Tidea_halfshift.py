# ARCHITECT idea round: class I <-> half-period shift symmetry w = u g(u)?  (and literal rho-palindrome w = u rho(u^-1))
import collections
rows=[l.split() for l in open('architect_Tidea_liao_orbits.txt') if not l.startswith('#')]
inv={'a':'A','A':'a','b':'B','B':'b'}
G={'tau(a->A,b->B)':{'a':'A','A':'a','b':'B','B':'b'},'s(a<->b)':{'a':'b','b':'a','A':'B','B':'A'},'tau*s(a->B,b->A)':{'a':'B','B':'a','b':'A','A':'b'}}
rho=G['tau*s(a->B,b->A)']
ap=lambda m,u:''.join(m[c] for c in u); rv=lambda u:''.join(inv[c] for c in reversed(u))
c=collections.Counter()
for cl,ic,*_,w in rows:
    n=len(w)//2; u=w[:n]
    c[(cl,'w=u rho(u^-1)')]+= (w==u+ap(rho,rv(u)))
    for nm,g in G.items():
        c[(cl,'w=u '+nm+'(u)')]+= (w==u+ap(g,u))
        # any rotation? (half-shift symmetry with other basepoint)
        c[(cl,'g(w)=rot_{n}(w) '+nm)]+= (ap(g,w)==w[n:]+w[:n])
tot=collections.Counter(r[0] for r in rows)
for k,v in sorted(c.items()):
    if v: print(f'{k[0]:5s} {k[1]:32s} {v:4d}/{tot[k[0]]}')
