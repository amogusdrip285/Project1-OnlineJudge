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
        int a, b, c;
        cin >> a >> b >> c;
        next[a].push_back({b, c});
    }
    vector<array<ll, 2>> dist(n + 1, {LLONG_MAX, LLONG_MAX});
    priority_queue<tuple<ll, int, int>, vector<tuple<ll, int, int>>, greater<>> todo;
    auto reach = [&](ll d, int x, int used) {
        if (d < dist[x][used]) dist[x][used] = d, todo.push({d, x, used});
    };
    reach(0, 1, 0);
    while (!todo.empty()) {
        auto [d, x, used] = todo.top();
        todo.pop();
        if (d > dist[x][used]) continue;
        for (auto [y, c] : next[x]) {
            reach(d + c, y, used);
            if (!used) reach(d + c / 2, y, 1);
        }
    }
    ll best = min(dist[n][0], dist[n][1]);
    cout << (best == LLONG_MAX ? -1 : best) << "\n";
}
