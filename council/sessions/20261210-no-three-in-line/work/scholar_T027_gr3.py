import sympy as sp, random
# Lemma-H tensor on a 3-point line: T = delta_{abc} - [ (a,b,c) = (c+1, c-1, c) mod 3 ]
n=3
def T(a,b,c):
    if a==b==c: return 1
    if a==(c+1)%n and b==(c-1)%n: return -1
    return 0
# check Lemma-H support conditions
for a in range(n):
  for b in range(n):
    for c in range(n):
      if len({a,b,c})==2: assert T(a,b,c)==0
xs=sp.symbols('x0:3'); ys=sp.symbols('y0:3')
eqs=[sum(T(a,b,c)*xs[a]*ys[b] for a in range(n) for b in range(n)) for c in range(n)]
M=sp.Matrix(n,n,lambda c,b: sum(T(a,b,c)*xs[a] for a in range(n)))
print("det M_x =", sp.expand(M.det()))
J=sp.Matrix(eqs).jacobian(list(xs)+list(ys))
for trial in range(3):
    xv=[sp.Rational(random.randint(1,50)) for _ in range(n)]
    Mv=M.subs(dict(zip(xs,xv))); ker=Mv.nullspace()
    yv=list(ker[0])
    Jv=J.subs(dict(zip(xs,xv))).subs(dict(zip(ys,yv)))
    print("rank M_x =",Mv.rank()," Jacobian rank at (x,y) =",Jv.rank()," => local dim =",2*n-Jv.rank())
# also contract in other coordinates (GR is coordinate independent per KMZ; check)
for perm in [(0,2,1),(1,2,0)]:
    M2=sp.Matrix(n,n,lambda i,j: sum(T(*[ (a,i,j)[perm.index(k)] for k in range(3)])*xs[a] for a in range(n)))
    print("det, other contraction:", sp.expand(M2.det()))
