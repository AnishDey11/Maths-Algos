#POWER METHOD EIGEN VALUE

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
n = int(input("Enter matrix order (2 to 10): "))
if n < 2 or n > 10:
    print("Invalid matrix order")
    exit()
print("Enter matrix elements row-wise:")
A = []
for i in range(n):
    row = list(map(float, input().split()))
    if len(row) != n:
        print("Invalid row")
        exit()
    A.append(row)
A = np.array(A, dtype=float)
eps = float(input("Enter error tolerance: "))
N = int(input("Enter maximum iterations (default 500): ") or 500)
if eps <= 0 or N <= 0:
    print("Invalid input")
    exit()
v = input("Enter initial vector: ")
x = np.array(list(map(float, v.split()))) if v.strip() else np.ones(n)
if len(x) != n or np.linalg.norm(x) == 0:
    print("Invalid initial vector")
    exit()
print("1. Infinity norm\n2. 2-norm")
norm_type = int(input("Choose normalization: "))
if norm_type not in [1, 2]:
    print("Invalid normalization")
    exit()
def normalize(v):
    if norm_type == 1:
        return v / np.max(np.abs(v))
    return v / np.linalg.norm(v)
print("1. Eigenvalue difference\n2. Eigenvector difference\n3. Residual")
choice = int(input("Choose stopping criterion: "))
if choice not in [1, 2, 3]:
    print("Invalid choice")
    exit()
x = normalize(x)
old_lambda = None
results = []
converged = False
for k in range(1, N + 1):
    y = A @ x
    if np.linalg.norm(y) == 0:
        break
    x_new = normalize(y)
    Ax = A @ x_new
    lam = np.dot(x_new, Ax) / np.dot(x_new, x_new)
    residual = np.linalg.norm(Ax - lam * x_new)
    vector_error = min(np.linalg.norm(x_new - x), np.linalg.norm(x_new + x))
    lambda_error = abs(lam - old_lambda) if old_lambda is not None else float("inf")
    if choice == 1:
        error = lambda_error
    elif choice == 2:
        error = vector_error
    else:
        error = residual
    results.append([k, lam, x_new.copy(), error, residual])
    x = x_new
    old_lambda = lam
    if error < eps:
        converged = True
        break
if results:
    print("\nDominant Eigenvalue:", round(lam, 8))
    print("Dominant Eigenvector:", x)
    print("Iterations:", k)
    print("Final Error:", error)
    print("Residual:", residual)
    print("Status:", "Converged" if converged else "Not converged")
    df = pd.DataFrame(results, columns=["Iteration", "Eigenvalue", "Eigenvector", "Error", "Residual"])
    print("\nIteration Table:")
    print(df.to_string(index=False))
    plt.plot(df["Iteration"], df["Eigenvalue"], marker='o')
    plt.xlabel("Iterations")
    plt.ylabel("Eigenvalue")
    plt.title("Eigenvalue Convergence")
    plt.grid()
    plt.show()
    plt.semilogy(df["Iteration"], np.maximum(df["Error"], 1e-16), marker='o')
    plt.xlabel("Iterations")
    plt.ylabel("Error")
    plt.title("Error Convergence")
    plt.grid()
    plt.show()
    if np.allclose(A, A.T):
        B = A - lam * np.outer(x, x)
        print("\nDeflated Matrix:")
        print(B)
        z = normalize(np.ones(n))
        for i in range(N):
            w = B @ z
            if np.linalg.norm(w) == 0:
                break
            z = normalize(w)
        second_lambda = np.dot(z, B @ z) / np.dot(z, z)
        print("Second Eigenvalue:", round(second_lambda, 8))
    else:
        print("\nDeflation skipped: Matrix is not symmetric.")
