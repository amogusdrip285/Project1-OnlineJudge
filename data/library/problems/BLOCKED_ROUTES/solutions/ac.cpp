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
    int h, w, n;
    cin >> h >> w >> n;
    vector<ll> f(h + w + 1, 1), g(h + w + 1);
    for (int i = 1; i <= h + w; i++) f[i] = f[i - 1] * i % MOD;
    g[h + w] = power(f[h + w], MOD - 2);
    for (int i = h + w; i > 0; i--) g[i - 1] = g[i] * i % MOD;
    auto routes = [&](int y, int x) { return y < 0 || x < 0 ? 0 : f[y + x] * g[y] % MOD * g[x] % MOD; };
    vector<pair<int, int>> stops(n);
    for (auto& [y, x] : stops) cin >> y >> x;
    stops.push_back({h, w});
    sort(stops.begin(), stops.end());
    vector<ll> clean(n + 1);
    for (int i = 0; i <= n; i++) {
        auto [y, x] = stops[i];
        clean[i] = routes(y - 1, x - 1);
        for (int j = 0; j < i; j++) {
            ll through = clean[j] * routes(y - stops[j].first, x - stops[j].second) % MOD;
            clean[i] = (clean[i] - through + MOD) % MOD;
        }
    }
    cout << clean[n] << "\n";
}
