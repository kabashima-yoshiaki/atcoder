n,m=map(int,input().split())
e=[[]for _ in range(n)]
for _ in range(m):
    a, b = map(lambda x:int(x)-1,input().split())
    e[a].append(b)
    e[b].append(a)

if (n != m):
    print("No")
    exit()

visited = [False]*n

q = [[-1, 0]]

while q:
    t, u = q.pop()

    if visited[u]:
        last = u
        break

    visited[u] = True

    for v in e[u]:
        if t != v:
            q.append([u,v])

if all(visited) and last == 0:
    print("Yes")
else:
    print("No")