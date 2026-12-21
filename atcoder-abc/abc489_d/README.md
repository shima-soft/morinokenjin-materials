# ABC489 D - Christmas Wish Exchange

- 問題: https://atcoder.jp/contests/abc489/tasks/abc489_d
- 動画: https://youtu.be/RPaeVGXzr48
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

N 個のプレゼントを重複なく N 人に配るには、どのプレゼントも誰かが受け取る。希望人数 wanted[i] が 0 のプレゼント i は、持ってきた本人（人 i）しか受け取れない。人 i が自分のプレゼントを受け取ると希望先の wanted[A[i]] が 1 減り、新たに 0 になった人も自分のプレゼントを受け取るしかない。この連鎖をキューでくり返して「自分のプレゼントを受け取るしかない人数 own」を数えると、残った人は全員 wanted = 1 の輪になり希望どおりに受け取れるため、答えは N − own。
