#include <bits/stdc++.h>
using namespace std;

int main() {
    int N;
    long long W;
    cin >> N >> W;
    vector<long long> A(N), B(N);
    for (int i = 0; i < N; i++) {
        cin >> A[i] >> B[i];
    }
    long long ans = 0;
    for (int mask = 0; mask < (1 << N); mask++) {
        long long taste = 0;
        long long size = 0;
        for (int i = 0; i < N; i++) {
            if ((mask >> i) & 1) {
                taste += A[i];
                size += B[i];
            }
        }
        if (size <= W) {
            ans = max(ans, taste);
        }
    }
    cout << ans << endl;
}
