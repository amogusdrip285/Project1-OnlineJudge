#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    int w = m + 2;
    vector<int> dist((n + 2) * w, -2);
    queue<int> todo;
    for (int y = 1; y <= n; y++)
        for (int x = 1; x <= m; x++) {
            char c;
            cin >> c;
            dist[y * w + x] = -1;
            if (c == 'T') dist[y * w + x] = 0, todo.push(y * w + x);
        }
    while (!todo.empty()) {
        int p = todo.front();
        todo.pop();
        for (int q : {p - 1, p + 1, p - w, p + w})
            if (dist[q] == -1) dist[q] = dist[p] + 1, todo.push(q);
    }
    // Always go on from the safest field that has been reached.
    int start = w + 1, goal = n * w + m, safety = INT_MAX;
    priority_queue<pair<int, int>> reached;
    vector<bool> seen(dist.size());
    reached.push({dist[start], start});
    seen[start] = true;
    while (true) {
        auto [d, p] = reached.top();
        reached.pop();
        safety = min(safety, d);
        if (p == goal) break;
        for (int q : {p - 1, p + 1, p - w, p + w})
            if (dist[q] >= 0 && !seen[q]) seen[q] = true, reached.push({dist[q], q});
    }
    cout << safety << "\n";
}
