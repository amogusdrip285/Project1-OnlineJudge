#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> a(n), b(m);
    for (int& x : a) cin >> x;
    for (int& x : b) cin >> x;
    int i = 0, j = 0;
    while (i < n || j < m) {
        bool first = j == m || (i < n && a[i] <= b[j]);
        cout << (first ? a[i++] : b[j++]) << " ";
    }
    cout << "\n";
}
