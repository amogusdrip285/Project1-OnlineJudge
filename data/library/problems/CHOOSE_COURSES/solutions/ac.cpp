#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<vector<int>> children;
vector<ll> points;

vector<ll> solve(int x) {
    vector<ll> best{0};  // best[j]: j courses below x
    for (int child : children[x]) {
        vector<ll> more = solve(child), joined(best.size() + more.size() - 1);
        for (size_t i = 0; i < best.size(); i++)
            for (size_t j = 0; j < more.size(); j++) joined[i + j] = max(joined[i + j], best[i] + more[j]);
        best = joined;
    }
    if (x == 0) return best;
    for (ll& b : best) b += points[x];
    best.insert(best.begin(), 0);
    return best;
}

int main() {
    int n, k;
    cin >> n >> k;
    children.resize(n + 1);
    points.resize(n + 1);
    for (int i = 1; i <= n; i++) {
        int needs;
        cin >> needs >> points[i];
        children[needs].push_back(i);
    }
    cout << solve(0)[k] << "\n";
}
