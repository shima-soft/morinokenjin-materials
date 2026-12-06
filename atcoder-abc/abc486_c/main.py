N, K = map(int, input().split())
S = input()

ans = 0
for i in range(N):
    if S[i] == "o":
        if i < K:
            ans += 1
        elif S[i - K] != "o":
            ans += 1

print(ans)
