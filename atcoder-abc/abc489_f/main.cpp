#include <bits/stdc++.h>
using namespace std;

int main() {
  string S;
  int K;
  long long W;
  cin >> S >> K >> W;
  long long cap = W + 1;
  vector<long long> length(K + 1);
  vector<vector<long long>> cnt(K + 1);
  vector<int> turn(K + 1);
  length[0] = 1;
  cnt[0] = {1, 0, 0, 0, 0, 0};
  turn[0] = 0;
  for (int k = 0; k < K; k++) {
    long long ln = 0;
    vector<long long> c(6, 0);
    int r = 0;
    for (char ch : S) {
      if (ch == 'F') {
        ln = min(ln + length[k], cap);
        for (int d = 0; d < 6; d++) {
          int to = (d + r) % 6;
          c[to] = min(c[to] + cnt[k][d], cap);
        }
        r = (r + turn[k]) % 6;
      } else if (ch == 'L') {
        ln = min(ln + 1, cap);
        r = (r + 1) % 6;
      } else {
        ln = min(ln + 1, cap);
        r = (r + 5) % 6;
      }
    }
    length[k + 1] = ln;
    cnt[k + 1] = c;
    turn[k + 1] = r;
  }

  vector<long long> total(6, 0);
  int r = 0;
  long long rest = W;
  int k = K;
  while (rest > 0) {
    if (k == 0) {
      total[r]++;
      rest--;
      break;
    }
    for (char ch : S) {
      if (ch == 'F' && length[k - 1] > rest) {
        break;
      }
      if (ch == 'F') {
        for (int d = 0; d < 6; d++) {
          total[(d + r) % 6] += cnt[k - 1][d];
        }
        r = (r + turn[k - 1]) % 6;
        rest -= length[k - 1];
      } else if (ch == 'L') {
        rest--;
        r = (r + 1) % 6;
      } else {
        rest--;
        r = (r + 5) % 6;
      }
      if (rest == 0) {
        break;
      }
    }
    k--;
  }

  long long sum = 0;
  for (int d = 0; d < 6; d++) {
    sum += total[d];
  }
  long long kept = 0;
  for (int a = 0; a < 2; a++) {
    long long up = total[a];
    up = min(up, total[a + 2]);
    up = min(up, total[a + 4]);
    vector<long long> cand = {0, up};
    for (int d = a; d < 6; d += 2) {
      long long y = total[(d + 3) % 6];
      long long t = total[d] - y;
      cand.push_back(max(0LL, min(up, t)));
    }
    for (long long t : cand) {
      long long v = 3 * t;
      for (int x = a; x < 6; x += 2) {
        long long y = total[(x + 3) % 6];
        v += 2 * min(total[x] - t, y);
      }
      kept = max(kept, v);
    }
  }
  cout << sum - kept << endl;
}
