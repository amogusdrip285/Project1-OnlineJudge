#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<pair<int, int>>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b, w;
        cin >> a >> b >> w;
        next[a].push_back({b, w});
        next[b].push_back({a, w});
    }
    const int L = 17;
    vector<vector<int>> up(L, vector<int>(n + 1, 1)), steep(L, vector<int>(n + 1));
    vector<int> depth(n + 1), order{1};
    for (int i = 0; i < (int)order.size(); i++) {
        int x = order[i];
        for (auto [y, w] : next[x])
            if (y != up[0][x]) up[0][y] = x, steep[0][y] = w, depth[y] = depth[x] + 1, order.push_back(y);
    }
    for (int k = 1; k < L; k++)
        for (int i = 1; i <= n; i++) {
            up[k][i] = up[k - 1][up[k - 1][i]];
            steep[k][i] = max(steep[k - 1][i], steep[k - 1][up[k - 1][i]]);
        }
    while (q--) {
        int a, b, worst = 0;
        cin >> a >> b;
        if (depth[a] < depth[b]) swap(a, b);
        auto lift = [&](int& x, int k) { worst = max(worst, steep[k][x]), x = up[k][x]; };
        for (int k = L - 1; k >= 0; k--)
            if (depth[a] - (1 << k) >= depth[b]) lift(a, k);
        if (a != b) {
            for (int k = L - 1; k >= 0; k--)
                if (up[k][a] != up[k][b]) lift(a, k), lift(b, k);
            lift(a, 0), lift(b, 0);
        }
        cout << worst << "\n";
    }
}
