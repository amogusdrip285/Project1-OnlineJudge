#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll MOD = 1000000007;

ll power(ll a, ll e) {
    ll result = 1;
    for (; e > 0; e /= 2) {
        if (e % 2 == 1) result = result * a % MOD;
        a = a * a % MOD;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<ll>> a(n, vector<ll>(n));
    while (m--) {
        int x, y;
        cin >> x >> y;
        x--, y--;
        a[x][x]++, a[y][y]++;
        a[x][y] += MOD - 1, a[y][x] += MOD - 1;
    }
    for (auto& row : a)
        for (ll& x : row) x %= MOD;
    ll result = 1;
    for (int c = 0; c < n - 1; c++) {
        int i = c;
        while (i < n - 1 && a[i][c] == 0) i++;
        if (i == n - 1) {
            cout << "0\n";
            return 0;
        }
        if (i != c) swap(a[i], a[c]), result = MOD - result;
        result = result * a[c][c] % MOD;
        ll inverse = power(a[c][c], MOD - 2);
        for (int k = c + 1; k < n - 1; k++) {
            ll factor = a[k][c] * inverse % MOD;
            for (int j = c; j < n - 1 && factor != 0; j++) a[k][j] = (a[k][j] + (MOD - factor) * a[c][j]) % MOD;
        }
    }
    cout << result << "\n";
}
