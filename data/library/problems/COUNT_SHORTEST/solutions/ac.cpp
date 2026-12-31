#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> next(n + 1);
    while (m--) {
        int a, b, w;
        cin >> a >> b >> w;
        next[a].push_back({b, w});
    }
    vector<ll> dist(n + 1, LLONG_MAX), ways(n + 1);
    priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> todo;
    dist[1] = 0, ways[1] = 1;
    todo.push({0, 1});
    while (!todo.empty()) {
        auto [d, x] = todo.top();
        todo.pop();
        if (d > dist[x]) continue;
        for (auto [y, w] : next[x]) {
            if (d + w < dist[y]) {
                dist[y] = d + w;
                ways[y] = 0;
                todo.push({d + w, y});
            }
            if (d + w == dist[y]) ways[y] = (ways[y] + ways[x]) % 1000000007;
        }
    }
    if (dist[n] == LLONG_MAX) cout << "-1\n";
    else cout << dist[n] << " " << ways[n] << "\n";
}
