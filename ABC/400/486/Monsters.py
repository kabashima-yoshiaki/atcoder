n=int(input())
LPi=[list(map(int,input().split())) for _ in range(n)]
flag= True
level=1
ans=0
kouho=[]
for i in range(n):
    if LPi[i][0] == 1 and flag:
        level+=1
        flag = False
        ans += LPi[i][1]
    elif LPi[i][0] <= level:
        if i != n-1:
            level += 1
            kouho.append(LPi[i])
kouho = sorted(kouho, reverse=True, key=lambda x: x[1])
temp=[]
ans+=LPi[-1][1]
if level >= LPi[-1][0]:
    cur = 2
    while cur < level-1:
        if kouho[-1][0] <= cur:
            cur += 1
   
            ans += kouho[-1][1]
        else:
            temp.append(kouho.pop())
    print(ans)        
else:
    print(-1)