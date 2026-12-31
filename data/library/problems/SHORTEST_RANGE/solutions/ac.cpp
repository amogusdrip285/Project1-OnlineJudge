#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, s;
    cin >> n >> s;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    ll sum = 0;
    int best = n + 1;
    for (int left = 0, right = 0; right < n; right++) {
        sum += a[right];
        while (sum >= s) {
            best = min(best, right - left + 1);
            sum -= a[left++];
        }
    }
    cout << (best > n ? -1 : best) << "\n";
}
