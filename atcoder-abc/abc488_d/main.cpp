#include <bits/stdc++.h>
using namespace std;

int main() {
  int N;
  cin >> N;
  vector<int> to(N);
  for (int i = 0; i < N; i++) {
    cin >> to[i];
    to[i]--;
  }

  vector<int> loop(N, -1), pos(N, 0), state(N, 0);
  vector<int> size;

  for (int s = 0; s < N; s++) {
    if (state[s] != 0) continue;
    vector<int> path;
    int v = s;
    while (state[v] == 0) {
      state[v] = 1;
      path.push_back(v);
      v = to[v];
    }
    if (state[v] == 1) {
      int k = ranges::find(path, v) - path.begin();
      int len = path.size() - k;
      for (int i = 0; i < len; i++) {
        int u = path[k + i];
        loop[u] = size.size();
        pos[u] = i;
        state[u] = 2;
      }
      size.push_back(len);
      path.resize(k);
    }
    for (int j = (int)path.size() - 1; j >= 0; j--) {
      int u = path[j];
      int w = to[u], L = size[loop[w]];
      loop[u] = loop[w];
      pos[u] = (pos[w] - 1 + L) % L;
      state[u] = 2;
    }
  }

  map<pair<int, int>, long long> cnt;
  for (int i = 0; i < N; i++) {
    cnt[{loop[i], pos[i]}]++;
  }
  long long ans = 0;
  for (auto& [key, c] : cnt) {
    ans += c * (c - 1) / 2;
  }
  cout << ans << endl;
}
