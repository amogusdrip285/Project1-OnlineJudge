#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<ll> row(n), column(m);
    for (int y = 0; y < n; y++)
        for (int x = 0; x < m; x++) {
            ll a;
            cin >> a;
            row[y] += a;
            column[x] += a;
        }
    for (ll s : row) cout << s << " ";
    cout << "\n";
    for (ll s : column) cout << s << " ";
    cout << "\n";
}
