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
    const int N = 2000000;
    vector<ll> f(N + 1, 1), g(N + 1);
    for (int i = 1; i <= N; i++) f[i] = f[i - 1] * i % MOD;
    g[N] = power(f[N], MOD - 2);
    for (int i = N; i > 0; i--) g[i - 1] = g[i] * i % MOD;
    auto routes = [&](int x, int y) { return f[x + y] * g[x] % MOD * g[y] % MOD; };
    int t;
    cin >> t;
    while (t--) {
        int x, y, a, b;
        cin >> x >> y >> a >> b;
        cout << routes(x, y) << " " << routes(a, b) * routes(x - a, y - b) % MOD << "\n";
    }
}
