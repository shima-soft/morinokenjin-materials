# ABC488 B - Abstract

- 問題: https://atcoder.jp/contests/abc488/tasks/abc488_b
- 動画: https://youtu.be/dO387EaicEk
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

文字列 S に出てくる文字を1回ずつ集めた文字列 T を作るには、空の文字列 T を用意して S を先頭から1文字ずつ調べ、まだ T に入っていない文字だけを後ろに足していく。もう T に入っている文字は飛ばす。S に出てくる文字がちょうど1回ずつ入っていれば、出力例と並び順が違っても正解になる。
