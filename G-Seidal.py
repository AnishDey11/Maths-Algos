# GAUSS SEIDAL

import numpy as np
n=int(input("Enter number of equations: "))
A=[]
print("Enter matrix A row-wise:")
for i in range(n):
    row=list(map(float,input().split()))
    if len(row)!=n:
        print("Invalid row")
        exit()
    A.append(row)
A=np.array(A)
b=np.array(list(map(float,input("Enter vector b: ").split())))
if len(b)!=n or np.any(np.diag(A)==0):
    print("Invalid input")
    exit()
x=np.zeros(n)
tol=1e-6
N=100
for k in range(N):
    old=x.copy()
    for i in range(n):
        x[i]=(b[i]-np.dot(A[i,:i],x[:i])-np.dot(A[i,i+1:],old[i+1:]))/A[i,i]
    if np.linalg.norm(x-old,np.inf)<tol:
        break
print("\nSolution:")
for i in range(n):
    print(f"x{i+1} = {x[i]:.6f}")
