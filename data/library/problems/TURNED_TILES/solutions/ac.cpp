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
    ll n, c;
    cin >> n >> c;
    ll fields = n * n;
    ll sum = power(c, fields) + power(c, (fields + 1) / 2) + 2 * power(c, (fields + 3) / 4);
    cout << sum % MOD * power(4, MOD - 2) % MOD << "\n";
}
