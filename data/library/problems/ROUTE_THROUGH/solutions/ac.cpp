#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> next(n + 1), up(17, vector<int>(n + 1, 1));
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> depth(n + 1), order{1};
    for (int i = 0; i < n; i++) {
        int x = order[i];
        for (int y : next[x])
            if (y != up[0][x]) up[0][y] = x, depth[y] = depth[x] + 1, order.push_back(y);
    }
    for (int k = 1; k < 17; k++)
        for (int i = 1; i <= n; i++) up[k][i] = up[k - 1][up[k - 1][i]];
    auto distance = [&](int a, int b) {
        int start = depth[a] + depth[b];
        if (depth[a] < depth[b]) swap(a, b);
        for (int k = 16; k >= 0; k--)
            if (depth[a] - (1 << k) >= depth[b]) a = up[k][a];
        for (int k = 16; k >= 0; k--)
            if (up[k][a] != up[k][b]) a = up[k][a], b = up[k][b];
        return start - 2 * (a == b ? depth[a] : depth[a] - 1);
    };
    while (q--) {
        int a, b, c;
        cin >> a >> b >> c;
        cout << (distance(a, c) + distance(b, c) - distance(a, b)) / 2 << "\n";
    }
}
