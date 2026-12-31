#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, l, r;
    cin >> n >> l >> r;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    for (l--, r--; l < r; l++, r--) swap(a[l], a[r]);
    for (int x : a) cout << x << " ";
    cout << "\n";
}
