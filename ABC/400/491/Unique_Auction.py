from collections import defaultdict
n=int(input())
a=list(map(int,input().split()))
ans = -1
di=defaultdict(int)
for i in range(n):
    di[a[i]] += 1
for k, v in di.items():
    if v == 1:
        ans = max(ans, k)
ans1 = -1
for i in range(n):
    if a[i] == ans:
        ans1 = i+1

print(ans1)