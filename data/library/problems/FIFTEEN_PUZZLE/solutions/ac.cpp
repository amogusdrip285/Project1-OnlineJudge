#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n, away = 0;
        cin >> n;
        vector<int> a(n * n);
        for (int i = 0; i < n * n; i++) {
            cin >> a[i];
            if (a[i] == 0) a[i] = n * n, away = (n - 1 - i / n) + (n - 1 - i % n);
        }
        int swaps = 0;
        for (int i = 0; i < n * n; i++)
            while (a[i] != i + 1) swap(a[i], a[a[i] - 1]), swaps++;
        cout << ((swaps + away) % 2 == 0 ? "YES" : "NO") << "\n";
    }
}
