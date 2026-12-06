# ABC487 B - D/vided by 2

- 問題: https://atcoder.jp/contests/abc487/tasks/abc487_b
- 動画: https://youtu.be/I2EYx46B0H4
- 解答コード: [main.py](main.py)（入出力例で動作を確認済み）

## この問題のポイント

パンの満足度は A、A/2、A/4、… と半分ずつになる。合計は 2A に近づくだけで届かないので、B が 2A 以上なら -1。そうでなければ 1 枚ずつ食べて、合計が B 以上になるまでの枚数を数える
