n,m=map(int,input().split())
a=list(map(int,input().split()))
a = set(a)

for i in range(m):
    x,y=map(int,input().split())
    a.remove(x)
    a.add(y)
a=list(a)
a.sort()
print(*a)