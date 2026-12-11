"""SKEPTIC T020: two linear-algebra checks behind the audit.

(A) Law K (INTUITIONIST T015).  Model: R^{2n}, n = 4, symplectic form w(u,v) = u^T J0 v.  A symplectic matrix Mh with
    Mh X_a = X_a for two w-orthogonal vectors X_1, X_2 ('X_H, X_J').  S = span X, C = S^w.
      (i)  block form:  in a basis (X_1, X_2, D_1, D_2, w_1..w_4) with w(X_a, D_b) = delta_ab, w's a basis of a complement of S in C,
           Mh - 1 = [[0, b, u], [0, 0, 0], [0, l, P_red - 1]].   N (from TZ/S to C) is [[b, u], [l, P_red - 1]]: it is NOT block
           triangular for an arbitrary complement D.  It becomes triangular for the 'family tangents' Y_a = D_a - W (P_red-1)^{-1} l_a,
           which exist iff P_red - 1 is invertible, and then the corner is the Schur complement B = b - u (P_red-1)^{-1} l
           (INTUITIONIST's matrix of d(tau, theta)/d(E, L)).   H := det N = det B * det(P_red - 1)  is Schur's formula.
      (ii) the perturbation lemma I propose as the bridge to Hill's formula:
           for Mh_eps = exp(J0 (K + eps K')), K' symmetric,    det(Mh_eps - 1) = eps^2 det(X^T K' X) det B det(P_red - 1) + O(eps^3),
           and det(X^T K' X) > 0 when K' is definite on S.  Hence sign det(Mh_eps - 1) = sign H: no convention sign, any n.
(B) Square law (CRAFTSMAN T017).  Random real symplectic 4x4 Q, P = Q^2: indices a, b of P.
    Claim audited: a real index of P that is < -2 occurs only as a double index a = b (quadruplet of Q on the imaginary axis).
"""
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(20261211)
n = 4
J0 = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
w = lambda u, v: u @ J0 @ v
print("(A) Law K block identity and the eps^2 lemma")
worst = 0
for trial in range(6):
    # symplectic basis: columns of a random symplectic matrix G: (e_1..e_4 ; f_1..f_4), w(e_i, f_j) = delta_ij
    Ksym = rng.normal(size=(2*n, 2*n)); Ksym = Ksym+Ksym.T
    G = expm(J0 @ Ksym*0.3)
    assert abs(G.T@J0@G-J0).max() < 1e-9
    X = G[:, [0, 1]]; D = G[:, [n, n+1]]; Wb = G[:, [2, 3, n+2, n+3]]            # S, dual complement, symplectic complement
    # Hamiltonian generator A = J0 K with K X = 0, K symmetric: K = Pr^T K0 Pr with Pr X = 0
    K0 = rng.normal(size=(2*n, 2*n)); K0 = K0+K0.T
    # coordinates: v = G c ; K kills X  <=>  K = G^{-T} Kc G^{-1} with Kc[:, [0,1]] = 0
    Kc = K0.copy(); Kc[[0, 1], :] = 0; Kc[:, [0, 1]] = 0
    Gi = np.linalg.inv(G); K = Gi.T @ Kc @ Gi
    Mh = expm(J0 @ K)
    assert abs(Mh.T@J0@Mh-J0).max() < 1e-8 and abs(Mh@X-X).max() < 1e-9
    basis = np.column_stack([X, D, Wb]); Mb = np.linalg.solve(basis, (Mh-np.eye(2*n)) @ basis)
    b0 = Mb[0:2, 2:4]; Pm1 = Mb[4:8, 4:8]; u0 = Mb[0:2, 4:8]; l0 = Mb[4:8, 2:4]
    B = b0 - u0 @ np.linalg.solve(Pm1, l0)                      # Schur complement = the family Jacobian block
    zero_blocks = max(abs(Mb[:, 0:2]).max(), abs(Mb[2:4, :]).max(), abs(Mb[4:8, 0:2]).max())
    H = np.linalg.det(B)*np.linalg.det(Pm1)
    # direct det N: N = (Mh-1) from span(D, W) (a complement of S) to C = span(X, W): the 6x6 matrix rows (X,W), cols (D,W)
    Nmat = Mb[np.ix_([0, 1, 4, 5, 6, 7], [2, 3, 4, 5, 6, 7])]
    Kp = rng.normal(size=(2*n, 2*n)); Kp = Kp@Kp.T + np.eye(2*n)                   # positive definite
    g = np.linalg.det(X.T@Kp@X)
    line = []
    for eps in (1e-2, 1e-3, 1e-4):
        d = np.linalg.det(expm(J0@(K+eps*Kp))-np.eye(2*n)); line.append(d/eps**2/(g*H))
    worst = max(worst, abs(line[-1]-1))
    print("  trial %d: zero blocks %.1e; |l| = %.2f (generic complement is not triangular); det N / (det B det(P_red-1)) = %.12f; sign H = %+d;  det(Mh_eps-1)/(eps^2 det(X'K'X) H) at eps=1e-2,1e-3,1e-4: %.5f %.6f %.7f"
          % (trial, zero_blocks, abs(l0).max(), np.linalg.det(Nmat)/H, np.sign(H), *line))
