#include <bits/stdc++.h>
using namespace std;

int size_;
vector<int> bit;

void add(int p) {
  for (p++; p <= size_; p += p & -p) {
    bit[p]++;
  }
}

// 終わりが p 未満の点の数
int count_below(int p) {
  int s = 0;
  for (; p > 0; p -= p & -p) {
    s += bit[p];
  }
  return s;
}

int main() {
  int N, M;
  cin >> N >> M;
  vector<int> S(N), L(N);
  for (int i = 0; i < N; i++) {
    cin >> S[i] >> L[i];
    S[i]--;
  }
  vector<vector<int>> ends_at(2 * M);
  vector<vector<int>> asks_at(2 * M);
  for (int j = 0; j < N; j++) {
    ends_at[S[j]].push_back(S[j] + L[j]);
    ends_at[S[j] + M].push_back(S[j] + L[j] + M);
    asks_at[S[j] + L[j]].push_back(S[j] + M);
  }
  size_ = 3 * M;
  bit.assign(size_ + 1, 0);
  long long added = 0;
  long long total = 0;
  for (int x = 0; x < 2 * M; x++) {
    for (int e : ends_at[x]) {
      add(e);
      added++;
    }
    for (int Y : asks_at[x]) {
      total += added - count_below(Y);
    }
  }
  cout << total / 2 << endl;
}
