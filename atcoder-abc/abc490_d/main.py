from collections import deque

N, M, Y = map(int, input().split())
P = list(map(int, input().split()))
G = [[] for _ in range(N + 1)]
for i in range(M):
    U, V, C = map(int, input().split())
    G[U].append((V, C - 1))
    G[V].append((U, C - 1))
ans = -1
for mask in range(1 << 8):
    cost = 0
    for c in range(8):
        if (mask >> c) & 1:
            cost += P[c]
    if cost > Y:
        continue
    dist = [-1] * (N + 1)
    dist[1] = 0
    q = deque([1])
    while q:
        u = q.popleft()
        for v, c in G[u]:
            if (mask >> c) & 1 and dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    d = dist[N]
    if d != -1 and (ans == -1 or d < ans):
        ans = d
print(ans)
