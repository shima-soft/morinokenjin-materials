S = input()
T = ""
for c in S:
    if c not in T:
        T = T + c
print(T)
