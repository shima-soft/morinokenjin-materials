#include <bits/stdc++.h>
using namespace std;

int main() {
  int N, Y;
  cin >> N >> Y;
  vector<int> ans = {-1, -1, -1};
  for (int x = 0; x <= N; x++) {
    for (int y = 0; y <= N - x; y++) {
      int z = N - x - y;
      if (10000 * x + 5000 * y + 1000 * z == Y) {
        ans = {x, y, z};
      }
    }
  }
  cout << ans[0] << " " << ans[1] << " "
       << ans[2] << endl;
}
