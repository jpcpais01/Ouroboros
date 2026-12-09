"""CRAFTSMAN T010: phi(m) = mu^_m(1) (frequency 1 = the renewal tail) in ball arithmetic, m <= MM; decay rate."""
import sys, math, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T010_certify import mu_ball
MM = int(sys.argv[1]); out = {}
for m in range(1, MM+1):
    z = mu_ball(m, 0); out[m] = [float(z.real.mid()), float(z.imag.mid()), float(abs(z).rad())]
    if m % 25 == 0:
        print(m, abs(complex(*out[m][:2])), out[m][2], flush=True)
json.dump(out, open(__file__.replace('.py', f'_{MM}.json'), 'w'))
