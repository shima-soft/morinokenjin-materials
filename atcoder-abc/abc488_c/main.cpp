#include <bits/stdc++.h>
using namespace std;

int main() {
  int N;
  cin >> N;
  string S;
  cin >> S;
  int K = count(S.begin(), S.end(), '1');
  int cur = count(S.begin(), S.begin() + K, '1');
  int best = cur;
  for (int i = K; i < N; i++) {
    if (S[i] == '1') {
      cur++;
    }
    if (S[i - K] == '1') {
      cur--;
    }
    best = max(best, cur);
  }
  cout << K - best << endl;
}
