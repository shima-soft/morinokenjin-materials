#include <bits/stdc++.h>
using namespace std;

int main() {
  int N;
  cin >> N;
  vector<int> A(N);
  vector<int> B(N);
  for (int i = 0; i < N; i++) {
    cin >> A[i];
  }
  for (int i = 0; i < N; i++) {
    cin >> B[i];
  }
  int best = 0;
  for (int k = 0; k < N; k++) {
    int same = 0;
    for (int i = 0; i < N; i++) {
      if (A[i] == B[i]) {
        same++;
      }
    }
    best = max(best, same);
    int last = B[N - 1];
    B.pop_back();
    B.insert(B.begin(), last);
  }
  cout << best << endl;
}
