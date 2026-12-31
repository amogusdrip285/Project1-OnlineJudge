#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<pair<int, int>>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b, w;
        cin >> a >> b >> w;
        next[a].push_back({b, w});
        next[b].push_back({a, w});
    }
    vector<ll> dist(n + 1, -1);
    vector<int> todo{1};
    dist[1] = 0;
    while (!todo.empty()) {
        int x = todo.back();
        todo.pop_back();
        for (auto [y, w] : next[x])
            if (dist[y] < 0) dist[y] = dist[x] + w, todo.push_back(y);
    }
    int best = max_element(dist.begin(), dist.end()) - dist.begin();
    cout << dist[best] << " " << best << "\n";
}
