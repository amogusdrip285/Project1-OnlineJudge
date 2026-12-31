#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> up(17, vector<int>(n + 1));
    for (int i = 2; i <= n; i++) cin >> up[0][i];
    for (int k = 1; k < 17; k++)
        for (int i = 1; i <= n; i++) up[k][i] = up[k - 1][up[k - 1][i]];
    while (q--) {
        int x, k;
        cin >> x >> k;
        for (int bit = 0; bit < 17; bit++)
            if (k >> bit & 1) x = up[bit][x];
        cout << (x ? x : -1) << "\n";
    }
}
