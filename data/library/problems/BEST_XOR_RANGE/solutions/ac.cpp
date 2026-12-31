#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<array<int, 2>> next(1);
    int prefix = 0, best = 0;
    auto insert = [&](int x) {
        int node = 0;
        for (int bit = 29; bit >= 0; bit--) {
            int b = x >> bit & 1;
            if (!next[node][b]) {
                next[node][b] = next.size();
                next.push_back({});
            }
            node = next[node][b];
        }
    };
    insert(0);
    while (n--) {
        int x, node = 0, value = 0;
        cin >> x;
        prefix ^= x;
        for (int bit = 29; bit >= 0; bit--) {
            int b = !(prefix >> bit & 1);
            if (next[node][b]) value |= 1 << bit;
            else b = !b;
            node = next[node][b];
        }
        best = max(best, value);
        insert(prefix);
    }
    cout << best << "\n";
}
