#include <bits/stdc++.h>
using namespace std;

const long long MOD = 998244353;
int N;
vector<long long> pw, u;
// 頂点番号 1〜N を葉にした木（セグメント木）の節
vector<int> L, R, cnt, lo, hi, w;
vector<long long> tag;

int new_node(int x) {
  L.push_back(0);
  R.push_back(0);
  cnt.push_back(1);
  lo.push_back(x);
  hi.push_back(x);
  w.push_back(0);
  tag.push_back(0);
  return (int)L.size() - 1;
}

// 番号 x だけを持つ木（根から葉 x までの 1 本道）
int make(int x) {
  int root = new_node(x);
  int a = root;
  int s = 1;
  int e = N;
  while (s < e) {
    int m = (s + e) / 2;
    int b = new_node(x);
    if (x <= m) {
      L[a] = b;
      e = m;
    } else {
      R[a] = b;
      s = m + 1;
    }
    a = b;
  }
  return root;
}

void push(int a) {
  long long c = tag[a];
  if (c == 0) {
    return;
  }
  int l = L[a];
  int r = R[a];
  if (l != 0) {
    tag[l] = (tag[l] + c) % MOD;
  }
  if (r != 0) {
    if (l != 0) {
      // 境界ペアの左は、節の中で cnt[l] 番目
      long long k = c * pw[cnt[l]] % MOD;
      u[w[a]] = (u[w[a]] + k) % MOD;
      tag[r] = (tag[r] + k) % MOD;
    } else {
      tag[r] = (tag[r] + c) % MOD;
    }
  }
  tag[a] = 0;
}

int merge(int a, int b, int i) {
  if (a == 0) {
    return b;
  }
  if (b == 0) {
    return a;
  }
  push(a);
  push(b);
  int la = L[a];
  int ra = R[a];
  int lb = L[b];
  int rb = R[b];
  // 新しいペアの両端が、a と b のどちらから来るか
  bool left_a = la && (!lb || hi[la] > hi[lb]);
  bool right_a = ra && (!rb || lo[ra] < lo[rb]);
  if (left_a != right_a) {
    w[a] = i;
  } else if (!left_a) {
    w[a] = w[b];
  }
  L[a] = merge(la, lb, i);
  R[a] = merge(ra, rb, i);
  cnt[a] += cnt[b];
  lo[a] = min(lo[a], lo[b]);
  hi[a] = max(hi[a], hi[b]);
  return a;
}

int main() {
  cin >> N;
  vector<vector<int>> child(N + 1);
  for (int i = 2; i <= N; i++) {
    int p;
    cin >> p;
    child[p].push_back(i);
  }
  vector<long long> v(N + 1);
  for (int i = 1; i <= N; i++) {
    cin >> v[i];
  }
  pw.assign(N + 1, 1);
  for (int k = 1; k <= N; k++) {
    pw[k] = pw[k - 1] * 2 % MOD;
  }
  u.assign(N + 1, 0);
  new_node(0);  // 0 番は「節がない」印

  // 子から先に処理する順番（深さ優先で並べた逆）
  vector<int> order;
  vector<int> stk = {1};
  while (!stk.empty()) {
    int x = stk.back();
    stk.pop_back();
    order.push_back(x);
    for (int c : child[x]) {
      stk.push_back(c);
    }
  }
  vector<int> root(N + 1);
  for (int k = N - 1; k >= 0; k--) {
    int i = order[k];
    int t = make(i);
    for (int c : child[i]) {
      t = merge(t, root[c], i);
    }
    tag[t] = (tag[t] + v[i]) % MOD;
    root[i] = t;
  }

  // 残っている v をすべて下まで配る
  stk = {root[1]};
  while (!stk.empty()) {
    int a = stk.back();
    stk.pop_back();
    push(a);
    if (L[a] != 0) {
      stk.push_back(L[a]);
    }
    if (R[a] != 0) {
      stk.push_back(R[a]);
    }
  }
  for (int i = 1; i <= N; i++) {
    cout << u[i] << "\n";
  }
}
