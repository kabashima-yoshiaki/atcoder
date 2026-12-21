
n = int(input())
p = list(map(lambda x:int(x) - 1, input().split()))

dub = p.copy()
for _ in range(30):
    new_dub = [0] * n
    for i, p_i in enumerate(dub):
        new_dub[i] = dub[p_i]
    dub = new_dub



lst = [0] * n
select=set(dub)
print(len(select))

