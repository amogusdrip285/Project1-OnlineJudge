#include <bits/stdc++.h>
using namespace std;
using ll = long long;

ll power(ll a, ll e, ll p) {
    ll result = 1;
    for (; e > 0; e /= 2) {
        if (e % 2 == 1) result = result * a % p;
        a = a * a % p;
    }
    return result;
}

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll a, p;
        cin >> a >> p;
        if (p == 2 || a == 0) {
            cout << a << "\n";
            continue;
        }
        if (power(a, (p - 1) / 2, p) != 1) {
            cout << "-1\n";
            continue;
        }
        // Tonelli and Shanks: p - 1 = odd * 2^twos
        ll odd = p - 1, twos = 0, z = 2;
        while (odd % 2 == 0) odd /= 2, twos++;
        while (power(z, (p - 1) / 2, p) == 1) z++;
        ll c = power(z, odd, p), x = power(a, (odd + 1) / 2, p), rest = power(a, odd, p);
        while (rest != 1) {
            ll k = 0;
            for (ll y = rest; y != 1; y = y * y % p) k++;
            ll b = c;
            for (int i = 0; i < twos - k - 1; i++) b = b * b % p;
            x = x * b % p, c = b * b % p, rest = rest * c % p, twos = k;
        }
        cout << min(x, p - x) << "\n";
    }
}
