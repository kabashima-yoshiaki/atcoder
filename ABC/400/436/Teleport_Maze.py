from collections import deque
h,w=map(int,input().split())
G=[input()for _ in range(h)]

walk=[
    (1,0),
    (-1,0),
    (0,1),
    (0,-1),
]

dist=[[-1] *w for _ in range(h)]
dist[0][0] = 0
queue=deque()
queue.append([0,0])
alfa=[[] for _ in range(26)]

for i in range(h):
    for j in range(w):
        if G[i][j] != "#" and G[i][j] != ".":
            alfa[ord(G[i][j]) - ord("a")].append([i,j])



while queue:
    y, x = queue.popleft()
    if G[y][x] != "." and G[y][x] != "#":
        if alfa[ord(G[y][x]) - ord("a")]:
            for py, px in alfa[ord(G[y][x]) - ord("a")]:
                if not(py == y and px == x):
                    if not (0 <= py < h and 0 <= px < w):
                        continue   # 範囲外continue
                    if dist[py][px] != -1:                  # 訪問済み
                        continue
                    if G[py][px] == "#":                   # 壁があれば飛ばす
                        continue
                    dist[py][px] = dist[y][x] + 1
                    queue.append((py, px))  
            alfa[ord(G[y][x]) - ord("a")] = []                   
    for dy, dx in walk:
        ny, nx = y+dy, x+dx
        if not (0 <= ny < h and 0 <= nx < w): 
            continue  # 範囲外continue
        if dist[ny][nx] != -1:                  # 訪問済み
            continue
        if G[ny][nx] == "#":                   # 壁があれば飛ばす
            continue
        dist[ny][nx] = dist[y][x] + 1
        queue.append((ny, nx)) 
print(dist[h-1][w-1])