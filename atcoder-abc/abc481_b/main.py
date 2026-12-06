N, K = map(int, input().split())
A = list(map(int, input().split()))

ans = 0

for i in range(N):
    if A[i] == K:
        ans += 1

for i in range(N - 1):
    if min(A[i], A[i + 1]) < K and K < max(A[i], A[i + 1]):
        ans += 1

print(ans)
