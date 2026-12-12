# ABC479 B - Longest Rainy Streak

- 問題: https://atcoder.jp/contests/abc479/tasks/abc479_b
- 動画: https://youtu.be/O2f0VfwgUHc
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

いま雨が続いている日数を count で数え、雨なら 1 増やし、晴れなら 0 に戻す。count の最大を best に残すと、それが答え。雨が一度もなければ best は 0 のまま
