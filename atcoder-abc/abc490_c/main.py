W = int(input())
S1 = input()
S2 = input()
NG = -1
dp = []
for j in range(W + 1):
    dp.append([NG, NG, NG])
dp[0][0] = 0
for j in range(1, W + 1):
    p = dp[j - 1]
    dp[j][0] = max(p)
    if S1[j - 1] == ".":
        dp[j][1] = max(p[0], p[2]) + 1
    if S2[j - 1] == ".":
        dp[j][2] = max(p[0], p[1]) + 1
print(max(dp[W]))
