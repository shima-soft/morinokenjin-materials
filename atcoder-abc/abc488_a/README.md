# ABC488 A - AB

- 問題: https://atcoder.jp/contests/abc488/tasks/abc488_a
- 動画: https://youtu.be/qWVRVwXdPNY
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

S から 1 文字、T から 1 文字を選んでこの順につなげるので、U の 1 文字目は S から、U の 2 文字目は T から選ぶと決まる。だから「U の 1 文字目（U[0]）が S にある（first）」かつ「U の 2 文字目（U[1]）が T にある（second）」の両方が成り立てば Yes、そうでなければ No になる。S と T から選ぶ順番を逆にできない点に気をつける。
