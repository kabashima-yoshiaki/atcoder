s=input()
from collections import defaultdict
d = defaultdict(int)
ans = []
for s_i in s:
    if d[s_i] != 1:
        d[s_i] += 1
        ans.append(s_i)
    else:
        continue
for a in ans:
    print(a, end = "")