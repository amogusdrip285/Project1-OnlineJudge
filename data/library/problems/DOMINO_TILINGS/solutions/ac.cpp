#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    // Bit i: cell i is covered already (rows below in this column, rows above in the next one).
    vector<int> ways(1 << n);
    ways[0] = 1;
    for (int j = 0; j < m; j++)
        for (int i = 0; i < n; i++) {
            vector<int> next(1 << n);
            auto add = [&](int mask, int count) { next[mask] = (next[mask] + count) % 1000000007; };
            for (int mask = 0; mask < 1 << n; mask++) {
                if (mask >> i & 1) {
                    add(mask ^ 1 << i, ways[mask]);
                    continue;
                }
                add(mask | 1 << i, ways[mask]);
                if (i + 1 < n && !(mask >> (i + 1) & 1)) add(mask | 1 << (i + 1), ways[mask]);
            }
            ways = next;
        }
    cout << ways[0] << "\n";
}
