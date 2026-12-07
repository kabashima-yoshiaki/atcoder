from collections import deque

def grid_bfs(S, starts):
    """
    グリッド上でスタートからの最短距離(移動回数)を求める。
    S:グリッド(文字列のリスト)
    sy, sx:スタートの位置(0始まり)
    wall:通れないマスの文字
    戻り値:dist[y][x](たどり着けないマスは-1)
    """
    H, W = len(S), len(S[0])
    dist = [[-1] * W for _ in range(H)]
    q=deque()
    for y1,x1 in starts:
        if dist[y1][x1] == -1:
            dist[y1][x1] = 0
            q.append((y1, x1))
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
h,w,k=map(int,input().split())
s=[input() for _ in range(h)]
#starts:安全な空マスの座標
yoko=[True]*h
tate=[True]*w
anzen = [[True]*w for _ in range(h)]
starts = []
for i in range(h):
    for j in range(w):
        if s[i][j] == "#":
            yoko[i] = False
            tate[j] = False
for i in range(h):
    for j in range(w):
        if not(yoko[i] and tate[j]):
            anzen[i][j] = False

for i in range(h):
    for j in range(w):
        if anzen[i][j]:
            starts.append((i,j))

dist = grid_bfs(s, starts)
cnt = 0

for i in range(h):
    for j in range(w):
        if dist[i][j] == -1:
            continue
        if dist[i][j] <= k:
            cnt += 1
print(cnt)