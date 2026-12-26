w=int(input())
s1 = input()
s2 = input()
INF = 10**9
dp1 = [0] * (w+1)
dp2 = [-INF] * (w+1)
dp3 = [-INF] * (w+1)

for i in range(w):
    dp1[i+1] = max(dp1[i], dp2[i], dp3[i])
    if s1[i] == ".":
        dp2[i+1] = max(dp1[i], dp3[i]) + 1
    if s2[i] == ".":
        dp3[i+1] = max(dp1[i], dp2[i]) + 1
print(max(dp1[w], dp2[w], dp3[w]))