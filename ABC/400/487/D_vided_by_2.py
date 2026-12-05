a,b=map(int,input().split())    
cnt = 1
man = a
cur = a
if a * 2 <= b:
    print(-1)
else:
    while man < b:
        man += cur / 2
        cur = cur / 2
        cnt += 1
    print(cnt)