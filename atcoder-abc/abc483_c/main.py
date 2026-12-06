N, M = map(int, input().split())
votes = [0] * (N + 1)
second = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    votes[a] += 1
    second[a].append(b)
order = []
for x in range(1, N + 1):
    order.append((-votes[x], x))
order.sort()
for k in range(1, N + 1):
    cnt = {}
    for b in second[k]:
        cnt[b] = cnt.get(b, 0) + 1
    best = (1, 0)
    for x in cnt:
        total = votes[x] + cnt[x]
        best = min(best, (-total, x))
    for _, x in order:
        if x != k and x not in cnt:
            best = min(best, (-votes[x], x))
            break
    print(best[1])
