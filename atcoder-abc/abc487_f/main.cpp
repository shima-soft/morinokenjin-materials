#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, K;
    cin >> N >> K;
    vector<vector<int>> G(N + 1);
    for (int i = 0; i < N - 1; i++) {
        int U, V;
        cin >> U >> V;
        G[U].push_back(V);
        G[V].push_back(U);
    }
    vector<long long> C(N + 1);
    for (int v = 1; v <= N; v++) {
        cin >> C[v];
    }

    vector<int> parent(N + 1, 0);
    vector<int> order;
    vector<int> stack = {1};
    while (!stack.empty()) {
        int v = stack.back();
        stack.pop_back();
        order.push_back(v);
        for (int w : G[v]) {
            if (w != parent[v]) {
                parent[w] = v;
                stack.push_back(w);
            }
        }
    }

    vector<long long> dp0(N + 1, 0);
    vector<long long> dp1(N + 1, 0);
    for (int i = N - 1; i >= 0; i--) {
        int v = order[i];
        long long s = 0;
        vector<long long> save;
        for (int w : G[v]) {
            if (w != parent[v]) {
                s += dp1[w];
                save.push_back(dp1[w] - dp0[w]);
            }
        }
        sort(save.rbegin(), save.rend());
        dp0[v] = s;
        dp1[v] = s + C[v];
        for (int t = 1; t <= save.size(); t++) {
            s -= save[t - 1];
            long long n0 = (t + K - 1) / K;
            long long n1 = (t + K) / K;
            dp0[v] = min(dp0[v], s + C[v] * n0);
            dp1[v] = min(dp1[v], s + C[v] * n1);
        }
    }

    cout << dp0[1] << endl;
}
