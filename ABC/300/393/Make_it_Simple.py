n,m=map(int,input().split())
ans=0
used=set()

for _ in range(m):
    v,m= map(lambda x:int(x)-1,input().split())
    node=[v,m]
    node.sort()
    node=tuple(node)
    if v == m:
        ans += 1
    else:
        if node not in used:
            used.add(node)
        else:
            ans+=1
print(ans)

        

