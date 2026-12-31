#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    sort(a.begin(), a.end());
    ll total = 0;
    for (ll x : a) total += abs(x - a[n / 2]);
    cout << total << "\n";
}
