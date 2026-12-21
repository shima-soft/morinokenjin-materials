# ABC489 B - Matchups

- 問題: https://atcoder.jp/contests/abc489/tasks/abc489_b
- 動画: https://youtu.be/6QIjG7zR4Xc
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

2人の番号 A と B をそのまま集合（set）に入れると、{2, 3} と {3, 2} が別々に数えられてしまう。そこで、試合ごとに min(A, B) と max(A, B) で小さいほうを先、大きいほうを後にそろえて {small, large} にし、重複を許さない集合 matches（C++ は set<pair<int, int>>、Python は set）に入れる。最後に要素の数（matches.size() / len(matches)）を出力すれば、異なる試合の組み合わせが何通りあったかが求まる。
