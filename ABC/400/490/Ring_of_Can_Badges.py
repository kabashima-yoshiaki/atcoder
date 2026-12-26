n=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
ans = 0
for i in range(n):
    cnt = 0
    for j in range(n):
        if a[j] == b[(i+j)%n]:
            cnt += 1
    ans = max(cnt, ans)
print(ans)