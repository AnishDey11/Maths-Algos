#Rank of Matrix

import numpy as np
m,n=map(int,input("Enter number of rows and columns: ").split())
print("Enter matrix elements row-wise:")
A=[]
for i in range(m):
    row=list(map(float,input().split()))
    if len(row)!=n:
        print("Invalid row")
        exit()
    A.append(row)
A=np.array(A)
rank=np.linalg.matrix_rank(A)
print("Rank of the matrix:",rank)
