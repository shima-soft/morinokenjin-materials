N, M = map(int, input().split())
A = list(map(int, input().split()))

for i in range(M):
    X, Y = map(int, input().split())
    A.remove(X)
    A.append(Y)

A.sort()
print(*A)
