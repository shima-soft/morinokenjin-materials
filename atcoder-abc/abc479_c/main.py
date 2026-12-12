N, W = map(int, input().split())
A = []
B = []
for i in range(N):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)

ans = 0
for mask in range(1 << N):
    taste = 0
    size = 0
    for i in range(N):
        if (mask >> i) & 1:
            taste += A[i]
            size += B[i]
    if size <= W:
        ans = max(ans, taste)
print(ans)
