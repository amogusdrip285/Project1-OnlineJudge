#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, ways = 0;
    cin >> n >> m;
    vector<vector<bool>> quarrel(n, vector<bool>(n));
    while (m--) {
        int a, b;
        cin >> a >> b;
        a--, b--;
        quarrel[a][b] = quarrel[b][a] = true;
    }
    vector<int> order(n);
    iota(order.begin(), order.end(), 0);
    do {
        bool peaceful = true;
        for (int i = 1; i < n; i++)
            if (quarrel[order[i - 1]][order[i]]) peaceful = false;
        ways += peaceful;
    } while (next_permutation(order.begin(), order.end()));
    cout << ways << "\n";
}
