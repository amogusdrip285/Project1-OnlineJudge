#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll s, sum = 0, trips = 0;
    cin >> n >> s;
    vector<ll> a(n);
    for (int r = 0, l = 0; r < n; r++) {
        cin >> a[r];
        sum += a[r];
        while (sum > s) sum -= a[l++];
        trips += r - l + 1;
    }
    cout << trips << "\n";
}
