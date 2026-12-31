#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> a(n, vector<int>(m)), hard(n, vector<int>(m, INT_MAX));
    for (auto& row : a)
        for (int& x : row) cin >> x;
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> todo;
    hard[0][0] = 0;
    todo.push({0, 0, 0});
    while (!todo.empty()) {
        auto [d, y, x] = todo.top();
        todo.pop();
        if (d != hard[y][x]) continue;
        for (auto [dy, dx] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
            int v = y + dy, u = x + dx;
            if (v < 0 || u < 0 || v == n || u == m) continue;
            int after = max(d, abs(a[v][u] - a[y][x]));
            if (after < hard[v][u]) hard[v][u] = after, todo.push({after, v, u});
        }
    }
    cout << hard[n - 1][m - 1] << "\n";
}
