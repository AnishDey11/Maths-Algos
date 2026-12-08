# Adjacency Matrix

n=int(input("Enter number of vertices: "))
e=int(input("Enter number of edges: "))
A=[[0]*n for i in range(n)]
print("Enter edges (u v):")
for i in range(e):
    u,v=map(int,input().split())
    A[u-1][v-1]=1
    A[v-1][u-1]=1
print("\nAdjacency Matrix:")
for row in A:
    print(*row)
