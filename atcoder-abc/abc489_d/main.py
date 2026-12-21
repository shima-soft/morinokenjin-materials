from collections import deque

N = int(input())
A = [0] + list(map(int, input().split()))
wanted = [0] * (N + 1)
for i in range(1, N + 1):
    wanted[A[i]] += 1
q = deque()
for i in range(1, N + 1):
    if wanted[i] == 0:
        q.append(i)
own = 0
while q:
    v = q.popleft()
    own += 1
    w = A[v]
    wanted[w] -= 1
    if wanted[w] == 0:
        q.append(w)
print(N - own)
