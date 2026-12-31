#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    ll p;
    cin >> n >> m >> p;
    vector<ll> a(n), b(m);
    for (ll& x : a) cin >> x;
    for (ll& x : b) cin >> x;
    sort(b.begin(), b.end());
    ll pairs = 0;
    for (ll x : a) pairs += upper_bound(b.begin(), b.end(), p / x) - b.begin();
    cout << pairs << "\n";
}
