#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        ll n, low = 0, high = 1000000000;
        cin >> n;
        while (low < high) {
            ll middle = (low + high + 1) / 2;
            if (middle * middle <= n) low = middle;
            else high = middle - 1;
        }
        cout << low << "\n";
    }
}
