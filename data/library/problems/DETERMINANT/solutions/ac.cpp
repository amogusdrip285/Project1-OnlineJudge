#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll P = 998244353;
ll power(ll a, ll b) {
    ll result = 1;
    for (; b > 0; b /= 2, a = a * a % P)
        if (b % 2) result = result * a % P;
    return result;
}
int main() {
    int n;
    cin >> n;
    vector<vector<ll>> a(n, vector<ll>(n));
    for (auto& row : a)
        for (ll& x : row) cin >> x, x = (x % P + P) % P;
    ll result = 1;
    for (int c = 0; c < n; c++) {
        int from = c;
        while (from < n && a[from][c] == 0) from++;
        if (from == n) {
            cout << "0\n";
            return 0;
        }
        if (from != c) swap(a[from], a[c]), result = P - result;
        result = result * a[c][c] % P;
        ll inverse = power(a[c][c], P - 2);
        for (int i = c + 1; i < n; i++) {
            ll factor = (P - a[i][c]) * inverse % P;
            for (int j = c; j < n; j++) a[i][j] = (a[i][j] + factor * a[c][j]) % P;
        }
    }
    cout << result << "\n";
}
