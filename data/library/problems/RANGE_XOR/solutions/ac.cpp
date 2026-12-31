#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> prefix(n + 1);
    for (int i = 1; i <= n; i++) {
        cin >> prefix[i];
        prefix[i] ^= prefix[i - 1];
    }
    while (q--) {
        int l, r;
        cin >> l >> r;
        cout << (prefix[r] ^ prefix[l - 1]) << "\n";
    }
}
