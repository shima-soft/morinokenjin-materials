#include <bits/stdc++.h>
using namespace std;

const long long MOD = 998244353;

int main() {
  int N;
  cin >> N;
  int M = 2 * N;
  vector<int> cnt(M + 1, 0);
  vector<bool> same(M + 1, false);
  vector<pair<int, int>> pairs;
  for (int i = 0; i < N; i++) {
    int A, B;
    cin >> A >> B;
    if (A == B) {
      same[A] = true;
    } else {
      cnt[A]++;
      cnt[B]++;
      pairs.push_back({min(A, B), max(A, B)});
    }
  }
  sort(pairs.begin(), pairs.end());
  auto last = unique(pairs.begin(), pairs.end());
  pairs.erase(last, pairs.end());
  long long inv2 = (MOD + 1) / 2;
  vector<long long> half(N + 1, 1);
  for (int k = 1; k <= N; k++) {
    half[k] = half[k - 1] * inv2 % MOD;
  }

  vector<long long> q(M + 1, 0);
  for (int v = 1; v <= M; v++) {
    if (!same[v]) q[v] = half[cnt[v]];
  }

  long long s1 = 0, s2 = 0;
  for (int v = 1; v <= M; v++) {
    long long p = (1 - q[v] + MOD) % MOD;
    s1 = (s1 + p) % MOD;
    s2 = (s2 + p * p) % MOD;
  }

  long long ans = (s1 + s1 * s1 - s2 + MOD) % MOD;
  for (auto [a, b] : pairs) {
    ans = (ans - 2 * q[a] * q[b] % MOD + MOD) % MOD;
  }
  cout << ans << endl;
}
