n,q=map(int,input().split())
l=list(map(int,input().split()))
r=list(map(int,input().split()))
query=[list(map(int,input().split())) for _ in range(q)]


for s,t in query:
    #ゴールが右
    if s - t < 0:
        if l[s-2] >= r[s-2]:
            ans = r[s-1]
            print(ans)
        else:
            print("no")
    #ゴールが左
    elif s - t > 0:
        if l[s-2] <= r[s-2]:
            ans = l[s-1]
            print(ans)
        else:
            print("no")


    
