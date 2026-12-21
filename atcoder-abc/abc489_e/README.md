# ABC489 E - Two Santas

- 問題: https://atcoder.jp/contests/abc489/tasks/abc489_e
- 動画: https://youtu.be/nHr6kcB-34w
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

輪に並んだ家を 0 始まりにして2周分の直線に開く。計画 i の残り [S[i]+L[i], S[i]+M) を2人目の計画 j が丸ごと覆う条件は、元の区間または1周ずらしが「始まり ≦ X かつ 終わり ≧ Y」を満たすこと。位置 x を 0 から 2M−1 まで小さい順に動かしながら終わりを BIT に登録し、X = x の問いに対して「added − count_below(Y)」を足す。1組をちょうど2回数えるため、最後に total を 2 で割る。
