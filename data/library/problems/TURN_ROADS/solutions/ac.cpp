#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> next(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back({b, 0});
        next[b].push_back({a, 1});
    }
    vector<int> dist(n + 1, INT_MAX);
    deque<int> todo{1};
    dist[1] = 0;
    while (!todo.empty()) {
        int x = todo.front();
        todo.pop_front();
        for (auto [y, w] : next[x])
            if (dist[x] + w < dist[y]) {
                dist[y] = dist[x] + w;
                if (w) todo.push_back(y);
                else todo.push_front(y);
            }
    }
    cout << (dist[n] == INT_MAX ? -1 : dist[n]) << "\n";
}
