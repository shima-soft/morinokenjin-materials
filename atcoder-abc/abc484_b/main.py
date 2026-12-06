K = int(input())
A = list(map(int, input().split()))
has_nine = False
for a in A:
    if a == 9:
        has_nine = True
if has_nine == False:
    print(-1)
else:
    ans = 10
    for a in A:
        if a < ans:
            ans = a
    print(ans)
