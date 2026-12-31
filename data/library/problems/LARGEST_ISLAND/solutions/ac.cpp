#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> map(n);
    for (string& row : map) cin >> row;
    int best = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            if (map[i][j] != '#') continue;
            vector<pair<int, int>> todo{{i, j}};
            map[i][j] = '.';
            int size = 0;
            while (!todo.empty()) {
                auto [x, y] = todo.back();
                todo.pop_back();
                size++;
                for (auto [dx, dy] : {pair{0, 1}, {1, 0}, {0, -1}, {-1, 0}}) {
                    int u = x + dx, v = y + dy;
                    if (u < 0 || v < 0 || u >= n || v >= m || map[u][v] != '#') continue;
                    map[u][v] = '.';
                    todo.push_back({u, v});
                }
            }
            best = max(best, size);
        }
    cout << best << "\n";
}
