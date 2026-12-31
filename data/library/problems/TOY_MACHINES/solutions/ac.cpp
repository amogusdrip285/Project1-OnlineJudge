#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll t;
    cin >> n >> t;
    vector<ll> k(n);
    for (ll& x : k) cin >> x;
    ll low = 1, high = *min_element(k.begin(), k.end()) * t;
    while (low < high) {
        ll s = (low + high) / 2, toys = 0;
        for (ll x : k) {
            toys += s / x;
            if (toys >= t) break;
        }
        if (toys >= t) high = s;
        else low = s + 1;
    }
    cout << low << "\n";
}
