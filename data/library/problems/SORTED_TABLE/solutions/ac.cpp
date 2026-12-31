#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<int>> a(n, vector<int>(m));
    for (auto& row : a)
        for (int& x : row) cin >> x;
    while (q--) {
        int limit, count = 0;
        cin >> limit;
        for (int y = n - 1, x = 0; y >= 0 && x < m;) {
            if (a[y][x] <= limit) count += y + 1, x++;
            else y--;
        }
        cout << count << "\n";
    }
}
