#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        int phi = n;
        for (int p = 2; (ll)p * p <= n; p++) {
            if (n % p != 0) continue;
            while (n % p == 0) n /= p;
            phi -= phi / p;
        }
        if (n > 1) phi -= phi / n;
        cout << phi << "\n";
    }
}
