import numpy as np
from itertools import permutations
from collections import defaultdict

s=input()
b=int(input())
check = set()
di_s=defaultdict(int)
for s_i in s:
    di_s[s_i] += 1
ans = []
for p in permutations(s):
    di_p=defaultdict(int)
    p = "".join(map(str, p))
    p = int(p)
    if p in check:
        continue
    p_b = np.base_repr(p, b)
    for p_bi in p_b:
        di_p[p_bi] += 1
    if di_s == di_p and len(str(p)) == len(s):
        ans.append(p)

ans=list(set(ans))
ans.sort()
for a in ans:
    print(a)
        