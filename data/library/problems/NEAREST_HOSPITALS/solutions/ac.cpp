#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    const ll FAR = LLONG_MAX / 4;
    vector<ll> dist(n + 1, FAR);
    vector<int> from(n + 1);
    priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> todo;
    while (k--) {
        int x;
        cin >> x;
        dist[x] = 0, from[x] = x;
        todo.push({0, x});
    }
    vector<vector<pair<int, int>>> next(n + 1);
    vector<array<int, 3>> roads(m);
    for (auto& [a, b, w] : roads) {
        cin >> a >> b >> w;
        next[a].push_back({b, w});
        next[b].push_back({a, w});
    }
    while (!todo.empty()) {
        auto [d, x] = todo.top();
        todo.pop();
        if (d != dist[x]) continue;
        for (auto [y, w] : next[x])
            if (d + w < dist[y]) dist[y] = d + w, from[y] = from[x], todo.push({d + w, y});
    }
    ll best = FAR;
    for (auto [a, b, w] : roads)
        if (from[a] != from[b]) best = min(best, dist[a] + dist[b] + w);
    cout << (best >= FAR ? -1 : best) << "\n";
}
