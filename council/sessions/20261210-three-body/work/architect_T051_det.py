import itertools, sympy as sp
# G = GL(2,F2) x {+-1}
mats=[]
for a,b,c,d in itertools.product(range(2),repeat=4):
    if (a*d-b*c)%2: mats.append((a,b,c,d))
G=[(m,s) for m in mats for s in (1,-1)]
def mul(x,y):
    (a,b,c,d),s=x; (e,f,g,h),t=y
    return (((a*e+b*g)%2,(a*f+b*h)%2,(c*e+d*g)%2,(c*f+d*h)%2),s*t)
idx={g:i for i,g in enumerate(G)}
def R(x):
    M=sp.zeros(12,12)
    for g in G: M[idx[mul(x,g)],idx[g]]=1
    return M
xo=((1,1,1,0),-1); xe=((0,1,1,0),-1)
z=sp.symbols('z')
D=((1-z**2)*sp.eye(12)-z*R(xo)-z**2*R(xe)).det()
print(sp.factor(D))
