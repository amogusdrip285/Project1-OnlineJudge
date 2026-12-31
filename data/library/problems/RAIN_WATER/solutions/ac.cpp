#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> a(n), right(n + 1);
    for (ll& x : a) cin >> x;
    for (int i = n - 1; i >= 0; i--) right[i] = max(right[i + 1], a[i]);
    ll left = 0, water = 0;
    for (int i = 0; i < n; i++) {
        left = max(left, a[i]);
        water += min(left, right[i]) - a[i];
    }
    cout << water << "\n";
}
