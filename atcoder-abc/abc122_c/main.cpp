#include <bits/stdc++.h>
using namespace std;

int main() {
  int N, Q;
  cin >> N >> Q;
  string S;
  cin >> S;
  vector<int> cnt(N + 1, 0);
  for (int i = 2; i <= N; i++) {
    cnt[i] = cnt[i - 1];
    if (S[i - 2] == 'A' && S[i - 1] == 'C') {
      cnt[i]++;
    }
  }
  for (int q = 0; q < Q; q++) {
    int l, r;
    cin >> l >> r;
    cout << cnt[r] - cnt[l] << endl;
  }
}
