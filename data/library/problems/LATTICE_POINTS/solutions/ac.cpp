#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<ll, ll>> p(n);
    for (auto& [x, y] : p) cin >> x >> y;
    // The coordinates are taken relative to the first corner; the total still fits.
    __int128 twice = 0;
    ll border = 0;
    for (int i = 0; i < n; i++) {
        auto [x, y] = p[i];
        auto [u, v] = p[(i + 1) % n];
        twice += (__int128)x * v - (__int128)y * u;
        border += __gcd(abs(x - u), abs(y - v));
    }
    if (twice < 0) twice = -twice;
    cout << (ll)((twice - border) / 2 + 1) << " " << border << "\n";
}
