# ABC489 C - Meeting Room Reservation

- 問題: https://atcoder.jp/contests/abc489/tasks/abc489_c
- 動画: https://youtu.be/PWuefiigLQM
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

予約と問い合わせの期間は時刻 a 以上 b 未満。部屋 i が時刻 S から E まで常に空いている条件は、R_i ≦ S（S までに終わる）か L_i ≧ E（E 以降に始まる）のどちらか。L_i ＜ R_i かつ S ＜ E なので両方を満たす部屋はなく、L と R を別々に小さい順に並べ替えて二分探索で数え、left ＋ right で答えが出る。端の時刻が同じ場合も空いているため、R には upper_bound（bisect_right）、L には lower_bound（bisect_left）を使う。
