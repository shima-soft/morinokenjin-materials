import bisect

N, Q = map(int, input().split())
L = []
R = []
for i in range(N):
    Li, Ri = map(int, input().split())
    L.append(Li)
    R.append(Ri)
L.sort()
R.sort()
for j in range(Q):
    S, E = map(int, input().split())
    left = bisect.bisect_right(R, S)
    right = N - bisect.bisect_left(L, E)
    print(left + right)
