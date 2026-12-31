#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<pair<ll, ll>> p(n);
    for (auto& [x, y] : p) cin >> x >> y;
    __int128 area = 0;
    for (int i = 0; i < n; i++) {
        auto [a, b] = p[i];
        auto [c, d] = p[(i + 1) % n];
        area += (__int128)a * d - (__int128)c * b;
    }
    cout << (ll)(area < 0 ? -area : area) << "\n";
}
