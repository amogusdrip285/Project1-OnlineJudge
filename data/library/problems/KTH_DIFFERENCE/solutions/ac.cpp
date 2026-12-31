#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll k;
    cin >> n >> k;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    sort(a.begin(), a.end());
    int low = 0, high = a.back() - a[0];
    while (low < high) {
        int d = (low + high) / 2;
        ll pairs = 0;
        for (int l = 0, r = 0; r < n; r++) {
            while (a[r] - a[l] > d) l++;
            pairs += r - l;
        }
        if (pairs >= k) high = d;
        else low = d + 1;
    }
    cout << low << "\n";
}
