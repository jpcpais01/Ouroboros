"""SKEPTIC opening idea round: check the 'syzygy clock' identity.
Claim: planar Newtonian 3-body, any masses, centre of mass at rest at 0, angular momentum L=0.
  Delta = (q1-q0)^(q2-q0),  I = sum m_i |q_i|^2,  y = Delta/sqrt(I).
  Then  y'' = -Omega^2 y,  Omega^2 = Q - U/I + 6*(K - Idot^2/(8I))/I,
  Q = sum_{i<j} (m_i+m_j)/r_ij^3,  U = sum m_i m_j / r_ij,  K = (1/2) sum m_i |v_i|^2.
Also: (a) Delta'' = -Q Delta + 2 u'^v' for ANY L (u=q1-q0, v=q2-q0);
      (b) at L=0: 2 u'^v' = (Idot/I) Delta' - (4K/I) Delta;
      (c) Q*I - U >= (m0 m1 m2 / M) * sum 1/r_k  for all masses and shapes;
      (d) equal masses m=1: Q - U/I >= U^3/9, equality iff equilateral.
Exact check at random phase points with mpmath (40 digits); no integration involved.
"""
import mpmath as mp, random
mp.mp.dps = 40
random.seed(20261211)
def wedge(a,b): return a[0]*b[1]-a[1]*b[0]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def rnd(): return mp.mpf(random.uniform(-1,1))
def state(m, L0=True):
    M=sum(m)
    q=[(rnd(),rnd()) for _ in range(3)]; v=[(rnd(),rnd()) for _ in range(3)]
    # centre of mass frame
    cq=(sum(m[i]*q[i][0] for i in range(3))/M, sum(m[i]*q[i][1] for i in range(3))/M)
    cv=(sum(m[i]*v[i][0] for i in range(3))/M, sum(m[i]*v[i][1] for i in range(3))/M)
    q=[sub(x,cq) for x in q]; v=[sub(x,cv) for x in v]
    I=sum(m[i]*dot(q[i],q[i]) for i in range(3))
    L=sum(m[i]*wedge(q[i],v[i]) for i in range(3))
    if L0:  # remove rigid rotation: v_i -= (L/I) J q_i
        w=L/I
        v=[(v[i][0]+w*q[i][1], v[i][1]-w*q[i][0]) for i in range(3)]
    return q,v
def acc(m,q):
    a=[]
    for i in range(3):
        ax=ay=mp.mpf(0)
        for j in range(3):
            if j==i: continue
            d=sub(q[j],q[i]); r=mp.sqrt(dot(d,d))
            ax+=m[j]*d[0]/r**3; ay+=m[j]*d[1]/r**3
        a.append((ax,ay))
    return a
def check(m,L0=True):
    q,v=state(m,L0); a=acc(m,q); M=sum(m)
    u=sub(q[1],q[0]); w=sub(q[2],q[0]); ud=sub(v[1],v[0]); wd=sub(v[2],v[0]); udd=sub(a[1],a[0]); wdd=sub(a[2],a[0])
    D=wedge(u,w); Dd=wedge(ud,w)+wedge(u,wd); Ddd=wedge(udd,w)+2*wedge(ud,wd)+wedge(u,wdd)
    I=sum(m[i]*dot(q[i],q[i]) for i in range(3)); Id=2*sum(m[i]*dot(q[i],v[i]) for i in range(3))
    K=sum(m[i]*dot(v[i],v[i]) for i in range(3))/2
    Idd=4*K+2*sum(m[i]*dot(q[i],a[i]) for i in range(3))
    r={ (0,1):mp.sqrt(dot(u,u)), (0,2):mp.sqrt(dot(w,w)), (1,2):mp.sqrt(dot(sub(w,u),sub(w,u)))}
    U=sum(m[i]*m[j]/r[(i,j)] for (i,j) in r); Q=sum((m[i]+m[j])/r[(i,j)]**3 for (i,j) in r)
    L=sum(m[i]*wedge(q[i],v[i]) for i in range(3))
    y=D/mp.sqrt(I)
    ydd=Ddd/mp.sqrt(I)-Dd*Id/I**mp.mpf(1.5)+mp.mpf(3)/4*D*Id**2/I**mp.mpf(2.5)-D*Idd/(2*I**mp.mpf(1.5))
    Om2=Q-U/I+6*(K-Id**2/(8*I))/I
    res_main=ydd+Om2*y
    res_a=Ddd-(-Q*D+2*wedge(ud,wd))
    res_b=2*wedge(ud,wd)-(Id/I*Dd-4*K/I*D)
    res_LJ=Idd-(4*K-2*U)
    Ksh=K-Id**2/(8*I)
    c=(Q*I-U)-(m[0]*m[1]*m[2]/M)*sum(1/r[k] for k in r)
    return res_main,res_a,res_b,res_LJ,L,Ksh,c,(Q-U/I)/U**3
for name,m in [("equal",[mp.mpf(1)]*3),("unequal",[mp.mpf(1),mp.mpf('0.37'),mp.mpf('2.9')]),("extreme",[mp.mpf(1),mp.mpf(1),mp.mpf('1e-6')])]:
    mx=[mp.mpf(0)]*4; minK=mp.inf; minc=mp.inf; minPhi=mp.inf
    for _ in range(2000):
        rm,ra,rb,rl,L,Ksh,c,Phi=check(m)
        mx=[max(mx[0],abs(rm)),max(mx[1],abs(ra)),max(mx[2],abs(rb)),max(mx[3],abs(rl))]
        minK=min(minK,Ksh); minc=min(minc,c); minPhi=min(minPhi,Phi)
    print(f"{name:8s} L=0, 2000 pts: max|y''+Om^2 y|={mp.nstr(mx[0],3)}  max|res(a)|={mp.nstr(mx[1],3)}  max|res(b)|={mp.nstr(mx[2],3)}  max|LJ res|={mp.nstr(mx[3],3)}  min K_sh={mp.nstr(minK,3)}  min[(QI-U)-m0m1m2/M*sum 1/r]={mp.nstr(minc,3)}  min Phi over samples={mp.nstr(minPhi,6)}")
# with L != 0 the identity (b) must FAIL (control): 
mxb=mp.mpf(0); mxa=mp.mpf(0)
for _ in range(200):
    rm,ra,rb,rl,L,Ksh,c,Phi=check([mp.mpf(1)]*3,L0=False); mxb=max(mxb,abs(rb)); mxa=max(mxa,abs(ra))
print("control L!=0: max|res(a)| =",mp.nstr(mxa,3)," (must be 0);  max|res(b)| =",mp.nstr(mxb,3)," (must NOT be 0)")
