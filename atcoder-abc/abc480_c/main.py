N, K, T = map(int, input().split())
A = sorted(map(int, input().split()))

# 時刻 0 に青木君たちが誰も押さないなら、高橋君が押す
ans = 0
if A[0] != 0:
    ans = 1
end = K  # お湯が止まる時刻

for a in A:
    if end >= T or a > T:
        break
    if a > end:
        # お湯が止まる瞬間に押して、時刻 a までお湯を切らさない
        ans += (a - end + K - 1) // K
    end = a + K

if end < T:
    ans += (T - end + K - 1) // K

print(ans)
