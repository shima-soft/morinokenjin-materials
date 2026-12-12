#include <bits/stdc++.h>
using namespace std;

int main() {
    int N;
    string S;
    cin >> N >> S;
    int count = 0;
    int best = 0;
    for (int i = 0; i < N; i++) {
        if (S[i] == 'R') {
            count++;
            best = max(best, count);
        } else {
            count = 0;
        }
    }
    cout << best << endl;
}
