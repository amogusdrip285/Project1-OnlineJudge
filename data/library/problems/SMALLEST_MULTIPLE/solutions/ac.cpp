#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    const ll LIMIT = 1000000000000000000;
    ll multiple = 1;
    while (n--) {
        ll a;
        cin >> a;
        a /= __gcd(a, multiple);
        if (multiple > LIMIT / a) {
            cout << "NEVER\n";
            return 0;
        }
        multiple *= a;
    }
    cout << multiple << "\n";
}
