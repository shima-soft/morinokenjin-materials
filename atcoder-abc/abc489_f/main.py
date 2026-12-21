S = input()
K, W = map(int, input().split())

# T_k の長さ・向きごとの F の数・回る量
length = [1]
cnt = [[1, 0, 0, 0, 0, 0]]
turn = [0]
for k in range(K):
    ln = 0
    c = [0] * 6
    r = 0
    for ch in S:
        if ch == "F":
            ln += length[k]
            for d in range(6):
                c[(d + r) % 6] += cnt[k][d]
            r = (r + turn[k]) % 6
        elif ch == "L":
            ln += 1
            r = (r + 1) % 6
        else:
            ln += 1
            r = (r + 5) % 6
    length.append(min(ln, W + 1))
    cnt.append(c)
    turn.append(r)

# T_K の先頭 W 文字にある F を、向きごとに数える
total = [0] * 6
r = 0
rest = W
k = K
while rest > 0:
    if k == 0:
        total[r] += 1
        rest -= 1
        break
    for ch in S:
        if ch == "F" and length[k - 1] > rest:
            break
        if ch == "F":
            for d in range(6):
                total[(d + r) % 6] += cnt[k - 1][d]
            r = (r + turn[k - 1]) % 6
            rest -= length[k - 1]
        elif ch == "L":
            rest -= 1
            r = (r + 1) % 6
        else:
            rest -= 1
            r = (r + 5) % 6
        if rest == 0:
            break
    k -= 1

kept = 0
for a in (0, 1):
    # 三角形を t 個作り、残りは向かい合う 2 本で消す
    up = min(total[a], total[a + 2], total[a + 4])
    cand = [0, up]
    for d in (a, a + 2, a + 4):
        t = total[d] - total[(d + 3) % 6]
        cand.append(max(0, min(up, t)))
    for t in cand:
        v = 3 * t
        for x in (a, a + 2, a + 4):
            v += 2 * min(total[x] - t, total[(x + 3) % 6])
        kept = max(kept, v)
print(sum(total) - kept)
