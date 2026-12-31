#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll w;
    cin >> n >> w;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    vector<pair<int, ll>> best(1 << n, {n + 1, 0});
    best[0] = {1, 0};
    for (int group = 1; group < 1 << n; group++)
        for (int i = 0; i < n; i++) {
            if (!(group >> i & 1)) continue;
            auto [rides, load] = best[group ^ 1 << i];
            if (load + a[i] <= w) load += a[i];
            else rides++, load = a[i];
            best[group] = min(best[group], {rides, load});
        }
    cout << best.back().first << "\n";
}
