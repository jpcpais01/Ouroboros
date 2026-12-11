import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import craftsman_T013_lib as L3, craftsman_T012_lib as L2
m = np.ones(3)
x0 = L2.suvakov_ic(0.34711688811892693824, 0.53272494538803022926); T = 6.3259139829262116776
for h in (0.02, 0.01, 0.005):
    xe, M, V, quad, info = L3.flowvar(x0, m, T, h)
    a, b = L3.indices(M); ea, eb, ev = L3.indices_eig(M)
    print(f"h={h}: closure {np.linalg.norm(xe-x0):.2e}  a={a.real:.12f} b={b.real:.12f} (imag {a.imag:.1e})  eig: {ea.real:.9f} {eb.real:.9f}  c_vert-2={L3.vindex(V)-2:.2e} steps={info[2]:.0f}")
    print("    nu1 =", np.arccos(a.real/2)/(2*np.pi), " nu2 =", np.arccos(b.real/2)/(2*np.pi), "  (Kapela-Simo: 0.00842272, 0.29809253)")
    E = L3.energy(x0, m); s = (quad[:3]+quad[3:])/T/(2*abs(E)); print("    shares", s, "sum", s.sum(), " <K>/|E| =", quad[:3].sum()/T/abs(E), " <U>/|E| =", quad[3:].sum()/2/T/abs(E))
# finite-difference check of M with the independent T012 flow
xe, M, V, quad, info = L3.flowvar(x0, m, T, 0.01)
d = 1e-6; Mfd = np.zeros((12, 12))
for k in range(12):
    e = np.zeros(12); e[k] = d
    Mfd[:, k] = (L2.flow(x0+e, m, T, 0.01)-L2.flow(x0-e, m, T, 0.01))/(2*d)
print("max |M - M_fd| =", np.abs(M-Mfd).max(), " max|M| =", np.abs(M).max())
# symplecticity: with p = m v, M^T Om M = Om
Om = np.block([[np.zeros((6, 6)), np.eye(6)], [-np.eye(6), np.zeros((6, 6))]])
print("symplectic defect", np.abs(M.T@Om@M-Om).max())
# unequal masses, a non-periodic arc: FD check
m2 = np.array([1.0, 0.8, 0.5]); x1 = np.array([-1, 0.1, 1, 0, 0.2, 0.7, 0.2, 0.3, -0.1, -0.4, 0, 0.1]); 
xe, M, V, quad, info = L3.flowvar(x1, m2, 3.0, 0.005)
for k in range(12):
    e = np.zeros(12); e[k] = d
    Mfd[:, k] = (L2.flow(x1+e, m2, 3.0, 0.005)-L2.flow(x1-e, m2, 3.0, 0.005))/(2*d)
print("unequal masses arc: max |M - M_fd| =", np.abs(M-Mfd).max(), " max|M| =", np.abs(M).max(), " |xe - flow| =", np.abs(xe-L2.flow(x1, m2, 3.0, 0.005)).max())
S = np.diag(np.concatenate([np.ones(6), np.repeat(m2, 2)])); Mp = S@M@np.linalg.inv(S)
print("symplectic defect (momenta)", np.abs(Mp.T@Om@Mp-Om).max())
# vertical FD check: integrate the 3D problem? (cheap test: tilt solution zeta = x_i must map to x_i(T))
z0 = np.concatenate([x1[0:6:2], x1[6::2]]); zT = V@z0; print("tilt check:", np.abs(zT-np.concatenate([xe[0:6:2], xe[6::2]])).max())
