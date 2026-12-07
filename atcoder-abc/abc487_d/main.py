N, M = map(int, input().split())
S = []
for i in range(N):
    r, c = map(int, input().split())
    S.append((r, c))
T = []
for i in range(M):
    r, c = map(int, input().split())
    T.append((r, c))

s_first = min(S)
t_first = min(T)
s_last = max(S)
t_last = max(T)

kr1 = t_first[0] - s_first[0]
kc1 = t_first[1] - s_first[1]
kr2 = t_last[0] - s_last[0]
kc2 = t_last[1] - s_last[1]

black = set()
for r, c in S:
    black.add((r + kr1, c + kc1))
    black.add((r + kr2, c + kc2))

if black == set(T):
    print(2)
    print(kr1, kc1)
    print(kr2, kc2)
else:
    print(-1)
