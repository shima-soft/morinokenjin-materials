N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

if A == B:
    print("Yes")
else:
    l = 0
    while A[l] == B[l]:
        l += 1
    r = N - 1
    while A[r] == B[r]:
        r -= 1
    # A[l] を右へ動かす / A[r] を左へ動かす
    ok = False
    if A[l] == B[r] and A[l + 1:r + 1] == B[l:r]:
        ok = True
    if A[r] == B[l] and A[l:r] == B[l + 1:r + 1]:
        ok = True
    if ok:
        print("Yes")
    else:
        print("No")
