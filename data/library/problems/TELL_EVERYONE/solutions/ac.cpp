#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
    }
    vector<size_t> step(n + 1);
    vector<bool> seen(n + 1);
    vector<int> order;
    auto visit = [&](int s) {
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
    };
    for (int x = 1; x <= n; x++)
        if (!seen[x]) visit(x);
    // The last person to finish can only be reached from people who hear it from them as well.
    vector<int> last(order.rbegin(), order.rend());
    fill(seen.begin(), seen.end(), false);
    fill(step.begin(), step.end(), 0);
    int tell = 0;
    for (int x : last)
        if (!seen[x]) visit(x), tell++;
    cout << tell << "\n";
}
