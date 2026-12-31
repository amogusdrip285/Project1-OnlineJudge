#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, longest = 0;
    cin >> n >> m;
    vector<string> a(n);
    for (string& row : a) cin >> row;
    vector<vector<int>> dist(n, vector<int>(m, INT_MAX));
    deque<pair<int, int>> todo{{0, 0}};
    dist[0][0] = 0;
    while (!todo.empty()) {
        auto [y, x] = todo.front();
        todo.pop_front();
        longest = max(longest, dist[y][x]);
        for (auto [dy, dx] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
            int v = y + dy, u = x + dx;
            if (v < 0 || u < 0 || v == n || u == m) continue;
            int d = dist[y][x] + (a[v][u] != a[y][x]);
            if (d >= dist[v][u]) continue;
            dist[v][u] = d;
            if (d == dist[y][x]) todo.push_front({v, u});
            else todo.push_back({v, u});
        }
    }
    cout << longest << "\n";
}
