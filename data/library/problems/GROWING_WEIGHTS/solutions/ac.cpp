#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<ll, ll>> lines{{0, 0}};  // y = -l * x + b, steeper and steeper
    ll p = 0, q = 0, best = 0;
    for (int i = 1; i <= n; i++) {
        ll a;
        cin >> a;
        p += a, q += i * a;
        auto at = [&](int j) { return lines[j].first * p + lines[j].second; };
        int low = 0, high = lines.size() - 1;
        while (low < high) {
            int middle = (low + high) / 2;
            if (at(middle) >= at(middle + 1)) high = middle;
            else low = middle + 1;
        }
        best = max(best, q + at(low));
        ll k = -i, b = i * p - q;
        while (lines.size() > 1) {
            auto [k1, b1] = lines[lines.size() - 2];
            auto [k2, b2] = lines.back();
            // The middle line is useless if the new one overtakes the first one earlier (for falling x).
            if ((__int128)(b - b1) * (k1 - k2) < (__int128)(b2 - b1) * (k1 - k)) break;
            lines.pop_back();
        }
        lines.push_back({k, b});
    }
    cout << best << "\n";
}
