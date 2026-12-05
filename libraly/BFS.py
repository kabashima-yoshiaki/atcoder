# =====================
# BFS（幅優先探索）
# =====================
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

N = 6
edges = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]

G = [[] for _ in range(N)]
for a, b in edges:
    a -= 1; b -= 1          # 1 始まり → 0 始まり
    G[a].append(b)
    G[b].append(a)          # 無向グラフなので両方向

dist = bfs(G, 0)            # 頂点 1（index 0）から BFS
print(dist)                 # [0, 1, 1, 2, 3, -1]
# =====================
# BFS（幅優先探索）グリッドver
# =====================
from collections import deque

def grid_bfs(S, sy, sx):
    """
    グリッド上でスタートからの最短距離(移動回数)を求める。
    S:グリッド(文字列のリスト)
    sy, sx:スタートの位置(0始まり)
    wall:通れないマスの文字
    戻り値:dist[y][x](たどり着けないマスは-1)
    """
    H, W = len(S), len(S[0])
    dist = [[-1] * W for _ in range(H)]
    dist[sy][sx] = 0
    q = deque([(sy, sx)])
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if not (0 <= ny < H and 0 <= nx < W):   # 範囲外
                continue
            if dist[ny][nx] != -1:                  # 訪問済み
                continue
            if S[ny][nx] == "#":                   # 壁があれば飛ばす
                continue
            dist[ny][nx] = dist[y][x] + 1
            q.append((ny, nx))
    return dist

H, W = map(int, input().split())
S = [input() for _ in range(H)]

dist = grid_bfs(S, 0, 0)
print(dist[H-1][W-1])
#===========================
#多始点DFS
#===========================

def bfs(G, starts):
    """
    BFS（1始点・多始点どちらにも対応）
    G      : 隣接リスト
    starts : 開始頂点。整数 1 つ（例：0）またはリスト（例：[0, 3, 5]）
    戻り値 : dist[v] = 一番近いスタートからの最短距離（行けない頂点は -1）
    """
    dist = [-1] * len(G)
    q = deque()
    for s in starts:
        if dist[s] == -1:
            dist[s] = 0
            q.append(s)
    while q:
        v = q.popleft()
        for nv in G[v]:
            if dist[nv] == -1:
                dist[nv] = dist[v] + 1
                q.append(nv)
    return dist

#===================================
#連結かどうか＋サイクルかどうか
#===================================
n,m=map(int,input().split())
G=[[] for _ in range(n)]
for _ in range(m):
    a,b=map(int,input().split())
    a-=1
    b-=1
    G[a].append(b)
    G[b].append(a)

seen = [False]*(n)
stack = [0]
seen[0] = True

while stack:
    v = stack.pop()
    for nv in G[v]:
        if not seen[nv]:
            seen[nv] = True
            stack.append(nv)

if not all(seen):
    print("No")
    exit()

if all(len(i) == 2 for i in G):
    print("Yes")
else:
    print("No")