#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, homes[3];
    cin >> n >> m;
    for (int& home : homes) cin >> home;
    vector<vector<pair<int, ll>>> next(n + 1);
    while (m--) {
        int a, b, w;
        cin >> a >> b >> w;
        next[a].push_back({b, w});
        next[b].push_back({a, w});
    }
    const ll FAR = LLONG_MAX;
    vector<ll> longest(n + 1);
    for (int home : homes) {
        vector<ll> dist(n + 1, FAR);
        priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> todo;
        dist[home] = 0;
        todo.push({0, home});
        while (!todo.empty()) {
            auto [d, x] = todo.top();
            todo.pop();
            if (d != dist[x]) continue;
            for (auto [y, w] : next[x])
                if (d + w < dist[y]) dist[y] = d + w, todo.push({d + w, y});
        }
        for (int x = 1; x <= n; x++) longest[x] = max(longest[x], dist[x]);
    }
    int best = min_element(longest.begin() + 1, longest.end()) - longest.begin();
    if (longest[best] == FAR) cout << "-1\n";
    else cout << best << " " << longest[best] << "\n";
}
