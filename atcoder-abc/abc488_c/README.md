# ABC488 C - Swap to Gather 2

- 問題: https://atcoder.jp/contests/abc488/tasks/abc488_c
- 動画: https://youtu.be/JGOCmlLOMVE
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

S に含まれる 1 の合計個数を K とすると、すべての 1 がひとかたまりになった形は、どこかの長さ K の区間がすべて 1 になった状態。集める長さ K の区間を決めると、その中にもともとある 1 は動かさず、残りの 0 を外の 1 と入れ替えればよいので、長さ K の枠を 1 文字ずつ右にずらして枠の中にある 1 の最大個数 best を求め、K − best を出力する。
