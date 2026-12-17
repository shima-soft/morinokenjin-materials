MOD = 998244353
N = int(input())
M = 2 * N
cnt = [0] * (M + 1)
same = [False] * (M + 1)
pairs = set()
for _ in range(N):
    A, B = map(int, input().split())
    if A == B:
        same[A] = True
    else:
        cnt[A] += 1
        cnt[B] += 1
        pairs.add((min(A, B), max(A, B)))

inv2 = (MOD + 1) // 2
half = [1] * (N + 1)
for k in range(1, N + 1):
    half[k] = half[k - 1] * inv2 % MOD

q = [0] * (M + 1)
for v in range(1, M + 1):
    if not same[v]:
        q[v] = half[cnt[v]]

s1 = 0
s2 = 0
for v in range(1, M + 1):
    p = (1 - q[v]) % MOD
    s1 = (s1 + p) % MOD
    s2 = (s2 + p * p) % MOD

ans = (s1 + s1 * s1 - s2) % MOD
for a, b in pairs:
    ans = (ans - 2 * q[a] * q[b]) % MOD
print(ans)
