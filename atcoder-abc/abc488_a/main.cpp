#include <bits/stdc++.h>
using namespace std;

int main() {
  string S, T, U;
  cin >> S >> T >> U;
  bool first = (U[0] == S[0] || U[0] == S[1]);
  bool second = (U[1] == T[0] || U[1] == T[1]);
  if (first && second) {
    cout << "Yes" << endl;
  } else {
    cout << "No" << endl;
  }
}
