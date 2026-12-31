#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, m;
vector<string> a;
string word_;

int walk(int y, int x, int i) {
    if (y < 0 || x < 0 || y == n || x == m || a[y][x] != word_[i]) return 0;
    if (i + 1 == (int)word_.size()) return 1;
    char letter = a[y][x];
    a[y][x] = '#';
    int ways = walk(y + 1, x, i + 1) + walk(y - 1, x, i + 1) + walk(y, x + 1, i + 1) + walk(y, x - 1, i + 1);
    a[y][x] = letter;
    return ways;
}

int main() {
    cin >> n >> m;
    a.resize(n);
    for (string& row : a) cin >> row;
    cin >> word_;
    int ways = 0;
    for (int y = 0; y < n; y++)
        for (int x = 0; x < m; x++) ways += walk(y, x, 0);
    cout << ways << "\n";
}
