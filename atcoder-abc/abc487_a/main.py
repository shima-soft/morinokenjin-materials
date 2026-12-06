A, B = map(int, input().split())

A_cm = A * 2.54
if A_cm > B:
    print("A")
else:
    print("B")
