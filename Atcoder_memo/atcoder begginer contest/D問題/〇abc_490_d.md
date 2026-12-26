https://atcoder.jp/contests/abc485/tasks/abc485_d
解けた。

#### 解き方
すべての色の買い方は最大$2^8-1$ である。それぞれでBFSを行うと、それぞれ$o(V+M)$ なので、全探索で問題ない。
色の買い方は
for k in range(1, n+1):
	for comb in combinations(kouho, k):
で作る。
もしくはbit全探索。