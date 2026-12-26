n=int(input())
s=input()
cnt = 0

for s_i in s:
    if s_i == '1':
        cnt+=1

zero_cnt=0

for i in range(cnt):
    if s[i] == "0":
        zero_cnt+=1
ans=zero_cnt

for i in range(1, n-cnt+1):
    if s[i-1] == "0":
        zero_cnt-=1
    if s[i+cnt-1] == "0":

        zero_cnt+=1
    ans = min(ans, zero_cnt)

print(ans)