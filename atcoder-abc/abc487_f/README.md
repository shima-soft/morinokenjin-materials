# ABC487 F - Uninchet

- 問題: https://atcoder.jp/contests/abc487/tasks/abc487_f
- 動画: https://youtu.be/I46hiBiVJlg
- 解答コード: [main.py](main.py)・[main.cpp](main.cpp)（入出力例で動作を確認済み）

## この問題のポイント

どの辺も、両はしのどちらかが塗る担当になればよい。d 本を担当する頂点の操作は d ÷ K の切り上げ回。頂点 1 を根にして、葉から順に、親との辺を親に任せるときの最小値 dp0 と、その辺も自分が担当するときの最小値 dp1 を求める。子の dp1 の合計から始め、得（dp1 − dp0）の大きい辺から引き受ける本数を全部試す。根の dp0 が答え
