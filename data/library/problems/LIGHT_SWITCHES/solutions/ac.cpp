#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<bool> change(n + 2);
    while (m--) {
        int l, r;
        cin >> l >> r;
        change[l] = !change[l];
        change[r + 1] = !change[r + 1];
    }
    bool on = false;
    for (int i = 1; i <= n; i++) {
        if (change[i]) on = !on;
        cout << on;
    }
    cout << "\n";
}
