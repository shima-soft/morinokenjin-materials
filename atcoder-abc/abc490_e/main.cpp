#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, K;
    cin >> N >> K;
    vector<long long> A(N);
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }
    deque<pair<int, long long>> q;
    long long cnt = 0;
    long long ans = 0;
    for (int i = 0; i < N; i++) {
        while (!q.empty() &&
               q.front().first <= i - K) {
            cnt -= q.front().second;
            q.pop_front();
        }
        while (cnt > A[i]) {
            long long t = cnt - A[i];
            t = min(t, q.front().second);
            q.front().second -= t;
            cnt -= t;
            if (q.front().second == 0) {
                q.pop_front();
            }
        }
        if (cnt < A[i]) {
            long long add = A[i] - cnt;
            q.push_back({i, add});
            cnt += add;
            ans += add;
        }
    }
    cout << ans << endl;
    return 0;
}
