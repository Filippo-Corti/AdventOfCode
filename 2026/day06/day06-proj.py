import numpy as np

# 1 = (27, 36) -> (47, 30)
# 2 = (9, 7) -> (29, 59)
# 3 = (36, 31) -> (56, 35)
# 2026 = (13, 12) -> (?, ?)

x1, y1 = (27, 36)
x2, y2 = (9, 7)
x3, y3 = (36, 31)

u1, v1 = (47, 30)
u2, v2 = (29, 59)
u3, v3 = (56, 35)

# 1) Find the projection matrix that maps into the new coordinates system

P = np.array([[x1, x2, x3], [y1, y2, y3], [1, 1, 1]])
Q = np.array([[u1, u2, u3], [v1, v2, v3], [1, 1, 1]])

# Q = M * P;
M = np.linalg.solve(P.T, Q.T).T
print(M)

# 2) Apply it to 2026

print(M @ [[13], [12], [1]])