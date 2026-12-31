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
    int low = 0, high = n - 1;
    while (low < high) {
        int mid = (low + high) / 2;
        if (a[mid] > a[n - 1]) low = mid + 1;
        else high = mid;
    }
    while (q--) {
        int x;
        cin >> x;
        auto from = a.begin() + low, to = a.end();
        if (x > a[n - 1]) from = a.begin(), to = a.begin() + low;
        auto it = lower_bound(from, to, x);
        cout << (it != to && *it == x ? it - a.begin() + 1 : -1) << "\n";
    }
}
