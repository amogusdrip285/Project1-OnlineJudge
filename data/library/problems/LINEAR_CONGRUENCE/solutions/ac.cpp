#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// x with a * x = gcd(a, m) modulo m
ll inverse(ll a, ll m) {
    ll x = 1, y = 0, b = m;
    while (b > 0) {
        ll q = a / b;
        a -= q * b, swap(a, b);
        x -= q * y, swap(x, y);
    }
    return (x % m + m) % m;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        ll a, b, m;
        cin >> a >> b >> m;
        ll g = __gcd(a, m);
        if (b % g != 0) {
            cout << "-1\n";
            continue;
        }
        a /= g, b /= g, m /= g;
        cout << (ll)((__int128)inverse(a, m) * b % m) << "\n";
    }
}
