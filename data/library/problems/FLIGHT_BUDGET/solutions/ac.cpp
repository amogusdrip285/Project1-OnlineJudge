#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<array<int, 3>>> next(n + 1);
    while (m--) {
        int a, b, t, c;
        cin >> a >> b >> t >> c;
        next[a].push_back({b, t, c});
    }
    const int FAR = INT_MAX;
    vector<vector<int>> dist(n + 1, vector<int>(k + 1, FAR));
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> todo;
    dist[1][k] = 0;
    todo.push({0, 1, k});
    while (!todo.empty()) {
        auto [d, x, coins] = todo.top();
        todo.pop();
        if (x == n) {
            cout << d << "\n";
            return 0;
        }
        if (d != dist[x][coins]) continue;
        for (auto [y, t, c] : next[x])
            if (c <= coins && d + t < dist[y][coins - c]) {
                dist[y][coins - c] = d + t;
                todo.push({d + t, y, coins - c});
            }
    }
    cout << "-1\n";
}
