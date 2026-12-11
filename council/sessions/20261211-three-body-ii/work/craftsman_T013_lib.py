"""CRAFTSMAN T013 library: flow + tangent map (craftsman_T013_var.so), reduced stability indices, Newton / pseudo-arclength
continuation of relative periodic orbits  Phi_T(x) = R_theta x  of the planar three-body problem.

State x = (x1,y1,x2,y2,x3,y3, vx1,vy1,...,vy3).  M = dPhi_T(x)/dx (12x12).  A = R_{-theta} M.
Spectrum of A for a relative periodic orbit (planar problem):
   e^{+-i theta} twice (centre of mass position and velocity), 1 four times (rotation, L; time, E), and two reciprocal
   pairs lambda, 1/lambda: the reduced (isoenergetic, fixed-L) multipliers.  Stability indices a = l1+1/l1, b = l2+1/l2:
       a + b     = tr A   - 4 - 4 cos(theta)
       a^2 + b^2 = tr A^2 - 4 cos(2 theta)
   linearly (spectrally) stable in the plane  <=>  a, b real and |a|,|b| <= 2.   det(1-P_red) = (2-a)(2-b).
Vertical (out-of-plane) 6x6 monodromy V: 1 twice (centre of mass), e^{+-i theta} (tilts of the plane), and one free pair:
       c = tr V - 2 - 2 cos(theta);   vertically stable <=> |c| <= 2.   (At theta = 0, L = 0: c = 2 exactly, HERETIC Law 2.)
"""
import ctypes, os, numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
_so = os.path.join(_here, 'craftsman_T013_var.so')
if not os.path.exists(_so):
    os.system(f"gcc -O3 -shared -fPIC -o {_so} {os.path.join(_here,'craftsman_T013_var.c')} -lm")
_lib = ctypes.CDLL(_so)
_dp = ctypes.POINTER(ctypes.c_double)
_lib.flowvar.argtypes = [_dp, _dp, ctypes.c_double, ctypes.c_double, _dp, _dp, _dp, _dp, _dp]
def _p(a): return a.ctypes.data_as(_dp)

def flowvar(x, m, T, h=0.01):
    x = np.ascontiguousarray(x, float); m = np.ascontiguousarray(m, float)
    xe = np.zeros(12); M = np.zeros(144); V = np.zeros(36); quad = np.zeros(6); info = np.zeros(3)
    _lib.flowvar(_p(x), _p(m), h, T, _p(xe), _p(M), _p(V), _p(quad), _p(info))
    if info[2] < 0: raise RuntimeError('flowvar: step limit (collision or runaway)')
    return xe, M.reshape(12, 12), V.reshape(6, 6), quad, info

J2 = np.array([[0., -1.], [1., 0.]])
def rot2(th):
    c, s = np.cos(th), np.sin(th); return np.array([[c, -s], [s, c]])
def Rbig(th): return np.kron(np.eye(6), rot2(th))
JB = np.kron(np.eye(6), J2)          # generator of rotations on the 12-vector

def field(x, m):
    q = x[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; a[i] += m[j]*d/np.dot(d, d)**1.5
    return np.concatenate([x[6:], a.ravel()])
def energy(x, m):
    q = x[:6].reshape(3, 2); v = x[6:].reshape(3, 2)
    K = 0.5*np.sum(m[:, None]*v*v)
    U = sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1, 3))
    return K-U
def gradE(x, m):
    f = field(x, m); mm = np.repeat(m, 2)
    return np.concatenate([-mm*f[6:], mm*x[6:]])
def angmom(x, m):
    q = x[:6].reshape(3, 2); v = x[6:].reshape(3, 2)
    return float(np.sum(m*(q[:, 0]*v[:, 1]-q[:, 1]*v[:, 0])))

def indices(M, theta=0.0):
    """reduced planar stability indices (a, b) (complex if a complex quadruplet), from traces."""
    A = Rbig(-theta) @ M
    s1 = np.trace(A) - 4 - 4*np.cos(theta)
    s2 = np.trace(A @ A) - 4*np.cos(2*theta)
    p = 0.5*(s1*s1 - s2)
    disc = s1*s1 - 4*p
    r = np.sqrt(complex(disc))
    return 0.5*(s1 + r), 0.5*(s1 - r)
