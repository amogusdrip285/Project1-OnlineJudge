#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> house(n);
    for (string& row : house) cin >> row;
    auto search = [&](char from, const vector<vector<int>>* limit) {
        vector<vector<int>> time(n, vector<int>(m, INT_MAX));
        queue<pair<int, int>> todo;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (house[i][j] == from) time[i][j] = 0, todo.push({i, j});
        while (!todo.empty()) {
            auto [x, y] = todo.front();
            todo.pop();
            for (auto [dx, dy] : {pair{0, 1}, {1, 0}, {0, -1}, {-1, 0}}) {
                int u = x + dx, v = y + dy, t = time[x][y] + 1;
                if (u < 0 || v < 0 || u >= n || v >= m || house[u][v] == '#') continue;
                if (time[u][v] != INT_MAX || (limit && t >= (*limit)[u][v])) continue;
                time[u][v] = t;
                todo.push({u, v});
            }
        }
        return time;
    };
    auto fire = search('F', nullptr), me = search('A', &fire);
    int best = INT_MAX;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            if ((i == 0 || j == 0 || i == n - 1 || j == m - 1) && me[i][j] != INT_MAX) best = min(best, me[i][j] + 1);
    cout << (best == INT_MAX ? -1 : best) << "\n";
}
