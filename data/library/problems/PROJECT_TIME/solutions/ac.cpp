#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<ll> t(n + 1), start(n + 1);
    for (int i = 1; i <= n; i++) cin >> t[i];
    vector<vector<int>> next(n + 1);
    vector<int> waits(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        waits[b]++;
    }
    vector<int> ready;
    for (int i = 1; i <= n; i++)
        if (!waits[i]) ready.push_back(i);
    ll days = 0;
    for (size_t i = 0; i < ready.size(); i++) {
        int x = ready[i];
        days = max(days, start[x] + t[x]);
        for (int y : next[x]) {
            start[y] = max(start[y], start[x] + t[x]);
            if (--waits[y] == 0) ready.push_back(y);
        }
    }
    cout << ((int)ready.size() < n ? -1 : days) << "\n";
}
