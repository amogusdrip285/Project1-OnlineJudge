#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n, nim = 0;
        cin >> n;
        for (int step = 1; step <= n; step++) {
            int coins;
            cin >> coins;
            if (step % 2 == 1) nim ^= coins;
        }
        cout << (nim != 0 ? "FIRST" : "SECOND") << "\n";
    }
}
