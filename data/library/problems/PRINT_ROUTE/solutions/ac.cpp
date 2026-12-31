#include <bits/stdc++.h>
using namespace std;
using ll = long long;

using Cost = pair<ll, int>;  // length, number of roads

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
        next[b].push_back({a, w});
    }
    vector<Cost> dist(n + 1, {LLONG_MAX / 2, 0});
    priority_queue<pair<Cost, int>, vector<pair<Cost, int>>, greater<>> todo;
    dist[n] = {0, 0};
    todo.push({dist[n], n});
    while (!todo.empty()) {
        auto [d, x] = todo.top();
        todo.pop();
        if (d != dist[x]) continue;
        for (auto [y, w] : next[x]) {
            Cost c{d.first + w, d.second + 1};
            if (c < dist[y]) dist[y] = c, todo.push({c, y});
        }
    }
    if (dist[1].first == LLONG_MAX / 2) {
        cout << "-1\n";
        return 0;
    }
    cout << dist[1].first << "\n1";
    for (int x = 1; x != n;) {
        int best = n + 1;
        for (auto [y, w] : next[x])
            if (Cost{dist[y].first + w, dist[y].second + 1} == dist[x]) best = min(best, y);
        cout << " " << best;
        x = best;
    }
    cout << "\n";
}
