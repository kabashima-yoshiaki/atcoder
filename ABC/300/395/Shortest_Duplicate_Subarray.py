n=int(input())
a=list(map(int,input().split()))
distance = [[] for _ in range(10**6+1)]
ans = 10**6
for i,a_i in enumerate(a):
    distance[a_i].append(i)

for j in range(10**6+1):
    if len(distance[j]) > 1:
        for i in range(1, len(distance[j])):
            ans = min(distance[j][i] - distance[j][i-1]+1, ans)

if ans == 10**6:
    print(-1)
else:
    print(ans)
