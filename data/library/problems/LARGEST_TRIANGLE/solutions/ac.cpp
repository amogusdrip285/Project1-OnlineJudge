#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    sort(a.rbegin(), a.rend());
    for (int i = 0; i + 2 < n; i++)
        if (a[i + 1] + a[i + 2] > a[i]) {
            cout << a[i] + a[i + 1] + a[i + 2] << "\n";
            return 0;
        }
    cout << "-1\n";
}
