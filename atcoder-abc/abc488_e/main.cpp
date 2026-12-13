#include <bits/stdc++.h>
using namespace std;

int main() {
  int N;
  long long K;
  cin >> N >> K;
  vector<long long> A(N);
  for (int i = 0; i < N; i++) {
    cin >> A[i];
  }
  long long lo = ranges::min(A);
  long long hi = ranges::max(A) + 1;
  while (hi - lo > 1) {
    long long mid = (lo + hi) / 2;
    // 平均が mid より小さい区間の数を数える
    vector<long long> S(N + 1, 0);
    for (int i = 0; i < N; i++) {
      S[i + 1] = S[i] + A[i] - mid;
    }
    vector<long long> vals = S;
    ranges::sort(vals);
    map<long long, int> rk;
    int M = 0;
    for (long long v : vals) {
      if (rk.count(v) == 0) {
        M++;
        rk[v] = M;
      }
    }
    vector<int> bit(M + 1, 0);
    long long cnt = 0;
    for (int j = 0; j <= N; j++) {
      int r = rk[S[j]];
      int x = r;
      long long le = 0;
      while (x > 0) {
        le += bit[x];
        x -= x & -x;
      }
      cnt += j - le;
      x = r;
      while (x <= M) {
        bit[x] += 1;
        x += x & -x;
      }
    }
    if (cnt < K) {
      lo = mid;
    } else {
      hi = mid;
    }
  }
  cout << lo << endl;
}
