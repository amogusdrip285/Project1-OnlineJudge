#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<ll>> a(n, vector<ll>(m)), b(m, vector<ll>(k)), c(n, vector<ll>(k));
    for (auto& row : a)
        for (ll& x : row) cin >> x;
    for (auto& row : b)
        for (ll& x : row) cin >> x;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < k; j++)
            for (int t = 0; t < m; t++) c[i][j] += a[i][t] * b[t][j];
    for (auto& row : c) {
        for (ll x : row) cout << x << " ";
        cout << "\n";
    }
}
