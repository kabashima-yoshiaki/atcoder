t=int(input())
for i in range(t):
    n=int(input())
    s=input()
    cur = 0
    x=list(map(int,input().split()))
    y=list(map(int,input().split()))
    for j in range(len(s)-1):
        if s[j] == "R" and s[j+1] == "S":
            cur += y[j]
    