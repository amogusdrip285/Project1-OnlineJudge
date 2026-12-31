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
    ll n, k;
    cin >> n >> k;
    for (int i = 0; i < k; i++) {
        ll m;
        cin >> m;
        n -= m;
    }
    if (n < 0) {
        cout << "0\n";
        return 0;
    }
    ll top = 1, bottom = 1;
    for (int i = 1; i < k; i++) {
        top = top * (n + i) % MOD;
        bottom = bottom * i % MOD;
    }
    cout << top * power(bottom, MOD - 2) % MOD << "\n";
}
