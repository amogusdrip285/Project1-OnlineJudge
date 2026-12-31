#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    int w = m + 2, first = -1;
    string a((n + 2) * w, 'x');
    for (int y = 1; y <= n; y++)
        for (int x = 1; x <= m; x++) {
            cin >> a[y * w + x];
            if (a[y * w + x] == '#') first = y * w + x;
        }
    vector<int> island{first}, dist(a.size(), -1);
    dist[first] = 0;
    for (size_t i = 0; i < island.size(); i++)
        for (int step : {1, -1, w, -w}) {
            int q = island[i] + step;
            if (a[q] == '#' && dist[q] == -1) dist[q] = 0, island.push_back(q);
        }
    queue<int> todo;
    for (int p : island) todo.push(p);
    while (true) {
        int p = todo.front();
        todo.pop();
        for (int q : {p + 1, p - 1, p + w, p - w}) {
            if (a[q] == 'x' || dist[q] != -1) continue;
            if (a[q] == '#') {
                cout << dist[p] << "\n";
                return 0;
            }
            dist[q] = dist[p] + 1;
            todo.push(q);
        }
    }
}
