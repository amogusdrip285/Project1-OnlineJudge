#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<ll>> a(n, vector<ll>(m)), f(n, vector<ll>(m, LLONG_MIN));
    for (auto& row : a)
        for (ll& x : row) cin >> x;
    f[n - 1][m - 1] = 0;
    for (int i = n - 1; i >= 0; i--)
        for (int j = m - 1; j >= 0; j--) {
            if (i + 1 < n) f[i][j] = max(f[i][j], a[i + 1][j] - f[i + 1][j]);
            if (j + 1 < m) f[i][j] = max(f[i][j], a[i][j + 1] - f[i][j + 1]);
        }
    cout << f[0][0] << "\n";
}
