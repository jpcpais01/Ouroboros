import sympy as sp
# N-site cross-inhibition, equal quality, symmetric point; stability of symmetric state
g,a,r,s,x=sp.symbols('g a r s x',positive=True)
for N in [2,3,4,5]:
    xu=1-N*x
    f=g*xu-a*x+r*x*xu-s*x*(N-1)*x   # per-site rate /x? (xdot_i)
    sol=[v for v in sp.solve(f,x)]
    # Jacobian eigen: symmetric mode & antisymmetric mode
    X=sp.symbols('X1:%d'%(N+1))
    U=1-sum(X)
    F=[g*U-a*X[i]+r*X[i]*U-s*X[i]*(sum(X)-X[i]) for i in range(N)]
    J=sp.Matrix(F).jacobian(X)
    Js=J.subs({X[i]:x for i in range(N)})
    # antisym eigenvalue: diag - offdiag
    lam=sp.simplify(Js[0,0]-Js[0,1])
    print(N,sp.factor(lam))
