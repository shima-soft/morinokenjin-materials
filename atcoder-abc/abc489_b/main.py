N, M = map(int, input().split())
matches = set()
for i in range(M):
    A, B = map(int, input().split())
    small = min(A, B)
    large = max(A, B)
    matches.add((small, large))
print(len(matches))