def indices_eig(M, theta=0.0):
    """same from the eigenvalues: remove the 4 closest to e^{+-i theta} (2 each) and the 4 closest to 1."""
    ev = list(np.linalg.eigvals(Rbig(-theta) @ M))
    for tgt in [np.exp(1j*theta)]*2 + [np.exp(-1j*theta)]*2 + [1.0]*4:
        k = int(np.argmin([abs(e-tgt) for e in ev])); ev.pop(k)
    ev = np.array(ev)
    # pair them: lambda + 1/lambda
    idx = [ev[i] + 1/ev[i] for i in range(4)]
    idx.sort(key=lambda z: (z.real, z.imag))
    return idx[0], idx[-1], ev
def vindex(V, theta=0.0):
    return np.trace(V) - 2 - 2*np.cos(theta)
def classify(a, b, tol=1e-7):
    """E elliptic, H hyperbolic (a>2), I inverse hyperbolic (a<-2), CU complex unstable."""
    if abs(a.imag) > tol*max(1, abs(a)): return 'CU'
    def one(u):
        u = u.real
        return 'E' if abs(u) <= 2 else ('H' if u > 2 else 'I')
    return ''.join(sorted(one(a)+one(b)))

def residual(x, T, theta, m, h=0.01, E0=None, xref=None):
    """Newton system for a relative periodic orbit at fixed (theta, masses, energy)."""
    xe, M, V, quad, info = flowvar(x, m, T, h)
    R = Rbig(-theta)
    F = R @ xe - x
    mm = np.repeat(m, 2)
    rows = [F]; Jx = [R @ M - np.eye(12)]; JT = [R @ field(xe, m)]; Jth = [-JB @ (R @ xe)]
    # gauge: centre of mass, momentum
    for c in range(2):
        g = np.zeros(12); g[c:6:2] = m; rows.append([g @ x]); Jx.append(g[None]); JT.append([0.]); Jth.append([0.])
        g = np.zeros(12); g[6+c::2] = m; rows.append([g @ x]); Jx.append(g[None]); JT.append([0.]); Jth.append([0.])
    if E0 is not None:
        rows.append([energy(x, m) - E0]); Jx.append(gradE(x, m)[None]); JT.append([0.]); Jth.append([0.])
    if xref is not None:   # phase conditions: no drift along rotation or time relative to xref
        for g in (JB @ xref, field(xref, m)):
            g = g/np.linalg.norm(g)
            rows.append([g @ (x - xref)]); Jx.append(g[None]); JT.append([0.]); Jth.append([0.])
    return (np.concatenate([np.atleast_1d(r) for r in rows]), np.vstack(Jx), np.concatenate([np.atleast_1d(r) for r in JT]),
            np.concatenate([np.atleast_1d(r) for r in Jth]), (xe, M, V, quad, info))

def newton(x, T, theta, m, h=0.01, E0=None, tol=1e-12, itmax=30, verbose=False):
    xref = x.copy()
    for it in range(itmax):
        F, Jx, JT, Jth, aux = residual(x, T, theta, m, h, E0, xref)
        nF = np.linalg.norm(F[:12])
        if verbose: print(it, nF, np.linalg.norm(F))
        if np.linalg.norm(F) < tol: break
        Jac = np.hstack([Jx, JT[:, None]])
        d = np.linalg.lstsq(Jac, -F, rcond=1e-12)[0]
        x = x + d[:12]; T = T + d[12]
    F, Jx, JT, Jth, aux = residual(x, T, theta, m, h, E0, xref)
    return x, T, np.linalg.norm(F[:12]), aux

def summary(x, T, theta, m, aux):
    xe, M, V, quad, info = aux
    E = energy(x, m); L = angmom(x, m)
    a, b = indices(M, theta); c = vindex(V, theta)
    s = (quad[:3]+quad[3:])/T/(2*abs(E))
    return dict(T=T, E=E, L=L, Ts=T*abs(E)**1.5, Ls=L*abs(E)**0.5, a=a, b=b, c=c, shares=s, rmin=info[0])
