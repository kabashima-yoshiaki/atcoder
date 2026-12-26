n,m=map(int,input().split())
a=list(map(int,input().split()))
b=list(map(int,input().split()))

min_suffix = [a[0]]
for i in range(1, n):
    min_suffix.append(min(a[i], min_suffix[-1]))
for i in range(n):
    min_suffix[i] *= -1
import bisect
for b_i in b:

    if bisect.bisect_left(min_suffix, -b_i) < len(a):
        print(bisect.bisect_left(min_suffix, -b_i)+1)
    else:
        print(-1)@