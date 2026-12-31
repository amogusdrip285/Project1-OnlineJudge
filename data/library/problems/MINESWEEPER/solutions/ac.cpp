#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> a(n);
    for (string& row : a) cin >> row;
    for (int y = 0; y < n; y++) {
        for (int x = 0; x < m; x++) {
            if (a[y][x] == '*') {
                cout << '*';
                continue;
            }
            int mines = 0;
            for (int v = max(0, y - 1); v <= min(n - 1, y + 1); v++)
                for (int u = max(0, x - 1); u <= min(m - 1, x + 1); u++) mines += a[v][u] == '*';
            cout << mines;
        }
        cout << "\n";
    }
}
