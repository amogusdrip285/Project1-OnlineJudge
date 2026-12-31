#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    ll sum = 0;
    for (int y = 0; y < n; y++)
        for (int x = 0; x < m; x++) {
            ll a;
            cin >> a;
            if (y == 0 || x == 0 || y == n - 1 || x == m - 1) sum += a;
        }
    cout << sum << "\n";
}
