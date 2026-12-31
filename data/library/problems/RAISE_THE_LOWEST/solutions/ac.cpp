#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, w;
    cin >> n >> m >> w;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    ll low = *min_element(a.begin(), a.end()), high = low + m;
    while (low < high) {
        ll goal = (low + high + 1) / 2, now = 0, days = 0;
        vector<ll> end(n + w + 1);
        for (int i = 0; i < n && days <= m; i++) {
            now -= end[i];
            ll need = max(0LL, goal - a[i] - now);
            now += need;
            days += need;
            end[i + w] += need;
        }
        if (days <= m) low = goal;
        else high = goal - 1;
    }
    cout << low << "\n";
}
