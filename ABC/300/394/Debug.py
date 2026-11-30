s=input()
l=0
ans=[]
while l < len(s):
    r = l + 1
    while s[l] == "W" and r < len(s):
        if s[r] == "A":
            ans.append([l, r]) 
            break
        elif s[r] == "W":
            r += 1
        else:
            break
    l = r
ans_s_list = list(s)
if len(ans) > 0:
    for le, ri in ans:
        for t in range(le, ri+1):
            if t == le:
                ans_s_list[t] = "A"
            else:
                ans_s_list[t] = "C"

print("".join(ans_s_list)) 
