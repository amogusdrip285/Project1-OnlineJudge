#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll w;
    cin >> n >> w;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    sort(a.begin(), a.end());
    int boats = 0;
    for (int light = 0, heavy = n - 1; light <= heavy; heavy--, boats++)
        if (a[light] + a[heavy] <= w) light++;
    cout << boats << "\n";
}
