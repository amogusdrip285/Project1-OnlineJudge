#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q, size = 1;
    cin >> n >> q;
    while (size < n) size *= 2;
    vector<int> free(2 * size);
    for (int i = 0; i < n; i++) free[size + i] = 1;
    for (int i = size - 1; i > 0; i--) free[i] = free[2 * i] + free[2 * i + 1];
    while (q--) {
        int kind, x;
        cin >> kind >> x;
        if (kind == 1) {
            if (free[1] < x) {
                cout << "-1\n";
                continue;
            }
            int node = 1;
            while (node < size) {
                node *= 2;
                if (free[node] < x) x -= free[node++];
            }
            cout << node - size + 1 << "\n";
            for (; node > 0; node /= 2) free[node]--;
        } else if (!free[size + x - 1]) {
            for (int node = size + x - 1; node > 0; node /= 2) free[node]++;
        }
    }
}
