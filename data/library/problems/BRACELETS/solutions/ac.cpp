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

int phi(int n) {
    int result = n;
    for (int p = 2; p * p <= n; p++) {
        if (n % p != 0) continue;
        while (n % p == 0) n /= p;
        result -= result / p;
    }
    return n > 1 ? result - result / n : result;
}

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll n, c, same = 0;
        cin >> n >> c;
        for (int d = 1; d * d <= n; d++) {
            if (n % d != 0) continue;
            same += phi(n / d) * power(c, d) % MOD;
            if (d * d != n) same += phi(d) * power(c, n / d) % MOD;
        }
        if (n % 2 == 1) same += n * power(c, (n + 1) / 2) % MOD;
        else same += n / 2 * ((power(c, n / 2) + power(c, n / 2 + 1)) % MOD) % MOD;
        cout << same % MOD * power(2 * n, MOD - 2) % MOD << "\n";
    }
}
