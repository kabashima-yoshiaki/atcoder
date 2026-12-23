# =====================
# BFS（幅優先探索）
# =====================

def dfs(G, s):
    """
    https://github.com/kabashima-yoshiaki/atcoder/tree/main/libraly
    スタートから到達できる頂点を求める(stack利用)
    G：隣接リスト
    s:グラフの開始位置
    """
    visited = [False] * len(G)
    visited[s] = True
    stack = [s]
    while stack:
        v = stack.pop()
        for nv in G[v]:
            if not visited[nv]:
                visited[nv] = True
                stack.append(nv)
    return visited

N = 6
edges = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]

G = [[] for _ in range(N)]
for a, b in edges:
    a -= 1; b -= 1          # 1 始まり → 0 始まり
    G[a].append(b)
    G[b].append(a)          # 無向グラフなので両方向

visited = dfs(G, 0)            # 頂点 1（index 0）から DFS
print(visited)                 # [True, True, True, True, True, False]