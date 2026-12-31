#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, s;
    cin >> n >> s;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    sort(a.begin(), a.end());
    ll ways = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1, k = n - 1; j < k;) {
            ll sum = a[i] + a[j] + a[k];
            if (sum == s) ways++;
            if (sum <= s) j++;
            else k--;
        }
    cout << ways << "\n";
}
