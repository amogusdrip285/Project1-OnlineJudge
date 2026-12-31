#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    ll all = 0, half = 1;
    for (int i = 0; i < n; i++) {
        ll x;
        cin >> x;
        all |= x;
        if (i > 0) half = half * 2 % 1000000007;
    }
    cout << all % 1000000007 * half % 1000000007 << "\n";
}
