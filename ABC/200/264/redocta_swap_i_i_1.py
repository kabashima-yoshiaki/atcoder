s=input()
s_list=[]
for s_i in s:
    s_list.append(s_i)
sort_s =  "atcoder"
cnt = 0
for i in range(len(s)):
    if sort_s[i] != s_list[i]:
        for j in range(i,len(s)):
            if sort_s[i] == s_list[j]:
                cur = j
                while cur != i:
                    s_list[cur-1], s_list[cur] = s_list[cur], s_list[cur-1]
                    cur-=1
                    cnt += 1

print(cnt)