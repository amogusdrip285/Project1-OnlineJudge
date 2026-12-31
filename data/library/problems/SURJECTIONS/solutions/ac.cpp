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
    int n, k;
    cin >> n >> k;
    vector<ll> f(k + 1, 1), g(k + 1, 1);
    for (int i = 1; i <= k; i++) f[i] = f[i - 1] * i % MOD;
    g[k] = power(f[k], MOD - 2);
    for (int i = k; i > 0; i--) g[i - 1] = g[i] * i % MOD;
    ll ways = 0;
    for (int empty = 0; empty <= k; empty++) {
        ll part = f[k] * g[empty] % MOD * g[k - empty] % MOD * power(k - empty, n) % MOD;
        ways += empty % 2 == 0 ? part : MOD - part;
    }
    cout << ways % MOD << "\n";
}
