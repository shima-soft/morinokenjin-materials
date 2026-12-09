# ABC085 C - Otoshidama

- 問題: https://atcoder.jp/contests/abc085/tasks/abc085_c
- 動画: https://youtu.be/fRvTOdetTbk
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

工夫が思いつかないときは、答えの候補を全部試す（全探索）。試す前に回数を数え、2秒で1億回（10の8乗、Python は PyPy）を目安に間に合うかを確かめる。ABC085 C では x・y・z を全部試すと約80億回だが、x ＋ y ＋ z ＝ N なので z ＝ N − x − y と決まり、x と y の2重ループで約200万回になる。
