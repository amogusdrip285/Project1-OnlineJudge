#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> board(n);
    for (string& row : board) cin >> row;
    vector<vector<int>> dist(n, vector<int>(m, INT_MAX));
    deque<pair<int, int>> todo{{0, 0}};
    dist[0][0] = 0;
    const string names = "UDLR";
    const int dx[] = {-1, 1, 0, 0}, dy[] = {0, 0, -1, 1};
    while (!todo.empty()) {
        auto [x, y] = todo.front();
        todo.pop_front();
        for (int k = 0; k < 4; k++) {
            int u = x + dx[k], v = y + dy[k], w = board[x][y] != names[k];
            if (u < 0 || v < 0 || u >= n || v >= m || dist[x][y] + w >= dist[u][v]) continue;
            dist[u][v] = dist[x][y] + w;
            if (w) todo.push_back({u, v});
            else todo.push_front({u, v});
        }
    }
    cout << dist[n - 1][m - 1] << "\n";
}
