# ABC122 C - GeT AC

- 問題: https://atcoder.jp/contests/abc122/tasks/abc122_c
- 動画: https://youtu.be/bdtRxOzGAUM
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

先頭からの合計（累積和）を前もって並べておけば、l 番目から r 番目の合計は 累積和[r] − 累積和[l−1] の引き算1回で出せる。10万回の問いのたびに足すと約100億回・約200秒かかるが、累積和なら約20万回で一瞬。ABC122 C では、AC の C の位置に印 1 を付けて cnt を作り、答えは cnt[r] − cnt[l]（cnt[l−1] を引くと、区間の外の A から始まる AC まで数えてしまう）。
