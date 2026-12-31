#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<vector<ll>> a(n);
    for (int i = 0; i < n; i++)
        for (int j = 0; j <= i; j++) {
            ll x;
            cin >> x;
            a[i].push_back(x);
        }
    for (int i = n - 2; i >= 0; i--)
        for (int j = 0; j <= i; j++) a[i][j] += max(a[i + 1][j], a[i + 1][j + 1]);
    cout << a[0][0] << "\n";
}
