N, K = map(int, input().split())
G = [[] for _ in range(N + 1)]
for i in range(N - 1):
    U, V = map(int, input().split())
    G[U].append(V)
    G[V].append(U)
C = [0] + list(map(int, input().split()))

parent = [0] * (N + 1)
order = []
stack = [1]
while stack:
    v = stack.pop()
    order.append(v)
    for w in G[v]:
        if w != parent[v]:
            parent[w] = v
            stack.append(w)

dp0 = [0] * (N + 1)
dp1 = [0] * (N + 1)
for v in reversed(order):
    s = 0
    save = []
    for w in G[v]:
        if w != parent[v]:
            s += dp1[w]
            save.append(dp1[w] - dp0[w])
    save.sort(reverse=True)
    dp0[v] = s
    dp1[v] = s + C[v]
    for t in range(1, len(save) + 1):
        s -= save[t - 1]
        n0 = (t + K - 1) // K
        n1 = (t + K) // K
        dp0[v] = min(dp0[v], s + C[v] * n0)
        dp1[v] = min(dp1[v], s + C[v] * n1)

print(dp0[1])
