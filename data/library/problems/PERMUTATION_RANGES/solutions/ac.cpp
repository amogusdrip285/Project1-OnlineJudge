#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    mt19937_64 random(20240607);
    int n, q;
    cin >> n >> q;
    vector<unsigned long long> code(n + 1), wanted(n + 1), prefix(n + 1);
    for (int i = 1; i <= n; i++) code[i] = random(), wanted[i] = wanted[i - 1] + code[i];
    for (int i = 1; i <= n; i++) {
        int x;
        cin >> x;
        prefix[i] = prefix[i - 1] + code[x];
    }
    while (q--) {
        int l, r;
        cin >> l >> r;
        cout << (prefix[r] - prefix[l - 1] == wanted[r - l + 1] ? "YES" : "NO") << "\n";
    }
}
