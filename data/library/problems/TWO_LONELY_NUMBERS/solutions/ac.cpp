#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> a(n);
    ll both = 0;
    for (ll& x : a) cin >> x, both ^= x;
    ll bit = both & -both, first = 0;
    for (ll x : a)
        if (x & bit) first ^= x;
    ll second = first ^ both;
    cout << min(first, second) << " " << max(first, second) << "\n";
}
