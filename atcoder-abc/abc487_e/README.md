# ABC487 E - D//v//sible

- 問題: https://atcoder.jp/contests/abc487/tasks/abc487_e
- 動画: https://youtu.be/sowI0LhWWvM
- 解答コード: [main.py](main.py)（入出力例で動作を確認済み）

## この問題のポイント

9 だけの数は桁数 m で決まる。A で割ったあまりは「前のあまり × 10 ＋ 9」で順に求まり、0 に戻ると同じ並びをくり返すので、A で割り切れる桁数は p の倍数、B で割り切れる桁数は q の倍数。p の倍数から最小公倍数 L の倍数を除き、c ＝ L ÷ p 個ずつのまとまりに分けると、K 番目の桁数が割り算で求まる。答えは pow(10, m, MOD) − 1
