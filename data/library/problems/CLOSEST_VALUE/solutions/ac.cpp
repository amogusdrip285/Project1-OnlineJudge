#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    sort(a.begin(), a.end());
    while (q--) {
        ll x;
        cin >> x;
        auto it = lower_bound(a.begin(), a.end(), x);
        if (it == a.end() || (it != a.begin() && x - *prev(it) <= *it - x)) it--;
        cout << *it << "\n";
    }
}
