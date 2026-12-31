#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string a, row;
    while (cin >> row) a += row;
    const int LINES[8][3] = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6}, {1, 4, 7}, {2, 5, 8}, {0, 4, 8}, {2, 4, 6}};
    for (auto& [x, y, z] : LINES)
        if (a[x] != '.' && a[x] == a[y] && a[y] == a[z]) {
            cout << a[x] << "\n";
            return 0;
        }
    cout << (a.find('.') == string::npos ? "DRAW" : "OPEN") << "\n";
}
