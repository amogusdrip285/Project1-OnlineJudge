#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(n + 1);
    vector<pair<int, int>> matches(m);
    vector<int> waits(n + 1), order;
    for (auto& [a, b] : matches) {
        cin >> a >> b;
        next[a].push_back(b);
        waits[b]++;
    }
    for (int i = 1; i <= n; i++)
        if (waits[i] == 0) order.push_back(i);
    for (size_t i = 0; i < order.size(); i++)
        for (int y : next[order[i]])
            if (--waits[y] == 0) order.push_back(y);
    vector<int> rank(n + 1);
    for (int i = 0; i < n; i++) rank[order[i]] = i;
    vector<bool> met(n);
    int missing = n - 1;
    for (int i = 0; i < m; i++) {
        auto [a, b] = matches[i];
        if (rank[b] != rank[a] + 1 || met[rank[a]]) continue;
        met[rank[a]] = true;
        if (--missing == 0) {
            cout << i + 1 << "\n";
            return 0;
        }
    }
    cout << "-1\n";
}
