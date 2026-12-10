# INTUITIONIST T020: 2-adic Fourier test for the multi-round Terras (MRT) route.
# On Z/2^s, a -> parity word of a (s steps of T) is the Collatz conjugacy Q.
# We test whether functions of the word (odd count m_s, stay-above indicator) have
# small Fourier coefficients at odd frequencies u/2^s ("full depth"), relative to their mass.
import numpy as np, sys
q = int(sys.argv[1]) if len(sys.argv)>1 else 3
d = int(sys.argv[2]) if len(sys.argv)>2 else 1
lq = np.log2(q)
print(f"# map {q}x+{d}: s, max_odd_u |F[omega^m]| (theta=1/3), max_odd_u |F[stay]|/mass, mass")
for s in range(8, 23, 2):
    N = 1 << s
    a = np.arange(N, dtype=object) if q**s*N > 2**62 else np.arange(N, dtype=np.int64)
    v = a.copy(); m = np.zeros(N, dtype=np.int64); stay = np.ones(N, dtype=bool)
    for i in range(1, s+1):
        odd = (v % 2 == 1)
        m += odd.astype(np.int64)
        v = np.where(odd, (q*v + d)//2, v//2)
        stay &= (m*lq >= i)
    w = np.exp(2j*np.pi*m/3.0)
    F1 = np.fft.fft(w)/N
    F2 = np.fft.fft(stay.astype(float))/N
    oddu = np.arange(1, N, 2)
    mass = stay.mean()
    print(s, f"{np.abs(F1[oddu]).max():.3e}", f"{np.abs(F2[oddu]).max()/mass:.3e}", f"{mass:.4f}")
