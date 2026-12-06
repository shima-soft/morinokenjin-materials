N = int(input())
A = list(map(int, input().split()))

cnt = [0] * (N + 1)
ans = 1
for i in range(N):
    if i == 0 or A[i] != A[i - 1]:
        ans += i - cnt[A[i]]
    cnt[A[i]] += 1
print(ans)
