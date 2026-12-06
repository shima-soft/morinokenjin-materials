A, B = map(int, input().split())

if B >= 2 * A:
    print(-1)
else:
    total = 0
    bread = A
    count = 0
    while total < B:
        total += bread
        bread = bread / 2
        count += 1
    print(count)
