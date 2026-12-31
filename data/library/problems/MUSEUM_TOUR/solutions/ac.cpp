#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, m, left_;
vector<string> a;

int walk(int y, int x) {
    if (y < 0 || x < 0 || y == n || x == m || a[y][x] == '#') return 0;
    if (y == n - 1 && x == m - 1) return left_ == 1;
    a[y][x] = '#';
    left_--;
    int tours = walk(y + 1, x) + walk(y - 1, x) + walk(y, x + 1) + walk(y, x - 1);
    left_++;
    a[y][x] = '.';
    return tours;
}

int main() {
    cin >> n >> m;
    a.resize(n);
    for (string& row : a) {
        cin >> row;
        left_ += count(row.begin(), row.end(), '.');
    }
    cout << walk(0, 0) << "\n";
}
