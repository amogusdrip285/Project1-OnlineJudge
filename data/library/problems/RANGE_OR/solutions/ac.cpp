#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> any(17, vector<int>(n)), all;
    for (int& x : any[0]) cin >> x;
    all = any;
    for (int k = 1; k < 17; k++)
        for (int i = 0; i + (1 << k) <= n; i++) {
            any[k][i] = any[k - 1][i] | any[k - 1][i + (1 << (k - 1))];
            all[k][i] = all[k - 1][i] & all[k - 1][i + (1 << (k - 1))];
        }
    while (q--) {
        int l, r;
        cin >> l >> r;
        int k = __lg(r - l + 1), second = r - (1 << k);
        l--;
        cout << (any[k][l] | any[k][second]) << " " << (all[k][l] & all[k][second]) << "\n";
    }
}
