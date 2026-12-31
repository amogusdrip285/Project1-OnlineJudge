#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> parent(n + 1), order{1}, value(n + 1), wanted(n + 1);
    vector<vector<int>> below(n + 1);
    for (int i = 2; i <= n; i++) cin >> parent[i], below[parent[i]].push_back(i);
    for (int i = 0; i < n; i++)
        for (int y : below[order[i]]) order.push_back(y);
    for (int i = n - 1; i > 0; i--) value[parent[order[i]]] ^= value[order[i]] + 1;
    if (value[1] == 0) {
        cout << "SECOND\n";
        return 0;
    }
    // wanted[x]: the value that x must get so that the root gets 0, or -1 if that is impossible
    int cuts = 0;
    for (int x : order) {
        for (int y : below[x]) {
            wanted[y] = -1;
            if (wanted[x] == -1) continue;
            int edge = wanted[x] ^ value[x] ^ (value[y] + 1);  // instead of value[y] + 1
            if (edge == 0) cuts++;
            else wanted[y] = edge - 1;
        }
    }
    cout << "FIRST\n" << cuts << "\n";
}
