#include <bits/stdc++.h>
using namespace std;

int main() {
  string S;
  cin >> S;
  string T = "";
  for (char c : S) {
    if (T.find(c) == string::npos) {
      T += c;
    }
  }
  cout << T << endl;
}
