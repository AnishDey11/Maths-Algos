# Isomorphic

import numpy as np
from itertools import permutations
n=int(input("Enter number of vertices: "))
print("Enter adjacency matrix of G1:")
G1=[]
for i in range(n):
    G1.append(list(map(int,input().split())))
print("Enter adjacency matrix of G2:")
G2=[]
for i in range(n):
    G2.append(list(map(int,input().split())))
G1=np.array(G1)
G2=np.array(G2)
if not np.array_equal(np.sort(G1.sum(axis=0)),np.sort(G2.sum(axis=0))):
    print("Graphs are Not Isomorphic")
    exit()
iso=False
for p in permutations(range(n)):
    H=G2[np.ix_(p,p)]
    if np.array_equal(G1,H):
        iso=True
        break
if iso:
    print("Graphs are Isomorphic")
else:
    print("Graphs are Not Isomorphic")
