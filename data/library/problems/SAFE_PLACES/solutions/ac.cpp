#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> back(n + 1);
    vector<int> open(n + 1), safe;
    while (m--) {
        int a, b;
        cin >> a >> b;
        back[b].push_back(a);
        open[a]++;
    }
    for (int i = 1; i <= n; i++)
        if (open[i] == 0) safe.push_back(i);
    for (size_t i = 0; i < safe.size(); i++)
        for (int x : back[safe[i]])
            if (--open[x] == 0) safe.push_back(x);
    sort(safe.begin(), safe.end());
    cout << safe.size() << "\n";
    for (int x : safe) cout << x << " ";
    cout << "\n";
}
