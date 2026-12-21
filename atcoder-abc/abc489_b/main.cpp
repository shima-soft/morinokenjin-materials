#include <bits/stdc++.h>
using namespace std;

int main() {
  int N, M;
  cin >> N >> M;
  set<pair<int, int>> matches;
  for (int i = 0; i < M; i++) {
    int A, B;
    cin >> A >> B;
    int small = min(A, B);
    int large = max(A, B);
    matches.insert({small, large});
  }
  cout << matches.size() << endl;
}
