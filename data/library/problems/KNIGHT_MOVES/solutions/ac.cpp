#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, a, b, c, d;
    cin >> n >> a >> b >> c >> d;
    vector<vector<int>> dist(n + 1, vector<int>(n + 1, -1));
    queue<pair<int, int>> todo{{{a, b}}};
    dist[a][b] = 0;
    while (!todo.empty()) {
        auto [x, y] = todo.front();
        todo.pop();
        for (int dx : {-2, -1, 1, 2})
            for (int dy : {-(3 - abs(dx)), 3 - abs(dx)}) {
                int u = x + dx, v = y + dy;
                if (u < 1 || v < 1 || u > n || v > n || dist[u][v] >= 0) continue;
                dist[u][v] = dist[x][y] + 1;
                todo.push({u, v});
            }
    }
    cout << dist[c][d] << "\n";
}
