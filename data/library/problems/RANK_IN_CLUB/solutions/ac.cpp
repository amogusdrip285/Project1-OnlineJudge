#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> club(n + 1), strength(n + 1), player(n + 1);
    vector<set<int, greater<>>> members(n + 1);
    for (int i = 1; i <= n; i++) {
        cin >> strength[i];
        player[strength[i]] = i;
        club[i] = i;
        members[i].insert(strength[i]);
    }
    while (q--) {
        int kind, a, b;
        cin >> kind >> a >> b;
        a = club[a];
        if (kind == 1) {
            b = club[b];
            if (a == b) continue;
            if (members[a].size() < members[b].size()) swap(a, b);
            for (int s : members[b]) club[player[s]] = a, members[a].insert(s);
            members[b].clear();
        } else if ((int)members[a].size() < b) {
            cout << "-1\n";
        } else {
            cout << player[*next(members[a].begin(), b - 1)] << "\n";
        }
    }
}
