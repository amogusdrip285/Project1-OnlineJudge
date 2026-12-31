#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    int q;
    cin >> s >> q;
    vector<array<int, 26>> prefix(s.size() + 1);
    prefix[0].fill(0);
    for (size_t i = 0; i < s.size(); i++) {
        prefix[i + 1] = prefix[i];
        prefix[i + 1][s[i] - 'a']++;
    }
    while (q--) {
        int l, r;
        char c;
        cin >> l >> r >> c;
        cout << prefix[r][c - 'a'] - prefix[l - 1][c - 'a'] << "\n";
    }
}
