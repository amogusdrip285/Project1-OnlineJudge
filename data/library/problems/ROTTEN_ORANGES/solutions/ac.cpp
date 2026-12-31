#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, fresh = 0, minutes = 0;
    cin >> n >> m;
    vector<string> a(n);
    queue<array<int, 3>> todo;
    for (int y = 0; y < n; y++) {
        cin >> a[y];
        for (int x = 0; x < m; x++) {
            if (a[y][x] == 'R') todo.push({y, x, 0});
            fresh += a[y][x] == 'F';
        }
    }
    while (!todo.empty()) {
        auto [y, x, time] = todo.front();
        todo.pop();
        minutes = time;
        for (auto [dy, dx] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
            int v = y + dy, u = x + dx;
            if (v < 0 || u < 0 || v == n || u == m || a[v][u] != 'F') continue;
            a[v][u] = 'R';
            fresh--;
            todo.push({v, u, time + 1});
        }
    }
    cout << (fresh > 0 ? -1 : minutes) << "\n";
}
