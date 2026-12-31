#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> lit;
vector<bool> pending;
string lamps;

void build(int node, int low, int high) {
    if (low == high) {
        lit[node] = lamps[low] == '1';
        return;
    }
    int middle = (low + high) / 2;
    build(2 * node, low, middle);
    build(2 * node + 1, middle + 1, high);
    lit[node] = lit[2 * node] + lit[2 * node + 1];
}

void flip(int node, int size) {
    lit[node] = size - lit[node];
    pending[node] = !pending[node];
}

// Switches the range if `change`, and returns the number of lit lamps in it.
int handle(int node, int low, int high, int l, int r, bool change) {
    if (r < low || high < l) return 0;
    if (l <= low && high <= r) {
        if (change) flip(node, high - low + 1);
        return lit[node];
    }
    int middle = (low + high) / 2;
    if (pending[node]) {
        flip(2 * node, middle - low + 1);
        flip(2 * node + 1, high - middle);
        pending[node] = false;
    }
    int count = handle(2 * node, low, middle, l, r, change) + handle(2 * node + 1, middle + 1, high, l, r, change);
    lit[node] = lit[2 * node] + lit[2 * node + 1];
    return count;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    string on;
    cin >> n >> q;
    vector<int> parent(n + 1), order{1}, size(n + 1, 1), start(n + 1);
    vector<vector<int>> below(n + 1);
    for (int i = 2; i <= n; i++) cin >> parent[i], below[parent[i]].push_back(i);
    cin >> on;
    for (int i = 0; i < n; i++)
        for (int y : below[order[i]]) order.push_back(y);
    for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
    lamps.resize(n);
    for (int x : order) {
        lamps[start[x]] = on[x - 1];
        int place = start[x] + 1;
        for (int y : below[x]) start[y] = place, place += size[y];
    }
    lit.resize(4 * n);
    pending.resize(4 * n);
    build(1, 0, n - 1);
    while (q--) {
        int kind, x;
        cin >> kind >> x;
        int count = handle(1, 0, n - 1, start[x], start[x] + size[x] - 1, kind == 1);
        if (kind == 2) cout << count << "\n";
    }
}
