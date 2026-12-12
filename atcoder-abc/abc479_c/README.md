# ABC479 C - Bento Packing

- 問題: https://atcoder.jp/contests/abc479/tasks/abc479_c
- 動画: https://youtu.be/4OclTdjs-6U
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

おかずごとに入れる・入れないの 2 通りで、全部で 2^N 通り。N ≤ 20 なら約 100 万通りなので全部試せる。0 から 2^N − 1 までの数 mask の 2 進数の各桁を「入れる・入れない」と読み（(mask >> i) & 1）、体積の合計が W 以下の選び方のうち、おいしさの合計の最大を取る（bit 全探索）。Python は PyPy で提出する
