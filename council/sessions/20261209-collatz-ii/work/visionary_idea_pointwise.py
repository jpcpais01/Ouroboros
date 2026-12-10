# f_n(x) at fixed positive integers x across levels n (does the 3-adic Syracuse density converge at integers?)
import numpy as np
F = {n: np.load(f"visionary_idea_fn_{n}.npy") for n in range(1, 14)}
xs = [1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 17, 26, 27+1, 31, 41, 47, 80, 242, 728, 2186, 6560, 82, 244, 730, 2188, 27, 703, 9232, 77031, 837799]
print("x      " + " ".join(f"n={n:<5d}" for n in (4, 6, 8, 10, 11, 12, 13)))
for x in xs:
    print(f"{x:<7d}" + " ".join(f"{F[n][x % 3**n]:7.4f}" for n in (4, 6, 8, 10, 11, 12, 13)))
# spike check: x = 3^j - 1  (3-adically near -1)  and hole check x = 3^j + 1 (near +1)
for j in range(2, 9):
    a, b = 3**j - 1, 3**j + 1
    print(f"j={j}: f13(3^j-1)={F[13][a]:9.4f}  (1.5^j={1.5**j:7.3f})   f13(3^j+1)={F[13][b]:.4f}")
