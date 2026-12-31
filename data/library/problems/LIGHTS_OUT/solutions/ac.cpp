#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<bitset<401>> rows(n * m);
    for (int y = 0; y < n; y++) {
        string s;
        cin >> s;
        for (int x = 0; x < m; x++) {
            auto& row = rows[y * m + x];
            row[400] = s[x] == '1';
            for (auto [dy, dx] : {pair{0, 0}, {1, 0}, {-1, 0}, {0, 1}, {0, -1}})
                if (y + dy >= 0 && y + dy < n && x + dx >= 0 && x + dx < m) row[(y + dy) * m + x + dx] = true;
        }
    }
    int used = 0;
    ll ways = 1;
    for (int column = 0; column < n * m; column++) {
        int i = used;
        while (i < n * m && !rows[i][column]) i++;
        if (i == n * m) {
            ways = ways * 2 % 1000000007;
            continue;
        }
        swap(rows[i], rows[used]);
        for (int k = 0; k < n * m; k++)
            if (k != used && rows[k][column]) rows[k] ^= rows[used];
        used++;
    }
    for (int i = used; i < n * m; i++)
        if (rows[i][400]) ways = 0;
    cout << ways << "\n";
}
