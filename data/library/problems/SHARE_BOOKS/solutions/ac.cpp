#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, k;
    cin >> n >> k;
    vector<ll> a(n);
    ll low = 0, high = 0;
    for (ll& x : a) cin >> x, low = max(low, x), high += x;
    while (low < high) {
        ll mid = (low + high) / 2, pages = 0;
        int students = 1;
        for (ll x : a) {
            if (pages + x > mid) students++, pages = 0;
            pages += x;
        }
        if (students <= k) high = mid;
        else low = mid + 1;
    }
    cout << low << "\n";
}
