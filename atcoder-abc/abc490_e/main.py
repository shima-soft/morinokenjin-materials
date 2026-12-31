from collections import deque

N, K = map(int, input().split())
A = list(map(int, input().split()))
q = deque()
cnt = 0
ans = 0
for i in range(N):
    while q and q[0][0] <= i - K:
        cnt -= q[0][1]
        q.popleft()
    while cnt > A[i]:
        t = min(cnt - A[i], q[0][1])
        q[0][1] -= t
        cnt -= t
        if q[0][1] == 0:
            q.popleft()
    if cnt < A[i]:
        add = A[i] - cnt
        q.append([i, add])
        cnt += add
        ans += add
print(ans)
