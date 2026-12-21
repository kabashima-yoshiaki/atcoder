n,m=map(int,input().split())
match = set()

for _ in range(m):
    ab = list(map(int,input().split()))
    ab.sort()
    match.add((ab[0],ab[1]))
print(len(match))
