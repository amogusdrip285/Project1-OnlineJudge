#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int a, b, c;
    cin >> a >> b >> c;
    vector<vector<int>> dist(a + 1, vector<int>(b + 1, -1));
    queue<pair<int, int>> todo{{{0, 0}}};
    dist[0][0] = 0;
    while (!todo.empty()) {
        auto [x, y] = todo.front();
        todo.pop();
        if (x == c || y == c) {
            cout << dist[x][y] << "\n";
            return 0;
        }
        int right = min(x, b - y), left = min(y, a - x);
        for (auto [u, v] : {pair{a, y}, {x, b}, {0, y}, {x, 0}, {x - right, y + right}, {x + left, y - left}})
            if (dist[u][v] < 0) {
                dist[u][v] = dist[x][y] + 1;
                todo.push({u, v});
            }
    }
    cout << -1 << "\n";
}
