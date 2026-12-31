#include <bits/stdc++.h>
using namespace std;
using ll = long long;

ll euclid(ll a, ll b, ll& x, ll& y) {
    if (b == 0) {
        x = 1, y = 0;
        return a;
    }
    ll g = euclid(b, a % b, y, x);
    y -= a / b * x;
    return g;
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        ll a, b, c, x, y;
        cin >> a >> b >> c;
        ll g = euclid(a, b, x, y);
        if (c % g) {
            cout << "-1\n";
            continue;
        }
        a /= g, b /= g, c /= g;
        x = (x % b + b) % b * (c % b) % b;
        if ((__int128)a * x > c) cout << "-1\n";
        else cout << x << " " << (c - a * x) / b << "\n";
    }
}
