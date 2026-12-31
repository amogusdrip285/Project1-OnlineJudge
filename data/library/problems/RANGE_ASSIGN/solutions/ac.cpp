#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> largest, waiting;

void paint(int node, int c) { largest[node] = waiting[node] = c; }

void push(int node) {
    if (waiting[node] == -1) return;
    paint(2 * node, waiting[node]);
    paint(2 * node + 1, waiting[node]);
    waiting[node] = -1;
}

void assign(int node, int low, int high, int l, int r, int c) {
    if (r < low || high < l) return;
    if (l <= low && high <= r) return paint(node, c);
    push(node);
    int middle = (low + high) / 2;
    assign(2 * node, low, middle, l, r, c);
    assign(2 * node + 1, middle + 1, high, l, r, c);
    largest[node] = max(largest[2 * node], largest[2 * node + 1]);
}

int ask(int node, int low, int high, int l, int r) {
    if (r < low || high < l) return 0;
    if (l <= low && high <= r) return largest[node];
    push(node);
    int middle = (low + high) / 2;
    return max(ask(2 * node, low, middle, l, r), ask(2 * node + 1, middle + 1, high, l, r));
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    largest.assign(4 * n, 0);
    waiting.assign(4 * n, -1);
    while (q--) {
        int kind, l, r, c;
        cin >> kind >> l >> r;
        if (kind == 1) cin >> c, assign(1, 1, n, l, r, c);
        else cout << ask(1, 1, n, l, r) << "\n";
    }
}
