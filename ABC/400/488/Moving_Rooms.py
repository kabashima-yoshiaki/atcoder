n=int(input())
p=list(map(int,input().split()))
move=[[] for _ in range(n)]
for i in range(n):
    while move[i][0] == move[i][j]: