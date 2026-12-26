from collections import deque
from itertools import combinations
from collections import defaultdict

def bfs(G, s, use):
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
        for nv, cv in G[v]:
            if dist[nv] == -1 and use[cv]:
                dist[nv] = dist[v] + 1
                q.append(nv)
    return dist


n,m,y=map(int,input().split())
p=list(map(int,input().split()))
G=[[] for _ in range(n)]
di=defaultdict(int)
kouho=[]
for _ in range(m):
    u,v,c=map(int,input().split())
    if di[c] == 0:
        di[c] = 1
        kouho.append(c)
    u -= 1
    v -= 1
    c -= 1
    G[u].append([v,c])
    G[v].append([u,c])
ans = 10**9
for k in range(1, n+1):
    for comb in combinations(kouho, k):
        sum_kounyuu = 0
        use=[False, False, False, False, False, False, False, False]
  
        for c_i in comb:
            use[c_i-1] = True
            sum_kounyuu += p[c_i -1]

        if sum_kounyuu <= y:
            dist = bfs(G, 0, use)  
            if dist[n-1] != -1:

                ans = min(ans, dist[n-1])
if ans != 10**9:
    print(ans)
else:
    print(-1)
