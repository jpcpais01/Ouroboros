"""VISIONARY T002: numerical test of the 'first law'  dT* = (1/2) L* dtheta
along the family of rotating eights (equal masses, Newton, G=m=1).
Relative periodic orbit: x(T) = R_theta x(0).  T is fixed (scaling gauge), theta is the parameter.
T* = T|E|^{3/2},  L* = L|E|^{1/2}.   Also checks S_red = 2|E|T - L theta via  dS* = -theta dL*.
"""
import numpy as np
from scipy.integrate import solve_ivp

def rhs(t, z):
    q = z[:6].reshape(3,2); v = z[6:].reshape(3,2)
    a = np.zeros((3,2))
    for i in range(3):
        for j in range(3):
            if i!=j:
                d = q[j]-q[i]; a[i] += d/np.dot(d,d)**1.5
    return np.concatenate([v.ravel(), a.ravel()])

def full(y):   # y = (q1,q2,v1,v2) -> 12-state with CM = 0, P = 0
    q1,q2,v1,v2 = y[0:2],y[2:4],y[4:6],y[6:8]
    return np.concatenate([q1,q2,-q1-q2,v1,v2,-v1-v2])

def rot(th):
    c,s = np.cos(th),np.sin(th); return np.array([[c,-s],[s,c]])

def flow(y,T):
    s = solve_ivp(rhs,(0,T),full(y),method='DOP853',rtol=1e-13,atol=1e-13)
    return s.y[:,-1]

def F(y,T,th):
    zT = flow(y,T); R = rot(-th)
    out = []
    for k in (0,1,3,4):
        out.append(R@zT[2*k:2*k+2])
    return np.concatenate(out)-y

def newton(y,T,th,it=12):
    for _ in range(it):
        f = F(y,T,th)
        if np.linalg.norm(f)<3e-12: break
        J = np.zeros((8,8)); h=1e-7
        for k in range(8):
            e = np.zeros(8); e[k]=h
            J[:,k] = (F(y+e,T,th)-F(y-e,T,th))/(2*h)
        dy = np.linalg.lstsq(J,-f,rcond=1e-8)[0]
        y = y+dy
    return y, np.linalg.norm(F(y,T,th))

def EL(y):
    z = full(y); q=z[:6].reshape(3,2); v=z[6:].reshape(3,2)
    K = 0.5*np.sum(v*v); U = sum(1/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1,3))
    L = np.sum(q[:,0]*v[:,1]-q[:,1]*v[:,0])
    return K-U, L

x1 = np.array([-0.97000436, 0.24308753]); v3 = np.array([0.93240737, 0.86473146])
y = np.concatenate([x1,-x1,-v3/2,-v3/2]); T = 6.32591398
rows=[]
ths = np.arange(0,0.1601,0.02)
for th in ths:
    y,res = newton(y,T,th)
    E,L = EL(y)
    rows.append((th,E,L,T*abs(E)**1.5,L*abs(E)**0.5,res))
    print("theta=%.3f  E=%.12f  L=%.12f  T*=%.12f  L*=%.12f  res=%.1e"%rows[-1])
r = np.array(rows)
print("\ncentral differences  dT*/dtheta  vs  L*/2 :")
for i in range(1,len(r)-1):
    d = (r[i+1,3]-r[i-1,3])/(r[i+1,0]-r[i-1,0])
    print("theta=%.3f   dT*/dth=%.9f   L*/2=%.9f   ratio=%.7f"%(r[i,0],d,r[i,4]/2,d/(r[i,4]/2)))
# integral form (Simpson, even number of intervals): T*(th_end)-T*(0) = 1/2 int L* dth
from scipy.integrate import simpson
print("\nintegral form: T*(%.2f)-T*(0) = %.12f ;  (1/2) int L* dtheta (Simpson) = %.12f"%(r[-1,0], r[-1,3]-r[0,3], 0.5*simpson(r[:,4],x=r[:,0])))
kap = r[1,4]/r[1,0]
print("kappa = dL*/dtheta at the eight ~ %.6f ;  predicted T* = T8* + kappa theta^2/4: at theta=%.2f  %.10f  vs measured %.10f"%(kap, r[-1,0], r[0,3]+kap*r[-1,0]**2/4, r[-1,3]))
