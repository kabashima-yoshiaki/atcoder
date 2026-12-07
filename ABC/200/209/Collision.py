from collections import deque
def bfs(G, s):
    """
    https://github.com/kabashima-yoshiaki/atcoder/tree/main/libraly
    スタートからの最短距離（辺の本数）を求める。
    G：隣接リスト
    s:グラフの開始位置
    """
    dist = [-1] * len(G)
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        for nv in G[v]:
            if dist[nv] == -1:
                dist[nv] = dist[v] + 1
                q.append(nv)
    return dist

n,q=map(int,input().split())
G=[[] for _ in range(n)]
for i in range(n-1):
    a,b=map(int,input().split())
    a-=1
    b-=1
    G[a].append(b)
    G[b].append(a)
aoki=[[] for _ in range(n)]    
dict = bfs(G, 0)

for i in range(q):
    c,d=map(int,input().split())
    c-=1
    d-=1
    if (dict[c] + dict[d]) % 2 == 0:
        print("Town")
    else:
        print("Road")
    
