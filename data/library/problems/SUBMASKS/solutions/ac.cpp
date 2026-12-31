#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int k, n, q;
    cin >> k >> n >> q;
    vector<int> count(1 << k);
    while (n--) {
        int basket;
        cin >> basket;
        count[basket]++;
    }
    for (int bit = 0; bit < k; bit++)
        for (int set = 0; set < 1 << k; set++)
            if (set >> bit & 1) count[set] += count[set ^ 1 << bit];
    while (q--) {
        int set;
        cin >> set;
        cout << count[set] << "\n";
    }
}
