#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, M, Y;
    cin >> N >> M >> Y;
    vector<int> P(8);
    for (int c = 0; c < 8; c++) {
        cin >> P[c];
    }
    vector<vector<pair<int, int>>> G(N + 1);
    for (int i = 0; i < M; i++) {
        int U, V, C;
        cin >> U >> V >> C;
        G[U].push_back({V, C - 1});
        G[V].push_back({U, C - 1});
    }
    int ans = -1;
    for (int mask = 0; mask < (1 << 8); mask++) {
        int cost = 0;
        for (int c = 0; c < 8; c++) {
            if ((mask >> c) & 1) {
                cost += P[c];
            }
        }
        if (cost > Y) {
            continue;
        }
        vector<int> dist(N + 1, -1);
        dist[1] = 0;
        queue<int> q;
        q.push(1);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (pair<int, int> e : G[u]) {
                int v = e.first;
                int c = e.second;
                bool ok = (mask >> c) & 1;
                if (ok && dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    q.push(v);
                }
            }
        }
        int d = dist[N];
        if (d != -1 && (ans == -1 || d < ans)) {
            ans = d;
        }
    }
    cout << ans << endl;
    return 0;
}
