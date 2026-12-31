#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> h(n + 1);
    for (int i = 1; i <= n; i++) cin >> h[i];
    auto higher = [&](int a, int b) { return h[a] != h[b] ? (h[a] > h[b] ? a : b) : min(a, b); };
    vector<vector<int>> best(17, vector<int>(n + 1));
    iota(best[0].begin(), best[0].end(), 0);
    for (int k = 1; k < 17; k++)
        for (int i = 1; i + (1 << k) <= n + 1; i++) best[k][i] = higher(best[k - 1][i], best[k - 1][i + (1 << (k - 1))]);
    while (q--) {
        int l, r;
        cin >> l >> r;
        int k = __lg(r - l + 1);
        cout << higher(best[k][l], best[k][r - (1 << k) + 1]) << "\n";
    }
}
