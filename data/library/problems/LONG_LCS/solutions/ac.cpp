#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string a, b;
    cin >> a >> b;
    int n = a.size(), m = b.size();
    // next[i][c]: the end of the first letter c of b from position i on.
    vector<array<int, 26>> next(m + 2);
    next[m].fill(m + 1);
    next[m + 1].fill(m + 1);
    for (int i = m - 1; i >= 0; i--) {
        next[i] = next[i + 1];
        next[i][b[i] - 'a'] = i + 1;
    }
    vector<int> need(n + 1, m + 1);
    need[0] = 0;
    for (char c : a)
        for (int k = n; k > 0; k--) need[k] = min(need[k], next[need[k - 1]][c - 'a']);
    int best = n;
    while (need[best] > m) best--;
    cout << best << "\n";
}
