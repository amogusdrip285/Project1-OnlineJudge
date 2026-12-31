#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> a(n);
    ll total = 0, left = 0;
    for (ll& x : a) cin >> x, total += x;
    for (int i = 0; i < n; i++) {
        if (left == total - left - a[i]) {
            cout << i + 1 << "\n";
            return 0;
        }
        left += a[i];
    }
    cout << -1 << "\n";
}
