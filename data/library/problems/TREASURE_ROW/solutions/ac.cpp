#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    ll before = 0, best = 0;
    while (n--) {
        ll x;
        cin >> x;
        ll now = max(best, before + x);
        before = best;
        best = now;
    }
    cout << best << "\n";
}
