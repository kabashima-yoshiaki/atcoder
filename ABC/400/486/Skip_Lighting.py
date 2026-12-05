n,k=map(int,input().split())
s=input()
flag=False
cnt = 0
for i in range(k):
    cur = i
    if s[cur] == "o":
        cnt += 1
        flag = True
    else:
        flag = False
    cur += k
    
    while cur < n:
        if flag and s[cur] == ".":
            flag = False
        if not flag and s[cur] == "o":
            cnt += 1
            flag = True
        cur += k
print(cnt)