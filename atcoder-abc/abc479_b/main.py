N = int(input())
S = input()
count = 0
best = 0
for i in range(N):
    if S[i] == "R":
        count += 1
        best = max(best, count)
    else:
        count = 0
print(best)
