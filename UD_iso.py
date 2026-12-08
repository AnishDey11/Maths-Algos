# Undirected Isomorphic

import networkx as nx
n1=int(input("Enter vertices of Graph G1: "))
e1=int(input("Enter edges of Graph G1: "))
G1=nx.Graph()
G1.add_nodes_from(range(1,n1+1))
print("Enter edges of G1:")
for i in range(e1):
    u,v=map(int,input().split())
    G1.add_edge(u,v)
n2=int(input("Enter vertices of Graph G2: "))
e2=int(input("Enter edges of Graph G2: "))
G2=nx.Graph()
G2.add_nodes_from(range(1,n2+1))
print("Enter edges of G2:")
for i in range(e2):
    u,v=map(int,input().split())
    G2.add_edge(u,v)
if nx.is_isomorphic(G1,G2):
    print("Graphs are Isomorphic")
else:
    print("Graphs are Not Isomorphic")
