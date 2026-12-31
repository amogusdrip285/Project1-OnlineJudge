#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> boss;

int find_boss(int x) { return boss[x] == x ? x : boss[x] = find_boss(boss[x]); }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    boss.resize(n + 1);
    iota(boss.begin(), boss.end(), 0);
    vector<int> useless;
    for (int i = 1; i <= m; i++) {
        int a, b;
        cin >> a >> b;
        a = find_boss(a), b = find_boss(b);
        if (a == b) useless.push_back(i);
        else boss[a] = b;
    }
    cout << useless.size() << " " << n - (m - (int)useless.size()) << "\n";
    for (int i : useless) cout << i << " ";
    cout << "\n";
}
