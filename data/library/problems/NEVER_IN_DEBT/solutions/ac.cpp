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
    ll n, k, e;
    cin >> n >> k >> e;
    vector<ll> f(n + 1, 1);
    for (int i = 1; i <= n; i++) f[i] = f[i - 1] * i % MOD;
    auto walks = [&](ll change) -> ll {  // n steps of +1 or -1 with this sum
        if (abs(change) > n || (n + change) % 2 != 0) return 0;
        ll up = (n + change) / 2;
        return f[n] * power(f[up] * f[n - up] % MOD, MOD - 2) % MOD;
    };
    cout << (walks(e - k) - walks(e + k + 2) + MOD) % MOD << "\n";
}
