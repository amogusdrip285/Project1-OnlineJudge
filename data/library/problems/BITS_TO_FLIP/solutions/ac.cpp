#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> ones(30);
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        for (int bit = 0; bit < 30; bit++) ones[bit] += x >> bit & 1;
    }
    ll steps = 0;
    for (ll k : ones) steps += k * (n - k);
    cout << steps << "\n";
}
