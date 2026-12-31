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
    ll n, k;
    cin >> n >> k;
    vector<ll> c(k);
    for (ll& x : c) cin >> x;
    ll bottom = 1, ways = 0;
    for (int i = 1; i < k; i++) bottom = bottom * i % MOD;
    for (int set = 0; set < 1 << k; set++) {
        ll left = n, count = 1;
        for (int i = 0; i < k; i++)
            if (set >> i & 1) left -= c[i] + 1, count = -count;
        if (left < 0) continue;
        for (int i = 1; i < k; i++) count = count * ((left + i) % MOD) % MOD;
        ways += count;
    }
    ways = (ways % MOD + MOD) % MOD;
    cout << ways * power(bottom, MOD - 2) % MOD << "\n";
}
