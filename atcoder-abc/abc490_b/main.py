N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
best = 0
for k in range(N):
    same = 0
    for i in range(N):
        if A[i] == B[i]:
            same += 1
    best = max(best, same)
    last = B.pop()
    B.insert(0, last)
print(best)
