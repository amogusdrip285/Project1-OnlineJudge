#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    // Best plan with this fee per tree; among equal ones the plan with the most trees
    auto plan = [&](ll fee) {
        pair<ll, int> with{LLONG_MIN / 2, 0}, without{0, 0};
        for (ll x : a) {
            pair<ll, int> now{without.first + x - fee, without.second + 1};
            without = max(with, without);
            with = now;
        }
        return max(with, without);
    };
    ll low = -400000000000000, high = 1000000001;  // plan(low) has at least k trees
    while (high - low > 1) {
        ll middle = low + (high - low) / 2;
        if (plan(middle).second >= k) low = middle;
        else high = middle;
    }
    cout << plan(low).first + low * k << "\n";
}
