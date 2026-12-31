#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, m;
vector<string> board;
vector<vector<int>> partner, seen;
bool place(int x, int y, int round) {
    for (auto [dx, dy] : {pair{0, 1}, {1, 0}, {0, -1}, {-1, 0}}) {
        int u = x + dx, v = y + dy;
        if (u < 0 || v < 0 || u >= n || v >= m || board[u][v] == '#' || seen[u][v] == round) continue;
        seen[u][v] = round;
        int p = partner[u][v];
        if (p < 0 || place(p / m, p % m, round)) {
            partner[u][v] = x * m + y;
            return true;
        }
    }
    return false;
}
int main() {
    cin >> n >> m;
    board.resize(n);
    for (string& s : board) cin >> s;
    partner.assign(n, vector<int>(m, -1));
    seen.assign(n, vector<int>(m));
    // Several cells per round: a cell visited without success stays useless in that round.
    int dominoes = 0;
    vector<vector<bool>> done(n, vector<bool>(m));
    for (int round = 1, before = -1; before != dominoes; round++) {
        before = dominoes;
        for (int i = 0; i < n; i++)
            for (int j = i % 2; j < m; j += 2)
                if (board[i][j] == '.' && !done[i][j] && place(i, j, round)) done[i][j] = true, dominoes++;
    }
    cout << dominoes << "\n";
}
