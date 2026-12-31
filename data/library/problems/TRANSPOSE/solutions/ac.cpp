#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> a(n, vector<int>(m));
    for (auto& row : a)
        for (int& x : row) cin >> x;
    for (int j = 0; j < m; j++) {
        for (int i = 0; i < n; i++) cout << a[i][j] << " ";
        cout << "\n";
    }
}
