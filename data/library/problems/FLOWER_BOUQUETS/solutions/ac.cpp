#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll m, k;
    cin >> n >> m >> k;
    vector<int> d(n);
    for (int& x : d) cin >> x;
    if (m * k > n) {
        cout << "-1\n";
        return 0;
    }
    int low = 1, high = 1000000000;
    while (low < high) {
        int day = (low + high) / 2;
        ll run = 0, bouquets = 0;
        for (int x : d) {
            run = x <= day ? run + 1 : 0;
            if (run == k) bouquets++, run = 0;
        }
        if (bouquets >= m) high = day;
        else low = day + 1;
    }
    cout << low << "\n";
}
