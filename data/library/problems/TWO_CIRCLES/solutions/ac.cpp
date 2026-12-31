#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll x, y, r, u, v, s;
        cin >> x >> y >> r >> u >> v >> s;
        ll d = (x - u) * (x - u) + (y - v) * (y - v), far = (r + s) * (r + s), near = (r - s) * (r - s);
        if (d == 0 && r == s) cout << "-1\n";
        else if (d > far || d < near) cout << "0\n";
        else cout << (d == far || d == near ? 1 : 2) << "\n";
    }
}
