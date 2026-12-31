#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> a(n);
    for (string& row : a) cin >> row;
    for (int x = 0; x < m; x++) {
        for (int y = n - 1; y >= 0; y--) cout << a[y][x];
        cout << "\n";
    }
}
