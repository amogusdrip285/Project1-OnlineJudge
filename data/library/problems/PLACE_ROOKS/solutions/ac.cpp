#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, m;
vector<string> board;
vector<int> row, seen;
bool place(int i, int round) {
    for (int j = 0; j < m; j++) {
        if (board[i][j] == '#' || seen[j] == round) continue;
        seen[j] = round;
        if (row[j] < 0 || place(row[j], round)) {
            row[j] = i;
            return true;
        }
    }
    return false;
}
int main() {
    cin >> n >> m;
    board.resize(n);
    for (string& s : board) cin >> s;
    row.assign(m, -1);
    seen.assign(m, -1);
    int rooks = 0;
    for (int i = 0; i < n; i++) rooks += place(i, i);
    cout << rooks << "\n";
}
