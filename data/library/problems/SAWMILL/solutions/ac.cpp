#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll m;
    cin >> n >> m;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    ll low = 0, high = 1000000000;
    while (low < high) {
        ll h = (low + high + 1) / 2, wood = 0;
        for (ll x : a) wood += max(0LL, x - h);
        if (wood >= m) low = h;
        else high = h - 1;
    }
    cout << low << "\n";
}
