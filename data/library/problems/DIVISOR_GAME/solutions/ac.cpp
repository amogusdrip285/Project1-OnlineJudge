#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    const int N = 50000;
    vector<vector<int>> divisors(N + 1);
    for (int d = 1; d <= N; d++)
        for (int n = 2 * d; n <= N; n += d) divisors[n].push_back(d);
    vector<bool> wins(N + 1);
    vector<int> moves(N + 1);
    for (int n = 2; n <= N; n++) {
        int fastest = INT_MAX, slowest = 0;
        for (int d : divisors[n]) {
            if (!wins[n - d]) fastest = min(fastest, moves[n - d] + 1);
            else slowest = max(slowest, moves[n - d] + 1);
        }
        wins[n] = fastest != INT_MAX;
        moves[n] = wins[n] ? fastest : slowest;
    }
    int t, n;
    cin >> t;
    while (t--) {
        cin >> n;
        cout << (wins[n] ? "FIRST " : "SECOND ") << moves[n] << "\n";
    }
}
