#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll t;
    cin >> n >> t;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    sort(a.begin(), a.end());
    ll best = a[0] + a[1];
    for (int l = 0, r = n - 1; l < r;) {
        ll sum = a[l] + a[r];
        if (make_pair(abs(sum - t), sum) < make_pair(abs(best - t), best)) best = sum;
        if (sum < t) l++;
        else r--;
    }
    cout << best << "\n";
}
