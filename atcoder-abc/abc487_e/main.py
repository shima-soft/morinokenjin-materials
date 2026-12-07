from math import lcm

A, B, K = map(int, input().split())
MOD = 998244353

def first_zero(X):
    r = 0
    for m in range(1, X + 1):
        r = (r * 10 + 9) % X
        if r == 0:
            return m
    return -1

p = first_zero(A)
q = first_zero(B)

if p == -1:
    print(-1)
    exit()

if q == -1:
    t = K
else:
    L = lcm(p, q)
    c = L // p
    if c == 1:
        print(-1)
        exit()
    g = (K - 1) // (c - 1)
    j = (K - 1) % (c - 1) + 1
    t = g * c + j

m = p * t
print((pow(10, m, MOD) - 1) % MOD)
