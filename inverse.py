# Inverse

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
A=np.array(A)
det=np.linalg.det(A)
if abs(det)<1e-10:
    print("Inverse does not exist")
else:
    cof=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            minor=np.delete(np.delete(A,i,axis=0),j,axis=1)
            cof[i][j]=(-1)**(i+j)*np.linalg.det(minor)
    adj=cof.T
    inverse=adj/det
    print("Determinant:",round(det,6))
    print("Adjoint Matrix:")
    print(adj)
    print("Inverse Matrix:")
    print(np.round(inverse,6))
