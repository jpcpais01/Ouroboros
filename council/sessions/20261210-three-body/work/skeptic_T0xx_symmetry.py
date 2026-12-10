"""SKEPTIC opening idea: (1) orbits from the Suvakov slice are R-symmetric => syzygy word 3 u 3 sigma(rev u);
(2) virial identity T|E|^{3/2} = (1/2) * JM-length at E=-1 = A/(3)... ; (3) L=0 holonomy = 1/2 solid angle (Hopf) check.
Initial conditions: Suvakov-Dmitrasinovic 2013 (6 digits): x1=(-1,0),x2=(1,0),x3=0, v1=v2=(p1,p2), v3=-2(p1,p2), G=m=1."""
import numpy as np
from scipy.integrate import solve_ivp

ORBITS = {  # name: (p1, p2, T)
 'figure-eight': (0.347111, 0.532728, 6.324449),
 'butterfly I':  (0.306893, 0.125507, 6.235641),
 'moth I':       (0.464445, 0.396060, 14.893911),
 'yin-yang Ia':  (0.513938, 0.304736, 17.328370),
 'yin-yang Ib':  (0.282699, 0.327209, 10.962563),
 'goggles':      (0.083300, 0.127889, 10.466818),
 'dragonfly':    (0.080584, 0.588836, 21.270975),
 'bumblebee':    (0.184279, 0.587188, 63.534541),
 'yarn':         (0.559064, 0.349192, 55.789829),
}

def rhs(t, y):
    q = y[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]; a[i] += d / np.linalg.norm(d)**3
    return np.concatenate([y[6:], a.ravel()])

def area(y):
    q = y[:6].reshape(3, 2); u = q[1]-q[0]; v = q[2]-q[0]
    return u[0]*v[1]-u[1]*v[0]

def middle(y):
    q = y[:6].reshape(3, 2); c = q.mean(0); d = q - c
    k = np.argmax(np.abs(d).sum(0)); s = d[:, 0] if abs(d[:,0]).max() >= abs(d[:,1]).max() else d[:, 1]
    return int(np.argsort(s)[1]) + 1

def syzygies(p1, p2, T):
    y0 = np.array([-1, 0, 1, 0, 0, 0, p1, p2, p1, p2, -2*p1, -2*p2], float)
    ev = lambda t, y: area(y); ev.direction = 0
    sol = solve_ivp(rhs, (0, T), y0, method='DOP853', rtol=1e-13, atol=1e-13, events=ev, dense_output=True)
    word = [middle(y) for t, y in zip(sol.t_events[0], sol.y_events[0]) if t > 1e-9]
    ret = np.linalg.norm(sol.y[:, -1] - y0)
    # half-period point
    yh = sol.sol(T/2); q = yh[:6].reshape(3, 2); v = yh[6:].reshape(3, 2)
    fixR = np.linalg.norm(q[0]+q[1]) + np.linalg.norm(q[2]) + np.linalg.norm(v[0]-v[1])
    return word, ret, fixR, sol

def reduce_cyclic(w):
    w = list(w); changed = True
    while changed and len(w) > 1:
        changed = False
        for i in range(len(w)):
            if w[i] == w[(i+1) % len(w)]:
                j = (i+1) % len(w); w = [x for k, x in enumerate(w) if k not in (i, j)]; changed = True; break
    return w

sig = {1: 2, 2: 1, 3: 3}
def is_R_symmetric(w):
    """cyclic word w (starting at the t=0 letter 3 = last element) equals reverse(sigma(w)) up to rotation."""
    n = len(w); r = [sig[x] for x in reversed(w)]
    return any(r[k:]+r[:k] == w for k in range(n))

if __name__ == "__main__":
  print('name          T|E|^1.5   #syz  reduced  return_err  |Fix(R) at T/2|  R-sym  word')
  for name, (p1, p2, T) in ORBITS.items():
      E = 3*(p1*p1+p2*p2) - 2.5
      w, ret, fixR, sol = syzygies(p1, p2, T)
      rw = reduce_cyclic(w)
      print(f'{name:13s} {T*abs(E)**1.5:8.4f} {len(w):5d} {len(rw):6d}   {ret:9.2e}   {fixR:9.2e}   {is_R_symmetric(w)}  {"".join(map(str,w))}')

  # (3) Hopf holonomy check: closed loop zhat(s) in C^2, horizontal holonomy vs 1/2 solid angle of w(s)
  rng = np.random.default_rng(1)
  def solid_angle(P):  # signed solid angle of closed polygon P (unit vectors) seen from origin, via triangle fan from centroid dir
      c = P.mean(0); c /= np.linalg.norm(c); tot = 0
      for i in range(len(P)):
          a, b = P[i], P[(i+1) % len(P)]
          num = np.dot(c, np.cross(a, b)); den = 1 + np.dot(c, a) + np.dot(a, b) + np.dot(b, c)
          tot += 2*np.arctan2(num, den)
      return tot
  print('\nHopf holonomy check (L=0 rotation of a closed shape loop) vs +-1/2 solid angle, mod 2pi:')
  for trial in range(5):
      N = 20000; s = np.linspace(0, 2*np.pi, N, endpoint=False)
      z = np.zeros((N, 2), complex)
      for k in range(2):
          z[:, k] = (rng.normal()+1j*rng.normal())*1.5
          for m in range(1, 4):
              z[:, k] += (rng.normal()+1j*rng.normal())*np.exp(1j*m*s)/m + (rng.normal()+1j*rng.normal())*np.exp(-1j*m*s)/m
      dz = (np.roll(z, -1, 0) - np.roll(z, 1, 0))/2
      hol = -np.sum(np.imag(np.sum(np.conj(z)*dz, 1))/np.sum(abs(z)**2, 1))
      w = np.stack([abs(z[:, 0])**2-abs(z[:, 1])**2, 2*np.real(np.conj(z[:, 0])*z[:, 1]), 2*np.imag(np.conj(z[:, 0])*z[:, 1])], 1)
      w /= np.linalg.norm(w, axis=1)[:, None]
      Om = solid_angle(w)
      f = lambda x: (x + np.pi) % (2*np.pi) - np.pi
      print(f'  holonomy {f(hol):+.6f}   +Om/2 {f(Om/2):+.6f}   -Om/2 {f(-Om/2):+.6f}')
