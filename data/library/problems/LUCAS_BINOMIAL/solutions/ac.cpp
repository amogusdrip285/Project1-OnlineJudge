#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll p;
    int t;
    cin >> p >> t;
    vector<ll> f(p, 1), inverse(p, 1), g(p, 1);
    for (int i = 1; i < p; i++) {
        if (i > 1) inverse[i] = (p - p / i) * inverse[p % i] % p;
        f[i] = f[i - 1] * i % p;
        g[i] = g[i - 1] * inverse[i] % p;
    }
    while (t--) {
        ll n, k, ways = 1;
        cin >> n >> k;
        for (; n > 0; n /= p, k /= p) {
            ll a = n % p, b = k % p;
            ways = b > a ? 0 : ways * f[a] % p * g[b] % p * g[a - b] % p;
        }
        cout << ways << "\n";
    }
}
