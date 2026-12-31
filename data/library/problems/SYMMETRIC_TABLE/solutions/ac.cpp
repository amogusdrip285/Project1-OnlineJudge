#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, wrong = 0;
    cin >> n;
    vector<vector<int>> a(n, vector<int>(n));
    for (auto& row : a)
        for (int& x : row) cin >> x;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) wrong += a[i][j] != a[j][i];
    if (wrong == 0) cout << "YES\n";
    else cout << wrong << "\n";
}
