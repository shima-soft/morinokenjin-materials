#include <bits/stdc++.h>
using namespace std;

int main() {
  int N, Q;
  cin >> N >> Q;
  vector<int> L(N), R(N);
  for (int i = 0; i < N; i++) {
    cin >> L[i] >> R[i];
  }
  sort(L.begin(), L.end());
  sort(R.begin(), R.end());
  for (int j = 0; j < Q; j++) {
    int S, E;
    cin >> S >> E;
    int left = ranges::upper_bound(R, S) - R.begin();
    int right = L.end() - ranges::lower_bound(L, E);
    cout << left + right << "\n";
  }
}
