# ABC479 A - Odd Index Sum

- 問題: https://atcoder.jp/contests/abc479/tasks/abc479_a
- 動画: https://youtu.be/FNmOzMf0uvs
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

問題文の番号は 1 から、Python のリストの番号は 0 から数える。問題文の奇数番目（1・3・5 番目…）は、Python では偶数の番号（0・2・4…）なので、i % 2 == 0 の A[i] だけを足す
