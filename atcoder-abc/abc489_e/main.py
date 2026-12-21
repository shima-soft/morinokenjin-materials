N, M = map(int, input().split())
S = []
L = []
for i in range(N):
    Si, Li = map(int, input().split())
    S.append(Si - 1)
    L.append(Li)

# 点 (始まり, 終わり) を、始まりの位置ごとに分けておく（1 周ずらした分も）
ends_at = [[] for _ in range(2 * M)]
for j in range(N):
    ends_at[S[j]].append(S[j] + L[j])
    ends_at[S[j] + M].append(S[j] + L[j] + M)
# 問い: 始まりが X 以下で、終わりが Y 以上の点の数
asks_at = [[] for _ in range(2 * M)]
for i in range(N):
    asks_at[S[i] + L[i]].append(S[i] + M)

size = 3 * M
bit = [0] * (size + 1)

def add(p):
    p += 1
    while p <= size:
        bit[p] += 1
        p += p & -p

def count_below(p):  # 終わりが p 未満の点の数
    s = 0
    while p > 0:
        s += bit[p]
        p -= p & -p
    return s

added = 0
total = 0
for x in range(2 * M):
    for e in ends_at[x]:
        add(e)
        added += 1
    for Y in asks_at[x]:
        total += added - count_below(Y)
print(total // 2)
