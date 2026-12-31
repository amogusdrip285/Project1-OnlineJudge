#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(n + 1), up(17, vector<int>(n + 1, 1));
    vector<pair<int, int>> roads(n - 1);
    for (auto& [a, b] : roads) {
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> depth(n + 1), order{1}, trucks(n + 1);
    for (int i = 0; i < n; i++) {
        int x = order[i];
        for (int y : next[x])
            if (y != up[0][x]) up[0][y] = x, depth[y] = depth[x] + 1, order.push_back(y);
    }
    for (int k = 1; k < 17; k++)
        for (int i = 1; i <= n; i++) up[k][i] = up[k - 1][up[k - 1][i]];
    while (m--) {
        int a, b;
        cin >> a >> b;
        trucks[a]++, trucks[b]++;
        if (depth[a] < depth[b]) swap(a, b);
        for (int k = 16; k >= 0; k--)
            if (depth[a] - (1 << k) >= depth[b]) a = up[k][a];
        for (int k = 16; k >= 0; k--)
            if (up[k][a] != up[k][b]) a = up[k][a], b = up[k][b];
        trucks[a == b ? a : up[0][a]] -= 2;
    }
    for (int i = n - 1; i > 0; i--) trucks[up[0][order[i]]] += trucks[order[i]];
    for (auto [a, b] : roads) cout << trucks[depth[a] > depth[b] ? a : b] << " ";
    cout << "\n";
}
