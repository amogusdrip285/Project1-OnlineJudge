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
        auto [first, last] = equal_range(a.begin(), a.end(), x);
        if (first == last) cout << "-1 -1\n";
        else cout << first - a.begin() + 1 << " " << last - a.begin() << "\n";
    }
}
