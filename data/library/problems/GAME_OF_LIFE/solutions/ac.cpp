#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<string> board(n);
    for (string& row : board) cin >> row;
    while (k--) {
        vector<string> next = board;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++) {
                int alive = 0;
                for (int x = max(0, i - 1); x <= min(n - 1, i + 1); x++)
                    for (int y = max(0, j - 1); y <= min(m - 1, j + 1); y++)
                        alive += (x != i || y != j) && board[x][y] == '#';
                next[i][j] = alive == 3 || (alive == 2 && board[i][j] == '#') ? '#' : '.';
            }
        board = next;
    }
    for (string& row : board) cout << row << "\n";
}
