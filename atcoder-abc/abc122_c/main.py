N, Q = map(int, input().split())
S = input()

cnt = [0] * (N + 1)
for i in range(2, N + 1):
    cnt[i] = cnt[i - 1]
    if S[i - 2:i] == 'AC':
        cnt[i] += 1

for q in range(Q):
    l, r = map(int, input().split())
    print(cnt[r] - cnt[l])
