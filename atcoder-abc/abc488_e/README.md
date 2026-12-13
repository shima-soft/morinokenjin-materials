# ABC488 E - High Average Segments

- 問題: https://atcoder.jp/contests/abc488/tasks/abc488_e
- 動画: https://youtu.be/-TU_xnR1Xno
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

小さい方から K 番目の平均 X の整数部分は、「平均が整数 mid より小さい区間」が K 個未満かを調べる二分探索で直接求まる。各要素から mid を引いた累積和 S を作ると、区間の平均が mid より小さい条件は、左にある S のほうが大きいことに言い換えられる。S を 1 始まりの順位に置き換え、BIT で順位 r 以下の個数 le を引いた j − le を足し合わせることで高速に数える。
