#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> jump(30, vector<int>(n + 1));
    for (int i = 1; i <= n; i++) cin >> jump[0][i];
    for (int k = 1; k < 30; k++)
        for (int i = 1; i <= n; i++) jump[k][i] = jump[k - 1][jump[k - 1][i]];
    while (q--) {
        int x, k;
        cin >> x >> k;
        for (int bit = 0; bit < 30; bit++)
            if (k >> bit & 1) x = jump[bit][x];
        cout << x << "\n";
    }
}
