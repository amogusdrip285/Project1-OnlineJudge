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
    int n, q;
    cin >> n >> q;
    parent.resize(2 * n + 2);
    iota(parent.begin(), parent.end(), 0);
    while (q--) {
        int t, a, b;
        cin >> t >> a >> b;
        int same = t == 1 ? 2 * b : 2 * b + 1;
        if (find(2 * a) == find(same ^ 1)) {
            cout << "LIE\n";
            continue;
        }
        parent[find(2 * a)] = find(same);
        parent[find(2 * a + 1)] = find(same ^ 1);
        cout << "OK\n";
    }
}
