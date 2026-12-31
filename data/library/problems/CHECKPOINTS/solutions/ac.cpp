#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<ll> cost(n + 1);
    for (int i = 1; i <= n; i++) cin >> cost[i];
    vector<vector<int>> next(n + 1), back(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        back[b].push_back(a);
    }
    vector<size_t> step(n + 1);
    vector<bool> seen(n + 1), done(n + 1);
    vector<int> order;
    for (int s = 1; s <= n; s++) {
        if (seen[s]) continue;
        vector<int> stack{s};
        seen[s] = true;
        while (!stack.empty()) {
            int x = stack.back();
            if (step[x] == next[x].size()) {
                order.push_back(x);
                stack.pop_back();
            } else if (int y = next[x][step[x]++]; !seen[y]) {
                seen[y] = true;
                stack.push_back(y);
            }
        }
    }
    ll total = 0, ways = 1;
    for (int i = n - 1; i >= 0; i--) {
        if (done[order[i]]) continue;
        vector<int> group{order[i]};
        done[order[i]] = true;
        ll cheapest = LLONG_MAX, count = 0;
        for (size_t k = 0; k < group.size(); k++) {
            int x = group[k];
            if (cost[x] < cheapest) cheapest = cost[x], count = 0;
            count += cost[x] == cheapest;
            for (int y : back[x])
                if (!done[y]) done[y] = true, group.push_back(y);
        }
        total += cheapest;
        ways = ways * count % 1000000007;
    }
    cout << total << " " << ways << "\n";
}
