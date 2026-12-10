N = int(input())
cnt = {}
for i in range(N):
    S = input()
    if S in cnt:
        cnt[S] += 1
    else:
        cnt[S] = 1

best = max(cnt.values())
for name in sorted(cnt):
    if cnt[name] == best:
        print(name)
