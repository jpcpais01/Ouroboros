"""(word = cyclic syzygy sequence over one period; even length)
Local additivity test: T|E|^{3/2} ~ c_D * #(distinct triples xyz) + c_R * #(returning triples xyx) over the cyclic syzygy word."""
import numpy as np
data = {  # name: (T|E|^1.5, full cyclic syzygy word incl. the t=0 letter 3) from skeptic_T0xx_symmetry.py
 'figure-eight': (9.2356, '312312'), 'butterfly I': (19.9356, '13213231321323'),
 'moth I': (24.2049, '3123132132132312'), 'yin-yang Ia': (29.6013, '31231321323132132312'),
 'yin-yang Ib': (29.6002, '31321323123123132132'), 'goggles': (39.6511, '1321323231231323123131321323'),
 'dragonfly': (36.7691, '312312321321321321312312'),
 'bumblebee': (101.1845, '123123123213213213213213123123123123123123213213213213213123123123'),
 'yarn': (73.0204, '123132132132312312313213213231231231321321323123')}
X, y, names = [], [], []
for n, (t, w) in data.items():
    L = len(w); D = sum(len({w[i], w[(i+1) % L], w[(i+2) % L]}) == 3 for i in range(L)); R = L - D
    X.append([D, R]); y.append(t); names.append(n)
X = np.array(X, float); y = np.array(y)
c, *_ = np.linalg.lstsq(X, y, rcond=None)
c1, *_ = np.linalg.lstsq(X.sum(1)[:, None], y, rcond=None)
print('two-cost fit c_D, c_R =', c, '   one-cost (length) fit c =', c1)
for n, x, t in zip(names, X, y):
    print(f'{n:13s} L={int(x.sum()):3d} D={int(x[0]):3d} R={int(x[1]):3d}  T|E|^1.5={t:8.3f}  len-fit err={t-c1[0]*x.sum():+7.3f}  2-cost err={t-x@c:+7.3f}')
