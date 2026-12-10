# INTUITIONIST T033: careful continuation of Simo's eight in alpha (small adaptive steps, damped Gauss-Newton,
# reject convergence onto Moore's eight), plus Moore's soft Floquet angle vs alpha.
# usage: python3 intuitionist_T033_alpha2.py simo <+1|-1>   |   python3 intuitionist_T033_alpha2.py floq <alpha>
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import intuitionist_T033_eights as E
def refine(p, al, it=30, cap=1e-3):
    p = np.array(p, float)
    for k in range(it):
        r = E.half_res(p, al); Jc = np.empty((6, 3))
        for c in range(3):
            h = 1e-7*max(1, abs(p[c])); pp = p.copy(); pp[c] += h
            Jc[:, c] = (E.half_res(pp, al) - r)/h
        d = np.linalg.lstsq(Jc, -r, rcond=None)[0]
        p += min(1, cap/max(np.abs(d[:2]).max(), 1e-300))*d
        if np.linalg.norm(d) < 1e-13: break
    return p, np.linalg.norm(E.half_res(p, al)), np.linalg.svd(Jc, compute_uv=False)
M0 = np.array((0.347116888118830, 0.532724945387993, 6.3259139828934))
S0 = np.array((0.339407411991265, 0.536184978150787, 6.2908187650387))
if __name__ == '__main__':
    if sys.argv[1] == 'simo':
        sgn = int(sys.argv[2]); al, h = 1.0, 2e-4
        hs, hm = [(al, S0)], [(al, M0)]
        print(" alpha        | Simo vx, vy, T                       | |d(vx,vy)| Simo-Moore | T*_S/T*_M-1 | smallest s.v.", flush=True)
        while h > 1e-7 and abs(al - 1) < 0.2:
            al2 = al + sgn*h
            def pred(H): return H[-1][1] if len(H) < 2 else H[-1][1] + (H[-1][1] - H[-2][1])*(al2 - H[-1][0])/(H[-1][0] - H[-2][0])
            pm, rm, _ = refine(pred(hm), al2)
            ps, rs, sv = refine(pred(hs), al2)
            d = np.linalg.norm(ps[:2] - pm[:2])
            dprev = np.linalg.norm(hs[-1][1][:2] - hm[-1][1][:2])
            if rs > 1e-9 or rm > 1e-9 or d < 0.2*dprev:
                h /= 2; continue
            hs.append((al2, ps)); hm.append((al2, pm)); al = al2
            rel = E.tstar(*ps, al)/E.tstar(*pm, al) - 1
            print(f"{al:.8f} | {ps[0]:.12f} {ps[1]:.12f} {ps[2]:.10f} | {d:.6e} | {rel:+.4e} | {sv[-1]:.3e}", flush=True)
            h = min(h*1.5, 5e-3)
        print("stopped at alpha", al, "step", h)
    else:
        al = float(sys.argv[2]); p, r, sv = refine(M0, al, cap=0.02)
        Mo = E.monodromy(p, al); ev = np.linalg.eigvals(Mo)
        nontriv = sorted(ev, key=lambda e: abs(e - 1))[-4:]
        print(f"alpha={al:.4f} Moore res {r:.1e}  nontrivial multipliers: " +
              "  ".join(f"{e.real:+.6f}{e.imag:+.6f}i(|{abs(e):.6f}|,arg/pi {np.angle(e)/np.pi:+.5f})" for e in nontriv), flush=True)
