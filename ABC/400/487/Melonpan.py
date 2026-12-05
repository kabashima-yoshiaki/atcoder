from collections import deque

def grid_bfs(G, sy, sx, n):
    """
    https://github.com/kabashima-yoshiaki/atcoder/blob/main/libraly/BFS.py
    グリッド上でスタートからの最短距離(移動回数)を求める。
    S:グリッド(文字列のリスト)
    sy, sx:スタートの位置(0始まり)
    戻り値:dist[y][x](たどり着けないマスは-1)
    """
    cnt = 1
    dist = [[-1] * n for _ in range(n)]
    dist[sy][sx] = 1
    q = deque([(sy, sx, cnt)])
    while q:
        y, x, eat_cnt = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if not (0 <= ny < n and 0 <= nx < n):   # 範囲外
                continue
            if dist[ny][nx] != -1:                  # 訪問済み
                continue
            if ((eat_cnt+1) % 2 == 1) and G[ny][nx] <= G[y][x]:
                continue   
            if ((eat_cnt+1) % 2 == 0) and G[ny][nx] >= G[y][x]:        
                continue

            dist[ny][nx] = dist[y][x] + 1
            q.append((ny, nx, eat_cnt+1))
    return dist

n=int(input())
G=[list(map(int,input().split())) for _ in range(n)]
dist = grid_bfs(G, 0, 0, n)
print(dist[n-1][n-1])