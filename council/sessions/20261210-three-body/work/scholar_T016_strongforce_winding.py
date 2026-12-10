# Scholar T016: per-winding action in the strong-force (1/r^2, E=0, L=0, equal unit masses) a^n b^n sequence,
# data transcribed from Dmitrasinovic-Petrovic-Suvakov, J. Phys. A 50 (2017) 435102, arXiv:1710.03687, Table 4.
# Prediction (Scholar, from Montgomery ETDS 2005 eq. 3.17-3.18): pants ends are asymptotic cylinders of radius
# K = sqrt(mu*m_i*m_j) = 1/sqrt2 in Montgomery's JM normalisation ds_J^2 = U ds^2. The action is
# S = int sqrt(2U) ds = sqrt2 * (Montgomery length), so one full winding deep in an end costs 2*pi*K*sqrt2 = 2*pi
# (= 2*pi*l_crit, l_crit = 1 the critical angular momentum of a 1/r^2 binary at E=0).
# a^n b^n adds one winding around each of two ends per unit n -> Delta S_n -> 4*pi, approached from above.
import math
S = [1.09861, 14.4191, 27.4681, 40.231, 52.9039, 65.5371, 78.1493, 90.7493, 103.341, 115.928, 128.51]
dS = [S[i]-S[i-1] for i in range(1, len(S))]
for n, d in enumerate(dS, 1):
    print(f"n={n:2d}  dS={d:8.4f}  dS-4pi={d-4*math.pi:+.4f}  rel={100*(d/(4*math.pi)-1):+.3f}%")
print("4*pi =", 4*math.pi)
# least squares of S_n = c0 + 4pi n + c1 * n^(-1)?  keep simple: tail slope n=6..10
import numpy as np
n = np.arange(6, 11); s = np.array(S[6:11])
print("tail slope n=6..10:", np.polyfit(n, s, 1)[0])
