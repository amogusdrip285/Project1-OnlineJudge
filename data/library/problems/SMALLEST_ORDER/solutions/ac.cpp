#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(n + 1);
    vector<int> waits(n + 1), order;
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        waits[b]++;
    }
    priority_queue<int, vector<int>, greater<>> ready;
    for (int i = 1; i <= n; i++)
        if (waits[i] == 0) ready.push(i);
    while (!ready.empty()) {
        int x = ready.top();
        ready.pop();
        order.push_back(x);
        for (int y : next[x])
            if (--waits[y] == 0) ready.push(y);
    }
    if ((int)order.size() < n) cout << "-1";
    else
        for (int x : order) cout << x << " ";
    cout << "\n";
}
