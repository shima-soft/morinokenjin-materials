N = int(input())
S = input()
K = S.count("1")
cur = S[:K].count("1")
best = cur
for i in range(K, N):
    if S[i] == "1":
        cur += 1
    if S[i - K] == "1":
        cur -= 1
    best = max(best, cur)
print(K - best)
