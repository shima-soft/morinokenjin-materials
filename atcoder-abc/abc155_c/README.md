# ABC155 C - Poll

- 問題: https://atcoder.jp/contests/abc155/tasks/abc155_c
- 動画: https://youtu.be/M163ixzM8no
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

名前ごとに数えるときは辞書（C++ の map・Python の dict）、もう出たか・何種類かを調べるときは集合（set）を使う。リストで探すと先頭から見比べるので遅い（例題の最大で約200億回・約400秒）が、辞書なら C++ の map で約400万回、Python の辞書で約20万回と、どちらも一瞬。ABC155 C では、辞書で回数を数え、いちばん多い回数を求めてから、その回数の名前を全部、辞書順に出力する。
