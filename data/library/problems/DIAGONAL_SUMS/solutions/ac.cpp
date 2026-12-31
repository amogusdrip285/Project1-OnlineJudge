#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    ll difference = 0;
    for (int y = 0; y < n; y++)
        for (int x = 0; x < n; x++) {
            ll a;
            cin >> a;
            if (x == y) difference += a;
            if (x + y == n - 1) difference -= a;
        }
    cout << abs(difference) << "\n";
}
