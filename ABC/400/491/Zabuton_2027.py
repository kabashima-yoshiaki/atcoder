import bisect 
n=int(input())
a=list(map(int,input().split()))
q=int(input())


a.sort()
fh=0
rest=sum(a)
h=0
k=0

for i in range(q):
    x=int(input())
    h-=x
    while k < n and a[k] - h <= 0:
        rest -= a[k]
        k += 1
    fh = max(fh, h)
    ans = (fh-h)*k + rest - h*(n-k)
    print(ans)


