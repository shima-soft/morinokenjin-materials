S1 = input()
S2 = input()

# 2行をつなげて、A と D の位置（0〜3）を調べる
S = S1 + S2
a = S.index("A")
d = S.index("D")

# 左上(0)と右下(3)、右上(1)と左下(2) は斜めなので隣り合わない
if a + d == 3:
    print("No")
else:
    print("Yes")
