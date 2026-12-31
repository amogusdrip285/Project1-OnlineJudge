#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<vector<int>> doors;
vector<bool> seen;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, groups = 0;
    size_t largest = 0;
    cin >> n >> m;
    doors.resize(n + 1);
    seen.resize(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        doors[a].push_back(b);
        doors[b].push_back(a);
    }
    for (int start = 1; start <= n; start++) {
        if (seen[start]) continue;
        groups++;
        vector<int> group{start};
        seen[start] = true;
        for (size_t i = 0; i < group.size(); i++)
            for (int next : doors[group[i]])
                if (!seen[next]) seen[next] = true, group.push_back(next);
        largest = max(largest, group.size());
    }
    cout << groups << " " << largest << "\n";
}
