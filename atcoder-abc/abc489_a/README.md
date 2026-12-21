# ABC489 A - Advent Calendar

- 問題: https://atcoder.jp/contests/abc489/tasks/abc489_a
- 動画: https://youtu.be/ziKzJZfCT9s
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

アドベントカレンダーの扉は 12 月 1 日から 24 日までの全部で 24 個。1 日から毎朝、日付と同じ扉を 1 つ開けるので、12 月 D 日の夜には 1 日〜D 日の D 個がすでに開いている。まだ開いていない扉は 24 − D 個。D 日の扉も朝に開いているため、24 − D ＋ 1 にしないのがポイント。C++ は cin >> D と cout << 24 - D、Python は int(input()) と print(24 - D) で書ける。
