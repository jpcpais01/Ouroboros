"""CRAFTSMAN T012 helper: ctypes wrapper for craftsman_T012_logh.so + small utilities."""
import ctypes, os, numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
_so = os.path.join(_here, 'craftsman_T012_logh.so')
if not os.path.exists(_so):
    os.system(f"gcc -O3 -shared -fPIC -o {_so} {os.path.join(_here,'craftsman_T012_logh.c')} -lm")
lib = ctypes.CDLL(_so)
dp = ctypes.POINTER(ctypes.c_double)
lib.first_zero.restype = ctypes.c_double
lib.first_zero.argtypes = [dp, dp, ctypes.c_double, ctypes.c_double, ctypes.c_double, dp, dp]
lib.scan.restype = ctypes.c_long
lib.scan.argtypes = [dp, dp, ctypes.c_double, ctypes.c_double, dp, ctypes.c_long, dp, dp]
lib.flow.argtypes = [dp, dp, ctypes.c_double, ctypes.c_double, dp]
lib.gap_batch.argtypes = [dp, ctypes.c_long, dp, ctypes.c_double, ctypes.c_double, ctypes.c_double, dp, dp]
lib.brake_batch.argtypes = [dp, ctypes.c_long, dp, ctypes.c_double, ctypes.c_double, ctypes.c_double, dp, dp]
def _p(a): return a.ctypes.data_as(dp)
def energy(x, m):
    q = x[:6].reshape(3, 2); v = x[6:].reshape(3, 2)
    K = 0.5*np.sum(m[:, None]*v*v)
    U = sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1, 3))
    return K-U, K, U
def angmom(x, m):
    q = x[:6].reshape(3, 2); v = x[6:].reshape(3, 2)
    return float(np.sum(m*(q[:, 0]*v[:, 1]-q[:, 1]*v[:, 0])))
def first_zero(x, m, h=0.01, tmax=50., rcrit=0.):
    x = np.ascontiguousarray(x, float); m = np.ascontiguousarray(m, float)
    rm = ctypes.c_double(0); xz = np.zeros(12)
    t = lib.first_zero(_p(x), _p(m), h, tmax, rcrit, ctypes.byref(rm), _p(xz))
    return t, rm.value, xz
def scan(x, m, T, h=0.01, nmax=200000):
    x = np.ascontiguousarray(x, float); m = np.ascontiguousarray(m, float)
    tz = np.zeros(nmax); xe = np.zeros(12); rm = ctypes.c_double(0)
    n = lib.scan(_p(x), _p(m), h, T, _p(tz), nmax, _p(xe), ctypes.byref(rm))
    return tz[:min(n, nmax)].copy(), xe, rm.value
def flow(x, m, T, h=0.01):
    x = np.ascontiguousarray(x, float); m = np.ascontiguousarray(m, float); xe = np.zeros(12)
    lib.flow(_p(x), _p(m), h, T, _p(xe)); return xe
def gap_batch(X, m, h=0.01, tmax=12., rcrit=0.):
    X = np.ascontiguousarray(X, float); m = np.ascontiguousarray(m, float); n = len(X)
    out = np.zeros(n); rm = np.zeros(n)
    lib.gap_batch(_p(X), n, _p(m), h, tmax, rcrit, _p(out), _p(rm)); return out, rm
def brake_batch(X, m, h=0.01, tmax=12., rcrit=0.):
    X = np.ascontiguousarray(X, float); m = np.ascontiguousarray(m, float); n = len(X)
    out = np.zeros(n); rm = np.zeros(n)
    lib.brake_batch(_p(X), n, _p(m), h, tmax, rcrit, _p(out), _p(rm)); return out, rm
def suvakov_ic(vx, vy):
    """collinear start (-1,0),(1,0),(0,0), velocities (vx,vy),(vx,vy),(-2vx,-2vy) (equal unit masses)."""
    return np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy], float)
def liao_unequal_ic(v1, v2, m3):
    return np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1/m3, -2*v2/m3], float)
