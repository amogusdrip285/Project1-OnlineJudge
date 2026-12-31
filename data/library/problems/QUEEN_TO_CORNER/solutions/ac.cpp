#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    const int N = 1001;
    vector<vector<bool>> wins(N, vector<bool>(N));
    vector<bool> column(N), row(N), diagonal(2 * N);
    for (int x = 0; x < N; x++)
        for (int y = 0; y < N; y++) {
            wins[x][y] = column[x] || row[y] || diagonal[x - y + N];
            if (!wins[x][y]) column[x] = row[y] = diagonal[x - y + N] = true;
        }
    int t, x, y;
    cin >> t;
    while (t--) {
        cin >> x >> y;
        cout << (wins[x][y] ? "FIRST" : "SECOND") << "\n";
    }
}
