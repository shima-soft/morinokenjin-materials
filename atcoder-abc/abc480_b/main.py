N, M = map(int, input().split())
S = []
for i in range(N):
    S.append(input())

ans = [0] * N
for j in range(M):
    T = input()
    if T in S:
        ans[S.index(T)] += 1
        continue
    count = 0
    for i in range(N):
        if len(S[i]) == len(T):
            diff = 0
            for k in range(len(T)):
                if S[i][k] != T[k]:
                    diff += 1
            if diff == 1:
                count += 1
                last = i
    if count == 1:
        ans[last] += 1

for i in range(N):
    print(ans[i])
