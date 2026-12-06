N, M = map(int, input().split())
S = []
for i in range(N):
    S.append(input())

for i in range(N):
    if "o" not in S[i]:
        print("Faucet", i + 1)

for j in range(M):
    clogged = True
    for i in range(N):
        if S[i][j] == "o":
            clogged = False
    if clogged:
        print("Drain", j + 1)
