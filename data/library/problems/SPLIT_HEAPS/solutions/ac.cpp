#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    const int N = 2000;
    vector<int> grundy(N + 1);
    for (int size = 1; size <= N; size++) {
        vector<bool> seen(1024);
        for (int a = 1; 2 * a < size; a++) seen[grundy[a] ^ grundy[size - a]] = true;
        while (seen[grundy[size]]) grundy[size]++;
    }
    int t;
    cin >> t;
    while (t--) {
        int n, x, all = 0;
        cin >> n;
        while (n--) cin >> x, all ^= grundy[x];
        cout << (all ? "FIRST" : "SECOND") << "\n";
    }
}
