#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, k, from = 0, to = 0;  // the counters describe the range [from, to)
ll same = 0;
vector<int> a, times_in;
vector<ll> before, best;

ll cost(int l, int r) {
    while (from > l) same += times_in[a[--from]]++;
    while (to < r) same += times_in[a[to++]]++;
    while (from < l) same -= --times_in[a[from++]];
    while (to > r) same -= --times_in[a[--to]];
    return same;
}

void solve(int low, int high, int first, int last) {
    if (low > high) return;
    int middle = (low + high) / 2, choice = first;
    best[middle] = LLONG_MAX / 2;
    for (int l = first; l <= min(last, middle - 1); l++) {
        ll c = before[l] + cost(l, middle);
        if (c < best[middle]) best[middle] = c, choice = l;
    }
    solve(low, middle - 1, first, choice);
    solve(middle + 1, high, choice, last);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> k;
    a.resize(n), times_in.resize(n + 1);
    for (int& x : a) cin >> x;
    before.assign(n + 1, LLONG_MAX / 2);
    before[0] = 0;
    while (k--) {
        best.assign(n + 1, LLONG_MAX / 2);
        solve(1, n, 0, n - 1);
        before = best;
    }
    cout << before[n] << "\n";
}
