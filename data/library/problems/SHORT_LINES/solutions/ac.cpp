#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Line {
    ll k = 0, b = LLONG_MIN / 2;
    ll at(ll x) const { return k * x + b; }
};

const int TOP = 100000;
vector<Line> tree(4 * TOP + 4);

void draw(int node, int low, int high, int l, int r, Line line) {
    if (r < low || high < l) return;
    int middle = (low + high) / 2;
    if (low < l || r < high) {
        draw(2 * node, low, middle, l, r, line);
        draw(2 * node + 1, middle + 1, high, l, r, line);
        return;
    }
    if (line.at(middle) > tree[node].at(middle)) swap(line, tree[node]);
    if (low == high) return;
    if (line.at(low) > tree[node].at(low)) draw(2 * node, low, middle, l, r, line);
    if (line.at(high) > tree[node].at(high)) draw(2 * node + 1, middle + 1, high, l, r, line);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    while (n--) {
        int kind, l, r, x;
        cin >> kind;
        if (kind == 1) {
            Line line;
            cin >> l >> r >> line.k >> line.b;
            draw(1, 0, TOP, l, r, line);
            continue;
        }
        cin >> x;
        ll best = LLONG_MIN / 2;
        for (int node = 1, low = 0, high = TOP;;) {
            best = max(best, tree[node].at(x));
            if (low == high) break;
            int middle = (low + high) / 2;
            if (x <= middle) node = 2 * node, high = middle;
            else node = 2 * node + 1, low = middle + 1;
        }
        if (best < LLONG_MIN / 4) cout << "NONE\n";
        else cout << best << "\n";
    }
}
