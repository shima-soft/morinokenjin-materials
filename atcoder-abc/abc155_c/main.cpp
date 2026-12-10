#include <bits/stdc++.h>
using namespace std;

int main() {
  int N;
  cin >> N;
  map<string, int> cnt;
  for (int i = 0; i < N; i++) {
    string S;
    cin >> S;
    cnt[S]++;
  }
  int best = 0;
  for (pair<string, int> p : cnt) {
    best = max(best, p.second);
  }
  for (pair<string, int> p : cnt) {
    if (p.second == best) {
      cout << p.first << endl;
    }
  }
}
