MOD = 998244353
N = int(input())
p = list(map(int, input().split()))
v = list(map(int, input().split()))

child = [[] for _ in range(N + 1)]
for i in range(2, N + 1):
    child[p[i - 2]].append(i)

pw = [1] * (N + 1)
for k in range(1, N + 1):
    pw[k] = pw[k - 1] * 2 % MOD

# 頂点番号 1〜N を葉にした木（セグメント木）の節
# lo, hi: 節にある番号の最小と最大  cnt: 個数
# tag: 配り残しの v  w: 境界ペアの LCA
size = N * 20 + 1
L = [0] * size
R = [0] * size
cnt = [0] * size
lo = [0] * size
hi = [0] * size
tag = [0] * size
w = [0] * size
used = 0
u = [0] * (N + 1)


def make(x):
    # 番号 x だけの木（根から葉 x への 1 本道）
    global used
    used += 1
    root = used
    a = root
    s = 1
    e = N
    while True:
        cnt[a] = 1
        lo[a] = x
        hi[a] = x
        if s == e:
            return root
        used += 1
        m = (s + e) // 2
        if x <= m:
            L[a] = used
            e = m
        else:
            R[a] = used
            s = m + 1
        a = used


def push(a):
    c = tag[a]
    l = L[a]
    r = R[a]
    if l:
        tag[l] = (tag[l] + c) % MOD
        if r:
            # 境界ペアの左は、節の中で cnt[l] 番目
            k = c * pw[cnt[l]] % MOD
            u[w[a]] = (u[w[a]] + k) % MOD
            tag[r] = (tag[r] + k) % MOD
    elif r:
        tag[r] = (tag[r] + c) % MOD
    tag[a] = 0


def merge(a, b, i):
    # b を a に混ぜる（同じ位置の節の組を積む）
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        if tag[a]:
            push(a)
        if tag[b]:
            push(b)
        la = L[a]
        ra = R[a]
        lb = L[b]
        rb = R[b]
        # 新しいペアの両端は a と b のどちらか
        left_a = la != 0 and (lb == 0 or hi[la] > hi[lb])
        right_a = ra != 0 and (rb == 0 or lo[ra] < lo[rb])
        if left_a != right_a:
            w[a] = i
        elif not left_a:
            w[a] = w[b]
        cnt[a] += cnt[b]
        lo[a] = min(lo[a], lo[b])
        hi[a] = max(hi[a], hi[b])
        if la == 0:
            L[a] = lb
        elif lb:
            stack.append((la, lb))
        if ra == 0:
            R[a] = rb
        elif rb:
            stack.append((ra, rb))


# 子から先に処理する順番（深さ優先で並べた逆）
order = []
stack = [1]
while stack:
    x = stack.pop()
    order.append(x)
    for c in child[x]:
        stack.append(c)

root = [0] * (N + 1)
for i in reversed(order):
    t = make(i)
    for c in child[i]:
        merge(t, root[c], i)
    tag[t] = (tag[t] + v[i - 1]) % MOD
    root[i] = t

# 残っている v をすべて下まで配る
stack = [root[1]]
while stack:
    a = stack.pop()
    if tag[a]:
        push(a)
    if L[a]:
        stack.append(L[a])
    if R[a]:
        stack.append(R[a])

print("\n".join(map(str, u[1:])))
