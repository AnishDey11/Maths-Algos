# Bipartite Graph

n=int(input("Enter number of vertices: "))
e=int(input("Enter number of edges: "))
graph=[[] for i in range(n)]
print("Enter edges (u v):")
for i in range(e):
    u,v=map(int,input().split())
    graph[u-1].append(v-1)
    graph[v-1].append(u-1)
color=[-1]*n
bipartite=True
for i in range(n):
    if color[i]==-1:
        color[i]=0
        q=[i]
        while q:
            u=q.pop(0)
            for v in graph[u]:
                if color[v]==-1:
                    color[v]=1-color[u]
                    q.append(v)
                elif color[v]==color[u]:
                    bipartite=False
                    break
            if not bipartite:
                break
    if not bipartite:
        break
if bipartite:
    V1=[i+1 for i in range(n) if color[i]==0]
    V2=[i+1 for i in range(n) if color[i]==1]
    print("Graph is Bipartite")
    print("V1 =",V1)
    print("V2 =",V2)
else:
    print("Graph is Not Bipartite")
