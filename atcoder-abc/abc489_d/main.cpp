#include <bits/stdc++.h>
using namespace std;

int main() {
  int N;
  cin >> N;
  vector<int> A(N + 1);
  for (int i = 1; i <= N; i++) {
    cin >> A[i];
  }
  vector<int> wanted(N + 1, 0);
  for (int i = 1; i <= N; i++) {
    wanted[A[i]]++;
  }
  queue<int> q;
  for (int i = 1; i <= N; i++) {
    if (wanted[i] == 0) {
      q.push(i);
    }
  }
  int own = 0;
  while (!q.empty()) {
    int v = q.front();
    q.pop();
    own++;
    int w = A[v];
    wanted[w]--;
    if (wanted[w] == 0) {
      q.push(w);
    }
  }
  cout << N - own << endl;
}
