#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<int>> next(n + 1);
    vector<int> degree(n + 1), now;
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
        degree[a]++, degree[b]++;
    }
    for (int i = 1; i <= n; i++)
        if (degree[i] <= 1) now.push_back(i);
    int left = n, rounds = 0;
    while (left > 2) {
        left -= now.size();
        rounds++;
        vector<int> after;
        for (int x : now)
            for (int y : next[x])
                if (--degree[y] == 1) after.push_back(y);
        now = after;
    }
    sort(now.begin(), now.end());
    cout << now.size() << " " << rounds + (now.size() == 2) << "\n";
    for (int x : now) cout << x << " ";
    cout << "\n";
}
