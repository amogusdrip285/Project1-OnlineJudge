#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> table(1, vector<int>(n));
    for (int& x : table[0]) cin >> x;
    for (int k = 1; 1 << k <= n; k++) {
        table.push_back(vector<int>(n));
        for (int i = 0; i + (1 << k) <= n; i++) table[k][i] = gcd(table[k - 1][i], table[k - 1][i + (1 << (k - 1))]);
    }
    while (q--) {
        int l, r;
        cin >> l >> r;
        int k = __lg(r - l + 1);
        cout << gcd(table[k][l - 1], table[k][r - (1 << k)]) << "\n";
    }
}
