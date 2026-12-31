#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> parent;
int find(int x) {
    while (parent[x] != x) x = parent[x] = parent[parent[x]];
    return x;
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    parent.resize(n + 1);
    iota(parent.begin(), parent.end(), 0);
    vector<pair<int, int>> bridges(m);
    for (auto& [a, b] : bridges) cin >> a >> b;
    vector<int> answer(m);
    int groups = n;
    for (int i = m - 1; i >= 0; i--) {
        answer[i] = groups;
        int a = find(bridges[i].first), b = find(bridges[i].second);
        if (a != b) parent[a] = b, groups--;
    }
    for (int x : answer) cout << x << "\n";
}
