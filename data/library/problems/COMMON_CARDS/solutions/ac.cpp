#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> a(n), b(m), both;
    for (int& x : a) cin >> x;
    for (int& x : b) cin >> x;
    for (int i = 0, j = 0; i < n && j < m;) {
        if (a[i] < b[j]) i++;
        else if (a[i] > b[j]) j++;
        else both.push_back(a[i]), i++, j++;
    }
    cout << both.size() << "\n";
    for (int x : both) cout << x << " ";
    cout << "\n";
}
