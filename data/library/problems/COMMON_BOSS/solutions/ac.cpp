#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> up(17, vector<int>(n + 1)), below(n + 1);
    for (int i = 2; i <= n; i++) cin >> up[0][i], below[up[0][i]].push_back(i);
    up[0][1] = 1;
    for (int k = 1; k < 17; k++)
        for (int i = 1; i <= n; i++) up[k][i] = up[k - 1][up[k - 1][i]];
    vector<int> depth(n + 1), order{1};
    for (int i = 0; i < n; i++)
        for (int y : below[order[i]]) depth[y] = depth[order[i]] + 1, order.push_back(y);
    while (q--) {
        int a, b;
        cin >> a >> b;
        if (depth[a] < depth[b]) swap(a, b);
        for (int k = 16; k >= 0; k--)
            if (depth[a] - (1 << k) >= depth[b]) a = up[k][a];
        for (int k = 16; k >= 0; k--)
            if (up[k][a] != up[k][b]) a = up[k][a], b = up[k][b];
        if (a != b) a = up[0][a];
        cout << a << " " << depth[a] << "\n";
    }
}
