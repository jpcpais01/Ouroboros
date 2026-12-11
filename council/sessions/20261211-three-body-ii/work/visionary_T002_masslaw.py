"""VISIONARY T002: numerical test of the mass form of the first law (Hellmann-Feynman for periodic orbits):
   d ln T* / d ln m_k = ( <K_k> + <U_k> ) / (2|E|)      at fixed rotation angle theta,
K_k = kinetic energy of body k, U_k = potential energy of the two pairs containing k.
Family: eight-type orbits at masses (1,1,m3), periodic (theta=0), period T fixed (scaling gauge).
At m3=1 (choreography symmetry + homogeneity) every share is exactly 5/6.
Finding: the eight is nearly degenerate (Floquet angle 0.053), so Newton leaves the linear regime at once:
 m3<1 : a branch symmetric under 1<->2 with  share_3 - 5/6 ~ -sqrt(1-m3);
 m3>1 : a branch that BREAKS 1<->2 with  share_1 - share_2 ~ sqrt(m3-1).
The first law is tested on the smooth part of the symmetric branch (Simpson + central differences)."""
import numpy as np
from scipy.integrate import solve_ivp
def make(m):
    def rhs(t, z):
        q = z[:6].reshape(3,2); v = z[6:12].reshape(3,2)
        a = np.zeros((3,2)); Uk=np.zeros(3)
        for i in range(3):
            for j in range(3):
                if i!=j:
                    d = q[j]-q[i]; r=np.sqrt(np.dot(d,d)); a[i] += m[j]*d/r**3; Uk[i]+=m[i]*m[j]/r
        Kk = 0.5*m*np.sum(v*v,axis=1)
        return np.concatenate([v.ravel(), a.ravel(), Kk, Uk])   # last 6: running integrals of K_k, U_k
    return rhs
def full(y,m):
    q1,q2,v1,v2 = y[0:2],y[2:4],y[4:6],y[6:8]
    return np.concatenate([q1,q2,-(m[0]*q1+m[1]*q2)/m[2],v1,v2,-(m[0]*v1+m[1]*v2)/m[2],np.zeros(6)])
def flow(y,T,m):
    return solve_ivp(make(m),(0,T),full(y,m),method='DOP853',rtol=1e-13,atol=1e-13).y[:,-1]
def F(y,T,m):
    zT = flow(y,T,m); return np.concatenate([zT[0:4],zT[6:10]])-y
def newton(y,T,m,it=25):
    for _ in range(it):
        f = F(y,T,m)
        if np.linalg.norm(f)<3e-12: break
        J = np.zeros((8,8)); h=1e-7
        for k in range(8):
            e = np.zeros(8); e[k]=h; J[:,k] = (F(y+e,T,m)-F(y-e,T,m))/(2*h)
        U_,S_,Vt_=np.linalg.svd(J); y = y+Vt_[:6].T@((U_[:,:6].T@(-f))/S_[:6])   # rank-6 pseudo-inverse: time shift and rotation are the kernel
    return y, np.linalg.norm(F(y,T,m))
def obs(y,T,m):
    z=full(y,m); q=z[:6].reshape(3,2); v=z[6:12].reshape(3,2)
    K=0.5*np.sum(m*np.sum(v*v,axis=1)); U=sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1,3))
    E=K-U; L=np.sum(m*(q[:,0]*v[:,1]-q[:,1]*v[:,0]))
    zT=flow(y,T,m); Kk=zT[12:15]/T; Uk=zT[15:18]/T
    return E,L,T*abs(E)**1.5,(Kk+Uk)/(2*abs(E)), Kk.sum()/abs(E), Uk.sum()/2/abs(E)/2
x1 = np.array([-0.97000436, 0.24308753]); v3 = np.array([0.93240737, 0.86473146])
y0 = np.concatenate([x1,-x1,-v3/2,-v3/2]); T = 6.32591398
out={}
def run(seq,y):
    for m3 in seq:
        m=np.array([1,1,m3]); y,res=newton(y,T,m); out[m3]=(obs(y,T,m),res)
        (E,L,Ts,sh,vk,vu)=out[m3][0]
        print("m3=%.4f E=%.10f L=%+.1e T*=%.10f shares=(%.7f,%.7f,%.7f) sum=%.7f <K>/|E|=%.8f <U>/2|E|=%.8f res=%.1e"%(m3,E,L,Ts,sh[0],sh[1],sh[2],sh.sum(),vk,vu,res),flush=True)
    return y
print("equal masses:"); run([1.0],y0.copy())
print("branch for m3<1:"); yA=run([0.995,0.99,0.985,0.98,0.97,0.96,0.95,0.94],y0.copy())
print("back toward 1:");  yB=newton(y0.copy(),T,np.array([1,1,0.995]))[0]; run([0.998,0.999,0.9995],yB)
print("branch for m3>1:"); yC=run([1.005,1.01,1.015,1.02],y0.copy())
print("back toward 1:");  yD=newton(y0.copy(),T,np.array([1,1,1.005]))[0]; run([1.002,1.001,1.0005],yD)
lT=lambda m3: np.log(out[m3][0][2]); sh3=lambda m3: out[m3][0][3][2]
print("\nFIRST LAW (mass form) on the symmetric branch:")
g=[sh3(m)/m for m in (0.94,0.95,0.96,0.97,0.98)]
simp=0.01/3*(g[0]+4*g[1]+2*g[2]+4*g[3]+g[4])
print("  ln T*(0.98)-ln T*(0.94) = %.10f ;  Simpson int share_3 dln m3 = %.10f"%(lT(0.98)-lT(0.94),simp))
for a,c,b in ((0.95,0.96,0.97),(0.94,0.95,0.96),(0.96,0.97,0.98)):
    print("  m3=%.2f: central diff dlnT*/dln m3 = %.7f ; share_3 = %.7f"%(c,(lT(b)-lT(a))/(np.log(b)-np.log(a)),sh3(c)))
print("\nSQUARE-ROOT LAWS at m3=1 (normal form a z + 3 b conj(z)^2 + c eps = 0):")
for m3 in sorted(out):
    sh=out[m3][0][3]
    if m3!=1.0: print("  m3=%.4f  (share_3-5/6)^2/|eps| = %.5f   (share_1-share_2)^2/|eps| = %.5f"%(m3,(sh[2]-5/6)**2/abs(m3-1),(sh[0]-sh[1])**2/abs(m3-1)))