print("  worst |ratio-1| at eps = 1e-4: %.1e" % worst)

print("\n(B) square law: random real symplectic 4x4 Q, indices of P = Q^2")
J2 = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
def rand_sp(N, scale=1.0):
    """N random elements of Sp(4,R): [[A,0],[0,A^-T]] [[1,S1],[0,1]] [[1,0],[S2,1]] (an open dense chart), half of them times J2."""
    A = rng.normal(size=(N, 2, 2))*scale + np.eye(2); Ai = np.linalg.inv(A)
    S1 = rng.normal(size=(N, 2, 2))*scale; S1 = S1+S1.transpose(0, 2, 1); S2 = rng.normal(size=(N, 2, 2))*scale; S2 = S2+S2.transpose(0, 2, 1)
    Z = np.zeros((N, 2, 2)); I = np.broadcast_to(np.eye(2), (N, 2, 2))
    D = np.block([[A, Z], [Z, Ai.transpose(0, 2, 1)]]); U = np.block([[I, S1], [Z, I]]); Lw = np.block([[I, Z], [S2, I]])
    Q = D@U@Lw
    Q[::2] = Q[::2]@J2
    return Q
def indices(P):
    s1 = np.trace(P, axis1=-2, axis2=-1); s2 = np.trace(P@P, axis1=-2, axis2=-1)          # a+b = s1, a^2+b^2 = s2+4
    ab = (s1**2-(s2+4))/2; disc = s1**2-4*ab
    r = np.sqrt(disc.astype(complex)); return (s1+r)/2, (s1-r)/2
N = 400000
for scale in (0.3, 1.0):
    Q = rand_sp(N, scale); assert abs(Q.transpose(0, 2, 1)@J2@Q-J2).max() < 1e-6
    a, b = indices(Q@Q); a1, b1 = indices(Q)
    real = abs(a.imag) < 1e-9*np.maximum(1, abs(a)); real1 = abs(a1.imag) < 1e-9*np.maximum(1, abs(a1))
    mn = np.minimum(a.real, b.real)[real]; mn1 = np.minimum(a1.real, b1.real)[real1]
    print("  scale %.1f, %d samples: real index pairs of Q^2: %d, complex pairs: %d; real indices of Q^2 below -2: %d (smallest real index %.9f);"
          % (scale, N, real.sum(), (~real).sum(), (mn < -2-1e-9).sum(), mn.min()))
    print("       control: Q itself (not a square) has a real index below -2 in %d samples; Q^2 complex with Re a < -2 in %d samples"
          % ((mn1 < -2-1e-9).sum(), ((~real) & (a.real < -2)).sum()))
# the exception, explicitly: Q = (rotation by 90 deg in (x1,x2), lifted) o (scaling x -> r x, y -> y/r)
r = 1.3
Rl = np.array([[0, -1], [1, 0.]]); Rot = np.block([[Rl, np.zeros((2, 2))], [np.zeros((2, 2)), Rl]]); Sc = np.diag([r, r, 1/r, 1/r])
Q = Rot@Sc
print("  exception: Q symplectic: %s; eig Q = %s;  indices of Q^2: a = %.6f, b = %.6f  (= -(r^2+r^-2) = %.6f, double)"
      % (abs(Q.T@J2@Q-J2).max() < 1e-14, np.round(np.linalg.eigvals(Q), 4), *[z.real for z in indices(Q@Q)], -(r*r+1/r/r)))
# the two ways to have a = b for P = Q^2 with Q elliptic: alpha_1 = -alpha_2 (harmless) and alpha_1 = alpha_2 (Krein collision of Q)
def ell(p1, p2):
    c1, s1, c2, s2 = np.cos(p1), np.sin(p1), np.cos(p2), np.sin(p2)
    return np.array([[c1, 0, s1, 0], [0, c2, 0, s2], [-s1, 0, c1, 0], [0, -s2, 0, c2]])
phi = 0.7; Np = 200000
for name, Q0 in (("alpha_1 = -alpha_2 (Q angles phi, pi - phi)", ell(phi, np.pi-phi)), ("alpha_1 = -alpha_2 (Q angles phi, phi - pi)", ell(phi, phi-np.pi)),
                 ("alpha_1 = alpha_2, same Krein sign (Q angles phi, phi)", ell(phi, phi)), ("alpha_1 = alpha_2, opposite Krein signs (Q angles phi, -phi)", ell(phi, -phi))):
    Qp = Q0 @ rand_sp(Np, 1e-3)[1::2]
    a, b = indices(Qp@Qp)
    print("  a = b collision of Q^2, %-62s: complex index pairs after %d random symplectic perturbations of size 1e-3: %d  (largest |Im a| = %.1e)" % (name, Np//2, (abs(a.imag) > 1e-12).sum(), abs(a.imag).max()))
