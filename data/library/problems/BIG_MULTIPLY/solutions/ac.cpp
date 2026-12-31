#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        ll a, b, m, result = 0;
        cin >> a >> b >> m;
        a %= m;
        for (; b > 0; b /= 2) {
            if (b % 2 == 1) result = (result + a) % m;
            a = (a + a) % m;
        }
        cout << result << "\n";
    }
}
