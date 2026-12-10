# ABC088 B - Card Game for Two

- 問題: https://atcoder.jp/contests/abc088/tasks/abc088_b
- 動画: https://youtu.be/OECOzUshDUQ
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

大きいものから順に取るときは、先に大きい順に並べ替える（C++ は sort(a.begin(), a.end(), greater<int>())、Python は a.sort(reverse=True)）。毎回いちばん大きいものを探すと、20万枚で約200億回・約400秒かかるが、並べ替えは約400万回で一瞬。ABC088 B では、大きい順に並べて、番号が偶数なら Alice、奇数なら Bob の得点に足し、差を出力する。何も指定しないと小さい順になるので、大きい順の指定を忘れないこと。
