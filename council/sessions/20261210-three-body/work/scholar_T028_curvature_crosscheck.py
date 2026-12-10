# SCHOLAR T028: check that the Intuitionist's closed-form curvature (T021, Cor. 0, zeta coordinate)
# coincides with Montgomery's published closed form (math/0405014, eq. 4.10b: -K U^3 = 3 Sum' 1/(s_i^2 s_j^2) - 2 U^2,
# s_k = squared side lengths at I = Sum s/3 = 1, metric U ds^2_shape), up to the factor 2 of normalization.
import numpy as np
rng=np.random.default_rng(1)
def K_int(z):
    r2=abs(z)**2; b=z.imag; P=(r2+3)**2+4*b*b
    return -2*abs(z*z+3)**2*abs(z*z-1)**2*(5*(r2+3)**2+4*b*b)/((r2+3)*P**3)
def lam(z):
    return (1+4/abs(z-1)**2+4/abs(z+1)**2)/(abs(z)**2+3)
def K_fd(z,h=1e-4):  # K = -Lap(log lam)/(2 lam), by finite differences
    f=lambda w: np.log(lam(w))
    lap=(f(z+h)+f(z-h)+f(z+1j*h)+f(z-1j*h)-4*f(z))/h**2
    return -lap/(2*lam(z))
def K_mont(z):
    s=np.array([1.0, abs(z-1)**2/4, abs(z+1)**2/4]); s*=3/s.sum()   # s_k proportional to 1/(term k of lambda)
    U=(1/s).sum(); S=sum(1/(s[i]**2*s[j]**2) for i in range(3) for j in range(3) if i!=j)
    return -(3*S-2*U**2)/U**3
worst=[0,0]
for _ in range(2000):
    z=complex(*rng.normal(size=2)*2)
    if min(abs(z-1),abs(z+1))<0.05: continue
    a,b,c=K_int(z),K_fd(z),K_mont(z)/2
    worst[0]=max(worst[0],abs(a-b)/abs(a)); worst[1]=max(worst[1],abs(a-c)/abs(a))
print("max rel |K_closed - K_finite-diff| =%.2e   max rel |K_closed - K_Montgomery(4.10b)/2| =%.2e"%tuple(worst))
print("Euler point zeta=0: K_closed=%.6f  Montgomery/2=%.6f  (-10/27=%.6f)"%(K_int(0j),K_mont(0j)/2,-10/27))
print("Lagrange zeta=i*sqrt3: K_closed=%.2e  Montgomery=%.2e"%(K_int(1j*np.sqrt(3)),K_mont(1j*np.sqrt(3))))
