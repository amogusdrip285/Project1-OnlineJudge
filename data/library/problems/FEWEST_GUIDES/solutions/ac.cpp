#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<vector<int>> next_tours;
vector<int> before;
vector<bool> tried;

bool match(int a) {
    for (int b : next_tours[a]) {
        if (tried[b]) continue;
        tried[b] = true;
        if (before[b] == 0 || match(before[b])) {
            before[b] = a;
            return true;
        }
    }
    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    next_tours.resize(n + 1);
    before.resize(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next_tours[a].push_back(b);
    }
    int guides = n;
    for (int a = 1; a <= n; a++) {
        tried.assign(n + 1, false);
        guides -= match(a);
    }
    cout << guides << "\n";
}
