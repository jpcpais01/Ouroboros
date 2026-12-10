"""INTUITIONIST opening round: integrate Suvakov-Dmitrasinovic 2013 orbits (ICs from memory of the
PRL table; periodicity is checked by return error), extract reduced syzygy sequence and F2 word,
and compute the scale-invariant period T* = T|E|^{3/2}, the JM length at E=-1 (= 2 T*), and T*/letters.
Equal masses m=1, G=1. IC: q1=(-1,0), q2=(1,0), q3=(0,0); v1=v2=(p1,p2), v3=-2(p1,p2)."""
import numpy as np
from scipy.integrate import solve_ivp

ORBITS = {
 "Figure-8":     (0.347111, 0.532728, 6.324449),
 "Butterfly I":  (0.306892758965492, 0.125506782829762, 6.23564136316479),
 "Butterfly II": (0.392955223941802, 0.0975792352080344, 7.00390738764014),
 "Bumblebee":    (0.184278506469727, 0.587188195800781, 63.5345412733264),
 "Moth I":       (0.464445237398184, 0.39606023658769, 14.8939113169584),
 "Moth II":      (0.439165939331987, 0.452967645644678, 28.6702783225658),
 "Butterfly III":(0.405915588857606, 0.230163127422333, 13.8657626785699),
 "Moth III":     (0.383443534851074, 0.377363693237305, 25.8406180475758),
 "Goggles":      (0.0833000564575194, 0.127889282226563, 10.4668176954385),
 "Butterfly IV": (0.350112121391296, 0.0793394773483276, 79.4758748952101),
 "Dragonfly":    (0.080584285736084, 0.588836087036133, 21.2709751966648),
 "Yarn":         (0.559064247131347, 0.349191558837891, 55.5017624421301),
 "Yin-yang Ia":  (0.513938054919243, 0.304736003875733, 17.328369755004),
 "Yin-yang Ib":  (0.282698682308198, 0.327208786129952, 10.9625630756217),
 "Yin-yang IIa": (0.416822143554688, 0.330333312988282, 55.7898296152587),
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
    q = y[:6].reshape(3, 2)
    c = q.mean(0); d = q[np.argmax([np.linalg.norm(x-c) for x in q])] - c
    s = q @ d
    return int(np.argsort(s)[1]) + 1   # body (1,2,3) between the other two

def reduce_cyclic_pairs(seq):
    # cancel adjacent equal letters (stutters), cyclically, repeatedly
    s = list(seq)
    changed = True
    while changed and len(s) > 1:
        changed = False
        for i in range(len(s)):
            if s[i] == s[(i+1) % len(s)]:
                j = (i+1) % len(s)
                for k in sorted({i, j}, reverse=True): s.pop(k)
                changed = True; break
    return s

G = {(1,2):"a",(2,1):"A",(2,3):"b",(3,2):"B",(1,3):"ab",(3,1):"BA"}
def free_reduce_cyclic(w):
    inv = lambda c: c.swapcase()
    st = []
    for c in w:
        if st and st[-1] == inv(c): st.pop()
        else: st.append(c)
    while len(st) > 1 and st[0] == inv(st[-1]): st = st[1:-1]
    return "".join(st)

def analyse(name, p1, p2, T):
    y0 = np.array([-1,0, 1,0, 0,0, p1,p2, p1,p2, -2*p1,-2*p2], float)
    K = 0.5*(2*(p1*p1+p2*p2) + 4*(p1*p1+p2*p2)); U = 0.5 + 1 + 1; E = K - U
    ev = lambda t, y: area(y); ev.direction = 0
    sol = solve_ivp(rhs, (0, T), y0, method="DOP853", rtol=1e-12, atol=1e-12, events=ev, dense_output=False)
    ret = np.linalg.norm(sol.y[:, -1] - y0)
    events = [(t, middle(y), np.sign(rhs(t, y)[0]*0 + 1)) for t, y in zip(sol.t_events[0], sol.y_events[0])]
    # hemisphere direction from area derivative sign: use area just after event
    seq = [m for (_, m, _) in events if True]
    # drop event at t~0 and t~T (start is collinear) -> keep one copy
    ts = sol.t_events[0]
    keep = [k for k in range(len(ts)) if ts[k] > 1e-9 and ts[k] < T - 1e-6]
    seq = [middle(sol.y_events[0][k]) for k in keep] + [middle(y0)]  # initial syzygy (body 3 in middle) at end
    red = reduce_cyclic_pairs(seq)
    # determine hemisphere after the initial syzygy (t=0): sign of d(area)/dt at t=0
    q = y0[:6].reshape(3,2); v = y0[6:].reshape(3,2)
    dA = (v[1]-v[0])[0]*(q[2]-q[0])[1] + (q[1]-q[0])[0]*(v[2]-v[0])[1] - (v[1]-v[0])[1]*(q[2]-q[0])[0] - (q[1]-q[0])[1]*(v[2]-v[0])[0]
    word = ""
    if len(red) >= 2:
        # pair crossings starting from one that enters the south (so the pair returns north)
        # parity: crossings alternate N->S, S->N; choose start index 0 of reduced list (orientation conventions aside)
        word = "".join(G[(red[2*i], red[2*i+1])] for i in range(len(red)//2))
        word = free_reduce_cyclic(word)
    Ts = T*abs(E)**1.5
    return dict(name=name, E=E, T=T, Tstar=Ts, ret=ret, nsyz=len(seq), nred=len(red), word=word, L=len(word))

if __name__ == "__main__":
    print(f"{'orbit':14s} {'E':>9s} {'T*':>9s} {'return':>8s} {'#syz':>5s} {'#red':>5s} {'|w|':>4s} {'T*/|w|':>7s} {'T*/red':>7s}  word")
    for nm, (p1, p2, T) in ORBITS.items():
        r = analyse(nm, p1, p2, T)
        L = max(r['L'], 1)
        print(f"{nm:14s} {r['E']:9.5f} {r['Tstar']:9.4f} {r['ret']:8.1e} {r['nsyz']:5d} {r['nred']:5d} {r['L']:4d} {r['Tstar']/L:7.3f} {r['Tstar']/max(r['nred'],1):7.3f}  {r['word']}")
