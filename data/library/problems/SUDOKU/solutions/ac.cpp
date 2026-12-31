#include <bits/stdc++.h>
using namespace std;
using ll = long long;

string a[9];
int rows[9], columns[9], blocks[9];

bool solve() {
    int by = -1, bx = -1, best = 10;
    for (int y = 0; y < 9; y++)
        for (int x = 0; x < 9; x++)
            if (a[y][x] == '.') {
                int used = rows[y] | columns[x] | blocks[y / 3 * 3 + x / 3];
                int free = 9 - __builtin_popcount(used);
                if (free < best) best = free, by = y, bx = x;
            }
    if (by == -1) return true;
    int& r = rows[by];
    int& c = columns[bx];
    int& b = blocks[by / 3 * 3 + bx / 3];
    for (int d = 0; d < 9; d++) {
        int bit = 1 << d;
        if ((r | c | b) & bit) continue;
        r ^= bit, c ^= bit, b ^= bit;
        a[by][bx] = '1' + d;
        if (solve()) return true;
        a[by][bx] = '.';
        r ^= bit, c ^= bit, b ^= bit;
    }
    return false;
}

int main() {
    for (int y = 0; y < 9; y++) {
        cin >> a[y];
        for (int x = 0; x < 9; x++)
            if (a[y][x] != '.') {
                int bit = 1 << (a[y][x] - '1');
                rows[y] |= bit, columns[x] |= bit, blocks[y / 3 * 3 + x / 3] |= bit;
            }
    }
    solve();
    for (auto& row : a) cout << row << "\n";
}
