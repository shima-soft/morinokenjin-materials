from collections import deque

N = int(input())
A = []
for i in range(N):
    A.append(list(map(int, input().split())))

dist = []
for i in range(N):
    dist.append([-1] * N)
dist[0][0] = 1
q = deque()
q.append((0, 0))

while q:
    i, j = q.popleft()
    for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        ni = i + di
        nj = j + dj
        if ni < 0 or ni >= N or nj < 0 or nj >= N:
            continue
        if dist[ni][nj] != -1:
            continue
        if (ni + nj) % 2 == 1:
            ok = A[ni][nj] < A[i][j]
        else:
            ok = A[ni][nj] > A[i][j]
        if ok:
            dist[ni][nj] = dist[i][j] + 1
            q.append((ni, nj))

print(dist[N - 1][N - 1])
