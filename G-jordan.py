# Gauss-Jordan

import numpy as np
n=int(input("Enter order of matrix: "))
A=[]
print("Enter matrix elements row-wise:")
for i in range(n):
    row=list(map(float,input().split()))
    if len(row)!=n:
        print("Invalid row")
        exit()
    A.append(row)
A=np.array(A,dtype=float)
B=np.hstack((A,np.eye(n)))
det=1
rank=0
eps=1e-9
def display():
    print(np.round(B,6))
for i in range(n):
    p=i+np.argmax(np.abs(B[i:,i]))
    if abs(B[p,i])<eps:
        print("Matrix is singular, inverse does not exist")
        print("Rank of A:",np.linalg.matrix_rank(A,tol=eps))
        exit()
    if p!=i:
        B[[i,p]]=B[[p,i]]
        det=-det
        print(f"R{i+1} <-> R{p+1}")
        display()
    pivot=B[i,i]
    det*=pivot
    B[i]=B[i]/pivot
    print(f"R{i+1} -> R{i+1}/{pivot}")
    display()
    for j in range(n):
        if j!=i:
            factor=B[j,i]
            if abs(factor)>eps:
                B[j]=B[j]-factor*B[i]
                print(f"R{j+1} -> R{j+1} - ({factor})*R{i+1}")
                display()
    rank+=1
inverse=B[:,n:]
print("\nFinal Augmented Matrix [I | A^-1]:")
display()
print("\nDeterminant:",round(det,8))
print("\nInverse Matrix:")
print(np.round(inverse,8))
