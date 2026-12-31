#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll a, b, p;
        cin >> a >> b >> p;
        ll s = sqrtl(p) + 1, giant = 1, value = b;
        vector<pair<ll, ll>> baby;  // (b * a^j, -j): the largest j first
        for (ll j = 0; j < s; j++) {
            baby.push_back({value, -j});
            value = value * a % p;
            giant = giant * a % p;
        }
        sort(baby.begin(), baby.end());
        ll answer = b == 1 % p ? 0 : -1;
        value = 1;
        for (ll i = 1; i <= s && answer < 0; i++) {
            value = value * giant % p;
            auto it = lower_bound(baby.begin(), baby.end(), pair<ll, ll>{value, -s});
            if (it != baby.end() && it->first == value) answer = i * s + it->second;
        }
        cout << answer << "\n";
    }
}
