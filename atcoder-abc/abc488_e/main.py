N, K = map(int, input().split())
A = list(map(int, input().split()))

lo = min(A)
hi = max(A) + 1
while hi - lo > 1:
    mid = (lo + hi) // 2
    # 平均が mid より小さい区間の数を数える
    S = [0] * (N + 1)
    for i in range(N):
        S[i + 1] = S[i] + A[i] - mid
    vals = sorted(S)
    rk = {}
    M = 0
    for v in vals:
        if v not in rk:
            M += 1
            rk[v] = M
    bit = [0] * (M + 1)
    cnt = 0
    for j in range(N + 1):
        r = rk[S[j]]
        x = r
        le = 0
        while x > 0:
            le += bit[x]
            x -= x & -x
        cnt += j - le
        x = r
        while x <= M:
            bit[x] += 1
            x += x & -x
    if cnt < K:
        lo = mid
    else:
        hi = mid
print(lo)
