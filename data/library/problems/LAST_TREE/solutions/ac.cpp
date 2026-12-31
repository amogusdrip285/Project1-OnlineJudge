#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> a(n), b(n), cost(n);
    for (ll& x : a) cin >> x;
    for (ll& x : b) cin >> x;
    deque<int> lines{0};
    auto at = [&](int j, int i) { return (__int128)b[j] * a[i] + cost[j]; };
    for (int i = 1; i < n; i++) {
        while (lines.size() > 1 && at(lines[1], i) <= at(lines[0], i)) lines.pop_front();
        cost[i] = at(lines[0], i);
        while (lines.size() > 1) {
            int j = lines[lines.size() - 2], k = lines.back();
            // k is useless if i overtakes j before k does
            if ((__int128)(cost[i] - cost[j]) * (b[j] - b[k]) > (__int128)(cost[k] - cost[j]) * (b[j] - b[i])) break;
            lines.pop_back();
        }
        lines.push_back(i);
    }
    cout << cost[n - 1] << "\n";
}
