"""CRAFTSMAN T002: mass part of the first law, d ln T*/d ln m3 = s_3 = <K_3+U_3>/(2|E|),
tested on three branches of 'eights' through the Euler-reversor slice (m1=m2=1, L=0, phi=0):
 (M) Moore's eight near m3=1 (tiny steps: Galan et al. report stability only for |m3-1| ~ 1e-5),
 (S) Simo's eight (non-choreographic, T*=9.2376827508) near m3=1,
 (B) the branch found at m3=0.9995.
Careful continuation with secant predictor."""
import numpy as np, sys
sys.path.insert(0, '.')
from scipy.optimize import least_squares
import importlib.util
spec = importlib.util.spec_from_file_location('fl', 'council/sessions/20261211-three-body-ii/work/craftsman_T002_firstlaw_lib.py')
fl = importlib.util.module_from_spec(spec); spec.loader.exec_module(fl)

def solve(mu, guess):
    m = np.array([1.0, 1.0, mu])
    def res(u):
        y0 = fl.y0_mass(u[0], u[1], mu); yT = fl.flow(y0, u[2], m)
        return yT[:12] - y0
    sol = least_squares(res, guess, xtol=1e-15, ftol=1e-15, gtol=1e-15, method='lm')
    y0 = fl.y0_mass(sol.x[0], sol.x[1], mu); yT = fl.flow(y0, sol.x[2], m)
    E, L = fl.energy_L(y0, m)
    sh = (yT[12:15] + yT[15:18]) / sol.x[2] / (2 * abs(E))
    return sol.x, sol.x[2] * abs(E) ** 1.5, sh, np.linalg.norm(yT[:12] - y0)

def branch(name, mu0, g0, h, n=2):
    print(f"-- branch {name}: centre m3={mu0}, step {h}")
    out = {}
    for sgn in (+1, -1):
        g_prev, g = None, np.array(g0, float)
        for k in range(0, n + 1):
            mu = mu0 + sgn * k * h
            guess = g if g_prev is None else 2 * g - g_prev
            gn, Ts, sh, clo = solve(mu, guess)
            g_prev, g = g, gn
            out[sgn * k] = (mu, Ts, sh, clo, gn)
    for k in sorted(out):
        mu, Ts, sh, clo, gn = out[k]
        print(f"  m3={mu:.7f}  T*={Ts:.13f}  s=({sh[0]:.9f},{sh[1]:.9f},{sh[2]:.9f}) sum={sh.sum():.10f}  closure={clo:.1e}  (p,q,T)=({gn[0]:.8f},{gn[1]:.8f},{gn[2]:.8f})")
    for k in range(-n + 1, n):
        fd = (np.log(out[k+1][1]) - np.log(out[k-1][1])) / (np.log(out[k+1][0]) - np.log(out[k-1][0]))
        print(f"  m3={out[k][0]:.7f}: finite-diff dlnT*/dlnm3 = {fd:.8f}   s_3 = {out[k][2][2]:.8f}   diff = {fd - out[k][2][2]:+.1e}")
    return out

gM = fl.g0
oM = branch('M (Moore eight)', 1.0, gM, 1e-6, n=3)
gS = [None]
# Simo's eight at m3=1 and branch B at 0.9995: recover from the first script's path
g = fl.g0.copy()
g, *_ = solve(1.0, g); gB, TsB, shB, cloB = solve(0.9995, solve(1.0005, g)[0])
print("B start:", gB, TsB, cloB)
oB = branch('B (found at 0.9995)', 0.9995, gB, 2e-5, n=3)
gS, TsS, shS, cloS = solve(1.0, gB)
print("S start:", gS, TsS, cloS)
oS = branch('S (Simo eight)', 1.0, gS, 1e-6, n=3)
