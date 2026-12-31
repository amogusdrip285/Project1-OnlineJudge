#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int k, t;
    cin >> k;
    vector<int> s(k), grundy(10001);
    for (int& x : s) cin >> x;
    for (int size = 0; size <= 10000; size++) {
        vector<bool> seen(k + 1);
        for (int x : s)
            if (x <= size) seen[grundy[size - x]] = true;
        while (seen[grundy[size]]) grundy[size]++;
    }
    cin >> t;
    while (t--) {
        int n, nim = 0;
        cin >> n;
        while (n--) {
            int size;
            cin >> size;
            nim ^= grundy[size];
        }
        cout << (nim != 0 ? "FIRST" : "SECOND") << "\n";
    }
}
