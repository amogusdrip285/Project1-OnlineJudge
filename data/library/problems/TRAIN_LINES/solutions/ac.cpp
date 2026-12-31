#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<int>> reach(17, vector<int>(n + 1));
    iota(reach[0].begin(), reach[0].end(), 0);
    while (m--) {
        int a, b;
        cin >> a >> b;
        reach[0][a] = max(reach[0][a], b);
    }
    for (int i = 1; i <= n; i++) reach[0][i] = max(reach[0][i], reach[0][i - 1]);
    for (int k = 1; k < 17; k++)
        for (int i = 1; i <= n; i++) reach[k][i] = reach[k - 1][reach[k - 1][i]];
    while (q--) {
        int x, y, trains = 1;
        cin >> x >> y;
        for (int k = 16; k >= 0; k--)
            if (reach[k][x] < y) x = reach[k][x], trains += 1 << k;
        cout << (reach[0][x] >= y ? trains : -1) << "\n";
    }
}
