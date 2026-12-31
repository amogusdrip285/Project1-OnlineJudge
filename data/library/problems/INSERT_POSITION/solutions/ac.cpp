#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    while (q--) {
        int x;
        cin >> x;
        int i = lower_bound(a.begin(), a.end(), x) - a.begin();
        cout << (i < n && a[i] == x ? "FOUND " : "INSERT ") << i + 1 << "\n";
    }
}
