N = int(input())
C = list(map(int, input().split()))
INF = 10**9

left = [INF] * N
for i in range(1, N):
    if C[i] != C[i - 1]:
        left[i] = 1
    else:
        left[i] = left[i - 1] + 1

right = [INF] * N
for i in range(N - 2, -1, -1):
    if C[i] != C[i + 1]:
        right[i] = 1
    else:
        right[i] = right[i + 1] + 1

ans = []
for i in range(N):
    ans.append(min(left[i], right[i]))
print(*ans)
