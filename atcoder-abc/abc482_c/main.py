from bisect import bisect_left, bisect_right

H, W, N, Q = map(int, input().split())
rows = []
cols = []
for _ in range(N):
    r, c = map(int, input().split())
    rows.append(r)
    cols.append(c)
rows.sort()
cols.sort()
for _ in range(Q):
    t, x, y = map(int, input().split())
    if t == 1:
        A = rows
    else:
        A = cols
    print(bisect_right(A, y) - bisect_left(A, x))
