#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<ll> basis(60), order;
    while (n--) {
        ll x;
        cin >> x;
        for (int b = 59; b >= 0 && x > 0; b--) {
            if (!(x >> b & 1)) continue;
            if (basis[b] == 0) {
                basis[b] = x;
                break;
            }
            x ^= basis[b];
        }
    }
    for (int b = 0; b < 60; b++) {
        if (basis[b] == 0) continue;
        for (int c = 0; c < b; c++)
            if (basis[c] != 0 && (basis[b] >> c & 1)) basis[b] ^= basis[c];
        order.push_back(basis[b]);
    }
    while (q--) {
        ll k, x = 0;
        cin >> k;
        k--;
        if (k >> order.size() != 0) {
            cout << "-1\n";
            continue;
        }
        for (size_t i = 0; i < order.size(); i++)
            if (k >> i & 1) x ^= order[i];
        cout << x << "\n";
    }
}
