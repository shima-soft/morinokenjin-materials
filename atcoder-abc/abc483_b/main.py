N, Q = map(int, input().split())
K = list(map(int, input().split()))
cards = list(range(1, N + 1))
for k in K:
    top = cards[:k]
    rest = cards[k:]
    top.reverse()
    for i in range(k):
        top[i] = -top[i]
    cards = top + rest
for x in cards:
    print(x)
