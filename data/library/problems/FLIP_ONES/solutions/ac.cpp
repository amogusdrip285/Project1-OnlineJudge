#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, k, best = 0;
    string s;
    cin >> n >> k >> s;
    for (int r = 0, l = 0; r < n; r++) {
        k -= s[r] == '0';
        while (k < 0) k += s[l++] == '0';
        best = max(best, r - l + 1);
    }
    cout << best << "\n";
}
