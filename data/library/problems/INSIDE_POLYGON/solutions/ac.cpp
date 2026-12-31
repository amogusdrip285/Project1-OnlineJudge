#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, q;
    cin >> n >> q;
    vector<pair<ll, ll>> p(n);
    for (auto& [x, y] : p) cin >> x >> y;
    while (q--) {
        ll x, y;
        cin >> x >> y;
        bool inside = false, border = false;
        for (int i = 0; i < n; i++) {
            auto [a, b] = p[i];
            auto [c, d] = p[(i + 1) % n];
            __int128 z = (__int128)(c - a) * (y - b) - (__int128)(d - b) * (x - a);
            if (z == 0 && min(a, c) <= x && x <= max(a, c) && min(b, d) <= y && y <= max(b, d)) border = true;
            // Half-open sides: a corner belongs to only one of its two sides.
            if ((b <= y) != (d <= y) && (z > 0) == (d > b) && z != 0) inside = !inside;
        }
        cout << (border ? "BORDER" : inside ? "INSIDE" : "OUTSIDE") << "\n";
    }
}
