from collections import Counter

N = int(input())
P = list(map(int, input().split()))
to = [p - 1 for p in P]

loop = [-1] * N
pos = [0] * N
size = []
state = [0] * N

for s in range(N):
    if state[s] != 0:
        continue
    path = []
    v = s
    while state[v] == 0:
        state[v] = 1
        path.append(v)
        v = to[v]
    if state[v] == 1:
        k = path.index(v)
        cycle = path[k:]
        for i in range(len(cycle)):
            loop[cycle[i]] = len(size)
            pos[cycle[i]] = i
            state[cycle[i]] = 2
        size.append(len(cycle))
        path = path[:k]
    for u in reversed(path):
        w = to[u]
        loop[u] = loop[w]
        pos[u] = (pos[w] - 1) % size[loop[w]]
        state[u] = 2

cnt = Counter(zip(loop, pos))
ans = 0
for c in cnt.values():
    ans += c * (c - 1) // 2
print(ans)
