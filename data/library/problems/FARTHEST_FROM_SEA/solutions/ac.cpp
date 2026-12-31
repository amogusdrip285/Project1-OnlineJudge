#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, last = 0;
    cin >> n >> m;
    vector<vector<int>> dist(n, vector<int>(m, -1));
    queue<pair<int, int>> todo;
    for (int i = 0; i < n; i++) {
        string row;
        cin >> row;
        for (int j = 0; j < m; j++)
            if (row[j] == '.') dist[i][j] = 0, todo.push({i, j});
    }
    while (!todo.empty()) {
        auto [x, y] = todo.front();
        todo.pop();
        last = dist[x][y];
        for (auto [dx, dy] : {pair{0, 1}, {1, 0}, {0, -1}, {-1, 0}}) {
            int u = x + dx, v = y + dy;
            if (u < 0 || v < 0 || u >= n || v >= m || dist[u][v] >= 0) continue;
            dist[u][v] = last + 1;
            todo.push({u, v});
        }
    }
    cout << last << "\n";
}
