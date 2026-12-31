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
    auto climb = [&](int x, int steps) {
        for (int k = 0; k < 17; k++)
            if (steps >> k & 1) x = up[k][x];
        return x;
    };
    while (q--) {
        int a, b, k;
        cin >> a >> b >> k;
        int x = a, y = b;
        if (depth[x] > depth[y]) x = climb(x, depth[x] - depth[y]);
        else y = climb(y, depth[y] - depth[x]);
        for (int j = 16; j >= 0; j--)
            if (up[j][x] != up[j][y]) x = up[j][x], y = up[j][y];
        int top = depth[x == y ? x : up[0][x]];
        int first = depth[a] - top, total = first + depth[b] - top;
        k--;
        if (k > total) cout << "-1\n";
        else cout << (k <= first ? climb(a, k) : climb(b, total - k)) << "\n";
    }
}
