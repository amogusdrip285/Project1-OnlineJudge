#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> t(n);
    for (ll& x : t) cin >> x;
    sort(t.begin(), t.end());
    ll total = 0;
    for (int i = 0; i < n; i++) total += t[i] * (n - 1 - i);
    cout << total << "\n";
}
