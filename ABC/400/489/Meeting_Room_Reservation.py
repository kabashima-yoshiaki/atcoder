import bisect
n,q=map(int,input().split())
L=[]
R=[]
for i in range(n):
    l,r=map(int,input().split())
    L.append(l)
    R.append(r)
L.sort()
R.sort()

for i in range(q):
    s,e=map(int,input().split())
    print(n - bisect.bisect_left(L, e)+bisect.bisect_right(R, s))

